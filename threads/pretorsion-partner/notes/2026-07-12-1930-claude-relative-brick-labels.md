Date: 2026-07-12 19:30 JST
Agent: claude
Type: computation

# Relative brick labels in fixed-middle fibers

## Outcome

This attacks Frontier 7's NEXT item ("find intrinsic 'relative brick'
representatives" for the fixed-middle irreducible classes of row 43).
Fix an image-closed middle Z.  Call an indecomposable M a

  Z-BRICK  :<=>  M not in Z  and  End_A(M) / [Z](M,M) is a division
                 algebra  <=>  [Z](M,M) = rad End_A(M),

where [Z](M,M) is the space of endomorphisms factoring through add Z --
i.e. M is a brick of the stable quotient mod A/[Z] of rows 36/41.  At
Z = 0 these are the ordinary bricks.

FINDINGS (exact scope: every fiber of every stored complete census;
labeling statements verified in all 14 cases including A5 via
experiments/pretorsion-partner/pretorsion_relative_brick_probe.py with
paired data/results):

(T1)  Every surviving lift class [M] (= completely join-irreducible
      element of the fiber PT_Z, row 43) contains at least one Z-brick.
(T2') The minimal-length member of a surviving class is unique up to
      isomorphism.
(T3)  That minimal-length member is a Z-brick.
(T6') RELATIVE BRICK LABEL: for the cover j_M > K_M, among the label
      candidates
        B in ind(P_M) \ ind(K_M)  with  t_{K_M}(B) in Z
      there is EXACTLY ONE Z-brick.  All candidates lie in the class [M]
      (proved below); at Z = 0 the candidate set is T(M) ∩ K^perp and the
      statement is the classical brick labeling of covers of tors A.

(F1)  FALSE: "each surviving class contains exactly one Z-brick" -- for
      linear A3 and Z = add M[2,3], the class {S1, M[1,2]} survives and
      both members are Z-bricks.
(F2)  FALSE: "the label candidate is unique" -- for the lollipop (rad^3)
      at Z = 0, the cover 0 < add{S2, U2, U3} has all three uniserials as
      candidates; only the brick S2 is the label.  The corrected
      statement is T6' (unique Z-brick AMONG candidates), exactly as in
      the classical theorem.
(F3)  FALSE (converse direction): "a Z-brick outside the fiber bottom
      generates a surviving class."  Certified witnesses: D4_2in
      (arrows 1->4, 2->4, 4->3), module M10 with dimension vector
      (1,1,0,1), at both z = add M3 (M3 = the uniserial (0,0,1,1)) and
      z = add(S3 + M3): the class {M10} does not survive although M10 is
      a Z-brick not lying in the fiber bottom.  So the classical
      brick <-> CJI bijection does NOT extend to a bijection in general
      fibers; only the labeling direction survives.  Witness masks are
      stored in the probe's JSON (T4_fail entries).

GENUINELY RELATIVE BRICKS OCCUR: on the lollipop at Z = add S2, the cover
label is the length-2 uniserial U2, which is NOT a brick of mod A
(End U2 = k[x]/x^2) but becomes a brick after killing maps through Z
(x factors as U2 ->> S2 = soc U2 -> U2).  The relative theory is not a
reparametrization of ordinary bricks.

## Proved fragments

LEMMA 1 (candidates lie in the class).  If B in ind(P_M) \ ind(K_M), then
j_B = j_M.  Proof: j_B ≤ j_M since A_B ⊆ A_M gives P_B ⊆ P_M; if
j_B < j_M then j_B ≤ K_M (row 43: every concept strictly below j_M lies
below K_M), so B in K_M's first half -- contradiction.  ∎

LEMMA 2 (factorization trick; partial brick-ness).  Let B be a label
candidate and f in End(B) a non-isomorphism such that every
indecomposable summand of im f has lift strictly below j_M.  Then f
factors through Z.  Proof: each summand's lift lies below K_M, so
W := im f lies in K := first half of K_M; then W ≤ t_K(B) =: V, and
V in Z by the candidate property.  Corestricting f to V writes
f = (B -> V) followed by (V ↪ B), a factorization through the Z-object V.
∎

Lemma 2 proves the label is a Z-brick whenever no summand of any non-iso
endo image regenerates j_M itself; the remaining branch (a summand W' of
im f with j_{W'} = j_M) is exactly where minimal length enters:

LEMMA 3 (minimal-length members are K-bricks; reduction).  Let M0 be a
member of minimal length in a surviving class, K the first half of K_M.
Then every non-isomorphism f in End(M0) factors through the submodule
t_K(M0); in particular rad End(M0) ⊆ [K](M0, M0).  Proof: W := im f is a
proper submodule and a quotient of M0, so W in T+ and every
indecomposable summand W_l of W has j_{W_l} ≤ j_{M0}.  Equality would
make W_l a class member of length < ℓ(M0) (if W_l in Z its lift is the
fiber bottom < j_{M0}), contradicting minimality; so all lifts are
strictly below j_{M0}, hence ≤ K_M (row 43), hence W_l in K.  Thus
W ⊆ t_K(M0) =: V and f corestricts through V.  ∎

CONSEQUENT REDUCTION.  If additionally t_K(M0) in Z -- i.e. the
minimal-length member is itself a label candidate -- then
rad End(M0) ⊆ [Z](M0, M0), and since 1_{M0} cannot factor through add Z
(M0 not in Z is not a summand of a Z-object), [Z](M0,M0) = rad End(M0):
M0 is a Z-brick.  So T3, and the existence half of T6', both reduce to
the single open claim
  (*)  t_{K_M}(M0) in Z  for the minimal-length member M0.
Everything else in the labeling direction is Lemmas 1-3 plus uniqueness.

## Status summary

- Z-brick notion, T1, T2', T3, T6': verified-computationally, exact scope
  all 14 stored censuses, every fiber (thousands of survivor classes; see
  the probe's results table); Lemmas 1-3 proved, and T3 + existence in T6'
  reduce to the single claim (*) above.
- F1, F2, F3: refuted with certificates in the probe JSON (F2's witness
  also documents why the uncorrected T6 was wrong; the first scratch runs
  that produced it are superseded by the promoted probe).
- The natural proof frame for T6' is the stable quotient mod A/[Z]
  (row 41: the fiber order-embeds into pointed torsion theories there,
  and Z-bricks are its bricks); the obstruction is that the quotient is
  only pointed/preabelian, so the abelian brick-labeling proofs (DIRRT,
  Barnard-Carroll-Zhu style) do not import directly.

## Proposed ledger changes

- New row: relative brick labels (definitions + T1/T2'/T3/T6' as a
  conjecture package verified-computationally in all 14 cases; Lemmas 1-2
  proved/agent; F1-F3 refuted with certificates).  Evidence: this note;
  experiments/pretorsion-partner/pretorsion_relative_brick_probe.py +
  paired data/results.
- Frontier 7: replace "find intrinsic relative brick representatives" by
  the sharpened tasks: (i) prove claim (*) -- t_{K_M}(M0) in Z for the
  minimal-length member -- which by Lemma 3 yields T3 and the existence
  half of T6'; then uniqueness (plausibly via the stable quotient);
  (ii) characterize which Z-bricks label surviving classes (the F3
  witnesses show "outside the fiber bottom" is insufficient).
