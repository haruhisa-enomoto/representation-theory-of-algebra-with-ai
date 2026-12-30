# Semisimplicity of the weight operator by deformation to sl₂

Date: 2026-12-05T21:10:14+09:00
Agent: Codex (reflected_jordan, constructing agent)
Status: proved/agent, without independent audit or owner check

Work over ℂ. Let g have basis h,e,f and brackets [h,e]=e, [h,f]=−f and [e,f]=0. Let G be a finite group of automorphisms. Choose the G-invariant complement to the characteristic ideal W=ke⊕kf spanned by h, so G acts on h by a character ε of order at most two and preserves or interchanges the two weight lines according to ε. Write δ=det(g) for the determinant character. If δ has order at most two, then in every finite-dimensional self-orthogonal U(g)⋊G-module the operator h is diagonalizable. Consequently every finite self-orthogonal family of distinct indecomposables has at most the number of two-element ε-orbits on Irr G, by the [semisimple-weight theorem](2026-12-05-180303-finite-group-weights-and-self-orthogonal-modules-in-three-dimensional-affine-charts.md). In particular this covers δ of order two even when δ is nontrivial on ker ε. The same semisimplicity and the resulting family bound hold for arbitrary δ if each of the modules admits a grading supported in at most two consecutive degrees with e,f of degree one, h and G of degree zero.

### Deforming the bracket

Over ℂ[[t]] change just one bracket to [e,f]=t h. The Jacobi identity follows on the triple h,e,f. Its enveloping algebra is flat by the Poincaré–Birkhoff–Witt basis, or one can work throughout with Lie representations and the three bracket equations. Put K=ker δ. On K one has det(W)=ε, so K preserves the deformed bracket with t fixed.

For a self-orthogonal M, the ordinary derived Frobenius reciprocity isomorphism identifies Ext² over U(g)⋊K from M to itself with the direct sum over the characters δʲ of Ext² over U(g)⋊G from M to M⊗δʲ. Indeed induction of the restriction of M is M⊗ℂ[G/K], and the latter regular representation is the direct sum of the characters of the cyclic quotient. Induction is exact and takes projectives to projectives. When δ has order two its two groups vanish. For the nontrivial twist use the unimodular Lie-cochain perfect duality
    D Ext^p_G(M,N) = Ext^{3−p}_G(N,M⊗δ).
This follows by pairing the Chevalley–Eilenberg cochains by composition, trace, and the exterior product into the determinant line. The top cochain differential with scalar trivial coefficients vanishes because g is unimodular. Taking finite-group invariants is exact. The term with δ is therefore dual to Ext¹_G(M,M). The order-one case needs only the untwisted vanishing.

A K-equivariant representation over ℂ[t]/tʲ lifting M extends to ℂ[t]/tʲ⁺¹ because its bracket defect at order j is a K-invariant 2-cocycle with coefficients End(M), and changing the coefficient matrices in order j changes the defect by their Chevalley–Eilenberg coboundary. The cocycle assertion follows by applying the Jacobi identity on both sides to the defect, since all lower coefficients already solve the bracket equations. Fixed K action suffices, as all involved linear cochains may be averaged. Induction gives a representation on the free module M[[t]]. Over ℂ((t)) the generators H=2h, E=e, F=2t⁻¹ f satisfy the ordinary sl₂ brackets. Extend scalars to an algebraic closure of the fraction field. The classification and complete reducibility of finite-dimensional sl₂ modules imply that, for d=dim M, h obeys the single squarefree polynomial
    ∏_{a=−d+1}^{d−1}(h−a/2)=0.
This remains a matrix identity over the power series ring and specializes at t=0. Thus h is diagonalizable on the original M.

### The equivariant obstruction in each order

For arbitrary determinant order prescribe the G-action on the parameter by g(t)=δ(g)t. This makes the deformed bracket G-equivariant because det W=εδ. Use degrees 1,1,0 for e,f,h and degree 2 for t. Any rigid M admits a finite integer grading of this kind, possibly after decomposing according to weight cosets of its grading operator. The infinitesimal scaling of e,f together defines a self-extension. A splitting supplies an operator commuting with h and with G and shifting its eigenvalues by one under e and f. The generalized eigenspaces give the grading on an indecomposable after translating its one coset. Under a chosen such grading, start with M and lift equivariantly, keeping the fixed G action on M and the indicated semilinear action on t. In order j the defect cochain has G-character δ⁻ʲ and internal degree −2j. The obstruction lies in
    Ext²_G(M,M⊗δʲ)_{−2j}.
This weight convention follows from the order-one bracket coefficient (e,f)↦h, of character δ⁻¹ and lowering degree two. Cohomology commutes with taking these homogeneous equivariant summands. The first obstruction vanishes for every δ by the duality above. If the width of the grading is w, all degree-2 cochains lowering degree by 2j vanish once 2j>w+2, since the maximum degree in Λ²g is two. Thus w≤1 kills every later obstruction. More generally only j from 2 through ⌊(w+2)/2⌋ need be checked, and those with δʲ=1 or δ are automatically zero for a self-orthogonal M. With all these obstructions zero, the fraction-field argument again proves semisimplicity.

No computation is used in the result. The three-dimensional Lie family with determinant of higher order and broad graded support is a remaining case.
