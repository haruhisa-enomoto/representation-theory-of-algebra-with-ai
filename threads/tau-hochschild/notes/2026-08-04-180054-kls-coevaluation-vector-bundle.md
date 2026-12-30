# KLS coevaluation cokernel has no `add(M)` summand

Date: 2026-08-04T18:00:54+09:00
Agent: codex

## Outcome

For the minimax twist `G=-18H+5 sum E_i`, the cokernel `C` of the first
three-map coevaluation

```text
P_q -> Fold(O)^3
```

has no nonzero direct summand in
`add(Lambda + Fold(O) + sum Fold(D_i) + Fold(F) + Fold(2F))`.
Consequently the expensive generic `add(M)` stripping step is unnecessary:
the dual module `D C` is the actual next non-add kernel in the left `q`-simple
resolution.

The proof is geometric and characteristic-free once a certain plane net is
base-point-free.  Exact `GF(41)` elimination certifies a nonempty
base-point-free locus, so the conclusion applies to general complex points as
used in the KLS construction.  This is a proved/agent conclusion supported by
the displayed exact finite-field certificate; it does not yet prove eventual
diagonal return.

## Geometric model

For the twisted tilting bundle, the summand corresponding to `q` is

```text
T_q = O_X(G+2H) = O_X(-D),
D = 16H - 5 sum E_i.
```

The complete linear system `H^0(X,O_X(D))` has dimension three.  Under derived
Morita equivalence, the image of the three-map coevaluation is the fold of the
evaluation map

```text
O_X(-D) -> O_X^3.
```

When `|D|` is base-point-free, its cokernel `V` is a rank-two vector bundle:

```text
0 -> O_X(-D) -> O_X^3 -> V -> 0.
```

The recorded Lambda-module `C`, with dimension vector

```text
(414,127,127,127,127,127,127,127,127,127,127,60,8),
```

is the fold of a minimal `Gamma`-projective complex representing `V`.

## Base-point-free certificate

The program
[`../../../experiments/tau-hochschild/kls-instance/basepoint_probe.py`](../../../experiments/tau-hochschild/kls-instance/basepoint_probe.py)
constructs the three degree-16 forms with multiplicity at least five at the ten
recorded points.  It then performs two exact checks over `GF(41)`:

1. Singular saturates their common ideal successively by the ten point ideals
   and then by the irrelevant ideal.  The final standard basis is `1`, so there
   is no common projective zero away from the ten prescribed points, even over
   the algebraic closure.
2. At each prescribed point, the gcd of the three order-five binary leading
   jets has degree zero.  Thus the strict transforms have no common point on
   any exceptional divisor.

The exact output is:

```text
net_dimension=3
exceptional_jet_gcd_degrees=[0,0,0,0,0,0,0,0,0,0]
FINAL_STANDARD_BASIS
1
FINAL_DIMENSION
-1
```

Run:

```text
UV_CACHE_DIR=/tmp/homological-uv-cache uv run python \
  experiments/tau-hochschild/kls-instance/basepoint_probe.py
```

The run used Singular 4.2.1 and the Python environment recorded by the project.
Base-point-freeness in this family is open in the point parameters.  The
finite-field witness shows that this open condition is nonempty in the
integral parameter space, hence its generic characteristic-zero fiber is
nonempty; intersecting with Krah's general-point locus proves the required
statement for general complex points.

## Excluding the exceptional folds

From the exact sequence,

```text
rank(V)=2,  c_1(V)=D,  c_2(V)=D^2=16^2-10*5^2=6.
```

Suppose `Fold(L)` for one of Krah's thirteen exceptional line bundles were a
direct summand of `Fold(V)`.  Full faithfulness of folding identifies split
maps with maps in the orbit category.  Since both `L` and `V` are sheaves,
negative Ext groups vanish; the degree-zero component of a splitting in the
orbit category is therefore an ordinary splitting of vector bundles.  Thus
`V=L+L'` for a line bundle `L'`, and necessarily

```text
c_2(V) = L . (D-L).
```

For the thirteen possibilities this intersection is

```text
L=O:       0
L=D_i:     0       (each i)
L=F:      -5
L=2F:    -12.
```

None equals `6`.  Hence no `Fold(L_i)` is a summand of `C`.

## Excluding projective Lambda summands

The minimal `Gamma` resolution representing `O` has terms

```text
degree 0: P_h^12 + P_q^3
degree 1: sum_i P_{e_i}^5
degree 2: P_o^36.
```

Three copies followed by the rank-one `P_q` cancellation give the complex for
`V`:

```text
degree 0: P_h^36 + P_q^8
degree 1: sum_i P_{e_i}^15
degree 2: P_o^108.
```

Every differential entry remains radical: the original resolution is minimal,
and the cancelled `P_q` has no adjacent-degree `P_q` partner.  The fold is
therefore a minimal one-periodic projective complex.  A projective Lambda
summand would be a contractible one-periodic summand and would require an
invertible differential block, which is impossible.  Thus `C` has no
projective Lambda summand either.

## Next step

The next minimal left approximation is now a geometric operation on `V`, not a
large-module decomposition problem.  Compute the right mutations of `V`
through `D_1,...,D_10,F,2F`, or equivalently the maps from `C` to the later
folds, and then test whether the resulting relative syzygy tail returns to the
`q` component infinitely often.

## Canonical implications

- Remove `add(M)` stripping of the 1,752-dimensional coevaluation cokernel as
  a computational blocker: the stripped cokernel is `C` itself.
- Replace the next brute-force QPA approximation by the bounded
  `Gamma`-complex/right-mutation calculation.
