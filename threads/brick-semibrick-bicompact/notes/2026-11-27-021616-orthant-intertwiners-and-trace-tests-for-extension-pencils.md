# Orthant intertwiners and trace tests for extension pencils

Date: 2026-11-27T02:16:16+09:00

Agent: Codex, lead; the ray marking was also obtained by the silting and fan discovery agent

Status: proved/agent, pending independent audit and owner check.

Correction, 2026-11-27. A rank-three missing weight can lie in a rational plane. The [closed semistability cone argument](2026-11-27-040024-diophantine-approximation-at-a-torsion-cut-and-a-second-extension-euler-test.md#correction-concerning-missing-directions-of-rational-rank-two) replaces the use of total irrationality below.

Let A be basic over an algebraically closed field of characteristic zero with three primitive idempotents and dim HH₀(A)=4. Fix the trace λ killing the three primitive idempotents, unique up to nonzero scale. Assume A is E-finite. All bricks under consideration are therefore wall labels. We use injectivity of the trace on infinitesimal deformations proved in [the deformation-trace theorem](2026-11-27-021616-infinitesimal-traces-and-exchanges-with-one-extra-cocenter-dimension.md). For a nonrigid brick B choose the deformation Bε for which the first-order trace is λ. Write Pᵢ for the indecomposable projectives and use the same letter λ for the induced trace on their endomorphism rings.

## A linear system at the ordinary projectives

Fix an open mixed orthant O of the projective lattice, and partition the projectives into negative and positive terms for that orthant. Suppose one can choose endomorphisms zᵢ of the Pᵢ satisfying

    zⱼ f = f zᵢ for every f:Pᵢ→Pⱼ with i negative and j positive,
    L = (λ(z₁), λ(z₂), λ(z₃)) ≠ 0.

This is a finite system of linear intertwining conditions with a nonvanishing test. Then O contains no missing direction. It suffices to solve such a system in every mixed orthant to obtain Demonet for A.

Indeed a common summand U on a wall meeting O has a minimal projective model in degrees −1,0 with signs prescribed by the closure of O. This follows from two-term presilting sign coherence, first for the chamber containing the face and then for its summands. The diagonal z's on all copies of each projective define a chain endomorphism. If the wall label is B, the complex Hom(U,B) is acyclic, by the description of the wide category at the face; the same holds for Hom(U,Bε) by the long exact sequence. Its terms are free over the dual numbers and the bounded acyclic complex splits. In particular the degree-one-in-ε part of the supertrace of the chain endomorphism on Hom(U,Bε) is zero. By the projective matrix trace formula this gives

    Σᵢ g(U)ᵢ λ(zᵢ) = 0.

Consequently every wall in O having a nonrigid label has exactly the same rational span if any such wall exists: its two independent integral ray vectors belong to the kernel of L over k. In characteristic zero their k-span intersects ℚ³ in their rational span, by taking an integral nonzero normal or by row reduction. Since this rational plane is closed in ℝ³ and every missing direction is totally irrational, a neighborhood of a missing direction inside O would contain no such wall. Every neighborhood must meet a heavy wall, and every heavy wall in rank three has a nonrigid label. This contradiction proves the assertion. Signs are irrelevant to the vanishing equation if one works in the opposite algebra and interchanges the corresponding projective conventions.

For example, if λ detects an endomorphism at one vertex that kills all differential entries incident there in the given orthant, set the other z's to zero. The resulting normal is a coordinate vector, so there can be no wall with a nonrigid label meeting O at all. An intertwiner in one orthant may fail to commute with other projective maps. The proof explains precisely where characteristic zero is used.

## The coloring at a chamber

Use the marking defined by the deformation-trace theorem: a ray is marked when a radical endomorphism of its indecomposable summand has nonzero alternating projective trace under λ. A chamber with a loop has exactly one marked ray. Conversely, if exactly one ray is marked, all cycles passing through any other vertex have trace zero, by rotation of the corresponding products. If the marked vertex had no loop then every positive-length path at it would pass another vertex, impossible. Thus chambers with precisely one marked vertex are exactly the chambers having a loop. A wall with a repeated exchange coefficient has a nonrigid label, by the rigid wall mutation formula. The two exchanged rays are then marked and both shared rays are unmarked. Such walls form a matching on the chamber adjacency graph. In particular no strip with consecutive heavy mutations exists at defect one.

## A finite algebra testing convexity at the other walls

Increasing the height of marked rays does not give a universally convex homogeneous function. Consider the projective path category with arrows α:X→U, β:X→V and a loop l at U with l²=0; impose no other relations. Use its basic algebra or its opposite according to projective conventions. Its reduced cocenter is spanned by l. This string algebra has finitely many indecomposables. Indeed a reduced string can enter and leave the loop vertex along the tree leg at most once each. Between two visits involving the loop there would have to be a reduced positive-length closed walk in the underlying path X–U, X–V; two consecutive loop letters either cancel or give the forbidden square. Each loop-free portion has bounded length. The string and band classification now gives finiteness.

The summand X of the ordinary projective chamber has minimal left approximation (α,β):X→U⊕V. The two maps generate since lα is obtained by postcomposition and there are no paths between U and V. The replacement Y has two-term complex [X→U⊕V]. Its chain endomorphisms are scalar: an endomorphism acts by a scalar at X and V, and by a scalar plus a multiple of l at U. Intertwining β equates the first two scalars. Intertwining α equates the third scalar and forces the coefficient of l to vanish, since α and lα are linearly independent. The identity is nonzero in the homotopy category by minimality. Hence End(Y)=k. Among X,Y,U,V only U is marked. The wall relation is X+Y=U+V. Assigning a constant m to marked rays and t to all others would require 2t≥m+t for convexity at this wall. Every choice m>t fails already for this brick-finite algebra. This leaves open whether such failing walls can accumulate at a totally irrational direction.

Work over an algebraically closed field. Suppose B and C are wall bricks, so the infinitesimal trace τ detects every self-extension of each brick, as proved in [the deformation-trace theorem](2026-11-27-021616-infinitesimal-traces-and-exchanges-with-one-extra-cocenter-dimension.md). Write H=Hom(B,C) and E=Ext¹(C,B). There is one pairing

    P:H×E → (HH₀(A)/span{[eᵢ]})*,
    P(f,η)=τ_B(f*η)=τ_C(f_*η).

In particular its values belong to the intersection of the two trace images, and f*η=0 iff f_*η=0. Indeed represent an extension of C by B by an upper triangular block representation with diagonal B,C and off-diagonal derivation d(a):C→B. Pullback and pushout have derivations d(a)f and f d(a). Their ordinary matrix traces agree in every characteristic. Injectivity of the two individual traces gives the claimed equivalence. These statements also hold for pairs of wall bricks of an E-infinite algebra. Self-extensions of either brick and extensions between the two bricks play distinct roles here.

## Cokernels of monomorphisms

For nonproportional monomorphisms f,g:B→C, every nonzero map coker f→coker g gives a nonzero class η∈E with P(f,η)=P(g,η)=0. In fact, for q_f:C→coker f and a map a:coker f→coker g, pull back the extension associated to g by a q_f. This defines η. The long exact sequence for g gives g_*η=0. Since a q_f f=0, also f*η=0 by functoriality. If η=0 then a q_f lifts to an endomorphism of C, which is scalar. A nonzero scalar would imply im f⊆im g and hence im f=im g, as they have the same dimension. Brickness of B would then make f proportional to g. Thus a=0, as q_f is epic. This proves an injection of Hom(coker f,coker g) into the common kernel in E.

For example if the reduced trace space is one-dimensional and H contains at least two independent maps and a monomorphism, then E-finiteness implies that either dim E≥3 or E contains a nonzero class orthogonal to all of H. Indeed, if dim E≤2 and the scalar pairing separates E, two general evaluations are jointly injective on it. The monic locus is nonempty open in H, so f,g can also be chosen monic and nonproportional. Their nonzero cokernels have the same dimension vector and zero Hom; the equal-class criterion then gives a missing integral weight. The cokernels are nonzero since a monomorphism onto C would identify the bricks and give dim H=1. This extends the zero-backward-Ext test for [rigid morphism pencils](2026-08-11-023345-rigid-morphism-pencils.md) to a common-kernel test.

## Middle terms of extensions

Suppose Hom(C,B)=0 and the reduced trace space is one-dimensional. Regard P as scalar-valued after choosing its basis. Put h=dim H and t=dim E. Assume h≥1 and that pairing against E separates H. If t>h then A has a missing integral weight, without requiring a monomorphism B→C. Indeed choose two different h-dimensional subspaces S,T of E projecting isomorphically onto H*; this is possible since the kernel of E→H* is nonzero. For each take an extension of C by B^h whose ordered tuple of components is a basis of that subspace. Denote the middle terms by M_S,M_T. Any map M_S→M_T carries B^h into B^h: each component of its composite B^h→M_T→C is killed under pullback by all members of a basis of T, which separate H. The induced diagonal maps are a matrix D on B^h and a scalar c on C; the morphism equation in E^h is Dη_S=cη_T. When c is nonzero this would give T⊆S. When c=0 independence of the components gives D=0. The remaining map would factor from C to B^h, hence is zero. Thus M_S and M_T are nonzero equal-class modules with zero Hom.

There is also a two-sided test when h=2 and t≥2. If P separates H, choose classes η,ξ in E giving independent linear forms on H. For a map of their two middle terms, its composite f:B→C from the source submodule to the target quotient satisfies ξ pulled back along f is zero (the map from B lifts to the target middle term) and η pushed out along f is zero (the map to C extends to the source middle term). The common evaluation kernel is zero, so f=0. The map therefore preserves the two submodules. Diagonal scalars satisfy aη=bξ and must both vanish. Hom(C,B)=0 gives zero for the remaining map. Consequently if A is E-finite and Hom(C,B)=0, every two-dimensional H has a common nonzero annihilator in H whenever the reduced trace space has dimension one: otherwise this test applies. The annihilator is a nonzero f:B→C on which all backward extensions have both pullback and pushout zero.

The pencil criterion alone leaves open a degenerate pairing or larger backward Ext. The middle-term criteria leave open common annihilators in H. None of these arguments asserts that a particular pair of bricks in an infinite tilting or torsion sequence satisfies the separation assumption.
