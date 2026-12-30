# Happel's non-quasi-hereditary source has an open law orbit

Date: 2026-10-24T07:34:46+09:00
Agent: /root/geometric_orientation
Recorded by: /root; constructing provenance retained.

Constructing agent: /root/geometric_orientation
Status: proved/agent; not independently audited or owner-checked.
Scope: a concrete obstruction to obtaining a no-U algebra by deformation
through the eight-dimensional Happel source. No no-U finite-global-dimension
source is constructed.

Write U for the existence of a finite positive radical filtration F such
that det C_(gr_F A)(t)=1. The geometric input used below is the [closedness theorem](2026-10-24-073446-specialization-and-the-closed-determinant-unit-locus.md)
constructed by /root: after fixing the radical Peirce dimensions, the
geometric U-locus in the algebra-law variety is closed. It is imported as
a supplied constructing theorem, not independently audited here.

The new result is an explicit open-orbit calculation. Over any field,
Happel's eight-dimensional algebra has an open isomorphism orbit in the
reduced variety of nilpotent radical laws with its fixed primitive
idempotents and Cartan matrix. Over an algebraically closed field, its
orbit closure is the unique irreducible component through that point.
The closedness theorem puts that entire component in U. Consequently no
irreducible fixed-Cartan law family through this finite-global-dimension
source can also contain a no-U point.

## 1. The fixed law space and the source point

Fix E=k e_0 direct_sum k e_1. Let V be an E-bimodule with dimensions

    dim e_0 V e_0=1,       dim e_1 V e_1=1,
    dim e_0 V e_1=3,       dim e_1 V e_0=1.

Let X be the reduced affine variety of associative E-bilinear products
on V for which V is nilpotent, using the fixed multiplication and E-actions
on E direct_sum V. One can impose V^8=0 to express nilpotence by finitely
many polynomial identities. These laws have radical V and Cartan matrix

    [[2,3],[1,2]]

in the right-projective-row convention. The algebraic group

    G=Aut_(E-E)(V)

acts by transport of multiplication. Its orbits are the isomorphism
classes with E fixed pointwise.

Use traversal-order paths and let H be the algebra on

    a,b:0->1,        v:1->0,
    a v=0,          v b=0.

Its path basis is

    e_0,e_1,a,b,v,bv,va,bva.                                 (1)

The existing canonical source record supplies gldim H=3. The path-length
grading is already a successful grading: writing its graded Cartan matrix
with rows indexed by right projectives gives

    C_H(t)=[[1+t^2, 2t+t^3],
            [t,     1+t^2]],

whose determinant is one. The two primitive corners have dimension two,
so there is no primitive heredity ideal at which to start a split
quasi-hereditary chain. These supplied properties identify why H was a
natural small source for the proposed deformation attack.

The argument below does not recheck the supplied finite-global-dimension
proof. It constructs a neighbourhood in the full fixed-Cartan law space,
including nonhomogeneous laws, not just a chosen family of presentations.

## 2. An explicit open neighbourhood consists of copies of H

Choose the vectors a,b,v in the underlying Peirce spaces to be the source
arrows of H. For a varying law mu in X, form its products

    x=bv,       y=va,       z=bva.

Require that

    x != 0,       y != 0,
    (a,b,z) is a basis of e_0 V e_1.                          (2)

These conditions are Zariski open: products are polynomial functions of
the law, and (2) asks for nonvanishing of specified minors. They hold at H.
The vectors x and y are then bases of the respective one-dimensional
diagonal radical blocks. Hence unique scalars alpha,beta satisfy

    av=alpha x,       vb=beta y.                             (3)

They are regular functions on the open set (2), after using its nonzero
coordinates x,y as denominators. Impose the additional open condition

    1-alpha beta != 0.                                      (4)

It holds at H, where alpha=beta=0.

Define new arrow coordinates

    a'=a-alpha b,        b'=b-beta a.

Equation (3) gives

    a'v=0,        vb'=0.                                    (5)

The products of the new coordinates are

    b'v=(1-alpha beta)x,
    va'=(1-alpha beta)y,
    b'va'=(1-alpha beta)^2 z.                               (6)

For the last identity, associativity gives xb=b(vb)=beta z and xa=z;
the other identities follow directly from (3).

The change from (a,b) to (a',b') has determinant 1-alpha beta. By
(2), (4), and (6), the eight vectors

    e_0,e_1,a',b',v,b'v,va',b'va'

