# The socle-cut evaluator: actual Hom blocks and basic Cartan determinant

Date: 2026-10-25T01:32:22+09:00
Agent: /root/geometric_orientation
Recorded by: /root
Source construction and the extra Z-map: `/root/field_reductions`, with
the encoding-specific two-dimensional parameter calculation supplied by
`/root`. The agents jointly derived several of the border formulas below;
the full operator ideal and basicization argument are constructed here.
Status: `proved/agent` over Q; not independently audited or owner-checked.
Only the final symbolic matrix arithmetic uses a computer; no algebra or
module operations are computed.

This quotient changes the underlying ordinary source to a nonprojective
module, so the projective-buffer row-dependence theorem does not apply.
The change is detected in the Cartan matrix. Its determinant is nevertheless
a negative nonunit, not the desired negative unit.

The strict source is frozen in
`2026-10-25-013222-the-attached-domain-has-a-strict-lift-and-two-singular-regular-evaluators.md`
(SHA256 `a1d3ad867b3d277a701543dc271eb5527df8c85bf7a0089bd5e23c584f07ee9f`).
The actual quotient, annihilator and extra Z-map are frozen in
`2026-10-25-013222-one-coefficient-socle-cut-creates-exactly-one-new-path-carrier-map.md`
(SHA256 `a03b538434e6faf2670b078f01b2fcc4d1f3ec560a9ff21bdd9cbf9dc676b837`).

## 1. Literal source and action

Retain the repaired R, attached A, and its strict S-linear cover from
`2026-10-25-013222-a-detecting-projective-buffer-retains-the-basic-cartan-row-dependence.md`, Sections 1--2 before the
buffer is added. Write

```text
d=dim T,       s=dim fT,       z=fy != 0,
Q=P0+P2_c+P2_d,       q:Q->A,
L=ker q,       F=(fT)_2 subset A,
D=A/F,       dimvec D=(s,s,2).
```

The radical element phi of `S=End_R(A)` sends `c->z,d->0` and kills the
coefficient rows. Its strict lift sends the c-projective head to its
coefficient vector `w(z)=z22(z)` and kills the other projective heads.
The element phi spans a two-sided ideal because the radical of S has
square zero. Tensor with the actual right coefficient module `S/k phi`:

```text
V=Q_C=Q/k w(z),       A_C=A/kz_2.                            (1)
```

The line `kw(z)` has zero intersection with L, since q maps it
isomorphically onto `kz_2`. Thus L embeds unchanged in V, and

```text
0->L->V->A_C->0.
```

The coefficient section `w:fT->P2_c subset Q` is R-linear on the
vertex-two semisimple row. Consequently

```text
Kbar=ker(V->D)=L + w(F/kz_2)
                 ≅ L + S2^(s-1)                            (2)
```

as ordinary R-modules. This does not assert that the last summands split
from V itself.

The original strict kernel is annihilated by rad S. Hence its actual
evaluation bimodule is

```text
M=Hom_S(A,L)=Hom_k(D,L).
```

Let `pi:V->D` and `pi_A:V->A_C` be the displayed quotients. Define

```text
B=R semidirect M,
E=V(first)+V(second),       (v,w)theta=(theta pi(w),0).       (3)
```

All k-linear maps from D to L are present. They span L and separate the
vectors of D. Therefore

```text
E M=L(first),
ann_M E=V(first)+Kbar(second),
E/E M=A_C(first)+V(second).                                 (4)
```

The source generator is `G=R+Z+E`, with all old modules inflated.

## 2. The complete four-block operator description

Write an R-linear endomorphism of E as a two-by-two matrix F. Commuting
with every action in (3) gives

```text
F21|L=0,       pi F21=0,
F11 theta = theta (pi F22)       for every theta:D->L.
```

The last identity, tested on rank-one linear maps, says precisely that
there is one scalar lambda such that

```text
F11|L=lambda id_L,       pi F22=lambda pi.
```

There is no restriction on F12. Thus every endomorphism has a unique
description

