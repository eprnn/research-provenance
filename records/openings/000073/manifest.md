# Collatz certificates v1.6.0, finding 000073

For every proper subset S of the eleven mixed-base Collatz rules in their original direction, let Dₛ(N) be the largest number of individual rewrites from any word of at most N symbols, allowing every schedule, endpoint and arrangement of markers. Exactly **1,567** proper subsets have quadratic growth, **479** have linear growth, and the empty subset has height zero.

Quadratic growth holds exactly when S keeps `f0 → 0f`, keeps `t2 → 2t`, or keeps all four rules with left sides `f1, f2, t0, t1`. For every integer N ≥ 0, the checked quadratic bounds are ⌊N²/4⌋ ≤ Dₛ(N) ≤ 801N(N+1). Every nonempty linear case satisfies ⌊N/2⌋ ≤ Dₛ(N) ≤ 104N. The bound 801N(N+1) holds for every proper subsystem. In particular all eleven single deletions have quadratic growth.

Lean verifies the rule test, upper and lower bounds, coverage of the enumeration and subset counts. The verifier compiles 45 modules on Lean 4.36.0 with trust zero and warnings as errors, checks 13 named axiom reports, and runs an independent finite control on literal rewrite schedules.

Yolcu, Aaronson and Heule proved termination after each single deletion. Kobayashi’s adjacent commutation gives a quadratic lower witness for either commuting rule. The other lower construction specializes binary–ternary conversion tiles to the nonzero residues modulo five. Equality of normalization lengths for a one-step diamond is classical. [Yolcu–Aaronson–Heule, §4.3](https://d-nb.info/1304874818/34#page=28) · [Kobayashi, Example 1.1](https://www.kurims.kyoto-u.ac.jp/~kyodo/kokyuroku/contents/pdf/1712-19.pdf#page=2) · [Cook–Stérin–Woods](https://doi.org/10.4230/LIPIcs.DNA.27.8) · [Zantema, Lemma 1](https://arxiv.org/pdf/1204.5545#page=2)

The literature comparison covers the original system, standard results on string-rewriting complexity and direct base conversion. It does not cover every citing paper or search arbitrary renamings of competition benchmarks.

For the full system, Nashida studied natural and arctic matrix interpretations, Kadyrbekov and Kadirbekov treated low-dimensional natural-affine interpretations with both dynamic rules strict, and Valbuena studied two-dimensional nonnegative real-affine maps with a diagonal lower bound. [Nashida](https://doi.org/10.5281/zenodo.23397105) · [Kadyrbekov–Kadirbekov](https://doi.org/10.5281/zenodo.22098492) · [Valbuena](https://doi.org/10.5281/zenodo.23025885)

Termination of the full eleven-rule system and the Collatz conjecture remain open. This result gives no step toward resolving either question.

Erno Pirinen directed the investigation. OpenAI GPT-6.2 Astra and OpenAI GPT-6.2 Sol developed the finite rule-language arguments, the bounds for arbitrary schedules, the middle-rule weights, the rectangular lower witnesses and their Lean proofs. Anthropic Claude Opus independently replayed the source and compared the classification with exhaustive longest paths for all 2,047 proper subsets on words through length seven. Anthropic Claude Fable independently checked the eleven single-deletion columns on words through length nine. These proofs and checks used AI systems.

In the extracted source directory, run `bash verify.sh lean` with official Lean 4.36.0, Python 3, Bash and GNU coreutils. The verifier starts with empty Lean object storage. The source manifest and expected replay output are included.

## Research collaboration

If a result here strikes you as worth pursuing, I’d welcome an independent check, a reference I should know about, or a collaboration to develop it for a peer-reviewed journal. Please tell me which paper you read and what caught your attention.

[Contact Erno](https://ernopirinen.com/contact/)

## Identify the result

The signed source commit is `755809f44f4cb7994e475ecd6812113d6f2cc82f`. The signed tag object is `3f23d81d79ff84cba164090371fdeab0c84ea0af`. [Pinned source](https://github.com/eprnn/collatz-certificates/tree/755809f44f4cb7994e475ecd6812113d6f2cc82f/subsystem-complexity) · [Release](https://github.com/eprnn/collatz-certificates/releases/tag/v1.6.0)

- `SHA256SUMS` has SHA-256 `d04e0950196f91e1da6795e2339b90a83d93cacff6ee948757739856b937746a`. [Pinned file](https://github.com/eprnn/collatz-certificates/blob/755809f44f4cb7994e475ecd6812113d6f2cc82f/SHA256SUMS)
- `subsystem-complexity/SHA256SUMS` has SHA-256 `ff822e8bd3b963bfd7e906960dc016ca9c3a09565cbcc39a4321beba4f83ffaf`. [Pinned file](https://github.com/eprnn/collatz-certificates/blob/755809f44f4cb7994e475ecd6812113d6f2cc82f/subsystem-complexity/SHA256SUMS)
- `subsystem-complexity/REPLAY.txt` has SHA-256 `a2ff1dc535439769d41902823ed32e5fe58ae276db3ad6284def045c89502cf9`. [Pinned file](https://github.com/eprnn/collatz-certificates/blob/755809f44f4cb7994e475ecd6812113d6f2cc82f/subsystem-complexity/REPLAY.txt)
- `collatz-subsystem-complexity-lean436.zip` has SHA-256 `c536080a2513f05112543af6f2cb1a951233aa23fe17f5eaca914ce78423bc64`. [Release asset](https://github.com/eprnn/collatz-certificates/releases/download/v1.6.0/collatz-subsystem-complexity-lean436.zip)

Previous finding [000072](https://github.com/eprnn/research-provenance/blob/7f9c7339d2a950038d2c6fe60806aa075446d740/records/openings/000072/manifest.md) has commitment `1ca31b417e77253682741785fbf462ef03749a805c57d5b16d1aeb717c97fb58`.
