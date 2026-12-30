# Invertible outgoing maps fail with arbitrary prefix support

Date: 2026-09-23T15:11:41+09:00
Agent: /root
Status: proved/agent

## Result

Work over C with the branching bypass algebra A_b, the thin brick B,
and J=I_y^C of dimensions (21,6,1) on the old suffix z,x,y.
For a module E, write G_E:E_x->(E_y)^6 for the combined map of
its six arrows from x to y.

If B,J are lower canonical labels of a bicompact torsion pair,
some further lower label E has nonzero y-component and noninvertible
G_E. There is no restriction on dimensions or prefix support.

This removes the support hypothesis from the
[preceding theorem](2026-09-23-145307-complete-outgoing-maps-cannot-finish-the-old-injective-boundary.md).
That note supplies the open-orbit quotient test and injective hyperplane
obstruction used here. The
[earlier opposite-extension theorem](2026-09-23-143124-opposite-extensions-obstruct-old-injective-completions.md)
still confines every y-zero companion of B,J to the four middle
vertices. We do not exclude the remaining noninvertible case or settle
a full campaign node.

Some intermediate assertions below allow surjective G_E with a
nonzero kernel. The final orbit estimate uses invertibility explicitly.
The last section closes one concrete large-kernel supplement by a
separate argument.

## The outgoing chart and its two projections

Suppose G_E is surjective, and put

    c=dim E_y>0,       n=dim E_o,       a=dim E_z,
    k=dim ker G_E,     dim E_x=6c+k.

On a full-rank matrix chart, write E_x=K direct-sum (E_y)^6 so
that the six outgoing maps are coordinate projections and kill K.
The fifteen independent old relations leave twenty-one free maps
E_z->E_y. The six components E_z->K are unconstrained. The
bypass has five free components E_o->E_y and one free component
E_o->K; its e_2 component is determined by p s_1 s_2.

Let Gamma retain the six prefix vertices through z and all their
incidence relations, and add a vertex Y with twenty-one free arrows
z->Y and five free arrows o->Y. The quotient E'=E/S_x^k belongs
to the invertible outgoing chart and is equivalently a Gamma-module.

The matrix charts just described are products of a full-rank outgoing
matrix chart, the Gamma representation variety, and an affine space
of dimension k(6a+n). Projection to Gamma is open and sends an
orbit onto the orbit of E'. Hence an open orbit of E gives an
open Gamma-orbit of E'.

Projection to the old C-restriction is open too. The prefix variables
satisfy only their own relations, and the bypass equation eliminates
a component. Therefore a canonical open orbit of E gives an open
orbit of E|C inside the surjective outgoing locus.

For fixed a,c,k, that old locus is irreducible: over the irreducible
full-rank outgoing-matrix locus, its first-arrow solutions form a
vector bundle of rank a(21c+6k). These are statements about actual
reduced representation varieties, not assertions that every canonical
label is rigid.

## Simultaneous extensions with a quadratic correction

Let E be Hom-orthogonal to J and have surjective G_E. If both
Ext^1(E,J) and Ext^1(J,E) are nonzero, E,J cannot be lower
canonical labels of the same bicompact pair.

Choose an extension cocycle alpha:E->J vanishing on the old suffix;
this is possible because J is C-injective. Its blocks occur only
on c_j:v_j->z and d:o->x. Choose a cocycle eta:J->E. By lifting
its six x->y blocks through the surjection G_E, change its splitting
at x so all those blocks vanish. Its remaining blocks then occur
only on the six arrows z->x.

Insert t alpha and t eta into the direct sum. The only possibly
nonzero mixed term in a defining relation occurs in d e_2=p s_1 s_2.
If alpha_p is the induced block of p, that extra term is

    t^2 E(s_2) eta_(s_1) alpha_p:E_o->E_y.

Choose delta:E_o->E_x with

    E(e_2) delta=E(s_2) eta_(s_1) alpha_p,

using surjectivity of E(e_2), and add t^2 delta to the E-to-E
block of d. This repairs the relation exactly. No other defining
relation involves d; the outgoing maps remain diagonal, so there
are no higher terms. The two nonzero first-order classes therefore
integrate into actual modules. The simultaneous-deformation obstruction
from the earlier note proves the assertion.

## Two Ext conditions

Let Q_0 be the constant module on the five prefix vertices other
than z, and set h=dim Hom(E,Q_0). The established sequence

    0 -> J -> I_y^(A_b) -> Q_0^21 direct-sum S_o^5 -> 0

and Hom(E,J)=0 give

    dim Ext^1(E,J)=21h+5n-c.                                  (1)

Also Ext_C^2(-,E|C)=0 whenever G_E is surjective. For S_z, the
map computing second Ext is E_x^6->E_y^15. After the surjection
E_x->E_y^6, it is the rank-fifteen scalar relation matrix tensored
with E_y, so it is onto. The other old simples have projective
dimension at most one. Since C has global dimension at most two,
the vanishing extends from the simples to every finite module.

