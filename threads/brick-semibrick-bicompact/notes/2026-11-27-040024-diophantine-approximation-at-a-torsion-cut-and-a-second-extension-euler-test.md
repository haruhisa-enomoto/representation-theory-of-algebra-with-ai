# Integral weights and small endomorphism spaces on projected projectives

Date: 2026-11-27T04:00:24+09:00

Agent: Codex, torsion-cut discovery agent; the lead supplied the correction on closed semistability cones

Status: proved/agent, pending independent audit and owner check.

No rank bound in the first assertion. Use a basic finite-dimensional algebra A over any field, write a(M)=(dim_k e_j M)_j, d(M)=dim_k M and v(M)=a(M)/d(M). Suppose A is E-finite and (t,f) is a non-functorially finite torsion pair strictly separated by a real weight θ (positive on nonzero t and negative on nonzero f). Let V be the smallest rational linear subspace containing θ. Write P(t) for the closure of the normalized t-vectors in the ordinary simplex; it is convex by direct sums. Its zero face J_t is P(t)∩θ^⊥.

Suppose V contains a vector u strictly positive on all of J_t. This includes a totally irrational θ. There is a single sequence of pairwise nonisomorphic ordinary rigid indecomposables X_i such that
```
dim End(X_i)/d(X_i) → 0,        pd(X_i), id(X_i) ≥ 2,
Hom(X_j,X_i)=0 (j>i),           Ext¹(X_i,X_j)=0 (j≥i).
```
The elements X_i need not be free over their local endomorphism rings.

First replace u by u+cθ with c large. It is uniformly positive on all of P(t), since u is strictly positive on the compact zero face and θ is uniformly positive off its neighborhood. If J_t is empty simply take u=θ. The cone of vectors positive on P(t) is open, contains u, and contains every positive scalar multiple of u. For δ_i↓0 choose h_i∈V∩ℤⁿ and s_i→+∞ with h_i=s_iθ+e_i, where e_i is arbitrarily close to δ_i u relative to δ_i. Indeed the continuous positive ray through θ has dense image in the torus V/(V∩ℤⁿ), including every tail, by Kronecker's theorem: a nontrivial torus character constant on that line would give a proper rational subspace of V containing θ. In particular we may arrange that e_i is strictly positive on P(t), ‖e_i‖∞→0, and e_i/s_i→0. Coordinatewise positivity is unnecessary. For each nonzero t-object all nonzero quotients lie in t; hence t⊆T_i:=T_{h_i}. For every fixed Y∈f, each of its nonzero subobjects has negative θ-value. There are finitely many subobject classes, so Y∈F_{h_i} for all large i. Every strict integral numerical torsion class T_i is Fac H⁰(U_i) for an integral presilting complex U_i with g(U_i)=h_i, by E-finiteness and the unimodular chamber bases. Its paired weak torsion-free class is (T_i)^⊥, which contains F_{h_i}. These classes are functorially finite. They need not initially be nested: for any fixed i its finite cogenerator lies in f since T_i⊇t, and therefore belongs to F_{h_j} for all sufficiently large j. Passing to a subsequence makes the T_i decreasing, and all fixed f-objects eventually belong to (T_i)^⊥. This argument avoids an ordering assumption on the errors.

As T_i is functorially finite and t is not, choose a summand P_i of U_i with M_i=H⁰(P_i) not in t. This is an indecomposable τ-rigid Ext-projective of T_i. With X_i=fM_i, W_i=T_i∩f, the torsion decomposition proof of Claim 153 shows X_i∈W_i is nonzero, indecomposable and Ext-projective in W_i. Moreover every summand P of U_i satisfies Hom(X_i,H⁻¹(νP))=0, so g(P)·a(X_i)=dim Hom(H⁰(P),X_i)≥0. For the selected P_i the right-hand side is dim End(X_i), because a map M_i→X_i kills tM_i. Summing all summand contributions (including multiplicities) yields
```
0 < dim End(X_i) ≤ h_i·a(X_i) = s_i θ·a(X_i)+e_i·a(X_i) ≤ ‖e_i‖∞ d(X_i).
```
Since W_j⊆W_i for j≥i, Ext¹(X_i,X_j)=0. Any fixed X_i∈f belongs to (T_j)^⊥ eventually; thinning gives Hom(X_j,X_i)=0 for j>i. The dimensions go to infinity by the estimate. Section 1 of Claim 153 excludes τ- and τ⁻-rigidity on late terms, whence pd,id≥2 by ordinary rigidity.

In rank three over an algebraically closed field Claim 4 permits rational rank two, in which case the unique primitive integral relation a·θ=0 has all entries positive. Then V=a^⊥. The zero face J=J_t is the closed segment of Claim 95 in the affine line θ^⊥∩{sum=1}. The condition above holds precisely when z=a/(sum_j a_j) lies outside J. Indeed the restrictions of vectors in V to that line vanish at z, and, modulo the zero restriction supplied by θ, are all affine linear functions with this one prescribed zero. Thus if z is outside the segment choose the sign that is positive on the segment. If z∈J no vector in V is strictly positive there. The rank-three totally irrational case is covered without this test. No universal assertion that a missing θ is totally irrational is used.

