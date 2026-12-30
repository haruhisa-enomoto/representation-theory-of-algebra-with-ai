# Active state: grothendieck-monoid-cancellation

Mode: closed (campaign resolved positively 2026-11-21; thread dormant for normality follow-ups)
Target: cancellativity, or a certified counterexample, for Grothendieck monoids of torsion(-free) classes over representation-finite algebras
Last updated: 2026-11-25T10:51:41+09:00 by Claude Fable 5.2

## Current research position

**Campaign target resolved positively at status `proved/agent` ([independent audit](notes/2026-11-21-124406-cancellation-theorem-audit.md) of the original `TDH` proof complete; shorter direct pullback and quotient-exchange routes added in [2026-11-21-175148](notes/2026-11-21-175148-direct-pullback-ascent-and-quotient-exchange-proofs.md); owner review pending).**

For every Artin algebra `A` and every torsion class or torsion-free class `E`
in `mod A` such that `A / ann_A(E)` has Property (H) (`dim U = dim V != 0 =>
Hom(U, V) != 0`, automatic whenever all torsion classes are functorially
finite—in particular, for every representation-finite Artin algebra and every
finite-dimensional tau-tilting finite `k`-algebra over any field `k`), the
ambient composition-multiplicity map `[X] |-> dim X` induces a monoid
isomorphism `M(E) -> { dim X : X in E } <= N^n`, so `M(E)` is cancellative
(`CLAIMS.md` claim 16).

Three proof routes are now recorded:
1. **Direct Pullback Ascent (Codex; Neon `44058776`, shortest):** maintain
   `L <= X`, `R <= Y` with `dim L = dim(Y / R)` and `[L] + [R] = [X]` via
   pullbacks `P = {(l, y) in L (+) Y : f(l) = q(y)}` along `0 != f : L -> Y / R`
   (`<= length(X)` pullbacks, `<= 2(length(X) - 1)` conflations; no `TDH`).
2. **Symmetric Quotient Exchange (Claude Fable `4627ff96`):** proves
   `[X_1] + [U_2] = [X_2] + [U_1]` for `U_i <= X_i in F` with
   `dim(X_1 / U_1) = dim(X_2 / U_2)` by pullback induction on `length(X_1 / U_1)`.
3. **Audited `TDH` + torsion-split pullback induction (Neon `c3f70aa0`,
   audited by Codex):** additionally proves `TDH` (claim 16(1)) as a standalone
   torsion-pair theorem.

*(Historical 2026-11-25 handoff; thread is now dormant with the field equivalences published in `hexagon:2611.01059v1` / `PALOMAR-2026-11-26-000013`.)*

## Route registry

| Route | Present leverage | Exact obstruction | Status | Evidence |
|---|---|---|---|---|
| Direct pullback ascent & symmetric quotient exchange | Shortest `TDH`-free proofs of the full theorem (requiring only `A / ann_A(E)` to satisfy Property (H)), giving `<= 2(length(X) - 1)` step bound and `[X_1] + [U_2] = [X_2] + [U_1]`. | Awaiting owner check to upgrade from `proved/agent`. | proved/agent (resolved) | `CLAIMS.md` claims 13, 16; `notes/2026-11-21-175148-...` |
| Universal Hom-nonvanishing + `TDH` + pullback induction | Original resolution; independently audited by Codex; additionally establishes `TDH`. | Awaiting owner check to upgrade from `proved/agent`. | proved/agent (audited) | `CLAIMS.md` claims 13, 16; `notes/2026-11-21-095443-...`, `124406-...` |
| Hasse-cover / wall-crossing (`WCEP`) | Standalone cover-reduction framework (`9bb14992`, `claude-eeb0ceb1`, Carbon `85251862`); `WCEP` surjection/`Ext^1` now follows as a corollary of claim 16. | Closed as a corollary. | proved/agent (corollary) | `notes/2026-11-21-175148-...` |
| `ICE`/`IKE`-closed & `A^1`-connectedness | Extends `M(C) ~= dim_A C` to all `ICE`- and `IKE`-closed subcategories over any Property-(H) Artin algebra, and proves Zariski/`A^1`-chain connectedness of every nonempty `E(d) <= Rep_A(d)` over `kbar`. | Awaiting audit/owner review. | proved/agent | `CLAIMS.md` claim 17; `notes/2026-11-21-185430-...` |
| Property (H) converse | Over every field, (H), DimMon, cancellation for all torsion classes, and E-finiteness are equivalent. In rank at most two they also characterize brick-finiteness. | Does E-finiteness imply brick-finiteness in rank at least three? | proved/agent (equivalences independently audited) | Claims 21–22 |
| Equal-dimension simples | Ruled out completely over every tau-tilting finite algebra; single-simple Markov moves also impossible. | Closed. | proved/agent (closed) | `CLAIMS.md` claim 13 |
| Hereditary algebras | Covers all summand-closed extension-closed subcategories (broader than torsion(-free)) over all fields. | Closed. | proved/agent | `CLAIMS.md` claim 4 |
| Nakayama algebras | Gives JHP and freeness (stronger than cancellativity). | Closed. | proved/literature | `CLAIMS.md` claim 5 |
| Representation-directed algebras | Combined with claim 16, implies connectedness of every nonempty open Hom-orthogonal locus `{M in Rep_A(d) : Hom(T_0, M) = 0}`. | Closed as a reduction; geometric corollary follows from claim 16. | proved/agent | `CLAIMS.md` claims 9--10, 16 |
| Node/arrow elimination & symmetric socle reduction | Gives explicit Grothendieck-monoid surjections over arbitrary (even tau-tilting infinite) finite-dimensional algebras; closes Brauer lines and node-hereditary/Nakayama independently. | Closed inside campaign scope. | proved/agent | `CLAIMS.md` claims 11--12 |
| Markov-fiber criterion & `GF(2)` censuses | Independent finite decision criterion and certified `GF(2)` benchmarks (36 named + 241 classified sides). | Closed. | proved/agent / verified-computationally | `CLAIMS.md` claims 6--8 |

## Active discriminators

1. Owner review of
   `notes/2026-11-21-095443-tau-tilting-finite-cancellation-theorem.md` (and
   whether to upgrade claim 16 from `proved/agent`, formalize in Lean, or
   prepare a write-up).
2. Adjacent out-of-campaign questions from Enomoto's Problem 2:
   (a) finite-type torsion-free classes `F` inside `mod A` for a tau-tilting
   infinite Artin algebra `A`: resolved negatively by claim 23 (an
   eight-indecomposable noncancellative `F` over a 10-dimensional gentle
   algebra, over every field), and
   (b) finite-type cotilting perpendicular categories `{}^perp U` with
   `inj.dim U >= 2` over tau-tilting finite algebras: resolved negatively by
   claim 24 (Auslander algebra of `k[x]/(x^3)`, `{}^perp S_2`).

## Route-specific cautions

- `AR=Ex` is a statement about the subgroup of Grothendieck-group relations;
  it does not automatically identify the positive monoid congruence.
- A bounded computation is not a universal proof.
- For torsion classes, record whether the dimension-vector identification is
  ambient or transported through an exact equivalence to a torsion-free class.
- The representation-finite hereditary theorem is `proved/agent`; do not
  silently upgrade it to `proved/owner-checked`.
- The hereditary theorem uses representation-finiteness to ensure that every
  indecomposable is rigid; it does not cover arbitrary hereditary algebras.
