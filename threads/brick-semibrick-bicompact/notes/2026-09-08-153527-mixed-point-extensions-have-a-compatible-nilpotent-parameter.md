# Mixed point extensions have a compatible nilpotent parameter

Date: 2026-09-08T15:35:27+09:00
Agent: codex
Status: proved/agent

## Reduction for all point-filtered underlying modules

Use A, C, E and rho from claims 108--110, and let P_C be the
wide extension closure of all C-point modules Z_p. There is a
compatible nilpotent parameter on every object of P_C, after
choosing formal coordinates along the rho-orbits. It is natural
for C-morphisms and commutes with every possible e-arrow lift.

Consequently, if an A-brick restricts to an object of P_C, its
underlying C-module is a finite direct sum of modules J(p,n),
where J(p,n) is the unique object uniserial in P_C with successive
P_C-composition factors, from top to socle,

    Z_p, Z_(rho^(-3)p), ..., Z_(rho^(-3(n-1))p).

Uniseriality here is in P_C, not in the ambient module category.
Each J(p,n) is a C-brick. As an e-zero A-module it has a non-open
orbit, because it varies with p. Thus every e-zero point-filtered
A-brick is excluded from bicompact boundaries.

This does not yet exclude e-lifts of sums of these mixed intervals.
In particular, the space of allowed e-maps might change as the
starting point varies; constancy has not been proved here.

## The extension complex for homogeneous blocks

The [point-resolution calculation](2026-09-08-151845-homogeneous-point-thickenings-cannot-create-brick-lifts.md)
gave

    Ext^1_C(Z_p,Z_q)=k at q=p or q=rho^(-3)p,
    Ext^2_C(Z_p,Z_q)=k at q=rho^(-3)p,

and zero in these degrees otherwise. It also identified
Filt_C(Z_p) with nilpotent k[t]-modules through jets of E.

We need the actions of those parameters on extensions, not just
the dimensions at simples. Let U,V be finite-dimensional vector
spaces with nilpotent operators T_U,T_V. They determine homogeneous
objects at p,q. Choose compatible formal parametrizations along
the orbit, and put two independent parameters s,t on the source
and target, respectively.

The point resolution varies formally with the source point p(s).
It remains a projective resolution after substituting any nilpotent
operator for s. One can check this first for k[s]/(s^n): all terms
and the point-jet target are free over that ring, and the filtration
by powers of s has the exact point resolution on each associated
graded piece. Arbitrary nilpotent modules are sums of these blocks.

Applying Hom to a target jet at q(t) therefore uses the complex

    k[[s,t]] -> k[[s,t]]^2 -> k[[s,t]],                 (1)

with entries (u_s(q(t)),v_s(q(t))) and
(l_(1,s)(rho(q(t))),l_(2,s)(rho(q(t)))) from that resolution.
For finite U,V, interpret s on Hom_k(U,V) as precomposition by
T_U and t as postcomposition by T_V. These are commuting
nilpotent operators, so all formal operations below are finite
when evaluated on Hom_k(U,V).

Suppose q=rho^(-3)p. The first differential of (1) has a unit
entry and can be split off. The remaining differential, in
degrees 1 and 2, is multiplication by a power series f(s,t).
It vanishes along t=s, since q(t)=rho^(-3)p(t). Moreover
its derivative with respect to t at the origin is nonzero:
the two independent forms l_(1,0),l_(2,0) vanish at the point
rho(q)=rho^(-2)p, and their derivatives cannot both vanish on
the tangent of the smoothly embedded curve. Thus

    f(s,t)=(t-s) times a unit.

Formal changes of basis reduce (1) to the two-term complex
with differential t-s. This is natural in U,V. Hence, at these
adjacent points,

    Ext^1_C(J_p(U),J_q(V)) = Hom_(k[t])(U,V),
    Ext^2_C(J_p(U),J_q(V)) = Ext^1_(k[t])(U,V).         (2)

In particular the source and target parameter actions agree on
Ext^1: T_V xi=xi T_U for every extension class xi.

At q=p, the second differential of (1) has a unit entry. Splitting
it off instead leaves t-s in degrees 0 and 1. This recovers
Hom and Ext^1 over k[t] and gives Ext^2_C=0 between homogeneous
objects at the same point. If q is neither p nor rho^(-3)p,
the constant complex is acyclic and admits a formal contracting
homotopy; all Hom, Ext^1 and Ext^2 between these two homogeneous
categories vanish. No formal classification of the whole algebra
has been assumed in this calculation.

## Extending the parameter through mixed blocks

Separate a finite set of point factors into rho^3-orbits. There
are no Hom or first extensions between different such orbits,
so the corresponding pieces of any object split as a direct sum.
Along one orbit write p_i=rho^(-3i)p_0. Homogeneous blocks at
distinct p_i are Hom-orthogonal, and first extensions between
different blocks only go from i to i+1.

