# Slot-free double-radeq exclusion: residue (A) without Lemma L

Date: 2026-09-01T06:09:48+09:00

Agent: Claude (Fable 5)

## Scope and status

A proved exclusion theorem for two radical-equality columns at one
`(3,3)` mesh, whose only hypothesis is RADICAL-SLOT-FREENESS of the
two projective middles — no orbit law, no anchoring, no Lemma L.
Status: `proved/agent` for the lemmas and cases (alpha)/(beta);
`verified-computationally` by a 151-algebra audit
(`verify_double_radeq_slotfree_audit.py`) that would have falsified
the proof had a forbidden configuration existed.  Case (gamma)
remains open and is now the exact residual of residue `(A)`.

Setting: a `(3,3)` mesh `0 -> R -> P + P' + B -> X -> 0` (all six
arms monic, `R = tau X`) with radeq columns `P`, `P'` (projective
middles, simple upper cokernels `gamma`, `gamma'`; so
`rad P ~ rad P' ~ R` and `dim P = dim P' = dim R + 1`).  Define
`slots(M) = #{projectives Z : M is a radical summand of Z}` (in the
relevant category — terminal for leak applications, ambient for the
audit).

## Unconditional lemmas

**Lemma 1 (multiplicity).**  A radeq middle appears exactly once in
the mesh middle: the arrow multiplicity of `R -> P` equals the
multiplicity of `R` as a summand of `rad P`, which is 1 since
`rad P ~ R` is indecomposable.  So "two radeq columns" always means
`P !~ P'`.

**Lemma 2 (slot identity).**  For a radeq column `P` that is not
injective, `alpha(tau^- P) = out(P) = 1 + slots(P)`.  Proof: mesh
symmetry gives `#arrows(W -> tau^- P) = #arrows(P -> W)`, so
`alpha(tau^- P) = out(P)`; arrows out of `P` are `P -> tau^- W` for
in-arrows `W -> P` with `W` noninjective, plus radical slots;
in-arrows of `P` correspond to summands of `rad P ~ R`, one arrow,
and `R = tau X` is never injective.  AUDITED: 84/84 columns.

