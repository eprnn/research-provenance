# Collatz certificates v1.12.0, finding 000079

In the original eleven-rule mixed-base Collatz system T, evaluate words from right to left, so I(ab)(x) = I_a(I_b(x)). Choose either binary block ft or tf, where f represents zero and t one. Its map g is respectively I_f ∘ I_t or I_t ∘ I_f. Suppose fixed integers K ≥ 0 and d > 0 satisfy gᴷ(x) ≤ gᴷ⁺ᵈ(x) for every state x. Either block on its own suffices. Under the order and weak-orientation hypotheses below, no rule of T is uniformly strict. A well-quasi-order alone is outside this right-to-left result.

Let X be nonempty. The weak relation ≤ on X is reflexive and transitive. A second relation ≺ satisfies a ≺ b ⇒ ¬(b ≤ a). Each of the seven symbol maps preserves both relations. Every rule u → v is weakly oriented, meaning I(v)(p) ≤ I(u)(p) for every p in X. Uniform strictness of that rule would mean I(v)(p) ≺ I(u)(p) for every p. The conclusion has one negated universal for each of the eleven rules. The state at which strictness fails may depend on the rule.

A second theorem gives a concrete sufficient condition using the single digit t. On ℕ × A × ℕ, let A be a nonempty preorder. Compare the three coordinates componentwise for the weak relation. For the strict relation require a strictly smaller first coordinate and weak comparisons in the other two. All symbol maps preserve both relations and all eleven rules are weakly oriented. Suppose some B ≥ 0 bounds the last coordinate of I_t(p) for every p. Applying I_t strictly decreases each positive last coordinate and weakly increases the middle coordinate at every state. Then no rule is uniformly strict. After B + 1 applications the last coordinate is zero, and preservation of the strict relation implies that I_t weakly increases the first coordinate. The single-digit comparison follows with K = B + 1 and d = 1.

The endpoint words for ft are L (ft)ⁿ 0 w R and L (ft)ⁿ⁺ʰᵈ 0 w R. For tf they are L f (tf)ⁿ 1 w R and L f (tf)ⁿ⁺ʰᵈ 1 w R. Here 0 and 1 are ternary symbols, w is the same binary suffix at both endpoints, and the leading f in the second pair is a binary zero. For every n ≥ 10 and d > 0 the construction gives h > 0 and a suffix w such that for each of the eleven rules there is a path between the two endpoints containing that rule. A carry sweep converts the source to a binary word. The last odd sweep stops at the target ternary digit and fR → R removes the trailing binary zeros. Taking n = K + 10 places the assumed comparison inside the common word context. A uniformly strict marked rule then contradicts compatibility of the two relations.

The main theorems are `SolMixedComparison.no_uniform_rule` and `SolTFiniteContraction.no_uniform_rule`. The alternating words and their marked paths are formalized in `SolMixedPrefix.word` and `SolMixedMarked.allrules`. Lean checks both interpretation obstructions and the witness construction. The bundle includes the single-digit theorem `SolTPumpBridge.no_uniform_rule` used for the product corollary.

For plain T the unrestricted question about strict rules on a general well-quasi-ordered carrier remains open. Termination of the full system and the Collatz conjecture both remain open. These interpretation results give no step toward proving convergence.

Yolcu, Aaronson and Heule introduced this mixed-base presentation and proved termination for every proper subsystem. For the full system, Nashida proved obstructions for natural and arctic matrix interpretations in both directions. Kadyrbekov and Kadirbekov studied one- and two-dimensional natural-affine interpretations requiring both dynamic rules to be strict. Valbuena studied two-dimensional nonnegative real-affine maps with a diagonal lower bound. The comparison here concerns these named works. [Yolcu–Aaronson–Heule](https://d-nb.info/1304874818/34) · [Nashida](https://doi.org/10.5281/zenodo.23397105) · [Kadyrbekov–Kadirbekov](https://doi.org/10.5281/zenodo.22098492) · [Valbuena](https://doi.org/10.5281/zenodo.23025885)

Erno Pirinen directed the investigation. OpenAI GPT-6.2 Sol developed and formalized the binary-one and alternating constructions and the bounded-contraction corollary. OpenAI GPT-6.2 Astra developed the earlier arithmetic and marked-path proofs used here, including the right-to-left comparison for the digit f. Anthropic Claude Opus independently rebuilt the proofs and inspected the statements of `SolMixedComparison.no_uniform_rule` and `SolTFiniteContraction.no_uniform_rule`. These proofs and checks used AI systems. [Arithmetic foundation](https://github.com/eprnn/collatz-certificates/releases/tag/v1.1.0) · [Right-to-left foundation](https://github.com/eprnn/collatz-certificates/releases/tag/v1.2.0)

With official Lean 4.36.0, Bash, Python 3 and GNU sha256sum, run `bash verify.sh lean` from the extracted directory. The verifier rebuilds all 20 modules from source and checks 13 axiom reports. The source manifest and expected transcript are included.

## Research collaboration

If a result here strikes you as worth pursuing, I’d welcome an independent check, a reference I should know about, or a collaboration to develop it for a peer-reviewed journal. Please tell me which paper you read and what caught your attention.

[Contact Erno](https://ernopirinen.com/contact/)

## Identify the result

The signed source commit is `64f47685e83aec6e006ec9ec4405b0bc0d5261a9`. The signed tag object is `3d341d3c3a5ce0f9b183d2e3991eac6825264dbb`. [Pinned source](https://github.com/eprnn/collatz-certificates/tree/64f47685e83aec6e006ec9ec4405b0bc0d5261a9/alternating-pumps) · [Release](https://github.com/eprnn/collatz-certificates/releases/tag/v1.12.0)

- `SHA256SUMS` has SHA-256 `ad5909cb4dedf157fcab27f3bd6be241c537e0ac2c7938c217294fdd8513f514`. [Pinned file](https://github.com/eprnn/collatz-certificates/blob/64f47685e83aec6e006ec9ec4405b0bc0d5261a9/SHA256SUMS)
- `alternating-pumps/SHA256SUMS` has SHA-256 `ff29ed44a04f613bc8ed3a87217f567a26c56dbafa791788d77b8d28cd8216b9`. [Pinned file](https://github.com/eprnn/collatz-certificates/blob/64f47685e83aec6e006ec9ec4405b0bc0d5261a9/alternating-pumps/SHA256SUMS)
- `alternating-pumps/REPLAY.txt` has SHA-256 `97212a0701d5de0597e4c1087877f51ecc5032ef49ba41c54395b4b220a69189`. [Pinned file](https://github.com/eprnn/collatz-certificates/blob/64f47685e83aec6e006ec9ec4405b0bc0d5261a9/alternating-pumps/REPLAY.txt)
- `collatz-alternating-pumps-lean436.zip` has SHA-256 `d57d563f5140c117563942e9d801176cb1e8353279aa17ec1a6261affa827cf9`. [Release asset](https://github.com/eprnn/collatz-certificates/releases/download/v1.12.0/collatz-alternating-pumps-lean436.zip)

The previous release is [v1.11.0](https://github.com/eprnn/collatz-certificates/releases/tag/v1.11.0). Its signed source commit is [e7d056a0427e91853f272c3d2505cb7b07984db7](https://github.com/eprnn/collatz-certificates/commit/e7d056a0427e91853f272c3d2505cb7b07984db7). Previous finding [000078](https://github.com/eprnn/research-provenance/blob/530a58b16273f0d5f60c3b87cd9c85080cbdca56/records/openings/000078/manifest.md) has commitment `757124db6fc43de602510b8cecdd94e6dc47bb3d2b16171ddbc404cff73fdf91`.
