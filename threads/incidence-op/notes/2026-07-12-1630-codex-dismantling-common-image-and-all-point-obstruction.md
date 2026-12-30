Date: 2026-07-12 16:30 JST
Agent: codex
Type: proof

# Dismantling at a doubly irreducible point: the common image shadow and an all-point obstruction

## Outcome

Let `x` be a doubly irreducible point of a finite poset, with lower port
`ell`, upper port `u`, and put

```text
A=I_k(P),       B=I_k(P\{x}),       h=(ell<=u) in B.
```

The factorization model from
`2026-07-12-1520-codex-two-port-factorization-obstruction.md` has a third
canonical copy of `mod B`, in addition to the lower and upper contraction
copies:

```text
F_im(N)=(N, im N(h), N_ell ->> im N(h) >-> N_u).          (0.1)
```

This functor is additive and fully faithful.  Although it is not exact, it
preserves and reflects every monomorphism and every epimorphism.  Therefore
intersection with its indecomposable image gives **surjective** base maps

```text
L_Q(A) ->> L_Q(B),             L_S(A) ->> L_S(B).          (0.2)
```

Thus (0.1) is the strongest canonical way found to put the Q and S
dismantling recurrences over one common copy of the deleted category.  It
does not repair the induction.  In the five-point diamond-plus-leaf example,
the common-image fibers recover all 120 base states on both sides, but their
same-base-rank aggregate polynomials differ in every nonzero base rank
`1,...,10`.

More decisively, the asymmetric seven-point E8-grid deletion has three, and
only three, doubly irreducible points.  For **every one** of them, the
lower-Q and upper-S contraction fibers recover the complete independently
computed base closure families, but their same-rank aggregate polynomials
differ at **every** base rank, including rank zero.  The three deleted bases
have respectively

```text
27, 28, 29 indecomposables
17,280, 23,040, 28,920 Q states (and the same S counts),
```

and each insertion has exactly five indecomposables outside

```text
im F_- union im F_+ union {S_x}.                            (0.3)
```

Nevertheless the full seven-point algebra has the already certified common
graded profile with 47 indecomposables and 1,059,840 states.  Hence even an
OP-positive finite-type incidence algebra need not have a single
"locally balanced" dismantling point.  Choosing the best point, or using all
possible points, cannot turn vertex-minimality plus the base OP identity into
a rankwise fiber induction.

No OP or weak-OP counterexample was found.  Arbitrary two-port insertion is
not proved to preserve weak OP.  The exact remaining diagonal cancellation
is target-strength, so it is not promoted as a minimal-counterexample
reduction.

## 1. The common image functor

Recall that an `A`-module is a tuple

```text
(N,V,a,b),       ba=N(h),                                  (1.1)
```

with `N in mod B`, `a:N_ell->V`, and `b:V->N_u`.  Define

```text
F_0=F_im,
F_0(N)=(N, im N(h), bar h, iota).                          (1.2)
```

For a `B`-map `phi:N->N'`, naturality for `h` gives

```text
phi_u(im N(h)) subset im N'(h),                            (1.3)
```

so restriction of `phi_u` defines the component at `x`.  Conversely, a
morphism between the two factorizations in (1.2) has its component at `x`
forced by its old component `phi`; hence

```text
Hom_A(F_0N,F_0N') = Hom_B(N,N').                           (1.4)
```

This proves full faithfulness and, in particular, preservation of
indecomposability.

If `phi` is monic, its restriction in (1.3) is monic.  If it is epic and
`y=N'(h)(v')`, lift `v'` through the epic map `phi_ell`; naturality then
writes `y` as the image under `phi_u` of an element of `im N(h)`.  Thus the
map on images is epic.  Since all old components of `F_0(phi)` are the
components of `phi`, the functor also reflects monomorphisms and
epimorphisms.  It need not preserve the middle exactness of a short exact
sequence, because taking an image of a linear map is not an exact functor.

The three canonical shadows fit into natural exact sequences

```text
0 -> S_x^(dim ker N(h)) -> F_-(N) -> F_0(N) -> 0,
0 -> F_0(N) -> F_+(N) -> S_x^(dim coker N(h)) -> 0.         (1.5)
```

Thus `F_0` is literally the image between the two contraction lifts, not an
ad hoc third embedding.

## 2. Surjectivity on both closure systems

For `C in L_Q(A)` set

```text
beta_0^Q(C)={N in ind B : F_0(N) in C}.                    (2.1)
```

If a direct sum of members of (2.1) maps epically to `N`, applying `F_0`
gives an epimorphism in `mod A`; quotient closure of `C` then puts `F_0(N)`
in `C`.  Hence `beta_0^Q(C) in L_Q(B)`.

Conversely, take `D in L_Q(B)` and let `C` be the complete quotient closure
in `mod A` of `F_0(D)`.  If `F_0(N) in C`, there is an epimorphism

```text
F_0(D_1 direct-sum ... direct-sum D_r) ->> F_0(N),          (2.2)
```

with `D_i in D`.  Fullness identifies (2.2) with a `B`-map, and reflection
of epimorphisms makes it epic.  Thus `N in D`.  It follows that

```text
beta_0^Q(C)=D.                                             (2.3)
```

The monomorphism argument is dual and proves surjectivity on `L_S`.  Notice
that (2.3) includes generation by arbitrary direct sums.

Writing the outside-rank fiber polynomials over these common base maps gives
exact recurrences

```text
R_Q(A;q)=sum_(D in L_Q(B)) q^|D| Psi_Q(D;q),
R_S(A;q)=sum_(E in L_S(B)) q^|E| Psi_S(E;q).                (2.4)
```

Unlike the lower-Q/upper-S comparison, (2.4) uses the same embedded
indecomposable coordinates on both sides.  Its failure below therefore does
not come from choosing two visibly different contraction copies.

