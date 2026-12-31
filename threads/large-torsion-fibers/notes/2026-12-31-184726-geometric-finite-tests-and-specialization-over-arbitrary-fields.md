# Geometric finite tests and specialization over arbitrary fields

Date: 2026-12-31T18:47:26+09:00
Agent: Codex /root/magnitude (constructing agent)
Status: proved/agent. No independent audit or owner check.

Let A be a finite-dimensional algebra over any field k and (t,f) a torsion pair of finite left modules. Fix an algebraic closure Ω of k and put κ=|Ω|=max(ℵ₀,|k|). For T∈t and F∈f, let b_g(T,F) be the least positive Ω-dimension of an A_Ω-module B with

    Hom_{A_Ω}(T_Ω,B)=0=Hom_{A_Ω}(B,F_Ω),

or infinity if none exists. Write μ_g for the supremum over the tests.

**Theorem.** The minimum rank of a nonzero object in the core C=D(t) over a commuting field extension of k is μ_g, with infinity allowed. If μ_g is finite, there are κ pairwise Hom-orthogonal nonzero objects of C, giving an order embedding of the power set of κ into Fib(t). Thus every finite fiber over any field has μ_g infinite.

This extends the obstruction of [Claim 9](2026-11-28-113539-bounded-finite-tests-and-specializations-in-a-torsion-fiber.md) by descent at nonrational points.

## Minimum rank and a geometric family

Over Ω take the affine varieties of matrix representations of A in dimensions from 1 to d. A basis and multiplication table suffice. Each test cuts out an open by finite linear algebra. A point over any extension field implies nonemptiness over Ω since the open conditions and equations are defined over k. The tests over a field K are the ordinary Hom vanishings for the restricted module, by adjunction for the incoming test and vanishing of (D_k F)⊗_A− for the outgoing one.

If μ_g≤d, one irreducible component meets every test. Otherwise combine one failed test per component by direct sums. Its generic member G over its function field K therefore restricts to C. This proves the minimum-rank assertion.

Take d=μ_g finite and include a test (T₀,F₀) excluding smaller positive dimensions. The component has dimension-d representations. Work on a nonempty smooth affine open X in its reduction passing this test. Any nonzero map between two d-dimensional representations passing the test is invertible since its image passes too. This remains true over extension fields of Ω. No closed fiber B_x can become the generic module after scalar extension. Its matrices lie in a finite extension L_x/k, so its further scalar extension restricts to a sum of copies of a nonzero finite k-module. In contrast any scalar extension of G restricts to a sum of copies of G in C. The core has no nonzero finite object and is summand-closed.

Thus the orbit of each closed point has proper closure in the component. A dense orbit would contain an open and identify the geometric generic module with a constant one. In particular X has positive dimension. Choose κ fibers so that no one is isomorphic to a conjugate of another by an automorphism of Ω over k. The matrices of each fiber have only finitely many conjugates, and those with orbit meeting X again have proper orbit closure there. At each step one avoids fewer than κ proper closed subsets of X by the affine Noether normalization argument of Claim 9.

## The finite k-modules

For each chosen fiber fix its form over L_x and let B_x⁰ be that form restricted to k. Its torsion radical is stable under L_x by functoriality. If proper and nonzero it would pass the minimum test over L_x. The incoming vanishing follows by inclusion and the outgoing vanishing by membership in t. Extension to Ω contradicts minimality. Consequently B_x⁰ lies either in t or in f.

The B_x⁰ are pairwise Hom-orthogonal. Indeed Ω⊗ₖL_x is a finite-dimensional commutative Artinian Ω-algebra. A composition series over this algebra has residue factors Ω with L_x-structure given by embeddings into Ω. Since the chosen form is free over L_x, the corresponding filtration of (B_x⁰)_Ω has conjugates of B_x as its factors. This works with repetitions for inseparable extensions. Conjugates still pass the same k-defined minimum test. Between factors belonging to distinct chosen fibers every map vanishes by minimality and the orbit choice. Filtration and scalar extension give the assertion over k.

## The core objects

As in Claim 9, at x take the discrete valuation ring R of K given by order in the regular local ring of X at x. Let z be a uniformizer, Λ_x the free R-lattice from the matrix family and P_x=G/Λ_x. Its reduction Λ_x/zΛ_x is the scalar extension of B_x to the residue field. Thus the layers of Λ_x/zⁿΛ_x and z⁻ⁿΛ_x/Λ_x are sums over k of B_x⁰. The filtration of Λ_x is separated and the latter stages exhaust P_x.

When B_x⁰∈t, the lattice Λ_x belongs to C. It lies inside G, and for each F∈f the finite R-module (D_k F)⊗_AΛ_x has zero reduction and hence vanishes by Nakayama. When B_x⁰∈f, P_x belongs to C. It is a quotient of G, and incoming tests vanish on every stage by its layers and then on the union. For distinct chosen x,y, the same Nakayama argument gives Hom_A(Λ_x,B_y⁰)=0. Separation and the layers give Hom_A(Λ_x,Λ_y)=0. The layers of P_y give Hom_A(B_x⁰,P_y)=0 by finite generation, whence Hom_A(P_x,P_y)=0 by the stages of P_x.

At least one side of the partition has size κ. Its indicated objects are nonzero and pairwise Hom-orthogonal in C. Generating torsion classes from t and members of any subfamily gives the required order embedding since an omitted member receives no maps from any generator.

## Consequences for the finite tests

If μ_g is infinite, choose for each d tests T_d,F_d excluding dimensions 1 through d even over Ω. The finite endpoints tors(T_d) and {}^⊥F_d agree through dimension d by dividing an object of the upper endpoint by its lower torsion radical. Every T∈t thus lies in some tors(T_d). Every F∈f belongs to the torsion-free class generated by F_d for d≥dim F, since a nonzero map from the upper endpoint into F would have image in the lower one and hence in t. In particular every finite fiber has t and f countably generated on their respective sides.

For infinite k, finiteness of μ_g is equivalent to bounded k-dimension of witnesses for all the finite tests. Indeed X descends to some finite extension L/k, including a finite surjective Noether normalization to affine space over L. For each test a nonempty open remains. The image of its proper closed complement is proper closed by finiteness and dimension. An L-rational point outside this image exists since L is infinite, and a point in its fiber has residue degree at most the fixed number of module generators in the normalization. Restrict its representation to k, giving a uniform bound. The converse is immediate. Over finite k the k-witnesses can never have a uniform bound, since there are only finitely many modules through any fixed dimension and no nonzero finite module belongs to C.

## Canonical implications

The commutative-field obstruction to finite nontrivial fibers works over every field. Geometric witness dimension gives a formulation valid also over finite fields.
