#!/usr/bin/env python3
"""Audit public OpenTimestamps receipts and optionally add a verified Bitcoin path."""

import argparse
import base64
from collections import OrderedDict
from contextlib import contextmanager
from dataclasses import dataclass
import fcntl
from functools import cached_property
import hashlib
import json
import os
from pathlib import Path
import re
import stat
import subprocess
import tempfile
from urllib.request import HTTPRedirectHandler, ProxyHandler, build_opener

from bitcoin.core import CBlockHeader, CheckProofOfWork, CheckProofOfWorkError, b2lx
from opentimestamps.calendar import CommitmentNotFoundError, RemoteCalendar
from opentimestamps.core.notary import (
    BitcoinBlockHeaderAttestation, PendingAttestation, VerificationError,
)
from opentimestamps.core.op import OpAppend, OpPrepend, OpSHA256
from opentimestamps.core.serialize import (
    BytesDeserializationContext, BytesSerializationContext, DeserializationError,
)
from opentimestamps.core.timestamp import DetachedTimestampFile, Timestamp


CALENDARS = frozenset({
    "https://alice.btc.calendar.opentimestamps.org",
    "https://bob.btc.calendar.opentimestamps.org",
    "https://btc.calendar.catallaxy.com",
    "https://finney.calendar.eternitywall.com",
})
EXPLORERS = ("https://blockstream.info/api", "https://mempool.space/api")
IDENTIFIER = re.compile(r"[0-9]{6}")
DIGEST = re.compile(r"[0-9a-f]{64}")
HEADER_HEX = re.compile(r"[0-9a-fA-F]{160}")
MAX_RECEIPT = 64 * 1024
TIMEOUT = 8
# A single receipt can contain many attestations. Bound work per run.
MAX_CALENDAR_REQUESTS = 16
MAX_BLOCK_HEIGHTS = 24
MIN_CONFIRMATIONS = 6
CALENDARS_UNAVAILABLE = "all eligible calendars unavailable"
SAFE_OPS = (OpAppend, OpPrepend, OpSHA256)


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, request, fp, code, message, headers, newurl):
        return None


EXPLORER_OPENER = build_opener(ProxyHandler({}), NoRedirect())


def read_small(path, limit):
    if path.is_symlink() or not path.is_file():
        raise ValueError(f"expected a regular file at {path.name}")
    flags = os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK
    with os.fdopen(os.open(path, flags), "rb") as source:
        if not stat.S_ISREG(os.fstat(source.fileno()).st_mode):
            raise ValueError(f"expected a regular file at {path.name}")
        data = source.read(limit + 1)
    if len(data) > limit:
        raise ValueError(f"{path.name} exceeds the size limit")
    return data


def proof_from_bytes(data, payload):
    proof = DetachedTimestampFile.deserialize(BytesDeserializationContext(data))
    if type(proof.file_hash_op) is not OpSHA256 or proof.file_digest != hashlib.sha256(payload).digest():
        raise ValueError("receipt digest does not match the registered payload")
    return proof


def proof_bytes(proof):
    output = BytesSerializationContext()
    proof.serialize(output)
    data = output.getbytes()
    if len(data) > MAX_RECEIPT:
        raise ValueError("updated receipt exceeds the size limit")
    return data


@dataclass(frozen=True)
class Record:
    number: str
    payload: bytes
    receipt: bytes
    proof: DetachedTimestampFile

    @property
    def stem(self):
        return f"records/{self.number}.bin"

    @property
    def path(self):
        return self.stem + ".ots"


def load_records(root):
    records_dir = root / "records"
    if records_dir.is_symlink() or not records_dir.is_dir():
        raise ValueError("expected a regular records directory")
    snapshots = {"records.json": read_small(root / "records.json", 1024 * 1024)}
    registry = json.loads(snapshots["records.json"])
    if not isinstance(registry, dict) or registry.get("schema") != "evidence-register-v1":
        raise ValueError("unrecognized registry schema")
    entries = registry.get("records")
    if not isinstance(entries, list):
        raise ValueError("expected a records list")
    seen = set()
    result = []
    for entry in entries:
        if not isinstance(entry, dict):
            raise ValueError("invalid record")
        number = entry.get("id")
        digest = entry.get("commitment")
        if not isinstance(number, str) or not IDENTIFIER.fullmatch(number) or number in seen:
            raise ValueError("invalid or repeated record identifier")
        seen.add(number)
        if not isinstance(digest, str) or not DIGEST.fullmatch(digest):
            raise ValueError(f"{number}: invalid commitment")
        stem = f"records/{number}.bin"
        payload = read_small(root / stem, 32)
        if payload != bytes.fromhex(digest):
            raise ValueError(f"{number}: commitment mismatch")
        snapshots[stem] = payload
        path = root / (stem + ".ots")
        if not path.exists() and not path.is_symlink():
            continue
        receipt = read_small(path, MAX_RECEIPT)
        snapshots[stem + ".ots"] = receipt
        result.append(Record(number, payload, receipt, proof_from_bytes(receipt, payload)))
    return result, snapshots


