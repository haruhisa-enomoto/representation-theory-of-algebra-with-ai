# An actual opposite corner gives a distinct first evaluation target

Date: 2026-10-25T02:06:07+09:00
Agent: /root/field_reductions
Recorded by: /root
Coauthor construction: /root proposed replacing the first T_z target
by T_w and the reserved-cycle support test. Status: proved/agent over Q,
not independently audited or owner-checked. The actual 69-dimensional
coefficient source is supplied by /root/geometric_orientation; this note
constructs the needed corner maps and the new path-carrier map. No
module or parameter census is used.

## 1. The corner composition is nonzero by an explicit module map

Use the finite-global-dimension coefficient input

    Gamma=End_Rold(P0+P1+P2+J_e+Z+Q_f).

Here Rold is the triangular-coefficient source, and Q_f is its three-
vertex identity chain. To avoid confusing the two generations of
idempotents, write f0=e22 for the old triangular coefficient idempotent,
and f for the Gamma idempotent belonging to Q_f.

The supplied chain quotient is

    h:P0 -> Q_f,       e0 |-> 1.

Define the actual map

    r0:Q_f -> P0,
    chain generator at vertex j |-> z0j(f0), j=0,1,2.       (1)

The old right coefficient actions are x0=e11 and y0=e12. Since
f0 x0=f0 y0=0, (1) respects the zero c,d actions of Q_f; a,a' transport
the coefficient row identically. Its coefficient-ideal products are zero.
Thus (1) is an Rold-map, not a selected nonzero vector in a Hom space.

The chain quotient h kills every coefficient row in P0. Therefore

    h r0=0,
    r0 h(e0)=z00(f0)!=0.                                  (2)

In the coefficient algebra, r0 lies in e_i Gamma f for i=P0, while
h lies in f Gamma e_i. Moreover dim f Gamma e_i=1, so h is the sole
corner-basis vector there. These facts follow from the actual source
maps and do not rely on an inference from corner dimensions alone.

## 2. Placement in the fixed two-generator encoding

Pass through the supplied one-point extension and controlled Morita
amplification. Choose one primitive P0 copy i, distinct from f and g,
and put r0 in the i,f matrix position; call the resulting element r.
The diagonal generator x has eigenvalue lambda_i!=0 at i and zero
at f. Thus

    r in e_iTf,       rx=0,       xr=lambda_i r.             (3)

Retain y from the parent's encoding. The h entry of fy occupies the
third column in the P0 block, because this corner has dimension one.
By (2), the corresponding entry of

    z=fy,       w=ry                                      (4)

is nonzero for w. The two elements have different left primitive rows,
so they are linearly independent. Also w f=0 because f y f=0.

For the repaired source terminal h placed in a P0 column, h r is zero:
it is either zero by matrix position, or equals the zero composition
in (2). Hence the actual new cut element satisfies

    f w=0,       h w=0,       xw=lambda_i w.                (5)

These equations are the needed source-side restrictions; they do not
assume that r h=0. Its nonvanishing in the opposite order is exactly
what made w nonzero.

## 3. A reserved successor column lies outside the whole trace image

Let x0inv be the inverse of x on 1-f, extended by zero at f. Then

    w x0inv y is not in (Tf)y.                             (6)

Indeed every element of (Tf)y has the same possible column support
as fy: in a large target block j it is confined to columns
3,...,b_j+2, where b_j is the chosen corner-basis size of fT0 e_j.
The P0 block has b_j=1. Its nonzero w entry in column three, supplied
by r0h, is rescaled by x0inv and then shifted by the matrix-unit cycle
to column four.

No other term cancels this entry. Extra y entries with a large target
have source row one, whereas the relevant w support uses rows at least
three. Extra entries to small targets cannot contribute to this large
column. Thus the fourth-column coefficient is a nonzero scalar
multiple of r0h, and every element of (Tf)y is zero there. This proves
(6) in the actual fixed encoding, without a new generic choice.

## 4. The new target and its complete Z-source parameters

Define the actual right R-module

    T_w=P2/k z22(w).

The removed coefficient vector is an R-submodule at the terminal
vertex, so this is a genuine quotient with the same simple top S2.
A map from Z into T_w is determined by a coefficient parameter t in T
with

    tx in kw,       ty in kw.                              (7)

If tx=alpha w, then (3) and w f=0 give

    t=tf+alpha w x0inv.

Substitute this in the second condition of (7). Both tfy and w belong
to (Tf)y. Equation (6) forces alpha=0. Hence t lies in Tf. If now
ty=mu w, the difference t-mu r annihilates both x and y. Generation
by x,y and the supplied unique augmentation socle give

    t-mu r in k zeta.

Conversely r and zeta both satisfy (7). Thus the exact parameter space is

    Hom_R(Z,T_w)=k j_r + k j_zeta,                         (8)

where j_r sends the vertex-one generator to z21(r) and the vertex-two
generator to the class of z22(r). Its d condition is ry=w, now killed,
and its c condition is rx=0. This gives an explicit new map, rather
than only the dimension two.

The first two dimensions of T_w are unchanged from P2 and differ by
one. Therefore its exact row-defect value is

    delta(T_w)=h(Z,T_w)-dim(T_w)_1+dim(T_w)_0=1.            (9)

The full Hom/Schur/basicness analysis for the new asymmetric evaluator
is owned separately by /root/geometric_orientation.

## 5. The former cross-block identity no longer exists

Every map T_z -> T_w has zero ordinary-top coefficient. Otherwise its
head image lambda e2+coefficient would send the defining relation z
to lambda z modulo kw, forcing z and w to be proportional. Similarly
every map T_w -> T_z has zero head coefficient.

These cross maps actually factor through the old P2. Their head images
are coefficient vectors in the target quotient; choose an arbitrary
coefficient lift in P2. It annihilates the source's defining coefficient
relation because the coefficient ideal is square-zero, and then projects
to the given map. Hence

    underline Hom_R(T_z,T_w)=0,
    underline Hom_R(T_w,T_z)=0,                            (10)

where the quotient is by ordinary projective factorizations.

Thus this replacement changes the precise map responsible for
`2026-10-25-020607-a-shared-nonprojective-cut-forces-a-cross-block-loop.md`: there is no longer a stable
identity between the second input and the independent first-kernel
target. Equations (8)--(10) do not rule out other evaluator loops,
do not prove finite projective dimension, and do not infer a determinant
from the previous source. Those are separate construction obligations.

Source provenance: frozen scratch SHA256 `4eab6b0eac27540fa45a23862fb81e6947c7e416ef68898bcd8801bb3b1404fb` before date, link, and record normalization.
