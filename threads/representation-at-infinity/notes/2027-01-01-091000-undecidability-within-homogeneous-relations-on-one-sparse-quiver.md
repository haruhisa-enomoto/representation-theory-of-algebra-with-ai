# Undecidability within homogeneous relations on one sparse quiver

Date: 2027-01-01T09:10:00+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

## 1. The dichotomy

For any h≥3 there is one strongly connected quiver Q
with simple planar bipartite underlying graph of maximum
degree three and girth at least h, without opposite arrows,
and an effective construction from a program p of a
finite list of homogeneous integral path relations. They
give an admissible presentation over every field, with
all the following properties.

* The graded Cartan determinant is one for the path grading.
  All positive Hochschild homology groups vanish and HH₀
  has dimension the number of vertices.
* If p halts, the algebra has finite global dimension.
* Otherwise **both little and both big finitistic dimensions
  are infinite**.

This is the [36-simple theorem](2027-01-01-090046-undecidability-on-thirty-six-simples-with-graded-cartan-inverse-of-degree-at-most-fifteen.md)
combined with [the universal quiver](2027-01-01-090515-a-universal-fixed-quiver-for-corners-resolutions-and-singularity-categories.md)
for n=36, using the homogeneous basis in its §5.
We give further consequences below. In particular the
dichotomy remains undecidable if the input comes with a
finite reduction system on paths, a monomial basis and
a second, explicitly smooth algebra with the same graded
Cartan matrix and the same normal paths. Smooth here
means perfect as a bimodule, equivalent in the split case
to finite global dimension by the tensor products of
simple resolutions over the enveloping algebra and
tensoring a bimodule resolution with modules.

## 2. A smooth comparison table with identical layer dimensions

One can already pair the 36-simple table with a smooth
one on the original grading, of global dimension ≤15.
In the companion construction index the finitely many
states by integers ≥2. This makes all the companion
operators T_v invertible over every field, since the
polynomials f_v then have constant coefficient one.
In each S_w **on the right of an edge** replace T_w
by z T_w, keeping W unchanged. This gives a finite
free ℤ[z]-table with the same graded vertex components,
recovering the original one at z=1.

For z=0, or indeterminate z over any field, the middle
two-term complex at any junction is invertible in its
differential, since

    1⊗T_v − z T_w⊗1

has determinant nonzero at zero. Thus every derived
product of two edges is zero. In the 36-simple estimate
m≤1 gives gl.dim≤15. The cyclic trace test, including
for single edges, still gives vanishing of positive
Hochschild homology. The graded Cartan matrices coincide
on all fibers. Even the radical layers at every vertex
pair are the same. Indeed in every power of the radical,
the part with one edge is a sum of its left and right
radical products. The only dependence on z is in the
right exterior-line action on the separate S factor.
Its image by the radical is the full vertex-1 space
using x₁ alone, and its image by the radical square is
zero. Expanding the radical powers by the tensor factors
gives the assertion.

## 3. The same normal paths

Perform the universal-quiver construction on all fibers
together, with the same homogeneous basis and the same
path choices. The multiplication laws of the original
radical basis are the only varying coefficients. They
give a **confluent terminating system with common leading
paths**, as follows.

Before planarizing, use all internal monomial relations
of the auxiliary H and all forbidden paths through H
from old vertex to old vertex. Each allowed such path
is the unique code of one radical basis element. Replace
each consecutive pair of codes by the linear combination
of single codes given by the table, allowing zero.
All rules preserve path length when nonzero. The
two-code replacements decrease the number of arrows
from old vertices into H, so reduction terminates.
The unreduced basis is described by §1 of the universal
quiver proof. A normal path either lies in H, or visits
old vertices and has the permitted incomplete ends with
a vertex or a single code between them. Formula (4)
there gives precisely their linear independence, hence
confluence.

Here is also a verification for all subsequent graph
operations. Use the same replacement of selected arrows
by two-arrow paths as in that proof. Substitute in every
prior rule and include the new forbidden monomials of
length two. In a path of the new quiver any internal
passage through the new vertex is either forbidden or a
unique old arrow. The possible incomplete ends have one
new arrow each. Normal forms are exactly the old normal
forms in between with these incomplete ends, together
with the new trivial path. This again follows from (4)
there for H=k, using all old vertex components including
idempotents. In particular confluence follows by induction.

To see termination and the leading term assertion
simultaneously, use a second system of weights. Initially
give all arrows weight one plus the indicator of going
from an old vertex to H. When replacing arrows by pairs,
split these weights into positive rationals exactly as in
§4 there, independently of the first weights that govern
the subdivisions. For a subdivision of given length use
equal shares. Clearing denominators, every nonzero
replacement strictly decreases this total weight. Order
paths first by length, then by this weight, and then
lexicographically using any fixed ordering of arrows
and a choice for trivial paths. This is a compatible
well-order. Thus the lists are finite Gröbner bases
over every field for the same order and same leading
monomials across the family. They need not be reduced.
In particular the graded Cartan matrices and all
radical layer dimensions agree on the fixed quiver.

The number of normal paths varies with the program.
There is no assertion of undecidability on a single
fixed finite set of normal paths. The point is that
the common normal paths and all these comparisons
can be **supplied as input**, including an effective
upper bound on global dimension of the smooth companion
by (1) in the universal quiver proof.

## 4. Good reduction and the exceptional parameter

