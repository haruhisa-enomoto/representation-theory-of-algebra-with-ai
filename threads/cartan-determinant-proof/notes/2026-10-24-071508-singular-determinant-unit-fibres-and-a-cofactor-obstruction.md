# A singular determinant-unit fibre of a finite-global-dimension source

Date: 2026-10-24T07:15:08+09:00
Agent: /root
Recorded by: /root; constructing provenance retained.

Constructing agent: /root.
Status: proved/agent over every field; not independently audited or
owner-checked. No module computation is used.

An eleven-dimensional algebra of global dimension three has a positive
weighted degeneration whose graded Cartan determinant is identically one
but whose global dimension is infinite. Thus, even with the required
finite-global-dimension source, a determinant-unit certificate for a
particular filtration is strictly weaker than a strict-resolution
certificate for that filtration.

This does not distinguish the two EXISTENCE properties on the class of
finite-global-dimension sources: the source below also has its good path
grading. The unrestricted conjecture that every such source admits some
determinant-unit filtration is not proved.

## 1. Source algebra and actual simple resolutions

Work over an arbitrary field k. Use right modules and path products in
traversal order. Take vertices 1,2,3,4 and arrows

    a:1->2,   b:2->3,   c:3->2,   d:2->4,   e:4->1.

Let A be the monomial algebra in which every composable length-two path
is zero except bc and de. Write

    p=bc,       q=de.

Every length-three path is zero: a continuation of bc contains cb or cd,
and a continuation of de contains ea. Likewise neither permitted pair
can be extended to the left without a forbidden pair. The basis is

    e1,e2,e3,e4, a,b,c,d,e,p,q,

so dim A=11. The right projectives have bases

    P1=(e1,a),    P2=(e2,b,d,p,q),
    P3=(e3,c),    P4=(e4,e).

Their radicals satisfy actual module identifications

    rad P1=S2,       rad P2=bA direct_sum dA ~= P3 direct_sum P4,
    rad P3=S2,       rad P4=S1.

The two isomorphisms in rad P2 send e3 to b and c to p, and e4 to d
and e to q. They are injective by the displayed path basis, with disjoint
images. These descriptions give minimal simple resolutions and yield

    (pd S1,pd S2,pd S3,pd S4)=(2,1,2,3).

In particular gldim A=3. No inference from its Cartan determinant is
used to prove finiteness.

## 2. All positive path-basis weights and their determinant

Assign positive integer weights

    w(a)=x, w(b)=y, w(c)=z, w(d)=u, w(e)=v,
    w(p)=r, w(q)=s.

Use degree zero on the idempotents. The path-basis filtration is
multiplicative exactly when

    r>=y+z,       s>=u+v.                              (1)

These are its only nontrivial product inequalities. Set F^j A to be
the span of the basis vectors of weight at least j. Then F^0 A=A and
F^1 A=rad A. The associated graded B retains bc=p exactly when the
first inequality is equality, and retains de=q exactly when the second
is equality.

With projectives indexing rows and simple composition factors indexing
columns, its graded Cartan matrix is

    [ 1       t^x       0     0 ]
    [ t^s     1+t^r     t^y   t^u ]
    [ 0       t^z       1     0 ]
    [ t^v     0         0     1 ].

Transposing gives the other Cartan convention and leaves the determinant
unchanged. Eliminating the last two diagonal unit entries gives

    D_F(t)=1+t^r-t^(y+z)+t^(x+u+v)-t^(x+s).            (2)

This computation uses the weighted basis dimensions, regardless of which
products survive.

Put A0=y+z and B0=x+u+v. The determinant is identically one exactly
when the multisets {r,B0} and {A0,x+s} agree. Thus the whole unit locus
inside (1) is the union of the following two sets:

    r=y+z,       s=u+v;                               (3)

    y+z=x+u+v,   r=x+s,   s>=u+v.                    (4)

In (3) both products survive, and B is isomorphic to A. In the strict
part s>u+v of (4), both products disappear. Then B has radical square
zero and p is a new loop at vertex 2. Its second simple satisfies

    Omega_B S2 has S2 as a direct summand,

so its minimal projective resolution never terminates. Hence gldim B
is infinite, although (2) is identically one.

For completeness, losing just one product also makes B singular. If bc
is lost, pB=S2 is a direct summand of rad P2. If bc survives but de is
lost, then qB=S1 is a direct summand of rad P2, while rad P1=S2. The
resulting two-simple syzygy recurrence again never terminates. Thus the
finite-global-dimension locus for this fixed path basis is exactly (3),
strictly smaller than its determinant-unit locus.

## 3. One explicit singular unit fibre and its resolution cancellation

Choose

    (x,y,z,u,v,r,s)=(1,1,2,1,1,4,3).

