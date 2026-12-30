# Proof of the Genocchi identity for the pretorsion count of linear A_n

Date: 2026-07-11
Time: 19:20 JST
Agent: claude
Type: proof

Completes the note of 18:50 (§4): the identity announced there as
"delegated" is now proved. Produced by a within-session proof agent from
a self-contained specification; audited by the coordinating session
(the key algebraic identity re-expanded by hand; the Rank Lemma's case
analysis re-checked; the agent additionally machine-verified every
intermediate statement, scopes listed at the end). Conditionality:
the sum formula #PT = S(n) is Theorem T1's corollary (row 30, hence
conditional on row 1); the content below is unconditional combinatorics.

THEOREM. For n >= 1,
  S(n) := sum over beta ( prod_{d=1}^n (1 + c_d(beta)) )
        = B_{n+1}(1)
        = #{surjective pistols on {1,...,2n+2}},
where beta ranges over vectors with beta_a in {a-1,...,n},
c_d = #{a <= d : beta_a >= d and a <= s_d}, s_d = min{a : beta_a = d-1},
B_m are the Gandhi polynomials (B_1 = x^2,
B_{m+1}(x) = x^2(B_m(x+1) - B_m(x))), and a surjective pistol is a
surjection f: {1..2m} -> {2,4,...,2m} with f(i) >= i. Combined with the
classical Carlitz (1972) / Riordan-Stein (1973) / Dumont (1974)
resolution of Gandhi's conjecture, B_m(1) = |G_{2m+2}|, this gives

  #PT(k A_n linear) = |G_{2n+4}|   (unsigned Genocchi, OEIS A110501)

for all n. The pistols equality and everything before it is proved from
scratch; the final Genocchi label is a literature pointer (classical,
not source-checked locally).

PROOF.

Step 1 (lifespan reformulation; Rank Lemma). Row a is alive at time d
if a <= d <= beta_a; A_d = alive set at d (= E_d), D_d = rows dying at
d-1. Scanning d = 1..n, beta is equivalent to independent choices at
each step: a set S_d of old rows dying (S_d subset of A_{d-1}) and
whether the newborn row d is alive or born dead. RANK LEMMA: the factor
1 + c_d depends only on k = |A_{d-1}|, the aliveness of the newborn,
and the rank j of min S_d in A_{d-1}:
 - S_d empty, newborn alive: factor k+2, state -> k+1;
 - S_d empty, newborn dead (s_d = d): factor k+1, state -> k;
 - min S_d of rank j: s_d = min S_d, the alive rows below it are the
   j-1 rows of smaller rank (none dies, the newborn is above s_d), so
   factor j; if t further rows of rank > j die (C(k-j, t) choices), the
   state becomes k-1-t (+1 if newborn alive).
Hence S(n) = u_n(0) for the transfer recursion
u_{N+1}(k) = (k+2)u_N(k+1) + (k+1)u_N(k)
           + sum_{j=1}^k j sum_{t=0}^{k-j} C(k-j,t)(u_N(k-1-t)+u_N(k-t)).

Step 2 (the Gandhi operator). KEY IDENTITY (*): for all k >= 0 and all r,
 (k+2)r^{k+1} + (k+1)r^k
   + sum_{j=1}^k j sum_t C(k-j,t)(r^{k-1-t}+r^{k-t})
 = (r+1)^{k+2} - r^{k+2}.
[Inner sum = r^{j-1}(1+r)^{k+1-j}; then sum_j j a^{j-1} b^{k+1-j} with
a = r, b = r+1 telescopes twice to b^{k+2} - a^k b^2 - k a^k b; expand.]
So the one-step transfer sends the basis polynomial e_k = x^k to
(x+1)^{k+2} - x^{k+2} = (T e_k)(x) for the Gandhi operator
(Tf)(x) = (x+1)^2 f(x+1) - x^2 f(x); by linearity and induction
u_N(k) = (T^N e_k)(1), and (T^N 1)(x) = B_{N+1}(x)/x^2 by the defining
recurrence. Evaluating at x = 1: S(n) = u_n(0) = B_{n+1}(1).

Step 3 (pistols realize the Gandhi recurrence — self-contained).
With P_m(x) = sum over pistols f on {1..2m} of x^{|f^{-1}(2m)|}:
P_1 = x^2, and promotion/demotion of a proper subset S of the top fiber
(adjoining the two new points, which map to 2m+2 forcedly) bijects
pistols on {1..2m+2} with pairs (f', S), S proper subset of the top
fiber of f' (properness = surjectivity onto 2m); this gives
P_{m+1}(x) = x^2(P_m(x+1) - P_m(x)), so P_m = B_m and
B_{n+1}(1) = #pistols on {1..2n+2}.

Step 4: B_m(1) = |G_{2m+2}|: Carlitz, Norske Vid. Selsk. Skr. (1972);
Riordan-Stein, Discrete Math. 5 (1973); Dumont, Duke Math. J. 41 (1974)
(pistols and Dumont-permutation models). QED

Machine verification performed by the agent: brute-force S(n) for
n <= 7 vs A110501; Rank Lemma case analysis vs direct c_d for every
beta, n <= 6; identity (*) exactly for k <= 7 at five rational r;
transfer u_n(0) vs B_{n+1}(1) for n <= 12; P_m = B_m coefficientwise
for m <= 5; B_m(1) vs the power series of 2t/(e^t+1) for m <= 11.

REMARK (structure). The mechanism is pleasingly parallel to Theorem T2:
there, fibers of the phi-code were join-closed and gave the Bell
generating tree; here, the partner-count weights are rank-based and
give the Gandhi/Genocchi transfer. Both counts are governed by the
alive-interval scan of the row-prefix vector.

## Proposed ledger changes (await owner)

- Upgrade the 18:50 note's Genocchi row: #PT(kA_n^lin) = S(n) =
  B_{n+1}(1) = #surjective pistols on [2n+2] — proved/agent
  (this note; conditional on row 1 only through the sum formula);
  = |G_{2n+4}| via the classical Gandhi-conjecture theorem
  (literature pointer: Carlitz 1972, Riordan-Stein 1973, Dumont 1974;
  exact-source check pending if proved/literature status is wanted).
- Frontier 5 (linear A): count RESOLVED; remaining: q-refinements
  (|Z|-grading vs q-Genocchi/Gandhi polynomials — note the natural
  candidate: the second Gandhi variable already grades by the top-fiber
  size; find its module-theoretic meaning), and the n! conjecture.
