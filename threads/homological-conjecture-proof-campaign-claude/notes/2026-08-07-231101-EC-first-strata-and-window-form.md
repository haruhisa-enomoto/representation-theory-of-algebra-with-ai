# EC round 1: monomial stratum closed; the symmetric finite-window form

Date: 2026-08-07T23:11:01+09:00
Agent: claude

Target: `EC_all` (census claim 36).  Working form: syzygy-top
recurrence (round-29 grounding lemma).

## Stratum 1 (proved/agent, trivial): radical square zero

Over `A = kQ/J²`, syzygies of simples are semisimple and
`Ω^i S_v = ⊕_w (#paths v→w of length i)·S_w`.  A loop at `v` supplies
a length-`i` path `v→v` for every `i`, so `Ext^i(S_v,S_v) ≠ 0` for
ALL `i`.  EC holds with the strong (no-gap) conclusion.

## Stratum 2 (proved/agent via Bardzell): monomial algebras

Let `A = kQ/I` be monomial, `x` a loop at `v` with `Ext¹(S_v,S_v)≠0`.
Since `A` is finite-dimensional, some pure power lies in `I`; the
minimal one, `x^t`, is then a MINIMAL monomial generator (its proper
subpaths `x^s` survive in `A`).  In Bardzell's minimal resolution of
`S_v` the associated-path basis contains the pure overlap tower of
`x^t` (`AP(2j) ∋ x^{jt}`, `AP(2j+1) ∋ x^{jt+1}`), every element of
which starts and ends at `v`.  Since the associated paths of degree
`i` form a basis of `Ext^i(S_v, ⊕S)` and these contribute to the
`S_v`-column, `Ext^i(S_v, S_v) ≠ 0` for ALL `i >= 0`.  EC holds for
every monomial algebra, again with no gaps.  (Literature dependency:
Bardzell, "The alternating behavior of monomial algebras", J. Algebra
188 (1997); fetch and file next session.)

Both closed strata support a stronger working hypothesis: where EC is
provable, the conclusion so far is `Ext^i(S,S) ≠ 0` for all `i`, not
just infinitely many.  The conjectured gap phenomenon has no known
witness in these classes — the difficulty is genuinely in non-monomial
cancellation.

## The symmetric finite-window form (proved/agent)

Let `A` be symmetric, `S` simple nonprojective with
`Ext^i(S,S) = 0` for all `i >= N`.  Tate duality
(`\widehat{Ext}^i(S,S)* ≅ \widehat{Ext}^{-1-i}(S,S)`, `ν = id`) kills
the degrees `<= -1-N` as well, so the Tate window of `S` is FINITE and
contained in `[-N, N-1]`; it always contains `{0, -1}` (identity and
its dual), and if `Ext¹(S,S) ≠ 0` also `{1, -2}`.  Hence

```text
EC(symmetric A) <=> no simple module has a finite Tate window
                    containing degree 1,
```

and a counterexample's window contains `{-2,-1,0,1}` — strictly more
nonvanishing mass than the `{-1,0}`-window of the TC2 wall.  This is
NOT the parked GBC route: the extra mass at `{1,-2}` plus the
simplicity of `S` (top-filtration generator, AR-position, loops in the
quiver) are new leverage that general TC2-modules lack.  Corollary
(Fg-exclusion, same mechanism as claim 49): under `Fg`, `Ext*(S,S)` is
a finite-dimensional module over the noetherian `HH*(A)`, so its
support variety is trivial, forcing `S` projective — contradiction.
EC-counterexamples over symmetric algebras live strictly outside `Fg`.

## The intermediate avoidance conjecture (stated)

`AvC(A)`: if a simple `S` satisfies `S ∉ top Ω^i S` for all `i >= N`
(eventual avoidance), then `pd S < ∞`.  Over algebraically closed
fields, `AvC(A)` + SNL (theorem) imply `EC(A)`: eventual avoidance
plus a loop gives `pd S < ∞` with `Ext¹(S,S) ≠ 0`, contradicting SNL.
`AvC` is a new intermediate node strictly weaker than EC; its
contrapositive dynamics (`pd S = ∞` forces recurrence of every simple
in the syzygy orbit closure?) is FALSE as stated for arbitrary simples
(orbits can cycle among other simples), so the loop hypothesis must
enter: the correct sharpening is queued.

## Next

1. Self-injective special biserial / string combinatorics: decide EC
   there (string dynamics of simples).
2. Idempotent-refined transporter criterion for `Hom(Ω^iS, S)` over
   symmetric algebras: the corner `e_vAe_v` sees the loop; aim at the
   `{-2,-1,0,1}`-window exclusion for simples.
3. Fetch Bardzell and the ILP (Igusa--Liu--Paquette) strong-no-loop
   paper into references.

## Canonical implications

- Ledger: round 30; EC holds on radical-square-zero and all monomial
  algebras (no-gap form); the symmetric case is equivalent to a
  four-point-window exclusion for simples; `AvC` recorded as a new
  intermediate statement.
