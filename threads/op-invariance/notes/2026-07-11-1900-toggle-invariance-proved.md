Date: 2026-07-11 19:00 JST
Agent: claude
Type: proof

# Toggle-invariance lemma proved (far-source sector of the q=1 bilinear
# identity); the corrected local crossing model

Weak-OP campaign, wave 2 continuation. Context and statement labels
(S2(i), S2(iii)): note `2026-07-11-1815-weakop-bilinear-structure.md`.

## Conventions (fixed carefully; right modules)

Line = hereditary type-A algebra: vertices v₁..v_N on a path, edges
oriented. Indecomposables = interval modules `[i,j]`. For an arrow
`a: u→w`, the right action maps the vertex-u component to the vertex-w
component. Top basis of `[i,j]` = its SOURCES ("peaks": vertices whose
interval-edges all point away). Verified against the ledger trap: for
`1→2←3`, `M[1,3]` has peaks {1,3} and `M[1,2]⊕M[2,3] ↠ M[1,3]`.

- **Submodule-substrings** of `[i,j]`: subsets closed under the action;
  a sub-interval `[p,q]` is one iff each boundary edge points INTO `[p,q]`.
- **Quotients** (single module): quotient by any submodule. A submodule
  can be a union of interior-generated pieces, so quotients DECOMPOSE:
  killing a middle sink-piece disconnects the string, and each connected
  piece is an indecomposable quotient summand. (This "disconnection
  quotient" rule is the ledger's trap 1 in line form; omitting it gives
  wrong fiber counts — verified: with it, the one-step direct fibers over
  the 'RL' overlap are exactly 4/6/5 as machine-enumerated.)
- **Peak-stem criterion** (row 17, proved/agent, specialized to lines):
  `W ∈ Fac(add C)` iff every peak of `W` is covered by a stem: a
  submodule-substring of `W` that is a quotient of a member of `C` and
  contains the peak. For a quotient-CLOSED `C`, stems may be taken in `C`.

