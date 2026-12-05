"""Check the public registry and an optional privately supplied opening."""
import argparse
import hashlib
import json
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def check_records(ca_file, opening):
    registry = json.loads((ROOT / "records.json").read_text())
    if registry["schema"] != "evidence-register-v1":
        raise ValueError("unrecognized registry schema")
    entries = registry["records"]
    ids = [entry["id"] for entry in entries]
    if ids != [f"{index:06d}" for index in range(1, len(entries) + 1)]:
        raise ValueError("registry numbers are missing, repeated, or out of order")
    for entry in entries:
        number = entry["id"]
        payload = ROOT / "records" / (number + ".bin")
        data = payload.read_bytes()
        if len(data) != 32 or data.hex() != entry["commitment"]:
            raise ValueError(f"{number} commitment mismatch")
        if entry["state"] not in {"held", "opened", "retired", "documented"}:
            raise ValueError(f"{number} invalid record state")
        if entry["state"] == "documented" and set(entry) != {"id", "kind", "state", "commitment"}:
            raise ValueError(f"{number} documented records may not have review or disposition fields")
        if entry["state"] == "opened" and not entry.get("public_url"):
            raise ValueError(f"{number} missing public disclosure URL")
        if entry["state"] == "retired" and not entry.get("reason"):
            raise ValueError(f"{number} missing retirement reason")
        if ca_file:
            token = payload.with_suffix(".tsr")
            if token.exists():
                subprocess.run(["openssl", "ts", "-verify", "-data", str(payload),
                                "-in", str(token), "-CAfile", ca_file], check=True)
                print(f"{number} RFC 3161 verified")
            else:
                print(f"{number} has no RFC 3161 token")
    print(f"Checked {len(entries)} public commitments")
    if opening:
        number, manifest_file, nonce_file = opening
        if number not in ids:
            raise ValueError("unknown record number")
        manifest = Path(manifest_file).read_bytes()
        nonce = Path(nonce_file).read_bytes()
        if len(nonce) != 32:
            raise ValueError("nonce must contain 32 raw bytes")
        digest = hashlib.sha256(b"evidence-commitment-v1\x00" + nonce +
                                len(manifest).to_bytes(8, "big") + manifest).digest()
        if digest != (ROOT / "records" / (number + ".bin")).read_bytes():
            raise ValueError("opening does not match the registered commitment")
        print(f"{number} opening verified")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ca-file", help="verify available RFC 3161 receipts using this PEM trust store")
    parser.add_argument("--opening", nargs=3, metavar=("NUMBER", "MANIFEST", "NONCE"))
    args = parser.parse_args()
    check_records(args.ca_file, args.opening)
