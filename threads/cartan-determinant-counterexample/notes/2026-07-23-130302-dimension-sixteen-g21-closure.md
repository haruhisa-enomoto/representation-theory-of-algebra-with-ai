# Dimension-sixteen graded `(2,1)` kernel closure

Date: 2026-07-23T13:03:02+09:00
Agent: codex
Status: proved/agent
Independent audits: `dim16_22_quadratic_classifier` and
`dim16_22_seed_deformations`.

## Outcome

Let `A` be a split basic finite-dimensional algebra over an arbitrary field
with Cartan matrix

```text
[[3,4],[4,5]]
```

and two arrows in each direction. If the dimensions of its
radical-graded quadratic kernels are

```text
(dim R0^gr,dim R1^gr)=(2,1),
```

then `A` has infinite global dimension.

This proof keeps the graded relation at the large vertex separate from an
actual quadratic zero-relation. Its possible quartic tail is retained until
it is removed by a unitriangular arrow change or included explicitly in a
syzygy calculation.

Together with claims 38--39, only two numerical cells remain for the
dimension-16 `(2,2)` arrow pair:

```text
G=(2,2), Aker=(2,0), tail rank=(0,2);
G=(2,2), Aker=(2,1), tail rank=(0,1).
```

Both have `J^5=0`. Their only possible inhomogeneity is a nonzero
large-corner quadratic-to-quartic tail.

Paths below are multiplied left to right, with arrows

```text
a,b:0->1,          c,d:1->0.
```

Syzygies are for right modules.

## Tail-aware reduction

The graded radical layers are forced to be

```text
G2=(2,3),       G3=(2,2),       G4=(0,1),       J^5=0.
```

Thus the two small-corner quadratic relations are actual zero-relations. The
one-dimensional large-corner initial quadratic kernel can tail only into the
unique large quartic class.

Impose the quadratic and cubic initial relations but no new quartic
relation, and call the resulting large quartic quotient `Q4^1`. If
`dim Q4^1>1`, subtracting the filtered quadratic lift leaves a nonzero pure
minimal quartic relation. Its relation-top vector in the second syzygy of
the large simple has cubic coefficients. Every outgoing arrow sends those
coefficients into the zero small quartic corner, so the vector is
radical-killed and splits a copy of the large simple. A finite-global-
dimension candidate must therefore satisfy

```text
dim Q4^1=1.                                                (1)
```

Changing arrow lifts by cubic classes changes the sole
quadratic-to-quartic tail through

```text
delta(alpha,beta)(sum c_ij y_i x_j)
  = sum c_ij(alpha(y_i)x_j+y_i beta(x_j))
```

modulo quartic consequences. If `delta` is nonzero, it is surjective onto
the one-dimensional tail space. The tail is then removable, all later tails
vanish because `J^5=0`, and Wilson's theorem excludes the resulting
path-length grading.

It remains to treat

```text
delta=0                                                   (2)
```

with a nonzero tail. If the generator of `R1^gr<=Y tensor X` had tensor rank
two, contraction would identify the two arrow spaces with the relevant dual
spaces. Equation (2) would then kill both multiplication maps into the
nonzero large quartic line, contrary to degree-one generation. Hence the
generator has rank one. Normalize

```text
R1^gr=<ca>.
```

Two full-factor tests remain valid despite the tail:

```text
R1^gr intersect (Y tensor L_X(R0))=0,
R1^gr intersect (R_Y(R0) tensor X)=0.                    (3)
```

For example, if a filtered lift `r+t4` lies in the first intersection, the
quadratic coefficients of its relation vector are killed by all outgoing
arrows through the exact small relations, while its cubic tail coefficients
land in the zero small quartic corner. The resulting minimal top vector is
radical-killed. The second statement is the opposite argument.

Conditions (1)--(3) force the field-independent quadratic normal form

```text
R0=<ac,bd>,             R1^gr=<ca>.                       (4)
```

To see this, put `P=R0^perp<=X^* tensor Y^*` and define

```text
K_col={f in P:f(X,c)=0},
K_row={f in P:f(a,Y)=0}.
```

The universal cubic duals are

```text
U0=(K_col tensor a^*) direct-sum (P tensor b^*),
U1=(c^* tensor K_row) direct-sum (d^* tensor P).
```

Condition (3) makes each `K` at most one-dimensional. If either were zero,
one final cubic plane would be forced into its distinguished two-dimensional
slice, leaving at least two independent large quartic functionals. If the
two one-dimensional `K`-spaces were equal, expressing both cubic planes as
a distinguished slice plus one graph vector gives a second common quartic
tensor by coefficient comparison. Both alternatives contradict (1).
Therefore the two lines are distinct and span `P`. Both vanish on `ac`, so
`ac in R0`. The other relation has nonzero `bd` coefficient; shearing
`b,d` by multiples of `a,c` and rescaling gives (4).

## Exact cubic classifier

