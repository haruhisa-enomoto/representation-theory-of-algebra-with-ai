Date: 2026-07-13 01:00 JST
Agent: claude
Type: proof

# Theorem R: the rank polynomial of L_Q of any Nakayama algebra is a product of q-integers

Round-4 scope broadening (owner directive 2026-07-13 ~00:15 JST: wider
algebra classes; L_Q with its rank generating polynomial, and L_I, are
the primary objects; torsion enumeration dropped — well studied by
others). R_Q(A; q) := Σ_{T ∈ L_Q(A)} q^{#ind T}.

> **THEOREM R.** Let A be a basic connected Nakayama algebra (linear or
> cyclic quiver) with Kupisch series (c_1, …, c_n), i.e. c_a = the
> Loewy length of the projective P_a. Then L_Q(A) is the product of
> chains ∏_a {0, 1, …, c_a} via top-prefix vectors, and
>
>     R_Q(A; q) = ∏_{a=1}^{n} [c_a + 1]_q ,   [m]_q = 1 + q + ⋯ + q^{m−1}.
>
> In particular |L_Q(A)| = ∏ (c_a + 1), and R_Q(A; q) is palindromic,
> unimodal and log-concave for every Nakayama algebra.

PROOF. Every A-module is a finite direct sum of uniserials (Nakayama's
classical theorem; serial algebras). The uniserials with top S_a are
exactly the quotients M(a, j) of P_a, 1 ≤ j ≤ c_a, and the quotients of
M(a, j) are the M(a, j′), j′ ≤ j. If ⊕ M_i ↠ N with N uniserial, some
single M_i ↠ N: the images of the components are submodules of the
uniserial N, hence form a chain whose largest member is N; a submodule
of N containing the top of N equals N, and some component's image does
contain the top. Hence an additive subcategory T is quotient-closed iff
for each a the set {j : M(a, j) ∈ T} is a prefix {1, …, β_a}: the free
choice of β ∈ ∏ {0, …, c_a}. Since #ind T = Σ_a β_a, the generating
polynomial factors as stated. Products of q-integers are palindromic,
unimodal, log-concave (classical). ∎

Scope notes.
- No thinness is used: the theorem covers Loewy length k > n on the
  cyclic quiver, i.e. all BRAUER STAR algebras (symmetric Nakayama;
  e edges, multiplicity m): R_Q = ([em + 2]_q)^e... (with the
  convention c_a = em+1 for all a).
- PRIOR COVERAGE: every indecomposable over a Nakayama algebra is
  local, so A is in the CFY-distributive class and Theorem R is a sharp
  instantiation of the distributive product principle recorded at
  bh-campaign row 9 (Gottwald/CFY umbrella; attribution there
  unchecked). The Kupisch-explicit form, the Brauer-star corollary, and
  the elementary self-contained proof above are what this note adds;
  novelty of the statement itself should be assumed LOW (likely known
  to experts) — treat as a reference formula, not a paper claim.
- Cross-thread: gives a formula proof of "Nakayama ⟹ R_Q palindromic"
  (bh-campaign rows 21/28 recorded this empirically for the zoo's
  Nakayama members).

Machine verification (recorded in `li_rank_and_growth_v1` and the lib
tests): hereditary linear = Poincaré polynomial of S_{n+1} (ORT ✓);
k[x]/(x^t) = [t+1]_q (bh 2050 note §5 ✓); all thin grid points of
round 1; NON-thin cyclic Λ(2,3), (2,4), (2,5), (3,4): |L_Q| = (k+1)^n
and R_Q = ([k+1]_q)^n exactly (`subcat.repcensus` generic engine with
certified indecomposable lists).

## Proposed ledger changes

1. New row (Theorem R): as stated — proved/agent (unconditional),
   prior-coverage caveat recorded; evidence this note + lib tests +
   li_rank_and_growth_v1.
