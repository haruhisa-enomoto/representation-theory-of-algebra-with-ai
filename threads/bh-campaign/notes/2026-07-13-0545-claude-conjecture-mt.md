Date: 2026-07-13 (sequence ID 0545; wall clock ~01:40 JST)
Agent: claude
Type: computation

# Conjecture MT (multiplicity-free tops): the single question behind the CFY easy proof and the junction digraph

## 1. The conjecture

> **Conjecture MT.** Over a representation-finite algebra over an
> algebraically closed field, every indecomposable module has
> multiplicity-free top (and dually, multiplicity-free socle).

Evidence tonight: zero isotypic tops among ALL indecomposables of the 19
mesh-extracted algebras, now including preprojective A3 (n = 12, its
binomial relation realized over GF(2): tops all multiplicity-free —
armesh run recorded in this note's session). Failed constructions are
instructive: a string module needs two peaks at one vertex, which forces
out-degree ≥ 2 there plus a rejoining walk — the attempted witnesses
(rad²-zero 2-cycle = preprojective A2, sb_mix, loop algebras) all die on
walk composability or rep-infiniteness (two loops = Kronecker
separated); ARS's own α(C)=2 example k[x,y]/(x²,y²) is rep-infinite.

## 2. What MT implies (the convergence point)

1. **CFY hard direction, classification-free** (note 0310 §3 + 0330): a
   minimal nonlocal indecomposable over a distributive (= union-closed)
   L_Q must have ISOTYPIC top S^m, m ≥ 2 — MT makes this vacuous, so
   distributive ⟹ all indecomposables local, with a one-page conceptual
   proof replacing CFY's quiver classification.
2. **Junction-root exactness** (note 0525): MT ⟹ no minimal nonlocal
   with a singleton team, sharpening "junction roots ⊆ nonlocals";
   with the reduction argument the supersolvability digraph becomes
   readable from the multiset of tops in the AR mesh.
3. Structure: MT would say Hom(P_S, W/rad W) ≤ 1 for all indec W —
   a "top-brick" property of rep-finite module categories, parallel to
   no-double-arrows (= MT for radicals of projectives, which IS proved:
   rad P/rad² P multiplicity-free).

## 3. Attack routes (next session)

(a) The archived fork-extraction architecture (CODEX milestones 167–168)
is precisely an MT-attack: two local covers with the same top vertex,
distinct last arrows ⟹ fork ⟹ contradiction with no-double-arrows;
same last arrow ⟹ strictly shorter glued pair ⟹ induction. Its recorded
gaps (G-a/G-b) predate tonight's tools (union-closure reduction, PO,
Theorem MP) — re-derive with the new kit.
(b) Literature: Bautista–Gabriel–Roiter–Salmerón multiplicative-basis /
standard-form theory for rep-finite algebras may contain MT or its
disproof; Bongartz's results on directing modules give MT for directing
modules; check before proving.
(c) Wider mesh sweep for a counterexample (armesh over new families:
special biserial with double out-degree + rejoining bi-relations).

## Proposed ledger changes

None without owner instruction. If recorded: Conjecture MT as the
program's distilled open question, evidence `verified-computationally`
(19-algebra mesh corpus), with implications 1–2 `proved/agent`
conditional on MT.
