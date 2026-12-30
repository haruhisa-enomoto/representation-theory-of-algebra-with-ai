# Certificate (C11): at most one simple of infinite injective dimension

Date: 2026-08-01
Thread: gorenstein-symmetry-proof (stratum P-75, claim 83)
Status: verified-computationally, closed scope; 238 presentations over
two strata. The prune is cheap and correct but WEAK on the strongly
connected quivers, which are the frontier: it fires on both sides for
10 of the 238, and on the counterexample side for 13.

## What is being tested

Theorem P83-1 (claim 83(a)): if at most one simple RIGHT module has
infinite injective dimension, then `findim(A^op) < ∞`, so `A` is not a
GSC counterexample; the same on the left excludes `A^op`; full GSC needs
both. The input is the corollary attributed to Solberg in
Green--Psaroudakis--Solberg, *Reduction techniques for the finitistic
dimension*, arXiv:1808.03564, whose arXiv SOURCE is held in
`references/`:

> Let `Λ` be an Artin algebra and `e` an idempotent element. Then
> `findim Λ ≤ findim eΛe + sup{ id_Λ S | S simple Λ/ΛeΛ-module }`.

Take `e` = the sum of the vertices whose simple has infinite injective
dimension; the removed simples then have finite injective dimension, so
the supremum is finite, and `eΛe` is local or zero, where `findim = 0`
by claim 73(a).

Computation. `id(M) = pd(DM)` and `D` sends the simple right module at
`v` to the simple left module at `v`, so `id_A(S_v)` on the right equals
`pd_{A^op}(S_v)`. The test is a bounded `pd` run on the simples of each
side — the cheapest homological computation in the toolkit.

Direction of use: a bounded run PROVES finiteness; a run that hits the
bound counts as "not proved finite", so the prune can fail to fire but
never fires wrongly. It excludes candidates, it never produces one.

WHICH SIDE. Claim 63(d) is one-directional: under `id(_AA) < ∞` it needs
`findim(A^op) < ∞` to conclude `id(A_A) < ∞`. So only the run on the
simples of `A^op` excludes `A` itself; the run on `A` excludes `A^op`.
Full GSC for one algebra needs both. An earlier version of this file
counted the two sides as interchangeable and reported 164 proofs; the
correct figures are below.

Validation, both correct:

| algebra | simple `pd`, left / right | prune | truth |
| --- | --- | --- | --- |
| `kQ/rad²`, `1→2→3` | `(2,1,0)` / `(0,1,2)` | fires both ways | `gldim = 2` |
| `k[x]/(x³)` | `(∞)` / `(∞)` | fires both ways, `1 ≤ 1` | local, claim 73(b) |

## Exact scope

`C2L`, `K2R`, `L2A` over `GF(2)`, bound 6, dimension cap 120, both
sides, every simple.

| stratum | ideals | presentations |
| --- | --- | --- |
| Loewy 4 (the P-71 region) | `V + rad⁴`, `rad³ ≠ 0` | 103 |
| Loewy 3 (the P-68 region) | `V + rad³` | 135 |

The Loewy-4 run skips 32 of the 135 orbits because `rad³` is already
zero there — those are the P-68 cases and appear in the second row.

## Outcome

| outcome | Loewy 4 | Loewy 3 |
| --- | --- | --- |
| fires BOTH sides — GSC proved | 7 | 3 |
| fires on the counterexample side — excludes `A` | 9 | 4 |
| fires only on the other side — excludes `A^op` | 66 | 86 |
| fires on neither side | 28 | 46 |
| total | 103 | 135 |
| runtime | 39 s | 28 s |

By quiver at Loewy 4, which is the point:

| quiver | cases | both | excludes `A` | neither |
| --- | --- | --- | --- | --- |
| `L2A` (directed, closed by claim 81) | 69 | 5 | 5 | 0 |
| `C2L` (strongly connected) | 29 | 1 | 3 | 24 |
| `K2R` (strongly connected) | 5 | 1 | 1 | 4 |

- **The firings are concentrated on `L2A` and are one-sided there.** The
  reason is structural: `L2A` has a sink, so one simple is projective on
  one side, and a one-sided firing is exactly what that produces. Claim
  81 had already closed `L2A`.
- **On the strongly connected quivers the prune is weak**: 34
  presentations, both sides 2, counterexample side 4, neither 28. Its
  value on the frontier is the pruning row — a counterexample needs two
  simple right modules of infinite injective dimension — not the case
  count.
- The Loewy-3 run is a consistency check on a region Igusa--Todorov
  already closed. It is consistent: nothing here contradicts the
  `id(_AA) = ∞` proofs of P-68 and P-69, because GSC holds whenever both
  sides are infinite.

## Honest limits

- Bound 6, cap 120. A simple whose `pd` is finite but larger than 6 is
  counted as unresolved, so the true firing rate is at least what is
  reported.
- Three quivers, `GF(2)`, ideals of the form `V + rad^L` in degree two.
- The theorem is one-directional. It cannot produce a counterexample.

## Reproduce

```text
uv run python experiments/gorenstein-symmetry-proof/p75-simple-injective-dimension-prune.py \
  --quivers C2L,K2R,L2A --loewy 4 --bound 6 --dimension-cap 120 \
  --out data/gorenstein-symmetry-proof/p75-c11-loewy4-gf2.json
uv run python experiments/gorenstein-symmetry-proof/p75-simple-injective-dimension-prune.py \
  --quivers C2L,K2R,L2A --loewy 3 --bound 6 --dimension-cap 120 \
  --out data/gorenstein-symmetry-proof/p75-c11-loewy3-gf2.json
```

Engine: the Rust QPA port through its Python binding (`qpa-rust`).