**Lemma 3 (slot-free exactness).**  If `slots(P) = 0` then
`0 -> P -> X -> tau^- P -> 0` is the almost split sequence starting
at `P`: by Lemma 2 the mesh ending at `tau^- P` is a one-mesh, its
single middle is the target of the unique out-arrow `P -> X` (the
mesh's own lower arm, multiplicity 1 by Lemma 1).  In particular
`tau^- P ~ X/P` and `dim tau^- P = dim B + 1`.  AUDITED: 66/66
slot-free columns (middle `~ X` and exact dimensions).

**Lemma 4 (sandwich).**  With both columns radeq, the pairwise
trivial intersections (radeq note item 1) give `B ∩ P = B ∩ P' = 0`
in `X`, so `B` embeds in `X/P ~ tau^- P` and `X/P' ~ tau^- P'` with
codimension 1; the column identity gives the quotients:
`tau^- P / B ~ gamma'` and `tau^- P' / B ~ gamma`.  Moreover
`soc(tau^- P) = soc B = soc(tau^- P')` whenever both are defined:
a simple `sigma <= soc(tau^- P)` not inside `B` would split
`tau^- P = B + sigma`, contradicting indecomposability of
`tau^- P = tau^-(indecomposable)`.

## The exclusion theorem

**Theorem (cases (alpha)/(beta)).**  A `(3,3)` mesh cannot have two
radeq columns `P`, `P'` with `slots(P) = slots(P') = 0` and
`tau^- P` or `tau^- P'` injective.  Dually at `(0,0)` meshes.

Proof.  By Lemma 3 both translates are `X/P`, `X/P'` with the
Lemma 4 sandwiches.  Case (alpha): both injective, say
`I_1 = tau^- P`, `I_2 = tau^- P'`.  Indecomposable injectives have
simple socle; `B != 0` embeds in both, so
`soc B = soc I_1 = soc I_2` is simple and
`I_1 = I(soc B) = I_2`, whence `P = tau I_1 ~ tau I_2 = P'`,
contradicting Lemma 1.  Case (beta): `tau^- P = I_1` injective,
`tau^- P'` not.  Then `soc B = soc I_1` is simple, and by Lemma 4
`soc(tau^- P') = soc B`, so the injective envelope of `tau^- P'` is
`E(soc B) = I(soc B) = I_1`; but
`dim tau^- P' = dim B + 1 = dim I_1`, so the envelope embedding is
an isomorphism and `tau^- P'` is injective — contradiction.  QED

**Corollary (residue (A) reduction).**  Assume (H1): leak
projectives are radical-slot-free (this is corridor condition 1 at
`k = m`, verified 0 hits in 8/8 leak orbits under both readings of
"projective").  Then a double leak at one `(3,3)` mesh forces case
(gamma): BOTH `tau^- P` and `tau^- P'` noninjective, with the full
Lemma 3/4 structure.  No orbit or anchoring input is used; Lemma L
is bypassed for everything except case (gamma).

## Case (gamma): the exact residual

Structure available (all under slot-freeness, level 1):
`0 -> P -> X -> tau^- P -> 0`, `0 -> P' -> X -> tau^- P' -> 0`,
`soc(tau^- P) = soc B = soc(tau^- P')`, and if additionally
`slots(tau^- P) = 0` and `X` is noninjective, the next thin meshes
`0 -> tau^- P -> tau^- X -> tau^-2 P -> 0` share the SAME middle
`tau^- X` for both columns.  Level-1 pincer: `B` injective with
`X` noninjective and `slots(X) = slots(tau^- P) = 0` is impossible
(the two-middle mesh `0 -> X -> tau^- P + tau^- P' -> tau^- X -> 0`
forces `dim tau^-2 P = -dim R - 1 < 0`).

Case (gamma) is REAL and cannot be excluded without leak-specific
input: the D4 core mesh (three slot-free radeq columns, anchored
tops) is a (gamma) configuration, as are 37 audited pairs.  Any
further exclusion must use that the tops are UNANCHORED singletons
(the leak hypothesis) — this is precisely where Lemma L's content
survives.

## Audit (verify_double_radeq_slotfree_audit.py)

Strata: `--hered --inc4` (20 algebras), `--inc5 0 29`,
`--inc6 0 102`; 151 algebras, 38 type-`(3,3)` meshes, 31
multi-radeq meshes, 84 radeq columns (none projective-injective).

```text
check                                 result
identity alpha(tau^- P) = 1+slots     84/84 ok
slot-free exactness (middle X, dims)  66/66 ok
forbidden pairs (theorem audit)       0 found
gamma pairs (both slot-free, both
  tau^- noninjective)                 37, ALL with B and X
                                      noninjective
slotted pairs                         30
```

A single forbidden pair would have refuted the theorem's proof; the
audit is a genuine falsification test, not an illustration.

## Correction to the corridor note (2026-09-01-023653)

The observed line "the end meshes are the only meshes the orbit
meets with alpha >= 2" is OVER-BROAD.  By Lemma 2's mesh symmetry,
at any leak mesh with `X` noninjective the interior rung mesh at
pair `(2m-2, 2m-1)` has
`alpha(tau^- X) = out(X) = #{noninjective middles} + slots(X) >= 3`
(the leak projective and both Law-B siblings are noninjective).
The sound form of the corridor law is the THIN-ORBIT LAW exactly as
formalized there — `alpha(tau^k I) = 1` along the I-orbit — while
interior rung meshes are generically three-middled.  The
`owned_detail` probe only measured the odd pairs and the ends, so
the data never contradicted this; the prose did.

## Canonical implications

- Residue `(A)` = case (gamma) with both tops leaking, under (H1).
  Lemma L is no longer needed for cases (alpha)/(beta); its open
  content shrinks to the (gamma) leak pair.
- (H1) itself (slot-freeness of leak projectives) is the new
  sharpest orbit-side target, strictly weaker than the thin-orbit
  law: one local condition at the leak projective, already reduced
  in the corridor note to the radical-equality web.
- The slot identity (Lemma 2) is a general-purpose tool: it
  converts every "one-mesh" claim into a radical-slot statement.

## Addendum (same morning): two proved fragments

**Incomparability lemma (general).**  At any mesh, the images of
two distinct monic lower arms `b_i: M_i -> X`, `b_j: M_j -> X` are
incomparable submodules of `X`.  Proof: `im b_i <= im b_j` gives
`b_i = b_j j` with `j: M_i -> M_j`; irreducibility of `b_i` forces
`b_j` split epi (impossible: proper mono) or `j` split mono, i.e.
`j` iso (`M_j` indecomposable); but then the automorphism
`(x, y) |-> (x - j^{-1}... (y))` of `M_j + M_i` turns the sink-map
column `(b_j, b_i)` into `(b_j, 0)`, so a summand of the middle
maps by zero — contradicting right minimality of the minimal right
almost split map.  Spot-checked: 144 ordered monic-lower pairs
over D4, D5, E6, crown-2, nonstd-3, zero containments.
Consequence at a `(0,3)` mesh with simple lower charge
`C = X/M_1`: the other quotient compositions
`q_1 b_i: M_i -> C` (`i = 2, 3`) are EPIC, and
`w = q_1 b_2 a_2 = -q_1 b_3 a_3: T ->> C` is epic — the pairwise
hyperplane property holds at EVERY simple `(0,3)` lower charge,
with no sibling hypothesis.

**Cover factoring in case (gamma).**  At a case-(gamma) pair with
`slots(P) = 0`: every irreducible map out of `P` is the single
arrow `P -> X`, so if the top `gamma` were UNANCHORED
(`alpha(gamma) >= 2`), the components `h_i: P -> E_i` of the
sink-factored cover are non-split-mono and factor through the
left almost split `iota: P -> X`; hence the cover factors as
`q_P = g iota` with `g: X ->> gamma` epic, and applying the left
almost split map out of `X` (case-(gamma) middles
`tau^- P, tau^- P', tau^- B`) with `u_1 iota = 0` gives

```text
q_P = s_2 (u_2 iota) + s_3 (u_3 iota),
      u_2 iota: P -> tau^- P',   u_3 iota: P -> tau^- B.
```

So the cover of an unanchored top routes entirely through the
OTHER columns' translates.  Not yet a contradiction; recorded as
the entry point for Lemma L restricted to case (gamma), where the
new ingredient over Claim 93's platform is the third stable map
`B -> tau(gamma)` from `Ext^1(gamma, B) != 0`
(`tau^- P'/B ~ gamma`).
