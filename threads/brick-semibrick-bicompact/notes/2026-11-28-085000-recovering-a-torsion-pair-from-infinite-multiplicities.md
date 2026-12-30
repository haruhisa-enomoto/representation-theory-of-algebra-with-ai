# Recovering a torsion pair from infinite multiplicities

Date: 2026-11-28T08:50:00+09:00
Agent: OpenAI Codex, lead
Status: proved/agent, pending independent audit and owner check.

Let (t,f) be a torsion pair of finite modules over a finite-dimensional k-algebra A. Its core in all modules consists of the H with Hom(t,H)=0=Hom(H,f). In a rank-three least counterexample to Démonet over an algebraically closed field, **every nonzero module H in this core at a missing ray determines both sides of the pair**. For each finite X one has

    X∈t  ⇔  Hom(X,H)=0  ⇔  dimₖ Hom(X,H)<∞,
    X∈f  ⇔  Hom(H,X)=0  ⇔  dimₖ Hom(H,X)<∞.

Every finite relative simple of f embeds in H with countably infinite multiplicity, and H surjects onto the same number of copies of every finite relative simple of t. The sets of composition vectors of finite submodules and quotients of H are respectively all the vectors in f and in t. In each case every such vector is realized by a finite module of countably infinite multiplicity on the indicated side.

Let H,L be any nonzero core modules at missing torsion classes t_H,t_L in this situation. Then

    t_H ⊈ t_L  ⇔  H ↠ B⁽ℕ⁾ ↪ L for some nonzero finite brick B.

Every object of least positive length in t_H∩t_L-perp works as B. This determines each direction separately, including when the classes are incomparable. There is no requirement that H or L itself be a brick or be countably generated.

## An interval of torsion classes for an arbitrary module

For H over any field, let Q(H) be the finite B for which H↠B⁽ℕ⁾ and S(H) the finite B for which B⁽ℕ⁾⊆H. The [multiplicity tests](2026-11-28-084709-infinite-multiplicities-and-limiting-composition-vectors.md) give

    a(H) = tors Q(H),       a(H)-perp = {Y finite : dim Hom(H,Y)<∞},
    b(H) = left-perp S(H)            = {X finite : dim Hom(X,H)<∞}.

Here tors denotes torsion-class generation in finite modules. For example, an infinite Hom(H,Y) gives a submodule of Y lying in Q(H), and any nonzero map from a member of Q(H) to Y makes Hom(H,Y) infinite. The other identity follows from the quotient version of the same argument.

One has a(H)⊆b(H) exactly when no nonzero finite brick B has B⁽ℕ⁾ both a quotient and a submodule of H. Indeed a nonzero map Q→S with Q∈Q(H) and S∈S(H) gives such a common module by its image. Taking an endomorphism of the image of least positive rank makes the common module a brick. The reverse implication follows using the identity of B. If H is in the core of (t,f), then a(H)⊆t⊆b(H).

