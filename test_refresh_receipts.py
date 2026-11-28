"""Offline tests with the public Bitcoin genesis block and generated receipts."""

import hashlib
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from bitcoin.core import CoreMainParams, CheckProofOfWorkError, b2lx
from opentimestamps.calendar import CommitmentNotFoundError
from opentimestamps.core.notary import BitcoinBlockHeaderAttestation, PendingAttestation
from opentimestamps.core.op import OpAppend, OpSHA1, OpSHA256
from opentimestamps.core.timestamp import DetachedTimestampFile, Timestamp

import refresh_receipts as updater


CALENDAR = "https://alice.btc.calendar.opentimestamps.org"
GENESIS = CoreMainParams.GENESIS_BLOCK
GENESIS_HEADER = GENESIS.serialize()[:80]
GENESIS_ID = "000000000019d6689c085ae165831e934ff763ae46a2a6c172b3f1b60a8ce26f"
COINBASE = GENESIS.vtx[0].serialize()


def fetch_for(header=GENESIS_HEADER, block_id=GENESIS_ID):
    def fetch(url):
        if url in {f"{provider}/blocks/tip/height" for provider in updater.EXPLORERS}:
            return "5"
        if url in {f"{provider}/block-height/0" for provider in updater.EXPLORERS}:
            return block_id
        if url in {f"{provider}/block/{block_id}/header" for provider in updater.EXPLORERS}:
            return header.hex()
        raise AssertionError(f"unexpected request: {url}")
    return fetch


def make_record(payload, uri=CALENDAR):
    root = Timestamp(hashlib.sha256(payload).digest())
    root.attestations.add(PendingAttestation(uri))
    proof = DetachedTimestampFile(OpSHA256(), root)
    return updater.Record("000001", payload, updater.proof_bytes(proof), proof)


def calendar_genesis(_uri, message):
    response = Timestamp(message)
    response.ops.add(OpSHA256()).attestations.add(BitcoinBlockHeaderAttestation(0))
    response.ops.add(OpAppend(b"unverified")).attestations.add(
        PendingAttestation("https://untrusted.invalid")
    )
    return response


class HeadersTest(unittest.TestCase):
    def test_two_matching_legacy_headers_and_path(self):
        header = updater.header_at(0, fetch_for())
        self.assertEqual(b2lx(header.GetHash()), GENESIS_ID)
        terminal = hashlib.sha256(hashlib.sha256(COINBASE).digest()).digest()
        self.assertEqual(header.hashMerkleRoot, terminal)
        headers = updater.BitcoinHeaders(fetch_for())
        attestation = BitcoinBlockHeaderAttestation(0)
        self.assertTrue(headers.confirms(terminal, attestation))
        self.assertFalse(headers.confirms(bytes(32), attestation))

    def test_tip_gate_uses_the_lower_tip_and_requires_both(self):
        fake = fetch_for()
        attestation = BitcoinBlockHeaderAttestation(0)
        terminal = GENESIS.hashMerkleRoot

        def short_tip(url):
            if "mempool" in url and url.endswith("/tip/height"):
                return "4"
            return fake(url)

        def missing_tip(url):
            if "mempool" in url and url.endswith("/tip/height"):
                raise OSError("fixture outage")
            return fake(url)

        self.assertTrue(updater.BitcoinHeaders(fake).confirms(terminal, attestation))
        self.assertFalse(updater.BitcoinHeaders(short_tip).confirms(terminal, attestation))
        self.assertFalse(updater.BitcoinHeaders(missing_tip).confirms(terminal, attestation))

    def test_height_budget_is_per_record_and_the_cache_is_bounded(self):
        headers = updater.BitcoinHeaders(fetch_for())
        with (
            patch.object(updater, "MAX_BLOCK_HEIGHTS", 1),
            patch.object(updater, "minimum_tip", return_value=100),
            patch.object(updater, "header_at", return_value=GENESIS) as lookup,
        ):
            terminal = GENESIS.hashMerkleRoot
            self.assertTrue(headers.confirms(terminal, BitcoinBlockHeaderAttestation(0)))
            self.assertFalse(headers.confirms(terminal, BitcoinBlockHeaderAttestation(1)))
            headers.begin_record()
            self.assertTrue(headers.confirms(terminal, BitcoinBlockHeaderAttestation(1)))
            self.assertEqual(list(headers.cache), [1])
            headers.begin_record()
            self.assertTrue(headers.confirms(terminal, BitcoinBlockHeaderAttestation(1)))
            self.assertEqual(lookup.call_count, 2)

    def test_disagreeing_ids(self):
        both = fetch_for()
        with self.assertRaisesRegex(ValueError, "disagree"):
            updater.header_at(0, lambda url: "0" * 64 if "mempool" in url else both(url))

    def test_disagreeing_headers(self):
        both = fetch_for()
        with self.assertRaisesRegex(ValueError, "disagree"):
            updater.header_at(
                0, lambda url: "0" * 160 if "mempool" in url and "/header" in url else both(url)
            )

    def test_wrong_self_hash(self):
        bad_header = bytes([1 ^ GENESIS_HEADER[0]]) + GENESIS_HEADER[1:]
        with self.assertRaisesRegex(ValueError, "header ID"):
            updater.header_at(0, fetch_for(bad_header))

    def test_invalid_pow_despite_provider_agreement(self):
        bad_header = GENESIS_HEADER[:-1] + bytes([1 ^ GENESIS_HEADER[-1]])
        calculated_id = hashlib.sha256(hashlib.sha256(bad_header).digest()).digest()[::-1].hex()
        with self.assertRaises(CheckProofOfWorkError):
            updater.header_at(0, fetch_for(bad_header, calculated_id))


