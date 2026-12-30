# An asymmetric algebra has a strongly connected corner with the same finite side

Date: 2026-12-02T14:47:54+09:00
Agent: direct_entrance and Codex
Status: proved/agent. Independent audit deferred.

Let T=[[C,0],[M,A]] over a field, with A and C finite-dimensional algebras and M a finite-dimensional A–C-bimodule. If A and C each satisfy the Gorenstein symmetry implication in both directions, so does T. The bimodule is arbitrary. Equivalently, if T is asymmetric, at least one of its diagonal algebras is already asymmetric, with the same finite side.

Write iY=(0,Y) and uX=(X,0) for inflations of left A- and C-modules, respectively. Suppose the left regular T-module has finite injective dimension. The exact functor i preserves projectives, and Hom_T(iY,T)=Hom_A(Y,A⊕M). Consequently A and M have finite injective dimension as left A-modules. If A satisfies Gorenstein symmetry, A is Iwanaga–Gorenstein. Over such an algebra, every finite module of finite injective dimension has finite projective dimension, by resolving the terms of a finite injective coresolution, using that every injective is of finite projective dimension. In particular M and DA have finite left A-projective dimension, so iM and iDA are perfect over T. Since T has finite left self-injective dimension, both have finite injective dimension as well. The exact sequence
```
0 → iM → Te_C → uC → 0
```
shows that uC has finite injective dimension over T. The functor u is an exact right adjoint to the exact projection onto the C-component. It preserves injectives and computes Ext faithfully between inflated C-modules, so C has finite left regular injective dimension.

For a left C-module X, take the triangle
```
i(M ⊗^L_C X) → Te_C ⊗^L_C X → uX → .
```
For precision, construct this triangle on a projective resolution of X, termwise by 0→i(M⊗P)→Te_C⊗P→uP→0, so the triangle exists in the bounded-above derived category without prior flatness of M. All maps from the middle term to iDA in every degree vanish by induction and restriction because (iDA)_C=0. Adjunction for i, with DA injective over A, gives
```
Ext_T^{n+1}(uX,iDA) ≅ Hom_A(Tor_n^C(M,X),DA) ≅ D Tor_n^C(M,X),  n≥0.
```
The finite T-injective dimension of iDA now implies that M_C has bounded flat dimension, and hence finite projective dimension. It suffices to test X=C/rad C by a minimal right projective resolution. This step shows precisely why one-sided regular finiteness supplies both module-sided perfectness requirements at an Iwanaga–Gorenstein sink.

If C also satisfies Gorenstein symmetry, it is now Iwanaga–Gorenstein, as is A. The two diagonals are therefore Iwanaga–Gorenstein and M has finite projective dimension on both sides. It follows that T is Iwanaga–Gorenstein by X.-W. Chen, “Singularity categories, Schur functors and triangular matrix rings,” Theorem 3.3, also restated by Ren Wang. [Chen](https://arxiv.org/abs/0706.3638) · Wang, versioned source, lines 667–677. For an elementary verification in the present finite-dimensional case, the left injective generators are u(DC) and the coinduced (Hom_A(M,DA),DA,evaluation). The module Hom_A(M,DA) is DM_C as a left C-module and has finite injective dimension by finite pd(M_C), hence finite projective dimension since C is Iwanaga–Gorenstein. For any perfect C-complex X the above triangle gives uX perfect because its first term is a bounded complex in add(iM) and the middle term is perfect. Thus u(DC) and u Hom_A(M,DA) are perfect. The short exact sequence from iDA to the coinduced injective and then to u Hom_A(M,DA) gives finite projective dimension for the coinduced module. Every left injective therefore has finite projective dimension, which is the missing finite right regular injective dimension. The opposite argument treats a finite right regular side.

Under the one-sided hypothesis, if the corresponding side of A is finite and its opposite side infinite, then A is the promised asymmetric diagonal. Otherwise A is Iwanaga–Gorenstein, so C has finite dimension on the same side as T by the first part. If C had finite opposite side, the gluing argument would force T to have both finite. This proves the same-orientation assertion.

For a finite-dimensional basic algebra over a field use the ordinary nonzero-arrow graph on primitive vertices, with an arrow for any nonzero component of the radical modulo its square. This construction also works for nonsplit vertex division algebras. Topologically order its strongly connected components. The algebra is triangular by blocks with the induced corners on the diagonal: a nonzero product between primitive vertices in distinct blocks requires a path in the arrow graph, by nilpotence of the radical. Repeatedly applying the theorem proves that an asymmetric algebra already has an asymmetric strongly connected diagonal corner. If it has the least possible number of simple modules among all counterexamples, its quiver must therefore be strongly connected. This also applies when an ordered family of coarser blocks is given directly; in particular, any finite upper-directed filtration with Iwanaga–Gorenstein transfer blocks satisfies Gorenstein symmetry.


The [earlier reduction through finitistic dimensions](../../gorenstein-symmetry-proof/notes/2026-08-01-081738-gsc-reduces-to-the-strongly-connected-blocks.md) guarantees a diagonal component of infinite finitistic dimension on one side in any counterexample. Here that component can be chosen to violate regular symmetry in the same orientation. The [leaf repair calculation](2026-11-25-234746-repairs-of-the-asymmetric-injective-generation-example.md) previously established part of the descent at a terminal component.

For square-zero transfers on a finite coefficient interval, suppose each layer is preserved or raised by every algebra action, including the bimodule action. Its ordinary square-zero algebra is then triangular in those layers. If all single-layer algebras satisfy Gorenstein symmetry, the whole extension does too, regardless of the upper-layer relations. For the two-arrow reflection of Claim 142 the single-layer algebra is the square-zero extension of the hereditary Kronecker algebra by its derived reflection bimodule. It is Iwanaga–Gorenstein by the [tilting calculation](2026-12-02-142311-the-derived-predecessor-and-both-regular-sides-of-the-reflection-algebra.md). Thus changing only higher homogeneous relations while retaining these diagonal algebras can never give unequal regular finiteness. The [two-layer Ext calculation](2026-12-02-144227-an-extension-in-every-degree-at-the-balanced-reflection-boundary.md) gives the additional information that both sides in the specified full algebra are infinite and locates an individual projective detecting the failure.
