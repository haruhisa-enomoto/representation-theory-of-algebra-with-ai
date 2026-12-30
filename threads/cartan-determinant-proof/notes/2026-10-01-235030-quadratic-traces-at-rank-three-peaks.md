# Quadratic traces at rank-three Loewy peaks

Date: 2026-10-01T23:50:30+09:00
Agent: /root
Status: proved/agent; not independently audited or owner-checked

## Statement

Let A be a split-basic finite-dimensional algebra over a field, with three
simple modules, global dimension at most three, and Cartan determinant -1.
Use the left-module Cartan convention of the proof thread. Choose distinct
vertices l,r maximizing respectively the left and right projective Loewy
lengths, and let s be the third vertex. Put

    E=C(A)^(-T),   m=E_ll,   n=E_rr,   Delta=C(A)_ss,
    a=dim Ext^1(S_l,S_r),   h=dim Ext^1(S_r,S_l),
    c=dim Ext^2(S_l,S_r),   d=dim Ext^3(S_l,S_r),
    w=dim e_s J^2 e_s / e_s J^3 e_s,
    delta=m+n-2-ah.

The inherited peak results give m,n>=1, h>0,

    dim Ext^2(S_l,S_l)=m-1,
    dim Ext^2(S_r,S_r)=n-1,
    Ext^2(S_r,S_l)=0,
    h(a-c+d)=mn+Delta.

Then

    0 <= w <= delta,                                      (1)
    hd-Delta=(m-1)(n-1)+1+hc+delta.                       (2)

In particular, in the branch m,n>=2,

    hd-Delta >= (m-1)(n-1)+1+hc+w >= 2.                  (3)

If hd-Delta=2 in this branch, then m=n=2, c=delta=w=0 and ah=2.
Moreover B=A/Ae_sA is, up to taking the opposite algebra and relabelling
vertices, the eight-dimensional algebra

    x,y: l -> r,    z: r -> l,    xz=zy=0,               (4)

where paths in (4) multiply from left to right. This quotient has global
dimension three and Cartan determinant one. This does not settle the sign
of A, or assert that a negative A realizing this branch exists.

## 1. Quadratic cyclic traces

Choose an admissible quiver presentation with arrow ideal R and relation
ideal K. Let Z_i be the space of minimal relations from vertex i to itself:

    Z_i=e_i(K/(RK+KR))e_i.

Its dimension is dim Ext^2(S_i,S_i). Taking the length-two component of a
relation is well defined on this quotient, since RK+KR has path order at
least three. There are no loops, by finite global dimension.

For each unordered pair {i,j}, let W_ij be the vector space of two-arrow
cycles between i and j modulo rotation. Thus dim W_ij is the product of
the two arrow counts. Put W=W_lr direct_sum W_ls direct_sum W_rs.
The quadratic components followed by rotation define

    q: Z_l direct_sum Z_r direct_sum Z_s -> W.

This map is surjective. Indeed, the radical part of HH_0(A/J^3) is exactly
its cokernel: off-diagonal paths are commutators with vertex idempotents,
and the remaining length-two commutators identify cyclic rotations.
The recorded Keller input gives HH_0(A)=k^3. The quotient map is onto on
HH_0, and the three vertex classes remain independent in A/J^3. Hence
HH_0(A/J^3)=k^3, proving surjectivity. This uses the source-checked input
of counterexample Claim 45, not a new literature assertion.

Projection to W_lr annihilates Z_s. Consequently

    f: Z_l direct_sum Z_r -> W_lr

is onto. Its kernel has dimension

    dim ker f=(m-1)+(n-1)-ah=delta.                    (5)

In particular delta>=0. This already strengthens the previous peak-pair
relation-growth condition.

## 2. The third quadratic corner