The old projectives are the ambient ones. The old Euler form and
Hom(J,E)=0 consequently give

    dim Ext^1(J,E)=440c+120k-21a.                              (2)

The preceding extension argument implies that each such canonical E
satisfies at least one of

    (L) c=21h+5n;
    (R) 21a=440c+120k.                                        (3)

## Type R has no maps to B/S_y

For type R,

    a-(6c+k)=(314c+99k)/21>0.                                 (4)

There is a C-module at these dimensions with both G and z_1:z->x
surjective. Choose a surjection C^a->K direct-sum (C^c)^6.
Lift its second component through the surjective map J(z_1)^c.
Compose every old first arrow of J^c with this lift, and use the
first component of the chosen surjection for the z_1 map into K.
All other K-components can be zero. The old relations hold because
they kill K.

Surjectivity of z_1 is thus a nonempty open condition in the
irreducible old locus. The open orbit of E|C is dense there and
meets this condition. Consequently E(z_1) itself is surjective.

Put B_0=B/S_y. A map E->B_0 then vanishes at x, since B_0(z_1)=0.
As B_0 has essential socle S_x, the entire map is zero. Thus

    Hom(E,B_0)=0 for every type-R label.                       (5)

This conclusion allows arbitrary prefix support and arbitrary k.

## Type L with invertible outgoing map

We now assume k=0 and prove that a type-L label generates S_x.
Let W be the colimit of E on o,u1,u2,v1,v2. Explicitly,

    W=coker(E_u1 direct-sum E_u2 -> E_v1 direct-sum E_v2),

with the map on E_ui equal to (E(b_i1),-E(b_i2)).
The a,b relations make the map from E_o to W well-defined.
Compatible functionals identify W^* with Hom(E,Q_0), so dim W=h.
The maps c_j induce a common map tau:W->E_z.

In Gamma coordinates, write F_l:E_z->E_y for the twenty-one
old-path maps and D_r:E_o->E_y for the five bypass maps.
Dualizing the map into the injective quotient identifies it with

    K_0:W^21 direct-sum (E_o)^5 -> E_y,
        (w_l,v_r) |-> sum_l F_l tau(w_l)+sum_r D_r(v_r).

The two vanishings Hom(E,J)=Ext^1(E,J)=0 say exactly that K_0
is an isomorphism. Use it to identify E_y with W^21 direct-sum
(E_o)^5. Then F_l tau and D_r are the coordinate inclusions.
In particular tau is injective. Choose a complement Z and put

    E_z=W direct-sum Z,       t=dim Z=a-h.

Let P be the six-vertex prefix algebra. Its restriction is

    E|P=F direct-sum S_z^t,

where F retains the other prefix spaces and has z-space W.
Its c_j images jointly span W.

For fixed F and Z, the remaining twenty-one maps on Z are free
in Hom(Z,(W^21 direct-sum (E_o)^5)^21). Changing the complement
Z translates them by a diagonal copy of Hom(Z,W). Choose a
linear complement invariant under the simultaneous base changes on
W and E_o. The resulting affine parameter space has dimension

    L t,       L=440h+105n.                                   (6)

An isomorphism between its points acts through Aut_P(F) times GL(Z).
Indeed it preserves W, the image of the c_j maps. Its possible
Z->W block is precisely the removed translation. The isomorphism
K_0 determines its y-map from the maps on W and E_o, so there
is no additional mixing of the y-summands.

The canonical orbit is open, hence its intersection with this affine
space is open. The acting group has a scalar stabilizer, and therefore

    L t <= dim End_P(F)+t^2-1.                                (7)

Brickness of E also gives

    dim End_P(F)<=h^2+n^2.                                    (8)

An endomorphism of F vanishing on W and E_o extends by zero
on Z,E_x and E_y to an endomorphism of E. Since E_y is nonzero,
such an endomorphism cannot be a nonzero scalar, and must vanish.
Restriction thus embeds End_P(F) into End(W) direct-sum End(E_o).

As c=21h+5n>0, we have h+n>0. Nonnegativity of (2), now with
k=0, yields

    t<=439h+(2200/21)n=L-h-(5/21)n.                           (9)

Equations (7)--(8) give

    t(L-t)<=h^2+n^2-1.                                       (10)

If t>=h+n, the concave function t(L-t) takes its minimum on
the interval allowed by (9) at an endpoint. The two endpoint values are

    (h+n)(439h+104n),
    (439h+(2200/21)n)(h+(5/21)n).

Both are strictly greater than h^2+n^2 when h+n>0. This contradicts
(10). Consequently

    t<h+n,       a=h+t<2h+n.

The incoming arrows at x span at most 6a+n dimensions. Hence

    dim Hom(E,S_x)>=6c-6a-n>114h+23n>0.                      (11)

