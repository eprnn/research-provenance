# Collatz certificates v1.2.0, finding 000069

This opening identifies release v1.2.0 at commit `bec4fa1917f771d8cb0ef79cf549c37b3282423d`. [Release v1.2.0](https://github.com/eprnn/collatz-certificates/releases/tag/v1.2.0) · [Pinned source](https://github.com/eprnn/collatz-certificates/tree/bec4fa1917f771d8cb0ef79cf549c37b3282423d) · [Proof and verification instructions](https://github.com/eprnn/collatz-certificates/blob/bec4fa1917f771d8cb0ef79cf549c37b3282423d/rl-poly/README.md)

On the original eleven-rule mixed-base system T of Yolcu, Aaronson and Heule, evaluate the last written letter first, as in their standard composition convention. The carrier is a finite-dimensional vector of natural numbers with componentwise weak order. Only the binary-zero symbol f must have polynomial coordinates with nonnegative integer coefficients. The six other symbol maps are arbitrary subject to the same preservation conditions as f. Every symbol preserves both the weak comparison and the chosen strict comparison, and a strict comparison excludes the reverse weak comparison. If all eleven rules are weak at every argument, no individual rule is strict at every argument. This obstructs a direct relative rule-removal step under these assumptions.

The unrestricted well-quasi-order question for the original system T remains open. The earlier arbitrary well-quasi-order theorem applies to the reversed system. Universal Collatz convergence also remains open.

- Repository checksum manifest SHA-256 `e1fb2fab731f0273f0239457d7418ca432993fd524a43426965ae3fb2b7bc459`. [Repository SHA256SUMS](https://github.com/eprnn/collatz-certificates/blob/bec4fa1917f771d8cb0ef79cf549c37b3282423d/SHA256SUMS)
- wqo-lr/SHA256SUMS SHA-256 `8d5aa0f470d6adc657bd134b33bc34087186f2a7f69cf369f31f00d180b8eb04`. [Package manifest](https://github.com/eprnn/collatz-certificates/blob/bec4fa1917f771d8cb0ef79cf549c37b3282423d/wqo-lr/SHA256SUMS)
- rl-poly/SHA256SUMS SHA-256 `74c129ae5bbcb528947d68f18ce352a42fc164e2fd9ce527f6d1dc37f87f8e78`. [Package manifest](https://github.com/eprnn/collatz-certificates/blob/bec4fa1917f771d8cb0ef79cf549c37b3282423d/rl-poly/SHA256SUMS)
- Fifteen predecessor Lean modules, SHA-256 `5df518467a8a2880c09a69b7e4e9a1fc8be4be138bfb7c08157dfcb9e588b0d9` over sorted package-relative checksum rows.
- Seven additional Lean modules, SHA-256 `eb2861983102ba4acdd245684bcb75bc46b431539bb1f0e18dbcb9710791c787` over sorted package-relative checksum rows.
- All twenty-two Lean modules, SHA-256 `926743712631caebbad3d9812a232535a2fc1a880a94c334d83a73a655bc989b` over sorted repository-relative checksum rows. Each row consists of the SHA-256, two spaces, the path and one newline.
