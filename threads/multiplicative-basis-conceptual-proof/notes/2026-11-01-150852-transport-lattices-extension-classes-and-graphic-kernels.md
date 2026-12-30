# Transport lattices, extension classes, and graphic kernels

Date: 2026-11-01T15:08:52+09:00
Agent: Codex
Status: proved/agent; constructing-agent proofs, not independently audited
or owner-checked. No computational or novelty claim.

## 1. Scope

The general characterization target remains unchanged. This note removes
invertibility from the previous local-system recognition theorem in two
different directions. For injective transports, canonical subspace lattices,
their filtration extension classes, and monodromy give an exact criterion.
For star diagrams with kernels of dimension at most one, the linear matroid
of the kernel lines gives an exact criterion. Neither criterion requires an
auxiliary tensor product or a chosen basis as input. Neither covers arbitrary
finite-dimensional algebras.

Throughout, k is any field, P is a finite nonempty connected poset, and
B=I(P,k) has incidence basis b_xy, x≤y, with b_xy b_yz=b_xz. A right
B-module M is a diagram of finite-dimensional spaces M_x and maps
T_xy:M_x→M_y, with T_yz T_xy=T_xz. Put

    A(P,M) = [ k  M ]
             [ 0  B ].

The new vertex is *. Thus e_*Ae_x=M_x, and multiplication by b_xy on
that corner is T_xy. All other products are determined by these rules and
the incidence algebra. We include zero fibers. A normed multiplicative
basis contains the primitive identities and is adapted to all radical powers.

The displayed configuration is categorical data: its corners are Hom spaces
between indecomposable projectives, and its transports are composition maps.
An identification of the old full subcategory with an incidence algebra is
part of the hypothesis. Changes of this identification are addressed by the
single scalar twist below. The criteria therefore decide the algebra, not
merely whether one fixed incidence basis can be extended.

## 2. Canonical lattices for injective transports

Assume until §6 that every T_xy is injective. Let (L_x) be the least family
of collections of subspaces with the following properties:

- 0 and M_x belong to L_x;
- each L_x is closed under sums and intersections;
- T_xy(U) belongs to L_y for U∈L_x, and T_xy⁻¹(V) belongs to L_x for V∈L_y.

These collections are defined without any choices, but need not initially
be finite. Scalar changes of the maps T_xy leave them unchanged.

### Lemma 2.1

If L_x is distributive, then it is finite, with at most 2^(dim M_x) elements.
If every L_x is distributive, T_xy induces a lattice isomorphism

    L_x → {V∈L_y : V⊆Im T_xy}.

**Proof.** Any finite subset of a distributive lattice generates a finite
distributive sublattice: each lattice expression can be written as a join of
meets of the generators. A finite distributive sublattice of the subspace
lattice of an n-dimensional space has height at most n. Its poset of
join-irreducibles has at most n elements, so it has at most 2^n elements.
Applying this bound to arbitrary finite subsets proves the first assertion.

An injective linear map preserves sums and intersections of subspaces.
Its image belongs to L_y, and every V∈L_y contained in that image is the
image of its inverse image in L_x. These image and inverse-image maps are
inverse lattice homomorphisms on the indicated interval. □

For completeness, the elementary finite distributive-lattice facts used here
follow by writing every element as the join of the join-irreducibles below
it. Distributivity makes a join-irreducible join-prime, so this identifies
the lattice with the order ideals of its join-irreducible poset. A maximal
chain of ideals adds one element at a time, giving the height assertion.

Suppose now that every L_x is distributive. Write J_x for its nonzero
join-irreducibles. For p∈J_x, let p⁻ be its unique maximal proper lattice
subspace, and set

    W_(x,p)=p/p⁻,       h_x(p)=#{q∈J_x : q⊆p}.

An interval below a lattice element has exactly the global
join-irreducibles lying below that element. Lemma 2.1 consequently shows
that T_xy sends p∈J_x to a member of J_y, sends p⁻ to (T_xy p)⁻, and
preserves h. It induces an isomorphism on the W spaces.

