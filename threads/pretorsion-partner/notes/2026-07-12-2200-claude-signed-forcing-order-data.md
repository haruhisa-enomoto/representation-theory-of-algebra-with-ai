Date: 2026-07-12 22:00 JST
Agent: claude
Type: computation

# The signed forcing order of PT(A): decoded data

## Outcome

By Theorems C/E/F (21:10 and 21:40 notes), Con(PT(A)) is the down-set
lattice of the FORCING ORDER on the signed-label congruences
theta_{+,M}, theta_{-,M} (M in ind A): theta >= theta' iff collapsing a
theta-cover forces collapsing the theta'-covers.  This note records the
decoded forcing orders for five censuses (scratch decoder over the
promoted congruence probe's lattices; witnesses reproducible from
experiments/pretorsion-partner/pretorsion_congruence_probe.py data) and
what they suggest and refute.  Modules are written by dimension vector.

## Data (arrows = full forcing relation, not just covers)

A2 (1->2):  (+S1) and (-S2) each force {+P1, -P1}; +S2, -S1 isolated.

A3 linear (1->2->3), interval modules M[a,b]:
  (+S2)     forces +-M[2,3], +-M[1,3]
  (+S1)     forces +-M[1,2], +-M[1,3]
  (+M[1,2]) forces +-M[1,3]
  (-S3)     forces +-M[2,3], +-M[1,3]
  (-S2)     forces +-M[1,2], +-M[1,3]
  (-M[2,3]) forces +-M[1,3]
  isolated: +S3, -S1.

A3 rad^2: same pattern truncated at length 2 (no M[1,3] present):
  (+S2), (-S3) force +-M[2,3]; (+S1), (-S2) force +-M[1,2];
  isolated +S3, -S1.

A3 fork (1->2, 1->3), M12, M13, P1 = (111):
  (+S1)  forces +-M12, +-M13, +-P1
  (-S3)  forces +-M13, +-P1;   (-S2) forces +-M12, +-P1
  (+M13) forces +-P1;          (+M12) forces +-P1
  (-M13) forces -P1 ONLY;      (-M12) forces -P1 ONLY
  isolated: +S2, +S3, -S1.

Lollipop rad^3 (1->2, loop at 2), uniserials U_k at vertex 2 of length k,
V_k = the length-k indecomposable with top S1 (V2 = (11), V3 = (12) = P1,
V4 = (13)):
  (+S1) and (-S2) force +-{V2, V3, V4};  (-U2) forces +-{V3, V4};
  (-U3) forces +-V4;  (-V2) forces +-{V3, V4};  (-V3) forces +-V4;
  (+S2) forces {+V3, +V4, -V3, -V4};  (+U2) forces {+V3, +V4, -V4};
  (+U3) forces {+V4};  (+V2) forces {+V3, +V4};  (+V3) forces {+V4};
  isolated: -S1; and NOTHING forces +-U2, +-U3.

## Observations

1. LINEAR SHOULDER PATTERN (exact for A2, A3 linear, A3 rad^2): the
   forcing covers are precisely
     (+, N/soc N) -> {+N, -N}   and   (-, rad N) -> {+N, -N}
   for every indecomposable N of length >= 2 -- the two AR-style
   "shoulders" of N -- and the full order is the transitive closure.
   Sources: +S (S a socle-only simple) and -S (S a top-only simple) are
   isolated exactly when no N has that shoulder.
2. REFUTED AS A GENERAL RULE: on the fork, (+M13) forces +-P1 although
   M13 is neither shoulder of P1; on the lollipop the shoulder arrows
   into +-U2 (both shoulders S2) are ABSENT, and +-U2, +-U3 are minimal.
   Note U2, U3 are the non-brick indecomposables (nontrivial
   endomorphisms through the loop) -- the failure of shoulder arrows
   into them and their forcing-minimality suggest brick-sensitivity.
3. SIGN ASYMMETRY IS REAL: (-M13) forces -P1 but not +P1 (fork);
   (+U2) forces -V4 but not -V3 while forcing +V3, +V4 (lollipop);
   (+V2) forces only plus-labels.  Any correct general rule must break
   the +- symmetry that the linear cases display.
4. Module duality D: A ~ A^op exchanges (+,M) with (-,DM) and reverses
   nothing else; all tables above are consistent with this.
5. Together with the injectivity check (21:10 probe: the 2#ind theta's
   are pairwise distinct in all five cases), the forcing order on
   {+,-} x ind A determines Con(PT(A)) completely in scope.

## Status

- Verified-computationally: the tables above, exact scope the five
  listed cases.  (The A4-linear decode was launched and will extend the
  linear-shoulder scope when it lands; whatever returns goes in a
  follow-up note.)
- The linear shoulder pattern is a conjecture for equioriented A_n; the
  general rule is open and is now the concrete content of Frontier 1's
  congruence half, alongside injectivity.

## Proposed ledger changes

- Attach to the Theorem C-F congruence rows: the signed forcing order
  is a new finite combinatorial invariant of A; decoded tables for the
  five small censuses as above; the linear shoulder conjecture; the
  fork/lollipop refutations of its general form and the observed sign
  asymmetry and brick-sensitivity.
