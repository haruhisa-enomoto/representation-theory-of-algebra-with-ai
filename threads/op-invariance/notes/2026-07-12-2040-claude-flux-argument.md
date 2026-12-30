Date: 2026-07-12 20:40 JST
Agent: claude
Type: proof

# The flux argument: singleton-cluster lemma and the crossing-run conservation behind (PKT)

Corank-4 campaign, round 6. Two structural lemmas that turn the verified
conservation law (`2026-07-12-2025-...`) into a flux-conservation proof.

Setting: a chain σ-orbit `O` with vertex sequence `y_0 … y_L`
(`y_{d+2} = τ y_d`, arrows `y_{d+1} → y_d`; `y₁ ∈ I∖P`, `y_{L−1} ∈ P∖I`,
all heads non-τ-fixed by Lemma NF). `E(s) = {e : s → y_e}`.

## 1. Lemma S1 (no short gaps)

For every vertex `s` and every `e`:

1. `E(s)` contains no two CONSECUTIVE indices: `s → y_e` and `s → y_{e+1}`
   with the orbit arrow `y_{e+1} → y_e` would form a transitive triangle,
   excluded by CBHR (proved/literature).
2. If `e, e+2 ∈ E(s)` then `{s, y_e}` is a 2-cycle: `s → y_{e+2}` means
   `s ∈ N⁻(y_{e+2}) = N⁻(τy_e) = N⁺(y_e)`, i.e. `y_e → s`. By Lemma D one
   member is τ-fixed; `y_e` cannot be (Lemma NF), so `s` is τ-fixed — in
   particular `s ∉ P ∪ I`. Hence for WALL satellites (`s ∈ P ∪ I`) the set
   `E(s)` has all gaps ≥ 3: every incidence is its own cluster, and the
   cluster calculus of the conservation law collapses to plain incidence
   counts. ∎

With Lemma S1 and `|P| = |I|`, the conservation law of `...2025` is
equivalent (algebra recorded there; window sums telescope) to:

```text
Σ_{e=2}^{L−6} p_e + m_{L−5} + m_{L−4} − X_f
   = Σ_{e=4}^{L−4} i_e + m_2 + m_3 − X_g + [descent y₃→y₁],     (FLX)
```

`p_e = |P ∩ N⁻(y_e)|`, `i_e = |I ∩ N⁻(y_e)|`, `m_e = |N⁻(y_e)|`, and
`X_f, X_g` the finite distance-2/3 overlap corrections at the end slots
(distance-2 overlaps are τ-fixed interior satellites by S1.2).

## 2. Lemma S2 (crossing runs)

Let `O′` be any σ-orbit with an arrow whose head lies on `O`'s strand, say
`(v → y_e)`. Then, by the mesh:

- `σ(v → y_e) = (y_{e+2} → v)` (tail-visit at `e+2`) and
  `σ²(v → y_e) = (τv → y_{e+2})` (head-visit at `e+2`), while
- `σ⁻¹(v → y_e) = (y_e → τ⁻v)` and `σ⁻²(v → y_e) = (τ⁻v → y_{e−2})`
  (head-visit at `e−2`).

So the visits of `O′` to the strand form an ASCENDING RUN
`e₀, e₀+2, …, e₁` (each position visited once as head, once as tail),
which terminates: at the top, either by `O′`'s TERMINAL arrow
`(y_{e₁+2} → v′)` with `v′ ∈ P` — exactly a `p_{e₁}`-event ("`O′` dies
into a projective from the strand") — or by leaving through the strand's
own end; at the bottom, either by `O′`'s START arrow `(v₀ → y_{e₀})` with
`v₀ ∈ I` — an `i_{e₀}`-event — or through the strand's end. Every foreign
orbit contributes at most one run (σ-orbits are single chains), plus `O`'s
own run (the strand itself) and the τ-fixed-satellite degeneracies (S1.2)
which revisit positions.

## 3. The flux proof of (FLX) — shape

Each side of (FLX) counts run-boundary events inside the window
`[4, L−4]`-ish: the left side = runs EXITING upward (terminal-tail events)
within the window plus the total visits (`m`-terms) at the window's upper
boundary slots; the right side = runs ENTERING (start-head events) within
the window plus visits at the lower boundary slots. Since every run that
neither starts nor ends inside the window crosses it entirely —
contributing equally to the two boundary-visit counts — and every run with
exactly one boundary event inside pairs that event against one boundary
crossing, the difference telescopes to the correction terms `X_f, X_g`
(runs of τ-fixed satellites, which S1.2 localizes) and the single descent
event `y₃ → y₁` (a run of `O` itself re-entering at the injective end).
Machine status: the equivalent per-satellite form is verified exactly
(0 mismatches, 324 pairs, `L ≥ 5`); the flux bookkeeping above is the
proof-shape whose remaining task is the case list of run-boundary
positions relative to the four cut slots — finite, and each case is a
two-mesh-local check of the S2 dichotomy.

## 4. Remaining sectors after (FLX)

`L ∈ {3, 4}` orbits: single wall-form equations (both meshes wall-form at
`L = 3`; the identity is a one-mesh-pair statement in the same p/i/m data;
`L = 2` orbits contribute zero — both hooks are wall-blocked). Cyclic
σ-orbits: τ-fixed heads allowed; W₄ terms there carry the lollipop-type
kills; the S1/S2 machinery specializes (runs on a cyclic strand have no
ends, so the flux vanishes orbit-internally and only τ-fixed degeneracies
remain). Descent corrections and the cyclic hook law: as queued.

## Proposed ledger changes

None yet; S1 and S2 are proved as stated (S1 from CBHR + Lemma D + NF;
S2 from the mesh alone) and may be recorded with the eventual corank-4
assembly.