class UpgradeTest(unittest.TestCase):
    def test_confirm_add_preserve_and_do_not_repeat(self):
        record = make_record(COINBASE)
        headers = updater.BitcoinHeaders(fetch_for())
        data, status = updater.improve(record, headers, calendar_genesis)
        self.assertIn("verified Bitcoin upgrade", status)
        actual = updater.proof_from_bytes(data, record.payload)
        self.assertEqual(actual.timestamp.attestations, record.proof.timestamp.attestations)
        self.assertEqual(list(actual.timestamp.ops), [OpSHA256()])
        self.assertIn(
            BitcoinBlockHeaderAttestation(0),
            actual.timestamp.ops[OpSHA256()].attestations,
        )
        self.assertFalse(record.proof.timestamp.ops)
        already = updater.Record(record.number, record.payload, data, actual)

        def unexpected_call(*_args):
            self.fail("repeat run must not query a calendar")

        again, status = updater.improve(already, headers, unexpected_call)
        self.assertIsNone(again)
        self.assertIn("already verified", status)

    def test_retains_a_prior_unverified_attestation_when_adding_confirmation(self):
        record = make_record(COINBASE)
        prior = BitcoinBlockHeaderAttestation(0)
        record.proof.timestamp.attestations.add(prior)
        record = updater.Record(
            record.number, record.payload, updater.proof_bytes(record.proof), record.proof,
        )
        headers = updater.BitcoinHeaders(fetch_for())
        improved, _ = updater.improve(record, headers, calendar_genesis)
        candidate = updater.proof_from_bytes(improved, record.payload)
        self.assertIn(prior, candidate.timestamp.attestations)
        self.assertIsNotNone(updater.confirmed_path(candidate.timestamp, headers))

    def test_malformed_or_unavailable_calendar(self):
        record = make_record(COINBASE)
        headers = updater.BitcoinHeaders(fetch_for())

        def unavailable(*_args):
            raise OSError("fixture timeout")

        def unknown(*_args):
            raise CommitmentNotFoundError("not in calendar")

        self.assertEqual(updater.improve(record, headers, unavailable),
                         (None, updater.CALENDARS_UNAVAILABLE))
        self.assertEqual(updater.improve(record, headers, unknown),
                         (None, "pending or Bitcoin path unconfirmed"))
        self.assertIsNone(updater.improve(record, headers, lambda *_args: None)[0])
        self.assertFalse(record.proof.timestamp.ops)

    def test_wrong_merkle_root_does_not_enrich(self):
        record = make_record(bytes(32))
        result, _ = updater.improve(record, updater.BitcoinHeaders(fetch_for()), calendar_genesis)
        self.assertIsNone(result)

    def test_unlisted_calendar_never_requested(self):
        record = make_record(bytes(32), "https://alice.btc.calendar.opentimestamps.org/unexpected")
        headers = updater.BitcoinHeaders(fetch_for())

        def unexpected_call(*_args):
            self.fail("unlisted calendar must not be requested")

        self.assertEqual(updater.improve(record, headers, unexpected_call), (None, "no eligible calendar"))

    def test_weak_operation_never_treated_as_a_verified_path(self):
        root = Timestamp(b"test")
        root.ops.add(OpSHA1()).attestations.add(BitcoinBlockHeaderAttestation(0))

        class ForbiddenHeaders:
            def confirms(self, *_args):
                raise AssertionError("weak operation must not be followed")

        self.assertIsNone(updater.confirmed_path(root, ForbiddenHeaders()))


