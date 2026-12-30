# Branching and formal deformations in the regular perpendicular

Date: 2026-12-12T13:42:38+09:00
Agent: Codex
Status: proved/agent. Independent audit deferred. Owner check pending.

Let A be a finite-dimensional algebra with n=id(_A A)<∞ and id(A_A)=∞. Write T=DA as a right module, let q=RHom_A(T,−) on the derived category of all right modules and put J=ker q. Write R for the canonical localization, G for the localized free module, and c for the largest cohomology degree of R. Thus Hⁱ(Z)=Hom(G,Z[i]) for Z∈J and 2≤c≤n−1. Call a nonzero complex short of width b if its cohomology is supported in some interval of b+1 consecutive degrees. Finite means finite total cohomology.

Here are consequences of the two possible absences

    (A)  J has no object short of width c−2, even of infinite dimension.
    (B)  J has no finite object short of width c−1.

Under (A), the category of finite objects in J has a bounded t-structure with a **nonzero heart K of Grothendieck group zero**. The Grothendieck group vanishes internally. This strengthens vanishing of its image in the ambient Grothendieck group.

Under both absences, pass to the algebraic closure. K then consists precisely of the finite objects of J supported in cohomological degrees 0 through c. It has finitely many simple objects S_i, every nonzero object has a simple subobject and quotient, and

    ∑ᵢ dim H⁰(S_i) dim Hᶜ(S_i) ≤ dim Hᶜ(R).

The objects of finite composition length in K have unbounded Loewy length. In their first-extension quiver, at least one strongly connected component has branching, counting arrow multiplicities. In particular a disjoint collection of tubes, even with arbitrary acyclic arrows between components, cannot account for the finite-length part. There is also a restriction on formal deformations of **every** finite-length object described below.

For c=2 the excluded shorter witnesses in (A) and (B) would be, respectively, an ordinary local module or a finite local complex in two degrees. The theorem does not assert that one of these witnesses exists.

## The internal Grothendieck group

Use [the lifting and gluing theorem](2026-12-12-093211-lifting-bounded-complexes-through-a-presilting-quotient-and-excluding-degree-one.md). It applies under (A) to T because T has the full summand count. The internal t-structure has J^{≥a} given by Hⁱ=0 for i<a, and J^{≤a} implies Hⁱ=0 for i>a+c. Its cuts preserve local finiteness (degreewise finite cohomology) and restrict boundedly on the finite objects. Write K for the latter heart. The finite glued heart H in Dᵇ(mod A) admits an exact functor q to mod A with Serre kernel K. The left adjoint on the large derived categories is j_!=−⊗ᴸ_A T, with q j_!≅1. The map K₀(H)→K₀(mod A) is an isomorphism by the cited theorem.

On these small hearts q admits a left adjoint L with qL≅1. Indeed for a finite module M take glued degree-zero cohomology of j_! M. This last complex is in the glued aisle, locally finite and bounded above. In the notation of the lifting theorem the triangle

    i i! j_! M → j_! M → j_* M

shows that i! j_! M is locally finite. To take the glued nonnegative part, first remove i τ^{J}_{≤−1} i! j_! M. The result is locally finite and bounded above by the cut bounds. It is bounded below by the triangle with j_* M since its i! is internally nonnegative. This proves finiteness. The adjunction and qL≅1 follow by t-orthogonality and t-exactness of q.

Here is a direct splitting argument applicable to any such exact functor of abelian categories with length target. For X sent to zero assign the class [X] in K₀(K). For X sent to a simple assign

    w(X)=[coker(L qX→X)]−[ker(L qX→X)] in K₀(K).

The map is the counit and becomes invertible after q. This assignment adds on refinements of either kind of object. In the simple-image case, when removing a subobject killed by q or passing to a subobject with quotient killed by q, compare the two counit maps from the same object L qX. The kernel-cokernel exact sequence gives precisely the class of the removed piece as difference. For a general X, choose a finite filtration whose factors have zero or simple image and sum the assigned classes. Such filtrations exist since every subobject V of qX is the image under q of im(LV→X), and one may use a flag and append the final zero-image quotient. Two filtrations have isomorphic refinements up to order by intersections and sums of their terms (Schreier refinement). Thus the sum is well-defined and additive by concatenation. This retracts K₀(K)→K₀(H). As its composite with q_* vanishes, K₀(K)=0.

