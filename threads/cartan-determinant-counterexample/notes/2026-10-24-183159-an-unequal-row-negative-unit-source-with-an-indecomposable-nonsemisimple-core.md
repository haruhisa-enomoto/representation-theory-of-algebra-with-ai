# An unequal-row negative-unit source with an indecomposable nonsemisimple core

Date: 2026-10-24T18:31:59+09:00
Agent: /root/field_reductions
Status: `proved/agent`, over Q; no independent audit or owner check.
No computation, module census, or parameter search is used.

The parent asked for an actual realization beyond the equal-row core
obstruction. The following coordinate construction realizes the first
nonsemisimple negative-unit condition. It is a source construction,
not a finite-global-dimension assertion. The parent and
`/root/graded_realization` are separately constructing a general
returned-kernel theorem; no further resolution search is undertaken
for this source.

## 1. Coordinate construction

Let T=Q<x,y>/(x^2,y^2,xy+yx), z=xy. In the six-dimensional
coordinate space choose a basis

```text
e1,e2,e3,f1,f2,f3.
```

Let J be the nilpotent Jordan operator on E=span{e1,e2,e3}
given by Je1=0, Je2=e1, Je3=e2. All vectors below belong to
the free right-T module T^6, with coordinate notation such as
e_j x. Put

```text
a_j=e_j z,
u_j=e_j x+(J e_j)y,
p_j=f_j x+e_j y,
q_j=f_j y,                       j=1,2,3,

A=span{a_j},
B=A direct_sum span{u_j,p_j,q_j}.
```

The nine degree-one vectors are independent: projection to
the f-coordinate x and y terms first kills the p and q
coefficients, and the remaining e-coordinate x terms kill
the u coefficients. They are also independent of A.
Thus dim A=3 and dim B=12.

Right multiplication gives

```text
u_j x=-(J e_j)z,       u_j y=e_j z,
p_j x=-e_j z,         p_j y=f_j z,
q_j x=-f_j z,         q_j y=0.
```

Consequently

```text
C=B+Bx+By
 =span{u_j,p_j,q_j,e_j z,f_j z},
dim C=15.
```

Define the actual R-submodule K<=J1^6<=P1^6 by its rows

```text
K e0=A,       K e1=B,       K e2=C.
```

The arrows a,a' are the displayed inclusions, b is zero,
and c,d_a are the right multiplications just listed. The
coefficient ideal of R acts by zero. This specifies every
module action and proves that K is an actual submodule,
with dimension vector (3,12,15) and total dimension 30.

An explicit projective presentation of the quotient source
D0=P1^6/K is obtained from

```text
P0^3 direct_sum P1^9 -> P1^6 -> D0 -> 0.
```

The three P0 generators map to a_j at vertex 0, and the
nine P1 generators map to u_j,p_j,q_j at vertex 1, using
the corresponding coefficient vectors in J1^6. Their
right-R spans are precisely A,B,C above. Since dim P1=16,
the actual quotient D0 has dimension 96-30=66.

## 2. Its coefficient core is exact

The unequal-row core is

```text
N={v in B : vI<=A},       I=rad T.
```

It is exactly

```text
N=A direct_sum span{u1,u2,u3}.                      (1)
```

Indeed, in an arbitrary vector of B, its product with y
has f-component equal to the p coefficients. Membership
in A therefore forces those coefficients to vanish.
Its product with x then has f-component equal to minus
the q coefficients, so those also vanish. Conversely
every u and every vector of A has both products in A.

Thus N has dimension 6 and has zero augmentation rank.
Its socle is exactly A: the product with y identifies the
u-space with A. In particular

```text
h=6,       s=3,       a=0,       n-s=3,
NI=A,      delta=dim B-dim A=9.                    (2)
```

This meets the exact negative-unit requirement from
[`2026-10-24-180650-unequal-first-row-support-and-the-exact-source-hom-space.md`](2026-10-24-180650-unequal-first-row-support-and-the-exact-source-hom-space.md):

```text
delta=a+s+7r-1,       n-s=3r,       r=1.
```

The actual source Hom dimensions supplied by that theorem
are (3,6,6,6,6), and Hom_R(Z,K) has dimension 3. The
corresponding Cartan functional is therefore

```text
Phi=7h-21a-4s-3delta=42-12-27=3,
det C(Gamma)=2-Phi=-1.
```

This determinant is the supplied compiler's determinant
for the specified ordinary source V0=P1^6, D0=P1^6/K,
with the same five coefficient modules and image Z. It
is not a matrix prescription independent of the module.

## 3. The nonsemisimple core is coupled

The core in (1) is an indecomposable right-T module.
Relative to its u-space and socle A, right y is the
identity from the former to the latter, and right x is
-J. An endomorphism therefore has the same diagonal
matrix P on both spaces, with PJ=JP, together with an
arbitrary map from the u-space into A. The latter maps
form a square-zero ideal. The quotient endomorphism
ring is the centralizer of the single Jordan block,

```text
Q[J] ~= Q[t]/(t^3),
```

which is local. Hence End_T(N) is local and N is
indecomposable. Its extension of three simple top
vectors by its three-dimensional socle is nonsplit,
as witnessed already by the invertible right-y map.

The six additional unstable directions are genuinely
outside A+N. Their independent f-coordinate products
are exactly what forces them out of N. In the support
notation A_N=A intersection N, they give

```text
dim A_N-dim NI=0,
dim B/(A+N)=6=dim NI+3.
```

Thus the required deficit is realized by actual unstable
directions, rather than by adjoining unrelated semisimple
vectors to a stable B=N.

## 4. The previous direct summands are absent

K has no S2 direct summand: all of C is generated from
B by a',c,d_a, so Hom_R(K,S2)=0.

Let A012 be the three-vertex identity chain, with a,a'
the identity and c,d_a zero. Every map K->A012 kills
Bx+By in its last component. This includes A, because
u_j y=e_j z. Compatibility with a,a' therefore forces
its vertex-0 map to be zero. No identity-chain section
can have a retraction, so A012 is not a direct summand.

Likewise every Z->K has its vertex-1 image in soc N=A.
Every map K->Z kills A in its last and then its middle
component, again because A<=Bx+By. Thus Z cannot split
from K.

Finally J1 cannot embed in K. Its first arrow is an
identity on T, whereas the first two rows of K force
the image of its vertex-1 map into A, which is killed
by x,y. The right-T map therefore kills I and is not
injective. This also excludes the old W containing
J1 as a direct summand of K.

These statements remove the previously visible direct
identity-chain/J1/simple mechanisms. They do not
exclude a new relative-kernel return for the whole
nonsemisimple core. That separate mechanism is the
next structural theorem, not a resolution calculation
claimed in this note.
