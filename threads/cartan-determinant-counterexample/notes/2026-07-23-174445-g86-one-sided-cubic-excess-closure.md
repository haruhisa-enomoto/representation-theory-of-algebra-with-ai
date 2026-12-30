# One-sided cubic-excess closure in `G=(8,6), Aker=(7,6)`

Date: 2026-07-23T17:44:45+09:00
Agent: codex, with proof by `dim16_22_quadratic_classifier` and independent
kernel audit by `g43_cycle_audit`
Status: proved/agent

## Outcome

In the dimension-sixteen `(3,3)` cell

```text
G=(8,6),       Aker=(7,6),
```

claim 51 and the exact top tests force the small quadratic-to-quartic tail
to have rank two. If

```text
r=dim[Q intersect (beta tensor X*)],
s=dim[Q intersect (Y* tensor alpha)],
```

then `(r,s)` is one of `(1,1),(2,1),(1,2)`. Both one-sided cubic-excess
types are impossible over every field:

```text
(r,s)=(2,1):   S1 direct-sum S1 | Omega_A^3(S1),
(r,s)=(1,2):   S1 direct-sum S1 | Omega_(A^op)^3(S1).    (1)
```

Here all modules are right modules and `S1` is the simple at the
diagonal-five vertex. Thus only the quadratically tight type `(1,1)`
remains in this cell.

The proof below records the complete first three cover kernels. It does not
infer equality between the actual cubic lines and the universal cubic
quotients in advance; rather, it uses the excess tensor itself to construct
two split simple summands.

## Algebra normal form

Let `X:0->1` and `Y:1->0` both have dimension three. Choose the nonzero
covectors `alpha in X*`, `beta in Y*` from claim 51. The surviving small
tail is a perfect pairing

```text
C:ker(alpha) tensor ker(beta) -> k,
```

extended by zero in the `alpha` and `beta` directions. Put

```text
Q=(R1^gr)^perp < Y* tensor X*,      dim Q=3,
T=Q^perp < Y tensor X,              dim T=6,
L=(Y tensor X)/T,                   L*=Q,
z=beta tensor alpha in Q.
```

With `pi:Y tensor X->L`, choose bases

```text
e0Ae0=<e0,p,w0>,            e0Ae1=X direct-sum k h0,
e1Ae0=Y direct-sum k h1,    e1Ae1=<e1> direct-sum L direct-sum k w1.
```

The products needed below are

```text
x y =alpha(x)beta(y)p+C(x,y)w0,
y x =pi(y tensor x),

p x=alpha(x)h0,             y p=beta(y)h1,
x ell=alpha(x)z(ell)h0,     ell y=z(ell)beta(y)h1,

x h1=alpha(x)w0,            h1 x=alpha(x)w1,
h0 y=beta(y)w0,             y h0=beta(y)w1,              (2)
```

and every path of length five is zero. These equations include any exact
cubic relations needed to leave only the actual lines `k h0,k h1`.

For `t=sum y_i tensor x_i in T`, define

```text
D(t)=sum alpha(x_i)y_i in Y,
E(t)=sum beta(y_i)x_i in X,
C_y(t)=sum C(x_i,y)y_i in Y.                             (3)
```

The slice dimensions give

```text
rank D=3-s,       rank E=3-r.                            (4)
```

In type `(2,1)`, therefore,

```text
im D=ker beta,       dim im E=1.                         (5)
```

For `U=sum t_j tensor y_j in T tensor Y`, put

```text
A_B(U)=sum beta(y_j)D(t_j),
A_C(U)=sum C_(y_j)(t_j).                                 (6)
```

## Complete cover kernels

The first syzygy and its minimal cover are

```text
Omega(S1)=rad P1,
d1:Y tensor P0 -> rad P1,       d1(y tensor u)=yu.
```

The complete second syzygy `K2` is

```text
K2 e1=T direct-sum ((ker beta) tensor k h0),
K2 e0=((ker beta) tensor k p) direct-sum (Y tensor k w0), (7)
```

of dimension vector `(5,8)`. When `s=1`, its only top generators are the
six tensors in `T`, so its full minimal cover is

```text
d2:T tensor P1 -> K2,       d2(t tensor u)=tu.            (8)
```

Indeed, multiplication of a top generator is

```text
t ell=z(ell)D(t) tensor h0,
t y=beta(y)D(t) tensor p+C_y(t) tensor w0.                (9)
```

Equations (5), the perfect pairing `C`, and the no-common-radical top tests
make (9) span every non-top component of (7).

The complete third syzygy `K3=Omega^3(S1)` is

