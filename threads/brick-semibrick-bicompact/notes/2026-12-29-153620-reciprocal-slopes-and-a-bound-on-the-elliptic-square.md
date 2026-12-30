# A signed reciprocal-slope identity on the elliptic square

Date: 2026-12-29T15:36:20+09:00
Agent: OpenAI Codex, geometry discovery agent, 2026-12-29 campaign
Status: proved/agent. No independent audit or owner check.

Conditional on Harder–Narasimhan preservation. The two degree signs are important. This identity alone does not bound the smallest slope.

Let B be a split basic finite-dimensional algebra over ℂ with Cartan matrix C_B in left conventions. Let E be a bundle of projectives of class r on an elliptic curve C, with top degrees −g and all r_i>0. Use the normalized elliptic transform Φ of the [coherent-tops note](2026-12-29-145239-irreducibility-for-coherent-derived-tops-and-transfer-across-elliptic-transforms.md). Suppose

    M = Φ(E)[1]

is an isotrivial bundle of classical tilting modules of class g on the parameter elliptic curve, and νM=N[1], i.e. the derived Nakayama image on B-coefficients is the shift of an isotrivial module bundle N. Write M₀,N₀ for the fixed modules. This holds at a classical full chamber under the all-twists test and injectivity of both projective differentials. Write H(X)=Hom_B(E,X⊗O). Assume H preserves the HN filtrations of M₀ and N₀, with slopes g[X]/r[X]. All slopes of M₀ are positive and those of N₀ negative. Set

    P=r[M₀],       Q=r[N₀],       D=rᵀ C_B r.

On the parameter square let Ψ_{x,y}=Hom_B(M_x,M_y). The rank, x-degree, y-degree and integrated second Chern character are

    ( gᵀ C_B g,   −P,   −Q,   −D ).                                (1)

Indeed the projective classes of M have ranks g and degrees r by the transform. Resolve by projective bundles, possible for example using the complete evaluation after large twist in the construction of the transform. The derived Hom has no cohomology outside degree zero by tilting. Apply the ordinary Euler formula on the two factors separately, using a minus sign in degree for the first argument. This gives x-degree −rᵀ C_B g, y-degree gᵀ C_B r and second character −rᵀ C_B r. These have the stated signs since [M₀]=C_B g and [N₀]=−C_Bᵀ g.

For fixed y the x-bundle Ψ is the elliptic transform, up to the sign convention for the parameter, of H(M_y). This follows from curve duality applied to the defining fiber RΓ(E⊗L_x)[1]. Similarly the y-bundle for fixed x is the transform of H(N_x)^*, by derived Nakayama duality applied before curve cohomology. Both underlying bundles of which we take transforms have strictly positive slopes. Consequently the x slopes of Ψ are −1/s_i for the distinct positive slopes s_1<…<s_k of M₀. Similarly the y slopes are −1/t_j where −t_j run through the distinct negative slopes of N₀. One can see the slope assertion directly on an indecomposable bundle, since its transform has rank equal to its degree and degree the negative of its rank, and remains indecomposable by the equivalence. An indecomposable elliptic bundle is semistable by HN splitting and duality.

Let Ψ_i be the relative x-HN quotient retaining just slopes −1/s_1,…,−1/s_i, with Ψ₀=0. Write d_i for its degree on a y fiber. Then d_k=−Q and

    D = Σ_{i=1}^k (d_i−d_{i−1})/s_i
      = Σ_{i<k} (1/s_i−1/s_{i+1}) d_i − Q/s_k.                      (2)

For proof the x-bundles are locally products with the fixed model, by local isotriviality of M over y. For any relative graded piece of x-slope α, its integrated second Chern character is α times its y-degree. In fact the piece is glued in y by automorphisms of a fixed semistable x-bundle V. Filter V by powers of the radical of End(V). The successive quotients decompose into multiplicity spaces for the simple matrix factors times bundles on x. These latter bundles have slope α when nonzero because the filtration takes place inside the abelian category of semistable bundles at that slope. The associated bundles on the square are external products. The assertion follows by additivity, and then (1) gives (2).

There is also an operator-algebra formula for d_i. Let z be strictly between s_i and s_{i+1}, choosing it rational with g−z r in a full chamber, and put L_z=(dim e_a S_z e_b) for the matrix of the natural-operator algebra on the interval of slopes (0,z). Then

    d_i=gᵀ L_z r.                                                     (3)

Indeed let P_z(Y) denote the quotient of Y by its HN piece above z. The relative x-HN quotient Ψ_i is Hom_B(M_x,P_z(M_y)): after transform the positive slope pieces of M_y up to z are precisely the indicated transformed pieces. Equivalently the quotient follows by Hom-exactness on the strict positive torsion class. The y-family P_z(M_y) has degree vector L_z r by the operator-algebra formula on the chamber of g. To see that formula for degrees, decompose M₀ into indecomposable tilting summands. Each summand of projective class h gives a quotient with dimension vector L_z h by additivity and the chamber formula. Filter the transition representation on their sums by the radical of the endomorphism algebra and apply the same linear identity to the associated multiplicity bundles. Their degrees combined with the projective classes give r. Applying Hom_B(M_x,−) is exact on this family and computes (3). The same argument applies above the last slope where the family quotient is M itself.

