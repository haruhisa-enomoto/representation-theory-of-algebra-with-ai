Date: 2026-07-12 15:20 JST
Agent: codex
Type: proof

# Doubly-irreducible insertion: a Morita-context factorization and a rankwise fiber obstruction

## 1. Outcome

Deleting a doubly irreducible point does have a canonical algebraic inverse.
It is not ordinary idempotent deletion.  If `x` has unique lower cover `ell`
and unique upper cover `u`, then an `I_k(P)`-module is precisely an
`I_k(P\{x})`-module together with a factorization, through the vector space at
`x`, of its old structure map `ell -> u`.  Equivalently, the incidence algebra
is a one-point Morita-context algebra whose nonzero pairing is multiplication
through the interval morphism `ell -> u`.

There are two canonical exact fully faithful embeddings of the contracted
module category: make the lower leg of the factorization the identity, or make
the upper leg the identity.  They are pullbacks along the two elementary
connected-fiber contractions `{ell,x}` and `{x,u}` and are exchanged by
duality.

This gives exact quotient/submodule fiber recurrences.  The natural induction
from the graded OP identity of the contracted algebra nevertheless fails in
the first non-self-dual campaign example.  Over the five-point
diamond-plus-leaf incidence algebra, the lower quotient-fiber and upper
submodule-fiber aggregates differ in every fixed base rank, even though the
full graded profiles agree.  Thus the contraction operation is structurally
tractable, but an induction must retain richer attaching information (the
collective trace/joint-kernel response), not just the contracted closed state
and its rank profile.

No OP or weak-OP counterexample is produced.

## 2. The factorization category

Let `P` be a finite poset and let `x in P` have unique lower cover `ell` and
unique upper cover `u`.  Put

```text
A = I_k(P),       B = I_k(P\{x}),       h = (ell -> u) in B.
```

The uniqueness of the covers implies

```text
p < x  =>  p <= ell,             x < q  =>  u <= q.            (2.1)
```

### Theorem 2.1

The category of right `A`-modules is equivalent, as an exact category, to the
category whose objects are tuples

```text
(N, V, a, b),

N in mod B,       V a finite-dimensional k-space,
a : N_ell -> V,   b : V -> N_u,   with b a = N(h).              (2.2)
```

A morphism `(N,V,a,b) -> (N',V',a',b')` is a pair `(phi,c)`, where
`phi:N->N'` is a `B`-map and `c:V->V'` is linear, satisfying

```text
c a = a' phi_ell,             phi_u b = b' c.                  (2.3)
```

### Proof

Restrict an `A`-diagram `M` to `P\{x}` and set `N=M|_{P\{x}}`, `V=M_x`,
`a=M_(ell<=x)`, and `b=M_(x<=u)`.  The incidence relation identifying the
two composites from `ell` to `u` is exactly `ba=N(h)`.

Conversely, (2.1) forces every map into or out of the new point to be

```text
M_(p<=x) = a N_(p<=ell),       M_(x<=q) = N_(u<=q) b.           (2.4)
```

Equation (2.2), together with the incidence relations already satisfied by
`N`, makes all composites in (2.4) independent of path.  This reconstructs a
unique `A`-diagram.  Natural transformations are exactly (2.3), and kernels
and cokernels are computed pointwise, so the equivalence is exact.  ∎

There is a useful ring form of the same statement.  Let `e=e_x` and
`f=1-e`.  Then `fAf=B`, `eAe=k`, and, as bimodules,

```text
fAe = B e_ell,                 eAf = e_u B.                    (2.5)
```

Thus `A` is the Morita-context algebra

```text
        [ B          B e_ell ]
A  =    [ e_u B          k   ],                                (2.6)
```

where the upper-right/lower-left pairing is

```text
(B e_ell) tensor_k (e_u B) -> B,
                 m tensor n |-> m h n,                         (2.7)
```

and the reverse pairing is zero.  Formula (2.7) is the algebraic form of the
factorization relation `ba=N(h)`.

If one port is absent, (2.6) degenerates to the usual one-point extension or
coextension.  The genuinely two-port case is different from the quotient
`A/AeA`: that quotient kills `h`, since `h=(ell->x)(x->u)`, whereas the corner
`fAf=B` retains `h`.  In particular, putting zero at `x` extends only those
`B`-modules on which `N(h)=0`; it is not an embedding of all of `mod B`.

## 3. The two contraction embeddings

Define order-preserving surjections

```text
c_- : P -> P\{x},       c_-(x)=ell,
c_+ : P -> P\{x},       c_+(x)=u,                              (3.1)
```

and let both maps be the identity away from `x`.  Their unique nontrivial
fibers are respectively `{ell,x}` and `{x,u}`, hence they are elementary
connected-fiber contractions in the sense used in
`2026-07-12-1250-codex-finite-type-structure.md`.

Pullback of diagrams gives exact fully faithful functors

```text
F_- : mod B -> mod A,    N |-> (N,N_ell,id,N(h)),
F_+ : mod B -> mod A,    N |-> (N,N_u,N(h),id).                (3.2)
```

Full faithfulness follows immediately from (2.3): the component at `x` is
forced to be `phi_ell` for `F_-` and `phi_u` for `F_+`.  Exactness is
pointwise.  Vector-space duality, together with `P -> P^op`, exchanges `F_-`
and `F_+`.

Thus two-port insertion is inverse, at the poset level, to either adjacent
contraction.  It is not inverse to induced-subposet restriction and it is not
covered by the extremal idempotent quotient `A/AeA`.

## 4. Exact contraction-fiber recurrences

Let `E_-` and `E_+` be the subsets of `ind A` in the images of `F_-` and
`F_+`.  Full faithfulness identifies each of them with `ind B`.  For
`C in L_Q(A)` and `D in L_S(A)` define the exact base states