## 3. Five-point common-image obstruction

Use the poset

```text
0<1<3,       0<2<3,       0<4,
```

with `x=1`, `ell=0`, and `u=3`.  The deleted category is hereditary `A4`
with ten indecomposables and 120 closed states on each side.  Exact `GF(2)`
Horn enumeration verifies that the `F_0` intersections in (2.1) are the
whole base families.

The rank-zero aggregate happens to agree:

```text
Psi_Q(rank 0;t)=Psi_S(rank 0;t)=1+t+t^2.                   (3.1)
```

For every base rank `1,...,10`, however, the aggregate Q and S fiber
polynomials differ.  Thus replacing `F_-` and `F_+` by their common image
repairs only the first row of the earlier obstruction, not the induction.
After diagonal specialization the cross-rank mass transport still yields
the common full profile.

## 4. The all-point E8 obstruction

Take

```text
P=([2] x [4]) minus {(0,2)}
```

in the point order

```text
(0,0),(0,1),(0,3),(1,0),(1,1),(1,2),(1,3).
```

Its doubly irreducible points, with lower and upper ports, are exactly

```text
x=(0,3):  (0,1), (1,3);
x=(1,0):  (0,0), (1,1);
x=(1,2):  (1,1), (1,3).                                  (4.1)
```

For each point, exact enumeration gives:

| `x` | `|ind B|` | `|L_Q(B)|=|L_S(B)|` | `|im F_- cap im F_+|` | heart size (0.3) | differing base ranks |
|---|---:|---:|---:|---:|---|
| `(0,3)` | 27 | 17,280 | 13 | 5 | every `0,...,27` |
| `(1,0)` | 28 | 23,040 | 15 | 5 | every `0,...,28` |
| `(1,2)` | 29 | 28,920 | 17 | 5 | every `0,...,29` |

In all six base checks (Q and S at each point), the intersection family is
equal as an exact set of bitmasks to the independently enumerated base
family, not merely equal in cardinality.  The first rows already show the
three different directions of the imbalance:

```text
x=(0,3): Q 1+2t+3t^2+3t^3+2t^4+t^5,
          S 1+2t+3t^2+4t^3+4t^4+3t^5+2t^6+t^7;

x=(1,0): Q 1+2t+3t^2+4t^3+4t^4+3t^5+2t^6+t^7,
          S 1+2t+3t^2+2t^3+t^4;

x=(1,2): Q 1+2t+2t^2+t^3,
          S 1+2t+3t^2+4t^3+4t^4+4t^5+3t^6+2t^7+t^8.       (4.2)
```

Yet every bivariate difference vanishes on the diagonal because the full
graded profiles agree.  Thus cancellation migrates across base ranks at all
three possible dismantling steps.  There is no locally balanced point to
select.

## 5. Minimal-counterexample verdict

Suppose `P` were vertex-minimal among finite-type incidence OP (or weak-OP)
counterexamples.  Dismantlability supplies a point `x` as above, and Loupias
subtraction makes `B=I(P\{x})` finite type; minimality gives OP (respectively
weak OP) for `B`.  Formula (2.4) is then an exact common-base recurrence.

What minimality does **not** give is any control of the marked fiber
functions `Psi_Q,Psi_S`.  The E8 calculation proves that the tempting extra
claim

```text
some dismantling point has equal same-rank aggregate fibers               (5.1)
```

is false even for an OP-positive algebra, and false simultaneously at all
available points.  The five-point calculation proves that passing to the
common image (0.1) does not repair (5.1).  Therefore an imbalance of local
fibers is not a restrictive hard-core signature of a counterexample.

The only universally valid condition left by (2.4) is failure of the full
diagonal aggregate.  That condition is exactly the target and is not a
legitimate reduction under the campaign's equivalent-gap rule.  Consequently
this route yields a sharp obstruction, but no impossible minimal hard core
and no preservation theorem for arbitrary two-port insertion.

## 6. Durable certificate

The paired artifacts are

```text
experiments/incidence-op/dismantling_all_fiber_obstruction.py
data/incidence-op/dismantling_all_fiber_obstruction.json
results/incidence-op/dismantling_all_fiber_obstruction.md
```

Run at repository root with

```text
bash tools/uv-run python \
  experiments/incidence-op/dismantling_all_fiber_obstruction.py
```

The script recomputes QPA modules and all Hom-image Horn rules over `GF(2)`;
FAC uses traces from arbitrary finite direct sums and SUB uses complete joint
kernels.  It enumerates the full E8 Q/S families, independently enumerates
every deleted base family, and records the exact profiles, row-zero fibers,
heart dimension vectors, and SHA-256 hashes of all bivariate matrices.

## Proposed ledger changes

- Add `proved/agent`: the common-image functor (0.1) is additive fully
  faithful, preserves and reflects monomorphisms and epimorphisms, and gives
  the surjective common-base maps (0.2), with exact sequences (1.5).
- Add `verified-computationally` over `GF(2)`: in the five-point fixed
  specimen, the common-image fibers recover all 120 base states but differ
  at every nonzero base rank.
- Add `verified-computationally` over `GF(2)`: at all three doubly
  irreducible points of the fixed asymmetric E8 deletion, exact lower-Q and
  upper-S base intersections recover the complete base families, each
  two-port heart has five indecomposables, and same-rank aggregate fibers
  differ at every base rank; full graded OP remains true.
- Add to Dead ends: dismantlability does not guarantee a locally balanced
  deletion point, even after considering every possible point or replacing
  the two contraction copies by the canonical common-image copy.  The
  remaining diagonal cancellation is target-strength.
- Keep graded and weak Incidence OP open; no counterexample was found.