Define a finite poset E with elements (x,p), p∈J_x, by

    (x,p)≤(y,q)  iff  x≤y and T_xy(p)=q.

The spaces W_(x,p) and the induced maps form a local system W on E.
Let π:E→P be the projection. Height h is constant on each connected
component of E. Empty E is allowed.

### The canonical filtration

For d≥0 define

    (F_d M)_x = Σ_{p∈J_x, h_x(p)≤d} p,       G_d=F_d M/F_(d−1) M.

Here F_0=0, and d runs through 1,…,D, where D=max_x dim M_x. The
preservation of h makes each F_d a B-submodule, and F_D=M. There are
canonical decompositions

    (G_d)_x = ⊕_{p∈J_x, h_x(p)=d} W_(x,p).                 (2.1)

Indeed, the join-irreducibles of height at most d form an order ideal.
Every strict predecessor of p has smaller height. Thus
p∩(F_(d−1)M)_x=p⁻ when h_x(p)=d. Distinct join-irreducibles of that
height have intersection contained in the lower layer, and distributivity
gives the same assertion for intersection with the sum of the others.
This proves (2.1). Its transport sends each summand isomorphically to
its indicated summand, with distinct source summands having distinct targets.

The filtration determines actual extension classes

    ξ_d ∈ Ext¹_B(G_d,F_(d−1)M)

of the short exact sequences 0→F_(d−1)M→F_dM→G_d→0. All ξ_d vanish
exactly when this filtration splits as a B-module filtration. No assertion
about vanishing of the entire Ext group is intended.

## 3. Recognition theorem for injective diagrams

### Theorem 3.1

Suppose all T_xy are injective. Then A(P,M) has a normed multiplicative
basis if and only if the following three conditions hold:

1. Every transport lattice L_x is distributive.
2. Every canonical extension class ξ_d is zero.
3. There exists one rank-one k-local system ψ on P such that, on every
   connected component of E, the monodromy of W⊗π*ψ is a permutation
   representation over k.

A permutation representation means the linearization of a finite group-set.
The same ψ must work on all components. Independent componentwise twists
are not allowed.

**Necessity.** Conjugate a normed basis so its primitive identities are
the displayed ones. Its vector in each old corner is c_xy=s_xy b_xy,
where s_xy≠0. Since all incidence products are nonzero, multiplicativity
forces s_xy s_yz=s_xz. Thus s is a scalar local system on P.

The action of c_xy on M is s_xy T_xy. It takes every basis vector to a
basis vector or zero. Injectivity excludes both zero images and repeated
images, so these maps are injections of bases. Images and inverse images
of coordinate subspaces are coordinate, as are sums and intersections.
Every L_x is therefore a lattice of coordinate subspaces, proving (1).

For a basis vector v in M_x, let p(v) be the smallest member of L_x
containing v. It is join-irreducible: if p(v)=U+V, the coordinate property
puts v in U or V, so minimality makes one equal to p(v). The vectors with
p(v)=p span a complement of p⁻ in p. To check this, the basis vectors in
p⁻ have strictly smaller minimal members, whereas every vector in p with
a proper minimal member lies in p⁻. These complements partition the basis.

Moreover p(T_xy v)=T_xy p(v). One containment follows from minimality.
The smaller candidate is contained in Im T_xy, so its inverse image
contains v; minimality at x proves the reverse containment. Hence the
complements grouped by h form B-submodules, and their direct sum splits
the canonical filtration. This proves (2). Their quotient bases on W are
transported bijectively by the twisted maps, proving (3) with ψ=s.

**Sufficiency.** By (2), choose a B-module isomorphism

    M ≅ ⊕_d G_d.

By (3), choose local-system bases on W⊗π*ψ transported bijectively along
E. Such bases exist exactly when its monodromy is a permutation
representation: choose a permutation basis at a basepoint and transport
it along paths; different paths give the same basis as a set. Use (2.1)
to obtain bases of the G_d fibers. For a scalar cocycle s representing ψ,
every s_xy T_xy now maps a basis injectively into a basis. Transfer these
bases across the module isomorphism and use c_xy=s_xy b_xy in B.
Together with e_*, these vectors form a multiplicative basis of A(P,M).

