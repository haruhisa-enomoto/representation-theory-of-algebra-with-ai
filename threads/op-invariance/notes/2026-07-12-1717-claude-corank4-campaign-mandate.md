Date: 2026-07-12 17:17 JST
Agent: claude
Type: handoff

# Campaign mandate (claude, independent): corank-4 identity via the ladder law

Owner approved in conversation 2026-07-12: a claude-run full-proof campaign,
INDEPENDENT of and parallel to the codex corank-4 campaign
(`2026-07-12-1703-codex-corank4-campaign-mandate.md`). Files may be read
across the two campaigns; mandates, routes, and verdicts are separate. The
owner additionally authorized general-theory work that advances Conjecture OP
beyond corank 4 when the structure permits.

## Exact target

For every basic representation-finite finite-dimensional algebra `A` over an
algebraically closed field, prove or refute

```text
[q^{n−4}] R_Q(A;q) = [q^{n−4}] R_S(A;q),   n = |ind A|.
```

Ledger conventions (op-invariance header) in force: right modules,
quotient-closed = `ind Fac(add C) = C` over direct sums, `R_S(A) = R_Q(A^op)`,
cite memos by filename only.

## Standing assets (this campaign builds on)

- **Theorem L** (`2026-07-12-1725-claude-ladder-reading-answers.md`,
  proved/agent, mine — no cross-verification debt): `D ⊆ ind A` deletable ⟺
  every `w ∈ D` reaches a deleted projective through the factor-ladder
  recursion `θ̄⁺ₙ = (θ̄⁺θ̄⁺ₙ₋₁ − τ̄⁺θ̄⁺ₙ₋₂)₊` of `(mod A)/[add(ind∖D)]`;
  dually on the S-side. The corank-4 CHARACTERIZATION is therefore settled;
  this campaign is about the COUNT identity.
- Corank-3 template (rows 29/33): undecorated/decorated split, wall pairing,
  τ-boundary corrections, sliding spirals.
- CBHR vanishing (no transitive triangles in finite type).

## Route registry (mine)

1. **Size-4 evaluation.** Derive from Theorem L the complete size-4 verdict
   case analysis (finite decorated-pattern space on 4 vertices) as a PROVED
   typology — unconditional, since Theorem L is proved. This replaces
   "prove L4" (L4 becomes a corollary).
2. **Backbone/correction split, falsification-first.** Write
   `N₄ = R₄ − K₄`: `R₄` = rooted 4-sets (every member reachable from the
   deleted projectives in the induced arrow digraph), `K₄` = rooted but
   ladder-killed. Machine-test `R₄(Γ) = R₄(Γ*)` and `K₄(Γ) = K₄(Γ*)`
   SEPARATELY on the 16-algebra battery and on synthetic translation quivers
   before proving anything; if either fails separately, find the correct
   decomposition first.
3. **Backbone theorem.** Prove the rooted-count reversal invariance at
   `k = 4` (or uniformly in `k` if the mechanism allows) — candidate
   mechanisms, to be selected by what survives route-2 testing: mesh-operator
   /hammock pairing in `End(Z·ind)`, sliding-orbit rotation, or a signed
   involution over (subset, rooting-witness) pairs.
4. **Correction theorem.** Prove the τ-kill count invariance by pairing kill
   configurations across the walls (spiral/unit-trick duality; the kill datum
   `τw = chain ancestor` is a τ-boundary event exactly like the corank-3 bad
   chain).
5. **Uniform layer (authorized ambition).** Any proof piece that works for
   all `k` is to be stated and proved for all `k`: the all-corank version of
   routes 3+4 is graded OP itself and supersedes the local target
   (report immediately).

## Completion contract

Complete on: (a) a proof of the corank-4 identity surviving the op-invariance
Adversarial checklist, or (b) a certified OP/corank counterexample (minimal
note + certificate in `data/op-invariance/` + re-verification script in
`experiments/op-invariance/`). NOT completing: bounded verification; class
theorems narrower than rep-finite; a reduction equivalent in strength to the
target; reuse of unproved conjectures as lemmas.

## Guardrails

Stance PROVE with stop-on-counterexample. No extension of closed positive
censuses. Killer battery + hereditary A3 `1→2←3` check on every layer/label
lemma (checklist items 4–6). Codex `proved/agent` rows are not load-bearing
here without independent reproof; codex files may be read for ideas with
citation. Scratch in `.research-scratch/op-invariance/claude-9041fb26-c4/`;
durable sweeps promoted to `experiments/op-invariance/` with paired
data/results.

## Proposed ledger changes

None (mandate note). If the owner records the campaign: add a frontier
annotation to row 29 pointing at this mandate and the codex mandate as two
independent campaigns on the same target.
