# Own-factor corrections in (epsilon+b)L+v cannot repair the construction

Date: 2026-09-09T13:58:55+09:00
Agent: /root/boundedness_construction, with /root
Status: proved/agent; independently audited and finalized by /root.
Provenance: /root/gsc_n2 and its child independently checked the tensor-probe
and matrix arguments; /root checked the complete proof.
Scope: Sections 1--4 hold over every field, m>=5, under the explicit
canonical-action hypothesis. Section 5 closes every b in rad B_i for
the family (epsilon+b)L+v in characteristic two, m>=6, including
arbitrary finite socle, boundary and off-colour source-factor repairs.

## 1. The surviving own-period action

Retain the setup and maps of
[the tensor-probe theorem](2026-09-09-135431-a-tensor-probe-forces-surviving-own-colour-actions.md).
Fix colour i and let T=B_i tensor N_else. Suppose the primary own
component has, on Ext_A^*(U_i,T), precisely the action bL, where

    b in rad B_i, b^2=0,
    L is a nonzero scalar linear form in the surviving high periods.

All remaining terms in its U_i-end may be arbitrary as long as they
act zero on this target. Arbitrary compatible lifts are allowed.
Append arbitrary finite socle and boundary components, including own
socle copies, and arbitrary OFF-colour source-factor components.
Components may be added within existing outputs. These repairs cannot
give a common-arrow diagram.

The motivating example is characteristic two with

    xi_i=(epsilon_i+b)L+v_i,

where epsilon_i is a nonzero off-i Y coefficient linear form and v_i
is a scalar quadratic in the degree-one Y self-extensions. The change
epsilon_i -> epsilon_i+b is a coefficient-algebra automorphism when
b^2=0, so it preserves the earlier U_i rank calculations. Nevertheless
the present probe excludes it.

## 2. Exact parity sectors

Write P(z)=(1-z^2)^(-Q)=sum p_n z^n, with p_n=0 for n<0, and
V(z)=sum b_n z^n=(1-z)^(-Q). The source augmentation

    Ext_A^n(k,T)->Ext_A^n(U_i,T)

has image soc B_i in precisely the all-even tensor sectors. Thus
its rank is p_n. The source LES gives the exact input dimensions

    e_i(n)=D b_n-p_n+b_(n+1)-p_(n+1),                 (1)

and the quotient of the canonical source image has dimension
b_(n+1)-p_(n+1).

Let r=rank_B multiplication by b. For b!=0, soc B is contained in
bB. The period module has a free parity decomposition, and L acts
injectively on every parity sector. On the canonical quotient, the
exact rank of bL is

    r b_n-p_n.                                      (2)

Indeed its image meets the removed all-even socle sector in
soc B tensor L times the all-even SOURCE sector. This intersection
has dimension p_n; it need not fill the larger target sector of
degree n+2. The removed source socle is killed by b, so it causes
no further source-image correction. If b=0, the preceding broad
annihilation theorem already applies.

The entire socle restriction, not merely its restriction to the
canonical source image, has rank at most

    p_(n-Q).                                        (3)

To prove this, factor s_i through J(B_i) tensor Y_else. The target
B_i is injective, so its local resolution degree is zero. At each
other factor, socle pullback
Ext_B^n(Y,N)->Ext_B^n(k,N) is zero in even degree and nonzero only
in odd degree. Thus the image of the full map s_i^* lies in the
all-odd tensor sector, with Hilbert series z^Q P(z).

## 3. The rank inequality

Use the common kernel and source-factor bounds of the preceding
note. All primary/boundary output actions have total rank at most
the canonical rank (2) plus the one source-LES quotient dimension.
All socle components together add at most (3). A finite collection
of off-colour source factors adds R(n)=O(n^(Q-2)). Therefore

    h_i(n)<=r b_n-p_n+b_(n+1)-p_(n+1)+p_(n-Q)+R(n).   (4)

For another colour h!=i, e_h(n)<=6a_n+b_(n+1), as before. Summing
(4) in adjacent degrees and subtracting (1), the coefficient of
(1-z)^(-Q) at z=1 in the resulting upper bound for the i-th defect
is

    2r+1-D.                                         (5)

Here P/V tends to 2^(-Q), every fixed shift has the same limit at
z=1, and the two negative all-even contributions cancel the two
positive all-odd contributions in this coefficient. The other row
has defect at least -e_h, with coefficient at least -1.

Consequently a common diagram would require 2r+1-D>=-1, or

    r>=(D-2)/2, hence r>=p.                          (6)

