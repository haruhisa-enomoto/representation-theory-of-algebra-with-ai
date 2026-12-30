Date: 2026-07-16T17:45:08+09:00
Agent: claude
Type: theory
Campaign: universal-op-algebraically-closed
Strand: hom-matrix-pivot

# THEOREM (singleton A'): no nonsimple projective-injective singleton
# passes the gates — top-socle Schur collision

The Zwara machinery of notes 182050/184150 is NOT needed for the
singleton case: it falls to a two-step arithmetic collision, uniform
over ALL representation-finite algebras (alg. closed field).

## Theorem

Let P be projective-injective, E = {P}.  If E passes unimodularity
(det H_EE = +-1) and the Schur gate (H/H_EE >= 0), then P is SIMPLE
(hence a semisimple block summand of Lambda).  In particular no
violation configuration with a nonsimple proj-inj singleton trace
exists: Lemma A' holds for |E| = 1 — with no base-case, trace, or
degeneration hypotheses at all.

## Proof

Let i = top vertex, nu = socle vertex of P (P = P_i = I_nu).  The
1x1 block H_EE = [dim End P], so unimodularity forces End(P) = k.
Both [S_nu, P] >= 1 (socle inclusion) and [P, S_i] = 1 (top
projection).  If S_nu and S_i lie outside E (true unless P is simple:
P in E is not a simple), the Schur gate at the pair (S_nu, S_i) reads

    [S_nu, S_i]  >=  [S_nu, P] . (dim End P)^{-1} . [P, S_i]  >=  1,

so Hom(S_nu, S_i) != 0, forcing S_nu iso S_i (simples over an
algebraically closed field).  Then the composite

    theta : P ->> top P = S_i iso S_nu = soc P c--> P

is a nonzero non-isomorphism (P nonsimple), so k = End(P) contains
{id, theta} linearly independent — dim End(P) >= 2, contradicting
End(P) = k.  Hence P is simple.  If P is simple projective-injective
it spans a semisimple block; any Y outside add P has [P, Y] = 0, so
the numerical trace u_P vanishes — no u_P >= 1 configuration.  QED.

## Remarks

1. The k[x]/x^2 escape (H_EE = [2]) is the theorem's second branch
   seen numerically: there top P = soc P and theta realizes the
   excess endomorphism.  The D6 witnesses (End(P) = 2) likewise.
2. The Zwara-side structure of 182050/184150 (P-purity, zero
   composition) remains proved and correct, but is superseded for
   |E| = 1; it stays relevant for the MIXED case (P in E with
   non-projective companions), where the Schur gate's correction term
   runs through H_EE^{-1} with mixed signs and the collision above
   does not directly apply.  General Lemma A' = extend the collision
   through the E-localization (Schur complement = Hom matrix of
   mod A/[E]; the theta-composite must survive the quotient).

## Proposed ledger changes

- Record the singleton A' THEOREM at proved/agent (proof above);
  general A' rescoped to the mixed-E case via localization.
