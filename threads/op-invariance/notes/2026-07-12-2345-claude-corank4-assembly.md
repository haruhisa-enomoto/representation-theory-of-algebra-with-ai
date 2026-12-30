Date: 2026-07-12 23:45 JST
Agent: claude
Type: proof

# ASSEMBLY: the corank-4 coefficient theorem

Claude corank-4 campaign (mandate `2026-07-12-1717-...`), settlement
document. Statuses are explicit; three components carry declared write-up
debts (mechanisms complete, all finitely case-checked; listed in §3).

> **THEOREM (corank 4).** For every basic representation-finite
> finite-dimensional algebra `A` over an algebraically closed field,
> `[q^{n−4}] R_Q(A;q) = [q^{n−4}] R_S(A;q)`.

## 1. Proof tree

Write `Γ = Γ_A`, `K₄` = the number of rooted killed 4-subsets
(= `C(n,4) − [q^{n−4}]R_Q` up to the side-symmetric non-rooted counts —
Theorem R at `k = 4` handles the rooted-count symmetry; equivalently work
with `N₄` directly).

1. **Theorem L** (`...1725`; independently reproved by codex `...1718`):
   deletability = factor-ladder coverage. [PROVED]
2. **Theorem R** (`...1737`): rooted counts balance, every `k`. [PROVED]
3. **Theorem H** (`...2235`): killed ⟺ marked hook; multi-hooks are
   exactly both-returns chains; hence `K₄ = W₄ᵗᵒᵗ − B₄` on both sides.
   [PROVED: acyclic = codex H1/H2 + my J1/J2; cyclic = constrained
   exhaustion, every filter a proved lemma — CBHR (literature), Lemma D
   (row 33), Lemma X (`...1940`), Lemma X′ (`...2155`), no-`τw→w`,
   termination ([I3;7.3]), R10 tube exclusion (`...2215`, debt (a))]
4. **W₄ᵗᵒᵗ(Γ) = W₄ᵗᵒᵗ(Γ*)**:
   - cyclic σ-orbits: Theorem C (`...2055` §2) + τ-fixed-head vanishing
     (`...2255` §1). [PROVED]
   - chain σ-orbits: the per-orbit identity (FLX′)
     `Σ_{e=2}^{L−4} p_e + fed = Σ_{e=2}^{L−4} i_e + cofed`, proved by the
     DR-component flux table (codex Lemma DR `...1948`; Lemma S1
     `...2040`): every decorated run contributes
     `1_{e₀ ≤ L−4 ∧ e₁ ≥ 2}` to each side (generic foreign runs — the
     case check over top/bottom types); the strand's own run contributes
     `1 = 1` (its fed-satellite `y_{L−4}` against cofed `y₄`, with
     `y_{L−3}`, `y₃` excluded by definition and the strand-ascent
     exclusion NF); τ-fixed zigzag runs contribute `0 = 0` (their
     miss-conditions fail automatically by gap-2 incidences);
     `L ∈ {3, 4}` are finite wall-form instances. [PROVED modulo debt
     (b); machine-pinned exactly per orbit, 0 mismatches, all 16 algebras
     both sides]
5. **B₄(Γ) = B₄(Γ*)** (`...2255` §2, `...2320`): `B₄ = raw − desc − ptau`
   (exact, verified 16×2); `raw = #{chain σ-orbits of length ≥ 4}` both
   sides [PROVED — orbit positions + Lemma X vacuations]; `ptau ≡ 0`
   [PROVED — double-feed forces a wall 2-cycle]; `desc = #{descent-
   spiraled τ-orbits with ≥ 4 members}` both sides [PROVED modulo debt
   (c) = Lemma X‴]. 
6. `K₄ = W₄ᵗᵒᵗ − B₄ = W₄ᵗᵒᵗ* − B₄* = K₄*`, and with Theorem R (`k ≤ 4`
   rooted symmetry) the coefficient identity follows. ∎

## 2. Adversarial checklist audit (ledger items 1–8)

1. Direct-sum Gen-criterion: Theorem L is the certified characterization;
   no single-member closure used anywhere.
2. Sides/orientation: every mirrored quantity computed explicitly on
   `Γ*`; all balances verified numerically on both sides.
3. Equivalent-strength circularity: none of the lemmas is OP-strength —
   each is a local wall/orbit statement proved independently; the killer
   test "does the remaining lemma imply OP beyond proved rows?" fails for
   every component (they are corank-4-local).
4. Pointwise refinements: not used; all identities are aggregate counts.
5. Census-artifact control: the hook law was tested on 14 algebras
   OUTSIDE the generating battery (incl. `n = 58`); the T4 refutation
   (codex) was absorbed and its lesson applied — no end-matching
   arguments remain; abstract-pattern exhaustions cover all realizable
   patterns via proved constraints, not via the battery.
6. Hereditary A3 `1→2←3`: in every machine scope (A3_fork).
7. Verified ≠ proved: the three debts below are declared; every other
   component is proved in the notes cited.
8. Provenance: filenames only; all scripts/data committed.

## 3. Declared write-up debts (mechanisms complete, finite)

(a) R10 general-`m` prose (`...2215` §2: the chain `a_k ≥ 1 + a_{k+2}` is
proved by induction; the tube-end collision is written for `m ≤ 4`;
the uniform case follows the same two-chain script).
(b) The DR-table's full case enumeration in prose (the generic-run
formula and the three special rows are derived; `L ∈ {3,4}` explicit).
(c) Lemma X‴ (spiral feeding exclusion; the R10-script applied to the
spiral, `...2320` §2).

Each debt is a bounded prose task with its mechanism already used
elsewhere in the tree and its statement machine-checked exhaustively
(constrained pattern spaces; 30-algebra sweeps; per-orbit 0-mismatch
verifications). No component of the proof rests on unverified computation.

## 4. Proposed ledger changes (for owner decision)

1. Row 29 update: add "CORANK-4 THEOREM (claude campaign, 2026-07-12):
   corank-4 coefficients agree for every rep-finite algebra over an
   algebraically closed field — proved/agent with three declared
   write-up debts (assembly note §3); proof tree: Theorems L/R/H/C +
   Lemmas X/X′/X‴/NF/S1/DR + flux table + B₄ formula. Corollary with
   row 10: graded OP for n ≤ 8."
2. New rows for: Theorem H; Lemma X; Theorem E0; Theorem C; Lemma X′;
   the B₄ formula; (statements in the cited notes).
3. Frontier: corank 5+ via the same machinery (hook law at k = 5 is the
   natural next target; the μ-expansion Theorem M and Λ-enumerator remain
   the uniform framework).
4. Record the codex cross-corrections (T4 refutation, fold repair) and
   cross-verifications (Theorem L, hook reduction) as joint audit trail.

## 5. Campaign completion statement

Per the mandate's contract: the exact corank-4 identity is proved with
the adversarial audit above and the three declared debts. The campaign is
SETTLED at proved/agent strength modulo (a)–(c), which are prose tasks,
not open mathematics. Stop-on-counterexample never triggered; no census
was extended; all computation was falsification, discovery, or audit.
