Date: 2026-09-07T21:29:37+09:00
Agent: Codex
Status: proved/agent; the compatibility between different corners remains open

# Nested supports and transport between cyclic return corners

## 1. Setting and statements

Keep the categorical companion A0=kP over algebraically closed k,
in any characteristic, and its disjoint full cyclic return corners
from [the primitive-return theorem](2026-09-07-202807-primitive-returns-cyclic-corners-and-forest-reduction.md).
Fix one primitive character chi, and consider those corners with
c_x=chi. Write d=chi(g)>0. Within a corner S put
S^+={x in S:N_x>=3}. Only these vertices can be endpoints of a
whole Hom bimodule of dimension at least three which is cyclic
on both sides. We call such a bimodule bitransit, as before.

For an integer h>=3 and x in S^+, define

```text
O_h(x)={y outside S, in the other chi corners:
        A0(x,y) is bitransit and has dimension at least h},
I_h(x)={y outside S, in the other chi corners:
        A0(y,x) is bitransit and has dimension at least h}.
```

The sets O_h(x), as x varies in S^+, are linearly ordered by
inclusion. The same is true separately of the sets I_h(x).
In particular there is one vertex supporting every outgoing
bitransit Hom of length at least h which occurs anywhere on S,
and there is one vertex with the corresponding incoming property.
We do not assert that these two vertices can be chosen equal.

Now let A' be any positive filtered form with grading A0.
Normalize its internal cyclic-corner path bases, with local cycle
generators r_x. For a bitransit whole Hom of length l, its endpoint
transport is the uniquely determined truncated series

```text
f_xy r_y = psi_xy(r_x) f_xy,
psi_xy(t)=t+sum_(2<=j<l) lambda_(xy,j) t^j mod t^l.    (1)
```

This series is independent of the chosen whole Hom generator f_xy.
For each j>=2 its coefficient lambda_(xy,j), whenever l>=j+1,
depends only on the ordered pair of cyclic corners containing x,y.
Thus nonlinear transport descends to data between corners without
requiring a lossless fixed choice of one vertex in each corner.

This is not yet a global trivialization of these data. It does
not assert the compatibility around every sequence of corners
needed to choose one simultaneous generator change on each corner.

## 2. Changing one endpoint loses at most one layer

Let x,x' be distinct vertices in one cyclic corner, both with
N>=3. Its whole internal generators a:x->x' and b:x'->x satisfy

```text
a b=rho_x,       b a=rho_x',
rho_x a=a rho_x',       rho_x' b=b rho_x.             (2)
```

They have positive degrees u and d-u, where 0<u<d. Suppose
H=A0(x,y) is bitransit of length l>=3, with whole generator f,
where y is in another chi corner. Then b f is nonzero and both
its endpoint radical actions are nonzero: applying a to b f
gives rho_x f, and applying a to b rho_x f gives rho_x^2 f,
both nonzero. Also (b f)rho_y=rho_x'(b f).

The whole Hom H'=A0(x',y) is consequently bitransit. Indeed it
has a generating endpoint by endpoint uniseriality; the other
nonzero action has the same generator character and so acts by
the first power. Its length l' is at least l-1, because

```text
a rho_x'^(l-2) b f = rho_x^(l-1) f != 0.
```

The same argument in reverse bounds l by l'+1. For whole
generators f,f' the products have the form

```text
a f'=rho_x^p f,       b f=rho_x'^q f',
p,q>=0,              p+q=1.                          (3)
```

The sum identity follows by applying a b to f and comparing
the distinct nonzero powers in its ray chain. In particular,
when l=h and l'=h-1, the formulas are necessarily

```text
b f=f',              a f'=rho_x f.                   (4)
```

For the first map the image must have length at least h-1;
a positive power of f' would have smaller length. Changing a
target endpoint has the dual properties. We will use both facts
only for a starting bitransit Hom of length at least three.

## 3. A five-column ladder cannot occur in a finite-type poset

Consider the poset with two chains a_1<...<a_5 and b_1<...<b_5,
and additional comparisons a_i<b_j exactly when i<=j. Its
representations are morphisms U->V of representations of the
linearly oriented five-vertex path. Here is a direct infinite
family of bricks, avoiding a ladder classification.

Write [r,s] for the interval representation of that path with
k on positions r,...,s and identity maps between them. Take

```text
U=[2,5] direct-sum [3,4],
V=[1,4] direct-sum [2,3].
```

There are no Hom maps in either direction between the two
summands of U, nor between those of V. Their endomorphism rings
are therefore k direct-product k. Each of the four Hom spaces
from a summand of U to a summand of V is one-dimensional:
for oriented intervals Hom([r,s],[t,u]) is one-dimensional
exactly when t<=r<=u<=s. This formula follows at once by
propagating a scalar along the overlap and checking its endpoints.

Choose the maps which are one on their overlaps. For lambda in k*
let U->V have coefficient matrix