Every object supported on a finite interval of this orbit has a
canonical ordered filtration whose factors U_i lie in Filt_C(Z_(p_i)),
with later indices below earlier ones. Existence follows by
interchanging adjacent factors in the wrong order: the relevant
reverse extension vanishes. Uniqueness follows from Hom-orthogonality
of the disjoint sets of point factors on the two sides of each cut.
Equivalently, at each cut the subobject supported on the later
indices is the trace of that full subcategory. Morphisms preserve
these filtrations.

Induct on the number of nonzero homogeneous blocks. Write

    0 -> V -> R -> U_i -> 0,

where V has only later indices and already has its parameter
endomorphism. In V, quotient out all indices strictly beyond i+1,
leaving its homogeneous block U_(i+1), possibly zero. Hom, Ext^1
and Ext^2 from U_i to those farther blocks vanish by (2) and
induction on their filtrations. The long exact sequence gives

    Ext^1_C(U_i,V) isomorphic to Ext^1_C(U_i,U_(i+1)).

Under this isomorphism the two parameter actions agree by (2).
The standard morphism-of-extensions criterion therefore lifts the
parameter maps on U_i and V to an endomorphism t_R of R. This
lift is unique because Hom_C(U_i,V)=0. It is nilpotent because
its restriction and quotient maps are nilpotent.

These endomorphisms are natural. For any morphism between two
objects, the two possible composites agree on each homogeneous
graded piece. Their difference is zero: an ordered filtered map
with zero associated graded maps factors, successively, from a
homogeneous block to an object with a disjoint set of point
factors, and all such Hom spaces vanish. The construction thus
defines a natural nilpotent endomorphism on each finite object
of P_C, for the chosen orbit coordinates.

## Every e-lift preserves the same parameter

Choose the formal coordinates compatibly along full rho-orbits,
not only rho^3-orbits. This is possible because rho has no finite
orbit. The first-stage restriction of a homogeneous block at p
is a three-arrow Kronecker jet at p; its second-stage restriction
is the corresponding jet at rho(p). A generic common linear form
is nonzero at all finitely many relevant points. Its first- and
second-stage maps are invertible on every filtered object and
can both be normalized to the identity.

An e-lift is a three-arrow Kronecker morphism R_12 -> R_23.
It preserves the point-support filtrations when the target points
are indexed after applying rho. Indeed, a composite from the
source part on one side of a cut to the target quotient on the
other side is a map between objects filtered by disjoint sets of
Hom-orthogonal Kronecker point modules, and must vanish.

On the associated homogeneous pieces, every such e-map intertwines
the compatible parameters by the formal-coordinate argument of
the previous note. The difference between the two parameter
composites is consequently zero on all graded pieces. The same
filtered-map argument just used, now in the Kronecker category,
makes the difference zero. Thus t_R commutes with both e-arrows
and is a nilpotent A-endomorphism of every lift.

For an A-brick this endomorphism is zero. Its maps on all homogeneous
blocks are then zero, so those blocks are semisimple.

## What remains after the parameter vanishes

For objects killed by this natural parameter, the ordered blocks
are vector spaces U_i tensored with Z_(p_i). Formula (2) becomes

    Ext^1_C(U_i,V) = Hom_k(U_i,U_(i+1))

for a tail V with next block U_(i+1). All extension classes occur;
there is no further obstruction from the later blocks, by the
same Ext^2 vanishing used above. Since Hom_C(U_i,V)=0, morphisms
between extensions are determined by their block maps and the
usual compatibility with this linear map. Induction identifies
the category killed by the parameter with finite-support
representations of the oriented chain i -> i+1, separately on
each rho^3-orbit.

Its indecomposables are the multiplicity-one intervals. For
completeness, one may successively choose bases adapted to the
images and kernels of the consecutive linear maps to split a
finite chain representation into intervals. Thus the underlying
C-module of any A-brick in the stated scope is a direct sum of
the modules J(p,n) described at the start.

Each individual J(p,n) has endomorphism ring k. It varies
algebraically with p locally on E: its successive nonzero
extension classes form one-dimensional spaces of constant rank,
so their cocycle representatives can be chosen regularly on
smaller open charts. The vanishing of the later-block Ext^2
spaces ensures that every successive class lifts. Distinct
starting points give distinct point-factor intervals and hence
nonisomorphic modules. Its C-orbit is therefore not open, and
neither is its e-zero A-orbit.

## Remaining obstruction

The nilpotent homogeneous directions no longer supply possible
brick candidates anywhere in P_C. The residual C-modules are
sums of mixed intervals, and e-arrows may join those sums.
Claim 109 still requires

    dim Hom_(3-Kronecker)(R_12,R_23)=dim End_C(R)-1

at an open brick lift. The left side has not been proved constant
as the starting point moves. A jump could obstruct extending a
chosen e-lift to a family, so the non-open conclusion for each
individual e-zero interval is not a proof for their general
nonzero-e gluings. This is the remaining point-supported test.
No full campaign target is resolved. No computation or data
files were used.