def fetch_text(url):
    with EXPLORER_OPENER.open(url, timeout=TIMEOUT) as response:
        data = response.read(257)
    if len(data) > 256:
        raise ValueError("explorer response exceeds the size limit")
    return data.decode("ascii").strip()


def minimum_tip(fetch=fetch_text):
    tips = [fetch(f"{provider}/blocks/tip/height") for provider in EXPLORERS]
    if any(not re.fullmatch(r"[0-9]{1,10}", tip) for tip in tips):
        raise ValueError("invalid Bitcoin tip height")
    return min(map(int, tips))


def header_at(height, fetch=fetch_text):
    ids = [fetch(f"{provider}/block-height/{height}") for provider in EXPLORERS]
    block_id = ids[0]
    if ids[0] != ids[1] or not DIGEST.fullmatch(block_id):
        raise ValueError("explorers disagree on a Bitcoin block ID")
    texts = [fetch(f"{provider}/block/{block_id}/header") for provider in EXPLORERS]
    if any(not HEADER_HEX.fullmatch(text) for text in texts):
        raise ValueError("invalid Bitcoin header encoding")
    raw = bytes.fromhex(texts[0])
    if raw != bytes.fromhex(texts[1]):
        raise ValueError("explorers disagree on the Bitcoin header")
    header = CBlockHeader.deserialize(raw)
    if b2lx(header.GetHash()) != block_id or header.nBits & 0x00800000:
        raise ValueError("Bitcoin header ID or difficulty encoding disagrees")
    CheckProofOfWork(header.GetHash(), header.nBits)
    return header


class BitcoinHeaders:
    def __init__(self, fetch=fetch_text):
        self.fetch = fetch
        self.cache = OrderedDict()
        self.checked_heights = set()

    def begin_record(self):
        self.checked_heights.clear()

    @cached_property
    def tip(self):
        try:
            return minimum_tip(self.fetch)
        except (OSError, ValueError):
            return None

    def confirms(self, message, attestation):
        height = attestation.height
        if self.tip is None or self.tip < height + MIN_CONFIRMATIONS - 1:
            return False
        if height not in self.checked_heights and len(self.checked_heights) >= MAX_BLOCK_HEIGHTS:
            return False
        self.checked_heights.add(height)
        if height not in self.cache:
            try:
                self.cache[height] = header_at(height, self.fetch)
            except (OSError, ValueError, CheckProofOfWorkError):
                self.cache[height] = None
            if len(self.cache) > MAX_BLOCK_HEIGHTS:
                self.cache.popitem(last=False)
        self.cache.move_to_end(height)
        header = self.cache[height]
        if header is None:
            return False
        try:
            attestation.verify_against_blockheader(message, header)
            return True
        except VerificationError:
            return False


def binding_nodes(root):
    """Follow the SHA-256 and fixed-byte operations used by Bitcoin OTS proofs."""
    yield root
    for op, child in sorted(root.ops.items()):
        if type(op) in SAFE_OPS:
            yield from binding_nodes(child)


def confirmed_path(node, headers):
    """Build a proof containing a single verified path and no supplied side branches."""
    for attestation in sorted(node.attestations):
        if isinstance(attestation, BitcoinBlockHeaderAttestation) and headers.confirms(
            node.msg, attestation
        ):
            path = Timestamp(node.msg)
            path.attestations.add(attestation)
            return path, attestation.height
    for op, child in sorted(node.ops.items()):
        if type(op) in SAFE_OPS:
            found = confirmed_path(child, headers)
            if found is not None:
                path = Timestamp(node.msg)
                path.ops[op], height = found
                return path, height
    return None


def calendar_response(uri, message):
    return RemoteCalendar(uri).get_timestamp(message, timeout=TIMEOUT)


