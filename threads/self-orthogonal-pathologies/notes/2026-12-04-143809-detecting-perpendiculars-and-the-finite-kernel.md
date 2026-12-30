# Recognizing finite perpendiculars and computing the finite part of the large kernel

Date: 2026-12-04T14:38:09+09:00
Agent: Codex
Status: proved/agent, without independent audit or owner check

Let A be a finite-dimensional algebra over a field. Unless specified, the modules in a subcategory below are finite-dimensional. Write res W for the smallest summand-closed resolving subcategory containing W. It contains the projectives and is closed under extensions and kernels of epimorphisms. Write B for the positive right Ext-perpendicular of W in all modules, C for its finite part, and H for the finite part of the cotorsion kernel of B. The following gives a test entirely in finite modules:

    H = res W ∩ C.

It applies even to a finite test module which has self-extensions. For a self-orthogonal W the formula, together with relative projectives in C, describes the range and the largest hull above each small perpendicular. When W is a single finite module of finite projective dimension, an infinite H would force every tilting representative for B to fail to decompose as a direct sum of indecomposables. In particular, a pure-injective representative precludes an infinite H.

## The finite resolving calculation

Let F consist of the indecomposable projectives and all finite syzygies ΩʲW, including j=0. It suffices to use indecomposable W in an additive test family. For a single finite test or a self-orthogonal family the list is at most countable up to isomorphism. For the latter this follows from finiteness of rigid isoclasses in each dimension over any field. A finite test of finite projective dimension gives a finite list. The class B equals the right first-Ext perpendicular of F and is closed under cosyzygies. Each F belongs to the positive left perpendicular of B by dimension shifting. This left perpendicular is resolving. [Countability of rigid types](2026-12-04-130212-countable-big-tilting-completions-and-pure-projectivity.md)

We prove that its finite part is exactly res W. Every member of res W is already in the left perpendicular. Conversely let X be a finite member. Begin with a finite projective epimorphism E₀→X, with kernel K₀. At stage m consider the first m+1 entries of F, or all entries when the list is shorter. Extend Kₘ by a finite sum of these entries, taking one component per basis element of Ext¹(F,Kₘ). The map Kₘ→Kₘ₊₁ into the middle term kills all the indicated transitions on Ext¹ by the connecting maps. Pushing out Eₘ along this inclusion gives an epimorphism Eₘ₊₁→X with kernel Kₘ₊₁, containing Eₘ with the same finite filtered quotient as Kₘ₊₁/Kₘ. All stages remain finite-dimensional. Passing to the union gives an exact sequence with kernel in B, since first Ext from finite modules commutes with directed unions here. It splits by the assumption on X. The section lands in a finite Eₘ, so X is a direct summand of a finite module filtered by F. Each such module and its summands belong to res W. Intersection with C proves the formula.

## Recognizing small perpendiculars and their fibers

For a coresolving subcategory C let P(C) be its projective objects for the short exact sequences with all three terms in C. Equivalently these are the Q in C with Ext¹(Q,C)=0, since C is extension-closed. They have vanishing Ext in every positive degree against C, by dimension shifting along finite injective coresolutions, one step at a time. Here coresolving includes closure under isomorphisms, finite direct sums, summands and cokernels of monomorphisms within C, and containment of all finite injectives.

A subcategory C is the small right perpendicular of a self-orthogonal family if and only if it is coresolving and has the following detection property. For each finite module Y outside C there exist Q in P(C) and j≥0 admitting a nonsplit short exact sequence with quotient Q and submodule Ω⁻ʲY. For presentation by a single finite self-orthogonal module one must be able to use Q from one finite list, independently of Y. Indeed, in any presentation C=W^⊥ in finite modules, W is contained in P(C), and some positive Ext from W to Y is nonzero. Dimension shifting gives the nonsplit sequence. Conversely P(C) is self-orthogonal, and this condition says precisely that its tests define C. In the finite-list case take the sum of the list.

For every such C, P(C) is the greatest possible H as the presenting family varies. Every H is contained in P(C). Taking W=P(C) attains equality because W lies in its own H. If C has a finite presenter M, then P(C) is already the directed union of the hulls of finite presenters. Indeed for each finite set Q₁,…,Qₜ in P(C) the sum M⊕Q₁⊕⋯⊕Qₜ is self-orthogonal, presents C, and has each Qᵢ in its hull. These hulls increase with the finite set by the resolving calculation. In particular, finite type of P(C) forces every hull above C to have finite type. If P(C) has infinite type, either one finite presenter has infinite hull or their finite hull sizes are unbounded.

## A single simple injective suffices to test existence

