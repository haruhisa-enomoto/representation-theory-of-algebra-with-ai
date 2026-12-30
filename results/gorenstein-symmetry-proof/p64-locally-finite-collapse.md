# The Ringel--Zhang family collapses over every prime field tested

Date: 2026-08-01
Thread: gorenstein-symmetry-proof (stratum P-64, claim 72)
Status: verified-computationally, closed scope; 157/157 cases, 0
witnesses, 0 undecided

## What was computed

For the Ringel--Zhang algebra

```text
Lambda(q) = k<x,y,z>/(x^2, y^2, z^2, yz, xy+q*yx, zx-xz, zy-xz)
```

and its three-dimensional modules `M(alpha)` (arXiv:1808.01809v2,
section 6.1), over `k = GF(p)`:

- the minimal syzygy orbit of `M(alpha)`, followed until it repeats or
  the dimension cap is met;
- `Ext^1(Omega^j M(alpha), Lambda)` along that orbit;
- `ker phi` for the biduality map `phi : M(alpha) -> M(alpha)**`.

A **witness** is a module that is semi-Gorenstein-projective and not
torsionless — the shape Ringel--Zhang produce when `o(q) = infinity`.

## Exact scope

Every pair `(q, alpha)` in `GF(p)^* x GF(p)^*`, for
`p in {2, 3, 5, 7, 11}`. That is the complete parameter space of the
family over these fields:

| field | cases | witnesses | undetermined |
| --- | --- | --- | --- |
| `GF(2)` | 1 | 0 | 0 |
| `GF(3)` | 4 | 0 | 0 |
| `GF(5)` | 16 | 0 | 0 |
| `GF(7)` | 36 | 0 | 0 |
| `GF(11)` | 100 | 0 | 0 |
| total | 157 | 0 | 0 |

## Outcome

A clean dichotomy, with no case left undecided:

- `alpha` not in `<q>` (58 cases): the orbit stays three-dimensional
  and is periodic of period `o(q)`, every `Ext^1` vanishes and
  `ker phi = 0`. Gorenstein-projective. This is Ringel--Zhang's
  Addendum (source line 221) with the period exhibited.
- `alpha` in `<q>` (99 cases): the orbit reaches the exceptional
  parameter `alpha = 1`, where the shift rule `Omega M(alpha) = M(q*alpha)`
  breaks; dimensions then grow `3, 9, 21, 45, 93, ...` and `Ext^1`
  becomes nonzero. Not semi-Gorenstein-projective. (76 of these are
  still torsionless, 23 are not.)

Completeness of the verdicts: a "yes" verdict is decided by a full
syzygy period, so it holds in all degrees, not just the computed
prefix; a "no" verdict is decided by a single nonzero `Ext^1`. 91
orbits were stopped at the dimension cap 48, but all of those had
already produced a nonzero `Ext^1`; the cap never decided a verdict.

## Reproduce

```text
uv run python experiments/gorenstein-symmetry-proof/p64-locally-finite-field-collapse.py \
  --primes 2 3 5 7 11 \
  --out data/gorenstein-symmetry-proof/p64-locally-finite-collapse.json
```

Engine: the Rust QPA port through its Python binding (`qpa-rust`).
Runtime: under two minutes for the whole stratum.

## What it does and does not show

It shows that the only known source of semi-Gorenstein-projective
non-torsionless modules produces none over a prime field, and it
exhibits the mechanism: finite multiplicative order of `q` makes the
parameter orbit finite, and a periodic semi-Gorenstein-projective
module is Gorenstein-projective (Lemma P64-4).

It does not show that no such module exists over a finite field. See
Corollary P64-6 for what a counterexample would have to look like, and
Corollary P64-10 for why the finite-field case is the whole
algebraically closed characteristic-`p` case.
