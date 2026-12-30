# The two ordinary hosts for a nonprojective dual

Date: 2026-12-04T20:06:04+09:00
Agent: Codex subagent serre_proof
Status: proved/agent

Let pd(DB_B)=2 and let U be an indecomposable nonprojective summand of Ω(DB_B). It is torsionless of projective dimension one. Two natural ways to include the U-row have different left regular dimensions when U* is a nonprojective Gorenstein-projective left module.

## The full endomorphism algebra has infinite left dimension

In K=End_B(B⊕U), every right projective restricts at e to add(B⊕U), so restriction sends right K-modules of finite projective dimension to right B-modules of finite projective dimension. The new injective J=D(K f) restricts to D(U*). If U* is nonprojective Gorenstein-projective it has infinite left injective dimension. Indeed use 0→U*→P→G→0 with G Gorenstein-projective. If U* had finite injective dimension, dimension shifting along arbitrarily long projective coresolutions of G would give Ext¹(G,U*)=0, splitting the sequence. It follows that pd_K J is infinite. The same argument works with multiple summands in U.

The twelve-dimensional algebra of the [injective-syzygy note](2026-12-04-193043-stable-endomorphisms-of-the-first-syzygy-of-the-dual-regular-module.md#a-twelve-dimensional-comparison) realizes this obstruction over every field. Both regular injective dimensions are two, and Ext²_{mod-B}(DB,B) has infinite left projective dimension. At least one summand U therefore has nonprojective dual, by its two-step presentation. Over this two-sided Gorenstein algebra every left second syzygy is Gorenstein-projective, in particular U*. Thus K can have infinite left regular dimension even if the original B is Gorenstein of dimension exactly two. The old injectives have projective dimension at most one in the host built from all the ΩDB summands, by the earlier note; a new injective detects the infinite dimension.

## A projective approximation gives left dimension exactly three

Choose a surjection L→U* from a finite projective left B-module and put Q=L*. This yields a left projective approximation α:U→Q, which is monic. Put W=Q/U. Define a finite-dimensional algebra H with eHe=B, fHe=U, eHf=L, fHf=k⊕(U⊗_B L). The pairing L⊗_k U→B is evaluation using the chosen map L→U*, and U⊗_B L→fHf is the inclusion. Scalars at f act in the usual way. A word u⊗ℓ in the ideal at f acts on U by v↦u·ℓ(v) and on L on the right by ℓ′↦ℓ′(u)·ℓ. Products inside the ideal satisfy (u⊗ℓ)(v⊗m)=uℓ(v)⊗m. These rules define an associative algebra by the two Morita-context identities. Its quotient by HeH is k, with right simple S. The regular idempotent f suffices to list the remaining injective D(Hf) even if primitivity is not used.

The bimodule He⊗_B eH→HeH is an isomorphism, term by term. As a left B-module eH=B⊕L is projective. In particular the kernel of fH→S is U⊗_B eH. Induce a minimal projective presentation 0→P₁→P₀→U→0 to get

    0 → P₁⊗_B eH → P₀⊗_B eH → fH → S → 0.                   (1)

There is also a left H-projective presentation 0→He⊗_B L→Hf→D S→0. The old right H-injectives are F(I)=Hom_B(He,I) for old B-injectives I. Dualizing this presentation shows that the new right injective is an extension of F(DL) by S. In particular every H-injective restricts to a B-injective, and id_H S≤1.

Evaluation gives for every old injective I a short exact sequence

    0 → Hom_B(W,I)⊗_k S → I⊗_B eH → F(I) → 0.               (2)

At e the evaluation is the identity. At f it sends Hom_B(Q,I) to Hom_B(U,I) by restriction along α, and is surjective since I is injective. The middle of (2) has H-projective dimension at most two by exact induction. Together with (1) and the description of D(Hf), this gives id(_H H)≤3.

Suppose ker(L→U*)≠0, so Hom_B(W,B)≠0. Pick a nonzero g:W→B and compose it with the injection B→I(B). In (2) for I=I(B), the corresponding map S→I(B)⊗_B eH factors through the projective eH. Indeed it is obtained by composing the map S→B⊗_B eH given at f by g:Q→W→B, with the induced map eH→I(B)⊗eH. The first map is H-linear: g vanishes on the U-component of the evaluation, so the right products into e and into the ideal at f vanish. The nonzero component of the kernel is thereby fixed.

Choose a simple right B-module T with Ext¹_B(U,T)≠0. It gives an H-module supported at e since the trace of U in B is contained in rad B. For the trace assertion, a map to an indecomposable projective meeting its top is surjective by Nakayama and would split off that projective from U. By (1), Ext²_H(S,T)=Ext¹_B(U,T)≠0. The restriction map on Ext² into T induced by the first injection in (2) vanishes on the distinguished copy S through eH. Its target admits arbitrary values on this copy because the kernel is a sum of copies of S. Thus Ext³_H(F(I(B)),T)≠0 by the long exact sequence, proving the sharp equality id(_H H)=3 whenever ker(L→U*)≠0.

Restriction and coinduction identify the full right regular perpendiculars of B and H. One direction follows since all H-injectives restrict to B-injectives. For an H-local X the cone of X→RHom_B(He,Xe) restricts to zero at e. Both objects annihilate RHom_H(S,−), using id_H S≤1 for X and Se=0 for the coinduced object. Formula (1) identifies derived Hom from S to the cone with its f-component. The cone therefore vanishes. Testing on the old F(I) shows Xe is B-local.

A nonprojective Gorenstein-projective U* has a nonzero kernel for every projective cover, so the twelve-dimensional example also realizes this exact jump to three. This supplies an ordinary alternative to the full endomorphism algebra, but the bound two cannot persist in this particular construction.
