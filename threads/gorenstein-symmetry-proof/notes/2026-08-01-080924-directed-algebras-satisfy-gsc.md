# Directed algebras satisfy GSC; a counterexample's quiver has a cycle through two vertices

Date: 2026-08-01T08:09:24+09:00 (OS clock)
Thread: gorenstein-symmetry-proof, stratum P-73
Status: §1 proved/agent on one literature input (Fossum--Griffith--Reiten,
secondary-audited); §2-§3 a scope consequence for every stratum this
thread has run; §4 a falsification check

## 1. The theorem

**Input 1 (literature, secondary-audited).** Fossum--Griffith--Reiten,
*Trivial extensions of abelian categories*, Springer LNM 456 (1975),
Theorem 5.2: for a triangular matrix ring `Λ = [[R, 0],[M, S]]`,

```text
findim R  ≤  findim Λ  ≤  1 + findim R + findim S .
```

Audit level: the bound is quoted in this form by two independent
secondary sources found on 2026-08-01 (a note on block triangular
presentations of rings and finitistic dimension; the reduction-technique
literature for the finitistic dimension). The primary text is not held
in `references/`. Flagged, because everything in §2 rests on it.

**Input 2 (proved here).** A local artin algebra has `findim = 0` —
claim 73(a), with the socle proof written out there.

**Theorem P81-1.** Let `A` be a basic artin algebra with `r` simple
modules whose quiver has NO oriented cycle through two distinct
vertices — loops are allowed, cycles of length `≥ 2` are not. Then

```text
findim A ≤ r - 1 ,
```

and the same for `A^op`, so `A` satisfies GSC.

*Proof.* Write `i ⤳ j` when a path runs from `i` to `j`. A cycle through
two distinct vertices is excluded, so `⤳` is antisymmetric on distinct
vertices and extends to a linear order; number the vertices along it.
Then `e_jAe_i = 0` whenever the path direction is backward, so with
`e = e_1` and `f = 1 - e_1` one has `fAe = 0` and

```text
A ≅ [[ e_1Ae_1 , e_1Af ],[ 0 , fAf ]] .
```

`e_1` is primitive and `A` basic, so `e_1Ae_1` is local, with
`findim = 0` by Input 2. `fAf` is the algebra on the remaining `r - 1`
vertices and inherits the hypothesis, so `findim fAf ≤ r - 2` by
induction (`r = 1` is Input 2). Input 1 gives
`findim A ≤ 1 + 0 + (r-2) = r - 1`. The opposite algebra satisfies the
same hypothesis with the order reversed, so `findim A^op ≤ r - 1` too.
Claim 63(d) then makes `A` Gorenstein whichever side has finite `id`. ∎

**Corollary P81-2 (pruning row).** The quiver of a GSC counterexample
has an oriented cycle through at least two distinct vertices. With claim
73(b) — no local algebra is a counterexample — the quiver must have at
least two vertices AND a genuine cycle; loops alone never suffice.

## 2. What this closes, again

The same accounting as claim 79, one level sharper.

| quiver | shape | status |
| --- | --- | --- |
| `L1`, `L2` | one vertex | local, claim 73(b) |
| `LA` (`x:1→1`, `a:1→2`) | directed | closed by P81-1 |
| `AL` (`a:1→2`, `y:2→2`) | directed | closed by P81-1 |
| `L2A` (`x,y:1→1`, `a:1→2`) | directed | closed by P81-1 |
| `C2`, `C2L`, `K2R`, `C3` | has a `2`- or `3`-cycle | OPEN |

Consequences for the strata already run:

- P-68/P-69: the `L2A` block — 85 of the 135 orbits, the largest part of
  the stratum — is closed by P81-1 quite apart from `rad³ = 0`.
- P-71: of the 42 presentations in what was called the open region, 38
  are `L2A` and hence closed by P81-1. The remaining 4 are `C2L` and
  were all decided there (2 left Kasch, 2 by (C8)). **So the Loewy-4
  non-monomial stratum on these three quivers is now fully resolved**,
  and the 30 "undecided" rows are undecided only in the sense that the
  bounded search did not terminate; GSC holds for every one of them.
- P-72: the 5 rows where the radical-layer prune fired are all `L2A`,
  which is consistent — the prune fires exactly where a theorem already
  applies.

## 3. The frontier after this

A counterexample needs, over a finite field (claim 74(a)):

```text
a quiver with an oriented cycle through ≥ 2 vertices   P81-1
Loewy length ≥ 4, all four layers of infinite pd       claim 80(c)
a non-monomial ideal                                   claim 79(a)
not left Kasch                                         claim 73(f)
dim Σ^i(A_A) → ∞                                       claim 75(d)
```

On two vertices the smallest cyclic quivers are `C2` (`a:1→2`,
`b:2→1`), `C2L` (`C2` plus a loop) and `K2R` (`a,c:1→2`, `b:2→1`); on
three, `C3`. Their Loewy-4 non-monomial ideals — including ideals with
genuine degree-three generators, which no stratum has touched — are the
next stratum. Note how small the surviving list is: on `C2L` the whole
degree-two subspace stratum gave only 4 non-monomial Loewy-4
presentations, and all 4 are already decided.

## 4. Checks

- **Consistency with every computation in the thread.** No directed
  presentation ever showed the counterexample shape: P-68 (0 of 400),
  P-71 (0 of 42), P-56/P-66 (0 of 140). P81-1 says this had to happen.
- **Falsification test, complete on the stratum.** `findim ≤ 1` on
  `L2A` forbids a module of finite projective dimension `≥ 2`. Over ALL
  85 Loewy-4 orbit representatives, both sides, every simple module —
  340 bounded `pd` runs at bound 5, cap 80, 10.8 s — not one simple has
  finite `pd ≥ 2`. The finite values found are `pd 0` (85 times, the
  simple projective at the sink) and `pd 1` (6 times); everything else
  is unresolved at the bound, which is what infinite `pd` looks like
  here. A test that could have refuted the theorem did not.
- **It does not prove too much.** `Λ(q)` is local (`r = 1`), where the
  theorem gives `findim = 0` — true, and consistent with `id(_AA) = ∞`
  there. Cyclic quivers are untouched, so the theorem leaves the
  conjecture open, as it must.
