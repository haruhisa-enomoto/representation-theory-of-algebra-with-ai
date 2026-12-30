Date: 2026-07-16T15:00:59+09:00
Agent: claude
Type: theory
Campaign: universal-op-algebraically-closed
Strand: hom-matrix-pivot

# The two E-layer kill mechanisms (diagnostic on the D6 kill)

Failure-reason census over the complete E-enumeration of note
`2026-07-16-145747` (config [[0,1],[1,5]]; per residue-passing (Y, u),
every E with supp(u) <= E <= zero-locus tested, first failing layer
recorded):

    Y=(0,3), u = mouth (1,1):      E=supp fails SCHUR;
                                   4096 total: 4 schur / 2378 gate1 /
                                   1714 unimodularity
    Y=(0,4), u = projective P1:    E=supp fails UNIMODULARITY;
                                   64 total: 38 unimod / 26 gate1
    Y=(1,3), u = mouth + proj:     E=supp fails UNIMODULARITY (926/1122)
    (and symmetrically for the tau-translates)

Two clean mechanisms, each a candidate uniform lemma for all m, s:

## LEMMA SHAPE A (projective-trace block)

If supp(u) contains a projective-injective P of a non-simple
self-injective algebra, the smallest E fails unimodularity because
`H_PP = dim End(P) >= 2` (End(P) contains id and the top->socle loop —
the k[x]/x^2 escape H_EE = [2] is exactly this at its smallest).  Every
enlargement dies by unimodularity or gate 1 (empirically without
exception).  Candidate proofs: (i) pivot arithmetic — the P-diagonal
>= 2 forces an even principal minor unless offset by off-diagonal
structure, which gate 1 then blocks; (ii) module-theoretic — a
degeneration/Hom-order relation `P + T'' <=_Hom Y` (Y indecomposable
nonprojective, dvec equality) should contradict injectivity of P via
Bongartz-style cancellation.  Route (ii) would kill ALL projective
traces in the base case UNIFORMLY, for every algebra — worth proving
on its own.

## LEMMA SHAPE B (mouth-trace Schur block)

If u = e_S for a single stable brick S (tube mouth, [S,S] = 1), the
smallest E = {S} fails the SCHUR gate: there exist X, Z with
`[X,Z] < [X,S].[S,Z]` — two independent Hom-corridors through S exceed
the direct Hom space.  This is a hammock-thinness statement about
mouth modules of tubes; for D_{3m} quotients the witnessing (X, Z) sit
in the adjacent fan.  Enlargements die by gate 1 / unimodularity.

## Why this matters

The D_{3m} family kill for general m reduces to Lemma A + Lemma B +
"mixed traces inherit the blocks" (the (i,3) mixed case above fails
unimodularity through its projective part, consistent with A).  Both
lemmas are algebra-level (not per-quotient), so proving them closes
the family at ALL m, s in one stroke — and Lemma A is a general
statement about self-injective algebras that likely also serves the
U > 0 sectors of the frequency >= 1 families (where traces must also
route through projectives once the component carries no mass).

## Proposed ledger changes

- Record the two kill mechanisms and the diagnostic census; general-m
  closure of D_{3m} reduces to Lemma A + Lemma B + mixed inheritance.