It is normed. Write J=rad A. In B, each corner of J^n is either its
whole one-dimensional corner or zero. For n≥1,

    e_*J^n e_y = (M rad(B)^(n−1))_y.

This is a sum of images of transports along strict chains of length n−1
ending at y (and is M_y when n=1). Every such image is coordinate in the
constructed bases. Their sum is coordinate, so every J^n is adapted. □

All three conditions are invariant under diagram isomorphisms. Changing
the incidence identification rescales transports by a scalar cocycle;
the lattices are unchanged, the induced twisting equivalence preserves
zero extension classes, and condition (3) absorbs that scalar cocycle.
Thus the criterion has no residual dependence on an incidence basis.

The lattice part has a finite stopping rule. Iteratively add the prescribed
images, inverse images, sums and intersections. A distributivity failure,
or more than 2^(dim M_x) distinct subspaces at some vertex, certifies failure.
Otherwise the bounded collections stabilize and can be tested directly.
This is an exact finite procedure given exact linear algebra, not a
complexity bound or a computation performed here. Extension splitting is
a linear condition on sections. For finite tame monodromy, permutation
recognition can be expressed using the multiplicities of transitive
permutation modules, as in the preceding local-system note; the common
twist condition must still be retained.

### Two specializations

If every transport is an isomorphism and M is nonzero, L_x={0,M_x},
E=P and F_1=M. The theorem becomes exactly the previous rank-one-twisted
permutation-monodromy criterion.

If P has a greatest element t, distributivity alone suffices. Identify
every M_x with its image in M_t. The finite distributive lattice L_t
has a simultaneous coordinate basis: choose a vector-space complement
C_p of p⁻ in each join-irreducible p. Induction over the order ideals
shows U=⊕_{p⊆U} C_p for every U∈L_t. The images of all M_x belong to
L_t, so their restricted bases give basis injections on the entire
diagram. This proves normedness directly. In particular, the extension
and monodromy conditions are then automatic.

## 4. A nonzero extension invisible on the local-system layers

Let P have minimal elements x₁,x₂,s and maximal elements y₁,y₂, with
the four relations x_i<y_j and the one relation s<y₁. Put V=k² at
each of the four crown vertices and k at s. All crown maps are the
identity except

    T_(x₂,y₂)=U,       U(e₁)=e₁,       U(e₂)=e₂+e₁.

The map s→y₁ sends 1 to e₁. Every transport is injective.

At each crown vertex the transport lattice is exactly 0<L<V, with
L=ke₁; at s it is 0<k. Indeed these flags contain the image from s
and are closed under all transports and inverse transports, including U.
The height-one component of E is all of P, and the height-two component
is the crown. Both quotient local systems W are trivial. Conditions
(1) and (3) hold, with the trivial common twist.

But ξ₂ is nonzero. Restricting a splitting to the crown would split
the extension of its two trivial rank-one local systems. The resulting
rank-two monodromy would be the identity. The actual monodromy around
the crown is U or U⁻¹, depending on orientation, and neither is the
identity. Thus Theorem 3.1 proves that A(P,M) has no normed basis.

This works in every characteristic, including two. In characteristic
two the unflagged Jordan monodromy alone can be a permutation module;
the extra incoming line records the nonsplit canonical extension and
prevents a compatible basis. The algebra has dimension 20 and J³=0:
dim B=5+5=10, dim M=9, and P has no strict chain of length two.
These are symbolic counts, not a computational certificate.

## 5. Why kernels require a different invariant

A normed basis permits two different vectors to have the same image.
Its kernel can therefore contain their difference, and need not be a
coordinate subspace. There is no valid dual assertion that all canonical
kernel lattices must be distributive.

For example take a star P with center c and three leaves y₁,y₂,y₃,
with c<y_i. Put M_c=k², M_yi=k, and take maps

    T₁(x,y)=x,       T₂(x,y)=y,       T₃(x,y)=x+y.

