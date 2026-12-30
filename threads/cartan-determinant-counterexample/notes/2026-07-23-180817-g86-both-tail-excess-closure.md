# Cubic-excess closure in the both-tail `G=(8,6), Aker=(7,5)` cell

Date: 2026-07-23T18:08:17+09:00
Agent: codex, with proof by `g43_cycle_audit` and independent audit of the
balanced case by `dim16_22_quadratic_classifier`
Status: proved/agent

## Outcome

In the dimension-sixteen `(3,3)` cell

```text
G=(8,6),       Aker=(7,5),
```

both quadratic corners have nonzero quadratic-to-quartic tails. The
small-tail gauge invariant has transverse rank one or two. Rank one forces
both universal cubic quotients to be tight. Rank two permits

```text
(r,s)=(1,1),(2,1),(1,2),(3,1),(1,3),(2,2),              (1)
```

where `r,s` are the two universal cubic slice dimensions.

Every non-tight type in (1) is impossible over every field, with the large
tail retained. If `r>=2`, then

```text
S1^(3-s) | Omega_A^3(S1);                               (2)
```

passing to `A^op` handles `s>=2`. Thus (2) closes all five non-tight types,
including the balanced `(2,2)` type. The only residual data in this cell
are tight `(1,1)` configurations in small-tail ranks one and two.

## Tail invariants

Use the repeated rank-one normal form from claim 51:

```text
X=<a,b,f>:0->1,       Y=<c,d,e>:1->0,
alpha=a*,             beta=c*,
z=beta tensor alpha.
```

Put

```text
Q=(R1^gr)^perp < Y* tensor X*,       dim Q=3,
T=Q^perp < Y tensor X,               dim T=6,
L=(Y tensor X)/T,                    L*=Q.
```

Let `C in X* tensor Y*` represent the small tail. Cubic changes of arrow
lifts indexed by `f0 in X*`, `g0 in Y*` act on the two tails by

```text
C |-> C+f0 tensor beta+alpha tensor g0,
d |-> d+g0 tensor alpha+beta tensor f0,                  (3)
```

where `d in Y* tensor X*` represents the large tail. Consequently the
first invariant is the nonzero transverse class

```text
Cbar in (X*/k alpha) tensor (Y*/k beta),
```

of rank one or two. Normalize it to

```text
rank 1: Cbar=b* tensor d*,
rank 2: Cbar=b* tensor d*+f* tensor e*.                  (4)
```

After removing the row and column parts of `C`, the remaining gauge changes
alter `d` only by a multiple of `z in Q`. Hence

```text
dbar=d mod Q in (Y* tensor X*)/Q                         (5)
```

is the genuine nonzero large-tail invariant. With

```text
P=<Q,d>,       dim P=4,
tau=d|T,
```

large quadratic multiplication is

```text
y x=pi(y tensor x)+d(y,x)w1.                            (6)
```

The actual quadratic kernels are `ann<B,C>` and `ann P`.

## Cubic types and the rank-one tightness lemma

Put

```text
r=dim[Q intersect (beta tensor X*)],
s=dim[Q intersect (Y* tensor alpha)].                    (7)
```

In small-tail rank one, let

```text
F=ker alpha intersect ker b*=k f,
E=ker beta intersect ker d*=k e.
```

The two exact slice tests say that evaluation gives surjections

```text
P -> Y*,       p |->p(-,f),
P -> X*,       p |->p(e,-).                              (8)
```

Both kernels contain `kz`, so (8) induces isomorphisms

```text
P/kz ~=Y* ~=X*.                                          (9)
```

If, for example, `r>=2`, two independent tensors in the first slice of
(7) vanish under `e`-evaluation. The three-plane `Q` then has evaluation
rank at most one, and adjoining the single large-tail class raises it to at
most two, contradicting (8). The mirrored argument gives

```text
rank Cbar=1  =>  (r,s)=(1,1).                            (10)
```

In rank two the intersections in (7) meet in exactly `kz`, so
`r+s-1<=3`. This gives precisely the six types in (1).

## Tail-corrected covers

The rest of the proof treats rank-two `Cbar`. For
`t=sum y_i tensor x_i in T`, define

```text
A(t)=sum alpha(x_i)y_i in Y,
rank A=3-s,       im A<=ker beta.                         (11)
```

Choose `y_* in Y` with `beta(y_*)=1`. In the first projective cover of
`rad(P1)=Omega(S1)`, the correct quadratic top vector is the graph

```text
tilde(t)=t-tau(t)y_* tensor h0,                          (12)
```

not `t`: the two summands map to `tau(t)w1` and
`-tau(t)w1`.

The complete second kernel is

