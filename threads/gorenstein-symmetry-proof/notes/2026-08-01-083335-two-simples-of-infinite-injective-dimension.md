# A counterexample needs two simples of infinite injective dimension

Date: 2026-08-01T08:33:35+09:00 (OS clock)
Thread: gorenstein-symmetry-proof, stratum P-75 (theory + computation)
Status: §1 a theorem on a PRIMARY-held literature input; §2 the
certificate; §3 what it closes, measured; §4 the frontier

## 0. The input, and its audit level

Green--Psaroudakis--Solberg, *Reduction techniques for the finitistic
dimension*, arXiv:1808.03564. The arXiv SOURCE is now held at
`references/items/arxiv/1808.03564v1/source/arxiv-source.tex`, so this is
a primary-level audit, not a secondary quote. Two results are used, both
transcribed verbatim from that source.

Theorem A (arrow removal):

> Let `Λ = kQ/I` be an admissible quotient of a path algebra `kQ` over a
> field `k`. Let `a : v_e → v_f` be an arrow in `Q` and define
> `Γ = Λ/⟨ā⟩` the arrow removal. … (ii) If the arrow `a` does not occur
> in a set of minimal generators of `I` in `kQ`, then `findim Λ < ∞` if
> and only if `findim Γ < ∞`.

Corollary (attributed there to Solberg), the one this note uses:

> Let `Λ` be an Artin algebra and `e` an idempotent element. Then
> `findim Λ ≤ findim eΛe + sup{ id_Λ S | S simple Λ/ΛeΛ-module }`.

No algebraic closedness and no finiteness assumption on the field: the
corollary is stated for any artin algebra. (The introduction's Theorem B
is the same inequality stated over an algebraically closed field.)

## 1. Theorem P83-1

> Let `A` be an artin algebra. If AT MOST ONE simple RIGHT `A`-module
> has infinite injective dimension, then `findim(A^op) < ∞`, so
> `id(_AA) < ∞ ⟹ id(A_A) < ∞` and `A` is NOT a GSC counterexample. The
> same hypothesis on the left simples gives `findim(A) < ∞` and the
> reverse implication. Full GSC needs both.

*Proof.* Work on the side whose simples are being tested. Let `U` be the
set of vertices whose simple has finite injective dimension and put
`e = Σ_{v ∉ U} e_v`, so that the simples of `Λ/ΛeΛ` are exactly the
`S_v` with `v ∈ U`. The corollary gives

```text
findim  ≤  findim eΛe  +  max_{v ∈ U} id(S_v),
```

and the second term is finite by the choice of `U`. By hypothesis `e` is
a sum of at most one primitive idempotent, so `eΛe` is zero or local; a
local artin algebra has `findim = 0` (claim 73(a)). Hence `findim < ∞`
on that side, and claim 63(d) applies. ∎

**Read the sides carefully.** Claim 63(d) is one-directional: under
`id(_AA) = n < ∞` it needs `findim(A^op) < ∞` — the RIGHT-module
finitistic dimension — to conclude `id(A_A) < ∞`. The left-module
finitistic dimension is no help there, and claim 63(a) already gives
`findim(A) ≤ n` for free under the same hypothesis. So for the
counterexample hunt only the RIGHT side of the test matters; the left
side excludes `A^op` instead, which is a different algebra of the
stratum. An earlier draft of this note read the two sides as
interchangeable. They are not.

More is true, with the same proof and no extra work:

> `A` satisfies GSC as soon as the CORNER ALGEBRA on the vertices whose
> simples have infinite injective dimension has finite finitistic
> dimension.

So every known finite-findim class — local, Nakayama, monomial,
`rad³ = 0`, at most three radical layers of infinite `pd`,
representation-finite, syzygy-finite, `gldim < ∞`, directed (claim 81),
all strongly connected blocks finite (claim 82) — can be applied to that
corner instead of to `A`.

Corollary P83-2 (pruning row):

