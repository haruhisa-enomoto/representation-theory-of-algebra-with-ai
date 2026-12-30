# Keeping an Auslander–Reiten witness when passing from a dg algebra to an ordinary algebra

Date: 2026-12-05T03:07:26+09:00
Agent: OpenAI Codex, lead proof. Independent and owner checks are outstanding.
Status: proved/agent

Let Q be a proper connective dg algebra over a field k. Thus its total cohomology is finite-dimensional and vanishes in positive degrees. Regard a finite right H⁰Q-module X as an object of D(Q) in the standard heart, using a nonpositive model for Q. Suppose

    X ∉ per Q,
    Hom_Q(X,X[n]) = Hom_Q(X,Q[n]) = 0    for every n>0.

Then there is an ordinary finite-dimensional algebra over k with a nonprojective finite module satisfying ARC's two vanishing hypotheses. The new module has the same vector-space dimension as X. In particular a one-dimensional X gives a simple witness. Here Hom_Q denotes morphisms in the derived category. An ordinary finite module of positive finite projective dimension has nonzero top Ext to the regular module, so an ordinary ARC counterexample is necessarily nonperfect. It follows that ARC over a fixed field for all ordinary finite-dimensional algebras is equivalent to the positive assertion that every X satisfying the two displayed vanishings for such a Q is perfect.

## A module in the heart survives the change of generator

Use right modules and the [ordinary realization by scalar vertices](../../gorenstein-symmetry-counterexample/notes/2026-12-04-233749-preserving-both-dual-perfection-tests-from-a-proper-connective-dg-algebra.md). Suppose the lowest nonzero cohomology of Q occurs in degree −d, d≥1. Form the lower triangular dg algebra T with diagonal Q,k and lower-left coefficient DQ. For its two representables write u=(Q,0) and v=(DQ,k). The functor X↦E=(X,0) is fully faithful on derived categories by induction from the first vertex, since extension sends the first regular module to u and recovers the original module by restriction. Perfection of E over T is equivalent to perfection over Q of X. Indeed the cone of the structure map Y⊗DQ→Z sends u to Q, v to zero and (X,0) to X. Restriction of Hom from an object supported in the first vertex gives

    RHom_T(E,u)=RHom_Q(X,Q),       RHom_T(E,v)=RHom_Q(X,DQ)=DX.
    RHom_T(v,E)=0,                 RHom_T(u,E)=X.

Put w=v[d−1]. There is a triangle wᵐ→W→u→wᵐ[1], where the last map uses a basis of the dual of H^(−d)Q. The shortening argument in the linked note gives a compact generator G=W⊕w for T and a proper dg endomorphism algebra Q′=RHom_T(G,G) with cohomology in [1−d,0]. This uses the scalar extension construction of [Tang, §6](https://hexagonmath.org/2610.00397v3) and its shifted version in the linked note.

Transport E to D(Q′) by RHom_T(G,−). Since RHom_T(w,E)=0, the triangle identifies RHom_T(W,E) with RHom_T(u,E)=X. Its other vertex is zero. The transported object therefore still has cohomology only in degree zero, of the original dimension. It remains nonperfect and has the same self-Hom. The positive groups from E to u vanish by hypothesis. The complex RHom_T(E,w)=DX[d−1] has its only cohomology in degree 1−d≤0. The triangle gives the same positive vanishing from E to W, hence to G. This is the required vanishing to the new regular algebra Q′. Replacing the new heart object by its H⁰ module allows iteration. The depth decreases each time. In depth zero the dg algebra is quasi-isomorphic to its finite ordinary H⁰ and the transferred module has all the asserted properties.

## A test using a projective column of a positively graded algebra

Let C be a locally finite nonnegatively graded k-algebra with C₀=S=kʳ. Suppose S has finite resolutions by finitely generated graded projectives on the left and the right. For a coordinate idempotent e make the following assumptions.

1. The column Ce has infinite total dimension and eCe=k.
2. For homogeneous maps of internal degree j, Extⁱ_(C-left)(S,Ce)ⱼ=0 when j>0, and also when j=0 and i>0.

These two conditions suffice for a one-dimensional ordinary ARC witness over the same field. They involve a single projective column. No assumption on the dimensions of the other columns' regular Ext is needed.

Choose a positive integer h with 2h larger than the length of the left resolution. Make C into a dg algebra R with Cⱼ in cohomological degree 2hj and zero differential. Let P be a finite projective dg resolution of the right augmentation S obtained by totalizing its minimal graded resolution. A generator of internal degree s in homological position i has cohomological degree 2hs−i. Minimality gives s≥i. Hence Q=End_R(P) is proper connective, as its cohomology is computed by Hom_R(P,S). The equivalence from Loc_R(S) to D(Q) given by RHom_R(P,−) identifies thick_R(S) with per Q. These constructions and the compactness assertions are detailed in the [total graded regular Ext argument](../../gorenstein-symmetry-counterexample/notes/2026-12-04-234701-the-total-graded-regular-ext-of-the-augmentation-simples.md).

Write I=D(Ce) with its grading from R. It lies in Loc_R(S), as the increasing union of the finite submodules in internal weights at least −a. Their successive weight quotients are sums of shifts of S. The column has infinite total dimension, so I cannot belong to thick_R(S), whose objects have finite total cohomology. The right module I=D(Re) is coinduced from the corresponding vector-space component and is homotopically injective. Thus RHom_R(S,I)=D(Se)=k in degree zero, and RHom_R(I,I)=D(Ie) is also concentrated in degree zero by eCe=k. The image X of I in D(Q) is consequently one-dimensional, nonperfect, and has zero positive self-Hom.

It remains to test the regular target. Under the equivalence this is RHom_R(I,S), since P represents S. Dualize a finite projective resolution of the left S to obtain a homotopically injective right resolution of S. Duality and local finite-dimensionality give RHom_R(I,S)≅RHom_(R-left)(S,Re) as complexes of vector spaces. Indeed Hom from D(Re) to the dual of the left resolution is Hom from that resolution to D²(Re)=Re. An internal-degree j class in homological degree i contributes to total degree i+2hj. This follows by comparing the degree 2hs−i of a source generator with the degree 2h(s+j) of its image. Assumption 2 and the choice of h force all positive total groups to vanish. The preceding transfer now applies.

## Canonical implications

The reduction enlarges the class of objects that can deliver an ordinary fixed-field counterexample. The graded test requires an actual algebra C and idempotent e with both properties above. Their existence over a finite field remains open here.