```text
F11=lambda id_V + alpha pi_A,       alpha in Hom_R(A_C,V),
F12=b,                             b in Hom_R(V,V),
F21=gamma pi_A,                     gamma in Hom_R(A_C,Kbar),
F22=lambda id_V + delta,            delta in Hom_R(V,Kbar). (5)
```

The indicated maps into Kbar are followed by its actual inclusion.
Conversely every matrix (5) commutes with (3). In particular the unused
`S2^(s-1)` in (2) is accounted for in both lower blocks; it is not
discarded by an unjustified full-S intertwiner assertion.

## 3. Ordinary Hom dimensions used in (5)

Use source-Hom order `(P0,P1,P2)` and put

```text
C_R = [d+1, d,   d-1]
      [d+2, d+1, d  ]
      [d+4, d+3, d+1],
p=(1,0,2)^tr,       Q=P0+P2^2,
q0=p^tr C_R p=9d+11.                                      (6)
```

First,

```text
dim Hom_R(A_C,V)=dim Hom_R(A_C,Kbar)=6d-2.                  (7)
```

Here are the actual restrictions giving (7). A map from A to P0 or P1
has one scalar row component, sending the row f to f and the terminal
heads to `ac,ad` or `c,d`; all its other components send the two terminal
heads independently into the coefficient row at vertex two. To factor
through A_C, the scalar component must vanish because it does not kill
z. Hence `Hom(A_C,P0)` has dimension `2d`. The uncut P2 target likewise
receives the two arbitrary terminal coefficient outputs and has dimension
`2d`.

For the cut target `P2/kw(z)`, the row component is still zero. Indeed
the image of c can have a directed part `lambda e2` only if, for every
t, the image of `ft` at vertex one equals `lambda t`. Taking `t=1-f`
forces lambda zero, and then all row images vanish. The d head has
the same restriction. The two coefficient outputs now lie in `T/kz`,
giving dimension `2d-2`. This proves the first equality in (7).
Every one of these maps lands in the kernel of `V->D`: the outputs
are terminal coefficient vectors, and D has no terminal coefficient
row. This proves its second equality as well.

Next,

```text
dim End_R(V)=q0-4.                                         (8)
```

Projectivity of Q gives `dim Hom_R(Q,V)=q0-2`: the target loses one
vertex-two dimension, and Q has two P2 summands. To descend on the
source line `kw(z)`, two further independent conditions are required.
Evaluation of a map on this line has one possible value in the P0
target and one in the uncut P2_d target. Each value spans its coefficient
z line. In the cut P2_c target the value is already zero. The two
conditions are independent, proving (8).

Finally,

```text
dim Hom_R(V,Kbar)=q0-s-7.                                  (9)
```

The rank of `Hom(V,V)->Hom(V,D)` is exactly `s+3`. The P0 source gives
all s maps to D at vertex zero, since P0 is projective. The uncut P2_d
source gives the two independent terminal heads c,d. The cut P2_c
source can lift the c head, by its identity, but cannot lift the d head:
any such lift has a nonzero P2_d identity component and consequently
sends the killed z line to its nonzero z line in P2_d. Coefficient
corrections kill the source z line and cannot cancel that component.
Thus its contribution has rank one. Subtracting `s+3` from (8) proves
(9).

Equations (5), (7)--(9) yield

```text
dim End_B(E)
 = 1+2(6d-2)+(q0-4)+(q0-s-7)
 = 30d-s+8.                                                (10)
```

## 4. Split localness, including the extra annihilator

The scalar lambda in (5) is an algebra homomorphism from End_B(E) onto k.
Let J be its kernel. All maps `A_C->V` in (7) have image in the terminal
coefficient socle, hence in `rad_R V`. Also `Kbar subset rad_R V`:
the quotient `V->D` induces an isomorphism on ordinary tops, with one
P0 head and the two P2 heads. Thus all blocks of an element of J except
the upper-right block have zero induced map on the top of V.

It follows that J acts on `top_R(V+V)` by strictly upper-triangular
two-by-two matrices. Hence every element of J squared as an ideal has
image in `rad_R(V+V)`. An R-endomorphism with that image sends
`(V+V) rad(R)^r` into `(V+V) rad(R)^(r+1)`. Nilpotence of rad R now
implies that the ideal J is nilpotent. Therefore