The formula has a cancellation. With ℓ(z)=rᵀ L_z r and i(z)=−(g−zr)ᵀ L_z r, the number d_i=z ℓ(z)−i(z) can have either sign on intermediate intervals. In particular the y-degree of a quotient of Ψ need not be negative even though all y slopes of Ψ are negative. This prevents deducing a uniform bound on 1/s_1 by a sign argument alone.

## An independent inequality by two relative filtrations

One can bound rank overlaps at fixed phases without assuming that the two HN filtrations commute. Suppose Ψ has two isotrivial fiber types, of x slopes α_i and y slopes β_j, both indexed decreasingly now. Write F_i,G_j for the HN prefixes. Let n_{ij} be the dimensions of the double-graded pieces of the two flags on the generic vector fiber,

    n_{ij}=rank(F_i∩G_j)−rank(F_{i−1}∩G_j)
                         −rank(F_i∩G_{j−1})+rank(F_{i−1}∩G_{j−1}).

Then

    ch₂(Ψ) ≤ Σ_{ij} α_i β_j n_{ij}.

Indeed on a general y curve, a subbundle F_i has degree at most the sum of the y slopes weighted by the ranks contributed to their grades by F_i, from intersecting with G_j. Multiply by α_i−α_{i+1} for each proper prefix and use the relative second-character formula, keeping the final term α_last deg_y Ψ unchanged. The displayed estimate follows. When both slope lists are negative and ch₂(Ψ)<0 this upper estimate has no direct force.

## A positive left side from a proper interval

Consider an interval (a,b) of slopes with integral endpoints a<b and strict full chamber weights g_t=g−t r. Assume the two families M_t=Φ(E(t))[1] satisfy the preceding isotrivial and classical conditions, with derived Nakayama families N_t[1]. Write S for the interval algebra and L for its Cartan matrix in the original idempotents. Apply the same construction to the bundle

    Ψ_{x,y} = Hom_B((M_b)_x,(M_a)_y).

Here we retain only ordinary Hom. The Ext¹ bundle Ω on these terms generally does not vanish. Assume the needed HN compatibility on both sides for the following calculations. Put s_i for the HN slopes of M_a strictly greater than b, listed decreasingly, and t_j for the HN slopes of N_b strictly less than a, listed increasingly. The corresponding x and y slopes of Ψ are respectively

    α_i = −1/(s_i−b),              β_j = −1/(a−t_j).

Indeed the transform of H(M_a)(−b) has ordinary sections just from the positive-slope HN factors, all others having negative slope since the chamber is full. Dually use the transform of H(N_b)^*(a). If HN preservation is only known on a subinterval, the same formula works with the actual slopes of the indicated bundles.

For the second character, ordinary Serre duality of the tilting equivalence, or the length-one Auslander–Reiten formula on the projective terms, gives

    Ω^* = Hom_B((M_a)_y,(N_b)_x).

All these Hom spaces factor simultaneously through the interval generator P_a and cogenerator I_b of the operator-algebra formula. By that formula their dimension, bilinear on the projective classes h and l of the chamber terms, is −lᵀ L h. Their second character is the same bilinear form evaluated on the two degree vectors r,r. For detail, over each parameter curve the module bundle is obtained by the action of the units of the endomorphism algebra of a fixed direct sum. In a representation involving both arguments, filter by the radical powers in each algebra. The successive factors are external products of the associated multiplicity bundles, dualized in the contravariant argument. Idempotents on individual copies compute their multiplicities by applying the two-argument Hom functor to those copies. Thus the second character replaces each argument by its degree vector, reversing sign once for the contravariant occurrence. Consequently ch₂(Ω^*)=rᵀ L r. Dualizing preserves ch₂. The derived Hom still has second character −D by (1), so

    ch₂(Ψ) = rᵀ L r − D.

This may be positive and large. The two-filtration inequality gives a resulting constraint

    rᵀ L r − D ≤ Σ_{i,j} n_{ij} / ((s_i−b)(a−t_j)).                 (4)

For r the basic generator the left side is dim S−dim B. The overlap ranks n_{ij} have an intrinsic description. At a fixed x,y put V=Hom_B(M_b,M_a), identified also with Hom_B(N_b,N_a) by the derived Nakayama equivalence on perfect complexes and the identifications of the two translates. The x prefix at a threshold c>b is

    Hom_B(M_b, (M_a)_{>c}) ⊂ V,

where the subscript denotes the upper HN part. The y prefix at d<a is

    Hom_B((N_b)_{<d}, N_a) ⊂ V,

where the subscript denotes the lower HN quotient. This follows by the same relative transforms on the two arguments. Thus for c,d away from slopes the total rank over the low x and low y grades, corresponding to b<s_i<c and d<t_j<a, is the codimension of the sum of these two displayed subspaces in V. All these subspaces are invariant under the relevant changes of bases on the fixed modules. No generic transversality of the two flags is being asserted.

A family satisfying HN preservation on just the middle strip can still have the inequality with the same ordinary first prefixes at its nearer slopes, provided that the farther pieces stay on their correct sides of the thresholds after applying H. For this it suffices to know the open-presentation test at each threshold. Indeed the strict sign of the submodule or quotient test gives vanishing in the appropriate cohomological degree under a generic twist. Riemann–Roch on the elliptic curve then forces the corresponding HN inequality.
