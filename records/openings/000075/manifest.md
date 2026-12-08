# Collatz certificates v1.8.0, finding 000075

Lean Assurance Lab’s 26 November 2026 paper already gives the same ternary Mersenne word at every positive payload length and follows the same all-odd trajectory. Its marked left-boundary count and digit-sweep widths yield the asymptotic lower bound when all literal crossings are counted. The result here proves that this word uniquely maximizes the literal rewrite count over **all** starting words of at most N symbols, and gives its exact finite-length value. [Lean Assurance Lab, “The boundary trace of mixed-base Collatz conversion”, section “The cost of an all-odd rise”](https://rstation.ai/problems/collatz/papers/234)

Delete only `fR → R` from the original eleven-rule mixed-base Collatz system. Each remaining literal rewrite costs one. For every N ≥ 3, let m=N−2, a=log₂3 and k=⌊am⌋+1. Write 2ᵏ−1 in base three, remove its leading one, and keep the remaining m digits, including any leading zeros. These digits between L and R form the unique winning source, even with arbitrary markers, redex choices and unfinished endpoints. Its exact height is

    D(N) = Σ_{i=1}^m (k−⌊ai⌋) + Σ_{j=0}^{k−1} (k−j+⌈aj⌉).

For N = 0, 1, 2 the maximum is 0, 0, 1. Lean checks the finite formula, its attainment, the upper bound for every word of at most N symbols and the uniqueness assertion. From the formula one derives D(N) = C N² + O(N), with C = (a+a²+a³)/2 ≈ 4.0393313206. This real asymptotic evaluation is a mathematical deduction. The verifier compiles 47 modules on Lean 4.36.0 with trust zero and warnings as errors, checks 17 named axiom reports, and enumerates all 137,257 words of lengths zero through six.

Yolcu, Aaronson and Heule proved termination for this deletion and each of the other ten single deletions. Their archived certificate concerns termination for inputs of arbitrary size. [Original paper, §4.3 and Table 1](https://d-nb.info/1304874818/34#page=28) · [Proof for this deletion](https://github.com/emreyolcu/rewriting-collatz/blob/8a4dfda60f97a6d33ff0a24fdfa7a172d4bec340/proofs/collatz-T-01.log)

The comparison covers the original deletion certificate, direct-conversion papers, the named Yolcu benchmarks in TPDB and rStation paper 234. It does not cover every citing paper or anonymously renamed equivalent benchmarks.

For the full system, Nashida studied natural and arctic matrix interpretations, Kadyrbekov and Kadirbekov treated low-dimensional natural-affine interpretations with both dynamic rules strict, and Valbuena studied two-dimensional nonnegative real-affine maps with a diagonal lower bound. [Nashida](https://doi.org/10.5281/zenodo.23397105) · [Kadyrbekov–Kadirbekov](https://doi.org/10.5281/zenodo.22098492) · [Valbuena](https://doi.org/10.5281/zenodo.23025885)

Termination of the full eleven-rule system and the Collatz conjecture remain open. This result gives no step toward resolving either question.

Erno Pirinen directed the investigation. OpenAI GPT-6.2 Astra and OpenAI GPT-6.2 Sol developed the finite-length optimization, exact sums, passage to unrestricted literal schedules, Lean proofs and enumeration checks. Anthropic Claude Opus independently rebuilt all 47 Lean modules, reproduced the archived transcript byte for byte and checked the statement of `FRGlobal.floor_sum_maximum` for unrestricted words. Opus also computed the closed maxima through total length 12 and checked the winner’s height through payload length 35. Anthropic Claude Fable independently checked the deletion on all words through total length nine. These proofs and checks used AI systems.

In the extracted source directory, run `bash verify.sh lean` with official Lean 4.36.0, Python 3, Bash and GNU coreutils. The verifier starts with empty Lean object storage. The source manifest and expected replay output are included.

## Research collaboration

If a result here strikes you as worth pursuing, I’d welcome an independent check, a reference I should know about, or a collaboration to develop it for a peer-reviewed journal. Please tell me which paper you read and what caught your attention.

[Contact Erno](https://ernopirinen.com/contact/)

## Identify the result

The signed source commit is `cc4dde2b7bef4ac701f3cc3bf56643d000032d4e`. The signed tag object is `2fcb80f85437fd3de7705d66d5e775454d40234c`. [Pinned source](https://github.com/eprnn/collatz-certificates/tree/cc4dde2b7bef4ac701f3cc3bf56643d000032d4e/fr-exact-global) · [Release](https://github.com/eprnn/collatz-certificates/releases/tag/v1.8.0)

- `SHA256SUMS` has SHA-256 `a383ea5d6c2d63e8d9cfd568ce8375ce820a020151a5a7653c08a0f4ead2fc9d`. [Pinned file](https://github.com/eprnn/collatz-certificates/blob/cc4dde2b7bef4ac701f3cc3bf56643d000032d4e/SHA256SUMS)
- `fr-exact-global/SHA256SUMS` has SHA-256 `cf0ab12d1d78beae0bf2ce48be1c760f8897dd32e7b9bb305ba4769121323c01`. [Pinned file](https://github.com/eprnn/collatz-certificates/blob/cc4dde2b7bef4ac701f3cc3bf56643d000032d4e/fr-exact-global/SHA256SUMS)
- `fr-exact-global/REPLAY.txt` has SHA-256 `e8db0e51489f8850b4fa3f179d4d589b313bce89c46e466aa0f7268f773868cd`. [Pinned file](https://github.com/eprnn/collatz-certificates/blob/cc4dde2b7bef4ac701f3cc3bf56643d000032d4e/fr-exact-global/REPLAY.txt)
- `collatz-fr-exact-global-lean436.zip` has SHA-256 `79e0d4ea5af445405de82b08b0c47c50a3f9d68ebf12e6b6448bb6ff92e9a2a8`. [Release asset](https://github.com/eprnn/collatz-certificates/releases/download/v1.8.0/collatz-fr-exact-global-lean436.zip)

Previous finding [000074](https://github.com/eprnn/research-provenance/blob/ec42991dc2731bb455792e1d11043bbaad89474c/records/openings/000074/manifest.md) has commitment `3608085d959ef930fcf4c210297bbc076ce6f98d3d1e4786aa170542162e8522`.
