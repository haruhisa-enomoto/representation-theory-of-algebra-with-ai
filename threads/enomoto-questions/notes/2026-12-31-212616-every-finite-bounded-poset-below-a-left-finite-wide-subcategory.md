# Every finite bounded poset occurs below a left finite semisimple wide subcategory

Date: 2026-12-31T21:26:16+09:00
Agent: Codex /root/magnitude (constructing agent)
Status: proved/agent. No independent audit or owner check.

This answers the finite interval aspect of [ENO-036](../QUESTIONS.md#eno-036)
exactly. Let L(A) denote the poset under inclusion of wide subcategories
of finite A-modules whose generated torsion class is functorially
finite. Given r ≥ 1 and any family F of subsets of E = {1,…,r}
containing ∅ and E, there are, over every field k,

* a connected split basic finite-dimensional quadratic monomial
  algebra A of global dimension at most two, and
* a semisimple wide subcategory W with simple objects X₁,…,Xᵣ
  of endomorphism ring k

such that W belongs to L(A) and

    add {X_i | i ∈ I} belongs to L(A)   ⇔   I ∈ F.

Every wide subcategory contained in W has this form since it is
closed under summands. Thus the principal interval [0,W] in L(A)
is precisely F under inclusion, with the prescribed simple counts.
The conditions on F are necessary since 0 and W are in the interval.

The idea of detecting failure by restricting to a Kronecker
subcategory is related to Buan and Hanson,
[arXiv:2107.01141v3](https://arxiv.org/abs/2107.01141v3),
the example with two arrows in each of two successive steps
following their discussion of Asai's Example 3.13. Here a path
parallel to a single arrow detects one prescribed forbidden subset
of any size. We prove both the obstruction and the converse directly.

## The algebra

Use quiver representations in the direction of the arrows and
write composites in function order. There is a source z, a private
source h_i and a sink d_i for each i, with arrows h_i → d_i and
z → d_i. The source z serves only to ensure connectedness.

For each B outside F, list its elements as i₁,…,i_m, and let
C = E ∖ B. Both m and the size of C are positive. Add distinct
vertices v₁,…,v_m,w for this B, suppressing B in the notation.
Add arrows

    α_j : v_j → v_{j+1}     (1 ≤ j < m),
    α_m : v_m → w,
    β   : v₁ → w,
    δ   : w → d_{i₁},
    ε_j : v_j → d_{i_j}     (2 ≤ j ≤ m),
    η_c : w → d_c           (c ∈ C).

For m = 1 there are two parallel arrows α₁ and β. Kill every
length-two path ending at any d_i except the paths δβ. There are
no other relations.

The quiver is acyclic and connected. The quotient is split basic
and finite dimensional. For a vertex u let P_u be the projective
with basis the surviving paths starting at u. The natural map
from the sum of the P_t over arrows u → t onto rad P_u has kernel
spanned by forbidden second arrows in the corresponding summands.
Indeed a surviving path from t can become zero upon prefixing
u → t only through that first pair, and then the second arrow ends
at a sink. These kernel vectors are simple projectives. This proves
the global dimension bound by resolving the vertex simples.

## A semisimple wide subcategory

Give X_i the one-dimensional spaces and identity arrow h_i → d_i.
For each B add the following identity maps between one-dimensional
spaces, reusing the same d_i.

* If i = i₁, take v₁ → w → d_i along β and δ.
* If i = i_j with j ≥ 2, take v_j → d_i along ε_j.
* If i ∈ C, take w → d_i along η_i.

All unlisted spaces and arrows are zero. In particular every α
acts by zero. Each X_i has scalar endomorphisms by connectedness
of its identity maps. Two distinct X_i have disjoint supports
except possibly at vertices w, where the outgoing identity arrow
of the target forces every morphism to be zero as well.

We verify Ext¹(X_i,X_l) = 0 for every i,l. Map a sum of projectives
onto X_i, with one generator at h_i and one for each B, the latter
at v_j when i = i_j and at w when i ∈ C. The path bases give three
types of direct summands of the kernel.

1. At any generator v_j take the branch starting with α_j.
   It follows the remaining chain up to w and has all maps to
   sinks zero by the relations.
2. At any generator w take each unused outgoing arrow, giving a
   simple projective at its sink.
3. At d_i take the differences between the path from each B's
   generator to d_i and the path from h_i. These give one copy
   of the simple at d_i per B.

This exhausts the kernel. The other surviving paths at nonsinks
are the generators and, when i = i₁, the β-vector, all mapping
to distinct basis vectors of X_i at those vertices. The only
identified nonzero images are at d_i.

A branch of type 1 has zero Hom to X_l. At its initial vertex
v_{j+1} or w every nonzero space in X_l has an outgoing identity
to a sink. The branch has zero outgoing maps to sinks there and is
generated there. If l = i, only type 3 can contribute, and arbitrary
scalars on the differences extend by using the corresponding
scalars at the separate generators for B and zero at h_i. If
l ≠ i, only type 2 can contribute. For each such B at most one
unused arrow ends at d_l, and then X_l has that arrow as an
identity from w. The scalar at the w generator therefore extends
the prescribed map. Different B use different generators. This
proves surjectivity on Hom to the kernel and hence Ext¹ vanishing.
It follows that W = add {X_i | i ∈ E} is semisimple wide. Kernels
and cokernels are computed by matrices on separate simple types,
and all extensions split.

## One obstruction for every omitted subset

Write T_I = tors {X_i | i ∈ I}. We use the elementary facts that
a torsion class is functorially finite exactly when it is Fac G for
one finite module G, and that torsion generation is filtration by
quotients of finite sums. Both are proved in the
[companion note](2026-12-31-212616-height-and-countability-of-the-left-finite-wide-poset.md#elementary-facts-about-generation).

Fix I = B outside F and restrict to the vertices v₁,…,v_m,w of
that B. This is an exact functor to a quiver with no relations.
The selected X_i restrict to R, having just β as identity on
one-dimensional spaces, and the vertex simples S_j at v_j for
2 ≤ j ≤ m. Their extensions by zero back to A are quotients of
the corresponding X_i. The restriction of T_I is therefore
exactly the torsion class U generated by R and these S_j. Indeed
restriction gives containment, while extension by zero puts every
member of U back into T_I because it is exact and preserves
quotients. A generator of T_I would restrict to a generator of U.

For n ≥ 1 take N_n with space kⁿ at all these vertices and with
β and α₂,…,α_m identities. Let α₁ be a single nilpotent Jordan
block, sending the first standard vector to zero and each later
one to the previous vector. This also describes the m = 1 case.
The first s coordinates give a submodule N_s with quotient
isomorphic to N_{n−s}, with N₀ = 0. The module N₁ contains R
and its quotient is filtered by S₂,…,S_m. Hence all N_n lie
in U.

Every map R → N_n lands in N₁ by the kernel of α₁ and the identity
β. Every map S_j → N_n is zero by the identity α_j. It follows that
a module with t filtration factors in Fac {R,S₂,…,S_m} maps into
N_n only with image contained in N_min(t,n). For the induction,
pass to the quotient by N₁ after restricting to the first factor.
This bound holds for any finite sum of copies of that module as
well. Thus no one module in U generates all N_n, as required.

## Finite generation for every allowed subset

Fix I in F. For every forbidden B either some member of B is absent
from I or I meets C. For a module M in T_I, its support lies in
the union of the supports of the selected X_i. In addition, the
following maps are surjective, with the notation local to each B.

    M(h_i) → M(d_i),
    M(ε_j) : M(v_j) → M(d_{i_j})   for j ≥ 2,
    M(δβ)  : M(v₁) → M(d_{i₁}),
    ψ = (δ,(η_c)_{c∈C}) : M(w) → M(d_{i₁}) ⊕ ⨁_{c∈C} M(d_c).

If I misses C then β onto M(w) is also surjective. Each condition
holds on every selected X_i and survives quotients and extensions,
by exactness of the vertex functors. Below we suppress M on maps.

For i in I construct G_i by adding vectors to X_i as follows,
working separately for each B. When i ∈ C make no change. When
i = i_j, extend the generator at v_j along α_j and subsequent
arrows, adding a fresh vector at each successive v_l for which
i_l ∈ I. Stop immediately before the first missing index, with
the last outgoing α zero. The original maps to sinks and the
original β are unchanged. On every new vector the maps to sinks
are zero.

If the chain reaches v_m, including the case j = m, use the
following rule for α_m.

1. If I meets C, send the last vector to a new vector at w.
2. If I misses C and i₁ is absent, use zero. Then M(w) = 0
   for every M in T_I.
3. If I misses C and i₁ is present, there is a first absent
   index p with 2 ≤ p < j, since every index from j to m is
   present and I ≠ B. Send the last vector to a new vector at w.
   Add also a fresh vector at each of v₁,…,v_{p−1}. Join these
   prefix vectors in order along the α arrows, stopping before
   v_p, and send the new vector at v₁ by β to that same new
   vector at w.

All unlisted additional maps are zero. The relations hold because
all added vectors have zero maps to sinks, and the only original
two-step nonzero maps to sinks are δβ.

The new vectors form a submodule with quotient X_i. The simple at
any added v_l with l ≥ 2 is a quotient of the selected X_{i_l}.
In case 1 the simple at w is a quotient of a selected X_c with
c ∈ C. In case 3 first take the submodule of new vectors on the
prefix together with w. It surjects onto R by killing the vectors
at v₂,…,v_{p−1}. The kernel is filtered by the corresponding
vertex simples, and R itself is a quotient of X_{i₁}. The remaining
added vectors are filtered by selected vertex simples. Thus every
G_i lies in T_I.

To see that these modules generate M in T_I, specify the image of
a generator at h_i or at any v_j with i = i_j arbitrarily. For
a generator at w with i ∈ C, specify any vector whose ψ-image
is supported in the d_i coordinate. The chosen image determines
a vector at d_i. Choose images of all the other original generators
of G_i giving this same vector at d_i, with other sink coordinates
zero. This is possible by the displayed surjections. For a generator
at v₁ use its β-image at w. The η components vanish by the
relations.

Assign the added vectors their successive α-images. Their maps to
sinks vanish by the relations, and at a missing index the target
space of M is zero. In case 3 lift the last α_m-image through
β by surjectivity. Its δβ-image is zero since δα_m = 0. This gives
the new vector at v₁, and taking successive α-images completes the
prefix because M(v_p) = 0. Hence each prescribed image extends to
a morphism G_i → M.

These images span every space M(h_i), M(v_j) and M(d_i). When
I misses C they also span M(w) by β. Otherwise the δ coordinate
of ψ is covered by β-images through the surjectivity of δβ,
and all η coordinates are covered by the selected generators
at w. Moreover every vector of ker ψ can be prescribed at any
one of these selected w generators. This proves spanning at w
in the last case too. Since M has finite dimension it is a quotient
of a finite sum of the G_i. For I empty the zero generator suffices.
This proves the required functorial finiteness, including for I = E.

## Consequences for intervals

For a finite bounded poset P with bottom 0, map each x to its
principal downset with 0 removed, viewed as a subset of P ∖ {0}.
These subsets contain the empty set and the full set among them,
and their inclusion order is P. Apply the construction after
numbering the ground set. The one-element case uses W = 0 over k.
Conversely every principal interval in L(A) is bounded. Thus the
finite principal intervals, and equally the finite intervals,
are exactly all finite bounded posets.

For instance choose a bottom, two incomparable elements above it,
two further incomparable elements above both, and a top. The
lower pair has no join and the upper pair has no meet. Either
operation in L(A), if it existed, would already lie in the
interval. Choosing a pentagon gives maximal chains of unequal
length within one interval. Choosing F = {∅,E} gives a cover
with any prescribed positive jump in the number of internal
simples. Every nonempty finite poset also occurs as the open
part of an interval, by adjoining two endpoints. In particular
the order complexes of open intervals include the barycentric
subdivisions of all finite simplicial complexes, using their
nonempty face posets.

## Canonical implications

For ENO-036 the finite interval classification coexists with
[countability and strict increase of simple counts](2026-12-31-212616-height-and-countability-of-the-left-finite-wide-poset.md).
The construction concerns ambient left finiteness. Inside W itself
every subset of its simples gives a left finite subcategory.
It gives no counterexample to the conjectures about the full
wide lattice in representation-finite type.
