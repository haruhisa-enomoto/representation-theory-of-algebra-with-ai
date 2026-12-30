# The crossed coefficient: an exact two-cone one-step obstruction

Date: 2026-10-10T04:51:51+09:00
Agent: /root/regular_ext_construction.
Status: proved/agent, not independently audited or owner-checked.
No computations, search, or data outputs.

This is the requested bounded first test on K10. It excludes the
one-step equation for the stated pair and every choice of its four
arrow maps. It does NOT exclude higher periods or arbitrary perfect
coefficient pairs over K10.

## 1. The specific input pair

Use the strict ten-dimensional algebra K and its actual functor b_K
from the [strict crossed-coefficient construction](2026-10-10-044700-betti-image-obstruction-and-crossed-ten-dimensional-coefficient.md).
Its two representable projectives Pg,Pz map to G,Z. Its morphisms are

    End(Pg)=k{1,c,η,ηc},
    Hom(Pg,Pz)=k{u,uc,uη},
    Hom(Pz,Pg)=kv,
    End(Pz)=k{1,uv}.

The degrees are |c|=|u|=0 and |η|=|v|=1. The differential is zero,
and the actual relations include cη=vu=cv=ηv=uηc=0.

Fix

    X=Cone(u:Pg→Pz)=Pg[1]⊕Pz,
    Y=Cone(v:Pz→Pg[1])=Pg[1]⊕Pz[1].                         (1.1)

The indicated cone differentials are u from the first X cell to
the second and v from the second Y cell to the first. Let
a:C→Perf(K) send the mixed-Kronecker source projectives E,F to X,Y,
with arbitrary closed degree-zero arrow maps A1,A2 and arbitrary
closed degree-one maps B1,B2.

For the original four-cell object Z, the return is exactly

    b_K a(Z)=b_K Cone(A1:T1→T2),
    Ti=Tw(X⊕Y,d=Bi),                                      (1.2)

where the outer A1 is the off-diagonal map from the X part to the
Y part. A2 does not occur in this particular object's formula; it
remains an arbitrary allowed arrow map of the functor.

## 2. All possible actual arrow maps

Use target rows (Pg[1],Pz[1]) and source columns (Pg[1],Pz). The
complete degree-zero chain-map space is

    [[a·1+b·c,       e·v],
     [h·u+i·uc,      j·uv]],                                (2.1)

with six arbitrary scalar coefficients. All such maps are closed:
the entries of d_Y f-f d_X are products containing vu or its
consequences, and hence vanish. The only degree -1 map has its
Pz→Pz[1] component equal to the identity; its boundary is the
nonzero combination of the v and u entries (the relative sign
depends on the fixed shifted-map convention). Thus H^0Hom(X,Y)
has dimension5. The coefficient a of the identity is unaffected
by this boundary.

The complete degree-one space, again with every element closed, is

    [[r·η+s·ηc,       0],
     [t·uη,           0]].                                 (2.2)

The differential from degree zero is zero, so these give all three
independent degree-one classes. There are no other nonzero degrees
apart from the one-dimensional degree -1 chain space just described.
In particular every possible Bi is covered by (2.2), not just a
selected induced cross map.

## 3. Vertexwise derived reduction

Let R=A10/rad(A10). Work with the actual projective models of G,Z
and then reduce to R. At the U vertex their cohomology is

    G_U=k in degrees -1,0,
    Z_U=k in degrees -1,0.

The map u is the identity between their degree -1 terms at U; v
is zero there. At the V vertex,

    G_V=k in degrees -1,0,
    Z_V=k in degrees -2,-1.

Here u is zero, while v maps the degree -1 term of Z to the
degree0 term of G by the identity. The loop c, ηc, uc, uη and
uv all reduce to zero. The remaining η maps the degree -1 term
of G to its degree0 term by the identity at BOTH vertices.

Canceling the indicated scalar cone differentials in (1.1) gives
the following exact Betti polynomials, with t recording cohomology
degree after derived reduction:

    X_U: t^(-1)+1,            X_V: 2t^(-2)+2t^(-1),
    Y_U: 2t^(-2)+2t^(-1),     Y_V: t^(-3)+t^(-2).             (3.1)

Thus their total dimensions are respectively (2,4) and (4,2).

Every degree-one map in (2.2) induces ZERO on this reduced
cohomology, at each vertex. For ηc and uη this follows from the
ordinary radical entries. For η itself, at U it starts in the
u-canceled source cell of X, and at V it lands in the v-canceled
target cell of Y. The surviving X and Y cohomology classes are
therefore sent to zero.

Consequently the triangle Y→Ti→X→Y[1] gives

    β_U(Ti;t)=2t^(-2)+3t^(-1)+1,
    β_V(Ti;t)=t^(-3)+3t^(-2)+2t^(-1).                        (3.2)

Each has total dimension6. This uses the actual Bi maps and their
zero induced cohomology maps; it does not replace them by zero in
the K category.

## 4. The outer map retains rank at most one

The off-diagonal outer map in (1.2) factors STRICTLY as

    T1→X --A1--> Y→T2.                                     (4.1)

After reduction, the first map is surjective on cohomology and
the last injective, because the Bi maps induce zero. Hence the
cohomological rank of (4.1) equals that of A1:X→Y itself. This
factorization prevents hidden choices of nullhomotopies for Bi
from adding an extra outer component.

From (2.1) and the scalar cancellations in (3.1), the only surviving
cohomology component of A1 at either vertex is its coefficient a
of the Pg identity. At U it maps the surviving degree -1 class
of X to the degree -1 class of Y. At V it maps the surviving
degree -2 class of X to the degree -2 class of Y. The v and u
entries either vanish or meet the canceled cells, and the other
entries are radical. Therefore the rank is1 at EACH vertex if
a≠0, and0 at each if a=0.

The cone in (1.2) consequently has total Betti dimension

    10 at each vertex when a≠0,
    12 at each vertex when a=0.                             (4.2)

For completeness, when a≠0 its exact polynomials are

    U: 2t^(-3)+4t^(-2)+3t^(-1)+1,
    V: t^(-4)+3t^(-3)+4t^(-2)+2t^(-1).                      (4.3)

When a=0 they are (1+t^(-1)) times the respective polynomials
in (3.2). Formula (4.2) alone suffices for the obstruction.

## 5. Exact conclusion and stopping scope

The desired Z has total Betti dimension2 at each vertex, with
polynomials t^(-1)+1 at U and t^(-2)+t^(-1) at V. Total Betti
dimension is invariant under a common cohomological shift. Hence

    b_K a(Z) is not isomorphic to Z[t] for any integer t,

for EVERY actual arrow tuple with the image pair (1.1).

Applying a common shift s to both X,Y shifts the entire functor
and (1.2) by s, up to the conventional signs. It cannot change
(4.2), so the same exclusion covers all such common shifts.
Independent shifts of the two image coefficients are not included.

The proof excludes only this ONE-STEP periodicity equation. It
does not show that later iterates cannot reduce the Betti dimensions,
does not rule out a higher period for this functor, and does not
classify arbitrary K10 coefficient pairs. The crossed K10 interface
and its higher-period construction problem remain open. This closes
the requested bounded first test; no further small-complex enumeration
is performed here.