```text
[1  1     ]
[1  lambda].                                           (5)
```

An endomorphism of this morphism is a pair of diagonal matrices
on U and V. Since all four entries in (5) are nonzero, their
four scalars must agree. Thus its endomorphism ring is k.
Under isomorphism, the ratio of the products of the opposite
matrix entries is invariant, and is lambda. These are infinitely
many pairwise nonisomorphic bricks, of total dimension twelve.

The ladder is therefore representation-infinite. It cannot be
a full subposet of any of the finite-type faithful projective
incidence quotients in the elementary finite grading cover.
The cover and quotient construction is that of
[the endpoint-action restriction](2026-09-07-195534-unequal-endpoint-actions-land-in-the-socle.md),
Section 2. We also use its explicit seven-point obstruction,
Sections 4 and equations (6)–(7), without any classification.

## 4. No alternating high and low lengths between two corners

Suppose x,x' are in one chi corner S, and y,y' in a different
one T, with both diagonal Hom spaces bitransit of length at
least h>=3, and neither crossed space bitransit of length at
least h. Section 2 forces the exact length pattern

```text
                y        y'
x               h        h-1
x'              h-1      h.                           (6)
```

All four spaces are bitransit. In addition to a,b in (2),
write c:y->y', q:y'->y for the internal primitive factors,
of degrees v and d-v, where 0<v<d. Let f:x->y and f':x'->y'
be the diagonal whole generators. Formula (4) and its dual give

```text
a f'=f c,             b f=f' q,                       (7)
```

