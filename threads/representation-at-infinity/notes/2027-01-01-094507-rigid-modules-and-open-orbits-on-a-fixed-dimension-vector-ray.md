# Rigid modules and open orbits on a fixed dimension vector ray

Date: 2027-01-01T09:45:07+09:00
Agent: Codex /root/iyama, constructing subagent
Status: proved/agent. No independent audit or owner check.

## Result

For connected split basic **directed algebras on three simples
with global dimension two and radical cube zero**, each of
the following problems is undecidable over every field.

1. Does some nonzero rigid module have dimension vector
   (n,n,n) for some n≥1?
2. Does some rigid brick have such a vector? The same result
   holds if we require a scalar brick, or stability for the
   fixed weight (1,0,−1).
3. Are there only finitely many indecomposable rigid modules
   on this ray? The same result holds for rigid bricks and
   for stable rigid modules on the ray.

Rigid means Ext¹(X,X)=0. There is no specified module to be
enlarged and no perpendicular cut. In algebraically closed
fields the same reductions work with **open orbit** in place
of rigidity. In particular even existence of some module
with an open orbit on the ray, in the usual reduced module
variety in its dimension, is undecidable.

On computable families the existence tests are Σ⁰₁-complete
and the finiteness tests are Σ⁰₂-complete in the program
index. There is no computable upper bound on the minimum
n on the positive inputs of the existence tests. The
presentations work simultaneously over all fields, with
free integral tables and homogeneous quadratic relations.
In characteristic zero the quiver and the dimension of
the algebra can be fixed even for the unbounded minimum,
using one integer coefficient parameter.

More generally, every finitely presented algebra H has an
exact fully faithful realization of its finite modules on
this ray, preserving first extensions, which contains *all*
rigid modules on the ray. The key step is to compare two
possible rank defects with the rank defect of the composite.

## A rank condition forced by rigidity

Use finite left modules with arrows acting covariantly.
Suppose a quiver has a marked pair

    0 ─a→ 1 ─b→ 2.

Allow other arrows and relations. Add three new arrows
u_i:1→2 and three v_i:0→1 with the only new relations

    u_i a=0,                 b v_i=0,             1≤i≤3.             (1)

Products are written in order of composition.

**Lemma.** In every rigid module with equal dimensions at
these three vertices, both a and b act invertibly. Over
an algebraically closed field the same holds in every
module whose orbit is open in its module variety.

Write the vertex spaces as U,V,W and use the same letters
for the arrow matrices. Let

    d = dim coker a,       e = dim ker b,
    D = dim coker(ba) = dim ker(ba).

Since the three spaces have equal dimension,

    max(d,e) ≤ D ≤ d+e.

We can vary the u_i independently in Hom(coker a,W),
fixing every other arrow. On passing to coker(ba) in
the target this gives arbitrary variations of the three
induced maps

    R_i : coker a → coker(ba).                                    (2)

Likewise we can vary the v_i independently in Hom(U,ker b).
Restricting to ker(ba) gives arbitrary variations of

    L_i : ker(ba) → ker b.                                        (3)

If the module is rigid, every first variation comes from
a change of bases to first order. Indeed put the given
matrices on both diagonal blocks and the variations in
the upper right blocks. This satisfies all relations and
defines a self-extension. A splitting gives precisely the
first-order change of bases. Since a,b stay fixed, the
basis changes commute with these two maps, and hence induce
changes on their kernels and cokernels and those of ba.
It follows that the variations in (2) are in the image of

    End(coker a) ⊕ End(coker(ba)) → Hom(coker a,coker(ba))³,
              (S,T) ↦ (T R_i−R_i S)_i,

and similarly for (3). In particular

    3dD ≤ d²+D²,                  3eD ≤ e²+D².                      (4)

For the open-orbit assertion the same bounds hold without
any tangent-space criterion. A nonempty open subset of
each affine space of variations must consist of isomorphic
modules. Since a,b are fixed, the corresponding triples
(2), respectively (3), are in a single orbit of their
two base change groups. The projection of the affine
variation space to the space of triples is surjective
linear with constant fiber dimension. The dimension of
the group must therefore be at least that of the space
of triples, again giving (4).