def improve(record, headers, calendar=calendar_response):
    headers.begin_record()
    baseline = record.proof.timestamp
    confirmed = confirmed_path(baseline, headers)
    if confirmed is not None:
        return None, f"already verified at Bitcoin height {confirmed[1]}"

    # Work on a new copy. A failed calendar or network check leaves the original bytes intact.
    candidate = proof_from_bytes(record.receipt, record.payload)
    requested = set()
    reached_calendar = False
    for node in binding_nodes(candidate.timestamp):
        for attestation in sorted(node.attestations):
            if not isinstance(attestation, PendingAttestation) or attestation.uri not in CALENDARS:
                continue
            request = (attestation.uri, node.msg)
            if request in requested or len(requested) >= MAX_CALENDAR_REQUESTS:
                continue
            requested.add(request)
            try:
                response = calendar(*request)
            except CommitmentNotFoundError:
                # A 404 means the service answered and has no upgrade for this message.
                reached_calendar = True
                continue
            except Exception:
                # The client also raises plain Exception for an oversized or non-200 response.
                continue
            if not isinstance(response, Timestamp) or response.msg != node.msg:
                continue
            reached_calendar = True
            confirmed = confirmed_path(response, headers)
            if confirmed is not None:
                path, height = confirmed
                node.merge(path)
                return proof_bytes(candidate), f"verified Bitcoin upgrade at height {height}"
    if requested:
        return None, "pending or Bitcoin path unconfirmed" if reached_calendar else CALENDARS_UNAVAILABLE
    if any(isinstance(a, BitcoinBlockHeaderAttestation) for _, a in baseline.all_attestations()):
        return None, "existing Bitcoin path unconfirmed"
    return None, "no eligible calendar"


def git(root, *args):
    env = {key: value for key, value in os.environ.items() if key not in {"GITHUB_TOKEN", "GH_TOKEN"}}
    env.update(GIT_NO_LAZY_FETCH="1", GIT_TERMINAL_PROMPT="0")
    return subprocess.run(
        ["git", "--no-optional-locks", "--no-replace-objects", "-C", str(root), *args],
        check=True, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
        env=env,
    ).stdout


def check_checkout(root, snapshots, expected_head=None):
    repo = Path(os.fsdecode(git(root, "rev-parse", "--show-toplevel").rstrip(b"\n")))
    if repo.resolve() != root:
        raise ValueError("online refresh requires the root of the public checkout")
    head = git(root, "rev-parse", "--verify", "HEAD").decode("ascii").strip()
    if expected_head is not None and head != expected_head:
        raise ValueError("checkout HEAD differs from the expected commit")
    for name, data in snapshots.items():
        stored = git(root, "show", "--no-textconv", f"{head}:{name}")
        if stored != data:
            raise ValueError(f"{name} differs from the committed public checkout")
    return head


@contextmanager
def checkout_lock(root):
    directory = os.open(root, os.O_RDONLY | os.O_DIRECTORY)
    try:
        fcntl.flock(directory, fcntl.LOCK_EX | fcntl.LOCK_NB)
        yield
    finally:
        os.close(directory)


def write_improvements(root, snapshots, changes):
    for name, expected in snapshots.items():
        if read_small(root / name, len(expected)) != expected:
            raise ValueError(f"{name} changed during refresh")
    for name, data in changes.items():
        path = root / name
        with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as output:
            temporary = Path(output.name)
            try:
                output.write(data)
                output.flush()
                os.fchmod(output.fileno(), stat.S_IMODE(path.stat().st_mode))
                os.fsync(output.fileno())
                os.replace(temporary, path)
            finally:
                temporary.unlink(missing_ok=True)


def refresh(root, write, plan):
    records, snapshots = load_records(root)
    head = check_checkout(root, snapshots)
    headers = BitcoinHeaders()
    changes = {}
    unavailable = []
    for record in records:
        updated, status = improve(record, headers)
        print(f"{record.number}: {status}")
        if status == CALENDARS_UNAVAILABLE:
            unavailable.append(record.number)
        if updated is not None:
            changes[record.path] = updated
    if unavailable and not changes:
        numbers = ", ".join(unavailable)
        raise ValueError(f"no eligible calendar responded successfully for record(s) {numbers}")
    if write and changes:
        check_checkout(root, snapshots, expected_head=head)
        write_improvements(root, snapshots, changes)
    if plan is not None:
        check_checkout(root, snapshots, expected_head=head)
        with plan.open("x", encoding="ascii") as output:
            json.dump({
                "head": head,
                "receipts": {
                    name: base64.b64encode(data).decode("ascii")
                    for name, data in sorted(changes.items())
                },
            }, output)
    print(f"{len(changes)} receipt(s) {'written' if write else 'eligible for upgrade'}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path, nargs="?", default=Path.cwd())
    parser.add_argument("--online", action="store_true", help="check public calendars and both explorers")
    destination = parser.add_mutually_exclusive_group()
    destination.add_argument("--write", action="store_true", help="replace verified improved receipts")
    destination.add_argument("--plan", type=Path, help="write a new JSON publication plan")
    options = parser.parse_args()
    if (options.write or options.plan) and not options.online:
        parser.error("--write and --plan require --online")
    try:
        root = options.root.resolve(strict=True)
        if options.online:
            with checkout_lock(root):
                refresh(root, options.write, options.plan)
        else:
            records, _ = load_records(root)
            print(f"{len(records)} existing public receipt(s) match the registry and payload digests")
    except (DeserializationError, OSError, ValueError, subprocess.CalledProcessError) as exc:
        parser.exit(1, f"refresh: {exc}\n")


if __name__ == "__main__":
    main()
