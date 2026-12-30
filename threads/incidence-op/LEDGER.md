# Thread: incidence-op

Status: dormant / legacy (last work 2026-07-14; campaign target subsumed by `op-invariance:14,31` for rep-finite Artin algebras and `op-invariance:38` for finite-size equidistribution of arbitrary-type incidence algebras over fields)
Active mode: none (dormant)
Last updated: 2026-12-30 (legacy & `op-invariance:38` sync)
Claim catalog: CLAIMS.md
Active state: none

## Owner direction

Prove graded OP, or failing that weak OP, for every representation-finite
incidence algebra of a finite poset over an algebraically closed field.
Opposite means poset dual.  Any certified graded-OP or weak-OP counterexample
among representation-finite algebras completes the campaign immediately,
even outside the incidence class.  Do not replace the theorem by another
bounded poset census or by classifying finite-type subspace posets.  A proper
subclass theorem, root-set equality without a closure theorem, or a
target-strength reduction does not complete the campaign.  Mandate:
`2026-07-12-1130-codex-campaign-mandate.md`.

A counterexample requires a note, machine-readable certificate, and
re-verification script under the thread's standard directories.

## Conventions

`k` is algebraically closed, `P` is a finite poset, and `I_k(P)` is its
incidence/category algebra.  The bound Hasse quiver identifies all parallel
saturated paths by commutativity relations, and

```text
I_k(P)^op ~= I_k(P^op).
```

Representation-finiteness is part of the target.  More generally `A` denotes
a basic finite-dimensional representation-finite algebra, modules are
**right** modules, and `n=|ind A|`.  Quotient closure means
`ind Fac(add C)=C`, including collective quotients of direct sums; submodule
closure is dual.  Write
`R_Q(A;q)=sum_{C in L_Q}q^|C|` and `R_S(A)=R_Q(A^op)`, where duality is only
the trivial half.  ORT grades by missing roots, so `|C_w|=N-ell(w)`.  Cite
notes by filename, never by legacy memo number.

## Current theory map

Graded and weak incidence OP follow from [op-invariance:31](../op-invariance/CLAIMS.md#31-quotientsubmodule-equidistribution)
([proof](../op-invariance/notes/2026-12-15-222135-quotient-submodule-equidistribution-artin-algebras.md), `proved/agent`, no independent audit or owner check).
Poset duality is the opposite-algebra operation. In this thread's
algebraically closed scope, the representation-directed input in
claim 6 also places these algebras under the earlier Bruhat-interval
theorem [op-invariance:14](../op-invariance/CLAIMS.md#14-representation-directed-graded-op).

Identifying the circuits of a *specified* Hom-adapted AIRT word
with the complete trace-minimal epimorphic implications is a further
question. On the asymmetric seven-point `GF(2)` heart of claim 12,
feasible deletion masks agree statewise with the lex-leftmost
reduced-subword supports. The cyclic one-sided identity for strong
Bautista steps is a different proposed mechanism.

Dismantling gives common-base surjections but not locally balanced fibers.
Cauchon/good-order and monomial-straightening hypotheses are sufficient only
when verified for the actual heart word.  Arbitrary PBW/PDS equality,
ordinary APR cross-invariance, and local fiber induction are refuted.

## Durable claims

The [catalog](CLAIMS.md) records the structural statements and the
obstructions to stronger assertions.

## Current opportunities

| ID | Question | Current leverage | Exact obstruction | Best next discriminator |
|---|---|---|---|---|
| O1 | Prove the Hom-adapted trace--sorting circuit equality for every representation-finite incidence heart. | Rows 6--9 construct the tilted heart, Hom-forward AIRT word, and exact complete trace system; row 12 is a large statewise witness; row 4 closes the Dynkin-Hasse quotient base. | Existence of the word/root set does not identify complete trace-minimal circuits outside that base; arbitrary PBW/PDS equality is false. | Prove that every complete trace-minimal epimorphism is exactly a suffix-descent circuit using the extra incidence-heart structure, or find a certified heart where the two circuit families differ. |
| O2 | Prove a cyclic one-sided profile identity for strong Bautista deletion steps and aggregate it globally. | Row 14 verifies every `A_3` reduced word, independently of raw PBW=PDS. | Ordinary APR is too weak, and the Boolean-Hall formulation without a new cancellation merely restates the aggregate comparison. | Establish the identity for the first genuine strong-Bautista heart step, including all direct-sum trace rules, then test composition over a dismantling sequence. |

## Corrections and durable obstructions

- **Arbitrary PBW/PDS equality is false.**  For
  `omega=123212=w_0(A_3)`, raw PBW right-ideal diagrams number 22 with
  profile `[1,3,4,5,5,3,1]`, while PDS diagrams number 24 with profile
  `[1,3,5,6,5,3,1]`.  This is not an OP counterexample because no
  Hom-adapted module heart realizing that bad word is asserted.
- **Good-order and monomial shortcuts are not universal.**  The diamond heart
  word is not commutation-equivalent to a Lusztig-good-order prefix, and the
  fixed five-point heart has genuine multi-term straightening, although both
  still pass raw=PDS statewise.
- **Ordinary APR cross-invariance is refuted.**  Radical-square-zero `A_3`
  and its ordinary APR reflection give cross-counts 18 and 24; the witness
  does not satisfy the strong Bautista hypothesis.
- **No locally balanced dismantling induction.**  Common-base maps exist, but
  the recorded finite-type specimens have unequal same-rank fibers at every
  available deletion point.  The remaining diagonal cancellation is
  target-strength.
- Canonical matrices, pointwise kernel/cokernel transforms, Auslander
  coordinate ideals, rejective layers, AR-mesh matroids, projective masses,
  Hom-Galois/common-sector maps, and Hall-coalgebra windows fail on the
  recorded battery.  These are mechanism obstructions, not OP witnesses.
- Do not enlarge or rerun the completed `4<=|P|<=6` incidence census solely
  for more positive evidence.
