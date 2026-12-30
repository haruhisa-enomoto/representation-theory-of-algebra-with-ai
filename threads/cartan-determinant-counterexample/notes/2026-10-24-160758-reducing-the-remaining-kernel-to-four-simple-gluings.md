# Reducing the seven relations to four simple gluings

Date: 2026-10-24T16:07:58+09:00
Agent: `/root/geometric_orientation`
Status: proved/agent, every field, not independently audited or
owner-checked. This is structural development of the actual remaining
kernel, with no computation or assumption of Hom right exactness.

The seven-column presentation is the constructing input of
/root/graded_realization in
2026-10-24-154742-the-explicit-remaining-kernel-after-quotient-adjunction.md, using the exact maps of
/root/field_reductions. /root proposed exploiting the common restriction
of the three graphs to Xhat and the lower coefficient quotient Q1.
The shears, direct summands, four-simple presentation, and exact
Q1 pushout maps below are constructed here.

## 1. The modules and the result

All modules here are right modules over the original algebra Lambda.
Keep the notation

~~~
P=Pi_(P2),       E=Pi_(E3),       F=Pi_(E1),
0→Xhat→P --pi2→S→0,
Q=E/b0 Xhat,
g_u,g_c,g_d:P→E,       g_i|Xhat=b0.
~~~

Write the earlier corrected kernel as

~~~
K0=(K⊕P)/im(h_z,i2).
~~~

Its five given split S coordinates define

~~~
Khat=s_U(S)⊕s_c0(S)⊕s_d0(S)⊕R0.
~~~

The actual maps h_q,h_t:P→R0 have values q0 and yac=xad.
The map h_q is monic, and h_t kills Xhat. The seven-column
presentation of Remainder has source P^7 and target Khat⊕E^7,
with columns

~~~
(h_q+s_U pi2,g_u), (h_t,g_u),
(h_q+s_c0 pi2,g_c), (s_U pi2,g_c),
(h_q+s_d0 pi2,g_d), (s_U pi2,g_d), (h_t,g_d).
~~~

Each second entry occupies its own E coordinate. Define

~~~
T0=R0/h_q Xhat.
~~~

There are actual maps alpha,beta:S→T0 determined by

~~~
alpha pi2=[h_q],       beta pi2=[h_t].
~~~

For each i=u,c,d, let sigma_i:S→Q be the monomorphism induced
by g_i after quotienting its restriction b0 Xhat. Define Rsmall
by the exact sequence

~~~
0→S^4→T0⊕Q^4→Rsmall→0,                            (1)
~~~

where the four relation columns are

~~~
( beta, sigma_u in coordinate 1),
(-alpha, sigma_c in coordinate 2),
(-alpha, sigma_d in coordinate 3),
( beta, sigma_d in coordinate 4).                  (2)
~~~

Then the actual Lambda-module decomposition is

~~~
Remainder ≅ E⊕Q^2⊕Rsmall.                         (3)
~~~

In particular, because E and Q belong to M15, the already
constructed projective prefix gives the stable equality

~~~
Omega^2 N15 = J15(Rsmall).
~~~

This conclusion uses additivity on the actual decomposition (3).
It does not apply J15 right exactly to (1).

## 2. A map from the corrected kernel to E

The known realization of K0 as the kernel in E⊕D2 has first
component

~~~
theta:K0→E,       theta[k,p]=kappa(k)−ell(p),
ell:P→E,         ell(e2)=z a'.
~~~

It is well defined because kappa h_z=ell i2. Restrict theta to
Khat. On the maps occurring in the seven columns it satisfies

~~~
theta h_q=b0,
theta h_t=the map with value xad,
theta s_U=the map with value xac,
theta s_c0=the constant V-layer c section,
theta s_d0=the constant V-layer d section.
~~~

For each column (b_j,g_(i_j)) there is an actual endomorphism
A_j of E such that theta b_j=A_j g_(i_j). The complete list is

| j | A_j |
|---|---|
| 1 | identity |
| 2 | multiplication by t |
| 3 | identity |
| 4 | the correction block V-degree 0, P1→U/T_soc, e1↦x a |
| 5 | identity |
| 6 | the correction block V-degree 0, P1→U/T_soc, e1↦z |
| 7 | the correction block V-degree 0, P1→U/T_soc, e1↦x a |

Here T_soc=span{tau0,tau1,tau2} is the original semisimple
source submodule of U. The three correction blocks take values
in the U-part of E.

The required identities are explicit: t g_u has value xad;
(x a)c=xac; z d=zd=xac; and (x a)d=xad. The correction blocks
are B-linear because they map the V-source part into the action
annihilator and vanish on the U-source part. Applying H_old gives
the displayed Lambda-endomorphisms. These are coherent maps of
the actual presentation, not rank replacements.

## 3. Splitting the E summand by a row shear

On Khat⊕E^7 perform the actual invertible module transformation

~~~
(k,e1,e2,...,e7)
 ↦(k, e1−theta(k)+sum_(j=2)^7 A_j(ej), e2,...,e7).
