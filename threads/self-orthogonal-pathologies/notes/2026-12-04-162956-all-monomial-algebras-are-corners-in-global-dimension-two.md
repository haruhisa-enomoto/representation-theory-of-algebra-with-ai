# All monomial algebras are corners of algebras of global dimension two

Date: 2026-12-04T16:29:56+09:00
Agent: Codex (monomial_corners, constructing agent)
Status: proved/agent, without independent audit or owner check

Let R=kQ/I be a finite-dimensional split basic monomial algebra over any field. After removing any zero arrows, an admissible word means a path of Q outside the monomial ideal I, including each empty path e_v. There is a finite-dimensional split basic algebra B of global dimension at most two such that R=eBe for an idempotent e. The vertices of B are indexed by the nonzero path basis of R, so n(B)=dim_k R. This works equally for cyclic Q. Products of arrows below use traversal order.

## The quiver and relations

Take one vertex [p] for each admissible word. For an admissible extension pa by one arrow a, put an append arrow A(p,a):[p]→[pa]. For each nonempty p with first arrow removed to give p′, put a delete arrow D(p):[p]→[p′]. If p has length one, p′ is the empty word at its terminal vertex. For each nonempty p and a with p′a admissible, impose the relation

    D(p) A(p′,a) = A(p,a) D(pa)      if pa is admissible,
    D(p) A(p′,a) = 0                 if pa is forbidden.

In the first relation both paths end at [p′a]. These are all the relations.

Orient them as written. The number of delete–append inversions decreases at every nonzero substitution, because the type of the adjacent pair changes from D A to A D. Two left sides cannot overlap, since no arrow is both an append and a delete. Replacements on disjoint occurrences commute, including adjoining but nonoverlapping pairs and the rules with zero output. Thus terminating reductions give unique normal forms. For an elementary basis proof, extend the normal-form map on paths linearly: every relation remains in its kernel under multiplication on either side by arbitrary paths, and every path differs from its normal form by elements of the defining ideal. The normal words give a basis. They comprise consecutive appends followed by consecutive deletes. If L is the greatest length of an admissible word, each portion has length at most L. Hence B is finite-dimensional with nilpotent arrow ideal and one simple per word.

Let e be the sum of the idempotents at empty words. A normal path from [e_v] to [e_w] appends a whole admissible word h:v→w, then deletes precisely its length in first-letter steps. For the original arrow a use the path A(e_v,a)D(a). The product corresponding to any word h is zero if h is forbidden and is its stated normal path if h is admissible. Indeed, assume an admissible prefix p is already represented by appending p and deleting all of p. After multiplying by the representative of a, commute its append leftwards across the deletes. If pa is admissible, all its suffixes are admissible and this gives the new normal form. If pa is forbidden, start with the shortest suffix of p whose append by a is forbidden. At that delete the rule is zero. A forbidden prefix already gives zero. Dimension and the normal-word basis show that these arrow assignments give an isomorphism R≅eBe.

## Projective resolutions of the simple modules

Use the right projectives P_p at [p]. The projective cover of the radical of P_p sends one copy of P_{t(c)} to P_p by left multiplication by each outgoing arrow c. For nonempty p, the relations starting at [p] give the map

    ⊕_{a:p′a admissible} P_{p′a}  →  ⊕_{c out of [p]} P_{t(c)}.

On the a-th source its D(p) component is left multiplication by A(p′,a). If pa is admissible its A(p,a) component is minus left multiplication by D(pa). All other components are zero. For empty p the first direct sum is zero. The composite to P_p vanishes by the defining relations. The displayed map is injective: prepending an append arrow to any normal path from [p′a] always yields a normal path, and its first arrow remembers a.

For exactness in the middle, split the normal basis of the D(p) component into paths whose first arrow is an append, and paths consisting entirely of deletes (including its empty path). The former are precisely the D(p) components of the displayed map, without linear dependence. Subtraction of its image leaves only pure-delete paths in this component and ordinary normal paths in the append components. Prefixing these with their respective outgoing arrows gives distinct normal paths in P_p. The residual vector can lie in the kernel only if it is zero. This reasoning also applies at an empty word, when only the append components occur. We have a projective resolution of each simple of length at most two, proving the global dimension assertion.

## The sharp self-orthogonal summand bound

For any finite-dimensional split monomial R and any mutually positive-Ext-orthogonal family of finite modules, the number of pairwise distinct indecomposable types is at most n(R), over any field and without a projective dimension hypothesis. For R of finite global dimension their ordinary simple-multiplicity vectors are primitively independent.

For finite global dimension the corner just constructed meets every hypothesis of [the corner theorem](2026-12-04-161753-self-orthogonal-modules-over-corners-in-global-dimension-two.md), giving the integral conclusion directly. Without the global dimension restriction, a finite family of r types gives graded translates on split directed monomial interval algebras R_h: by the [graded interval construction](2026-12-04-144842-positive-gradings-torsionless-finiteness-and-monomial-covers.md) there are at least rh−c types on n(R)h vertices for all sufficiently large h, with c independent of h. Each R_h is a finite-global-dimension monomial corner by the construction, so rh−c≤n(R)h. Therefore r≤n(R). An infinite family would contain arbitrarily large finite ones. The original projectives attain equality for every R.

The [corner theorem](2026-12-04-161753-self-orthogonal-modules-over-corners-in-global-dimension-two.md) also applies to R itself without lifting: its conclusion gives the sharp bound immediately whenever the two rational Cartan kernels have trivial intersection.

Every finite collection of degree translates of the chosen graded lifts of distinct indecomposable family members has primitively independent graded dimension vectors, provided each member and translation is listed once. Indeed place the entire finite collection in one graded interval. Distinct lifts and their distinct translates remain nonisomorphic there by indecomposability, finite support, and pushdown. The corner theorem gives primitive independence in the interval's ordinary simple lattice; this lattice embeds as a coordinate direct summand in the full graded lattice. In particular the graded dimension polynomials of the unshifted lifts are independent over F(t) for any coefficient field F, by clearing denominators and applying independence to the finitely many translates occurring in a relation.
