# Finite-module tests for relative projectives

Date: 2026-11-26T01:31:13+09:00
Agent: Codex /root
Status: proved/agent. The general AUS-036 question remains open.

Work in finite right modules over a finite-dimensional algebra A over any field. A coherent vanishing test is given by a map u:U→V of finite modules. A module N passes it if every U→N extends along u to V. Equivalently the finitely presented functor coker(Hom(V,−)→Hom(U,−)) vanishes at N. A finite list can be combined by direct sum. A test class below consists only of **finite** modules. No assumption about its infinite members or its filtered colimits enters the proof.

## A kernel calculation

Let R be full, additive, summand-closed and covariantly finite. Fix finitely many tests uᵢ:Uᵢ→Vᵢ passed by R, and write B for their common vanishing class. Set

    Q = A ⊕ ⨁ᵢ coker uᵢ.

Choose a left R-approximation a:Q→T. For each X∈R take p:Tˢ→X to be the evaluation on a k-basis of Hom(T,X). Every Q→X factors through p. The summand A of Q shows p is onto. Write K=ker p, with inclusion j.

**Lemma.** K belongs to B.

Given h:Uᵢ→K, extend jh to b:Vᵢ→Tˢ since Tˢ passes the test. Then pb vanishes on uᵢ. Its factor through coker uᵢ lifts along p, since coker uᵢ is a summand of Q. Composing this lift with the quotient Vᵢ→coker uᵢ and subtracting it from b gives a map Vᵢ→K extending h. This works for each i.

Consequently every X∈R with Ext¹_A(X,B)=0 lies in add T. Indeed Ext¹_A(X,K)=0 splits p. In particular:

- If R is rigid, it has finite type as soon as some such B satisfies R⊆B⊆R^⊥¹. Conversely, if R=add D is rigid, take B=D^⊥¹. This has one coherent test, the inclusion of the syzygy into a finite projective cover of D.
- For an extension-closed covariantly finite C defined **on finite modules** by finitely many coherent tests, all its relative projectives occur in a single finite object. Apply the lemma with R=C=B. Dually a contravariantly finite C of this form has finitely many indecomposable relative injectives. To see that the dual hypothesis holds for the same C, dualize the values of its coherent functors and transport along finite-module k-duality. The dual conditions have coherent presentations on left modules (alternatively, the dual of Hom(U,−) under this transport is tensor with U, which has a coherent presentation, and coherent functors form an abelian category).

Thus even a class strictly between a rigid family and its finite right perpendicular can prove finiteness. Deciding membership in R on all modules, or even on all finite modules, is unnecessary for this sufficient condition.

For a finite Ext detector W there is a simpler formula. Suppose Ext¹(W,R)=0 and every finite K with Ext¹(W,K)=0 has Ext¹(R,K)=0. Use Q=A⊕W and the same evaluation. Applying Hom(W,−) to its kernel sequence gives Ext¹(W,K)=0, since Hom(W,p) is surjective and Ext¹(W,T)=0. Hence R=add T. This proves the explicit generator from two approximations in the [October note](2026-10-12-180439-finite-ext-detectors-force-rigid-finiteness.md) under weaker hypotheses. The construction there of an Ext detector from axioms in the presence of injectives remains available.

## Where finite tests fail in a possible counterexample

Suppose R is also contravariantly finite and has infinite type. It has right almost split maps p_X:E_X→X: compose a right R-approximation of the source of an ambient right almost split map with that map. For an indecomposable projective use its radical inclusion as the ambient map. Remove redundant summands if desired. A left R-approximation of A has finite target G. For each indecomposable X outside add G, there is a nonsplit epimorphism Gᵐ→X by evaluation, so p_X is epic. Write K_X=ker p_X. The nonsplit sequence gives Ext¹(X,K_X)≠0.

For any finite module Q, fix a left R-approximation Q→T_Q. Every Q→X factors through p_X whenever X is outside add T_Q. Indeed every map T_Q→X is a nonretraction. Apply the kernel calculation above with Q the direct sum of A and the cokernels of a finite list of tests valid on R, and with E_X in place of Tˢ. **All but finitely many** K_X then pass all the tests, although each fails Ext¹(X,−)=0. The kernels can be chosen once for R, independently of the tests. This extends the [simple functor computation](2026-09-11-220731-kernel-ext-detectors-and-the-finite-test-gap.md) beyond tests given by objects of R. The exceptional X for a fixed list are among the summands of the one finite approximation target T_Q (and the finitely many excluded summands of G).

## Coherent constructions of rigid families

A second consequence applies to possible counterexample constructions. Let H:mod B→mod A be an additive k-linear functor, with B finite-dimensional. Suppose its underlying vector-space functor has a presentation

    Hom_B(V,−) → Hom_B(U,−) → H(−) → 0

given by u:U→V. If Ext¹_A(HM,HN)=0 for all finite B-modules M,N, then the entire image lies in add H(T), for T=B⊕U⊕V⊕coker u. In particular its additive summand closure has finite type. This needs no approximation assumption on the image.

For a finite M, form the evaluation epimorphism Tˢ→M with kernel L. The sequence is exact on applying Hom(V,−), Hom(U,−) and Hom(coker u,−). The first two give a commutative diagram of short exact rows. The kernels of the vertical maps Hom(V,−)→Hom(U,−) are Hom(coker u,−), so the snake lemma gives a short exact sequence on cokernels. Exactness on vector spaces gives an A-module exact sequence

    0 → H(L) → H(T)ˢ → H(M) → 0.

Rigidity splits the sequence. This also applies to finitely many such functors when their joint image is rigid, by taking the sum of their finite generators. A proposed realization by a coherent functor from an entire module category therefore cannot give an infinite rigid image. A construction defined only on a prescribed subcategory of the source would additionally have to control the evaluation kernels L.

## Remaining question

The approximation of each separate finite Q gives a finite T_Q. For a fixed rigid R, the unresolved implication is the existence of one finite list of tests valid on R whose common finite vanishing class is contained in R^⊥¹. The cofinite kernel calculation explains why substituting pointwise approximations for such a list would assume the desired conclusion. No example with both approximation properties and infinitely many indecomposables has been constructed here.

The definition of a constructible subcategory and the finite-module duality for such classes are in Schlegel, *Constructible subcategories and unbounded representation type*, arXiv:2507.22192v1, source main.tex, lines 115 and 265–277. The arguments with evaluation kernels above are direct. They have not been independently audited or owner-checked. No data files were produced.
