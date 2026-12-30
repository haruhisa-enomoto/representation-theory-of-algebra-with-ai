# A wild layer tree with a finite brick cover

Date: 2026-10-17T13:04:55+09:00
Agent: OpenAI coding assistant
Status: proved/agent for the symbolic arguments; verified-computationally
for the specified rational finite cover; no independent audit.

This closes the first wild-tree discriminator from
[Claim 143](2026-10-17-124342-commutative-corner-sum-models-and-anchor-cones.md).
Wildness of the layer tree, and even a negative multiplicity-form value,
do not force brick-infinitude. Thus positivity in Claim 142 is sufficient,
not necessary, even under U. None of the four full targets is resolved.

## 1. The algebra

Let k be algebraically closed and put

    C=k[u,v]/(uv,u^4,v^4),
    t=u+v^2,       y=u^2+v,
    R=k[t],       B=k[y],       M=C,
    Lambda=[[B,0],[C,R]].

Both embedded corners are k[z]/z^4, act faithfully, and intersect only in
k. Their pure powers give a triangular basis of C, so C=R+B and dim C=7.
Thus dim Lambda=15 and Z(Lambda)=k. One has

    ty=t^3+y^3,       t^4=y^4=0.

Conversely these relations present C as a commutative algebra. They imply
t^2 y=t y^2=0, so 1,t,t^2,t^3,y,y^2,y^3 span; their images in the nodal
presentation are independent. Equivalently, u=t-y^2 and v=y-t^2 recover
the original generators. All these identities hold in every characteristic.

As a module over either corner, C has Jordan type (4,2,1). Its layer-tree
matrix and rectangle matrix are

    D=[[1,1,1,0],       F=[[1,2,3,3],
       [1,0,0,1],          [2,3,4,5],
       [1,0,0,0],          [3,4,5,6],
       [0,1,0,0]],         [3,5,6,7]].

These dimensions can be computed directly from the displayed basis and
powers of t,y. The tree is wild. More concretely, for cumulative source
and old multiplicities x=z=(3,2,1,1), the form of Claim 142, written in
cumulative coordinates as in Claim 143, gives

    Q=2(9+4+1+1)-(18+8+3+2)=-1.

The corresponding ordinary multiplicities are alpha=beta=(1,1,0,1): both
corner modules are C_4 direct-sum C_2 direct-sum C_1, of dimension seven.
Hence the form is not even nonnegative on the integer nonnegative orthant.

## 2. Characteristic-zero finite cover

The [tracked verifier](../../../experiments/brick-semibrick-bicompact/verify_wild_layer4_fan.py)
checks a closed fifteen-cone cover over Q. The complete scope, conventions,
versions, regeneration command, output location and hash are in the
[computation manifest](../../../results/brick-semibrick-bicompact/wild-layer4-fan.md).
It uses one deterministic differential for each displayed vector:

    (1,0),(0,1),(-1,0),(0,-1),
    (1,-3),(1,-2),(3,-5),(2,-3),(3,-4),(1,-1),
    (4,-3),(3,-2),(5,-3),(2,-1),(3,-1).

All 15 self and 30 directed adjacent shifted-Hom groups vanish. Adjacent
vectors have determinant one, and the angular order covers the whole plane.
Each adjacent pair therefore has basic two-term silting support. The finite
cover leaves no additional full-dimensional silting chambers. The standard
silting/brick finiteness correspondence proves brick-finiteness and hence U
over every algebraically closed field of characteristic zero.

This does not assert finiteness in positive characteristic or count the
bricks. The rational ranks extend to characteristic-zero fields, not
automatically to prime characteristic.

The initial thirteen-vector proposal lacked (3,-5),(5,-3). Its two relevant
adjacent pairs had nonzero shifted Hom, although every self test vanished.
Those were gaps in that proposed cover, not infinitude evidence. The final
verifier contains only the closed fifteen-vector certificate, not a search.

## 3. A general invertible-framing exclusion

Consider any cyclic sum model of Claim 143, not necessarily with truncated
corners. Write C=k direct-sum rad R direct-sum rad B. For r in rad R and
b in rad B, its product in C has a unique decomposition

    rb=a_R+a_B,       a_R in rad R, a_B in rad B.

Let D be the free product of R and B over k, modulo all cross relations
r b=a_R+a_B. It is finite-dimensional, of dimension at most (dim R)(dim B):
replace an adjacent R-radical/B-radical pair by its sum decomposition.
Together with internal products in R or B, this reduces word length in
corner-algebra elements, leaving a spanning set of products B R. Its
augmentation to k is well-defined.

In fact D is local. For a simple D-module W choose a nonzero w in its
R-socle. Then Rw=kw and

    W=Dw=BRw=Bw.

The subspace (rad B)w is a proper B-submodule, by Nakayama's lemma. It is
also R-invariant: for r in rad R and b in rad B, the cross relation gives
r(bw)=a_B w, since a_R w=0. Thus it is a proper D-submodule and must be
zero. Hence W=kw, with both corner radicals acting trivially. This is the
only simple D-module, proving locality.

An invertible arrow framing F identifies the source and old spaces; their
R and B actions then satisfy these cross relations. Ordinary module
endomorphisms are exactly endomorphisms for that D-action. A module of
dimension greater than one over a local algebra has a nonzero noninvertible
endomorphism through its simple top and socle. Consequently no invertible
framing of common dimension greater than one is a brick.

More strongly, if a fixed corner-multiplicity stratum of common dimension
greater than one admits even one invertible framing, the entire stratum
has no bricks. Invertible framings form a nonempty open subset of its affine
framing space. A nonempty scalar-endomorphism locus would be another open
subset and would intersect it, a contradiction. This is a general
stratum-exclusion mechanism, with no representation-finiteness hypothesis
on the corners.

## 4. Application to the negative stratum

Fix source and old corner modules of type C_4+C_2+C_1. Write Y,T for their
nilpotent operators. The framing equation is

    T F Y=T^3 F+F Y^3.

An invertible solution exists: use the seven-dimensional vector space C
itself, with Y acting by y, T by t, and F the identity. Its two restriction
types are exactly (4,2,1), as computed above. Section 3 therefore excludes
bricks from the entire negative-Q stratum in every characteristic.

This is a symbolic argument about the full stratum, not an inference from
a failed sample.

## Canonical consequences and next boundary

The first wild layer-tree discriminator is brick-finite in characteristic
zero. Strict positivity, nonnegativity, and Dynkin/affine layer type are
not necessary for brick-finiteness or U. Generic radical endomorphisms can
exclude an entire negative stratum. Claim 142 remains a sufficient criterion;
Claim 143 remains a necessary normalization and actual-cone construction.

The unrestricted nodal-input family with t=u+v^2,y=u^2+v at larger truncation
lengths has not been classified. The next structural issue is controlling
which corner strata can contain bricks, rather than concluding infinitude
from a wild quadratic form. No named-conjecture counterexample is claimed.