Modulo (4), use cubic bases

```text
u=ada, v=adb, w=bcb                 at vertex 0,
U=cbc, V=dad, W=dbc                 at vertex 1.
```

There is one cubic relation in each corner:

```text
p0 u+p1 v+p2 w=0,
q0 U+q1 V+q2 W=0.                                    (5)
```

Before their prolongations, the large quartic space has basis

```text
Q1=cbcb, Q2=dada, Q3=dadb, Q4=dbcb.
```

The prolongation matrix is

```text
M4 =
[ p2  0   0   0  ]
[ 0   p0  p1  p2 ]
[ 0   q1  0   0  ]
[ q0  0   q1  q2 ].
```

Equation (2) makes the surviving quartic functional supported on
`Q3,Q4`. Writing it as `(0,0,beta,gamma)`, tightness is exactly

```text
rank M4=3,
beta p1+gamma p2=0,
beta q1+gamma q2=0,
(beta,gamma)!=(0,0).                                  (6)
```

Thus the matrix with rows `(p1,p2)` and `(q1,q2)` has rank one and is
nonzero. After independently scaling the two cubic relations, (6) has
exactly three support types:

```text
I.   p=(p0,h1,h2), q=(q0,h1,h2), h1*h2!=0;

II.  p=(p0,0,h2),  q=(q0,0,h2),
     p0*h2!=0;

III. p=(p0,h1,0),  q=(q0,h1,0),
     q0*h1!=0.                                           (7)
```

Solving the arrow-weight equations gives exactly the following
positive-weight cases:

```text
I:   p0=q0=0,       weights (a,b,c,d)=(3,1,3,1);
II:  q0=0,          weights (a,b,c,d)=(2,1,3,1);
III: p0=0,          weights (a,b,c,d)=(3,1,2,1).          (8)
```

Wilson excludes (8). It remains to close type I with at least one leading
coefficient nonzero, type II with `q0!=0`, and type III with `p0!=0`.

All scalar normalizations below use only division by declared nonzero
scalars. No roots are extracted. For instance, under

```text
a'=A a, b'=B b, c'=C c, d'=D d,
```

the all-nonzero type-I cubic coefficients are normalized by

```text
A=(p0/h1)B,           D=(h1^2/(h2 p0))C.
```

The still-free product `BC` normalizes the nonzero tail, while the remaining
ratio is retained as a parameter. Similar explicit choices normalize the
other support types, again using only products and divisions.

## Type I with both leading coefficients nonzero

Every such presentation has the form

```text
ac=bd=0,
ca=-dadb,
ada+adb+bcb=0,
k cbc+dad+dbc=0,             k!=0,
J^5=0.                                                     (9)
```

Put

```text
r=ada, s=adb, A=ca, B=cb, C=da, D=db, U=cbc, V=dad.
```

The right-projective bases are

```text
P0=<e0,a,b,ad,bc,r,s>,
P1=<e1,c,d,A,B,C,D,U,V>,
```

and the needed reductions are

```text
(bc)b=-r-s,            Dc=-kU-V,            Vb=-A.       (10)
```

For the cover

```text
P0^2 -> rad P1,         (x,y) |-> cx+dy,
```

its kernel has bases

```text
vertex 0:
z1=(ad,0), z2=(k bc,ad+bc);

vertex 1:
k1=(a,s), k2=(r,0), k3=(s,0), k4=(0,r).
```

The vectors

```text
m0=k z1+z2,            m1=k k2+k4
```

span a direct summand `M` of dimension vector `(1,1)`, with
`m0a=m1` and `m0b=-m1`. A stable complement is

```text
<z1> at vertex 0,       <k1,k2,k3> at vertex 1.
```

The cover `P0->M` has kernel

```text
N=(a+b)A,
```

the cyclic right ideal generated by `a+b`. The cover `P1->N` has kernel
`L_k` with

```text
(L_k)_0=<U,V>,         (L_k)_1=<A,H>,        H=B+C+D,

Hc=(1-k)U-V,           Hd=V,                 Vb=-A.       (11)
```

If `k=1`, then

```text
L_1=<U> direct-sum <V;A,H>,
```

so `S0` splits from `Omega(N)`. Independently, a minimal-cover calculation
for `Q_k=Omega^2(S0)` gives

```text
S1 | Omega(Q_k)=Omega^3(S0)                              (12)
```

for every `k!=0`. In the vertex-one kernel the radical-killed coordinate
space is

```text
<(r,0,0),(s,0,0),(0,r,0),(0,0,A)>,
```

and its intersection with the radical omits exactly `(0,r,0)`. Hence, for
`k=1`,

```text
S1 -> rad P1 -> M -> N -> S0 -> rad P0 -> Q_1 -> S1.     (13)
```

Now assume `k!=1`. The module `L_k` is cyclic with top generated by `H`.
Its next syzygy `L'_k` has

