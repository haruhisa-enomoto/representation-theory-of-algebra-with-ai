Date: 2026-07-12 16:08 JST
Agent: claude
Type: proof

# CBHR bypass theorem: transitive triangles vanish in finite type — corank 3 simplifies to a purely local-degree formula

Follow-up to the owner-prompted question ("do transitive triangles occur
in Γ_A?"), answered by `2026-07-12-1535-chatgpt-no-sectional-triangle.md`
via Crawley-Boevey–Happel–Ringel. This note records the exact-source
audit, the resulting simplifications of the corank-3 theorem
(`2026-07-12-1234-claude-corank3-theorem-complete.md`), and the impact on
the τ-mesh program.

## 1. Exact-source audit (upgrade to proved/literature)

Source: W. Crawley-Boevey, D. Happel, C. M. Ringel, *A bypass of an arrow
is sectional*, Arch. Math. 58 (1992), 525–528. Local extraction:
`references/derived/text/crawleyboevey-happel-ringel-bypass-of-an-arrow-is-sectional.txt`.

- Definitions (p. 525 = extraction lines 8–25): translation quiver
  (locally finite, no multiple arrows, mesh `z⁻ = (τz)⁺`); sectional path
  (`τy_{i+1} ≠ y_{i−1}`); **sectional bypass** of an arrow `x → z`: a
  sectional path `x = y_0 → ⋯ → y_n = z` of length `n ≥ 2` with
  `y_1 ≠ y_n` and `y_0 ≠ y_{n−1}`.
- Proposition 2 (p. 527, extraction page 3): a translation quiver
  carrying a BOUNDED subadditive function satisfying (A), (P≤), (Q≥) has
  no arrow with a sectional bypass.
- Application (p. 527, same page): for an artin algebra the length
  function is subadditive with (P<), (Q>), (A); "If A is
  representation-finite (i.e. Γ(A) is finite), Proposition 2 implies that
  an irreducible map does not allow a sectional bypass." (Also: the
  Corollary for representation-directed algebras: no bypasses at all.)

**Lemma (no transitive triangles; proved/literature after this audit).**
For a representation-finite artin algebra, `Γ_A` contains no configuration
`L → M → N` with chord `L → N` (pairwise distinct vertices). Derivation
(as in the chatgpt note, hypotheses checked): the length-2 bypass is
automatically sectional — `τN = L` is impossible, since `N` projective
has no `τN`, and otherwise the mesh applied to `L → N` gives `τN → L`,
so `τN = L` would produce an irreducible loop, excluded because an
irreducible map is mono or epi and finite length makes mono/epi
endomorphisms isomorphisms; the side conditions `M ≠ N`, `L ≠ M` hold
(arrows, no loops). Then the Application excludes it. ∎

Consequently also: no transitive k-cliques for any `k ≥ 3` (they contain
triangles), for every representation-finite artin algebra — over any
ground field/artinian base; note this is STRONGER field-wise than the
corank-3 theorem's algebraically closed scope.

## 2. Simplifications of the corank-3 theorem

All changes are simplifications; no statement loses validity.

1. **Characterization.** In type (c), the chain clause's "no chord
   `P → z`" is VACUOUS (a chord would form a transitive triangle).
   Moreover in V-type triples (`P→y`, `P→z`) NO arrow between `y` and `z`
   can exist (either direction forms a triangle with the two `P`-arrows).
   The type case-analysis loses its chord bookkeeping entirely.
2. **Undecorated identity, algebra case.** The triangle terms vanish
   identically: `T_Q = T_S = 0` and `e(W(P)) = e(U(I)) = 0`. The proof
   of the undecorated identity for REP-FINITE ALGEBRAS therefore needs
   only: the reduction chain (modular-law coordinate reduction, mesh
   transports, h-collapse) + the level-2 linear wall identity + the CBHR
   vanishing. The sliding-triangle argument (row 33(i)) and Theorem (K)
   at `k ≥ 3` (`2026-07-12-1428-claude-kclique-wall-pairing-theorem.md`)
   remain true and proved for GENERAL translation quivers, but their
   AR-quiver content is vacuous at `k ≥ 3`; for algebras the wall-pairing
   engine concentrates at `k ≤ 2`. (This explains the observed vacuity in
   the 16-algebra dataset and retro-validates the random-quiver
   verification methodology: honest `k ≥ 3` instances REQUIRED
   non-realizable translation quivers.)
3. **Closed formula, now purely local-degree.** Since chords are vacuous,
   `Ch = Σ_{y ∉ P} d_y · d(y)` (chains = anchored-arrow pairs), and the
   corank-3 count becomes, with `d_y = #(projective in-neighbours of y)`,
   `d(v) = #(nonprojective out-neighbours of v)`:

   ```text
   b₃ = C(v,3) + Σ_{y∉P} [C(v,2) − C(v−d_y,2)] + Σ_{P∈P} C(d(P),2)
        + Σ_{y∉P} d_y·d(y) − Σ_{P∈P∖I} d(P),
   ```

   a polynomial in local AR-degree data only — no path or triangle
   counting. Its side-symmetry needs only the level-2 identity
   (`Σ_{P∈P} d(P) = Σ_{I∈I} d(I)` and its `P∩I`-refinement), the
   telescoping/mesh reductions, and CBHR.

## 3. Impact on the τ-mesh program and corank 4

- The unification engine for AR quivers is now: (K) at `k ≤ 2` PLUS
  CBHR-type vanishing theorems at `k ≥ 3`. Higher undecorated identities
  will be carried by chord-free configurations (stars, cherries, paths),
  whose pairing uses the (T)-telescoping and h-collapse mechanisms rather
  than clique sliding.
- Corank-4: every decorated pattern containing a chord is impossible, so
  the future characterization case-analysis shrinks; the 143 observed
  classes (`2026-07-12-1450-claude-corank4-pattern-determination.md`)
  already contain none, consistently.
- Candidate uniform characterization law to test against the corank-4
  table (formulated from the corank-3 proofs): a deleted set `D` is
  closed iff every nonprojective member is FED (has a deleted
  in-neighbour), the feeding order is WELL-FOUNDED from the
  projective-anchored members (no unfounded feeding cycles — the mutual
  exclusion), and no chain-fed member `w` has `τw` among the deleted
  projectives (the τ-boundary badness law). Corank 3 satisfies this law
  exactly; testing it on the 143-class table is the immediate next step.

## Proposed ledger changes

None without owner instruction. If recorded:

1. New row: "No sectional bypass in finite type; in particular no
   transitive triangle (hence no transitive k-clique, k ≥ 3) in `Γ_A` of
   a representation-finite artin algebra — proved/literature
   (CBHR Arch. Math. 58 (1992), Prop. 2 + Application; exact source audit
   this note; derivation recorded in
   `2026-07-12-1535-chatgpt-no-sectional-triangle.md`)."
2. Row 29 annotation: corank-3 statement and formula simplify as in §2
   (chord clauses vacuous; triangle terms zero; purely local-degree
   formula); proof for algebras no longer requires the sliding-triangle
   step.
3. Row 33(i) annotation: sliding-triangle identity and (K, k ≥ 3) are
   general translation-quiver theorems whose AR content is vacuous by the
   new row; for AR quivers the wall engine is (K, k ≤ 2).
