Date: 2026-07-13 02:30 JST
Agent: claude
Type: computation

# Nakayama pretorsion lattices: pure-Python model, new censuses, new laws

## Outcome

A GAP-free combinatorial model of PT(Lambda) for Nakayama algebras
(experiments/pretorsion-partner/pretorsion_nakayama_model.py with paired
data/results), with two rigorous foundations:

 (i) simple tops make Gen-closure equal single-quotient closure (the
     epimorphism component argument of the 23:00 note, fragment (i)),
     so L_Q = head-closed sets of uniserials and L_S = tail-closed sets
     -- the row 22 overcounting trap cannot occur for serial algebras;
 (ii) traces and reject quotients of uniserials are longest tails /
     longest heads-that-embed, and Theorem A's criterion (row 1) becomes
     length comparisons of tails of uniserials.

VALIDATION: the linear cases reproduce the stored QPA censuses exactly
(A2 17, A3 155, A3 rad^2 91, A4 2073, A5 38227), pure Python,
milliseconds-to-seconds per algebra (owner's Python-first directive).

CENSUS (uniform truncations rad^l = 0; full table in the results file):

| algebra | |PT| | torsion | JI = 2#ind | SD |
|---|---:|---:|---|---|
| linear n=4, l=2 / 3 | 489 / 1273 | 29 / 37 | yes | both |
| linear n=5, l=2 / 3 / 4 | 2627 / 10435 / 24051 | 70 / 98 / 118 | yes | both |
| cyclic n=2, l=2 / 3 / 4 | 29 / 65 / 121 | 6 / 6 / 6 | yes | both |
| cyclic n=3, l=2 / 3 / 4 | 155 / 559 / 1503 | 14 / 20 / 20 | yes | both |
| cyclic n=4, l=2 / 3 | 833 / 4561 | 34 / 50 | yes | both |

FINDINGS:

1. SEMIDISTRIBUTIVITY ACROSS THE CLASS.  Every Nakayama case satisfies
   both semidistributive laws -- as Theorem SD predicts (uniserials have
   simple top and socle).  Together with the 14 QPA censuses (every
   SD-failure there is non-Nakayama), this supports:
   CONJECTURE NAK.  For representation-finite Lambda, PT(Lambda) is
   semidistributive iff Lambda is a Nakayama algebra.  The direction
   Nakayama => SD is already a THEOREM (Theorem SD); the converse is
   "simple tops + simple socles => serial", which should follow from
   CFY Theorem 4.7's quiver classification (each vertex with in- and
   out-degree <= 1 forces a linear or cyclic quiver, and any admissible
   quotient of such is Nakayama) -- pending the row 0 source check.
2. IRREDUCIBLE COUNT.  #JI(PT) = 2 #ind in every Nakayama case (the
   submodule geometry has exactly #ind copoints), extending the linear
   pattern of Theorem I's corollary to the whole class, cyclic included.
3. A TRANSFER LAW FOR rad^2 = 0.  The l = 2 counts satisfy
     x_n = 5 x_{n-1} + 2 x_{n-2}
   in BOTH boundary conditions: linear 3, 17, 91, 489, 2627 (x_1 = 3,
   x_2 = 17) and cyclic 29, 155, 833 (n = 2, 3, 4).  Same recurrence,
   two initializations -- the classic signature of one transfer matrix
   (boundary vector vs trace), exactly parallel to the Gandhi-operator
   proof of the Genocchi count (19:20 note of 2026-07-12).  Status:
   verified-computationally at the listed sizes; the pair criterion for
   l = 2 is column-local, so a transfer-matrix proof looks routine and
   is left as a designated task.
4. CYCLIC CURIOSITIES.  Torsion counts stabilize in l (6,6,6 at n = 2;
   14,20,20 at n = 3) -- compare Adachi's tau-tilting classification for
   Nakayama algebras (literature crosscheck pending).  The coincidence
   |PT(cyclic(3,2))| = 155 = |PT(kA_3)| is noted; the lattices should be
   compared before calling it accidental.
5. SELF-DUALITY holds again (cycle/line reversal), so the cyclic
   Nakayama PT's are new self-dual semidistributive lattices with their
   own count sequences (29, 65, 121, ... at n = 2 awaits an OEIS/closed
   form).

## Coxeter-theoretic direction (recorded)

For the hereditary linear case the permutation-pair theorem (18:50 note
of 2026-07-11) realizes PT(kA_n) inside S_{n+1} x S_{n+1}; the cyclic
Nakayama analogue should live in the AFFINE symmetric group's
combinatorics (tails/heads of uniserials on a cycle = windows of
periodic sequences), and the truncation l plays the role of a
translation bound.  Making PT(cyclic Nakayama) a lattice on affine
permutation data -- and comparing the l = 2 transfer matrix with Gandhi-
type operators -- is proposed as the Coxeter-side frontier item.

## Proposed ledger changes

- New row: the Nakayama model (foundations (i)-(ii)), its QPA validation,
  and the census table; findings 1-5 with statuses as stated
  (verified-computationally; CONJECTURE NAK with one direction proved).
- Frontier: transfer-matrix proof of the rad^2-zero law; OEIS/closed
  forms; Adachi crosscheck; general Kupisch series (the model extends
  trivially); affine-permutation model for cyclic Nakayama.
