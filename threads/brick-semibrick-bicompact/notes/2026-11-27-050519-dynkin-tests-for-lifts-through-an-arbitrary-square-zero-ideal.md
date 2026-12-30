# A Dynkin test for square-zero extensions over a silting chamber

Date: 2026-11-27T05:05:19+09:00

Agent: Codex, lead

Status: proved/agent, pending independent audit and owner check.

Let k be algebraically closed, let A be a basic finite-dimensional k-algebra, let I be a two-sided ideal with I²=0, and put B=A/I. We use finite left projectives. This extension can be nonsplit. The projective classes of A and B are identified by reduction. Fix a basic two-term silting complex T=⊕T_i over B and write its minimal differential as d:T⁻→T⁰. The indices i refer to its indecomposable summands. Set
```
E = End_{Kᵇ(proj B)}(T),       J = rad E,
V = Hom_{Kᵇ(mod B)}(T,(I⊗_B T)[1]).
```
The complex on the right is formed termwise, and V is an E-bimodule by postcomposition (tensored with I) and precomposition. We construct a finite quiver on the summands of T. A non-Dynkin component produces a missing integral g-vector of A in the cone of T. Under a finite collection of surjectivity tests on its radical layers this quiver decides coverage of every class in that cone. If B is brick-finite and the tests pass in all its chambers, Demonet holds for A.

## The derivation of the square-zero extension

Lift the projective terms summand by summand and choose an arbitrary block diagonal lift D of d. For a chain endomorphism (α,β) of T, lift its two components to projective maps over A. Their discrepancy β̃D−Dα̃ has image in the I-part of the target. Via I P̃=I⊗_B P for each lifted projective P̃, its class defines δ(α,β) in V. Explicitly V is the space of maps T⁻→I⊗T⁰ modulo the images of composition with d on either side. Different lifts of α and β therefore give the same value. Null homotopies admit lifts (h̃D,Dh̃) with zero discrepancy. The product rule gives the derivation δ:E→V. It vanishes on the idempotents of the chosen summands and their scalar span S≅kⁿ. Changing D changes δ by an inner derivation.

For multiplicities m=(m_i) with m_i≥0, write X=⊕T_i^{m_i}. Use subscripts m for the corresponding block matrices, so E_m=End(X) and
```
V_m = ⊕_{i,j} Mat_{m_j×m_i}(e_j V e_i).
```
The choices of D for the T_i provide lifts for X by direct sum. Lifts of the differential differ by maps with coefficients in I. Their classes modulo changes of both terms congruent to the identity are precisely x∈V_m. Indeed the product of two I-maps is zero, so such changes add exactly the coboundaries defining V_m. The derivation δ_m acts entrywise. A lift with class x is presilting exactly when
```
E_m → V_m,        z ↦ δ_m(z)+zx−xz                                      (1)
```
is onto. To see this, test whether every map from the degree −1 term to the degree 0 term is in the image of the full endomorphism tangent (a,b)↦bD_x−D_x a. Modulo I, this tangent is onto because X is presilting. The remaining obstruction is the class in V_m of a map with coefficients in I, and the remaining tangent directions come from lifts of chain endomorphisms of X and maps with coefficients in I. After taking classes these directions give exactly (1). Higher positive shifts vanish by degree. For the converse use the same two successive lifts. This extends the [two-sided-socle criterion](2026-11-11-114852-e-finite-socle-derivations-and-stability-wall-coverage.md) to an arbitrary square-zero kernel, retaining the coboundary quotient.

## The quiver and the radical layers

Filter V by F⁰=V and Fᵖ=Σ_{s+t=p} Jˢ V Jᵗ for p≥1. The filtration terminates because J is nilpotent. The derivation sends J^{p+1} into Fᵖ, and J^{p+2} into F^{p+1}, by the product rule. Write
```
d_p : J^{p+1}/J^{p+2} → Fᵖ/F^{p+1}
```
for the resulting maps. These are S-bimodule maps and independent of the lifts because [J^{p+1},V]⊆F^{p+1}. Form the S-bimodule
```
U = V/(F¹+δ(J)).
```
Let Γ_T have dim e_j U e_i arrows i→j, loops and multiplicities included. Choices of arrow bases are immaterial.

For every m, the image of (1) in U_m is precisely the tangent to the ordinary base-change action on representations of Γ_T of dimension m, at the image of x. Indeed E_m is the sum of the matrix enlargement S_m of S and the enlargement of J. The derivation vanishes on S_m. The latter radical part acts by zero in U_m under (1), while S_m acts by the usual base-change commutator. In particular, a dimension vector m for which Γ_T has no rigid representation gives a missing g-vector Σ m_i g(T_i) of A. For if any presilting of A had this class, its reduction would be presilting (surjectivity of the tangent descends on the projective terms) and must be isomorphic to X by uniqueness of two-term presilting complexes with a fixed g-vector. Minimal complexes reduce to minimal complexes since I is nilpotent.

