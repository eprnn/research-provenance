# A Complexity Dichotomy for Collatz Left-Boundary Mark Languages

Finding 000082 · v1.14.0 · 2026-12-08

Preprint by Erno Pirinen, 8 December 2026. This paper has not been peer reviewed.

Odd sweeps in the mixed binary–ternary Collatz rewriting system leave a mark at the left boundary. This paper counts the distinct length-k mark strings that can occur in two-sided sequences. If every positive orbit reaches 1, the count is exactly 2k + 1 and its binary projection has k + 1 strings. If any positive orbit avoids 1, both counts grow at least as fast as a positive constant times k^1.2186 for all sufficiently large k. A stronger lower bound of order q^1.9 holds at lengths 3q along a specified sequence of denominators. Which branch holds remains open.

The reproduction archive provides six Lean modules, source to reconstruct the level-17 certificate, an exact integer verifier, and an independent verification summary. Lean checks the finite counting arguments listed in the authorship and verification statement. The transfer from Collatz orbits to mark sequences is proved in the paper. AI systems contributed to the proofs, verification and manuscript under Erno Pirinen’s direction. The authorship and verification statement describes the roles and proof coverage.

[Read the paper](https://github.com/eprnn/collatz-certificates/releases/download/v1.14.0/paper.pdf) · [Editable source and build instructions](https://github.com/eprnn/collatz-certificates/releases/download/v1.14.0/paper-source.zip) · [Reproduction archive](https://github.com/eprnn/collatz-certificates/releases/download/v1.14.0/reproduction.zip)

## Research collaboration

If a result here strikes you as worth pursuing, I’d welcome an independent check, a reference I should know about, or a collaboration to develop it for a peer-reviewed journal. Please tell me which paper you read and what caught your attention.

[Contact Erno](https://ernopirinen.com/contact/)

## Identify the result

Signed source commit `0ac5a92fc777f875522b45b147888275a08d0df7` and signed tag object `392245c83e182f66bc4bebe425cee70573ea37e9`. [Release](https://github.com/eprnn/collatz-certificates/releases/tag/v1.14.0)

- `paper.pdf` SHA-256 `6ea470de7ebb9b55c0db50121c2ede8464c48c51e0dcfca3700bc3275345f69b`. [Pinned file](https://github.com/eprnn/collatz-certificates/blob/0ac5a92fc777f875522b45b147888275a08d0df7/mark-language/paper.pdf)
- `main.tex` SHA-256 `ae2a188024602660a4b6479c37ba21828c615c9216b7aab1075803bdaf4a5ebd`. [Pinned file](https://github.com/eprnn/collatz-certificates/blob/0ac5a92fc777f875522b45b147888275a08d0df7/mark-language/main.tex)
- `research-paper.sty` SHA-256 `16af8ef59592b12aede4ead40265bcb45e32ed4ddbfa460a4ae6c4f1473e5795`. [Pinned file](https://github.com/eprnn/collatz-certificates/blob/0ac5a92fc777f875522b45b147888275a08d0df7/mark-language/research-paper.sty)
- `manuscript.md` SHA-256 `cf92ca576fd70343d6a3f9bff604a1943fab0155492b608d6e27d45df7f74bcc`. [Pinned file](https://github.com/eprnn/collatz-certificates/blob/0ac5a92fc777f875522b45b147888275a08d0df7/mark-language/manuscript.md)
- `paper.pdf` SHA-256 `6ea470de7ebb9b55c0db50121c2ede8464c48c51e0dcfca3700bc3275345f69b`. [Release asset](https://github.com/eprnn/collatz-certificates/releases/download/v1.14.0/paper.pdf)
- `paper-source.zip` SHA-256 `b223f585a77fbf923e082f164c420ee371f0d80173201d33ec008c1301d732cc`. [Release asset](https://github.com/eprnn/collatz-certificates/releases/download/v1.14.0/paper-source.zip)
- `reproduction.zip` SHA-256 `c2d921fa3826e9bbf71f90df266f96f8ae6234e3414f33c950713ff6bb654f64`. [Release asset](https://github.com/eprnn/collatz-certificates/releases/download/v1.14.0/reproduction.zip)
- Root `SHA256SUMS` SHA-256 `3470d45753221a5076e161c70fbc40d1b1ddb61aebbaafafe049c84e25da2aca`. [Pinned manifest](https://github.com/eprnn/collatz-certificates/blob/0ac5a92fc777f875522b45b147888275a08d0df7/SHA256SUMS)

Previous finding [000081](https://github.com/eprnn/research-provenance/blob/010d5c4ca492a2319ab502db2732374ac99da791/records/openings/000081/manifest.md) has commitment `7a44ef4995f7b11c7051c922646fcb2dc327b4593923d84986108e5452f5f357`.