```text
K3 e1=
  ker[D tensor z:T tensor L -> Y]
  direct-sum (T tensor k w1),                            (10)

K3 e0={
  (U,H) in (T tensor Y) direct-sum T:
  A_B(U)=0,
  A_C(U)+D(H)=0
}.                                                       (11)
```

The map in (10) has rank two. The map defining (11) has image
`im D direct-sum Y`, of dimension five. Hence

```text
dim K3=(19,22).                                          (12)
```

For `(U,H)` in (11), right multiplication into (10) is exactly

```text
rho_x(U,H)=
  sum_j t_j tensor pi(y_j tensor x)
  +alpha(x)H tensor w1,       x in X.                    (13)
```

An independent audit reconstructed (7), checked generation in (8), and
verified all components and dimensions in (10)--(13).

## Two split simple summands

Assume `(r,s)=(2,1)`. Choose an excess tensor

```text
q=beta tensor lambda in Q,       q notin k z.
```

Select `ell in L` with

```text
z(ell)=0,       q(ell)=1.                                (14)
```

For `eta in Y*`, define

```text
phi_eta(t)=(eta tensor alpha)(t)=eta(D(t)),       t in T. (15)
```

The induced map `Y*/k beta -> T*` is injective: if `phi_eta=0`, then
`eta tensor alpha in T^perp=Q`, and `s=1` forces
`eta in k beta`.

Every vector

```text
v_t=t tensor ell in T tensor L
```

lies in (10), by `z(ell)=0`, and is killed by the arrows in `Y`, by (2).
Thus it lies in the `S1`-socle of `K3`.

Define a functional on `K3 e1` by

```text
Psi_eta(V+H_w tensor w1)=(phi_eta tensor q)(V),           (16)
```

and set it to zero on the `w1` summand. For a radical vector (13),

```text
Psi_eta(rho_x(U,H))
 =lambda(x) eta(A_B(U))=0                                (17)
```

by the first equation in (11). Choose two classes
`eta_1,eta_2` forming a basis of `Y*/k beta`, and choose `t_1,t_2 in T`
dual to their independent functionals `phi_eta_i`. Then
`v_(t_1),v_(t_2)` are independent socle vectors whose top classes are
independent by (16)--(17). Their inclusions and the two top projections
split, proving the first statement in (1).

Passing to the opposite algebra transposes `Q` and exchanges `r,s`, giving
the second statement in (1). A nonzero simple summand of its own positive
syzygy has infinite projective dimension, so both excess types are closed.

## Exact boundary for the tight type

The same formulas remain valid for `(r,s)=(1,1)`. Put

```text
L0=ker(z:L->k).
```

The complete vertex-one socle is

```text
Soc(K3)e1=(T tensor L0) direct-sum (T tensor k w1).       (18)
```

If `Rho` is the span of all vectors (13), the exact number of split `S1`
factors is

```text
delta=dim[Soc(K3)e1/(Soc(K3)e1 intersect Rho)].           (19)
```

Thus the root-simple recurrence question is an explicit finite matrix-rank
problem over the original field, not an orbit-enumeration premise.

A smaller sufficient obstruction is useful computationally. Let

```text
Kbar={U in T tensor Y:A_B(U)=0, beta(A_C(U))=0}
```

and

```text
rho_L:Kbar tensor X -> T tensor L,
rho_L(U tensor x)=sum_j t_j tensor pi(y_j tensor x).
```

Then

```text
delta_L=
dim[(T tensor L0)/((T tensor L0) intersect im rho_L)]>0
 => S1 | Omega_A^3(S1).                                 (20)
```

On the corrected `154`-orbit tight `GF(2)` census, `delta_L=1` for exactly

```text
Q=(66,12,1), (66,14,1), (68,14,1),
```

and is zero for the other `151`. These are exactly the three representatives
already found by QPA to have the direct root-simple recurrence. This finite
calculation diagnoses the limit of (20); it does not close the remaining
tight orbits.

## Scope and checks

- All normalizations are over the original field and use no root extraction,
  division by `2`, or algebraic closure.
- The proof is unchanged in characteristic two.
- The two classes in `Y*/k beta` exist even over `GF(2)`.
- The full-kernel proof uses no genericity assumption on the third generator
  of `Q`.
- QPA sanity checks over `GF(3)`, `GF(5)`, and `GF(7)` covered nine parameter
  choices and reproduced dimensions `(4,4)`, `(5,8)`, `(19,22)` and the
  split recurrence. They are corroboration only.

## Canonical implications

- Remove the types `(2,1)` and `(1,2)` from the arbitrary-field
  `G=(8,6), Aker=(7,6)` frontier.
- Retain only the tight type `(1,1)` in that cell.
- Use (18)--(20) as the exact starting point for the tight branch; do not
  infer closure from the `151` vanishing sufficient obstructions.