This comparison is made using the real limit z approaching1 from
below, so the all-even series' additional pole at -1 causes no
pointwise asymptotic assumption. More explicitly, the coefficientwise
upper bound for the difference of the two defects would have
coefficient 2r+2-D<0 at its pole at1, whereas the equality of the
defects in all sufficiently high degrees makes that difference a
polynomial. A negative divergent upper bound is impossible.

## 4. Square-zero multiplication never has the required rank

Every square-zero b in rad B has rank at most p-1. For a nonzero
non-socle branch let r_x and r_y be its lowest x and y exponents.
Their squares cannot leave a term below the socle. Nor can a square
on one branch cancel the socle with a square on the other: exactly
one of p,q=p+1 is even. Therefore, whenever the respective branch
occurs below the socle,

    r_x>=floor(p/2)+1, r_y>=floor(q/2)+1.

If both branches occur, their sum is at least p+2. The principal
ideal bB has basis given by b and the two branch tails, with the
common socle counted once. Hence

    dim bB=D-r_x-r_y<=p-1.

For a single non-socle branch its ideal has dimension at most p-1;
a pure socle element has rank1<=p-1. This is valid over every field.
It contradicts (6), proving the assertion.

In particular at m=6, b=x_i^3+y_i^3 has rank3, while (6) requires4.
The apparently unchanged U_l rank system therefore still fails the
tensor probe. Arbitrary additional own canonical columns are not
included in this square-zero statement.

## 5. Nonsquare-zero corrections have excessive self image

Assume characteristic two and m>=6. Keep a primary own component
whose U_i-end is

    xi=(epsilon+b)L+v,

where epsilon is a nonzero linear form in the off-i Y coefficient
variables, b belongs to rad B_i, L is a nonzero scalar high-period
linear form, and v is any scalar exterior two-form. In this range
the exterior generators square to zero, so v^2=0. If b^2=0, the
preceding tensor-probe argument applies. Suppose b^2!=0.

Set d=c0/2 and r_2=rank_B multiplication by b^2. Localize the period
ring at its fraction field and divide by L. Splitting the coefficient
algebra according to its free square-zero variable epsilon, the
operator has block matrix

    [[c,0],[1,c]], c=b+v/L.

Its kernel consists exactly of pairs (cy,y) with b^2 y=0, since
c^2=b^2. Keeping the other coefficient variables and the exterior
variables as independent tensor factors, its image on the unquotiented
U_i coefficient module therefore has V-pole coefficient

    d+r_2 2^(Q-1).                                  (7)

Passing to U_i/soc U_i loses at most one V-pole unit. Indeed the
induced image is im(xi)/(im(xi) intersect target socle); the removed
source socle already maps into that target subspace, and does not
cause a second loss. Thus every compatible primary own lift has
self-target image coefficient at least d+r_2 2^(Q-1)-1.

Even a socle correction added in the SAME own output has image rank
at most b_n, since it factors through the common map s_i^*. Subtracting
that possible loss gives a lower bound d+r_2 2^(Q-1)-2 for that one
output. Every other output can only increase the full column rank.
Own boundary corrections act zero at U_i. Off-colour repairs cannot
alter the retained own output. Hence the i-th adjacent defect has
coefficient at least

    2[d+r_2 2^(Q-1)-2]-(c0-1)=r_2 2^Q-3>1.         (8)

For ANY other row h!=i, the Ext input at U_i has series
V+C(1-z)V. Its entire column image has rank no larger than that
input. Consequently its adjacent defect has coefficient at most1.
The common-arrow identities are impossible.

These are coefficients at the real pole z=1. Finite period-module
matrices justify the generic-rank coefficients, and all inequalities
hold coefficientwise before taking limits z approaching1 from below.
No assertion about pointwise asymptotics across parity is required.

Thus the family (epsilon+b)L+v is excluded for EVERY b in rad B_i:
square-zero corrections fail the tensor probe, and the others already
overshoot the polarized self-target rank. This includes arbitrary
compatible lifts and the specified finite repairs. The proof does not
claim a classification of arbitrary own-colour operator tuples or
middles outside the present construction.

## Canonical implications

This strengthens boundedness-counterexample:103. Adding an arbitrary
distinguished-factor coefficient b to a free off-factor coefficient does
not repair the family (epsilon+b)L+v, with the stated finite additions.
Neither arbitrary own operator tuples nor other common quotients are
classified. No classical resolution, algebra computation, or data output
is claimed.