```text
K2 e1={(t,y) in T direct-sum Y:tau(t)+beta(y)=0},
K2 e0=(ker beta tensor k p) direct-sum (Y tensor k w0),  (13)
```

of dimension vector `(5,8)`. The graph generators multiply by

```text
tilde(t) ell=z(ell)A(t) tensor h0,

tilde(t)y=
 beta(y)A(t) tensor p
 +[C_y(t)-tau(t)beta(y)y_*] tensor w0.                   (14)
```

For `r>=2`, the perfect transverse pairing and the exact no-common-radical
tests make (14) reach the whole `Y tensor w0` component. The only additional
top at vertex zero is therefore

```text
E=(ker beta)/(im A),       dim E=s-1,                    (15)
```

and the full minimal cover is

```text
T tensor P1 direct-sum E tensor P0 -> K2.                (16)
```

This includes the balanced case `s=2`; no tight-universal-cubic premise is
used.

## Split simple summands with the large tail retained

Inside the `T tensor P1` coordinates, the third kernel has

```text
K3_T e1=
 ker[A tensor z:T tensor L->Y]
 direct-sum (T tensor k w1),                             (17)

K3_T e0={
 (U,H) in (T tensor Y) direct-sum T:
 A_B(U)=0,
 A_C^tau(U)+A(H)=0
}.                                                       (18)
```

Right multiplication from (18) to (17) is

```text
rho_x(U,H)=
 sum_j t_j tensor pi(y_j tensor x)
 +[sum_j d(y_j,x)t_j+alpha(x)H] tensor w1.               (19)
```

Take an excess tensor

```text
q=beta tensor lambda in Q,       q notin k z,
```

and choose `ell in L` with `z(ell)=0`, `q(ell)=1`. For
`eta in Y*`, put

```text
phi_eta(t)=eta(A(t)).                                    (20)
```

The kernel of `eta|->phi_eta` has dimension `s`, because it consists of
the `eta` with `eta tensor alpha in Q`. Its image therefore has dimension
`3-s`.

For every `t`, the vector `v_t=t tensor ell` lies in the `S1`-socle of the
full third kernel. Define a top functional on the `T tensor L` coordinate
by

```text
Psi_eta(V+H_w tensor w1)=(phi_eta tensor q)(V),           (21)
```

and make it zero on the `w1` coordinate. Equations (18)--(20) give

```text
Psi_eta(rho_x(U,H))=lambda(x)eta(A_B(U))=0.               (22)
```

The arbitrary large-tail term in (19) lies in the ignored `w1` coordinate.
The extra `E tensor P0` projectives in (16) also do not affect (21): their
top maps to a complement `E0 tensor p`, and multiplication by `X` lands in
`E0 tensor h0`, while the `T tensor L` part lands in the complementary
`(im A) tensor h0`. Mixed kernel vectors may cancel an `E0 tensor w0`
component, but their `T`-projection still satisfies `A_B(U)=0` and they
have no `T tensor L` coordinate visible to `Psi_eta`.

Choose a basis of the `(3-s)`-dimensional image of (20) and dual vectors in
`T`. Their socle vectors and the functionals (21) split, proving (2). Since
`r+s<=4`, the exponent is positive whenever `r>=2`; this closes
`(2,1),(3,1),(2,2)`. Opposition closes `(1,2),(1,3)`.

The complete extra-coordinate argument, especially the balanced
`(2,2)` case, was independently audited.

## Exact tight boundary

In small-tail rank one, the remaining data are tight flags

```text
kz < Q < P < Y* tensor X*,       dim(Q,P)=(3,4),
```

for which both maps (8) are surjective. The transverse projection of
`Q/kz` cannot be zero, because one additional large-tail class could then
not make (8) surjective.

In small-tail rank two and type `(1,1)`, formulas (12)--(19) remain exact.
Put

```text
L0=ker(z:L->k),
Soc1=(T tensor L0) direct-sum (T tensor k w1).
```

If `Rho` is the span of the radical vectors (19), then the exact number of
split root-simple factors is

```text
delta=dim[Soc1/(Soc1 intersect Rho)].                    (23)
```

This is a finite linear certificate involving spaces of dimension at most
`24`; its vanishing is not a closure. A generic tight `GF(2)` example has
no root-simple recurrence through degree six but does have a certified
module two-cycle of dimensions `(2,2)<->(4,6)`. That computation suggests
the next symbolic object but is not an arbitrary-field premise.

## Canonical implications

- Remove every non-tight cubic type from
  `G=(8,6), Aker=(7,5)` over arbitrary fields.
- Retain only tight `(1,1)` flags in small-tail ranks one and two.
- Keep the nonzero large-tail class `d mod Q` in all further work; it is not
  removable after the small-tail normalization.