class CheckoutTest(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory(dir=Path(__file__).resolve().parent)
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        (self.root / "records").mkdir()
        self.record = make_record(bytes(range(32)))
        self.registry = {"schema": "evidence-register-v1", "records": [
            {"id": self.record.number, "commitment": self.record.payload.hex()}
        ]}
        (self.root / self.record.stem).write_bytes(self.record.payload)
        (self.root / self.record.path).write_bytes(self.record.receipt)
        (self.root / "records.json").write_text(json.dumps(self.registry))

    def test_good_offline_and_only_indexed_files(self):
        (self.root / "records/999999.bin.ots").write_bytes(b"irrelevant")
        records, snapshots = updater.load_records(self.root)
        self.assertEqual(records, [self.record])
        self.assertEqual(set(snapshots), {"records.json", self.record.stem, self.record.path})

    def test_bad_payload_or_receipt(self):
        path = self.root / self.record.stem
        path.write_bytes(bytes(32))
        with self.assertRaisesRegex(ValueError, "commitment mismatch"):
            updater.load_records(self.root)
        path.write_bytes(self.record.payload)
        (self.root / self.record.path).write_bytes(make_record(bytes(32)).receipt)
        with self.assertRaisesRegex(ValueError, "receipt digest"):
            updater.load_records(self.root)

    def test_receipt_symlink(self):
        path = self.root / self.record.path
        path.unlink()
        path.symlink_to(self.root / self.record.stem)
        with self.assertRaisesRegex(ValueError, "expected a regular file"):
            updater.load_records(self.root)

    def test_checkout_rejects_uncommitted_proof(self):
        _, snapshots = updater.load_records(self.root)

        def git(_root, *args):
            if args == ("rev-parse", "--show-toplevel"):
                return str(self.root).encode() + b"\n"
            if args == ("rev-parse", "--verify", "HEAD"):
                return b"a" * 40 + b"\n"
            path = args[-1].split(":", 1)[1]
            return b"wrong" if path == self.record.path else snapshots[path]

        with patch.object(updater, "git", git):
            with self.assertRaisesRegex(ValueError, "differs from the committed"):
                updater.check_checkout(self.root, snapshots)

    def test_unavailable_calendar_fails_plan_without_a_write(self):
        destination = self.root / "plan.json"
        with (
            patch.object(updater, "check_checkout", return_value="a" * 40),
            patch.object(updater, "improve", return_value=(None, updater.CALENDARS_UNAVAILABLE)),
            patch("builtins.print"),
            self.assertRaisesRegex(ValueError, "no eligible calendar responded"),
        ):
            updater.refresh(self.root, False, destination)
        self.assertFalse(destination.exists())
        self.assertEqual((self.root / self.record.path).read_bytes(), self.record.receipt)

    def test_write_refuses_racing_data_and_changes_only_receipts(self):
        _, snapshots = updater.load_records(self.root)
        path = self.root / self.record.path
        path.write_bytes(b"intervening change")
        with self.assertRaises(ValueError):
            updater.write_improvements(self.root, snapshots, {self.record.path: b"better receipt"})
        self.assertEqual(path.read_bytes(), b"intervening change")
        path.write_bytes(self.record.receipt)
        updater.write_improvements(self.root, snapshots, {self.record.path: b"better receipt"})
        self.assertEqual(path.read_bytes(), b"better receipt")
        for name in set(snapshots) - {self.record.path}:
            self.assertEqual((self.root / name).read_bytes(), snapshots[name])


if __name__ == "__main__":
    unittest.main()