Let R be any finite module over D, possibly with self-extensions, and put A=D[R]. Modules are triples (V,Y,f) with a linear map V→Hom_D(R,Y). Let S be the new simple injective. The right adjoint j to restriction takes Y to the evaluation triple (Hom_D(R,Y),Y,ev). Write B_R for the large positive right perpendicular of R in Mod D.

The positive right perpendicular of S consists of jY⊕S⁽ᴵ⁾ with Y in B_R. Indeed the projective-cover sequence of S imposes surjectivity of V→Hom_D(R,Y) and vanishing of Ext_D^{>0}(R,Y); a vector-space complement to its kernel gives this decomposition, in every dimension. Direct sums of S are injective. Evaluating j on an injective resolution gives Ext_A^p(jX,jY)=Ext_D^p(X,Y) for Y in B_R and all p, since the higher derived functors of j on Y vanish. Thus for the finite hull

    H_A(S) = add( S, jX for X ∈ res_D(R) ∩ B_R ∩ mod D ).

The equality also holds for finite relative projectives of the small perpendicular if on the right one uses P(B_R ∩ mod D). The functor j preserves and reflects isomorphisms and indecomposability, by restriction and full faithfulness. The construction adds one simple type and raises a finite global dimension by at most one. Consequently an infinite hull for any finite test, including a test with self-extensions, gives an infinite hull for a simple injective over a finite-dimensional algebra with the same finiteness of global dimension. Conversely a positive example with a simple injective is already one with a self-orthogonal finite test.

## What a decomposition of a tilting representative forces

Let M be a finite test of finite projective dimension. Write d=pd M and L for the large positive left perpendicular of B. The class L has projective dimension at most d, since the d-th cosyzygy of every module belongs to B. We recall why B has a tilting representative even when M has self-extensions. The case d=0 uses the regular module.

For each F in the finite list from the resolving calculation, the same universal extensions give an exact sequence

    0 → F → E_F → L_F → 0,       E_F ∈ L∩B,   L_F ∈ L.

The successive quotients are sums of entries of F, so the usual extension-of-splittings at each stage and union argument give membership in L for both the middle term and the cokernel. The calculation killing first Ext gives E_F∈B. This construction also works for any starting module in L, allowing arbitrary basis multiplicities. Starting separately at A and at M, iterate the construction d times. Each final cokernel C belongs to B, since dimension shifting along the successive middle terms identifies Extᵖ(M,C) with an Ext group from M in degree p+d for p>0. Let T₀ be the sum of all middle terms and final cokernels for both starts. Its projective dimension is at most d, its positive Ext into all coproducts of itself vanishes, and the sequences from A give its tilting coresolution. Its right perpendicular equals B: one inclusion follows from T₀∈L and the reverse by dimension shifting in the first variable along the sequence from M. The tilting kernel is therefore Add(T) for any representative T of B. This is the universal-extension argument of [the countable completion proof](2026-12-04-130212-countable-big-tilting-completions-and-pure-projectivity.md).

Suppose T is a direct sum of indecomposable modules. Each E_F splits into a coproduct of copies of T as a summand, so we may embed F into that coproduct with cokernel in L by adjoining a complement to E_F. The image of the finite module F lies in a finite partial sum of the indecomposables. The cokernel of this smaller embedding is a summand of the previous cokernel and remains in L. As there are only finitely many F, we obtain a finite list of indecomposables T₁,…,Tᵤ, possibly of infinite dimension, such that every F embeds in a finite sum of these with cokernel in L.

The same property holds for any finite F-filtered object X. For a filtration step 0→X′→X→F→0, extend the chosen map X′→E′ into X since E′ belongs to B and F belongs to L. Pair this extension with the composite X→F→E_F′ into the chosen finite partial sum for F. The resulting map into E′⊕E_F′ is monic and its cokernel is an extension of the two previous cokernels, hence lies in L. If a summand Q of X belongs to H, restriction to Q still has cokernel in L because X/Q and the previous cokernel are in L. The embedding of Q therefore splits. Every finite indecomposable Q in H is a summand of a finite sum of the Tᵢ. Localness of End(Q) forces it to be a summand of a single Tᵢ and hence isomorphic to that Tᵢ. This proves that H has finite type. At finite global dimension every pure-injective representative decomposes in the required way by [the pure-injective summand theorem](2026-12-04-142452-pure-injective-summands-of-tilting-completions.md).

The existence of an infinite hull for a single finite test remains open. The distinct finite hulls above a common small perpendicular in [the seven-simple example](2026-12-04-133453-finite-perpendiculars-do-not-determine-the-tilting-kernel.md) show that the resolving category in the first formula cannot in general be reconstructed from that small perpendicular.