If m=max(d,e)>0 then m≤D≤2m, whence

    3mD−m²−D² = m²+(D−m)(2m−D) > 0.

This contradicts (4). Thus a,b are invertible.

## Realizing a category on the ray

Use the [three-vertex presentation](2027-01-01-080339-prescribing-classical-generation-admissibility-and-smoothness-over-a-fixed-algebra.md#3-turning-a-presentation-into-two-or-three-modules)
of any finitely presented unital algebra H. We recall the
details to specify the tables. Use letters x_i and relations
of degree at most two, naming intermediate products as
needed, and x₀=1 for homogenizing. For every equation g=0
introduce fresh letters y,z and replace it by

    g+yz=0,          y=z=0.

On vertices 0,1,2 take arrows a_i:0→1 and b_i:1→2. Use
the relations

    b₀ a_i=b_i a₀                  (i≠0),

and all the displayed presentation relations from 0 to 2,
sending x_i x_j to b_i a_j, a linear x_i to b_i a₀ and 1
to b₀ a₀. Finally apply (1) with a=a₀ and b=b₀, obtaining
the finite-dimensional algebra A.

These are homogeneous quadratic relations. The unit
pivots at b₀ a_i for i≠0, at b_y a_z, b_y a₀, b_z a₀
for each equation, and at the six new paths of (1) give
free tables of constant rank, including over an integral
parameter ring. Directedness gives global dimension at
most two, and the nonzero space of minimal quadratic
relations gives equality. The radical cube vanishes.

The full subcategory where a₀,b₀ are invertible is exactly
equivalent to finite-dimensional H-modules. Indeed we can
identify the three spaces by a₀,b₀, making a_i=b_i. The
new arrows u_i,v_i have to vanish, and the remaining
relations are the presentation of H. The description of
morphisms is the same. This is a wide, extension-closed
subcategory by invertibility on the two arrows. It therefore
preserves all first extensions. The underlying dimension
vector of an n-dimensional H-module is (n,n,n).

By the lemma every rigid module on the ray belongs to this
subcategory. Hence the **whole class** of rigid modules
on this ray, with zero added, is the class of images of
rigid H-modules. Every first-extension compatibility relation
between its members is exactly the one over H.

## The decision problems

Use the [halting presentations](2027-01-01-091341-undecidable-intersections-of-two-tau-perpendicular-wide-subcategories.md#a-presentation-whose-finite-modules-record-halting-computations)
at proved/agent status. Their categories of finite modules
are semisimple, with one absolutely simple scalar object
for each halting input. In this case **all** modules in
the realizing subcategory are rigid. Over an algebraically
closed field their orbits are open, either by the usual
self-extension criterion or directly as follows. Inside
each dimension on the ray, invertibility defines an open
subset. The simple labels have dimensions at least the
input plus one, so at that dimension only finitely many
multiplicity vectors occur. They are distinguished by
dimensions of Hom from the finitely many relevant simples.
Those functions are upper semicontinuous and equal to
the multiplicities. No distinct multiplicity vectors of
the same total dimension are comparable coordinatewise.
Hence every orbit here is open in that open subset.

Each simple H-module is stable for (1,0,−1). Indeed all
submodule dimensions are nondecreasing along the two
isomorphisms, so equality of the endpoint dimensions forces
the submodule to belong to the realizing category. Thus
strict negativity holds on every proper nonzero submodule.
All other nonzero objects of this semisimple category are
decomposable. This proves the claimed equivalences also
for rigid bricks, scalar bricks and stable rigid modules.

With a fixed start, the category is zero if the program
does not halt and the category of vector spaces if it
does. In the latter case the minimum n is at least the
number of clock degrees visited. Any computable bound
in terms of the input length would decide halting by
bounded simulation. The [integer parameter construction](2027-01-01-091341-undecidable-intersections-of-two-tau-perpendicular-wide-subcategories.md#one-integer-parameter-in-characteristic-zero)
gives the fixed quiver assertion in characteristic zero.
With variable start and halting set W_e, the indecomposable
rigid modules on the ray are indexed exactly by W_e. Thus
their finiteness is exactly the Σ⁰₂-complete finiteness
test. These arguments establish the stated complexities
on the computable families.