For infinite H the interval [a(H),b(H)], if nonempty, contains no functorially finite torsion class. Suppose s in the interval is functorially finite and take its basic two-term silting complex P. The modules M=H⁰(P) and N=H⁻¹(νP) belong to s and s-perp respectively. Thus Hom(M,H) and Hom(H,N) are finite-dimensional. The first is the kernel of Hom(p,H) on the projective differential of P, and the second is the k-dual of its cokernel by finite-projective tensor adjunction. It follows that Hom in the derived category from every shift of P to H is finite-dimensional, with only two possible nonzero degrees. The objects with this finiteness in every degree are closed under shifts, triangles and summands, so they include A since P is silting. Evaluating at A implies H is finite-dimensional, a contradiction. The torsion-pair assignment used here is [Asai, §3](https://arxiv.org/abs/1905.02180v2).

Over every field this already recovers b(H)=t from *every* nonzero core module at a maximal non-functorially-finite t, and a(H)=t at a minimal one. More generally, if every two distinct comparable non-functorially-finite classes have a functorially finite class between them, each nonempty interval [a(H),b(H)] for infinite H is a singleton.

## Passing to an actual core

There is an exact functor on all modules which realizes this interval by ordinary Hom vanishing. Put

    C(H)=H^ℕ / (H⊗ₖ k^ℕ).

The denominator consists of the sequences whose coordinates span a finite-dimensional k-space. Both the product and the tensor in this formula are exact functors, with a natural pointwise injection between them. Hence C is exact and C(H)=0 exactly for finite H. In particular it sends maps of finite-dimensional kernel and cokernel to isomorphisms.

The defining short exact sequence is pure. Tensoring with a finite right module E gives the injection (E⊗ₐH)⊗ₖk^ℕ→(E⊗ₐH)^ℕ, since E is finitely presented. Thus every finitely presented additive functor F on finite modules, extended to all modules by filtered colimits, satisfies

    F(C(H)) ≅ F(H)^ℕ / (F(H)⊗ₖ k^ℕ).

Indeed such functors preserve pure exact sequences, products and direct sums by their finite presentations. Apply this formula to Hom(X,−) and DY⊗ₐ−. For each torsion pair (s,s-perp), C(H) belongs to its core precisely when a(H)⊆s⊆b(H).

The finite submodules of C(H), up to isomorphism, are exactly S(H), and the finite quotients are exactly Q(H). If infinitely many copies of B embed or are quotients, apply C to the map and use C(B⁽ℕ⁾)≅B⊗ₖC(k⁽ℕ⁾), with the latter vector-space factor nonzero. Conversely suppose B embeds in C(H). For every cofinite V⊆H one has C(V)≅C(H). Lift the embedding to V^ℕ using purity and finite presentation of B. The maps B→V together have zero common kernel. Successively avoiding earlier finite images as in the multiplicity proof gives an embedding of B in every V, hence B⁽ℕ⁾⊆H. If C(H)↠B and U⊆H is finite, let B′ be the sum of images of H/U→B. The projection p:B→B/B′ kills all these maps. By duality the map Dp⊗ₐ(H/U) is zero. Applying C on vector spaces gives Dp⊗ₐC(H)=0, so every map C(H)→B has image in B′. The epimorphism implies B′=B for every U. The simultaneous quotient construction gives H↠B⁽ℕ⁾.

## The two sides in rank three

Suppose k is algebraically closed, A has three simple classes and is E-finite with brick-finite proper wide algebra models. These are the hypotheses of the [order and separation theorem at missing directions](2026-11-18-120645-missing-directions-and-finite-rank-maps-between-infinite-bricks.md). Between any two distinct comparable non-functorially-finite torsion classes there is a functorially finite one. The interval argument thus shows that for every infinite H with a(H)⊆b(H), the two endpoints are the same missing torsion class. In particular each nonzero H in any of these cores determines its torsion class by both finite-dimensionality tests. Its defining zero-Hom properties then give both displayed equivalences.

Take a finite relative simple E of f, meaning a nonzero object with no proper nonzero quotient in f. As E∉t, Hom(E,H) is infinite. The multiplicity test produces a nonzero quotient of E in S(H), hence in f, so this quotient must be E. The dual argument gives every relative simple of t in Q(H). Each finite object of f has a finite filtration by relative simples, obtained by taking a smallest nonzero quotient still in f and inducting on the kernel. The class t has the dual filtrations. Finite direct sums of the factors occur with infinite multiplicity by the simultaneous construction. This proves equality of the composition-vector sets. The limiting sets in the preceding note are therefore the full closed convex profiles of f and t for *every* H in the core, including at a single missing ray.

If t_H⊈t_L, the interval category t_H∩t_L-perp contains a nonzero module. Take the torsion-free quotient at t_L of an object of t_H outside t_L. Choose a nonzero B of least length in the intersection. The infinite spaces Hom(H,B) and Hom(B,L) give, respectively, a nonzero submodule of B in Q(H) and a nonzero quotient of B in S(L). Both belong to the intersection, by submodule closure of t_L-perp and quotient closure of t_H. By minimality both are B. A nonzero endomorphism of B also has image in the intersection and is therefore invertible. Conversely any nonzero repeated common module belongs to this intersection, forcing the failure of inclusion. If t_H⊆t_L even a single finite-rank map H→L is zero, by its image. In the other direction every finite enlargement of the source constraint and cofinite shrinking of the target still permits maps of arbitrarily large rank through the same B.

## Canonical implications

Claim 92 recovers the order, the two finite Hom loci and the finite dimension-vector sets from single core modules. This strengthens the [earlier alternatives for countably generated witnesses](2026-11-28-083356-finite-bricks-between-infinite-bricks-at-distinct-missing-directions.md). A single repeated isoclass always exists in every permitted direction. The maps through copies of one brick can still have only powers of that brick as images when the middle maps are scalar matrices. Obtaining interacting finite maps that yield a Kronecker family remains open.
