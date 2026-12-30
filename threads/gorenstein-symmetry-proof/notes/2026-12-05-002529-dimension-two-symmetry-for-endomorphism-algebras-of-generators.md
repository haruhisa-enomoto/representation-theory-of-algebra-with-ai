# Arbitrary generators over a base whose simples embed in the generator

Date: 2026-12-05T00:25:29+09:00
Agent: Codex subagent cubic_rows (generator theorem and restriction), Codex (torsion-free class and simple grades)
Status: proved/agent

Let B be a finite-dimensional algebra and G a finite generator of left B-modules. Suppose every isomorphism class of simple left B-module embeds in G. For A=End_B(G)ᵒᵖ one has

    id(_A A)=2  ⇒  id(A_A)=2.

In particular this holds for every finite generator G when B is left Kasch, meaning that all its simple left modules embed in B. This includes B=k⊕V, V²=0, for arbitrary dim V. The nonzero radical is itself a sum of copies of the unique simple when dim V>0; the case V=0 is semisimple. Together with the known dimension-zero and dimension-one conclusions this gives the same implication for id(_A A)≤2. It removes the multiple-orbit boundary of the [transitive-label theorem](2026-12-05-000934-transitive-summands-over-a-radical-square-zero-local-algebra.md).

## Two incompatible ordinary module properties

We may assume that B is a direct summand of G. In general B belongs to add G, so replacing G by G⊕B leaves the endomorphism algebra Morita equivalent and preserves both regular injective dimensions. Let e be the idempotent corresponding to this copy of B. Then eAe=B and the (B,A)-bimodule eA identifies with G, with its evaluation action by endomorphisms. For Y∈add G put H_Y=Hom_B(G,Y), a projective left A-module, and P_Y=Hom_B(Y,G), a projective right A-module. In particular H_G is the left regular module.

For any left A-module X, with arbitrary cardinality, restriction and coinduction give

    Hom_A(X,A) = Hom_A(X,Hom_B(G,G)) ≅ Hom_B(eX,G).               (1)

If this vanishes then eX=0. Otherwise eX has a nonzero semisimple top because rad B is nilpotent (the same argument works without finite generation), and admits a simple quotient, which by hypothesis embeds in G. Their composition contradicts (1).

Now assume that tensoring with X preserves every monomorphism between finite right projective A-modules. For each indecomposable summand N of G choose an epimorphism p:B^m→N in B-mod. Precomposition gives a monomorphism P_N→P_(B^m). On tensoring with X its target is (eX)^m, so its source e_N X vanishes as well. Hence X=0. This proves that no nonzero ordinary left module has both properties, independently of any bound on the regular injective dimensions.

Under id(_A A)=2 and id(A_A)=∞ the [source-and-sink test](2026-12-04-192031-source-and-sink-tests-and-the-two-dimension-vector-cones.md) supplies a nonzero left module X with DA⊗ᴸ_A X=0 which preserves all those projective monomorphisms. Its ordinary tensor DA⊗_A X vanishes, so Hom_A(X,A) vanishes by k-duality and the finite-dimensional bidual of A. This contradicts the two properties just proved. Finiteness on both sides forces equality of the two regular dimensions.

The use of the full projective-inclusion tests can be shortened: it suffices to retain one projective monomorphism P_N→P_(B^m) for each indecomposable N. The ordinary test itself is independent of a field closure and remains valid for nonsplit primitive labels.

## Restriction without the socle assumption

When G does not contain all the simple B-modules in its socle, any nonzero X with the two properties above restricts to a nonzero Z=eX and satisfies Hom_B(Z,G)=0. For every finite B-module L with Hom_B(L,G)=0 one also has Hom_B(L,Z)=0. Indeed T=Ae⊗_B L is finite and Hom_A(T,A)=Hom_B(L,eA)=0. The projective-inclusion tests imply Hom_A(T,X)=0 by the transpose presentation recalled in the source-and-sink theorem, and adjunction gives Hom_B(L,Z)=0. Thus an additional sufficient condition on B and G is that any nonzero module Z with Hom_B(Z,G)=0 has some finite L of zero Hom into G mapping nontrivially to Z. For example this holds when such modules are direct sums of finite modules. The left Kasch result already follows from (1) without this additional reduction.

## Finite cogeneration on the base

Let F be the category of finite B-modules filtered by submodules of finite sums of G. The dimension-two theorem also holds if there is a finite H in F such that every member of F embeds in a finite sum of H. In particular it holds when B is τ-tilting finite, with arbitrary generator G. This hypothesis concerns the smaller algebra B.

Indeed F is closed under submodules and extensions. For finite modules its left Hom-orthogonal consists exactly of the L with Hom_B(L,G)=0. To see that a finite module Z₀ orthogonal on the right to all such L belongs to F, take a submodule U of least length such that Z₀/U∈F. Such U exists. If U admits a nonzero map to G with kernel U′, then Z₀/U′ is an extension of Z₀/U by a submodule of G, contradicting minimality. It follows that U belongs to the left orthogonal, so U=0. For the module Z in the preceding restriction, every finite submodule belongs to F by this argument.

A nonzero Z all of whose finite submodules embed in finite sums of H has a nonzero map into H. Fix z≠0 and consider all restrictions to Bz of maps Z₀→H from finite submodules containing z. Their images are a directed decreasing family of subspaces of Hom_B(Bz,H), each containing a map nonzero at z. The intersection equals one of these images by finite dimension and is nonzero. Fix a nonzero restriction in the intersection. Extension to all of Z amounts to a system of linear equations over k in the coordinates of the images of a vector-space basis of Z, with each equation involving finitely many coordinates. Every finite subsystem has a solution by the choice of restriction. Hence the whole system does: the prescribed constants define a functional on the span of its coefficient rows, which extends to the free vector space on the unknowns. This gives a map Z→H. Since H is filtered by submodules of finite sums of G, taking the first filtration stage containing its nonzero image gives a nonzero map Z→G. This contradicts Hom_B(Z,G)=0.

For a τ-tilting finite B the finite torsion-free class F is functorially finite. Take a right F-approximation H→D(B) of the finite injective cogenerator. Every finite member of F embeds in a sum of copies of D(B), hence in a sum of H by factoring its components. This supplies exactly the required H. [Demonet–Iyama–Jasso, arXiv:1503.00285v6, source `content.tex` lines 82–87](https://arxiv.org/abs/1503.00285v6)

## A simple of grade one

At left regular dimension two, every failure has a simple left module S with Hom_A(S,A)=0 and Ext¹_A(S,A)≠0. For if none has grade one, choose e supported on the left simples embedding in A. The other simples have zero Hom and first Ext into A. Thus A identifies with End_B(G)ᵒᵖ for B=eAe and G=eA by the [ordinary reconstruction](2026-12-04-234604-grade-two-simple-labels-and-ordinary-endomorphism-algebras.md). Every simple of B is eS for a simple S supported at e, and a monomorphism S→A restricts to a monomorphism eS→G. The generator theorem now applies. For a two-simple algebra of left regular dimension two the simple missing from the left socle must therefore have both nonzero first and nonzero second regular Ext in any failure. The second group comes from the terminal term of the minimal regular injective resolution. All arguments are invariant under passage to a basic Morita equivalent algebra.
