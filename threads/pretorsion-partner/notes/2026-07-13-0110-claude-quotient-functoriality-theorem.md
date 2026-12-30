Date: 2026-07-13 01:10 JST
Agent: claude
Type: proof

# The quotient functoriality theorem and annihilator monotonicity

## Outcome

This completes program (a)-(b) of the 00:40 note.  A finite-dimensional
over any field, I a two-sided ideal, mod A/I = the I-killed modules.

THEOREM Q (quotient functoriality).  The restriction
  res_I : PT(A) -> PT(A/I),   (T,F) |-> (T ∩ mod A/I, F ∩ mod A/I)
is a surjective lattice homomorphism; in representation-finite type its
kernel Psi_I is a lattice congruence of PT(A).

COROLLARY A (annihilator monotonicity of the signed forcing order).
If theta_{s,M} >= theta_{s',N} in Con(PT(A)) (notation of the 21:40
note), then ann(N) ⊆ ann(M).  In particular mutual forcing implies
equal annihilators, and (taking I = rad^k) Loewy length is monotone:
LL(M) <= LL(N).  This proves a strengthened form of half the
length-monotonicity conjecture (22:15 note) and settles injectivity of
(s,M) -> theta_{s,M} across distinct annihilators; only labels with
EQUAL annihilators remain to be separated.

## Sublemma (relative invisibility of the non-I-killed world)

For X in mod A/I and ANY full additive classes C, H of mod A:
  t_C(X) = t_{C ∩ mod A/I}(X),    r_H(X) = r_{H ∩ mod A/I}(X).
Every A-submodule of X lying in C is I-killed, giving the trace claim;
every map from X to an H-object has I-killed image lying in
H ∩ mod A/I, giving the reject claim.  (Fragment 1 of the 00:40 note is
the case of the two halves of a pretorsion theory.)

## Proof of Theorem Q

Well-definedness and order-preservation are the 00:40 note's Fragment 1.

Restriction commutes with based forcing.  Fix a second half G in L_S(A)
and a seed W of I-killed modules, and let H_i be the stages of the
based forcing computing mp^A(-) (second-half version of the based
Proposition, 23:00 note): closure cl_S, trace transfer, relative
criticality with respect to the relevant first half; similarly on the
first-half side with cl_Q and the dual rules.  CLAIM: for every stage,
  H_{i} ∩ mod A/I  =  the corresponding A/I-stage over the restricted
  data.
Induction.  For the rules: an I-killed X is trace-transfer-forced over
A iff its trace (I-killed) lies in H_i ∩ mod A/I, which by induction is
the A/I-stage; rejects match by the Sublemma, so the criticality rules'
hypotheses -- which involve only quotients and submodules of the
I-killed X -- agree as well.  For the closures: an I-killed submodule W
of a finite sum of stage objects Y_1 + ... + Y_k satisfies
W ⊆ (Y_1 + ... + Y_k)[I] = Y_1[I] + ... + Y_k[I], and each I-socle
Y_j[I] is a stage object (stages are submodule-closed) lying in
mod A/I, hence an A/I-stage object by induction; dually an I-killed
quotient W of Y_1 + ... + Y_k is a quotient of
Y_1/IY_1 + ... + Y_k/IY_k (the epimorphism kills I(Y_1 + ... + Y_k)),
and each Y_j/IY_j is a stage object (stages are quotient-closed) in
mod A/I.  So no closure step creates I-killed elements outside the
A/I-closure.  ∎ (claim)

Surjectivity.  Given (U,V) in PT(A/I): U in L_Q(A) and V in L_S(A)
outright (quotients and submodules of I-killed modules are I-killed).
Set F := mp^A_U(V), the least A-partner of U containing V (row 39).
Then res_I(U, F) = (U, F ∩ mod A/I), and by the claim (based forcing
over U with seed V) F ∩ mod A/I equals the least A/I-partner of U
containing V, which is V itself.  So res_I(U, F) = (U, V).

Homomorphism.  First coordinates of meets are intersections and restrict
trivially; the second coordinate of a meet is mp^A_{T ∩ T'}(F v F'),
whose restriction is, by the claim, the based minimum over A/I of the
restricted seed (F v F') ∩ mod A/I = (F ∩ mod A/I) v (F' ∩ mod A/I)
(Fragment 2, the one-sided L_S-homomorphism), i.e. exactly the second
coordinate of the meet of the restrictions.  Joins are dual, using the
first-half based forcing and the L_Q-homomorphism.  ∎

## Proof of Corollary A

For an indecomposable N, the boundary prime p_{+,N} has endpoints
((Gen N)\N, mod A) and (Gen N, mod A); res_I identifies them iff no
I-killed module separates Gen N from (Gen N)\N, i.e. iff N is NOT
I-killed; the same holds for p_{-,N} on the upper boundary (Cogen N).
So: Psi_I collapses p_{s,N} iff N is not killed by I.

Now suppose theta_{s,M} >= theta_{s',N}, i.e. con(p_{s',N}) is
contained in con(p_{s,M}); then every congruence collapsing p_{s,M}
collapses p_{s',N}.  Applied to Psi_I this says: if M is not I-killed
then N is not I-killed; contrapositively, N I-killed implies M
I-killed.  Taking I = ann N (which kills N) gives ann(N) ⊆ ann(M);
taking I = rad^{LL(N)} gives LL(M) <= LL(N).  ∎

## Remarks

1. Theorem Q is a pretorsion analogue of the localization/functoriality
   results for one-sided lattices; note res_I needs no exactness or
   recollement input -- the based-forcing calculus is the whole proof.
2. The congruence supply {Psi_I} embeds the (finite) lattice of
   "annihilator-closed" ideal cuts into Con(PT(A)); composed with the
   signed-label classification (Theorems E/F), which labels survive
   res_I is read off from ann(N) alone.
3. The A2-chain example A = k[x]/x^2, I = (x): PT(A) is a 5-chain,
   PT(k) a 3-chain, res_I the middle-collapsing surjection -- the
   smallest instance of Theorem Q.
4. Still open toward full injectivity: separate theta_{s,M} and
   theta_{s',N} for M ≇ N with ann M = ann N (and the +/- pair at one
   M); the strict length version of monotonicity also remains.

## Proposed ledger changes

- New row: THEOREM Q (res_I: PT(A) ->> PT(A/I) surjective lattice
  homomorphism; congruences Psi_I) with COROLLARY A (annihilator and
  Loewy monotonicity of the signed forcing order), proved/agent
  (claude 2026-07-13; inputs: rows 25/39, Theorem PHI's based forcing,
  Theorems E/F).
- Frontier (congruence half): injectivity now open only within equal
  annihilators; the forcing order lives on {+,-} x ind A graded by the
  annihilator poset.
