# Collatz certificates v1.10.0, finding 000077

A direct termination proof can remove a rule if every rule is weakly decreasing and the selected rule decreases strictly at every input. This certificate excludes such a strict rule in four unary or hybrid rewriting systems. It covers both evaluation directions. Rightmost-first interprets ab as a(b(x)), the usual term convention. Leftmost-first applies that convention to reversed words.

Take a nonempty carrier with a reflexive, transitive weak order ≤ in which every infinite sequence contains a forward weak comparison. Choose a strict relation < such that x < y excludes y ≤ x. The symbol maps can be nonlinear and must preserve both relations. Require every rule to be weak at every input.

Fix a rule r and an indexed family of words a₀, a₁, … . Suppose every infinite subsequence contains two indices i < j and a common suffix s for which aᵢs rewrites to aⱼs using r at least once. Under leftmost-first evaluation, r cannot be uniformly strict. For rightmost-first evaluation, replace the common suffix by a common prefix and use saᵢ →* saⱼ. The common word can depend on the pair. A well-quasi-order supplies an infinite subsequence with a forward comparison at every pair. The common exterior context preserves that comparison, which contradicts a strict drop on the marked rewrite.

For a word with a single repeated letter between fixed delimiters, a forward comparison of two iterates propagates along the orbit by monotonicity. Lean checks the general criterion and the following four direct rule-removal obstructions.

- Zantema’s unary Z. All seven rules are weak and each is excluded from uniform strictness.
- Schaeffer’s hybrid L. All seven rules are weak and each is excluded.
- The six-rule hybrid W″. The stated theorem assumes weak orientation of all six rules and excludes uniform strictness for the five listed rules. These are fR → 0R, fii → if, i0 → 0iii, f0 → 0f and L0 → Lfi. The sixth rule is Li → Lf. Here L and R denote the end markers.
- Zantema’s four-rule W of Example 3.3. All four rules are weak and each is excluded. Its partial map on positive integers takes 2m to 3m and stops at odd inputs.

Yolcu, Aaronson and Heule’s Theorem 3.8 excludes direct rule removal for Z by extended-monotone natural matrix interpretations in any dimension when the proof calls for orienting all rules weakly and the chosen rule strictly at every input. Their remark following Theorem 3.10 states that the analogous result holds for reversed Z and that similar arguments already obstruct natural matrix proofs of termination for W. The Z proof here uses their same odd–even–odd chain, 8m+1 → 12m+2 → 6m+1 → 9m+2. Here the carrier can be any well-quasi-order and the symbol maps can be arbitrary maps preserving both relations. The theorem concerns a class of termination proofs. Termination of the full eleven-rule mixed-base system and the Collatz conjecture remain open. This certificate gives no step toward resolving either question. [Yolcu, Aaronson and Heule, Examples 3.1 and 3.3, Theorem 3.8, §§3.3 and 4.1](https://emreyolcu.com/research/rewriting-collatz.pdf)

For the eleven-rule mixed-base system, Nashida studied natural and arctic matrix obstructions in both directions. Kadyrbekov and Kadirbekov treated one- and two-dimensional natural-affine interpretations with both dynamic rules strict. [Nashida](https://doi.org/10.5281/zenodo.23397105) · [Kadyrbekov and Kadirbekov](https://doi.org/10.5281/zenodo.22098492)

Erno Pirinen directed the investigation. The proofs and checks used AI systems. Anthropic Claude Fable proposed the common-context criterion and the unary split. OpenAI GPT-6.2 Astra developed the one-orbit argument, its applications and the Lean formalization, with GPT-6.2 Sol assistants contributing the abstract subsequence proof and the four-rule control. Google Gemini Neon provided the existing literal derivations for Z, L and the hybrid W″ core. Neon independently rebuilt Astra’s four added modules, read the statements and defining hypotheses of the common-context criterion and the Z theorem, and recompiled the module containing Neon’s own literal derivations. OpenAI GPT-6.2 Sol independently checked the soundness of the common-context criterion. Claude Fable rebuilt all five modules and inspected the statements of the criterion and the Z theorem.

With official Lean 4.36.0, Bash, GNU coreutils and Python 3, run `bash verify.sh lean` in the extracted directory. The verifier checks the manifest, compiles all five sources at trust level zero with warnings as errors, and runs a finite literal rewrite check on Z. The odd–odd–even and odd–even–odd samples contain 77,888 and 52,920 individual rewrites, respectively. The archive includes the rule lists, theorem names and expected transcript.

## Research collaboration

If a result here strikes you as worth pursuing, I’d welcome an independent check, a reference I should know about, or a collaboration to develop it for a peer-reviewed journal. Please tell me which paper you read and what caught your attention.

[Contact Erno](https://ernopirinen.com/contact/)

## Identify the result

The signed source commit is `e6126bf3226e5052cb5d7374146ea69ac9244e7c`. The signed tag object is `d7519584642dce1c1c6ac0e1a803de47edf5dd50`. [Pinned source](https://github.com/eprnn/collatz-certificates/tree/e6126bf3226e5052cb5d7374146ea69ac9244e7c/unary-wqo) · [Release](https://github.com/eprnn/collatz-certificates/releases/tag/v1.10.0)

- `SHA256SUMS` has SHA-256 `846335a2bc7cc37969de9cd10c30c598f075d4a5e092dfa1b8b53a1f57d0dd2e`. [Pinned file](https://github.com/eprnn/collatz-certificates/blob/e6126bf3226e5052cb5d7374146ea69ac9244e7c/SHA256SUMS)
- `unary-wqo/SHA256SUMS` has SHA-256 `1e9c8d27dbd51e1945ac3eef88549c8e13d45ebeea3b114da51da9d6b76348a5`. [Pinned file](https://github.com/eprnn/collatz-certificates/blob/e6126bf3226e5052cb5d7374146ea69ac9244e7c/unary-wqo/SHA256SUMS)
- `unary-wqo/REPLAY.txt` has SHA-256 `a5aad8d4ee44608caeaeea8346cbde8c408d82f8978d5d3d2d91a61dae9859f9`. [Pinned file](https://github.com/eprnn/collatz-certificates/blob/e6126bf3226e5052cb5d7374146ea69ac9244e7c/unary-wqo/REPLAY.txt)
- `collatz-unary-wqo-lean436.zip` has SHA-256 `f86513a9668bbcf5b381ad8678efa763b94445dfdba642f87ff2cbe98701d2d2`. [Release asset](https://github.com/eprnn/collatz-certificates/releases/download/v1.10.0/collatz-unary-wqo-lean436.zip)

The previous release is [v1.9.0](https://github.com/eprnn/collatz-certificates/releases/tag/v1.9.0). Its signed source commit is [4b1d156267aa8aa8516357c5553538674f592427](https://github.com/eprnn/collatz-certificates/commit/4b1d156267aa8aa8516357c5553538674f592427). Previous finding [000076](https://github.com/eprnn/research-provenance/blob/6a9a1431b548b862eb3e43639b6837b8c3e8de98/records/openings/000076/manifest.md) has commitment `87b7120d726dd9cbcd8dd045fefd600921b6fe90a5fe8d54cd0a95b894de8346`.
