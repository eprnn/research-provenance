# Collatz certificates v1.9.0, finding 000076

Delete the single rule `tR → 2R` from the original eleven-rule mixed-base Collatz system of Yolcu, Aaronson and Heule. For every integer N ≥ 0, the maximum D(N) counts individual literal rewrites from any word of **at most N symbols**, over every finite schedule and endpoint. Put m = max(N−1, 0). Then D(N) is the sum of the binary lengths of 2·3ʲ−1 for 0 ≤ j < m. For N ≥ 3 every maximizing starting word has exactly N symbols, begins with L, and has only ternary digits after L. In particular every winner has no right marker R.

    D(N) = Σ_{j=0}^{m−1} bit_length(2·3ʲ−1) = Σ_{j=0}^{m−1} (1+⌈j log₂3⌉).

An empty sum is zero. At N = 0 the only word is empty. At N = 1 all eight words allowed by the cap have height zero. At N = 2 the maximum is one and its ten maximizing starts are exactly the left sides of the ten retained rules. For every N ≥ 1, L followed by m copies of the ternary digit 2 attains the maximum. At N = 2 through 9 the respective maxima are 1, 4, 9, 15, 23, 32, 43 and 56.

    T₀ = 1,     Tⱼ₊₁ = 3 max(Tⱼ, 2^⌊log₂(2·3ʲ−1)⌋).

For N ≥ 3, write m = N−1. For each integer v with Tₘ ≤ v < 2·3ᵐ, write v in base three and replace its leading 1 with L, retaining the remaining m digits including any zeros. These are precisely the maximizing words, each appearing once. Their number is **2·3ᵐ−Tₘ**. This counts starting words. D(N) counts literal rewrite steps in a schedule. Two maximizing words may have different ordered traces of left-boundary rules. At N = 3, for example, L10 and L20 both take four steps to normalize and start with different left-boundary rules.

The integer maximum, attainment, interval characterization and tie count are checked in Lean. From the ceiling sum one obtains D(N) = (log₂3/2)N² + O(N), since the combined rounding error is O(N). This real asymptotic evaluation is a mathematical deduction. Termination of the full eleven-rule system and the Collatz conjecture remain open. This deletion result gives no step toward resolving either question.

Yolcu, Aaronson and Heule proved termination after each single deletion. Their archive contains a certificate for this deletion. Lean Assurance Lab’s “The boundary trace of mixed-base Collatz conversion” determines the ordered left-boundary trace for finite pure conversions and describes when distinct ternary inputs share a trace. The maximizing interval here is characterized by prefix bit lengths and may contain different traces. The literature comparison covers these sources. It does not cover every citing paper or anonymously renamed benchmark. [Yolcu–Aaronson–Heule, §4.3](https://d-nb.info/1304874818/34#page=28) · [Deletion certificate 02](https://github.com/emreyolcu/rewriting-collatz/blob/8a4dfda60f97a6d33ff0a24fdfa7a172d4bec340/proofs/collatz-T-02.log) · [Lean Assurance Lab, rStation paper 234](https://rstation.ai/problems/collatz/papers/234)

For the full system, Nashida studied natural and arctic matrix interpretations, Kadyrbekov and Kadirbekov studied one- and two-dimensional natural-affine interpretations with both dynamic rules strict, and Valbuena studied two-dimensional nonnegative real-affine maps under a diagonal lower bound. [Nashida](https://doi.org/10.5281/zenodo.23397105) · [Kadyrbekov–Kadirbekov](https://doi.org/10.5281/zenodo.22098492) · [Valbuena](https://doi.org/10.5281/zenodo.23025885)

Erno Pirinen directed the investigation. OpenAI GPT-6.2 Astra and OpenAI GPT-6.2 Sol developed the conversion and boundary estimates, the unrestricted maximum, the interval enumeration and the Lean proofs and literal controls. Anthropic Claude Opus independently rebuilt all 47 Lean sources and inspected the all-size bound and the structural condition on any starting word attaining it. Opus’s statement inspection covered `TRGlobal.all_sizes` and `TRGlobal.sharp`. The interval and counting lemmas passed the kernel replay. Anthropic Claude Fable independently evaluated the formula through N = 9 and compared it with a pre-existing exhaustive deletion table. These proofs and checks used AI systems.

With official Lean 4.36.0, Python 3, Bash and GNU sha256sum, run `bash verify.sh lean` from the extracted source directory. The verifier builds 47 modules in fresh object storage with `--trust=0 -DwarningAsError=true`, checks seven theorem axiom reports, and runs an independent literal control. The control follows every available rewrite on all 137,257 inputs through length six (228,499 distinct reachable words) and compares the complete sets of winning inputs with the interval. The source manifest and expected transcript are included.

## Research collaboration

If a result here strikes you as worth pursuing, I’d welcome an independent check, a reference I should know about, or a collaboration to develop it for a peer-reviewed journal. Please tell me which paper you read and what caught your attention.

[Contact Erno](https://ernopirinen.com/contact/)

## Identify the result

The signed source commit is `4b1d156267aa8aa8516357c5553538674f592427`. The signed tag object is `304b99ef39bf1af9630033e54da810489c36588d`. [Pinned source](https://github.com/eprnn/collatz-certificates/tree/4b1d156267aa8aa8516357c5553538674f592427/tr-exact-global) · [Release](https://github.com/eprnn/collatz-certificates/releases/tag/v1.9.0)

- `SHA256SUMS` has SHA-256 `2d10782203626bda80f7a7d6a65e5f4b283511510794d29c51a704ba25823648`. [Pinned file](https://github.com/eprnn/collatz-certificates/blob/4b1d156267aa8aa8516357c5553538674f592427/SHA256SUMS)
- `tr-exact-global/SHA256SUMS` has SHA-256 `8fc6c73c4e291bb900eae060b61ca51c47989d1222442c7b8d7d18c09ab43428`. [Pinned file](https://github.com/eprnn/collatz-certificates/blob/4b1d156267aa8aa8516357c5553538674f592427/tr-exact-global/SHA256SUMS)
- `tr-exact-global/REPLAY.txt` has SHA-256 `82c8516df11e3fa85e92467f92481defe8306cf886fe19f86b48658ede8ad0a2`. [Pinned file](https://github.com/eprnn/collatz-certificates/blob/4b1d156267aa8aa8516357c5553538674f592427/tr-exact-global/REPLAY.txt)
- `collatz-tr-exact-global-lean436.zip` has SHA-256 `d60631fef04ce4f92b600d7b19e8f70d8c624616040ed051388335e2b04ac4a7`. [Release asset](https://github.com/eprnn/collatz-certificates/releases/download/v1.9.0/collatz-tr-exact-global-lean436.zip)

Previous finding [000075](https://github.com/eprnn/research-provenance/blob/9c67b783d67c51fc6a684e26c1eaca79a3ebad7b/records/openings/000075/manifest.md) has commitment `b3facb290c028b18e1bf6cd6b5c540c07e939217f667d878ae724a3ff13ca385`.
