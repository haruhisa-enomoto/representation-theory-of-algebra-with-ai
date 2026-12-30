# Ext-degree scaling and interpolation boundary

Date: 2026-07-24T08:32:31+09:00
Agent: codex; proof attack supplied by internal agent
`ext_interpolation_actual`, independently audited by internal agent
`audit_ext_interpolation`, with structural verification rerun by lead codex

## Outcome

No Ext-interpolation proof of the Cartan determinant conjecture is obtained.
The exact structural conclusion is narrower:

1. `P_A(u)` is the Ext-degree weighted supertrace matrix of the minimal
   Yoneda `A_infinity` algebra.
2. The strict degree-scaling maps `R_t` are not strict automorphisms of a
   fixed minimal `A_infinity` structure when an essential reduced operation
   `m_r`, `r!=2`, is present.  They identify different members of a scaled
   family.
3. The ordinary projective/simple heart transition cannot be weighted by
   `u`, because weighted cell Euler characteristic does not vanish on a
   contractible pair.
4. The raw entrywise-absolute first-return/Neumann contraction fails on an
   actual minimal finite-global-dimension example even though its
   interpolation determinant is identically one.
5. Endpoint sign, the recorded rank recurrences, and a bare minimal
   `A_infinity` structure do not imply interval nonvanishing: doubling
   Claim 12 gives positive endpoints and an interior double zero, while
   still failing finite degree-zero Koszul-dual cohomology.

These statements exclude the named strict scaling, ordinary-heart, and raw
absolute-contraction arguments.  They do not exclude a nonstrict or
homotopy-coherent Ext-degree action, a different equivariant diagonal, or a
sign-sensitive multi-branch contraction using the actual higher products.

The exploratory finite scans from the scratch attack are not used in this
durable claim.

## Weighted minimal-cobar formulation

Let `A` be split basic and have finite global dimension, put
`S=A/J=k^n`, and let

```text
E=Ext_A^*(S,S)
```

carry its minimal strictly unital `S`-augmented `A_infinity` structure.  If

```text
B_d(i,j)=dim_k e_i E^d e_j
```

under the fixed transpose convention, define

```text
P_A(u)=sum_(d>=0)(-u)^d B_d.                         (1)
```

The completed Koszul dual is

```text
Gamma=completed_T_S(V),       V=(E^(>0))^*[-1].
```

A generator dual to `E^d` has cohomological degree `1-d` and Ext weight
`d`.  Hence its weighted generator Euler matrix is

```text
chi_u(V)=sum_(d>=1)(-1)^(d-1)u^d B_d,
I-chi_u(V)=P_A(u).                                  (2)
```

The differential component dual to `m_r` replaces an output of Ext degree
`d` by inputs of total Ext degree `d+r-2`.  Therefore

```text
d_2 preserves Ext weight,
d_r raises Ext weight by r-2 for r>=3.               (3)
```

For an actual ordinary algebra, `H^*(Gamma)=A` is finite dimensional and
concentrated in degree zero.  The surviving analytic target is thus:

> For a finite-generator minimal completed tensor DGA over `k^n`, with
> positive generator weights, weakly weight-nondecreasing differential,
> the Yoneda degree/weight relation above, and finite cohomology
> concentrated in degree zero, prove
> `det(I-chi_u(V))>0` for `0<=u<=1`.

Claim 19 proves the weight-preserving case.  Equation (3) shows exactly why
essential higher arities lie outside it.

## Strict scaling lemma

Over `k(t)`, define

```text
R_t:E^d -> E^d,       x |-> t^d x.
```

Corner by corner,

```text
P_A(t)_(i,j)=supertrace(R_t | e_i E e_j).            (4)
```

For homogeneous inputs,

```text
|m_r(x_1,...,x_r)|=sum_i |x_i|+2-r,
```

so

```text
R_t m_r(x_1,...,x_r)
 =t^(2-r)m_r(R_t x_1,...,R_t x_r).                  (5)
```

Suppose the specializations of `R_t` at every element of an infinite
subgroup of `k^*` are strict `A_infinity` automorphisms of the fixed
minimal structure.  Strict compatibility and (5) give

```text
(t^(2-r)-1)m_r=0
```

throughout that subgroup.  Hence every reduced `m_r` with `r!=2` vanishes.
Conversely, if only `m_2` remains, degree scaling is strict.

There is instead a scaled family

```text
m_2^(t)=m_2,
m_r^(t)=t^(r-2)m_r       (r>=3),                    (6)
```

for which

```text
R_t:(E,m^(t))->(E,m)
```

is a strict isomorphism when `t!=0`.  Thus `R_t` identifies different
fibers; it does not give an endomorphism of one fixed fiber to which a
Lefschetz trace or an equivariant diagonal evaluation can be applied.
Doing so would require an additional `A_infinity`-compatible
identification.  This proof says nothing against a nonstrict,
homotopy-coherent action.

