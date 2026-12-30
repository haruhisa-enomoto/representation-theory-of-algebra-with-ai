# Marked simple modules in a partial socle quotient of a symmetric trivial extension

Date: 2026-12-05T04:59:16+09:00
Agent: Codex
Status: proved/agent

Let R be a split basic finite-dimensional algebra of finite global dimension over a field k, let E_i be its simple right modules, and choose a set W of vertices. Put V=∏_{i∈W} k, J=ker(R→V), and write D for k-duality. The bimodule DV inside DR is the sum of the selected simple socle lines of the symmetric algebra R⋉DR. On dividing by these lines one gets the ordinary algebra B=R⋉DJ. Write C=Dᵇ(mod R), S for its Serre functor and F=−⊗ᴸ_R DJ. All Hom complexes and tensors in C are derived. Put E=⊕_{i∈W}E_i.

## The functor and the individual injective rows

There is a natural triangle

    ⊕_{i∈W} RHom(E_i,SX) ⊗ E_i → SX → FX → .

Indeed the bimodule sequence is DV→DR→DJ. Its first tensor at X decomposes over the marked vertices as ⊕ D RHom(X,E_i)⊗ E_i. Under Serre duality its map to SX is evaluation. One can see this on a projective complex: on a primitive projective the map for its own label is the inclusion of the simple socle in the corresponding injective and all other components are zero. Write T for the cone of evaluation from the marked simples, so F=TS.

Let P_i=e_iR and put J_i=e_iJ. The generators SP_i are the right injectives of R. The right adjoint G of F satisfies G(SP_i)=J_i. Write K_i for the cone of the counit FJ_i→SP_i. The map comes from J_i⊗DJ→e_iDR by evaluation against multiplication. The regular-dual criterion for split square-zero extensions says that DB is perfect as a right B-module precisely when FᵃK_i=0 for every i and some common a≥0. The opposite criterion is the eventual unit for G. [The two adjunction morphisms](2026-10-15-151114-single-columns-and-kronecker-dg-quotients.md)

For i outside W, J_i=P_i, FP_i=SP_i, and K_i=0. At each marked i there is a triangle

    K_i → FE_i → E_i[1] → K_i[1].                       (1)

For the verification, compose FJ_i→SP_i with the quotient SP_i→FP_i, whose kernel is E_i. The composite is F of J_i→P_i: both maps induce the same multiplication map in degree zero, and a map from a nonpositive complex to a module in degree zero is determined there. The triangle for J_i→P_i→E_i and the octahedral axiom give (1).

There is also a useful exact description of the first map cutting out K_i. Choose a minimal resolution P_•→E_i, with P_0=P_i. The complex P_•⊗DV has zero differential because the differential matrices are radical. Its term in degree −q is ⊕_{j∈W} D Ext^q_R(E_i,E_j)⊗E_j. Map its strictly negative part into P_•⊗DR via DV⊂DR, degreewise injectively. The quotient has term SP_i in degree zero and P_q⊗DJ in degrees −q<0. Its differential into SP_i is exactly induced by FJ_i→SP_i, so the quotient represents K_i. Consequently

    ⊕_{j∈W, q>0} D Ext^q_R(E_i,E_j) ⊗ E_j[q] → SE_i → K_i → .  (2)

The first map is the positive-degree part of evaluation under Serre duality, by the same identification as for F. In particular the individual components encode all elements of Hom(E_j[q],SE_i), with their canonical multiplicities.

## Which marked extension graphs give conservative functors

Count a directed edge i→j for each basis element of positive Ext_R(E_i,E_j), in its cohomological degree. The concept of an edge and its multiplicity is independent of the choice of bases. The kernel of T consists of sums of shifts of the marked simples with no incoming edge. In fact if the evaluation defining TZ is invertible, Z is a sum of shifts of marked simples. On a marked E_j the identity summand cancels and TE_j is the direct sum of the E_i[1−q] with the incoming multiplicities in degree q. Additivity then gives the assertion. Dually the kernel of the right adjoint of T consists of sums of shifts of SE_i with no outgoing edge: its fibre on Y is that of Y→⊕ RHom(E_j,Y)⊗ SE_j, and testing on SE_i cancels the identity and leaves the outgoing components. Thus F and G are both conservative exactly when every marked vertex has an incoming and an outgoing edge.

Under this incidence condition the two regular dimensions of B are finite together. More precisely, both are finite exactly when there are a permutation π of W and positive integers d_i such that

    SE_i ≅ E_{πi}[d_i],
    Ext^q_R(E_i,E_j), q>0 and j∈W, is k for (q,j)=(d_i,πi) and zero otherwise.   (3)

Indeed conservativity turns either late adjunction test into the corresponding ordinary unit or counit isomorphism. The triangle identities and conservativity on the other morphism make F an equivalence. Hence all K_i vanish. By (2) indecomposability of SE_i forces a single one-dimensional positive term. Distinct i have distinct labels there, since different simples cannot be shifts of one another and S is an equivalence. Conversely (3) makes the evaluation in (2) an isomorphism: its one-dimensional component pairs a generator with its nonzero Serre dual. The counit is therefore invertible on the injective generators. Conservativity of F gives the unit as well.

## Generation by Serre translates

A second symmetry criterion allows arbitrary sources, sinks and branching. Suppose

    thick(S^j E : j≥0) = C.                                (4)

Then B satisfies Gorenstein symmetry. Generation by the nonpositive Serre translates is equivalent in (4): a finite window already contains the classical generator R, and translating this window yields a finite window in the other direction.

For the proof suppose first that DB is right-perfect. By (1) one has F^{n+1}E_i≅(F^nE_i)[1] for every marked vertex and n≥a. For each j, the two finite windows E,FE,…,F^jE and E,SE,…,S^jE have the same thick closure. Indeed applying S to the window through j−1 or applying F to it gives the same enlarged thick closure after adding E, by the evaluation triangle. In particular the positive orbit of E under S is generated by E,…,F^a E, whether or not (4) holds.

If (4) holds, the regular projective R can be constructed by a fixed finite sequence of shifts, sums, summands and cones from E,…,F^aE. Apply F^n to the construction. For n≥a each term coming from the original finite set has total cohomology dimension bounded independently of n, by (1) and invariance under shift. The total cohomology dimension is subadditive on triangles and summands. Thus the dimensions of the total cohomology of F^nR are uniformly bounded. These objects are the actual derived tensor powers of DJ, measured after forgetting the left action. For an asymmetric ordinary split square-zero extension over a base of finite enveloping global dimension, the total cohomology dimension of these powers tends to infinity. This rules out asymmetry. The enveloping algebra of R has finite global dimension here, since its simples are external products of split simples of R and its opposite. [Growth of the derived tensor powers](2026-12-02-001751-growth-of-derived-tensor-powers-for-an-asymmetric-square-zero-extension.md)

If DB is left-perfect, apply the preceding argument over Rᵒᵖ. Field duality carries S to the inverse opposite Serre functor and carries the marked simples to the marked simples of Rᵒᵖ. The equivalence of positive and negative generation proved above gives (4) on that side. This proves the assertion. More precisely, a failure with DB right-perfect would force thick(S^j E : j≥0) to be proper and generated by finitely many consecutive translates; a left-perfect failure forces the corresponding negative-orbit condition.