```text
End_B(E)/rad End_B(E)=k,
```

and E is split indecomposable. This argument also proves why the
ordinary S2 summands inside Kbar in (2) do not split off E. They lie
inside the radical of its underlying ordinary source.

E has nonzero M-action, so it is distinct from P0,P1,P2,Z. The source
generator G is therefore already basic, with five summands.

## 5. The full Cartan border

Put `e2=(0,0,1)^tr` and `1=(1,1,1)^tr`. From the annihilator in (4),

```text
u=Hom((P0,P1,P2),E)
  =2 C_R p-2e2-(s,s,2)^tr
  =(6d-s-2,6d-s+4,6d+8)^tr.                               (11)
```

For outgoing maps use the inflated quotient in (4). The scalar row map
`A->P_i` must kill z to descend to A_C, leaving `2d` independent maps
to each old projective. A map `Q->P_i` descends to V precisely when it
kills its one z line. The evaluation on that line has rank one in
each old projective, so `Hom(V,P_i)=Hom(Q,P_i)-1`. Therefore

```text
v=Hom(E,(P0,P1,P2))
  =p^tr C_R+(2d-1)1^tr
  =(5d+8,5d+5,5d).                                        (12)
```

The source construction proves `dim Hom(Z,V)=4`: in the cut c-projective
the permitted coefficient parameters are exactly `kf+k zeta`, replacing
the one-dimensional parameter space before the cut. It also proves
`Hom(Z,Kbar)=Hom(Z,L)` has dimension three; the extra S2 summands in
(2) receive no maps from Z. Consequently

```text
dim Hom_B(Z,E)=7.                                          (13)
```

The two terminal heads give `dim Hom(A_C,Z)=2`. The quotient by the
z line does not affect maps from Q to Z, so `dim Hom(V,Z)=2`.
Thus

```text
dim Hom_B(E,Z)=4.                                          (14)
```

With `zcol=(0,1,1)^tr`, the entire actual source-Hom matrix is

```text
         [ C_R       zcol        u        ]
C_G  =  [ 1^tr       1          7        ].                 (15)
         [ v          4          30d-s+8  ]
```

All entries in (15) are proved above or are the supplied old-projective
and Z maps. There is no multiplicity adjustment after (15), by Section 4.

## 6. Exact determinant and dimension

Eliminating the old R block in (15), in remaining order `(Z,E)`, gives

```text
[0,       1]
[3-2d,    0].                                              (16)
```

For instance the diagonal evaluator entry before subtraction is
`30d-s+8`, and its product through the old block is exactly the same.
The remaining two off-diagonal entries follow from (11)--(14).
Since `det C_R=-1`, equations (15)--(16) give

```text
det C_G=3-2d,
dim End_B(G)=72d-3s+59.                                   (17)
```

For the prescribed encoded coefficient algebra, `d=318351,s=297`, so

```text
number of simples = 5,
dimension = 22920440,
Cartan determinant = -636699.
```

The new quotient thus removes the former singular row relation but
does not produce a unit determinant. No global-dimension verdict or
further evaluator choice is inferred.

The only computer check in this note was exact symbolic arithmetic on
the displayed three-by-three matrix, using `uv run python` and SymPy:
form `u=2*C_R*p-2*e2-(s,s,2)`,
`v=p.T*C_R+(2*d-1)*ones(1,3)`, and subtract
`vstack(ones(1,3),v)*C_R.inv()*hstack(zcol,u)` from
`[[1,7],[4,30*d-s+8]]`. It returns (16) identically in d,s.
This check supplies no module-theoretic evidence beyond the map proofs.

The root agent also supplied the reproducible exact matrix package
`experiments/cartan-determinant-counterexample/attached_domain_socle_cut_cartan.py`,
with result
`results/cartan-determinant-counterexample/2026-10-25-attached-domain-socle-cut-cartan.md`
and local output
`data/cartan-determinant-counterexample/2026-10-25-attached-domain-socle-cut-cartan.json`.

Source provenance: frozen scratch SHA256 `586820db1e03281eba00dc9728286b3ae82e08a86b0e9174411df631056fba41` before date, link, and record normalization.
