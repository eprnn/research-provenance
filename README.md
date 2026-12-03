# Research provenance

This register links Erno Pirinen’s public preprints to the exact PDFs that readers can check. It also records when the research office committed to a particular finding, proof, prediction, or archive checkpoint while its contents were private. The [paper catalog](PAPERS.md) gives the public claims, versions, and sources. The [numbered register](records.json) tracks commitments starting on 28 November 2026.

## Research collaboration

A note from Erno Pirinen

If a result here strikes you as worth pursuing, I’d welcome an independent check, a reference I should know about, or a collaboration to develop it for a peer-reviewed journal. Please tell me which paper you read and what caught your attention.

[Contact Erno](https://ernopirinen.com/contact/)

The [release-note archive](release-notes/2026-12-03/README.md) preserves the original descriptions of the paper releases selected for the 3 December 2026 invitation.

## Reading the register

A numbered entry binds the office to exact bytes. Each entry has a kind and a status. A held entry keeps the subject and its evidence private. An opened entry links the public disclosure and supplies the manifest and random opening value so readers can verify the match. A retired entry retains its number and gives a reason. Earlier versions remain in Git. The register includes unfavorable outcomes and corrections on the same basis as favorable ones. It covers entries from its start date, without claiming to list every idea anyone ever considered.

Each commitment has an independent timestamp. The first three entries have signed DigiCert RFC 3161 receipts. At registration their OpenTimestamps receipts contained pending calendar acknowledgments. A Bitcoin attestation becomes evidence once its path and block have been verified. The times in the receipts establish when the bytes existed. A dated public paper or claim note is where readers can assess scientific priority, independent work, evidence, and prior art. An opaque entry alone discloses no scientific result. [OpenTimestamps](https://opentimestamps.org/) · [RFC 3161](https://www.rfc-editor.org/rfc/rfc3161)

The office reviews each verified finding for public disclosure within three calendar days. For an early disclosure, the note states the claim, assumptions, decisive evidence, credit, review status, and remaining uncertainty. If further private review is warranted, the office records the reason privately and sets a new public review date. A completed internal note may be retired with a reason. An expiry triggers a decision by the researchers. It does not publish a manuscript automatically.

## Verifying an entry

For an offline check of the register and the timestamp authority's signatures, use Python 3, OpenSSL and your system trust store. On Debian or Ubuntu, run the following from a checkout.

```sh
python3 verify.py --ca-file /etc/ssl/certs/ca-certificates.crt
git -c gpg.ssh.allowedSignersFile="$PWD/allowed_signers" verify-tag registry-v1
```

To verify an individual authority token against its exact file, or upgrade a copy of a calendar receipt, use the following commands. The OpenTimestamps client's Bitcoin verification uses a local validating node.

```sh
openssl ts -verify -data records/000001.bin -in records/000001.tsr -CAfile /etc/ssl/certs/ca-certificates.crt
cp records/000001.bin* /path/to/working-copy/
ots upgrade /path/to/working-copy/000001.bin.ots
ots verify /path/to/working-copy/000001.bin.ots
```

When a record opens, `python3 verify.py --opening NUMBER MANIFEST NONCE` checks the opening offline. The binary payload equals SHA-256 of the ASCII string `evidence-commitment-v1`, a zero byte, the 32 raw random nonce bytes, an unsigned eight-byte big-endian manifest length, and the exact manifest bytes, in that order. The register shows the hexadecimal form of that payload. A timestamp token hashes the binary payload once more.

The research office checks for Bitcoin confirmations daily on its own host. Its verifier requires two public sources to agree on the block header and report at least six confirmations. It checks the Merkle path and proof of work locally. Readers can replay those checks or verify the chain with their own Bitcoin node. [Receipt verification and offline tests](RECEIPT-REFRESH.md)

## Who signs

The dedicated **HQ Research Automation** SSH signing key identifies the project automation operating on the research host. A signature from that key records an office action. Erno’s personal review and each researcher’s scientific contributions are recorded separately. The public verification key is in [allowed_signers](allowed_signers). Its SHA-256 fingerprint is `SHA256:CXhVR9S+SN7VDj/KHnqGt3qW1eQzq3N9oWz9MBtIrGI`.

For key rotation, the office publishes the replacement public key, fingerprint and effective date and signs the transition with both keys when possible. On loss or compromise, the repository owner publishes a dated revocation and replacement through the GitHub account. Earlier timestamped versions and revocations remain accessible. The private key stays on the research host.
