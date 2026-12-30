# A quotient-chain extension repairs the actual q operators

Date: 2026-10-24T22:26:52+09:00
Agent: /root/geometric_orientation

The additional chain and its correction maps were proposed by /root. The actual annihilator and unit pairings are the construction of /root/field_reductions.
Status: `proved/agent`, over Q; not independently audited or owner-checked.
No computation, scan, canonical edit, or Git operation is used.

The input is the repaired q,h2-active W37 action in
`2026-10-24-222652-a-unit-valued-correction-and-an-active-second-chain-give-a-negative-cartan-unit.md`, SHA256
`e72e4bffd83642c1d65c18ecd50a9d15ce7b61b08c8b8acb0b105c2bc3776263`.
The actual N host and cofactor are unchanged. The new ordinary-annihilator
and quotient-beta calculation is the separate constructing contribution
of `/root/field_reductions` in `2026-10-24-222652-the-coupled-quotient-chain-repair-retains-both-unit-cartan-pairings.md`,
SHA256 `9718750719f865dfec2f12306622e9ef6e72f10a07d5abb33eba18885b96f1b4`.
This note owns the new module, complete
incoming operators, and the required localness proof. In particular
localness is not inferred from its now-decomposable ideal quotient.

## 1. The actual five-vector extension

Keep the repaired W37, its ideal image N of dimension12, and
B_N=R semidirect(M plus Hom_k(Z,N)). All modules are right modules
over Q. Write h for the old L2 generator. Adjoin to W37 an a,a'
chain h_x at vertices0,1,2 and a second a' chain g_q,g_q' at vertices1,2.
Their additional R-products are

    h_x b=0, h_x ac=x_T,2, h_x ad=y_T,2,
    g_q a'=g_q', g_q c=h_x,2, g_q d=0,
    h_x Jc=g_q Jc=g_q' Jc=0.                    (1)

All products not determined by these formulas or the idempotents
are zero. The old products remain unchanged.

These formulas define an R-module. The new c,d outputs x_T,2,y_T,2
are terminal simples. The coefficient actions of every new vector
are zero, so the bc,bd cocycle relations and all subsequent coefficient
products are respected. The a' transport and the displayed c equation
are compatible with every coefficient product because h_x,2 Jc=0.
This checks the defining directed and coefficient relations of R.

Give all five new vectors zero action by M and by the new evaluation
ideal. Extend the old action without change. This is B_N-linear:
every new R-product in old W37 lands in N, which is annihilated by
both ideals. Denote the resulting actual module by W42. Then

    W42(M plus L)=N,
    dimvec W42=(10,15,17), dim W42=42.            (2)

The action quotient is genuinely decomposable:

    W42/N=Etr direct_sum V5.                      (3)

Here V5 has the h_x identity chain, the g_q a' chain, and
g_q c=h_x,2, g_q d=0; all coefficient products vanish. The terminal
x,y terms in (1) disappear in N. No locality conclusion is drawn
from (3).

## 2. The annihilator and action quotient

All new vectors are annihilated by the ideals, so the annihilator
V42 is the old V37 plus the five new vectors as a vector space.
It is not asserted to be their R-direct sum. In fact put

    q_x=h_x-1_T

at the three vertices. This is an ordinary identity chain, since its
c,d products cancel. In these coordinates g_q c=1_T,2+q_x,2.
The new annihilator therefore has dimension vector (9,12,14).

The action quotient Qact=W42/V42 is unchanged from W37. It has
vertex spaces (k h,I,I), with p,q,ha at vertex1 identified with
x,-y,z. The a map sends h to ha and a' is an isomorphism. The
c,d actions are qc=ha and pd=ha.

The separate ordinary-Hom construction gives

    h(Y,V42)=0, h(Z,V42)=4, h(J,V42)=8, h(X,V42)=10.            (4)

Its key source restriction is concrete: under the a' identification,
g_q x=1_T+q_x and g_q x^2=x_T is nonzero. Since x^2 kills the
J and X sources, their images have zero g_q coefficient. The remaining
maps give the two regular rows, the q_x identity chain and the old Z.
These counts are attributed to `/root/field_reductions`, rather than
obtained by an assumed direct-sum decomposition.

## 3. The new actual q lift

For i=3,4 define a map f_q:F_i^N->W42 by

    first old P1 generator ->g_q,
    first P0_x generator ->h_x,
    other first coordinates and buffers ->0,
    second old P1 generator ->q,
    second P0_x generator ->old h,
    other second coordinates ->0,
    appended N ->0.                              (5)

The first restriction to the actual kernel K_old is exactly nu_q:

    C(1) ->g_q c-h_x aa'=0,
    D(1) ->0,
    C(x) ->x_T,2, D(x) ->y_T,2,
    all other terminal parameters ->0.

The coefficient, B/B' and buffer coordinates map zero. The first
map descends through U3 because C(z),D(z) are killed, and through
U4 without further conditions. The second map descends because the
old h satisfies h ac=h ad=0.

The second P0_x term in (5) is essential. For a T-linear evaluation
f:I->A, its compatibility equation is

    first_map(f(x))=a4(f(y))=nu_h([f]).           (6)