```text
(L'_k)_0=<U,V>,       (L'_k)_1=<A,C,G>,       G=B+D,

Cd=V,                 Gc=(1-k)U-V,            Vb=-A.
```

The cover `P1^2->L'_k`, `(x,y)|->Cx+Gy`, has kernel `K_k` with

```text
(K_k)_0:
(c,0),(U,0),(V,0),(0,d),(0,U),(0,V);

(K_k)_1:
(A,0),(B,0),(C,0),(D,B),(0,A),(0,C),(0,D).
```

Its top is represented by `(c,0),(0,d)` at vertex zero and
`(C,0),(D,B)` at vertex one. In the kernel of the corresponding minimal
cover, the radical-killed vertex-one coordinate space is

```text
<(r,0,0,0),(s,0,0,0),(0,r,0,0),
  (0,0,A,0),(0,0,0,A)>.
```

Its intersection with the radical is

```text
<(r,0,0,0),(s,0,0,0),(0,0,A,0),(0,0,0,A)>.
```

Thus `(0,r,0,0)` splits a copy of `S1`, giving the cycle

```text
S1 -> rad P1 -> M -> N -> L_k -> L'_k -> K_k -> S1.      (14)
```

Every projective basis, kernel basis, complement, and the two top-socle
intersections in (12)--(14) were independently recomputed.

## Type I with exactly one leading coefficient

The two cases are opposite, so take `p0=0,q0!=0` and normalize to

```text
ac=bd=0,
ca=-dadb,
adb+bcb=0,
cbc+dad+dbc=0.                                           (15)
```

In `Omega^2(S1)` put

```text
z1=(ad,0),       z2=(bc,ad+bc),
m0=z1+z2,        m1=(r,r).
```

Then `m0a=m1` and `m0b=0`. These vectors span a direct summand
`M` of dimension `(1,1)`. The kernel `N` of `P0->M` has

```text
N0=<ad,bc>,       N1=<b,r,s>.
```

Inside it,

```text
M'_0=<ad+bc>,     M'_1=<r>
```

is isomorphic to `M`. The spaces `<bc>` at vertex zero and `<b,s>` at
vertex one form a stable complement. Therefore

```text
M | Omega(M),
```

a one-cycle. The other one-leading-coefficient case follows by opposition.

## Types II and III

Every residual type-II presentation normalizes to

```text
ac=bd=0,
ca=-dadb,
ada+bcb=0,
k cbc+dbc=0,              k!=0.                          (16)
```

Let `Q=Omega^2(S0)` be the kernel of
`P1^2->rad P0`, `(x,y)|->ax+by`. Put

```text
Q0:
r1=(c,0), r2=(U,0), r3=(V,0),
r4=(0,d), r5=(0,U), r6=(0,V);

Q1:
s1=(A,0), s2=(B,0), s3=(C,B),
s4=(0,A), s5=(0,C), s6=(0,D).
```

With `t=s3+k^(-1)s6`, the submodule

```text
E0=<r1,r2,r3>,       E1=<s1,s2,t>
```

has only the following nonzero actions:

```text
r1a=s1, r1b=s2, r3b=-s1, s2c=r2, td=r3.                  (17)
```

It is a direct summand of `Q`; the complementary vertex spaces are
`<r4,r5,r6>` and `<s4,s5,s6>`.

Cover `E` by `P0 direct-sum P1`, sending `e0` to `r1` and `e1` to
`t`. Its kernel has bases

```text
vertex 0:
u1=(ad,0), u2=(0,c), u3=(0,U), u4=(0,V);

vertex 1:
v1=(r,0), v2=(s,0), v3=(0,A),
v4=(0,B), v5=(0,C), v6=(a,D).
```

The submodule

```text
E'_0=<u2,u3,u4>,       E'_1=<v3,v4,v5>
```

has the same action table (17), hence is isomorphic to `E`. A stable
complement is

```text
W0=<u1>,        W1=<v1,v2,v6+k v4>.
```

Thus `E | Omega(E)`. Type III is the opposite of type II under

```text
a'=c^op, b'=d^op, c'=a^op, d'=b^op.
```

This exhausts (7) over every field.

## Conclusion

Every cubic support is either positively graded or has an explicit
syzygy-summand cycle. Hence no finite-global-dimension algebra occurs in the
graded `(2,1)` quadratic-kernel profile.

Targeted QPA computations over `GF(2)`, `GF(3)`, `GF(4)`, `GF(5)`, and
`GF(7)` corroborated the displayed decompositions and parameter split. They
are not premises of the arbitrary-field proof.

## Canonical implications

- Exclude the full graded-kernel `(2,1)` profile for the dimension-16
  `(2,2)` arrow pair.
- Reduce that arrow pair to the two graded `(2,2)` cells with actual kernels
  `(2,0)` and `(2,1)`.
- Keep the remaining tail map explicit: it has rank two or one into the
  two-dimensional large quartic corner.