as the crossed whole generators. Put E=g(f), so g(f')=E+v-u.

In the faithful projective quotient at the grading-cover vertex
(x,0), the following ten vertices belong to the support:

```text
X_1=(x,0), X_2=(x',u), X_3=(x,d),
X_4=(x',u+d), X_5=(x,2d);

Y_1=(y,E), Y_2=(y',E+v), Y_3=(y,E+d),
Y_4=(y',E+v+d), Y_5=(y,E+2d).                          (8)
```

The X row is a chain by the internal maps a,b, and the Y row
is a chain by c,q. The internal length bounds give the X
support, and (6) gives the Y support. Equations (7) give the
comparisons X_i<Y_i. Therefore X_i<Y_j whenever i<=j.

For i>j there is no such comparison. The nearest missing ones
X_2->Y_1 and X_4->Y_3 would require a map of degree E-u,
below the whole generator b f of degree E+d-u. Likewise
X_3->Y_2 and X_5->Y_4 would require a degree d below the
whole generator f c. More distant comparisons require still
smaller degrees. These are whole Hom spaces, so those maps
do not exist.

There are no comparisons back from the Y row to the X row.
For each pair of its original vertices, retain those two high
vertices from S,T. The primitive-return theorem gives an oriented
forest with an ordinary loop at each vertex. The Hom in the
S-to-T direction is nonzero by (6), so a Hom in the reverse
direction would give oriented paths in both directions in that
forest, which is impossible.

Thus (8) is exactly the full ladder of Section 3, a contradiction.
All its displayed degrees are degrees of nonzero elements, hence
are at most the maximum degree D; the cover modulo m>2D adds
no comparisons by wraparound. This proves that (6) cannot occur.

Equivalently, for fixed S,T and h>=3, the bipartite relation
of bitransit Hom spaces of length at least h has no two disjoint
edges with both crossed edges missing. Any two of its edges
can consequently be joined by at most two changes of one
endpoint which stay in this same relation.

## 5. Outgoing supports are nested even across different target corners

Suppose O_h(x) and O_h(x') are not comparable. Choose
y in O_h(x) outside O_h(x') and z in O_h(x') outside O_h(x).
If y,z are in the same cyclic corner, Section 4 is a contradiction.
Suppose they lie in different corners T,U. Again Section 2 gives
the four lengths h,h-1,h-1,h. Write f:x->y and f':x'->z
for the length-h whole generators, and a,b as in (2). Then
b f and a f' are the whole crossed generators of length h-1.

First, A0(y,z)=A0(z,y)=0. To exclude a map y->z, retain the
three high roots x',y,z. Their ordinary arrows form an oriented
forest. The nonzero Hom maps x'->y, y->z would put y on
the unique oriented path from x' to z. But A0(x',z) is
bitransit of length h. The path normal form in
[the forest-corner theorem](2026-09-07-210501-endpoint-and-ray-normalization-in-forest-corners.md),
Section 3, makes its top generator the bare path. Its nonzero
(h-1)st endpoint power forces the corresponding prefix to y
to have length at least h, contrary to dim A0(x',y)=h-1.
The reverse map z->y is excluded in the same way, retaining
x,y,z instead and using the length-h Hom x->y.

Put E=g(f) and F=g(f'). In the faithful projective quotient
at (x,0), select the seven support vertices

```text
u_0=(x,0), u_1=(x',u), u_2=(x,d), u_3=(x',u+d),
v_0=(y,E), v_2=(y,E+d), v_1=(z,u+F).                  (9)
```

Their generating comparisons are exactly

```text
u_0<u_1<u_2<u_3,
u_0<v_0<v_2,
u_2<v_2,
u_1<v_1.                                             (10)
```

The internal maps give the u chain; f gives the y chain and
its displayed attachments, and f' gives u_1<v_1. There is
no u_1->v_0 or u_3->v_2, because their required degree is
d below that of the crossed whole generator b f. There is
no u_2->v_1 or u_3->v_1, since the whole generators a f'
and f' have larger degree. The other missing forward comparisons
follow in the same way. Reverse maps to S are excluded by the
two-root forest argument used in Section 4. Maps between y,z
were excluded above. Thus (10) is the full seven-point poset.

Its explicit infinite family of bricks in the endpoint-action
note is a contradiction. This proves the nesting of O_h(x).
Applying the same proof to the opposite algebra proves the
nesting of I_h(x). There are finitely many vertices in S^+,
so a largest set in each of these two chains contains their
respective union. This gives the two asserted maximal vertices.

## 6. Higher endpoint transport is independent of the chosen vertices

In A' use the normalized internal path bases, so (2) holds
literally with r in place of rho. Consider two bitransit Hom
spaces with a common target and respective source vertices x,x'
in S, of lengths l,l'>=j+1, with j>=2. Their whole generator
products a f',b f still have the leading exponents p,q in (3).
Thus one of the products is a unit times a whole generator.

Suppose a f'=u(r_x)f, with u a unit. The exact internal
commutation a r_x'=r_x a, together with (1), gives

```text
u(r_x) psi_xy(r_x) f
  = (a f') r_y
  = psi_x'y(r_x) u(r_x) f.                            (11)
```

Cancel the unit and use the cyclic annihilator of f. The two
series agree to the full length l in this case; existence of
the whole-generator product also implies l<=l'. In the other
case, b f is a unit times f' and the same argument gives
agreement to length l'<=l. In either case their coefficients
through degree j agree. The argument for changing one target
within T is dual. These identities are independent of changing
the whole Hom representatives, since such a change is an endpoint
unit and the endpoint rings are commutative.

Now take any two bitransit Hom spaces from S to T of length
at least j+1. Section 4 connects them by at most two changes
of one endpoint staying at length at least j+1. Repeated use
of (11) proves that their degree-j transport coefficients agree.
Write this coefficient as lambda_(ST,j).

More explicitly, if L_ST is the maximum length of a bitransit
Hom from S to T and L_ST>=3, one such longest Hom determines
a series psi_ST modulo t^L_ST. Every other bitransit Hom from
S to T agrees with its truncation to the shorter length. For
length two the series is already t modulo t^2; length one has
no nonzero radical action. No assertion about a one-sided Hom
is needed for this conclusion.

Changing the internal cyclic generators by the same leading-one
series h_S at every vertex of S preserves the internal normed
path basis, by the unit adjustment in the forest-corner theorem.
For a pair S,T the series change by substitution as

```text
psi'_ST = h_T composed with psi_ST composed with h_S^(-1),
```

at the relevant truncation. In particular a first-order change
r_v -> r_v+T b_S r_v^2 at all vertices v of S gives

```text
lambda_ST -> lambda_ST+b_T-b_S.                       (12)
```

Thus the remaining first-order endpoint problem has one coefficient
per ordered pair of relevant cyclic corners, with genuine common
corner changes. The same independence holds at every higher degree
where the corresponding Hom length can detect that coefficient.

## 7. Scope of the reduction

The selected-root normalization had left a possible loss of one
or two radical layers on changing roots. Sections 2–6 avoid
that loss for comparing transport: they use whole-generator
compositions and the two forbidden incidence posets. Transport
does not secretly depend on which original vertices of a pair
of cyclic corners exhibit it.

The outgoing and incoming support chains are separate conclusions.
Their maximal vertices need not have been proved to coincide,
and a fixed transversal is not asserted to detect every relevant
pair at its full length. We still need the compatibility among
different ordered pairs which would make all substitutions (12)
simultaneously zero, followed by the remaining general-product
normalization or middle-family nonvanishing argument.

All arguments use endpoint chains, the already reconstructed finite
grading cover, actual full corners and faithful projective quotients,
and explicit module families. The five-column ladder obstruction
was proved here; no classification of commutative ladders, ray
configurations, standard forms, or finite representation type was
imported. No computation or new literature dependency enters.

## Canonical implications

For each threshold at least three, outgoing bitransit supports on
a cyclic return corner are nested, and incoming supports are
separately nested. Higher endpoint transport is independent of the
chosen original vertices within each ordered pair of equal-primitive-
character corners. This reduces the remaining endpoint compatibility
to data between those corners, without claiming a simultaneous
trivialization or the full normed-basis construction. The goal remains
active.
