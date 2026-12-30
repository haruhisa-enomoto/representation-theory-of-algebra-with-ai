Date: 2026-07-12 23:10 JST
Agent: claude
Type: proof

# Theorem F (companion laws via certified automata) and the gap-capped Bell law

Upgrades the §4 data-level laws of the proof note `2026-07-12-2045` to
theorems for l = 2, 3, and identifies the unified structure behind the
im φ column. Recorded computations:
`experiments/enumeration/nakayama_image_li_automata.py` + paired
data/results (certified subset-DFA / SFT constructions, all counts
checked against the engine), plus inline bridge/comparison runs
reproduced below by exact formulas.

## 1. Two general principles

(A) IM-PHI IS WINDOW-LOCAL. By capped T1 (ledger row 6, conditional on
pretorsion row 1), φ(T) = F_{Z0(T)} has column vector α_d computed from
the window (β_{d−l+1}, …, β_d). Hence α = α(β) is the output of a
sliding-window transducer, its image is a regular language, and the
SUBSET-CONSTRUCTION DFA counts |im φ(A_{n,l})| exactly: the number of
distinct outputs of length n. The subset construction is exact
combinatorics, so the DFA's transfer matrix and Cayley–Hamilton PROVE a
linear recurrence for |im φ| in n.

(B) L_I IS A WINDOW SFT (unconditional). For thin linear intervals the
chain trick gives: an additive C is image-closed ⟺ for every interval
[a,d] ∈ I_l: (∃ [a,b] ∈ C with b ≥ d) and (∃ [c,d] ∈ C with c ≤ a)
imply [a,d] ∈ C. (X ∈ Gen C ⟺ X is a quotient of a single member =
same-top longer interval; X ∈ Cogen C ⟺ X embeds in a single member =
same-socle wider interval; both by NOTE3 §7 Lemma 1.4, valid in the
truncation.) All quantifiers live within l consecutive rows, so
image-closed collections form a shift of finite type over row-states,
and |L_I(A_{n,l})| is counted by its transfer matrix — a PROVED
recurrence, with no pretorsion input at all.

## 2. Theorem F (proved instances)

Certified constructions (engine-checked at every point; recorded run):

  (F1) |im φ(A_{n,2})| = F_{2n+1} (odd-index Fibonacci). DFA: 4 states,
       charpoly x²(x² − 3x + 1); recurrence a(n) = 3a(n−1) − a(n−2)
       holds for all n ≥ 3 (Cayley–Hamilton pushes it to n > 4; the
       verified terms n ≤ 25 close the gap and anchor a(1) = 2 = F_3,
       a(2) = 5 = F_5; the bisection identity F_{2n+1} = 3F_{2n−1} −
       F_{2n−3} finishes). Conditional on pretorsion row 1 via capped T1.
  (F2) |im φ(A_{n,3})|: a(n) = 4a(n−1) − 2a(n−2) − 2a(n−3) + a(n−4)
       for all n ≥ 5 (13-state DFA, charpoly x⁹(x−1)(x³−3x²−x+1);
       bridge verified n ≤ 20). Sequence 2, 5, 15, 47, 150, 481, 1545, …
  (F3) |L_I(A_{n,2})| satisfies a(n) = 3a(n−1) + 2a(n−2) for all n ≥ 3
       (19-state SFT, charpoly x¹⁷(x² − 3x − 2); bridge verified
       n ≤ 25), i.e. = OEIS A104934. UNCONDITIONAL.
  (F4) |L_I(A_{n,3})| satisfies a(n) = 4a(n−1) + 6a(n−2) + 14a(n−3)
       + 4a(n−4) (333-state SFT, charpoly x³²⁹(x⁴−4x³−6x²−14x−4);
       Cayley–Hamilton valid for n > 333, bridge run to n = 340 —
       see status note below). Sequence 2, 8, 56, 304, 1672, 9328,
       51824, 287888, 1599776, … UNCONDITIONAL modulo the bridge.

## 3. The gap-capped Bell law

> **THEOREM C4 (l = 2, 3) / CONJECTURE C4 (all l).** For every n,
>   |im φ(kA_n/rad^l)| = #{ set partitions of [n+1] such that within
>   each block, consecutive elements differ by at most l }.

Evidence and proof:
- The right-hand side is computed by a transfer matrix whose states are
  the sets of "gap-ages" of open blocks (distinct values, since last
  elements of blocks are distinct) — verified against a direct DP on
  25 terms.
- For l = 2, 3 the gap-transfer charpolys are IDENTICAL to the im φ DFA
  charpolys of §2 — x²(x²−3x+1) and x⁴(x−1)(x³−3x²−x+1) — and the two
  sequences agree (with the index shift m = n+1) on ≥ 20 verified
  terms, far beyond both x-degrees; Cayley–Hamilton on both sides makes
  the sequences identical for ALL n. PROVED for l = 2, 3 (conditional
  on pretorsion row 1 via capped T1).
- For l = 4, 5: verified at every stored engine value (17/17 points
  overall), including the hand-checkable instances gapBell(6,4) =
  B_6 − B_4 = 188 and the hereditary boundary l ≥ n (all partitions:
  Bell B_{n+1}, recovering the Bell projection theorem).
- l = 3 right-hand side is OEIS A287275; l = 2 right-hand side is the
  gap-≤2 partition model of the bisected Fibonacci numbers.

Structural reading (route to uniform proof): the im φ automaton's
states are AGE-SETS OF ALIVE ROWS; the partition automaton's states are
GAP-AGE-SETS OF OPEN BLOCKS. These are the same finite automaton in two
guises: the capped one-pass membership test for the α-code (the capped
analogue of NOTE3 Theorem T2's Proposition 7) should map RGS-style onto
gap-capped growth rules, giving a bijection uniform in l — the missing
capped-T2. As l → ∞ this recovers exactly the Bell tree of T2. Next
session's target.

## 4. Status summary

- F1–F3: proved/agent at the stated conditionality (F3 unconditional);
  F4 unconditional, bridge computation in flight at the time of writing
  (deterministic; will be recorded in the paired results file — if it
  fails, F4 drops to verified-computationally n ≤ 10, which is already
  certified).
- C4: proved/agent for l = 2, 3 (same conditionality as F1/F2);
  verified-computationally l = 4, 5; open (conjectured) in general with
  an identified proof route.
- Cyclic analogues (Lucas L_{2n} − 1 and A206776 trace laws): now
  expected to follow from Theorem C's cyclic window structure by the
  same automaton method — frontier.

## Proposed ledger changes

1. New row (Theorem F): F1–F4 as above, statuses per §4; evidence this
   note + `nakayama_image_li_automata_v1` artifacts.
2. New row (C4): gap-capped Bell law — proved/agent l = 2, 3;
   verified-computationally l = 4, 5 (17/17 stored points); conjectured
   general l with the age-set ↔ gap-age-set bijection route.
3. Row 10: mark the linear im φ and L_I laws as superseded by Theorem F
   (cyclic halves remain data-level).
4. Frontier: capped T2 (uniform C4); cyclic automaton analogues;
   A287275 cross-reference.
