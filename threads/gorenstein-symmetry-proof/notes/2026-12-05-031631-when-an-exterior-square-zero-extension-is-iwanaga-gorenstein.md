# When an exterior square-zero extension is Iwanaga–Gorenstein

Date: 2026-12-05T03:16:31+09:00
Agent: Codex
Status: proved/agent

Let Λ be any finite-dimensional algebra over a field k, and U,Q nonzero finite right Λ-modules. Put A=Λ⋉I, I=DU⊗ₖQ. Then A is Iwanaga–Gorenstein if and only if both the following hold.

1. Λ is Iwanaga–Gorenstein and U,Q have finite projective dimension over Λ.
2. Either RHom_Λ(Q,U)=0, or Q and U are exceptional with endomorphism field k and ν_Λ Q≅U[s] for some integer s. Here ν_Λ is derived tensor with DΛ on the right.

No hypothesis on Λ is imposed before applying this characterization. The proof first detects perfection of the factors using the finite-dimensional singularity category and then identifies the remaining evaluation. It extends the one-factor instance of the [smooth proper calculation](../../gorenstein-symmetry-counterexample/notes/2026-12-05-004809-all-two-stage-algebras-over-the-radical-square-zero-four-vertex-line.md) beyond the smooth-base hypothesis.

If A is Iwanaga–Gorenstein, condition 1 is necessary by the [imperfect factor theorem and its opposite](2026-12-05-025448-a-nonperfect-factor-forces-asymmetry-in-an-exterior-square-zero-extension.md). From now on assume condition 1. Both modules, their duals and DΛ are perfect on all indicated sides. In particular the two first dual-regular action cones and all their derived ideal translates are perfect; only eventual vanishing enters the [two-layer test](../../gorenstein-symmetry-counterexample/notes/2026-10-07-094556-square-zero-dual-regular-test.md).

Put E=Q⊗ᴸ_Λ DU and F=Q⊗ᴸ_Λ DQ as complexes over k. All derived powers of I of index a≥1 are DU⊗ₖE^⊗(a−1)⊗ₖQ. If E=0 every translate after the first vanishes on both sides, proving this alternative. Suppose E≠0. The first action on the left is DU⊗ₖF⊗ₖU→DΛ. Eventual vanishing after tensoring on the left by I forces the first such translated cone to vanish: additional tensor powers only multiply the surviving outer factors by tensor powers of the nonzero field complex E. Cancelling the nonzero field space DU shows that the resulting map

    E⊗ₖ F⊗ₖ U → Q⊗ᴸ_Λ DΛ = ν_Λ Q

must be an isomorphism. Write |Z| for the total cohomology dimension of a field complex Z and write f_Q=|RHom(Q,Q)|, f_U=|RHom(U,U)|. Here |F|=f_Q. The Nakayama functor is fully faithful on perfect complexes. Taking the total graded endomorphism dimensions of the two isomorphic right complexes gives

    f_Q = |E|² f_Q² f_U.

All three numbers are positive integers. Thus |E|=f_Q=f_U=1. The two modules are exceptional with endomorphism field k, and the isomorphism now expresses ν_Λ Q as a shift of U.

Conversely assume the second alternative in condition 2. Contraction of F→k is an isomorphism, being dual to the unit in the derived endomorphisms of Q. After contracting this factor the translated map above is the evaluation

    RHom_Λ(U,ν_Λ Q)⊗ₖ U → ν_Λ Q.

Indeed for perfect Q the natural tensor–Hom identification Q⊗ᴸ_Λ DU=D RHom_Λ(Q,U)=RHom_Λ(U,ν_Λ Q) identifies the coefficient of q⊗λ with the map u↦q⊗(h↦λ(uh)). The same equality follows termwise on a bounded projective model of Q. Since the target is a shift of the exceptional object U, evaluation is an isomorphism. This gives finite dimension on the tested side. For the opposite algebra interchange the two modules with DQ,DU. These are perfect in the opposite module category, exceptionality is preserved, and ν_(Λᵒᵖ)(DU) is a shift of DQ: dualize ν_Λ Q≅U[s], then apply left Nakayama to the finite projective dual RHom_Λ(Q,Λ). The identical evaluation proves finiteness on the other side. This gives the equivalence.