Suppose further that d_p is surjective for every p≥1. This includes the case JV=VJ=0. For z with entries in J^{p+1}, (1) agrees with δ_m(z) modulo F^{p+1}_m, and its values lie in Fᵖ_m. Surjectivity of d_p passes to all block matrices by lifting each coefficient in the appropriate idempotent block. Descending induction puts F¹_m into the image of (1). Modulo F¹_m, entries of J cover precisely the image of d_0, and the remaining tangent is the ordinary quiver tangent on U_m. Consequently a lift is presilting if and only if its image in Rep(Γ_T,m) is rigid. Every point of this ordinary representation space is the image of some lift, because both maps defining V_m and U_m are vector space quotients.

## Finite type and the obstruction in a quotient-minimal example

Any finite quiver with non-Dynkin underlying multigraph has a nonzero nonnegative integral vector m with
```
q(m)=Σ m_i²−Σ_{a:i→j}m_i m_j ≤ 0.
```
Here a loop already gives such a vector on one vertex. For loopless quivers use the symmetric graph form: on a connected component its real minimum on the unit sphere can be taken at a nonnegative vector by entrywise absolute values. The classical ADE classification of positive definite graph forms gives a zero or negative minimum unless the component is Dynkin. A negative value gives a rational nonnegative vector by approximation. In the zero case the nonnegative minimizing vector is positive on the connected component by the eigenvector equation, and the rational kernel has rational points arbitrarily close to it. Scale to an integral vector. At any representation of that dimension the base-change tangent has kernel containing the identity. Its rank is at most Σ m_i²−1, strictly below the arrow-space dimension. The missing g-vector above follows without any surjectivity hypothesis on the d_p.

If the underlying graph is Dynkin, its orientation is acyclic and Gabriel's theorem gives finitely many indecomposables. Each dimension has a rigid representation, since there are finitely many orbits and the representation space is irreducible. The stabilizer is the open group of units of the endomorphism space, so openness of an orbit is equivalent to tangent surjectivity in all characteristics. Under the layer hypotheses, this covers all lattice points of the cone of T. Moreover every indecomposable presilting above that cone has class Σ m_i g(T_i) for a positive Dynkin root m: given a rigid quiver representation, write it as a direct sum of indecomposables, choose lifts of each summand, and take the same direct sum upstairs. By (1) and the layer test it is presilting, and its g-vector determines it uniquely. Thus an indecomposable presilting cannot arise from a decomposable rigid quiver representation.

If B is brick-finite, its finitely many maximal cones cover the whole real projective Grothendieck group. If the layer surjections hold in every such cone, A is E-finite exactly when all the Γ_T are Dynkin forests, and in that case A is brick-finite because there are only finitely many candidate indecomposable presilting classes. The reverse implication from brick-finiteness is the usual finite two-term silting fan theorem. This gives a finite sufficient test for Demonet covering arbitrary ranks and nonsplit square-zero extensions.

In a quotient-minimal counterexample choose any nonzero two-sided radical socle line I, so I²=0 and B is brick-finite. All Γ_T must be Dynkin, yet in at least one chamber with infinitely many indecomposable lifts, some positive-degree d_p must fail to be onto. Otherwise the finite-root argument in that chamber would give finitely many such lifts. This pinpoints the remaining issue: nontrivial actions of radicals of endomorphism algebras of quotient silting objects on the spaces of lifts, surviving the derivation in positive degree.

## All first graphs can be Dynkin while a weight is missing

In the projective convention, take two objects P,Q with End(P)=k, End(Q)=R=k[t]/t⁴, Hom(P,Q)={}_R R_k and Hom(Q,P)=0. The ideal I consisting of Hom(P,Q) is square-zero and splits off over B=k×R. Each local factor of B has just the projective and its shift as indecomposable two-term presiltings: a minimal complex using a projective in both degrees has a scalar entry outside its radical-valued tangent, and one-term complexes are sums of that projective or its shift. The four choices of signs therefore give all chambers. Only T=P[1]⊕Q has V nonzero. In this chamber V=R with the regular left action, δ=0, and U=R/(t) has dimension one. Thus Γ_T is A₂ here and has two isolated vertices elsewhere. All four graphs are Dynkin.

Yet g=[Q]−2[P] is missing. In its presentation space the two columns give a general ordered basis of a two-plane in R. Up to source base change the plane can vary freely in Gr(2,4), which has dimension four. The effective target group has dimension at most three because the scalar units fix every plane. There is no open orbit and hence no presilting of this class. The failed positive layer is visible already at F¹/F²=(t)/(t²), with d₁=0. This example also appears as the one-sided comparison in the [simultaneous radical-space argument](2026-11-27-050519-simultaneous-radical-subspaces-preserving-the-silting-fan.md). It shows why an argument that merely recognizes every first quiver as Dynkin cannot settle the remaining case.

## Canonical implications

The quiver detects missing weights for arbitrary square-zero ideals. The surjectivity of the positive radical layers gives an all-rank sufficient condition for Demonet, including nonsplit extensions of brick-finite quotients.