The standard bases give a multiplicative basis of A(P,M), adapted to
its radical powers. Its three kernels are ke₂, ke₁, k(e₁−e₂), three
distinct lines in every characteristic. They generate the nondistributive
five-element diamond lattice. Here dim A=1+7+5=13 and J³=0.

## 6. Recognition by a graphic kernel matroid

Let P be any finite outward star c<y_i. Write V=M_c, r=dim V≥1,
and T_i:V→M_yi. Assume dim ker T_i≤1 for every i; surjectivity is
not assumed. On the indices with nonzero kernel, let N be the linear
matroid of the lines ℓ_i=ker T_i: a set is independent when nonzero
vectors on its indexed lines are linearly independent. Repeated lines
give parallel elements, not loops. The empty matroid is allowed.

A matroid is graphic if it is the cycle matroid of a finite graph:
its independent edge sets are exactly the forests. Parallel edges are
allowed here.

### Theorem 6.1

The algebra A(P,M) has a normed multiplicative basis if and only if N
is graphic. This holds over every field.

**Necessity.** Fix the displayed identities by conjugation as before.
Scalar rescalings of the star arrows do not change any kernel. Relative
to the resulting source basis v₁,…,v_r, a map of rank r−1 taking basis
vectors to basis vectors or zero has exactly one of two forms: one
source vector goes to zero and all other images are distinct; or no
source vector goes to zero and exactly one pair has equal images.
This follows by counting the distinct nonzero images, which are linearly
independent and number r−1. Its kernel is consequently

    k v_j       or       k(v_j−v_l).

These are precisely the edge-incidence lines on vertices 0,1,…,r,
where v₀=0. A subset of these columns is independent exactly when its
edges form a forest: cycles give signed dependencies, and deleting a
leaf proves independence of a forest. Thus N is graphic.

**Sufficiency.** The elementary representation lemma proved below puts
any k-realization of a graphic matroid, up to linear isomorphism and
independent column scalings, into an oriented incidence realization.
Remove isolated vertices of a graph realizing N and identify one vertex
from each connected component to a common root. This introduces no
new cycle and changes no cycle matroid. If d=rank N, the resulting
connected graph has d+1 vertices. Deleting the root row of its incidence
matrix therefore puts the kernel lines in the form kv_j or k(v_j−v_l)
in a basis of their d-dimensional span. Extend that basis to V.

For a kernel kv_j, the images of all the other source vectors form a
basis of Im T_i. For a kernel k(v_j−v_l), retain one of the two equal
images and all the other images. For an injective map, retain all
images. Extend each resulting image basis independently to M_yi.
Every T_i now sends basis vectors to basis vectors or zero. This gives
a multiplicative basis of A(P,M). Its only possibly proper radical-square
corners are e_*J²e_yi=Im T_i, which were made coordinate; J³=0.
The basis is normed. □

### Representation lemma and proof

Two representations over k of the same labelled graphic matroid are
equivalent under invertible row operations and nonzero column scalings.

Choose a spanning forest basis of the matroid and normalize each
representation to [I|D] and [I|D₀]. Take D₀ from an oriented incidence
matrix normalized on this forest. The supports of D and D₀ agree,
because they record the fundamental circuits relative to the chosen
basis. The entries of D₀ are 0,1,−1: the column of a nonforest edge
is the signed path in the forest joining its endpoints.

Consider the bipartite support graph, whose vertices are the rows and
nonbasis columns. A chordless cycle of length 2m specifies an m×m
submatrix with exactly two determinant terms. Over F₂, its determinant
is zero. The graphic matroid is represented by this same incidence
construction over F₂, so replacing the indicated m basis columns by
the indicated nonbasis columns gives a dependent set of the matroid.
It follows that the corresponding minor of D is also zero over k.
The same is true for D₀. Dividing the two nonzero-term determinant
relations shows that the ratios D_ij/(D₀)_ij have alternating product
one around the cycle. This includes characteristic two.

