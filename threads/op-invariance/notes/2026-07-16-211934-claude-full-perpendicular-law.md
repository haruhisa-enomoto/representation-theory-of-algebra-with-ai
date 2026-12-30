Date: 2026-07-16T21:19:34+09:00
Agent: claude
Type: computation+theory
Campaign: universal-op-algebraically-closed
Strand: hom-matrix-pivot

# The full perpendicular law: at full gates the cover kernel lies in
# the Geigle--Lenzing perpendicular category E-perp

Follow-up probe to notes 211331/211405, run on the same oracle cache
(inline extension of `experiments/op-invariance/kernel_semibrick_qpa.py`
machinery; 3,660 minimal-missing-quotient instances, 13 controls).

## Finding

At every FULL-gates instance (E passing G0+G1+G2, Q a minimal missing
quotient, K the minimal-cover kernel):

    Ext^1(add E, K) = 0        (all X in E, not merely cover summands),

computed as `Hombar(K, tau X) = 0` (injective-stable) by AR duality.
Zero violations at full gates; 2,180 violations at G0+G1-only strength
(e.g. 980 on star_tail, 406 on D4).  So the correct full-gates law is:

    K lies in the right perpendicular category
    E-perp = { M : Hom(add E, M) = 0 = Ext^1(add E, M) },

which is an exact extension-closed (wide) subcategory in the
Geigle--Lenzing sense.  Cover-rigidity `Ext^1(T_0, K) = 0` (note
211331) is the T_0-restricted corollary.

## Consequences and the sharpened conjecture

1. Semibricks in a wide subcategory are exactly direct sums of
   pairwise non-isomorphic simple objects of the wide subcategory they
   generate.  Combined with the rigid-semibrick law, the natural
   sharpening is:

   CONJECTURE (perpendicular-simples law).  At full gates, K is a
   multiplicity-free direct sum of simple objects of the wide
   subcategory E-perp, rigid there, with `dim Ext^1(Q, K_j) = 1`.

2. Stably, `Hombar(K, tau(add E)) = 0` together with
   `Hom(add E, K) = 0` says K inhabits the wall-avoiding window
   between the E-wall and its tau-translate — the same window
   geometry that claim 109 forces on Gate B invertible-pair
   transport.  The two campaigns' mechanisms now point at one
   geometric object; cross-campaign relevance flagged for the
   representation-directed coordinator.

3. Wakamatsu's lemma would give `Ext^1(E, K) = 0` if `add E` were
   extension-closed; it is not in general, and the G1-only failures
   show the law is genuinely gate-driven.  A proof must route the
   Schur gate (quotient-category Hom positivity, anatomy identity of
   note 200252) into extension-closure-like behavior at the minimal
   missing quotient — or through the brick-label/wide-subcategory
   literature (Demonet--Iyama--Reading--Reiten--Thomas; Asai
   semibricks; Jasso reduction), which is the designated next
   literature pass.

## Proposed ledger changes

- Fold the full perpendicular law into claim 112's
  verified-computationally clause (done in this synchronization) and
  point the Gate A discriminators at the perpendicular-simples
  conjecture.
