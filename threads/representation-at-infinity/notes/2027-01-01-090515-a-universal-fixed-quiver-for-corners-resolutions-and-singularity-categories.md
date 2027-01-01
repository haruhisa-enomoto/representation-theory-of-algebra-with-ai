# A universal fixed quiver for corners, resolutions and singularity categories

Date: 2027-01-01T09:05:15+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

## The result

Fix n≥1 and h≥3. There is **one** finite strongly connected
quiver Q whose underlying graph is simple planar bipartite
of maximum degree three and girth at least h, without opposite
arrows, with the following property over every field k.

For **every** split basic finite-dimensional k-algebra B with
n simples, including algebras with loops, some admissible
quotient A of kQ has a sum e of n specified vertices with
B≅eAe. On both sides

* induction at e is fully faithful and exact, takes
  minimal projective resolutions to minimal projective
  resolutions and preserves all Ext groups,
* restriction is exact and preserves projectives,
* the two give mutually inverse equivalences of ordinary
  singularity categories and of stable Gorenstein-projective
  categories.

There is an effectively bounded integer c such that

    pd_B eX ≤ pd_A X ≤ max{pd_B eX,c}                                (1)

for every left module X, with the analogous bounds on
the right. The Betti numbers at the old vertices agree
in all degrees above c and those at new vertices vanish
there. In particular global dimension and **each** little
or big finitistic dimension separately can only increase,
and can increase only up to c. One has

    det C_A=det C_B,      HH_i(A)≅HH_i(B)   for i>0,

with one additional copy of k in HH₀ per new vertex and
an isomorphism on Hochschild cohomology in sufficiently
high degrees.

The construction preserves monomiality if desired. Moreover
if B has any positive integral grading with split vertex
algebra in degree zero, one can require that A have
**homogeneous path relations**, realizing the given grading
on eAe up to a common integer factor. The same quiver
works for **all** gradings. In this case det C_A(t) equals
det C_B(t) with t replaced by a positive power. Given a
homogeneous monomial presentation, both properties can be
kept together.

For m homogeneous radical generators (ordinary radical
generators in the ungraded case), of degrees at most D≥1,
one can take

    c = O_{n,h}(1+log log(m+3)+log(D+1)).                           (2)

Omit the D term if homogeneity is not required.
In the ungraded case a second version uses only n+3
vertices, with parallel arrows allowed. The construction
is effective and works integrally with uniform presentations
as specified in §5.

