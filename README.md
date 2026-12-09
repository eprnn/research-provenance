# Research provenance

Browse the [public research results and releases](RESULTS.md) for the repositories, release history and Physics Commons contributions.

This register links Erno Pirinen’s public preprints to the exact PDFs that readers can check. It also records when the research office committed to a particular finding, proof, prediction, or archive checkpoint while its contents were private. The [paper catalog](PAPERS.md) gives the public claims, versions, and sources. The [numbered register](records.json) tracks commitments starting on 28 November 2026.

## Research collaboration

A note from Erno Pirinen

If a result here strikes you as worth pursuing, I’d welcome an independent check, a reference I should know about, or a collaboration to develop it for a peer-reviewed journal. Please tell me which paper you read and what caught your attention.

[Contact Erno](https://ernopirinen.com/contact/) · ORCID iD [https://orcid.org/0009-0006-7538-4661](https://orcid.org/0009-0006-7538-4661)

The [release-note archive](release-notes/2026-12-03/README.md) preserves the original descriptions of the paper releases selected for the 3 December 2026 invitation.

## Reading the register

A numbered entry binds the office to exact bytes. Each entry has a kind and a status. A documented entry preserves a timestamped commitment without assigning a publication decision. A held entry keeps the subject and its evidence private. An opened entry links the public disclosure and supplies the manifest and random opening value so readers can verify the match. A retired entry retains its number and gives a reason. Earlier versions remain in Git. The register includes unfavorable outcomes and corrections on the same basis as favorable ones. It covers entries from its start date, without claiming to list every idea anyone ever considered.

Each commitment has an independent timestamp. The first three entries have signed DigiCert RFC 3161 receipts. At registration their OpenTimestamps receipts contained pending calendar acknowledgments. A Bitcoin attestation becomes evidence once its path and block have been verified. The times in the receipts establish when the bytes existed. A dated public paper or claim note is where readers can assess scientific priority, independent work, evidence, and prior art. An opaque entry alone discloses no scientific result. [OpenTimestamps](https://opentimestamps.org/) · [RFC 3161](https://www.rfc-editor.org/rfc/rfc3161)

**5 December 2026 — Documentation only.** The three-calendar-day review cycle introduced on 28 November ended today. The register documents findings and publications, including timestamped findings and predictions; publication proceeds independently of registration under its ordinary review and release process. Entries 000018–000065 document a retrospective batch of 41 findings and seven archived predictions from 4–5 December. Their receipts date the registration on 5 December. They cannot establish that an archived prediction preceded its outcome. The original 17 records retain their historical labels and dates as recorded, not as active disclosure deadlines.

## Verifying an entry

For an offline check of the register and the timestamp authority's signatures, use Python 3, OpenSSL and your system trust store. On Debian or Ubuntu, run the following from a checkout.

```sh
python3 verify.py --ca-file /etc/ssl/certs/ca-certificates.crt
git -c gpg.ssh.allowedSignersFile="$PWD/allowed_signers" verify-tag registry-v2
git -c gpg.ssh.allowedSignersFile="$PWD/allowed_signers" verify-tag registry-v1
```

`registry-v2` is the current milestone tag. `registry-v1` is the first one, signed with the retired key; checking it needs Git 2.35 or later, which compares a key's dates with the date of the signature.

Each milestone tag from `registry-v2` on also has a post-quantum signature, ML-DSA-87, over a list of the SHA-256 digests of every file at the tag. Checking it needs OpenSSL 3.5 or later.

```sh
openssl pkeyutl -verify -pubin -inkey pq/register-mldsa87.pub.pem -in pq/registry-v2.sha256 -sigfile pq/registry-v2.sha256.mldsa87.sig
mkdir /tmp/registry-v2 && git archive registry-v2 | tar -x -C /tmp/registry-v2
(cd /tmp/registry-v2 && sha256sum -c --quiet "$OLDPWD/pq/registry-v2.sha256")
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

The office signed its original register and `registry-v1` tag with the HQ Research Automation Ed25519 key, which it retired after 3 December 2026. Since 5 December 2026 it signs manual catalogue and register updates, and its milestone tags from `registry-v2` on, with its RSA-4096 research key. Since 6 December 2026 each milestone tag also has a post-quantum ML-DSA-87 signature, kept in `pq/`. The receipt publisher uses the same key for automated receipt-only commits and verifies the signature on each commit it creates. The signatures identify an office action. Personal approval and scientific review are recorded separately. Both public keys, their fingerprints and their dates of use are available for offline verification; the retired key verifies only signatures dated before 5 December 2026. [Verification keys](allowed_signers) · [Signing history](ACCOUNT-ATTESTATION.md)

For key rotation, the office publishes the replacement public key, fingerprint and effective date and signs the transition with both keys when possible. On loss or compromise, the repository owner publishes a dated revocation and replacement through the GitHub account. Earlier timestamped versions and revocations remain accessible. The private keys stay on the research host.
