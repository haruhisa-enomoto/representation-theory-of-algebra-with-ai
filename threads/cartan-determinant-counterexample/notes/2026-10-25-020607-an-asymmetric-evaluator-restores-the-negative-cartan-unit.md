# An asymmetric evaluator with basic Cartan determinant minus one

Date: 2026-10-25T02:07:42+09:00
Agent: /root/geometric_orientation
Recorded by: /root
Coauthor construction: `/root` specified the asymmetric source and its
two opposite Schur defects. The strict socle-cut presentation and its
Z-map are supplied by `/root/field_reductions`. Status: `proved/agent`
over Q; not independently audited or owner-checked. The only computation
is exact arithmetic on the displayed five-by-five matrix.

The construction below gives an actual basic five-simple algebra of
dimension 19100266 and Cartan determinant -1. No finite-global-dimension
claim is made.

## 1. The two different source quotients

Use the repaired R with coefficient dimension d, augmentation idempotent
f, `s=dim fT`, terminal left actions `c=f,d=h`, and right actions `c=x,d=y`.
The supplied coefficient input has `z=fy!=0`, unique augmentation socle
`k zeta` in the g row, and `f zeta=h zeta=0`. Write

```text
A=J_f+kc+kd,       J_f=(fT,fT,fT),
D=A/(fT)_2,       dimvec D=(s,s,2),
T_z=P2/kz22(z),       V=P0+T_z+P2.
```

There is an actual quotient

```text
pi:V->D,
e0->f,       head(T_z)->c,       head(P2)->d.                (1)
```

Its kernel is denoted Kbar. The field agent's construction, recorded in
`2026-10-25-013222-one-coefficient-socle-cut-creates-exactly-one-new-path-carrier-map.md`,
gives `Kbar=L+S2^(s-1)`, where `L=ker(P0+P2_c+P2_d->A)`.
In particular Kbar lies in `rad_R V`, and

```text
dim Hom_R(Z,V)=4,       dim Hom_R(Z,Kbar)=3.                 (2)
```

Here `Z=(0,k,k;a'=1,c=d=0)`.

The first source uses a different quotient. Put

```text
Qa=(k,k,k; a=a'=1,c=d=0,Jc=0),
Ua=ker(P0->Qa),
U=V+P0=2P0+T_z+P2,
W=Qa^2.
```

Let `q:U->W` be the canonical covers from the two P0 summands, with
zero map on T_z and P2. Its actual kernel is

```text
K=Ua^2+T_z+P2.                                             (3)
```

Define the R-bimodule and its square-zero extension by

```text
M=Hom_k(D,K),       B=R semidirect M.
```

Precomposition on D and postcomposition on K give the two R actions
on M. The asymmetric evaluator is

```text
E=U(first)+V(second),       (u,v)theta=(theta pi(v),0).        (4)
```

All linear maps from D to K occur. Thus

```text
E M=K(first),
ann_M E=U(first)+Kbar(second),
E/E M=W(first)+V(second).                                  (5)
```

These are literal submodule and quotient statements. In particular the
second source is not substituted for the first in the operator problem.

## 2. All endomorphism blocks

For an endomorphism F of E, use blocks relative to `U+V`. Commutation
with all rank-one evaluation maps in (4) is equivalent to the existence
of one scalar lambda such that

```text
F11|K=lambda id_K,       pi F22=lambda pi,
F21|K=0,               pi F21=0.
```

The upper-right block is unrestricted. Consequently the complete and
unique description is

```text
F11=lambda id_U+alpha q,       alpha in Hom_R(W,U),
F12=b,                       b in Hom_R(V,U),
F21=gamma q,                 gamma in Hom_R(W,Kbar),
F22=lambda id_V+delta,       delta in Hom_R(V,Kbar).          (6)
```

Conversely every matrix (6) is B-linear. This is a universal k-linear
evaluation calculation, not an imported balanced-S intertwiner theorem.

## 3. The Hom counts in (6)

Write the old source-Hom matrix and multiplicity vector as

```text
C_R = [d+1, d,   d-1]
      [d+2, d+1, d  ]
      [d+4, d+3, d+1],       p=(1,0,2)^tr.                  (7)
```

Thus `P0+P2^2` has endomorphism dimension `p^tr C_R p=9d+11`.

Every Qa map to an old projective is the coefficient-row map with
parameter zeta, up to scalar. Indeed the source is annihilated by Jc,
its a and a' maps are identities, and c,d act zero. Thus its parameter
must be annihilated by x and y, giving precisely the augmentation socle.
For the cut target T_z, a parameter r at vertex zero lies in I and
satisfies `rx,ry in kz`. The source calculation gives
`r in kf+k zeta`; intersection with I leaves only `k zeta`. Therefore

```text
dim Hom_R(Qa,V)=3,       dim Hom_R(Qa,U)=4.                  (8)
```

All three maps Qa->V are killed by pi: on P0 coefficient vectors pi
is zero, and on the two terminal projective coordinates this follows
from `f zeta=h zeta=0`. Hence

```text
dim Hom_R(Qa,Kbar)=3,
dim Hom_R(W,U)=8,       dim Hom_R(W,Kbar)=6.                 (9)
```

