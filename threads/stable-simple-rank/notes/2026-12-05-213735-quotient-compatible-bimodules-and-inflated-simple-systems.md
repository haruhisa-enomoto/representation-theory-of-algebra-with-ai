# Quotient-compatible stable equivalences and inflated simple systems

Date: 2026-12-05T21:37:35+09:00
Agent: Codex /root/socletransfer
Status: proved/agent, without independent or owner review.

## When projective corrections isolate the old vertices

Let Ã, B̃ be split basic finite-dimensional algebras with quotients A=Ã/I and B=B̃/J. Let X be an Ã–B̃ bimodule and Y a B̃–Ã bimodule giving a stable equivalence of Morita type, with XY=Ã⊕P̃ and YX=B̃⊕Q̃. Tensor products over the common middle algebra are suppressed. If X and Y send every inflated module to an inflated module on the other side, then IX⊆XJ and JY⊆YI, by applying the functors to the regular quotient modules. Equality of these ideals on a kernel is stronger than this hypothesis.

The two inclusions imply I(XY)⊆(XY)I, hence IP̃⊆P̃I. Thus for every external projective summand Ãe⊗fÃ of P̃ whose right vertex f survives in A, one has Ie=0. In fact, after projecting to that summand the inclusion reads
[
  Ieotimes fÃ subseteq Ãeotimes fI.
]
The proper inclusion fI⊊fÃ allows us to apply a linear functional that vanishes on fI but not on f. The analogous assertion holds for Q̃. If IX=XJ and JY=YI, the reverse inclusions give fI=0 as well whenever the left vertex e survives. This applies to arbitrary ideals, including new-vertex ideals and central nilpotent ideals.

Under the equalities, X̄=X/XJ and Ȳ=Y/YI give the quotient Morita-type equivalence and its projective errors are the two-sided reductions of P̃,Q̃. This follows by reducing the displayed tensor decompositions on both outer sides and moving the middle ideal across one tensor factor. Each reduced external summand is Aē⊗f̄A, nonzero exactly when both vertices survive. Consequently, if the errors for the quotient pair involve every old vertex among their left and right projective factors, then Ie=eI=0 for the sum e of all surviving primitive lifts in Ã. Since 1−e belongs to I, the cross spaces (1−e)Ãe and eÃ(1−e) vanish. The natural quotient eÃe→A is an isomorphism and A is a direct-factor algebra of Ã. The same conclusion holds for B. In particular a nilpotent thickening satisfying these hypotheses is trivial.

For a reduced biadjoint Morita-type equivalence of split selfinjective algebras, disjointness of the transported simple system and the original simple system forces both external supports to be full. If P⊗S=0 for a simple S, then GF(S)=S. The functor G is exact and faithful on objects since FG contains the identity, so F(S) has length one. Thus every simple occurs at the right of an external summand of P. Biadjunction makes the error endofunctor selfadjoint by cancellation of the regular bimodule. Its right adjoint exchanges the two external projective factors up to the Nakayama permutation, which yields full left support. Each simple match on the inverse side would give a match on the forward side (in stable categories), so the same reasoning applies to Q. This is an obstruction to quotient-compatible marked lifts of an unaligned pair with no restriction on the number of vertices or dimension.

Liu and Xi, *Constructions of stable equivalences of Morita type for finite-dimensional algebras, I*, Theorem 4.1, construct lifts for certain square-zero ideals annihilated by the projective corrections (https://www.wemath.cn/~ccxi/Papers/Articles/mstable1.pdf). The necessity proved above works for arbitrary lifted kernels satisfying the quotient compatibility.

## An inflated generating system is the ordinary simple system

Let Λ be a finite-dimensional selfinjective algebra and I a two-sided ideal contained in its radical. Put D=Λ/I. Suppose
[
  {xin Λ:Ix=0}subseteq I.
]
Inflation identifies mod D with a full subcategory of the stable category of Λ: the image of a morphism from an inflated module into Λ lies in the displayed annihilator, and every map from Λ to an inflated module kills I. Taking sums and summands proves this vanishing for every projective middle term. In particular every nonzero inflated module has no projective Λ-summand.

Suppose X is a finite generating simple-minded system in stmod Λ, and every member has an inflated projective-free representative. By the observation above the representatives form an ordinary semibrick in mod D, hence in mod Λ. Write W=Filt_Λ(X) for their ordinary extension closure. For any semibrick in a finite length category this category is wide and summand closed, and its simples are precisely the displayed representatives. One elementary proof compares maps between two filtered objects by induction, using that every nonzero map between the factors must be an isomorphism; kernels, images, and cokernels of all maps between filtered objects again have filtrations by the same factors.

The stable image of W is closed under extensions: a triangle with ends lifted to W is represented by a short exact sequence with those ends in mod Λ, using the Frobenius identification of Ext¹. It is also closed under stable retracts: any nonprojective indecomposable summand in the stable category occurs as an ordinary summand of the same module by Krull–Schmidt. Therefore every nonprojective simple Λ-module belongs to W. Under the annihilator hypothesis there are no projective simples because all simples are inflated; hence W contains every simple and equals mod Λ. Its simple set is both X and the ordinary simple set. The conclusion in fact follows for any generating system which has ordinary semibrick representatives when Λ has no projective simples. The annihilator makes the ordinary semibrick hypothesis automatic for inflated representatives.

In particular this applies to Λ=B⊗H with H any split local nonsemisimple Frobenius algebra and I=B⊗rad H. The annihilator is B⊗soc H and is contained in I. Thus even a lift that compares inflated simple modules only up to projective summands, provided their images are again represented by inflated modules and form a generating system, must match them individually with ordinary simples. A marked non-Morita equivalence between split selfinjective algebras cannot be lifted over these coefficient algebras in this manner if its image system is unaligned. No statement is made about unmarked lifts or images which acquire nontrivial radical action from H.