```text
beta_-(C) = F_-^{-1}(C intersection E_-),
beta_+(D) = F_+^{-1}(D intersection E_+).                       (4.1)
```

Exactness shows that `beta_-(C)` is quotient-closed in `mod B` and
`beta_+(D)` is submodule-closed in `mod B`.  For example, a quotient in
`mod B` is carried by `F_-` to the corresponding quotient in `mod A`.

For a base state `beta`, define the outside-rank fiber polynomials

```text
Phi^-_Q(beta;t)
  = sum_{C in L_Q(A), beta_-(C)=beta} t^{|C outside E_-|},

Phi^+_S(beta;t)
  = sum_{D in L_S(A), beta_+(D)=beta} t^{|D outside E_+|}.       (4.2)
```

An empty fiber contributes zero.  Partitioning by (4.1) gives the tautological
but exact recurrences

```text
R_Q(A;q) = sum_{beta in L_Q(B)} q^{|beta|} Phi^-_Q(beta;q),
R_S(A;q) = sum_{beta in L_S(B)} q^{|beta|} Phi^+_S(beta;q).      (4.3)
```

The exact base-state statistic in (4.1) is the entire intersection subset,
not merely its cardinality.  The statistic tested below is then:

```text
base rank r = |beta|,
fiber degree j = number of selected indecomposables outside E_- or E_+.
                                                                    (4.4)
```

The most permissive same-rank aggregate comparison is

```text
A^-_{Q,r}(t) = sum_{beta in L_Q(B), |beta|=r} Phi^-_Q(beta;t),
A^+_{S,r}(t) = sum_{beta in L_S(B), |beta|=r} Phi^+_S(beta;t).  (4.5)
```

Equality in (4.5) for every `r` would turn (4.3) into a clean contraction
step.  A rank-preserving pairing of base states with equal individual fiber
polynomials would be a stronger sufficient statement.  Both statements fail
in the certificate below.

## 5. Fixed five-point obstruction

Take the poset with Hasse arrows

```text
0 -> 1,       0 -> 2,       0 -> 4,
1 -> 3,       2 -> 3,
```

and identify the two paths `0 -> 3`.  The point `x=1` has lower port `0` and
upper port `3`.  Deleting it leaves the hereditary-A4 poset

```text
0 < 2 < 3,       0 < 4.                                      (5.1)
```

The paired exact computation over `GF(2)` is:

- `experiments/incidence-op/two_port_contraction_fiber_obstruction.py`;
- `data/incidence-op/two_port_contraction_fiber_obstruction.json`;
- `results/incidence-op/two_port_contraction_fiber_obstruction.md`.

Run it at the repository root with

```text
bash tools/uv-run python experiments/incidence-op/two_port_contraction_fiber_obstruction.py
```

The script computes complete trace and joint-kernel Horn rules, so FAC means
quotients of arbitrary finite direct sums.  It independently computes both
the full algebra and the contracted hereditary algebra, rather than inferring
the base family from a rank count.  The checks give:

1. the full algebra has 18 indecomposables and 1,536 quotient-closed and 1,536
   submodule-closed states;
2. both full rank profiles are

```text
[1,5,15,34,62,97,134,166,187,192,180,154,120,85,54,30,14,5,1];
```

3. each contraction image has 10 indecomposables, and intersection with the
   lower quotient family or upper submodule family equals the independently
   computed A4 base family exactly;
4. both base profiles are

```text
[1,4,9,15,20,22,20,15,9,4,1];
```

5. the same-rank aggregates `A^-_{Q,r}(t)` and `A^+_{S,r}(t)` differ for
   every `r=0,...,10`;
6. more strongly, the multisets of individual fiber polynomials differ in
   every base rank, so no rank-preserving pairing repairs the response.

Already the unique rank-zero base states give

```text
A^-_{Q,0}(t) = 1 + 2t + 4t^2 + 4t^3 + 4t^4 + 2t^5 + t^6,
A^+_{S,0}(t) = 1 + 2t + 3t^2 + 2t^3 + t^4.                   (5.2)
```

Nevertheless, after weighting each base rank by `q^r` and specializing
`t=q`, the cross-rank differences in (4.5) mix to give the common full
profile above.  This is a mechanism obstruction, not an OP counterexample.

## 6. Consequence for the campaign

The positive result is the exact factorization-category/Morita-context model
and its dual pair of contraction embeddings.  It gives a canonical local
language for a dismantling step.

The negative result is sharper than failure of a chosen module bijection.
Even the aggregate response at a fixed contracted rank is not dual.  Therefore
the graded identity for `B` alone cannot drive the two-port induction.  Any
viable recurrence must enrich a contracted state by its attaching response to
the outside indecomposables: collective traces on the quotient side and joint
kernels on the submodule side, as in
`2026-07-12-1205-codex-extremal-deletion-theorem.md`.  Proving that the fully
mixed responses in (4.3) agree without an independent mechanism would be
target-strength.

## Proposed ledger changes

- Add `proved/agent`: a doubly-irreducible two-port insertion is the
  factorization category (2.2), equivalently the Morita-context algebra
  (2.6)--(2.7), and it has the dual exact contraction embeddings (3.2).
- Add `verified-computationally` in the fixed five-point `GF(2)` scope: the
  lower-Q and upper-S contraction fibers recover the exact A4 base families,
  but both their same-rank aggregate polynomials and their fiber-polynomial
  multisets differ in every base rank `0,...,10`; the full OP profile still
  agrees.
- Add to Dead ends: two-port dismantling does not yield an induction from the
  graded base profile without richer trace/joint-kernel attaching data.