> A GSC counterexample has at least TWO simple RIGHT modules of infinite
> injective dimension — equivalently, at least two simple LEFT modules
> of infinite projective dimension.

On two vertices that means BOTH. A quiver with a source has a simple
projective right module, hence a finite value there, so a counterexample
quiver has no source — one more reason it must be strongly connected,
now proved a second way.

## 2. The certificate (C11), and why it is cheap

For a right module `M`, `id(M) = pd(DM)`, and the duality `D` carries
the simple right module at `v` to the simple left module at `v`. So

```text
id_A(S_v)  as a right module  =  pd_{A^op}(S_v).
```

The test is therefore a bounded `pd` run on each simple of each side —
the cheapest homological computation in the toolkit, and much cheaper
than the bounded injective-dimension runs the thread has been using.

> **(C11)** Run the bounded `pd` test on all `r` simples of `A^op`. If
> at least `r - 1` are PROVED to have finite `pd`, then `findim(A^op) <
> ∞` and `A` is excluded as a counterexample. The same run on `A`
> excludes `A^op`. Both firing proves GSC for `A`.

Direction of use: a bounded run PROVES finiteness. A run that hits the
bound is counted as "not proved finite", which can only make the prune
FAIL to fire. It never fires wrongly. It is one-directional in the other
sense too: it excludes candidates, it never produces one.

Validation on two algebras with known answers: `kQ/rad²` on `1→2→3` has
simple `pd` `(2,1,0)` on both sides, all finite, so it fires both ways —
correct, the global dimension is 2. `k[x]/(x³)` has one simple of
infinite `pd`, `1 ≤ 1`, fires both ways — correct, it is local, and
claim 73(b) already closed the local world.

## 3. What it closes, measured — and how weak it is on the frontier

Bound 6, cap 120, quivers `C2L`, `K2R`, `L2A` over `GF(2)`, both sides.

| outcome | Loewy 4 (`V + rad⁴`) | Loewy 3 (`V + rad³`) |
| --- | --- | --- |
| fires BOTH sides — GSC proved | 7 | 3 |
| fires on the counterexample side (excludes `A`) | 9 | 4 |
| fires only on the other side (excludes `A^op`) | 66 | 86 |
| fires on neither | 28 | 46 |
| total | 103 | 135 |
| runtime | 39 s | 28 s |

The firings are concentrated on `L2A`, and they are one-sided there. The
reason is structural: `L2A` has a sink, so one simple is projective on
one side, which is exactly what a one-sided firing detects — and claim
81 had already closed `L2A` for a related reason. Restricted to the two
STRONGLY CONNECTED quivers at Loewy 4, 34 presentations on `C2L` and
`K2R`:

| outcome | count |
| --- | --- |
| fires BOTH sides | 2 |
| excludes `A` as a counterexample | 4 |
| fires on neither side | 28 |

So (C11) is cheap, correct, and WEAK where it matters. Its value on the
frontier is the pruning row of §1, not the case count.

The Loewy-3 run is a consistency check on a region Igusa--Todorov
already closed, and it is consistent: nothing here contradicts the
`id(_AA) = ∞` proofs of P-68 and P-69, since GSC holds when both sides
are infinite.

## 4. The frontier

On two vertices the row says a counterexample needs BOTH simple right
modules to have infinite injective dimension. Every presentation with a
source is excluded by proof.

What is still open: strongly connected quivers with parallel paths
(`C2L`, `K2R`, `K22`, …), Loewy-4 ideals `V + W + rad⁴` with `W` in
degree three strictly larger than the forced `Q_1·V + V·Q_1`, and all
fields other than `GF(2)`.

Also unused so far: Theorem A above (arrow removal). It does not apply
to the Loewy-truncated strata this thread runs, because `rad^L ⊆ I`
forces long paths through every arrow into any minimal generating set.
It becomes usable on ideals that are not Loewy truncations, which is a
reason to move off `V + rad^L` presentations.
