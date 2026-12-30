Date: 2026-07-16T20:06:49+09:00
Agent: claude
Type: theory+experiment
Campaign: universal-op-algebraically-closed
Strand: hom-matrix-pivot

# E-orthogonal kernels: the resolution collapses to length one

Same deep round; machine-first (one bug in the radical test caught by
its own absurd output — max length 0 — and fixed before any
conclusion was drawn).

## Finding (verified everywhere tested)

For every gate-1-passing E and every W outside E, the minimal right
add-E-approximation rho: T_0(W) -> W has E-ORTHOGONAL kernel:

    Hom(add E, ker rho) = 0,

equivalently m(T_0(W)) = u(W): the minimal cover's multiplicity
vector IS the fake trace vector — the numerical trace is realized by
the cover itself, and the iterated approximation-kernel resolution
terminates after ONE step.  Verified: all gate-1-passing (E, W) on
A3 and cyclic Nakayama rad^2 n=3 (max length 1, zero exceptions);
the Lambda(2,4) non-brick cover (kernel S-type, Hom(E, K) = 0 by
uniserial combinatorics).  Boundary case k[x]/x^2, E = {P}:
Hom(P, ker) != 0 there — and unimodularity fails: the phenomenon is
FORCED BY THE GATES, not by approximation theory alone (Wakamatsu
gives Ext-orthogonality, never Hom-orthogonality).

## Consequences if proved (E-ORTHOGONALITY LEMMA = new target)

1. Schur(V, W) = dim Hom_{C/[E]}(V, W) - [V, K_W]  (the anatomy
   identity with a PLAIN Hom correction; no recursion, no ladder
   termination needed — the termination question DISSOLVES).
2. (D)  <=>  [W, K_W] <= dim End_{C/[E]}(W) - 1; in the
   quotient-brick case: Hom(W, ker rho_W) = 0.
3. The (**) chain simplifies: delta_K(K) = [K,K] - 0 = [K,K] >= 1
   automatically when K != 0 (!!): u(K) = 0 makes T_K = 0, so
   delta_K(K) = [K,K] >= 1.  Then [K,T] - [K,Q] >= [K,K] -
   Ext^1(K,K) — and (**) becomes [K,K] > Ext^1(K,K): END-DOMINANCE
   of the kernel over its self-extensions.  For K with all summands
   K_i: sum [K_i,K_j] > sum Ext^1(K_i,K_j) — a Cartan-positivity-
   flavored statement (q_A(dvec K) > 0 for the Euler form in the
   hereditary case: POSITIVE DEFINITENESS of the Dynkin form!!
   hereditary rep-finite: q_A positive definite ==> [K,K] -
   Ext^1(K,K) = q(dvec K) >= 1: (**) PROVED for hereditary via
   Dynkin positivity, GIVEN the E-orthogonality lemma).

So the chain for the general case is now: E-ORTHOGONALITY LEMMA +
"[K,K] - Ext^1(K,K) >= 1" (= Euler-form positivity at kernels; for
non-hereditary the bilinear form argument needs its relative
version — the campaign's orbit identities live exactly there).

## Proposed ledger changes

- Record the E-orthogonal kernel finding + the collapse of the
  anatomy; new targets: E-ORTHOGONALITY LEMMA and kernel
  End-dominance; hereditary instance of the latter = Dynkin
  positivity (proved shape).