If z∈J in this rank-two rational-span case one still obtains infinitely many ordinary rigid X_i with both directional vanishings and
```
limsup dim End(X_i)/d(X_i) ≤ 1/(sum_j a_j).
```
Take an integral h₀ with a·h₀=1, put e₀=(1,1,1)/(sum_j a_j), and approximate s_i θ modulo V∩ℤ³ in the affine coset h₀+V so that h_i−s_iθ→e₀. This is possible because h₀−e₀∈V. The resulting errors are eventually positive in every coordinate. The argument above applies with that upper bound; unbounded dimension and high homological dimensions follow from the shrinking-interval theorem, or its cofinal subsequence proof. The estimate does not tend to zero solely by refining the approximations at fixed a. In fact any lattice coset with a·h>0 has error evaluated at z at least 1/(sum a_j).

## A global-dimension-two Euler criterion

Let k be algebraically closed and let A be basic of global dimension at most two. In the ordinary simple basis write q_A for its homological Euler quadratic form (χ(X,Y)=Σ_{s=0}²(−1)^s dim_k Ext^s(X,Y)). Form the finite A-bimodule E=Ext²_A(DA,A), with commuting actions from DA and A. Suppose there is a bimodule epimorphism
```
(⊕_{s=1}^r A_{σ_s}) ⊕ (⊕_{i,j} (Ae_i⊗_k e_jA)^{m_ij}) → E,
```
where the σ_s are algebra automorphisms acting trivially on the ordinary simple classes, and A_σ denotes A with right action twisted by σ. If q_A(x)−Σ m_ij x_i x_j is strictly positive for nonzero x≥0, Demonet holds for A in any rank. The test includes the case that E is generated by twisted central elements alone and q_A is strictly copositive.

For a finite injective resolution 0→Y→I⁰→I¹→I²→0, apply ν⁻¹=Hom_A(DA,−) to the last differential. Its cokernel is Ext²_A(DA,Y). Dualizing the vector-space cokernel description of Ext²_A(X,Y) and using D Hom_A(X,I)≅Hom_A(ν⁻¹I,X) for injective I gives D Ext²_A(X,Y)≅Hom_A(Ext²_A(DA,Y),X). The functor Ext²_A(DA,−) is right exact since pd DA≤2, and agrees with E⊗_A− on finite free modules and their maps. Thus it equals E⊗_A− by finite free presentations.

If B is a wall brick, take any weight stabilizing it. Each twist of B by σ_s or its inverse is stable for the same weight, because its submodule classes and ordinary composition vector are preserved. Hom from this twist to B has dimension at most one, as both modules are simple in the same semistable category. Tensor the given bimodule epimorphism with B and map into B. Writing b=[B] gives
```
dim Ext²_A(B,B) ≤ r + Σ m_ij b_i b_j.
```
The projective bimodule term contributes dim Hom_k(e_j B,e_i B)=b_i b_j. Since B is a brick,
```
q_A(b)−Σ m_ij b_i b_j ≤ 1−dim Ext¹_A(B,B)+r ≤ r+1.
```
The strict copositivity hypothesis bounds the dimension of all wall bricks by compactness of the ordinary simplex. If A is E-finite, every brick is a wall brick (Claim 26), and brick-discreteness then proves brick-finiteness. The same conclusion holds for any algebra for which the indicated bound on Ext²(B,B) is known for wall bricks; here the explicit bimodule epimorphism makes it a finite algebraic test. No comparison of A with the E-finiteness of its 3-preprojective algebra is required.

## Correction concerning missing directions of rational rank two

The rank-three missing-direction theorem ([Claim 4](../CLAIMS.md)) permits a rational relation with three positive coefficients. Two earlier proofs used total irrationality at this step. Their conclusions follow from closed semistability cones as follows.

In [the nonrigid-label accumulation argument](2026-11-27-015636-cocenters-of-silting-hearts-and-rank-three-demonet.md), each weight v belongs to the closed semistability cone of its nonrigid brick B. For fixed B this cone is closed by the submodule inequalities, and excludes the missing θ because the semistable category at θ is zero. A finite union of these cones cannot contain points tending to θ. This proves that infinitely many labels occur, including when θ belongs to a rational plane.

In [the characteristic-zero orthant intertwiner test](2026-11-27-021616-orthant-intertwiners-and-trace-tests-for-extension-pencils.md), every wall with a nonrigid label in the orthant has the same rational span. Its label has the primitive positive normal as its dimension vector, since the algebra is basic over an algebraically closed field and the c-vectors are a unimodular dual basis. The normal fixes this vector uniquely. E-finiteness gives only finitely many bricks of that dimension vector. Their closed semistability cones again exclude the missing direction. Heavy walls close enough to the direction would have nonrigid labels in the orthant, which is impossible. These arguments replace the use of the full dimension-vector hyperplanes in both proofs.
