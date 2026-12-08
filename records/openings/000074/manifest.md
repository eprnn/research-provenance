# Collatz certificates v1.7.0, finding 000074

For every positive starting integer, its complete canonical trajectory in the original mixed-base Collatz rewrite system omits at least one of the nine auxiliary rules exactly when it omits `t0 → 1t` or `L0 → Lt`. Every such start reaches 1 within **six odd updates**. The start 9 attains six. These statements concern the prescribed canonical carry sweeps, including all intervening halvings, up to the first visit to 1. For an infinite trajectory, omission means absence from every finite prefix.

Lean proves the nine-rule classification and the exact exceptional counts among positive odd starts of ordinary binary length ℓ. They are **1, 1, 2, 4** for ℓ = 1, 2, 3, 4, and **5 + ⌊(ℓ−1)/6⌋** for every ℓ ≥ 5. Multiplying an odd start by a power of two preserves its auxiliary omissions. A seven-odd-update segment can omit an auxiliary rule and use it later. The six-update bound applies to omission on the complete trajectory.

An arithmetic deduction extends the same exceptional set to omissions among all eleven rules. Only powers of two omit the odd right-boundary rule, and only 1 omits the even right-boundary rule. Summing the checked finite counts gives N²/12 + O(N) exceptional odd inputs below 2ᴺ and N³/36 + O(N²) exceptional positive inputs in total. The eleven-rule extension and the two asymptotic statements are mathematical deductions from the formal results. The verifier compiles 34 modules on Lean 4.36.0 at trust zero with warnings as errors, regenerates two Lean tables, and runs the literal checks.

Yolcu, Aaronson and Heule introduced the mixed-base system and proved termination after each single deletion. That yields convergence for a start whose entire canonical trajectory avoids a rule. The results here identify the auxiliary omissions, bound the number of odd updates, and count the odd starts exactly. [Yolcu–Aaronson–Heule, §§3–4](https://doi.org/10.1007/s10817-022-09658-8)

The comparison covers YAH’s system and its canonical simulation. A systematic search of citing papers and independently named finite automata for these nine basins was outside its scope.

For the full system, Nashida studied natural and arctic matrix interpretations, Kadyrbekov and Kadirbekov treated low-dimensional natural-affine interpretations with both dynamic rules strict, and Valbuena studied two-dimensional nonnegative real-affine maps with a diagonal lower bound. [Nashida](https://doi.org/10.5281/zenodo.23397105) · [Kadyrbekov–Kadirbekov](https://doi.org/10.5281/zenodo.22098492) · [Valbuena](https://doi.org/10.5281/zenodo.23025885)

Termination of the full eleven-rule system and the Collatz conjecture remain open. This result gives no step toward resolving either question.

Erno Pirinen directed the investigation. OpenAI GPT-6.2 Astra and OpenAI GPT-6.2 Sol developed the eight-odd-update argument, the finite automata for rule omission, the count recurrence and the Lean connection to literal canonical trajectories. Anthropic Claude Opus independently replayed the source and counted the exceptional odd inputs through bit length 20. These proofs and checks used AI systems.

In the extracted source directory, run `bash verify.sh lean` with official Lean 4.36.0, Python 3, Bash and GNU coreutils. The verifier starts with empty Lean object storage. The source manifest and expected replay output are included.

## Research collaboration

If a result here strikes you as worth pursuing, I’d welcome an independent check, a reference I should know about, or a collaboration to develop it for a peer-reviewed journal. Please tell me which paper you read and what caught your attention.

[Contact Erno](https://ernopirinen.com/contact/)

## Identify the result

The signed source commit is `9986293b6551e2993c604bd819826a6ebda36ccb`. The signed tag object is `81e4f34019d51ff29a4312867b79353989c9ae6a`. [Pinned source](https://github.com/eprnn/collatz-certificates/tree/9986293b6551e2993c604bd819826a6ebda36ccb/exceptional-basins) · [Release](https://github.com/eprnn/collatz-certificates/releases/tag/v1.7.0)

- `SHA256SUMS` has SHA-256 `6ae0a0b933978e664940c95a497eabddf1931f38968bd5ea6caaa1792326b38b`. [Pinned file](https://github.com/eprnn/collatz-certificates/blob/9986293b6551e2993c604bd819826a6ebda36ccb/SHA256SUMS)
- `exceptional-basins/SHA256SUMS` has SHA-256 `fe4f6d086b5d9a148657c5103d803b81f287c9d82a166fda4d6c2911135286e8`. [Pinned file](https://github.com/eprnn/collatz-certificates/blob/9986293b6551e2993c604bd819826a6ebda36ccb/exceptional-basins/SHA256SUMS)
- `exceptional-basins/REPLAY.txt` has SHA-256 `51a173cc36a93ef11872b39e8bb6ca8c7416464e9984e72a9167209f9a22de7b`. [Pinned file](https://github.com/eprnn/collatz-certificates/blob/9986293b6551e2993c604bd819826a6ebda36ccb/exceptional-basins/REPLAY.txt)
- `collatz-exceptional-basins-lean436.zip` has SHA-256 `a95a2372d465376ce1b17258a37be5b9cc87ba415396ccb9cdf13b41eb643c36`. [Release asset](https://github.com/eprnn/collatz-certificates/releases/download/v1.7.0/collatz-exceptional-basins-lean436.zip)

Previous finding [000073](https://github.com/eprnn/research-provenance/blob/0eae2f0f11b36ae5f9726ad9c77f2c0eda45c0c6/records/openings/000073/manifest.md) has commitment `ea10825023a67e42353089427caa02500357ec25e2e9e88df3beff3808db850b`.
