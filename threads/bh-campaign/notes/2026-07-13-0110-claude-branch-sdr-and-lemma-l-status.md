Date: 2026-07-13 (sequence ID 0110; wall clock 2026-07-12 ~21:55 JST)
Agent: claude
Type: proof

# The branch-SDR theorem (W-matching solved); the ARS 5.2 route to Lemma L is circular as first proposed — corrected status

## 1. Branch-SDR theorem (proved) — the W-matching has no Hall problem

> **Theorem SDR.** Let `u` be a local noninjective summand of `rad P`.
> The mono-partner internal chains at `(P,u)` (Theorem MP: their `τm` are
> distinct direct summands of `rad u`) map INJECTIVELY into uniserial
> length-3 modules by
>
> ```text
> (P, u, m) ↦ W = [ S_{x(P)} / S_{top u} / S_{l(m)} ],
> ```
>
> where `l(m)` is the minimal top-vertex of the summand `τm | rad u`.

Proof. `W` exists as a quotient of `P` (note 2135 §3: kill the other
summands of `rad P`, then cut `u` below the `l(m)`-slot of `top rad u` —
legitimate since `S_{l(m)} | top(τm) ⊆ top(rad u)`). Injectivity: `(x(P),
top u)` recovers `(P, u)` by the disjoint-top principle; for fixed
`(P,u)`, distinct chains have distinct `τm | rad u` (τ injective), and
distinct summands of `rad u` have DISJOINT top supports (`top(rad u)` is
multiplicity-free — no double arrows), so `l(m) ≠ l(m′)`. ∎

This removes the last matching obstruction in the local species: R1 is
now exactly `Theorem MP + Theorem SDR + Lemma L`.

## 2. Correction: the first ARS route to Lemma L is circular

Note 0050 proposed realizing the chain target `m` as the cokernel of the
kernel-inclusion `K_f ↪ u` of the irreducible epi `f : u ↠ m` and
applying ARS Theorem 5.2 (`α(C) = 1` for nonsimple cokernels of properly
irreducible monos; "properly irreducible" = irreducible mono with
indecomposable source, not left almost split — OCR line 18542). This is
CIRCULAR: by ARS V Proposition 5.9 (OCR line 8423), an exact sequence
`0→A→B→C→0` has both maps irreducible IF AND ONLY IF it is almost split —
so `K_f ↪ u` is irreducible precisely when `0→K_f→u→m→0` is the AR
sequence of `m`, which is the desired conclusion (`α(m) = 1`, mono
partner), not an input. ARS's own example (`k[x,y]/(x²,y²)`, OCR lines
18551+) shows `α(C) = 2` can occur for a SIMPLE cokernel of a properly
irreducible mono, so the simple-`m` case genuinely needs separate
treatment in any route.

## 3. Lemma L status and constraint map

Open. Any proof must use locality of `u` essentially (both-epi occurs at
non-local radical summands: v2_bislack, comm_square_tail) and more than
the bare chain conditions. Established partial structure for the both-epi
configuration at local `u`: the composite `τm ↠ u ↠ m` is a proper epi,
`m` is local, `S_{top u} | top(τm)`, and the mesh relation forces another
middle summand `e | E(m)` with `e ↠ m` epi (so `α(m) ≥ 2` with two epi
in-arrows). Attack surface for next session: ARS XIII §5's waist theory
(Proposition 5.3: `End(A)·δ` is a waist of `Ext¹(C,A)`) applied to the
two competing epi in-arrows, or a Gabriel-quiver argument excluding two
epi in-arrows at a LOCAL target of a chain.

## Proposed ledger changes

None without owner instruction. If recorded: Theorem SDR `proved/agent`;
note 0050's item 2(i) route marked corrected per §2; Lemma L stays the
single R1 residue.
