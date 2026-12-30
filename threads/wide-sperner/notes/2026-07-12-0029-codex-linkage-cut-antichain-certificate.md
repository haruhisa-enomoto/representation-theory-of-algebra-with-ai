Date: 2026-07-12 00:29 JST
Agent: codex
Type: proof

# A failed symmetric linkage gives an explicit strong-Sperner witness

This note supplements the symmetric-linkage criterion in
`2026-07-11-2348-codex-symmetric-linkage-peck-criterion.md`.  It gives a
direct, purely order-theoretic conversion from a failed linkage min-cut to a
specific oversized union of antichains.  In particular, in the
rank-symmetric unimodal setting of `wide(A)`, a failed linkage is already a
counterexample certificate; a separate all-`d_k` computation is useful as a
cross-check but is not logically necessary.

## The cut-to-family theorem

Let `P` be a finite graded rank-symmetric and rank-unimodal poset of height
`n`, with rank sets `P_r` and Whitney numbers `w_r`.  Fix

    0 <= i < n/2,                 d = n-2i,

and let

    Q_i = P_i union P_{i+1} union ... union P_{n-i}.

A vertex cut from `P_i` to `P_{n-i}` means a set `C subset Q_i` meeting every
saturated path from rank `i` to rank `n-i`.

**Theorem.**  If `C` is such a cut and `|C|<w_i`, then `P` fails the
`d`-Sperner property.  More precisely, `Q_i minus C` is a union of `d`
antichains and

    |Q_i minus C| > S_d(P),

where `S_d(P)` is the sum of the `d` largest Whitney numbers.  Consequently,
if the maximum `i`-linkage flow is `f_i<w_i`, any minimum vertex cut produces
an explicit `d`-Sperner counterexample of excess

    w_i-f_i.

**Proof.**  A chain of `d+1` elements in `Q_i` must use all of its `d+1`
available ranks, hence is exactly a saturated path from `P_i` to
`P_{n-i}`.  The cut property therefore says that `Q_i minus C` has no chain
of `d+1` elements.  By Mirsky's theorem it is a union of `d` antichains.  A
fully explicit partition is obtained by assigning to each remaining element
the length, between `1` and `d`, of a longest chain in `Q_i minus C` ending
there; equal labels form antichains.

Rank symmetry and unimodality imply that the `d` ranks

    P_{i+1}, P_{i+2}, ..., P_{n-i}

are `d` largest ranks (ties are harmless): every one has size at least
`w_i`, while all omitted outer ranks have size at most `w_i`.  Hence

    S_d(P) = sum_{r=i+1}^{n-i} w_r = |Q_i|-w_i.

It follows that

    |Q_i minus C| = |Q_i|-|C| > |Q_i|-w_i = S_d(P).

For a minimum cut, Menger's theorem gives `|C|=f_i`, so the displayed excess
is exactly `w_i-f_i`.  This proves every assertion.  ∎

## Consequences

1. The contrapositive gives a direct half of the symmetric-linkage
   criterion without linear algebra: if `P` is strongly Sperner, then every
   symmetric-rank linkage exists.  Indeed, `d`-Sperner for `d=n-2i` rules out
   every cut smaller than `w_i`, and Menger supplies the linkage.
2. Together with Stanley/LGV for the converse, the linkage criterion now has
   certificates in both directions: disjoint paths certify Peckness, while a
   deficient cut certifies failure at the single, predetermined value
   `d=n-2i`.
3. A computational REFUTE arm need not search over `k` after a linkage
   failure.  It should output the cut, the longest-chain antichain coloring of
   `Q_i minus C`, and the exact excess `w_i-f_i`; an independent Greene--
   Kleitman `d_k` calculation remains a desirable audit.
4. In the representation-finite campaign, rank symmetry and unimodality are
   the standing known inputs.  Therefore any future failed linkage in a
   correctly reconstructed `wide(A)` is automatically a full strong-Sperner
   counterexample, not merely a failure of a sufficient test.

The theorem does not prove that the required cuts have size at least `w_i`.
It sharpens the remaining target and makes every possible failure locally and
exactly checkable.

## Proposed ledger changes

- Add `proved/agent`: for a rank-symmetric unimodal height-`n` poset, an
  `i`-linkage min-cut of size `f_i<w_i` explicitly yields an oversized union
  of `n-2i` antichains, with excess exactly `w_i-f_i`.
- Cross-reference this as the direct counterexample-certificate half of the
  symmetric-linkage criterion.  The main conjecture remains `open`.