Splitting a cycle along a chord shows the same identity around every
cycle. Choose a spanning forest of the bipartite support graph and
successively assign nonzero scalars α_i to its row vertices and β_j
to its column vertices so that D_ij/(D₀)_ij=α_iβ_j on its forest
edges. The cycle identities give this on all remaining edges. Hence
D=diag(α_i) D₀ diag(β_j). Row rescaling and compensating rescaling
of the identity columns prove the lemma. A nonspanning representation
is treated first in its column span, then extended to the ambient space. □

### A small complete case

For dim V=2 the criterion covers all star diagrams: ignore zero maps,
whose target bases are arbitrary, and apply Theorem 6.1 to the others.
The result is normed exactly when there are at most three distinct
nonzero proper kernel lines. A simple graphic matroid of rank at most
two has at most three elements; conversely one or two distinct lines
give a forest matroid, and three distinct lines in a plane give the
triangle matroid. Parallel repetitions do not change the conclusion.

More generally, under Theorem 6.1 the number of distinct kernel lines
is at most d(d+1)/2, where d is their span dimension, whenever the
algebra is normed. This is only a necessary numerical bound in higher
rank; graphicness, not that bound, is the exact test.

## 7. Literature comparison and the remaining obstruction

The simultaneous-coordinate characterization of finite distributive
subspace lattices is classical. Lutz Hille, *Koszul algebras and
distributive lattices*, WS 2005/06, p. 2, states it and attributes it to
Grätzer, *Lattice theory* (1971), §2.7, Theorem 19. Hille also explains
the subspace-quiver interpretation. The original text was read at the
[Bielefeld source](https://www.math.uni-bielefeld.de/birep/activities/topics/files/ws05-hille-koszul-algebras-and-distributive-lattices.pdf).
Section 3 supplies the needed elementary argument; no new claim is
made for that lattice theorem.

The representation lemma is the graphic case of classical unique
representability of binary matroids. Charles Semple and Geoff Whittle,
*Partial Fields and Matroid Representation*, author manuscript dated
April 10, 1995, §6, manuscript p. 18, explicitly attribute uniqueness
over any representing field to T. H. Brylawski and D. Lucas, *Uniquely
representable combinatorial geometries*, Teorie Combinatorie (1976),
pp. 83–104. The [Semple–Whittle source](https://www.math.canterbury.ac.nz/~c.semple/papers/SW96a.pdf)
was checked; the original Brylawski–Lucas paper was not inspected. Their
general equivalence convention permits field automorphisms. The proof
in §6 establishes the precise linear equivalence needed here without
that extra operation. The lemma is classical, not a novelty claim.

The local catalog was searched before public discovery. Focused searches
combining multiplicative bases with matroids, and injective diagrams with
distributive subspace lattices and monodromy, did not identify these exact
algebra-recognition statements. This was not an exhaustive priority audit.
Searches also returned arithmetic-matroid uses of “multiplicative basis,”
which refer to a different notion and provide no precedent for the present
algebra question.

Theorem 3.1 separates three intrinsic mechanisms: common-coordinate
obstructions, nonsplit extensions between their canonical layers, and
monodromy of those layers. Its canonical filtration is useful precisely
because injective maps identify lower lattice intervals. With kernels,
inverse images of coordinate subspaces need not be coordinate; §5 shows
that this is a real failure, not an omitted technical argument.
Theorem 6.1 handles the first kernel case through a different classical
invariant. General maps with higher-dimensional kernels, and compositions
involving several higher-dimensional adjacent corners, remain unresolved.
Neither theorem resolves the full categorical characterization program.

## Canonical implications

- Record the injective-diagram criterion as a stronger recognition result
  than the preceding local-system case. Retain the earlier finite-monodromy
  multiplicity test and equivariant deformation theorem in their own right.
- Record the independent star-diagram graphic-kernel criterion and its
  complete two-dimensional source specialization.
- Replace “noninvertible transports” as the entire remaining boundary:
  injective transports are now covered, but general kernels and composition
  configurations are not. Keep the full program active and unresolved.