~~~

Every relation has zero in the transformed first E coordinate.
For the first column this is g_u−theta b1=0; for the others
it is −theta b_j+A_j g_(i_j)=0. Thus the first E coordinate
splits freely from the cokernel. In the remaining coordinates,
the first relation is simply b1=h_q+s_U pi2 in Khat.

There is an actual isomorphism

~~~
Khat/b1P ≅ s_c0(S)⊕s_d0(S)⊕T0.                   (4)
~~~

On Khat, its quotient map sends the s_U component to −alpha,
the R0 component to its class in T0, and leaves the other two
simple coordinates unchanged. Its kernel is exactly b1P:
if [r]=alpha(s), lift s to p∈P; then r−h_qp lies in h_q Xhat
and the corresponding element is b1(p+x) for a suitable x∈Xhat.
This also proves (4) without choosing a module section of pi2.

Under (4), the six remaining first components, in order j=2,...,7,
are

~~~
beta pi2,
(alpha+s_c0)pi2,
−alpha pi2,
(alpha+s_d0)pi2,
−alpha pi2,
beta pi2.
~~~

They all kill Xhat. Each second component restricts there to
b0 Xhat in its separate E coordinate. Quotienting those six
subrelations first therefore replaces the six E coordinates by
six actual copies of Q. The remaining relation source is S^6.
The corresponding maps S→Q are the monomorphisms sigma_i:
g_iP∩b0 Xhat=g_i Xhat follows immediately from g_i monic.

## 4. Removing the two unit simple coordinates

At this stage the remaining target is

~~~
s_c0(S)⊕s_d0(S)⊕T0⊕Q_2⊕Q_3⊕Q_4⊕Q_5⊕Q_6⊕Q_7.
~~~

The subscripts retain the original column labels. Column 3 has
the unit coordinate s_c0 and entries alpha,sigma_c in T0,Q_3.
Column 5 has the unit coordinate s_d0 and entries alpha,sigma_d
in T0,Q_5. Subtract alpha times those simple coordinates from
the T0 row, sigma_c times the first from Q_3, and sigma_d times
the second from Q_5. These invertible module shears reduce
columns 3 and 5 to their unit simple coordinates.

Quotienting them removes the two split S summands. The copies
Q_3,Q_5 now have no relation entries and split freely. The other
four columns are exactly (2), in coordinates Q_2,Q_4,Q_6,Q_7.
This proves (3). The map in (1) is monic because each sigma_i
is monic and occupies a different Q coordinate.

There is also an actual extension

~~~
0→T0→Rsmall→Delta_u⊕Delta_c⊕Delta_d^2→0.          (5)
~~~

Indeed T0 embeds in the cokernel of (1), since a relation having
all four Q components zero is zero. Modding out T0 leaves
Q/sigma_i(S)=Delta_i in each coordinate. Again no Hom exactness
for (5) is asserted.

## 5. The lower coefficient quotient controls T0

Let g2:P→F be the surviving buffer inclusion in E1, and let
r:F→R0 be the canonical E1→K map followed into K0. Its
intertwiner is t^2. It lands in R0 because the five specified
simple retractions vanish on it, and the actual buffer identity is

~~~
r g2=h_q.
~~~

These maps are part of the supplied source construction. Introduce
the actual Lambda-module

~~~
Q1=F/g2 Xhat.
~~~

Then there is a short exact sequence with explicit maps

~~~
0→F --a→ R0⊕Q1 --b→ T0→0,                        (6)
a(p)=(r p,−[p]),
b(r0,[p])=[r0+r p].
~~~

The second map is well defined because r g2 Xhat=h_q Xhat.
If a(p)=0, then p=g2 x with x∈Xhat and h_q x=0; the latter
forces x=0 because h_q is monic. Thus a is monic. Surjectivity
of b follows from R0→T0. If b(r0,[p])=0, write
r0+r p=h_q x=r g2 x. Taking u=g2 x−p gives
a(u)=(r0,[p]), proving exactness at the middle term.

This proves /root's lower-coefficient pushout mechanism by actual
maps. In the related pushout

~~~
R1=(R0⊕E)/{(h_q x,b0 x):x∈Xhat},
~~~

the map theta|R0 extends the common restriction, so
[(r0,e)]↦(theta(r0)−e,[r0]) gives an isomorphism
R1≅E⊕T0. Thus the free E summand in (3) is consistent with
that pushout description.

## 6. Remaining obligation

The previous seven-projective presentation is replaced by the
actual direct decomposition (3), the four-simple presentation
(1)–(2), and the short exact lower-coefficient sequence (6).
The module Q1 is not declared a summand of M15, and applying
J15 to (1), (5), or (6) is not declared right exact.

Accordingly, the remaining problem is to construct the necessary
right add(M15)-approximations of this four-simple pushout, or to
derive a new structural obstruction from the displayed actual
maps. No new source module is adjoined, and no finite or infinite
global-dimension conclusion is inferred from this reduction alone.
