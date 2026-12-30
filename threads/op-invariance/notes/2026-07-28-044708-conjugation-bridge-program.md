# The conjugation bridge: unified target for the rest of Lemma 9

Date: 2026-07-28T04:47:08+09:00
Agent: claude
Thread: op-invariance
Depends on:
`notes/2026-07-28-044311-exchange-bridge-braid-and-backward-ladder.md`.

## 1. The word model behind the proved bridges

Along an excursion the section value transforms by the trade letters:
`gamma_{i} = u_i . gamma_{i-1}`.  Between consecutive crossings
(values `alpha_t`, `alpha_t'`) the accumulated action gives a
CONJUGATOR word `w` with

```text
w . alpha_t' = alpha_t ,     i.e.   r_t . w = w . r_t'
```

as group elements.  In the exchange bridge `w = bacb`
(`(bacb).alpha_c = alpha_a`), and the L-end identity
`P_0.a = P_4.(bcaba) = P_4.(cbacb) = X` is precisely the relation
`t.w' = w.t'` read through reduced-word transition invariance.  In
the same-letter bridges (star, chain, Prepend) `w` fixes `alpha_t`
and the identity degenerates to the shared-`x`-coordinate fact.

The section's REFLECTION is a trade invariant; the value is its root
in moving coordinates.  A deletion class is reached from a crossing
by cutting the occurrence; transporting the cut along the section is
conjugation of the occurrence's letter through `w`.

## 2. The unified statement (target)

**Conjugation bridge (to prove).**  Let `c_0 = (X, Y_0)`,
`c_1 = (X', Y')` be consecutive crossings of a section with values
`alpha_t, alpha_t'` and conjugator `w`.  Then:

1. (Backward ladder / L-end)  For any `P' in preim[t'][X']`, the
   chain obtained by advancing `P'` along the appropriate reduced
   spelling lands in `preim[t][X]`; definedness of every step is
   forced by the excursion's own definedness data through the
   two-way step-lemma dictionary (as in the exchange bridge's
   Section 2-3), with convexity and prime splits as the only tools.
2. (Interleaved merge)  The bridge's `y`-side advances the
   `t`-interleaved collision word; jump collisions are absorbed by
   `m = 3` braid moves at the state level (reduced-word invariance),
   which is exactly how the deleted letter changes (`t`-deletions
   become `t'`-deletions).
3. Together these realize `D(c_0) = D(c_1)` uniformly — subsuming
   residue items (i) mixed sides, (ii) non-squarefree towers and the
   `u = t` stall, (iii) letter-changing exits at height `>= 4`.

Every bridge proved so far (Lemmas 6/7/8, fiber collisions,
conjugated collisions, star, chain, Prepend at all heights, exchange)
is an instance.  The two general obligations are:

- the DICTIONARY LEMMA: every definedness requirement of the bridge
  words transports, via the two-way step lemma, to a crossing-level
  fact implied by the excursion's data (the exchange bridge's
  dictionary is the worked height-3 case); the value-absence
  invariant and the Prepend identities (`rho_j = gamma_{j-1}`,
  `eta_j = gamma_j`) are its anchored special cases;
- the MOUNTAIN NORMAL FORM: a zigzag `x`-walk decomposes into
  mountains; the bridge processes them with braid merges at the
  valleys (the collision points), one merge per jump, as in the
  exchange bridge.

## 3. Why this should close

The state after a reduced, length-additive word depends only on the
group element (`z.w = N((uw)^{-1}) cap Sigma`).  All bridge equalities
are therefore ELEMENT identities; only definedness (length
additivity) is combinatorial, and definedness is exactly what the
excursion witnesses.  The remaining mathematics is bookkeeping the
dictionary in general position — a finite, local analysis per trade
type, with the `-2` block, B1/B3 smallness, convexity, prime split,
and complement peel as the complete toolkit.

Next steps: (a) prove the dictionary lemma for a single arbitrary
trade adjacent to a crossing-anchored run (all four side/type
combinations); (b) mountain normal form; (c) assemble with the
measure induction of the assembly note; then general R-connectivity
per claim 25, and O2 consistency follows for every simply-laced
graph.