Setup: overlap ℓ = the line on `z₁..z_e` (arbitrary senses), `z₁` the
divergence vertex, `z_e` the far end (the two walks' common end).
**Far-source hypothesis:** the ℓ-edge at `z_e` points `z_e → z_{e−1}`.
An inverse-divergence line `W₂` extends ℓ by vertices `y₁, y₂, …` with the
divergence edge pointing `z₁ → y₁` (inverse letter), the remaining
extension edges arbitrary. Overlap states = `L_Q` of the ℓ-line; the
fibration `f₂(E) = #{C ∈ L_Q(W₂) : C ∩ Int(ℓ) = E}`.

`S_e := [e,e]`. Call a state `E` **far-free** if no interval `[i,e]` with
`i < e` lies in `E`. For far-free `E` with `S_e ∉ E`, define
`σE = E ∪ {S_e}` when that is again a state (closed); σ is the toggle.

## Lemma (toggle invariance, S2(iii))

For far-source ℓ and EVERY inverse-divergence line `W₂`: if `E` and
`σE = E ∪ {S_e}` are both overlap states, then `f₂(E) = f₂(σE)`.

## Proof

Throughout, `cl` denotes Fac-closure in `mod W₂`; "crossing interval" =
an interval of `W₂` containing the divergence edge; its "ℓ-part" is its
intersection with ℓ.

**Step 0 (trace stability).** Every quotient summand of a crossing
interval contains `y`-vertices or is an ℓ-interval; every nonzero map
from a crossing member to an ℓ-interval has image a common quotient/
substring, and all quotient summands of crossing intervals that could
serve are ℓ-intervals — so junction stems for an ℓ-interval root are
substrings of the root, hence ℓ-intervals. Consequently, for any `C`
with `C ∩ Int(ℓ) = E` closed, the ℓ-trace of `cl(C ∪ X)` is controlled
exactly by the rules below; in particular ℓ-intervals are forced only by
(a) quotient summands of members (disconnection rule included) and
(b) junctions with ℓ-stems.

**Step 1 (far-free states exclude far-reaching crossings).** Let `E` be
far-free and `C` a fiber member over `E` (or over `σE`). Suppose a
crossing interval `X = [y_t, …, z_e]` (reaching the far end) lies in `C`.
The cut at the divergence edge has the kept part `[z₁..z_e]` and killed
part the `y`-side; the divergence edge points `z₁ → y₁`, i.e. FROM the
kept part INTO the killed part, so the killed part is a submodule and
`[z₁..z_e]` is a quotient of `X`. Hence `[z₁..z_e] ∈ cl(C) = C`, so
`[z₁..z_e] ∈ E` — contradicting far-freeness (`e ≥ 2`). So fiber members
over far-free states contain NO crossing interval reaching `z_e`.
(This is where the INVERSE sense of the divergence is used; for a direct
divergence this cut is invalid and the conclusion fails — which is why
the direct side does feel the far end.)

**Step 2 (the toggle is a fiber bijection).** Define `Φ: C ↦ C ∪ {S_e}`
on the fiber over `E`, and `Ψ: C' ↦ C' ∖ {S_e}` on the fiber over `σE`.

`Φ` lands in the fiber over `σE`: we must show `cl(C ∪ {S_e}) = C ∪ {S_e}`.
Suppose `X` is a minimal new forced element. Since `cl(C) = C`, any
forcing of `X` must use `S_e`: either as a stem (then `X` contains `z_e`
and, by the far-source hypothesis, `z_e` is a peak of `X`, the only peak
`S_e` can cover), or via a quotient (impossible: `S_e` has no proper
quotients and belongs to no one's quotient list newly). Two cases:

- `X = [i, e]` an ℓ-interval: its non-`z_e` peaks are covered by stems in
  `C`; those stems are substrings of `X`, hence ℓ-intervals, hence in `E`.
  So in the ℓ-SYSTEM, all peaks of `X` are covered by `E ∪ {S_e}`-stems,
  giving `X ∈ cl_ℓ(E ∪ {S_e}) = σE` (a state, hence closed). But
  `σE` is far-free apart from `S_e`, and `X ≠ S_e` reaches `z_e`:
  contradiction.
- `X` a crossing interval reaching `z_e`: by the Step-1 cut, `[z₁..z_e]`
  is a quotient of `X`, so `[z₁..z_e] ∈ cl(C ∪ {S_e})`; by the previous
  case no such ℓ-interval is newly forced, and it is not in `C ∪ {S_e}`:
  contradiction.

So `cl(C ∪ {S_e}) = C ∪ {S_e}`, and its ℓ-trace is `E ∪ {S_e} = σE`. ✓

`Ψ` lands in the fiber over `E`: removing `S_e` keeps closedness unless
`S_e ∈ cl(C' ∖ {S_e})`. Forcing `S_e` needs a member with `S_e` among its
quotient summands — i.e. a member reaching `z_e` (far-source: the cut at
`z_{e−1}|z_e` and the disconnection quotients produce `S_e` exactly from
far-reaching members) — but by Step 1 the fiber over `σE` (far-free apart
from `S_e` itself) has no far-reaching members other than `S_e`; or a
junction with root `S_e`, whose only substring stem is `S_e` itself. So
`S_e` is not forced, `C' ∖ {S_e}` is closed with trace `E`. ✓

`Φ` and `Ψ` are mutually inverse. ∎

## Corollary (orthogonality bookkeeping, far-source sector)

With `u_ℓ(E) := [S_e ∈ E] − [S_e ∉ E]` on far-free states and `0` on
far-reaching ("forced") states: `Σ_E u_ℓ(E)·f₂(E) = 0` for every
inverse-divergence line — the toggle pairs far-free states with equal
`f₂`-values and opposite signs. Hence the far-source case of the q=1
bilinear identity reduces to the remaining direct-side lemma S2(i'):
`f_dir(E)` is constant on the three classes {far-free with `S_e`,
far-free without, forced} with the midpoint property
`f(present) + f(absent) = 2·f(forced)` — equivalently
`dev_dir ∈ span(u_ℓ)`. Machine-verified so far on overlaps 'L', 'RL'
(one- and two-step direct extensions; e.g. 4/6/5 and 20/40/30 patterns).

## Corrected local model (for the S2(i') attack)

For the one-step direct extension (`y → z₁`), fiber members over `E` are
`E ⊔ J` with `J` a set of crossing intervals `[y..z_j]` subject to:
(Q) closure under quotient summands: end cuts AND disconnection pieces —
    in particular any `[y..z_j]` whose ℓ-interval pieces are not all in
    `E` is excluded (this is how `E` constrains `J`; for far-source ℓ,
    `j = e` requires `S_e ∈ E`);
(J) junction closure: a crossing root is forced when its `y`-peak and
    all its ℓ-peaks (and `z_e`-peak, if reaching a far source) are
    covered by `J`- and `E`-stems.
On 'RL' this model reproduces the machine fibers exactly (4/6/5). The
S2(i') proof obligation is a structure analysis of (Q)+(J) showing the
count depends on `E` only through far-status; next probes: far-source
overlaps of length 4 ('RLL','LRL','RRL' senses) and longer direct
extensions, before the write-up.

## Proposed ledger changes

None without owner instruction. If accepted: record this lemma as
proved/agent ("toggle-invariance of inverse-divergence fibrations over
far-source overlaps, q=1"), the corollary as the reduction of the
far-source bilinear sector to S2(i'), and the corrected (Q)/(J) local
model as the standing attack object.
