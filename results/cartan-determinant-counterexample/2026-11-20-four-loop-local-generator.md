# Four-loop local generator with determinant −1 and a doubling syzygy

20 November 2026. Construction and predicted recurrence: /root. QPA replay: /root/transport. Scope: the commutative algebra and modules below over GF(2), verified computationally with qpa-rust 0.2.1. The syzygy consequences follow from the checked right approximations.

Write J=(x₀,x₁,x₂,x₃). The local commutative algebra Z has J⁴=0, xᵢxᵢ₊₁=xᵢ₊₂³ with subscripts modulo four, and x₀x₂=x₁x₃=0. The replay presents Z over the one-vertex path algebra with four loops, imposing all commutators and the 35 sorted quartic monomials. It uses checked QPA right matrix modules, with row vectors. Put Tᵢ=Z/Jⁱ. The modules L₁,L₂ are cyclic of dimension two, with top-to-socle coefficient forms (1,1,0,0) and (0,0,1,1), respectively. Form M=T₂⊕T₃⊕T₄⊕L₁⊕L₂. The radical-layer dimensions of Z are (1,4,4,4).

In the displayed summand order QPA gives the following source-row matrix of Hom dimensions.

    5  8   8  2  2
    5  9  12  2  2
    5  9  13  2  2
    4  4   4  2  1
    4  4   4  1  2

Its determinant is −1. All summands have one-dimensional top, so their endomorphism rings are local with residue GF(2). The distinct regular truncations and two nonisomorphic length-two modules therefore give the basic projective list for the ordinary endomorphism algebra. Its Cartan matrix is the displayed matrix up to the sidedness transpose.

Let f:L₁⊕L₂→k be the sum of the top maps and K its kernel. QPA checks that K has a generator e and two independent radical basis elements r₁,r₂ with (ex₀,ex₁,ex₂,ex₃)=(r₁,r₁,r₂,r₂). Write F=Hom_Z(M,−), valued in right End_Z(M)-modules under precomposition. The image ranks below list the five coordinates of the induced Hom map, in the same order as the matrix.

| Map | Kernel | Target Hom dimensions | Induced image ranks |
|---|---|---|---|
| L₁⊕L₂→k | K | (1,1,1,1,1) | (1,1,1,1,1) |
| T₂→K | k² | (3,3,3,2,2) | (3,3,3,2,2) |
| T₂→L₁ | k³ | (2,2,2,2,1) | (2,2,2,1,1) |
| T₂→L₂ | k³ | (2,2,2,1,2) | (2,2,2,1,1) |

Each of the four maps is surjective and QPA right-minimal. For rank-nullity the replay independently obtains the source and kernel Hom dimensions from QPA. It also checks directly from basis maps that every induced diagonal endomorphism in the last two images kills the simple top. The codimension-one diagonal and full off-diagonal coordinates therefore give exactly rad F(Lᵢ). These calculations only use the indicated ordinary algebra and relative maps.

Applying F to the first two epimorphisms gives projective covers with kernels F(K) and F(k)², respectively. Indeed Hom from an add(M) source identifies with Hom from its representable projective by Yoneda, so right minimality is preserved. Hence Ω²F(k)≅F(k)² and Ω²ⁿF(k)≅F(k)^(2ⁿ). These are all nonzero terms of minimal resolutions. For the simple top S_(Lᵢ) of F(Lᵢ), the last two maps give Ω² S_(Lᵢ)≅F(k)³. Thus the ordinary endomorphism algebra has infinite global dimension.

Replay from the repository root:

    uv run python tools/research_preflight.py --profile qpa
    uv run python experiments/cartan-determinant-counterexample/four_loop_local_generator.py > data/cartan-determinant-counterexample/2026-11-20-four-loop-local-generator.json

The replay is deterministic, with CPython 3.12.11, qpa-rust 0.2.1 and SymPy 1.14.0. The JSON output has SHA-256 `9f80401e15ec6f20a99484cd339f7924b390c6455e1fe1313e55194fff0860e7`. The preflight passed the GF(5) truncated-algebra smoke test.

## Incompatible pairs of cyclic modules

A separate deterministic integer replay by /root/dg enumerates the labeled dimension bounds derived in the [two-summand proof](../../threads/cartan-determinant-counterexample/notes/2026-11-20-044720-two-arbitrary-cyclic-additions-to-the-four-axis-negative-unit.md). It treats one line-mapping and one line-avoiding module with incompatible higher coordinates. Among 584 coordinate-spanned profiles the Schur determinant ranges from −17 to 0, and among 320 remaining profiles from −18 to 0. Each class contains eight zero cases. The enumeration bounds all possible dimensions over arbitrary fields; some allowed dimension choices may have no module realization.

    uv run python experiments/cartan-determinant-counterexample/incompatible_cyclic_pair_schur.py > data/cartan-determinant-counterexample/2026-11-20-incompatible-cyclic-pair-schur.json

This second replay uses CPython 3.12.11 and integer arithmetic. The output SHA-256 is `2796294d4b357bdd032dbcd9acfae6f7118c8c32baf9b85ad387b277b2f9533a`.
