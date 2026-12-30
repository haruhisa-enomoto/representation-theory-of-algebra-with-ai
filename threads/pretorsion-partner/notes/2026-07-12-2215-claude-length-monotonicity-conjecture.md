Date: 2026-07-12 22:15 JST
Agent: claude
Type: computation

# Length monotonicity of the signed forcing order (conjecture)

Addendum to the 22:00 note.  In every forcing relation
theta_{s,M} > theta_{s',N} of all five decoded censuses (A2, A3
linear/rad^2/fork, lollipop rad^3 -- every arrow in the 22:00 tables),
the module length strictly increases:

  CONJECTURE (length monotonicity).  If theta_{s,M} >= theta_{s',N} in
  Con(PT(A)) with (s,M) != (s',N), then l(M) < l(N).

CONSEQUENCE.  Length monotonicity implies the missing INJECTIVITY of
(s, M) -> theta_{s,M} (21:40 note): mutual forcing between distinct
signed labels would give l(M) < l(N) < l(M), and between +M and -M would
give l(M) < l(M).  With Theorem F this would complete
  JIcon(PT(A)) = {+,-} x ind A
and exhibit Con(PT(A)) as the down-set lattice of a length-graded order
on signed indecomposables.

Status: verified-computationally on every arrow of the five decoded
forcing orders; open in general.  A natural proof route is a
label-length inequality for the congruence-propagation steps
(u,v) -> (u ^ z, v ^ z), (u v z, v v z) through the middle statistic
delta of Theorem C; not attempted in this session.

## A4-linear decode (follow-up to the 22:00 note)

The A4-linear forcing order was decoded after the 22:00 note.  It
matches the LINEAR SHOULDER CONJECTURE exactly: the full forcing
relation is the transitive closure of the shoulder arrows
  (+, M[a, b-1]) -> {+M[a,b], -M[a,b]},
  (-, M[a+1, b]) -> {+M[a,b], -M[a,b]},
with isolated elements +S_n (= +M[4,4]) and -S_1, and every arrow
strictly increases length.  Sample closures, exact against the data:
(+S2) forces +-{M[2,3], M[2,4], M[1,3], M[1,4]} (the mixed-sign
transitive closure through -M[2,3] and -M[2,4] is essential);
(+S3) forces +-{M[3,4], M[2,4], M[1,4]};
(-M[3,4]) forces +-{M[2,4], M[1,4]};
(+M[1,2]) forces +-{M[1,3], M[1,4]}.
Scope of the linear shoulder conjecture is now exact for equioriented
A_n, n <= 4, plus A3 rad^2 (where it holds in truncated form).

## Proposed ledger changes

- Attach to the congruence rows: the length-monotonicity conjecture and
  its implication (injectivity, hence the exact classification of
  JIcon(PT)); status verified-computationally in the five decoded cases.