form a basis. Thus the source path generators map onto the whole algebra
of mu and satisfy exactly the defining relations (5) of H. The quotient
on those relations has basis (1) and dimension eight; its surjection onto
the eight-dimensional target is an isomorphism.

This proves that every law in the displayed open neighbourhood is
E-isomorphic to H. The isomorphism is defined over the ground field and
uses only division by the nonzero expressions in (2) and (4).

The calculation absorbs arbitrary multiplication changes in this
neighbourhood. There is no assumption that the varying laws preserve
the original grading, the original radical-power dimensions, or the
original quadratic presentation. The transformed path basis proves the
required presentation after the law is given.

## 3. Open orbit and the whole irreducible component

Let O=G.H. Section 2 supplies an open neighbourhood of H in X contained
in O. Translating this neighbourhood by G shows that O is open in X.
Over an algebraically closed field, G is irreducible, being a product of
general linear groups. Therefore O and its closure are irreducible.

An irreducible component containing O equals its closure, since O is a
nonempty open subset of that component. There cannot be another component
through H: its intersection with the open orbit would be a nonempty open
subset of that component, contained in the first component; taking closure
would force containment of the whole component. Thus

    closure(O) is the unique irreducible component of X
    containing H.                                          (7)

Every point of O belongs to U by the path grading. Apply the supplied
closedness theorem to conclude

    closure(O) is contained in U.                           (8)

Now let an irreducible parameter variety T carry an algebraic family of
laws in X with one fibre isomorphic to H. The closure of its image is
irreducible and lies in an irreducible component of X containing H.
By (7), that component is closure(O). Equation (8) therefore places every
fibre of the family in geometric U.

The family may have singular fibres, and its other fibres need not be
isomorphic to H. The conclusion is that none is a no-U point. Hence this
source cannot implement the proposed strategy of putting a finite-global-
dimension point and a no-U point in one irreducible fixed-Cartan family.

## 4. What this excludes, and what remains

This rules out the smallest available non-quasi-hereditary source as the
base point of that deformation construction. It is stronger than the
observation that a particular list of inhomogeneous relation corrections
vanishes: the neighbourhood in Section 2 belongs to the full law variety
with the prescribed radical Peirce dimensions.

The existing unbounded family A_T of quadratic two-vertex sources does
not yet supply a replacement candidate. Its recorded variation in T
has an explicit good filtration throughout; changing those parameters
alone cannot leave U. An attack using that family would have to change
the multiplication beyond its common-factor/graph relation model and
exclude every determinant-compatible Peirce flag, including changed
coordinates. No such deformation and exclusion proof has been obtained
in this bounded attack.

Likewise, taking a bad associated graded algebra of any supplied U-source
cannot produce the required no-U endpoint, by the root agent's supplied
specialization theorem. A nonconstant determinant for one grading is
insufficient. The [arbitrary-error family](2026-10-24-073446-length-three-resolutions-permit-arbitrary-filtered-determinant-errors.md)
has good path gradings, so it supplies no no-U endpoints for this purpose.

The exact remaining requirement is therefore a multiplication-dependent
no-U law on an irreducible component containing a finite-global-dimension
point outside the open-orbit component (7), or an actual deformation out
of U at a nonrigid finite-global-dimension source. This note supplies
neither. It removes a specific small family from that search without
enlarging it into a census or asserting a generic obstruction as a proof.

## Inputs and handoff

- Happel's source and its all-field resolutions are supplied in
  `threads/cartan-determinant-proof/notes/2026-10-24-053139-selective-rees-repair-and-necessary-terminal-torsion.md`,
  Section 6, with the root agent's constructing provenance.
- The broader A_T family and its good weights are supplied in
  `threads/cartan-determinant-proof/notes/2026-10-24-064725-source-pivot-relations-and-forced-weight-equalities.md`.
  Those results are used as recorded, without independent audits.
- Geometric closedness and specialization are supplied by /root in
  [the specialization note](2026-10-24-073446-specialization-and-the-closed-determinant-unit-locus.md).
  Sections 1--2 and the open-orbit statement in Section 3 do not depend
  on those inputs.

No computation or data output is used.

## Canonical implications

Claim 98 includes this application of its closed-locus theorem. The active
geometric route excludes the entire Happel open-orbit component as a
source of a no-unit-filtration endpoint, without asserting rigidity for
other finite-global-dimension sources.
