# Signing keys of the research register

## Current key: RSA-4096, since 5 December 2026

Manual register and catalogue commits, automated timestamp-receipt commits and milestone tags are signed with the office’s RSA-4096 research key, fingerprint `SHA256:FgWqsDmdNXOKizGujUk8sv2S1LHgtwWR7ugB85JaCto`. GitHub lists this public key under the repository owner's account as signing key 1395193, the only signing key the account lists. The `registry-v2` tag, signed with this key, marks the register at the retirement of the earlier key. No elliptic-curve key signs the register. [Account signing keys](https://api.github.com/users/eprnn/ssh_signing_keys) · [Verification keys](allowed_signers)

## Post-quantum signature: ML-DSA-87, since 6 December 2026

Commits and tags stay signed with the RSA-4096 key, which GitHub verifies. In addition, each milestone tag from `registry-v2` on has a detached ML-DSA-87 signature (FIPS 204) over a list of the SHA-256 digests of every file at that tag. The public key is `pq/register-mldsa87.pub.pem`; the SHA-256 of its DER encoding is `9604b758c2f0cdede5bf0a775bc59d0c464512a5f8d5df43aa1eeebf6a18797c`. It was first published in a commit signed with the RSA-4096 key. The private key stays on the research host. [How to check](README.md#verifying-an-entry)

## Retired key: Ed25519, 28 November to 3 December 2026

The **HQ Research Automation** Ed25519 key, fingerprint `SHA256:CXhVR9S+SN7VDj/KHnqGt3qW1eQzq3N9oWz9MBtIrGI`, is retired. Its first register signature is on commit `fe746149d6872b2924b517d8d083583fa85fc2f4` and the `registry-v1` tag (28 November 2026), its last on commit `195910583a567daf6e4454219b59940862762ea7` (3 December 2026). No later commit or tag of the register carries its signature. Its public key stays in `allowed_signers` so that those earlier signatures can still be checked, with an end date: a signature by this key dated 5 December 2026 or later does not verify. [Verification key as first published](https://github.com/eprnn/research-provenance/blob/fe746149d6872b2924b517d8d083583fa85fc2f4/allowed_signers)

## How the keys were published

The research office used the repository owner’s authenticated GitHub publishing workflow to record its first key, and GitHub signed that publication commit. The RSA-4096 key was added to the repository owner's GitHub account on 4 December 2026 and has signed the register since 5 December 2026. This file identifies the keys used by the office. Personal approval and scientific review are recorded separately for each release.