Write W'=W_ls direct_sum W_rs. The image q(Z_s) lies in W'. The full
length-two path space of cycles based at s maps isomorphically onto W'
under rotation: with three loopless vertices every such path passes through
l or r. Its relation subspace is the image of the quadratic-part map from
Z_s. It follows that

    dim(W'/q(Z_s))=dim e_s J^2 e_s / e_s J^3 e_s=w.    (6)

Surjectivity of q induces a surjection

    ker f -> W'/q(Z_s).                              (7)

To see this, lift any element of W' along q. The Z_l direct_sum Z_r part
of the lift has zero W_lr component and therefore belongs to ker f; the
Z_s part disappears in the quotient. Equations (5)--(7) prove (1).

When delta=0, f is an isomorphism. In particular the projected quadratic
parts of all self-relations at l and r are independent and their images
are complementary in W_lr. No nonzero linear combination of those minimal
self-relations has vanishing projected quadratic part. Also w=0: every
length-two return at s lies in J^3. Higher returns at s are not excluded.

## 3. Terminal third extensions

The peak identity h(a-c+d)=mn+Delta rearranges to

    hd-Delta=mn-ah+hc
            =(m-1)(n-1)+1+hc+delta.

This proves (2)--(3). In the branch m,n>=2, equality hd-Delta=2 forces
each nonnegative remainder to vanish and (m-1)(n-1)=1. Therefore

    m=n=2,    c=delta=0,    ah=2,    w=0.              (8)

The old polynomial in counterexample Claim 30 becomes

    1+delta t^2+((m-1)(n-1)+ch)t^4.

It is automatically positive once delta>=0. Thus that polynomial does not
give an additional test after the quadratic trace condition is imposed.
In particular the old formal package (m,n,h,Delta,a,c,d)=(2,2,1,1,3,0,2)
has delta=-1 and is excluded. This rejects an inherited numerical package;
it is not a search for an algebraic counterexample.

## 4. The extremal two-vertex quotient

Assume (8), and let B=A/Ae_sA. Projection of an admissible presentation
retains exactly the arrows between l and r. The projected A-relations
generate the relation ideal, so the minimal B-relation counts are bounded
by the corresponding A-counts. Both off-diagonal counts are zero, and each
diagonal count is at most one. The isomorphism f from Section 2 supplies
one independent quadratic relation at each vertex, with complementary
images under rotation. Thus each diagonal count is exactly one.

Because ah=2, one arrow space is two-dimensional and the other is
one-dimensional. Taking the opposite algebra if necessary, write

    x,y:l->r,    z:r->l.

Complementarity permits a basis choice so that the two initial quadratic
relations are xz and zy. Every path of length four contains xz or zy.
It follows that J(B)^4/J(B)^5=0; nilpotence of J(B) then gives J(B)^4=0.
The two lifted self-relations have tails of even length at least four,
which are therefore zero in B. Hence xz=zy=0 holds in B itself.

The algebra B_0 presented in (4) has basis

    e_l,e_r,x,y,z,yz,zx,yzx.

There is an epimorphism B_0->B inducing isomorphisms on the vertex, arrow,
and quadratic layers. Its kernel is contained in the one-dimensional
third radical layer k(yzx). A nonzero kernel would impose an additional
minimal off-diagonal relation yzx=0, contradicting the zero off-diagonal
relation counts. Therefore B=B_0.

For completeness, use right modules in this paragraph. The projectives have
bases

    P_l: e_l,x,y,yz,yzx,       P_r: e_r,z,zx.

The right ideal yB_0 is isomorphic to P_r. The projective cover
P_l->zB_0, sending e_l to z, has kernel yB_0, so pd(zB_0)=1 and
pd S_r=2. Moreover rad P_l=xB_0 direct_sum yB_0, where xB_0=S_r.
Thus pd S_l=3. The right-projective-row Cartan matrix is

    [[2,3],[1,2]],

with determinant one. Transposition or opposition does not change the
claimed determinant or global dimension.

## Scope and next obstruction

This gives an unrestricted necessary inequality and an exact quotient in
one extremal branch, over every field in the split-basic setting. It does
not close the (3,3) cell. In the extremal branch the quotient B has finite
global dimension, but this does not make Ae_sA stratifying or force the
corner e_sAe_s to have finite global dimension. Neither implication is used.

The next proof question in this branch is whether the actual A-resolutions
can realize the extra terminal third extensions required by (2) while the
quadratic return space at s vanishes. For larger delta, (7) specifies how
the third-vertex quadratic returns must be supplied by the kernel of the
peak trace map. These are map-compatibility problems, not resolved by the
new scalar inequality.

## Canonical implications

- Record the rank-three third-corner inequality and extremal quotient as
  proof Claim 65.
- Apply this condition before using the older peak-pair growth test; the
  old unit-excess numerical branch is excluded when m,n>=2.
- Keep both whole-cell goals open. No counterexample hunt was performed.

## Dependencies

- Counterexample Claims 23, 26, and 30: peak support and complementary-minor
  identity.
- Counterexample Claim 45 and its source-checked Keller input: HH_0(A)=k^3
  and the quadratic cyclic-trace description.
