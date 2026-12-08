# Collatz certificates v1.11.0, finding 000078

In the original eleven-rule mixed-base Collatz system T, evaluate words from right to left, so I(ab)(x) = I_a(I_b(x)). Write g = Iₜ for the map interpreting the binary digit one. Suppose there are fixed integers K ≥ 0 and d > 0 such that gᴷ(x) ≤ gᴷ⁺ᵈ(x) for every state x, where the exponents denote iteration. Under the order and weak-orientation hypotheses below, no rule of T is uniformly strict. A well-quasi-order alone is outside this right-to-left result.

Let X be nonempty. The weak relation ≤ on X is reflexive and transitive. A second relation ≺ satisfies a ≺ b ⇒ ¬(b ≤ a). Each of the seven symbol maps preserves both relations. Every rule u → v is weakly oriented, meaning I(v)(p) ≤ I(u)(p) for every p in X. Uniform strictness of that rule would mean I(v)(p) ≺ I(u)(p) for every p. The conclusion has one negated universal for each of the eleven rules. The state at which strictness fails may depend on the rule.

The proof chooses i = K + 10 and constructs two closed words L tⁱ w R and L tⁱ⁺ʰᵈ w R, with h > 0 and exactly the same binary suffix w. For each of the eleven rules there is a rewrite path between these same endpoints with a distinguished occurrence of that rule. The odd sweeps after 1, 2 and 5 odd shortcut steps account for the six internal and three left-boundary rules. Odd and even steps supply the two right-boundary rules. Interpreting the common suffix at any state gives one input to the assumed iterate comparison. Weak monotonicity extends that comparison forward between the endpoints. Uniform strictness of the marked rule would give a strict comparison on its occurrence, incompatible with the reverse weak comparison obtained from the two parts of the path.

The main theorem is `SolTPumpBridge.no_uniform_rule`. Its arithmetic lift and rule-by-rule marked paths are formalized in `SolTPumpLift.tOrbitFromGaps` and `SolTPumpCoverage.marked_ones_block`. Lean checks the interpretation obstruction and these witness constructions.

For plain T the unrestricted question about strict rules on a general well-quasi-ordered carrier remains open. Termination of the full system and the Collatz conjecture both remain open. These interpretation results give no step toward proving convergence.

Yolcu, Aaronson and Heule introduced this mixed-base presentation and proved termination for every proper subsystem. For the full system, Nashida proved obstructions for natural and arctic matrix interpretations in both directions. Kadyrbekov and Kadirbekov studied one- and two-dimensional natural-affine interpretations requiring both dynamic rules to be strict. Valbuena studied two-dimensional nonnegative real-affine maps with a diagonal lower bound. The comparison here concerns these named works. [Yolcu–Aaronson–Heule](https://d-nb.info/1304874818/34) · [Nashida](https://doi.org/10.5281/zenodo.23397105) · [Kadyrbekov–Kadirbekov](https://doi.org/10.5281/zenodo.22098492) · [Valbuena](https://doi.org/10.5281/zenodo.23025885)

Erno Pirinen directed the investigation. OpenAI GPT-6.2 Sol developed and formalized the binary-one construction. OpenAI GPT-6.2 Astra developed the earlier arithmetic and marked-path proofs used here, including the right-to-left comparison for the digit f. Anthropic Claude Opus independently rebuilt the proofs and inspected the statement of `SolTPumpBridge.no_uniform_rule`. These proofs and checks used AI systems. [Arithmetic foundation](https://github.com/eprnn/collatz-certificates/releases/tag/v1.1.0) · [Right-to-left foundation](https://github.com/eprnn/collatz-certificates/releases/tag/v1.2.0)

With official Lean 4.36.0, Bash, Python 3 and GNU sha256sum, run `bash verify.sh lean` from the extracted directory. The verifier rebuilds all 14 modules from source and checks 6 axiom reports. The source manifest and expected transcript are included.

## Research collaboration

If a result here strikes you as worth pursuing, I’d welcome an independent check, a reference I should know about, or a collaboration to develop it for a peer-reviewed journal. Please tell me which paper you read and what caught your attention.

[Contact Erno](https://ernopirinen.com/contact/)

## Identify the result

The signed source commit is `e7d056a0427e91853f272c3d2505cb7b07984db7`. The signed tag object is `ea27940106e40e04290fca45df3a2d6d21c20d2f`. [Pinned source](https://github.com/eprnn/collatz-certificates/tree/e7d056a0427e91853f272c3d2505cb7b07984db7/t-pump) · [Release](https://github.com/eprnn/collatz-certificates/releases/tag/v1.11.0)

- `SHA256SUMS` has SHA-256 `7cf0324d8825c466293cead36e5ececcc0f733e1cbca5e5b2782ec4138006387`. [Pinned file](https://github.com/eprnn/collatz-certificates/blob/e7d056a0427e91853f272c3d2505cb7b07984db7/SHA256SUMS)
- `t-pump/SHA256SUMS` has SHA-256 `0ef415a6577ce596898e49f783964f84572f8ae20cbf726430318677bc841cfa`. [Pinned file](https://github.com/eprnn/collatz-certificates/blob/e7d056a0427e91853f272c3d2505cb7b07984db7/t-pump/SHA256SUMS)
- `t-pump/REPLAY.txt` has SHA-256 `cd49bae48e5f2268ee407332a13c35f6dd26129854c1e81ad28a3c70d0b8c6ef`. [Pinned file](https://github.com/eprnn/collatz-certificates/blob/e7d056a0427e91853f272c3d2505cb7b07984db7/t-pump/REPLAY.txt)
- `collatz-t-pump-lean436.zip` has SHA-256 `473b4c81bcab3bfc66551091cf121dc9fe5b6bb0c4d411a8628742f423099e23`. [Release asset](https://github.com/eprnn/collatz-certificates/releases/download/v1.11.0/collatz-t-pump-lean436.zip)

The previous release is [v1.10.0](https://github.com/eprnn/collatz-certificates/releases/tag/v1.10.0). Its signed source commit is [e6126bf3226e5052cb5d7374146ea69ac9244e7c](https://github.com/eprnn/collatz-certificates/commit/e6126bf3226e5052cb5d7374146ea69ac9244e7c). Previous finding [000077](https://github.com/eprnn/research-provenance/blob/a86db546f84cba1531c63e8854530e213379f5ac/records/openings/000077/manifest.md) has commitment `39e312a9601915a6b51b69404a07adc3ec09561c52557de1e16bd5ba26d26543`.