A nonzero map to S_x is epic, so S_x belongs to T(E).

## Finishing the invertible-map exclusion

Assume all further positive-y lower labels beside B have invertible G.
The y-zero companions of B,J are middle-supported by the earlier
theorem, and therefore have no maps to B_0. Neither does J.
Every type-R label has no maps to B_0 by (5). If there were no
type-L label, the open-orbit quotient test from the preceding note
would force B_0 to have an open orbit, a contradiction.

Thus some type-L label occurs, and (11) gives S_x in the torsion
class. Also S_z is a quotient of J and is torsion. Every positive-y
label other than B has surjective G, so the injective hyperplane
obstruction from the preceding note applies. This contradiction
proves the stated theorem.

The proof does not extend (9) to k>0: its upper bound then has
the additional term (40/7)k. Surjectivity alone is not excluded
by this argument. The Ext dichotomy (3) and the type-R vanishing
(5) do remain valid with such a kernel.

## A large-kernel supplement and its separate exclusion

Here is a concrete surviving type-L dimension pattern. It gives a
rigid brick L with original dimensions

    (dim L_o,dim L_z,dim L_x,dim L_y)=(1,105,631,5),

zero middle components, and dim ker G_L=601. Set L_x equal to
L_o direct-sum six copies of L_z, with d and the six first arrows
the corresponding inclusions. In the equivalent incoming-isomorphism
chart, choose the twenty-one old paths L_z->L_y to be the coordinate
projections of L_z=(C^5)^21, and choose the five paths d a_2,
a=s,t,u,v,z, to send one to the five coordinate vectors of C^5.
Set d e_2=0. These choices determine the outgoing maps and satisfy
all relations.

The incoming-isomorphism chart is the hereditary twenty-one/five-arrow
quiver of the preceding note. At dimensions (1,105,5), the five
bypass vectors force every endomorphism on L_y to be the source
scalar; the stacked old-path map is an isomorphism and forces the
same scalar on L_z. Its quadratic value is one. Thus this chart
has a rigid brick orbit, as does L. On the e_1 incoming block,
G_L is the surjection J(e_1)^5 followed by the outgoing isomorphism
of J^5. Thus G_L is surjective, with kernel dimension 631-30=601.

The brick L is Hom-orthogonal to B,J. The identity prefix and e_1,e_2
of B force a map B->L to vanish except possibly at o, where d is
injective. A map L->B has zero y-component because the five bypass
path images span L_y, while those paths vanish on B; it then vanishes
everywhere since B has essential socle S_y. Similarly Hom(L,J)=0
by those same bypass path images. For a map J->L, surjectivity
of J(e_1) and J(z_1) forces its x-image into two disjoint incoming
blocks of L_x. Its x-, z- and y-components therefore vanish.

Quotient L by the submodule generated at o. This kills all L_y,
one dimension at x, and none at z. The resulting H-module is

    P_z^105

for the six-arrow hereditary algebra H on z,x. Consequently
T(L) contains every H-module generated at z.

In the injective hyperplane construction, take U=ker(t_2) at x.
Its old submodule M_U on z,x is generated at z: the map
N(e_1):Z_U->U is surjective. To verify this, in the old degree-two
path space W_2 one has

    e_1 span{e_2,s_2,t_2,u_2,v_2,z_2}
       intersect span{a_1 t_2:a=e,s,t,u,v,z}
       = span{e_1 t_2}.                                      (12)

In a relation combination witnessing the intersection, comparison
with z_1 s_2 and then s_1 z_2 kills the two extra z-relations.
Comparison with the five positive a_1 e_2 terms then kills all
commutation relations. The eight remaining relations have no e,
so only the displayed e_1 t_2 term survives. Dualizing (12)
gives the asserted surjectivity.

Thus M_U belongs to T(L). The same hyperplane module Y as before
has Y/S_y torsion, because its remaining quotient is a sum of
Q_0 and S_o. If B,L are lower canonical and every other positive-y
label has surjective G, then Y is torsion-free, contains rad B,
and must embed in an open upper label, exactly as in the preceding
hyperplane proof. This is impossible.

In particular L does not complete B,J. A completion retaining this
large-kernel supplement requires a further positive-y lower label
with nonsurjective G. This is a statement about L, not a classification
of all nonzero-kernel labels.

## Canonical implications

Arbitrary middle support no longer repairs a B,J completion using
invertible outgoing maps. Some further positive-y label must have a
noninvertible combined map. Surjective maps with kernel and genuinely
nonsurjective maps remain distinct possibilities; the first explicit
large-kernel supplement above requires another label of the latter
kind.

The reusable orbit estimate, the surjective Ext dichotomy, and the
explicit supplement have complete proofs here. They do not establish
a general exclusion for all surjective companions. No new catalog
entry or durable numerical computation is needed. All full campaign
targets remain unresolved.
