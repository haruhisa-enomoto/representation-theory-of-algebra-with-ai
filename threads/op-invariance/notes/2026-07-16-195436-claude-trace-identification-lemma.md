Date: 2026-07-16T19:54:36+09:00
Agent: claude
Type: theory
Campaign: universal-op-algebraically-closed
Strand: hom-matrix-pivot

# TRACE IDENTIFICATION LEMMA: fake traces are real below dim Q,
# and (D) holds there

Same deep round.  Two proved steps that ground the (**) program in
actual module theory.

## Lemma (trace identification) — proved

Let E pass unimodularity and gate 1, W any module whose E-trace
submodule t_E(W) (sum of images of all maps from add E) lies in
add E.  Then the numerical fake trace satisfies T_W iso t_E(W).
Proof: every map X' -> W lands in t_E(W), so [X', t_E(W)] = [X', W]
for all X' in E; H_EE-invertibility identifies multiplicity vectors,
and gate-1 integrality matches u(W).  QED

## Corollary ((D) with genuine traces) — proved

For W indecomposable, W notin add E, with t_E(W) in add E:

    delta_W(W) = [W, W] - [W, t_E(W)] >= 1.

Proof: composing any W -> t_E(W) with the inclusion t_E(W) c--> W
embeds Hom(W, t_E(W)) into End(W); the images all have image inside
the PROPER submodule t_E(W) (proper since W notin add E while
t_E(W) is), hence are non-surjective, hence non-iso, hence lie in
rad End(W): [W, t_E(W)] <= dim rad End(W) = [W, W] - 1 (algebraically
closed).  QED

## Where the hypothesis holds (minimality bookkeeping)

Summands of t_E(W) are indecomposable quotients of add E of dim <=
dim W.  With Q a MINIMAL-dimensional missing quotient: every such
summand of dim < dim Q is in add E.  Hence:

- (D) holds at every W with dim W < dim Q (in particular all small
  cover-kernel summands);
- at W = Q itself, delta_Q(Q) >= 1 holds by the no-splitting bound
  (180145, rigidity-free) — so (D) is proved at Q too;
- remaining (D)-hole: kernel summands with dim >= dim Q whose trace
  might contain missing quotients.

## Remaining content of (**) after this round

(i) off-diagonal accounting: [K,T] - [K,Q] >= delta_K(K) -
Ext^1(K,K) can stall if cross-terms Ext^1(K_i, K_j) exceed the
diagonal Green's mass; the data (gap = 1 exactly) says the balance
is always positive by exactly one — the proof should pick a good
summand (tau-extremal) or run the Laplacian across Q's mesh;
(ii) the K in add E rider (gate 1 forces m(T_0) >= m(K); one hand
instance shows gate 1 failing there — prove it always does);
(iii) big-kernel summands (dim >= dim Q) for (D).

## Proposed ledger changes

- Record the trace identification lemma and (D)-with-genuine-traces
  at proved/agent; remaining (**) content = (i)-(iii).