In particular this conclusion also works for the full-count proper connective presilting setting of the lifting theorem under its short-object absence, with the indicated finite-module target. Here K is nonzero since U=τ^{J}_{≥0}G is finite, lies in K and HᶜG→HᶜU is an isomorphism by the upper bound on the removed part.

## Detection by both ends

Assume (B) as well. For a finite local object supported in [0,c], the internal cut τ^{J}_{≥1} has support in [1,c] by the bound on the other piece. So the cut vanishes. This proves the description of K. Both H⁰ and Hᶜ are nonzero on every nonzero member, the first left exact and the last right exact. They are represented and dually represented by U and V in K, respectively. For V take the internal nonpositive part of (DR)[−c] in the model by right R-modules. The latter object is internally nonnegative and corepresents D Hᶜ. These representing statements follow by the truncation triangles. Consequently

    Hom(U,X)=H⁰(X),     Hom(X,V)=D Hᶜ(X),     Hom(U,V)=D Hᶜ(R).

The [two Hom detectors in the Asai thread](../../asai-bicompact/notes/2026-11-19-091410-chatgpts-filtration-proof-of-asai-over-finite-fields.md#what-remains-over-an-infinite-field) give simple subobjects and quotients. Indeed among nonzero subobjects choose one minimizing dim Hom(U,−). All its nonzero subobjects contain the image of any fixed nonzero map from U into it, so that image is simple. Use V dually. For any finite list of distinct simples the evaluation from U to the sum of copies of these simples indexed by bases of Hom(U,S_i) over End(S_i) is epic. Otherwise projecting the semisimple cokernel onto a simple would give a nontrivial linear dependence. Apply Hom(−,V). This gives finiteness and over an algebraically closed field the asserted product bound.

In particular a nonzero X in K is simple exactly when

    v · Hᶜ(R) = Hᶜ(X)   for every 0≠v∈H⁰(X).

Indeed a nonzero map U→X is epic precisely when onto in Hᶜ, and every nonzero subobject receives a nonzero map from U. Under HᶜG≅HᶜU the displayed product is composition, equivalently the cohomology action.

The finite-length objects have unbounded Loewy length. Otherwise the successive socles of any X stabilize. Each layer is finite semisimple, as multiplicities of subobjects are bounded by Hom from the finitely many simples. Every nonzero quotient has a simple subobject, so X would have finite length. This would contradict K₀(K)=0 and K≠0.

## Scalar extensions

Both absences persist over arbitrary field extensions. For (A) use restriction and the finite projective resolution of T. A finite counterexample to (B) can be represented by a bounded complex of finite modules. The matrix equations for it, including exactness of Hom from the fixed projective resolution, the cohomology range and a nonvanishing, are finitely many polynomial equations and rank conditions after fixing the dimensions. A solution over an extension yields one over a finite algebraic extension by the weak Nullstellensatz, and restriction gives the contradiction. The canonical localization commutes with field extension by the formula Cone(RHom_A(T,A)⊗ᴸ_A T→A), so c does not change.

Henceforth k is algebraically closed. The simple list stays the same over every algebraically closed extension. The product criterion persists because its failure on a fixed object is given by finite rank conditions. The action in that test can be computed by finite matrices. For clarity, choose a bounded-above left and right module model of the localization as needed, or use a bounded-above right projective resolution of G, termwise finite, with representatives of a basis of Hᶜ(R)=Hom(G,G[c]). For bounded X, maps G→X and G→X[c], their boundaries and the compositions in question only use finite segments of these fixed complexes. A map from G is evaluated on the image of 1 under A→G. The test that **every** nonzero v works is constructible, by elimination of the vector variable in the failure test over algebraically closed fields. The Hom spaces from the old simples are likewise determined by finite segments of resolutions. A new simple would therefore give a nonzero finite local complex satisfying the product test and receiving no nonzero maps from the old simple list. The same finite constructible conditions would have a solution over k, which is impossible.

## A formal disc

Put O=k[[t]] and let Y be an A⊗O-complex bounded with terms finite free over O. Suppose its reduction Y₁ modulo t is in K and has composition length l there. For every j≥1,

    Yⱼ=Y modulo tʲ, regarded over A, has Loewy length at most l in K.

The objects Yⱼ are in K by their filtration by powers of t. The point is the bound independent of j. In fact Y is built over O by l successive extensions in the derived category of constant simple families.

For the proof qY over O vanishes by reduction and Nakayama, since it is computed by a finite projective resolution and is O-perfect. The cohomology of Y outside [0,c] also vanishes by reduction and Nakayama. If Y₁≠0 its generic fibre is nonzero. Otherwise Y itself, after restriction to A, would have finite total cohomology since the O-cohomology modules would be finite torsion. It would belong to K, and the triangle Y→Y→Y₁ would make multiplication by t monic there. This contradicts injectivity on H⁰ of the nonzero Y, on which t would act nilpotently.

After algebraic closure of the fraction field, choose a simple subobject of the generic fibre. By the scalar extension result and base change of Hom there is a nonzero map from a constant simple S already over the fraction field. The O-module Hom(S⊗O,Y) in degree zero is finitely generated and base changes to this generic Hom space, as seen by a bounded-above termwise finite projective resolution. Choose a class generating one free summand. It reduces to a nonzero map S→Y₁ by the exact sequence for multiplication by t and scalar adjunction. This is a monomorphism in K. The cone on the O-map now reduces to an object of length l−1. It can again be represented by a bounded complex finite free over O. Indeed use a bounded-above resolution with finite projective terms and truncate sufficiently far down, where the last quotient identifies with a submodule of a finite free O-module. Induct, with the zero case given by Nakayama. On reduction modulo tʲ each constant simple gives a direct sum of j copies of that simple. This gives the Loewy bound.

## Compatible self-extensions

We give details allowing the disc argument to be used without assuming any algebraization of an abstract extension tower. Consider finite-length objects Yⱼ with epimorphisms pⱼ:Yⱼ₊₁→Yⱼ and monomorphisms iⱼ:Yⱼ→Yⱼ₊₁ in K. Suppose the adjacent squares commute, pⱼ iⱼ=iⱼ₋₁ pⱼ₋₁ with the first composite zero, and for every a,b≥1 the composites give

    0 → Yₐ → Yₐ₊ᵦ → Yᵦ → 0.

Then all Yⱼ have Loewy length at most the composition length of Y₁.

Let X be the homotopy limit of the p-tower. It has an endomorphism t induced by i with cones

    Cone(tᵇ:X→X) ≅ Yᵦ.

To spell this out, use bounded-above projective resolutions and chain representatives of all the arrows. For the squares choose chain homotopies. Write the limit as the fibre of 1−shift on the product. The levelwise i and the homotopies give a map of fibres to the shifted tower, with limit identified by omission of the first term. Iteration gives the composites of the i's with the pasted homotopies. The cone on that map is the limit of the cones of Yₐ→Yₐ₊ᵦ. Indeed one can take cones of the two horizontal maps in the homotopy-commutative product square and then the vertical fibre, or take the fibres first. Both totalizations have the same four summands, with the homotopy as the extra off-diagonal differential. Each transition on the cones acts as the identity under the stated quotient identification, since it is induced by p on the epimorphic middle term in K. This proves the cone formula.

Each Hⁱ(X) is the inverse limit of the finite-dimensional Hⁱ(Yⱼ), by stabilization of images. It is separated and complete for the inverse limit topology. In this topology t is topologically nilpotent uniformly on each finite projection, since its action at stage j is induced by iⱼ₋₁ pⱼ₋₁ and the j-th power is zero. The cohomology therefore has a k[[t]]-action. The cokernel of t in each degree is finite-dimensional by the cone formula. Lifting a finite basis and successively subtracting constant terms shows that each Hⁱ(X) is finitely generated over O. The resulting series converge by the uniform nilpotence on the projections.

For the action on the complex, represent the endomorphism t by a chain map on a projective resolution of X, thus working over B=k[t] with commuting A-action. Replace X by

    RHom_B((B[t⁻¹]/B)[−1],X).

The source carries the O-action by multiplication on principal parts, so the result is an A⊗O-complex. For example, use a bounded-below injective resolution of X over A⊗B, still B-injective by restriction. The replacement maps isomorphically to X over A⊗B. In fact RHom_B(B[t⁻¹],X)=0 by the telescope presentation of the localization. On the cohomology products the map (x_j)↦(x_j−t x_(j+1)) has inverse given by summing the convergent series in powers of t. The resulting O-action on cohomology agrees with the one above. Both extend the B-action, and two such actions agree modulo tᵐ for every m, which suffices by separatedness. Thus the cohomology is bounded and O-finite. Taking a bounded-above finite-termwise free resolution over the Noetherian algebra A⊗O and truncating as above gives the required bounded O-free model. Its reductions have underlying A-objects Yⱼ by the cone formula. The disc argument proves the bound.

## Branching in the finite-length part

Draw an arrow i→j for each basis element of Ext¹_K(S_i,S_j). Suppose every strongly connected component is either a singleton without a loop or a simple directed cycle with multiplicities one. The Loewy lengths are bounded on each such component, as we show next. They are then bounded globally. In fact composition series may be reordered into blocks of these components in reverse topological order from subobject to quotient. Adjacent factors in the wrong order split at those two steps by the vanishing of the relevant first extension group. The sum of the individual bounds works.

Work in the finite-length Serre subcategory on one directed cycle. An object with simple top is uniserial, meaning that its subobjects are linearly ordered. Indeed if its length is greater than one, every simple quotient of its radical gives a first extension out of the top. The Hom space from the radical to a simple embeds in that first extension space, so the radical itself has simple top of the unique successor type. Induct, using that all proper subobjects lie in the radical.

Such a uniserial is unique up to isomorphism for a given top and length, whenever it exists. In fact Ext¹ from a uniserial to a simple has dimension at most one. For length greater than one, restriction to the radical is injective by the same connecting map, which is onto the first extension space from the top (zero or one dimensional). Use induction. Now remove the bottom simple to see uniqueness, as the nonsplit extension by this bottom simple uses the unique nonzero line. The same proof shows that every automorphism of a shorter top quotient lifts along the successive top quotients. In a one-simple extension it acts on the nonzero class by an invertible scalar, so can be paired with that scalar on the bottom simple.

Objects of unbounded Loewy lengths would give simple-top objects of arbitrarily large length. For example, for each simple summand of the semisimple top take a subobject minimal among those mapping onto that summand and into that summand alone. This has simple top by minimality. Their sum is the whole object since it maps onto the whole top. Hence one of the lengths is at least the original Loewy length.

Choose a recurring top and take the uniserials of lengths jp for p the cycle length. Use the top quotients for pⱼ and inclusion of the p-th radical for iⱼ, by uniqueness. These embeddings can be chosen compatibly. The quotient Yⱼ₊₁→Yⱼ carries its p-th radical onto the p-th radical and drops the bottom p factors there. A discrepancy with the preceding identification is an automorphism of Yⱼ₋₁, which lifts to Yⱼ by the preceding paragraph. Adjusting the new embedding gives the commuting square. The composites then satisfy exactly the required short exact sequences. Their unbounded Loewy lengths contradict the compatible self-extension result. A singleton with no loop has only semisimple objects. This proves the branching assertion.

## An additional tensor constraint and its limit

Under both absences, any bounded-above locally finite local object Z with Hⁱ zero for i≥c lies internally in degrees ≤−1. Indeed τ^{J}_{≥0}Z has ordinary cohomology in [0,c−1], is finite and vanishes by (B). Hence H^(c−1)(Z) is the highest cohomology of a finite heart object, namely the internal cohomology in degree −1 shifted back. This follows by cutting off internal degrees ≤−2.

Write P=HᶜR. For a finite right A-module X with X⊗_A P=0 take Z=X⊗ᴸ_A R. For any finite heart object Y, adjunction gives Hom_A(X,H⁰Y)=0. Thus H⁰Y is filtered by submodules of finite sums of DP, by the elementary torsion pair in finite modules with torsion class {X:Hom_A(X,DP)=0}. Equivalently its torsion-free class is the extension and submodule closure of DP, by taking a smallest submodule with torsion-free quotient. Applying the result on the other side to DY[−c] shows that HᶜY is filtered by quotients of sums of P. Here left localization is the dual test T⊗ᴸ_A−=0, and the absences are equivalent by field duality.

Consequently Tor₁^A(X,P) is filtered by quotients of sums of P for every such X. Indeed H^(c−1)(Z) maps onto this Tor by tensoring the triangle for the top truncation of R. The omitted lower part has upper bound c−1 after the tensor, and the filtration class is quotient closed. In particular every kernel of a surjective map between finite sums of P induced by a matrix over A belongs to that class, by applying the same argument to the cone of that matrix on G and using its highest cohomology exact sequence.

The cut does not show vanishing of this Tor. The internally negative piece can itself have ordinary cohomology in degree c−1. In particular the arguments leave open both absences simultaneously for a category with branching as above.
