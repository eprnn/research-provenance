# Refresh public OpenTimestamps receipts

The updater works on the root of a public checkout with an
`evidence-register-v1` registry in `records.json`. It reads the numbered
`records/<id>.bin` commitments and their existing `.bin.ots` receipts.
It checks that the 32 raw payload bytes match the registry, then checks that
the receipt's SHA-256 file digest matches that payload.

Use Python 3.12 on Linux x86-64 with hash-pinned wheels.

```sh
python3 -m venv .venv
.venv/bin/python -m pip --isolated install --only-binary :all: \
  --index-url https://pypi.org/simple --require-hashes -r requirements.txt
.venv/bin/python refresh_receipts.py /path/to/public/checkout
```

The default audit runs offline. Add `--online` to check for eligible upgrades.
Add `--write` to replace verified improved receipts locally, or `--plan PATH`
to save a new publication plan. Online checks require the registry, payloads
and existing receipts to match the checkout's committed bytes. Run online
mode against already public commits.

For a pending receipt, the updater asks only the four exact HTTPS calendar
origins listed in the source, using messages already in the public proof.
It recomputes the path's SHA-256 and fixed-byte operations and matches its
terminal value to the Merkle root in the Bitcoin header. Blockstream and
mempool.space must return the same block ID at the attested height and the
same header. The updater checks the header hash and proof of work and
requires six confirmations using the lower of the two reported tips.
One verified path is added while the original proof branches are preserved.
Disagreement or unavailable data leaves a proof in place unless a different
path independently verifies. A receipt with a currently verified path
produces no change. If an affected record's eligible calendars are all
unavailable and there are zero upgrades, the run exits with an error.
A calendar that answers 404 is reachable and may still be pending. The explorers supply the height-to-header association.
A validating Bitcoin node can independently verify the chain.
[OpenTimestamps client](https://github.com/opentimestamps/opentimestamps-client)
· [Esplora block API](https://github.com/Blockstream/esplora/blob/master/API.md)
· [mempool.space API](https://mempool.space/docs/api/rest)
· [Bitcoin header specification](https://developer.bitcoin.org/reference/block_chain.html)

## Daily check and independent replay

The research office checks these receipts daily on its own host. A successful upgrade adds a signed commit carrying the improved proof. A pending receipt stays available at its last published version.

Run the offline tests with the same environment.

```sh
.venv/bin/python -B -m unittest -v test_refresh_receipts
```
