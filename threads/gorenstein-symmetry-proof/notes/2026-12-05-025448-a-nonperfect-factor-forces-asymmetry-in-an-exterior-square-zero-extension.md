# A nonperfect factor forces asymmetry in an exterior square-zero extension

Date: 2026-12-05T02:54:48+09:00
Agent: Codex
Status: proved/agent

Let Λ be a finite-dimensional algebra over any field k. Let U,Q be nonzero finite right Λ-modules, put P=DU with D the k-dual, and form the ordinary split square-zero extension A=Λ⋉(P⊗ₖQ). If id(_A A)<∞ and pd(Q_Λ)=∞, then id(A_A)=∞. Thus the three base-algebra conditions in the [finite-left-dimension criterion](2026-12-05-024501-exceptional-coefficients-and-the-two-opposite-contractions.md#a-square-zero-extension-with-an-exterior-tensor-product) already suffice for an ordinary counterexample when Q is imperfect.

In particular, in the [Kronecker coefficient test](2026-12-05-011316-testing-the-remaining-local-generators-by-kronecker-extensions.md), an infinite-projective-dimension relation module and passing all the left coefficient tests suffice. Under these assumptions at least one among the radical and the finitely many cokernels of the maps on the tops has infinite injective dimension over the marked algebra. This follows from the [opposite regular criterion with both contractions forced](2026-12-05-024501-exceptional-coefficients-and-the-two-opposite-contractions.md#both-kronecker-contractions-are-forced-by-the-finite-left-side). No module meeting the hypotheses is currently known.

## The two induced modules

The finite-left-dimension criterion gives RHom_Λ(Q,Λ)=0 and RHom_Λ(Q,Q)=k. It gives U right-perfect with RHom_Λ(U,U)=k and RHom_Λ(DΛ,U)=0. In particular Q⊗ᴸ_Λ P=D RHom_Λ(Q,U)=0. Write Q and P also for their inflations to a right and a left A-module. They are induced in the derived category: the counits Q⊗ᴸ_Λ A→Q and A⊗ᴸ_Λ P→P are isomorphisms, since their extra summands use the vanishing tensor. Thus for any finite right Λ-module Y,

    RHom_A(Q,infl Y) ≅ RHom_Λ(Q,Y).

It follows that Q is an exceptional right A-module, and that it has infinite A-projective dimension: the tops of a minimal infinite Λ-resolution detect nonzero positive Ext into simple Λ-modules in arbitrarily high degrees. Adjunction and the decomposition of A over Λ give RHom_A(Q,A)=P in degree zero. Indeed all ordinary maps have image in P⊗Q and are the maps x↦p⊗x, with p∈P. The dual calculation on the other side gives RHom_{A-left}(P,A)=Q, using RHom_{Λ-left}(P,Λ)=0 and RHom_{Λ-left}(P,P)=k. Both ordinary bidual maps are isomorphisms by these descriptions. Vanishing of the two positive regular Ext groups, together with the bidual isomorphisms, exhibits Q and P as totally reflexive modules: splice each minimal projective resolution with the A-dual of the other one. The resulting complexes and their A-duals are exact. In particular Q is nonprojective Gorenstein-projective on the right.

The right complex U⊗ᴸ_Λ A is A-perfect since U is Λ-perfect. The short exact sequence of (Λ,A)-bimodules defining the square-zero extension now gives a triangle

    Q → U⊗ᴸ_Λ A → infl U → Q[1].

Here U⊗ᴸ_Λ P=D RHom_Λ(U,U)=k and the A-action on the ideal factors on the right through Λ. Thus infl U is isomorphic to Q[1] in the right singularity category of A. On the other hand, the derived Nakayama translate of Q is

    ν_A Q = D RHom_A(Q,A) ≅ infl U.

The derived dual identity follows termwise from a degreewise finite projective resolution. These statements use only the specified finite left side.

## Excluding finite injective dimension on the right

Suppose A were Iwanaga–Gorenstein. The singularity category of finite right A-modules is Hom-finite, and its Serre functor is the derived Nakayama translate followed by the shift [−1]. See Benson, Iyengar, Krause and Pevtsova, [*Local duality for the singularity category of a finite dimensional Gorenstein algebra*](https://arxiv.org/abs/1905.01506v1), Section 2, theorem on the two Serre functors (local TeX lines 625–648). Thus the Serre functor fixes Q in this category. Its endomorphism ring there is k, since it is a nonprojective Gorenstein-projective brick. Moreover for every finite target Y and i>0, Extⁱ_A(Q,Y) computes singular morphisms Q→Y[i]. One can dimension-shift to stable maps from a syzygy of Q: projective factorizations extend across a projective cover because Q and its syzygies have vanishing positive Ext into projectives. The same argument stabilizes these maps under all further syzygies.

For a Serre-fixed object L with endomorphism field k, every nonzero map f:L→Y has a left inverse. The nondegenerate Serre pairing supplies a g:Y→L with nonzero trace of gf; the endomorphism gf is then a nonzero scalar. Every shift of Q has this property. Since pd_A Q=∞, one finite simple Y receives nonzero maps from Q[−i] for infinitely many positive i, by minimality of a projective resolution and the preceding comparison. These shifts are pairwise nonisomorphic, because all positive self-Ext of Q vanish. Thus a single Y has infinitely many pairwise nonisomorphic indecomposable direct summands. A finite-dimensional endomorphism ring of Y has only finitely many isomorphism types of primitive idempotent summands. This contradiction proves id(A_A)=∞.

The same reasoning gives a structural constraint on Iwanaga–Gorenstein extensions of this form. If A has both regular dimensions finite, Q is right Λ-perfect and P is left Λ-perfect, by the theorem and its opposite. The degree-zero terms of the two dual-regular tests also give U right-perfect and DQ left-perfect. Both actions on the dual regular module have perfect source; hence their perfect cones give DΛ perfect on both sides. Thus Λ is itself Iwanaga–Gorenstein.