There is a version smooth at **all** field points except
possibly one prescribed parameter value. In particular,
for any preassigned prime l, failure of smooth reduction
at l is undecidable even with the promise of global
dimension ≤17 in characteristic zero and in every other
characteristic. This bound of 17 is before passing to
a fixed sparse quiver. On a fixed sparse quiver we retain
an effectively given bound for the good characteristics.

Take any finite list of polynomials f₁,…,f_s in
integral parameters, s≥1. We will realize infinite global
dimension exactly on

    {p never halts} ∩ V(f₁,…,f_s).                                    (2)

Take a cyclic counter modulo s in the graph of the
36-simple proof, advancing on **each binary edge**.
Tag the copied control states by the usual companion
labels, with the counter included, using z=1. Thus
walks just lift with the choice of initial counter.
Enlarge the base G to G⊗K with K the two-arrow
Kronecker algebra 0⇉1 on x,y. For each edge ending
with counter j tensor its full bimodule externally with

    L ⊗ N_j,

where L is left with dimension vector (1,1) and
x=1,y=0, and N_j is right with the same dimensions
and x=1,y=f_j. Then N_j⊗ᴸ_K L is

    k —±f_j→ k

in degrees 1,0, by the one-step companion resolution
over K. Hence a word tests all intermediate counters
and a cyclic trace tests all counters on the circle.

If any f_j is nonzero every word of length ≥s+1
vanishes. Thus gl.dim≤9s+8 by the path estimate
with base global dimension ≤8. If all vanish the
surviving lengths have the same supremum as without
K and the counter. They lift with any initial counter,
and a mismatch of counters in a word of length at
least two already kills the internal companion test.
More precisely the criterion for the first edge,
where the left label is not tested, also stays the
same up to a tensor multiplicity on its underlying
complex of vector spaces.

The reserved-symbol argument also persists on the
negative instances. Choose a counter at the tested
endpoint of a run. For the right initial complex
tensor additionally with the corresponding N_j,
and for the left terminal module with L. All tests
pass in K, so the same lengths survive and the
initial complex has the same width. The lower bounds
on finite projective dimensions therefore still go
to infinity on both sides. All positive Hochschild
homology vanishes, since in a cyclic trace with matching
states one still has the original cyclic stack
obstruction. The base is directed. In the grading
of §3 of the 36-simple proof add the height 0 or 1
from K and use 9 in place of 8 for the ideal degree
offset. The internal companion test still has Euler
characteristic zero. The same calculation gives graded
Cartan determinant one and inverse degree at most 17.
There are 72 simples, and the exterior line still
excludes loops. The radical twelfth power vanishes
by allowing one extra K factor on each side of the
ideal.

Use s=1 with f₁ the parameter, or with constant f₁=l,
for the two assertions at the start of this section.
Apply the universal quiver with n=72 and §3 above to
obtain the fixed homogeneous sparse quiver version
with the same normal paths over all specializations.
All integral freeness assertions follow from the
explicit modules with the stated vertex spaces. In
particular the failure at one fixed prime allows a
single integer coefficient to select a characteristic,
even with the identical graded Cartan and Hochschild
homology tests in the good and bad characteristics.

## 5. Tests in the module category

On the promised family of §1 each of the following
is equivalent to halting, for either side.

* The regular module has finite injective dimension.
* The algebra is Iwanaga–Gorenstein.
* Some syzygy level of the entire finite module
  category has finite additive type.
* The category of finite modules of finite projective
  dimension is contravariantly finite, equivalently
  on this family functorially finite.
* Dually the finite-injective-dimension subcategory
  is covariantly finite.

These follow from the two little dimensions, and
we include the short arguments. A module of finite
positive projective dimension d has nonzero Ext
into the regular module in degree d by minimality.
A level containing only finitely many indecomposables
bounds all the finite dimensions by the level plus
the maximal finite projective dimension of its
summands (use zero if none).

For the approximation assertion let P be the resolving
subcategory of finite projective dimension. If right
approximations exist, take minimal ones P_i→S_i for
all simples. They are surjections. Their kernels K_i
satisfy Ext¹(P,K_i)=0. Indeed push an extension by
K_i with quotient P′ in P along K_i→P_i. The middle
of the resulting extension belongs to P and maps to
S_i by zero on the original middle. Factor this map
through the approximation. On P_i the factor is an
automorphism by minimality, so normalizing it gives
a retraction whose restriction to the original middle
lands in K_i, splitting the extension. Dimension
shifting gives all positive degrees as well.

Now every module M admits a surjection from a
P_i-filtered module with kernel in P^⊥ (vanishing
of all positive Ext from P). Induct on a composition
series. For 0→Y→M→S_i→0 pull back along P_i→S_i.
Lift this extension of P_i by Y to an extension by
the already constructed filtered cover of Y, using
Ext² of P_i into its kernel equal to zero. The new
kernel is an extension of K_i by the previous kernel.
This proves the assertion. For M in P the surjection
splits, so all finite projective dimensions are
bounded by max_i pd P_i. This is impossible in the
negative case. Duality gives the injective version.

The equivalences therefore prove undecidability of
each question even among these homogeneous quotients
of the fixed quiver. For the special-fiber decision of
§4 take the corresponding parameter value. All these
implications are statements on the indicated inputs,
with no assertion that the tests coincide on general
algebras.