On a free terminal orbit, write f(i)=it. The two sides read the
same augmentation coefficient of t and give x_T,2 or y_T,2.
Both sides are zero on the free coefficient orbits, the nonfree
I tensor Z directions and all buffers. The first-map values at
f(y),f(z) are zero. Thus (6) and its zero companions prove old
evaluation compatibility on all I inputs. On free vertex1 and
vertex2 inputs the calculation is the displayed restriction nu_q.
New evaluation is zero on both sides since q and h have zero
p-chain projection. Hence (5) is an actual B_N-map.

This repairs the exact prior obstruction: without g_q, the first
P0_x unit produced a nonzero -1_T term at C(1). The new c product
in (1) cancels it, while retaining the required C(x),D(x) outputs.

## 4. Complete incoming operator classification

As before, an incoming map induces X_i->Qact. Its vertex1 parameter
is A p+B q+C ha. For i=1 only ha is an ordinary R-map direction;
for each other i all three are available before evaluation constraints.
The new evaluation forces the appended N map to be A times inclusion.
The zero-operator maps are precisely Hom_R(D_i,V42), where
D_i=O_i plus X_i plus S2^(b_i).

For i=2,5 the source Axy relations include C(x)=0 and D(y)=0.
Evaluation at the free terminal vectors gives respectively

    0=B x_T,2,    0=A y_T,2.

Thus A=B=0, including every possible correction map. For i=1 the
same conclusion already follows from the ordinary operator space.

The ha operator from W37 remains an actual map for all five objects:
first old P1->1_T, second old P1->ha, all other coordinates zero.
The repaired p operator remains an actual map for i=3,4:
first old P1->g, first P0_y->1_T; second old P1->p,
second P0_y->h; appended N by inclusion; other coordinates zero.
The new q operator for those two objects is (5).

These are independent in Qact and exhaust its ordinary operator
space. Therefore the full classification is

    Hom_B(F_i^N,W42)=Hom_R(D_i,V42) plus k f_ha       (i=1,2,5),
    Hom_B(F_i^N,W42)=Hom_R(D_i,V42)
                         plus k f_ha plus k f_p plus k f_q (i=3,4).

The exact operator dimensions are (1,1,3,3,1). In particular the
absence of q operators used in the W37 return is false for W42.

## 5. Split localness despite the decomposable ideal quotient

We prove End_B(W42) is local using the action quotient Qact, not
the decomposable quotient (3). The ring End_R(Qact) is the split
local End_T(I): commuting with a' reduces to the right-T map on I,
and the vertex0 inclusion fixes its restriction to the socle. Its
endomorphisms are a scalar plus the two radical-to-socle maps.

Consider the kernel K of

    End_B(W42)->End_R(Qact).

A map f in K has image in V42 and kills N: since N is the ideal
image, f(N)=f(W42)(M plus L)=0. Write

    f(h_x)=P(r)+T(s)+alpha h_x

at vertex0. Applying ac and ad to (1), whose right sides belong
to N, gives

    rx=ry=0, sx+alpha x=sy+alpha y=0.

Thus r lies in kz and s+alpha lies in kz. At vertex1 the expression
for f(g_q) may involve the old g, the new g_q, coefficient vectors,
h_x,1 and hb. The old g coefficient is zero since f(g_q)Jc=0.
Write delta for its new g_q coefficient. Comparing

    f(g_q)c=f(h_x,2)

first gives delta=alpha from the h_x coordinate. The T-row constant
coefficient on the left is zero, while the one on the right is
-alpha. Hence alpha=delta=0.

Therefore every f in K kills the new h_x and g_q top coefficients.
On the B-top, its values on the old generators can lie only in those
two new directions: all other annihilator vectors are in the radical,
and the old g and b chain belong to N. Hence the product of any two
elements of K acts zero on the B-top. Products of twice the Loewy
length many elements act zero on W42, by successive radical layers.
Thus K is a nilpotent ideal.

The image is a unital subalgebra of the split local End_R(Qact), so
it is local with residue Q. The nilpotent-kernel argument proves that
End_B(W42) is split local. This proves actual indecomposability even
though W42/N is decomposable.

W42 is distinct from every inflated generator by its nonzero action,
and from the five F_i^N by dimension42. The unchanged host is basic,
so adjoining W42 gives a basic seventeen-object source.

## 6. The exact negative unit and scope

The N host is unchanged from the repaired W37 construction. Its
primitive left nullvector is

    l37=(1,-1,0,0,0,0,0,0,2,-1,0,0,0,0,-3,2),

and its adjugate cofactor is one. The coefficient-object weights
are zero, so (4) gives the exact incoming pairing

    l37 u_W42=9-12+2*4-3*8+2*10=1.              (7)

The separate outgoing calculation gives beta(Etr)=1 and beta(V5)=0.
For the latter, h(V5,P0),h(V5,P1),h(V5,X)=(2,2,2) and
h(V5,S2)=0; these are actual maps, not dimension-vector pairings.
All outgoing maps to inflated targets factor (3). Consequently
beta(W42)=1. The exact bordered determinant is therefore

    det Cartan End_B(G_N plus W42)=-1.            (8)

This is a new eligible ordinary source with actual q operators.
Neither the W37 external-q return nor the earlier first-P0-head return
is transported to it. The first full approximation and its new kernel
are assigned to `/root/graded_realization`. This note proves no finite
or infinite global-dimension assertion for W42.

Homological continuation (2026-10-24T22:49:26+09:00): [the unused-target four-step return](2026-10-24-224926-an-unused-target-forces-a-four-step-return-despite-both-source-operators.md) proves infinite global dimension for this source. The module, operator and basicness constructions above remain unchanged.