At `t=0`, (6) retains only `m_2`.  Smoothness and finite degree-zero
Koszul-dual cohomology can fail there, as Claim 12 demonstrates.  The
formal degeneration therefore does not reduce the theorem to the
weight-preserving fiber.

## Ordinary hearts do not admit this weight

At `u=1`, (1) is the integral transition matrix between the simple and
projective bases of `K_0`, because

```text
[X[1]]=-[X].
```

For `u!=1`, the two-term contractible complex

```text
0 -> k --id--> k -> 0
```

has weighted cell polynomial `1-u`, although it represents zero in the
derived category.  A putative weighted Grothendieck group would impose
both

```text
[X[1]]=-[X],
[X[1]]=-u[X].
```

Unless `u=1`, these relations kill every class.  Therefore the ordinary
transition between the projective and simple hearts, and the unweighted
smooth diagonal identity from Claim 34, do not themselves refine to the
path `P_A(u)`.  An independent internal grading can support a `q`-refinement
in the known Koszul or positive-weight cases; Ext degree is not such a
grading in the presence of (3).

## Raw contraction countertests

Nonminimal stabilization already shows why weighted contraction is not a
homotopy invariant.  A square-zero contractible DG ideal with `N` cells in
each of two adjacent degrees has weighted denominator

```text
1-Nu+Nu^2.
```

For `N=5`, its two roots

```text
(5-sqrt(5))/10,       (5+sqrt(5))/10
```

lie in `(0,1)`, although the DG algebra is quasi-isomorphic to `k`.

More importantly, the raw absolute estimate fails on an actual minimal
model.  Happel's two-simple finite-global-dimension example has

```text
P(u)=
 [[1+u^2,     -u],
  [-(2u+u^3), 1+u^2]],

det P(u)=1.                                           (7)
```

Eliminating one vertex gives the signed first-return series

```text
u^2/(1+u^2),
```

but entrywise absolute branching gives

```text
3u^2/(1-u^2).                                        (8)
```

Expression (8) is exactly one at `u=1/2` and exceeds one thereafter.  This
refutes a uniform Neumann estimate based on raw absolute first returns; it
does not refute a reorganized, sign-sensitive contraction.  Claim 16's
Nakayama proof supplies precisely such a special reorganization through
functional walks and terminal coalescence.

## Positive-endpoint formal zero

For Claim 12's formal Betti matrices, direct calculation gives

```text
f(u)
 =1+4u^2-7u^3+14u^4-32u^5+22u^6-17u^7
   +10u^8+4u^10,

f(0)=1,
f(1)=-1,
f(3/4)=1441/262144>0,
f(4/5)=-4552071/9765625<0.                          (9)
```

There is exactly one root of `f` in `(0,1)`.  Taking the direct sum of two
copies preserves all componentwise rank recurrences, the recorded
inequalities, minimal strict unitality, and the bare Stasheff identities,
while

```text
det P_double(u)=f(u)^2,
det P_double(0)=det P_double(1)=1.                   (10)
```

The root in (9) becomes a double root of (10).  This is not an algebra
counterexample.  Its reduced products vanish, alternating degree-zero cobar
words survive, and `H^0` of the completed cobar is infinite dimensional.
Finite degree-zero Koszul-dual cohomology is the condition visibly violated
by this model; the full actual-algebra hypothesis is finite cohomology
concentrated in degree zero.  Mere existence of higher products is not
equivalent to that finiteness condition.

## Verification and evidence status

The structural formulas (5), (7)--(10), the contractible-pair tests, and
the exact root counts are checked by:

```text
uv run python \
  experiments/cartan-determinant-proof/\
  verify-ext-interpolation-structural-boundary.py
```

This verifier deliberately does not load the exploratory QPA outputs.  It
passed with `Python 3.12.11`, `SymPy 1.14.0`, and exact rational arithmetic;
Ruff lint and format checks also passed.

- Equations (1)--(10), the strict scaling lemma, and the scoped no-go
  deductions are `proved/agent`.
- The displayed finite symbolic calculations are
  `verified-computationally` in exactly the stated scopes and serve as
  checks of the agent proofs.
- The general interval theorem, any nonstrict equivariant refinement, and a
  sign-sensitive multi-branch contraction are `open`.

No finite scan is promoted by this note, and no Cartan determinant proof or
counterexample is claimed.

## Canonical implications

- Record that Ext-degree scaling supplies a strict isomorphism between
  scaled `A_infinity` fibers, not a strict action on one fiber in the
  presence of essential higher products.
- Record that ordinary hearts and raw absolute first-return contractions do
  not orient Ext interpolation.
- Keep finite cohomology concentrated in degree zero as the load-bearing
  input in the remaining weighted-cobar theorem.