Both inequalities in (1) are strict. Formula (2) becomes

    D_F(t)=1+t^4-t^3+t^3-t^4=1.

The source still has global dimension three; the fibre B is the
radical-square-zero algebra on the seven radical basis arrows, including
p:2->2 and q:2->1. It has dimension eleven and infinite global dimension.

There is a direct explanation of the cancellation which does not assert
that its infinite resolution is exact at a finite stage. For a
radical-square-zero algebra, the minimal simple resolutions are indexed
by walks in its radical quiver. A walk contributes its endpoint projective,
its total internal weight, and sign (-1)^(walk length).

All directed cycles meet vertex 2. The four first-return excursions
starting at 2 are

    p,        qa,        bc,        dea.

Their (length,weight) pairs are respectively

    (1,4),    (2,4),     (2,3),     (3,3).

In every walk containing a complete excursion at 2, replace the first
such excursion by its partner under

    p <-> qa,       bc <-> dea.

This is an involution: it preserves the starting and ending vertices and
total internal weight, and reverses the parity of the length. Walks with
no complete return excursion have uniformly bounded length, since their
part before first hitting 2 and part after leaving 2 run along an acyclic
subquiver. Thus every infinite tail of the alternating weighted walk sum
cancels, while the actual minimal resolutions remain infinite.

Equivalently, the four signed cycle-cover contributions in the determinant
cancel in these same pairs. Every cycle uses vertex 2, so there are no
additional products of vertex-disjoint cycles. This is a finite polynomial
certificate, not a homological termination certificate.

## 4. A Cartan-only obstruction to determinant-unit filtrations

Let A be any split basic algebra and let C be its ordinary Cartan matrix,
in one fixed row convention. For a finite positive radical filtration,
let W_ij be the sum of the weights of a homogeneous radical basis in its
i,j block. Then W_ij>0 exactly where that radical block is nonzero, and
Jacobi's determinant formula gives

    D_F'(1)=sum_(i,j) cof_ij(C) W_ij.                  (5)

If the cofactors on radical-supported blocks all have the same weak sign
and at least one is nonzero, (5) cannot vanish. Therefore no such
filtration has constant graded Cartan determinant one. This criterion
uses only C and radical support, not the multiplication coefficients.
It is sufficient for exclusion, not a complete characterization.

For a concrete endpoint-one example, take the radical-square-zero
algebra with Cartan matrix

    C=[1 0 0 1
       0 1 1 0
       0 1 1 1
       1 1 0 1].                                    (6)

It has four idempotents and six radical arrows, hence dimension ten.
Its quiver is strongly connected. Every Peirce radical block is
one-dimensional, so any positive filtration assigns a positive weight
to each of those six arrows, whatever adapted basis is chosen.

Let A0 be the total weight of the 1<->4 cycle, B0 that of the 2<->3
cycle, and T0 that of the 2->3->4->2 cycle. Its determinant is

    D_F(t)=(1-t^A0)(1-t^B0)+t^T0.                    (7)

At t=1 this gives det C=1, but D_F'(1)=T0>0. Thus this algebra has no
determinant-unit positive filtration. Equivalently, the cofactor matrix is

    [ 1 -1  1  0
      1  0  1 -1
     -1  0  0  1
      0  1 -1  0 ],

whose entries on the six radical blocks are 0,1,0,1,0,1.
Any change of primitive idempotent lifts preserves the one-dimensional
Peirce dimensions and the square-zero multiplication, so it cannot avoid
(7). The algebra has infinite global dimension, since a simple on a
directed cycle has nonzero radical-square-zero syzygies in every degree.
It is not a finite-global-dimension counterexample to the grading route.

## 5. What this changes for the proof goal

The eleven-dimensional source proves that singular determinant-unit fibres
really occur in the source class relevant to CDC. Therefore requiring a
good fibre or finite Rees corrections discards some valid determinant
certificates. Infinite weighted resolution tails can cancel without
terminating, as the explicit involution demonstrates.

The ten-dimensional example proves that endpoint determinant one alone
does not supply a determinant-unit filtration for arbitrary algebras.
Neither example proves or refutes existence of such a filtration for
EVERY finite-global-dimension algebra. That universal nonemptiness is a
weaker sufficient target to investigate, while the original field-flexible
CDC goal remains unchanged.

The small Cartan matrices and determinant expansions were found using
exact symbolic matrix reasoning in scratch. The proofs above give the
full all-field scope directly from path bases, radical decompositions
and explicit polynomial formulas. No QPA module calculation or data
output is used, and no computational census claim is made.

## Canonical implications

Claim 96 records the singular determinant-unit fibre of a finite-global-
dimension source and the cofactor exclusion criterion. The active proof
route now also seeks determinant-unit filtrations without requiring finite
global dimension of their fibres. Neither universal existence nor CDC is
proved by these examples.