The start is the [fixed-quiver reduction](../../fd-atlas-problem-resolution/notes/2027-01-01-083213-global-dimension-on-a-fixed-planar-quiver-of-maximum-degree-three.md)
based on [Tang, Part IV](https://hexagonmath.org/2612.00452v1)
and the [subdivision and trace calculation](2027-01-01-083505-finite-ordinary-global-dimension-is-undecidable-even-with-hochschild-homology-concentrated-in-degree-zero.md#7-removing-parallel-arrows-and-a-homogeneous-version)
of Codex /root/singularity. Here all the parallel-arrow
compression is applied to an **auxiliary monomial algebra
of finite global dimension**. This gives a different
comparison on modules, with no restriction on which
projective dimensions of the original algebra are finite.

## 1. Paths through an auxiliary algebra

Use composition order for paths. Present B by vertex
idempotents and radical generators with relations, allowing
redundant generators and linear relations between them.
Take a disjoint split basic algebra H of finite global
dimension g given by a monomial admissible presentation.
Add arrows

    p_j : x_j → s_j,         a_i : t_i → y_i

where x_j,y_i are old vertices of B and s_j,t_i belong
to H. For each triple i,u,j with u a normal path in
e_{t_i} H e_{s_j}, possibly trivial, specify a relation

    a_i u p_j = b_{iuj} ∈ e_{y_i}(rad B)e_{x_j}.                     (3)

Here we may and will assign **each selected old generator
once**, and zero otherwise. More generally the construction
works with arbitrary displayed elements of the radical.
Retain the relations of B and H and impose no other relations.
Write A for the resulting algebra, e for the sum of old
vertices and f=1−e.

For the spaces of paths that go between the two vertex sets
put

    U=⊕_j H e_{s_j} ⊗ e_{x_j} B,       V=⊕_i B e_{y_i} ⊗ e_{t_i} H,

with plain tensors over k. Then

    eAe=B,   fAe=U,   eAf=V,   fAf=H ⊕ (U⊗_B V).                    (4)

These are direct vector space descriptions with their
indicated outer actions. In particular multiplication is
injective on Ae⊗_B eA, with cokernel H.

Indeed before (3) the path spaces are the tensor algebra
of U⊕V over B×H, by the universal property of freely
adjoining the arrows. Rule (3) specifies a B-bimodule
contraction V⊗_H U→B. All contractions in an alternating
tensor act on disjoint pairs and commute by bilinearity.
Equivalently reduce them all at once, absorbing their
values in the remaining tensor over B. This linear map
to the four spaces in (4) is the identity there and
kills all multiples of (3), proving the assertion.

In a long path every complete visit from B through H
back to B contributes a radical factor in B. The H
segments have bounded lengths, as do the initial and
terminal incomplete visits. Old radical generators also
contribute radical factors. Hence the arrow ideal is
nilpotent, with quotient by it the sum of the vertex
fields. After eliminating all selected generators by
(3), the presentation has just the remaining generators
and the new arrows. If the retained old generators are
independent in the arrow space modulo the selected
ones, no linear relations remain. In particular we
may eliminate all old generators even if redundant.
This gives admissible relations. If the old presentation
was monomial on actual arrows and each selected arrow
is used just once, substitution gives monomial relations.
Homogeneity likewise survives when each assigned path
has the total degree of the generator it replaces.

## 2. Homological comparison

Formula (4) makes Ae projective as a right B-module
and eA projective as a left B-module. Induction
Ae⊗_B− and restriction e(−) are exact, preserve
projectives and compose in this order to the identity.
Their adjunction gives the asserted full faithfulness
and Ext comparison. Radical maps between old vertex
projectives remain radical, giving the assertion on
minimal resolutions. The same proof works on the right.

The exact sequence of bimodules

    0 → Ae⊗_B eA → A → H → 0                                          (5)

shows that H has projective dimension at most one on
either side. Therefore every A-module killed by e has
projective dimension at most g+1. This applies to both
kernel and cokernel of the evaluation Ae⊗_B eX→X,
so (1) holds with c=g+2, including on arbitrary modules.
The induced maps on Tor with each vertex simple are
isomorphisms in degrees >g+2 by the same two short
exact sequences. This proves the Betti assertion, with
no cancellation ambiguity. On the ordinary singularity
category evaluation becomes invertible since its cone
is perfect on finite modules and hence on bounded
complexes of finite modules by truncation. Thus the
equivalence holds before idempotent completion.

For the assertion about finite Gorenstein-projectives use
totally acyclic complexes of finite projectives. Induction
preserves these by adjunction and projectivity of eA.
For restriction use the right adjoint Hom_B(eA,−).
Its value at B restricts to B on the old vertices,
hence has finite projective dimension by (1). Hom from
a totally acyclic complex into any such module is acyclic
by a finite resolution, giving preservation in the other
direction. The two functors are inverse on the stable
categories by their fully faithful natural inclusions
into the singularity categories (the usual Buchweitz
embedding). Alternatively, the syzygy colimit formula
for singular morphisms restricts to ordinary stable
morphisms on these modules because syzygy is already
an autoequivalence there.

Taking dimensions by vertex components in (4) gives

    C_A = ( C_B       C_B Q            )
          ( P C_B     C_H + P C_B Q    ),

where P records the H paths after p_j and Q those
before a_i, summing over arrows with the specified
endpoints. Thus det C_A=det C_B det C_H. The same
calculation works with homogeneous weights and then
det C_H(t)=1 for a positive grading with vertices in
degree zero. Indeed finite graded resolutions of simples
give a polynomial inverse and the constant term is one.

Applying the derived trace over A to (5) gives a triangle

    HH(B) → HH(A) → HH(H) → .

Indeed the first term uses cyclic rotation and
eA⊗ᴸ_A Ae=B. For the last one use H⊗ᴸ_A H=H by (5)
and cyclic rotation, just as in the subdivision proof.
Here we only use the triangle when HH_{>0}(H)=0,
so the homologies add.

For cohomology apply derived Hom into A. The term
from Ae⊗_B eA identifies with Hochschild cohomology
of B by adjunction, using the induced bimodule
projective resolution from B. Moreover H has projective
dimension ≤2g+2 over the enveloping algebra of A.
The enveloping algebra of H has global dimension ≤2g
by splitness and tensor products of simple resolutions,
and its projectives have projective dimension ≤2 after
restriction to the enveloping algebra of A by (5).
This gives the claimed comparison in degrees >2g+2.

## 3. Long paths and many paths

We need monomial H with fixed quiver, graded Cartan
determinant one and Hochschild homology only the vertex
classes. We give the details keeping track of size.

Use the first two sections of the fixed-quiver reduction.
Start with M parallel arrows on three vertices including
an isolated one. They become M distinct normal paths
between the same two vertices s,t in a monomial algebra
H(M) on the complete three-vertex quiver with five
arrows in each direction. Indeed each batch substitutes
paths for arrows in an embedding. The global dimension
is O(1+log log(M+3)) by the fast choice of batch sizes.
Each substitution in one batch at most doubles each
length, and the number of batches is O(1+log log(M+3))
as well. Padding does not affect these lengths. Thus
the M paths have lengths at most

    C(1+log(M+3))^C

for an absolute C. The construction and normal paths
are the same over every field, since the operations
on monomial presentations consist of arrow substitutions
and zero relations.

For completeness each elementary inclusion E⊂E′ here
preserves Hochschild homology. For a column addition
or a single row addition the quotient bimodule is
E e_y ⊗ W with W e_y=0 or its opposite, by Tang's
extension formula, allowing direct sums for columns.
Use the filtration on the Hochschild chains by at most
d entries outside E, counting the marked entry too.
In associated degree d this is the part with exactly
d quotient factors of the split square-zero extension
by that bimodule. The associated degree zero is the
old complex.

For d>0 the parts with marked quotient factor and
with marked E factor respectively form a subcomplex
and quotient. Both are shifted bar models of the
derived cyclic tensor over E of d such quotient
bimodules, with one regular bimodule inserted in
the second case. See the marked calculation in §6
of the subdivision source. It works here with
bounded-below normalized bar resolutions, since in
each total degree only finitely many terms occur.
The cyclic product contains W⊗ᴸ_E E e_y=0 even
when d=1. Hence both parts are acyclic. The filtration
is finite in each degree, giving the assertion. This
proves the Hochschild assertion for H(M) from the
initial acyclic quiver.

Two consequences will be used.

1. On this same quiver we can get m distinct normal
   paths **all of a common length L** from s to t.
   Take M=(m+2)² for sufficiently large m by pigeonhole,
   increasing M as necessary for bounded m. We may
   require at least one path even for m=0. In particular
   L is at most polynomial in 1+log(m+3) and the cost
   in global dimension is O(1+log log(m+3)).
2. We can get a normal path of length at least N on
   this quiver at global dimension O(1+log(N+2)).
   Indeed use M=31^{N+1} since there are fewer than
   that many paths of length <N on the fixed quiver.
   Every prefix of the chosen path is normal.

## 4. The quiver and the grading

In the n+3 version take H=H(max{1,m}) and one p_x:x→s
and one a_x:t→x at each old vertex x. There are
enough paths to realize every generator by (3), using
their prescribed endpoints, and assigning zero to
every unused triple. This realizes the ungraded result
on a fixed strongly connected quiver. If desired one
may use a fixed ordering of the generators at each pair
and reuse the same H paths at different pairs.

For a single quiver also covering **arbitrary gradings**,
use (1) and (2) of §3 for two disjoint algebras H₁,H₂,
taking N=(D−1)(L+3)+1 for the second. Adjoin one
arrow from the distinguished endpoint t of H₁ to
each vertex of H₂. Impose only the internal monomial
relations. This gives H. Its positive Hochschild
homology is still zero with HH₀ just the vertex
space, since the normalized chains relative to the
vertices are cyclic and do not use the new arrows.
Its global dimension is at most one plus the maximum
of the two global dimensions. Indeed over the product
the added bimodule is projective on both sides and
has tensor square zero, so Tang's homological lemma
applies. This costs the bound (2).

Use a single p_x:x→s on each old vertex, and all arrows
a_{y,z}:z→y for z a vertex of H₂ and y old. The
connecting arrow out of t can enter at the first vertex
of the long normal path. For an old generator of degree
d, take a distinct length-L path from H₁ and use the
prefix of length (d−1)(L+3) of the long path from H₂.
With the two outer arrows and the connecting arrow
the total length is d(L+3).

Thus with every arrow of degree one and the old
grading multiplied by L+3 we have homogeneous relations
after elimination. The ungraded case on this same
quiver uses the choices for d=D=1, simply dropping
homogeneity of the old relations.

Finally apply the fixed graph operations of §4 of the
fixed-quiver reduction. Each operation replacing an
array of arrows at a fresh vertex is exactly §1 here
with H=k, including subdivision, branching and a
crossing with forbidden continuations. All assignments
have each replaced arrow exactly once and eliminate
it. Hence (1) and the other comparisons compose, taking
the maximum of the bounds c, and the old idempotent
still cuts out B. To preserve homogeneity through the predetermined
graph operations, begin with all weights one.
In a diagonal replacement split each touched weight
in halves on its two new arrows. For a common first
or common last arrow assign it half the minimum
touched weight and give each private continuation
the remaining weight of its old arrow. Thus each
assigned two-arrow product has its required weight.
All other new relations are monomial. The weights
remain positive rationals depending only on the fixed
graph operations. At the final subdivision multiply
all weights by one fixed common factor making them
even integers ≥h, and subdivide each arrow into that
many arrows of weight one. The proof of planarity,
degree, girth, bipartiteness and strong connectivity
in the fixed-quiver reduction is unchanged. This
establishes all the comparisons on the desired graph.

## 5. Uniformity over the integers

Suppose B is given by a finite free integral table
with vertex idempotents and a nilpotent ideal with
specified free vertex components and split quotient
the vertex ring. In the graded case require homogeneous
bases there and the positive grading as above. These
hypotheses hold for the 36-simple tables of
[the exterior line proof](2027-01-01-090046-undecidability-on-thirty-six-simples-with-graded-cartan-inverse-of-degree-at-most-fifteen.md).
Take as generators a basis of that ideal, and as
relations the laws for all products of two generators
written in that basis. They present B by reduction
of path length. In particular no assumption on the
ranks of the squares after specialization is needed.
Apply (3) to **all** these generators. The same formulas
work over ℤ, since the path basis of H is integral
and (4) uses just direct sums of specified free vertex
components of B and H. All graph operations have the
same property. All relations are admissible after
elimination, with a uniform bound on lengths by the
nilpotence argument in §1. This gives one integral
list of relations and a free table specializing as
asserted on every field.