The actual socle-cut Hom proof in
`2026-10-25-013222-the-socle-cut-evaluator-is-indecomposable-and-has-a-nonunit-cartan-determinant.md`
supplies

```text
dim End_R(V)=9d+7,
dim Hom_R(V,Kbar)=9d-s+4,
dim Hom_R(V,P0)=3d+8.                                     (10)
```

For clarity, the first count loses two target dimensions and two
independent source-line conditions from `End(P0+P2^2)`. The second
subtracts the rank `s+3` of maps induced on D: all s P0 maps, both
uncut terminal heads, and only the c head from the cut projective.
The final count is the ordinary `(P0+2P2)->P0` count minus the one
condition killing its z line. These are the exact same ordinary
modules and maps as in that source note.

Since `U=V+P0`, equations (9)--(10) give

```text
dim Hom_R(V,U)=12d+15,
dim End_B(E)
 =1+8+(12d+15)+6+(9d-s+4)
 =21d-s+34.                                                (11)
```

## 4. Split indecomposability

The scalar lambda in (6) is a surjective algebra homomorphism to k.
Its kernel acts on `top_R(U+V)` by strictly upper-triangular block
matrices. To see this, the maps `W->U` in (8)--(9) are coefficient-
socle valued and hence radical valued; all maps into Kbar are radical
valued because `Kbar subset rad_R V`. Only F12 can have a nonzero
map on ordinary tops.

The square of this ideal therefore sends E into `rad_R E`. Such
endomorphisms raise the ordinary radical filtration. Since R is
finite-dimensional, a sufficiently high power of the ideal is zero.
Thus End_B(E) is split local, with residue k, and E is indecomposable.

No assumption that `K subset rad U` was used: in fact the T_z and P2
summands of (3) are entire summands of U. Their presence does not
produce additional scalar operators because the full evaluation image
is all of K. The radical-valued assertion needed above concerns
`Hom(W,U)`, not K itself.

The ideal M acts nontrivially on E, so E is distinct from the inflated
P0,P1,P2,Z. Consequently `G=R+Z+E` is already basic with five summands.

## 5. Complete Cartan matrix

All Hom matrices below use sources as rows. For old projectives, (5)
gives

```text
u=Hom((P0,P1,P2),E)
 =2 C_R p+C_R e0-2e2-(s,s,2)^tr
 =(7d-s-1,7d-s+6,7d+12)^tr.                               (12)
```

For maps to an inflated target use `W+V`. The Qa row to the old
projectives is `(1,1,1)`. The V row is `p^tr C_R-(1,1,1)` by its
one killed socle line. Hence

```text
v=Hom(E,(P0,P1,P2))
 =p^tr C_R+(1,1,1)
 =(3d+10,3d+7,3d+2).                                      (13)
```

There is no map Qa->Z because a is onto in Qa and the target has
zero vertex zero. The two old P2 summands account for `Hom(V,Z)=2`.
In the other direction (2) and `Hom(Z,P0)=1` give

```text
dim Hom_B(E,Z)=2,
dim Hom_B(Z,E)=dim Hom(Z,U)+dim Hom(Z,Kbar)=5+3=8.           (14)
```

Thus in order `(P0,P1,P2,Z,E)` the full matrix is

```text
[ d+1   d     d-1     0      7d-s-1  ]
[ d+2   d+1   d       1      7d-s+6  ]
[ d+4   d+3   d+1     1      7d+12   ]
[ 1     1     1       1      8       ].                     (15)
[ 3d+10 3d+7  3d+2    2      21d-s+34]
```

Every entry includes all actual evaluator blocks, and Section 4 removes
the possibility of a hidden basicization correction.

## 6. Negative unit and exact dimension

The old R block has determinant -1. Its exact Schur complement in (15),
in order `(Z,E)`, is

```text
[0,  1]
[-1, 4].                                                   (16)
```

Therefore

```text
det C_G=-1,
dim End_B(G)=60d-3s+97.                                   (17)
```

At the prescribed encoded input `d=318351,s=297`, these become

```text
number of simples = 5,
dimension = 19100266,
Cartan determinant = -1,
dim End_B(E)=6685108.
```

The ordinary module E has dimension `21d+19`. The construction is an
ordinary finite-dimensional algebra, with the displayed module action;
the matrix does not substitute for that construction.

Equations (16)--(17) were also checked by exact symbolic arithmetic in
SymPy through `uv run python`, using only the displayed matrix (15).
This is not a module computation or an independent proof audit.
Finite global dimension remains a separate homological obligation.

## 7. Supplied checkpoint verdict

The subsequent constructing proof by `/root/graded_realization`,
`2026-10-25-020607-the-asymmetric-augmentation-quotient-retains-the-radical-return.md`
(SHA256 `f40dcda3df67e6466c5650252b1bb9dcc12fd910a441cf55b9ab8787d9b37eb8`),
constructs full approximations and an actual rad P0 return. It proves
that this particular five-simple negative-unit algebra has infinite
global dimension. That proof is used with provenance, not independently
audited here; the source and matrix above are unchanged.

Source provenance: frozen scratch SHA256 `76431f281ca0ec249ccc42d6b09c632b798a39183180261d6eecdc8a3fd453f4` before date, link, and record normalization.
