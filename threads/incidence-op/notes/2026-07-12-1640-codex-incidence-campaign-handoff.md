Date: 2026-07-12 16:40 JST
Agent: codex
Type: handoff

# Incidence OP campaign handoff: a canonical root word, one exact circuit gap

## Outcome

The campaign did **not** reach any of its three completion conditions.  There
is no proof of graded Incidence OP, no proof of weak Incidence OP, and no
certified OP or weak-OP counterexample.  The incidence target remains open.

It did produce a fairly rigid full-class framework and localize the missing
theorem to one exact combinatorial statement.

> **Trace--sorting circuit lemma (open).**  Let `B` be a
> representation-finite incidence algebra over an algebraically closed field.
> Label the positions of its Hom-adapted AIRT reduced word by the
> indecomposable `B`-modules.  Then the feasible deletion sets from
> `ind B` under complete quotient closure are exactly the lexicographically
> first reduced-subword supports of that word.

Here complete quotient closure means quotients of direct sums.  Equivalently,
the inclusion-minimal trace implications

```text
T => Z,       Tr_T(Z)=Z,
```

must equal the rooted circuits of the sorting antimatroid.  This statement
would imply the target through the opposite/reversed word and Bruhat
inversion.  At present it is not an independently proved reduction: it is
target-strength and remains the gap.

The strongest positive evidence is statewise, not merely numerical.  For the
non-self-dual seven-point incidence algebra

```text
I_GF(2)(([2] x [4]) minus {(0,2)}),
```

there are 47 indecomposables, 469 nontrivial complete trace rules, and
1,059,840 quotient-closed states.  Under the reconstructed Hom-adapted `E7`
word

```text
12345123645123645127364512345612345612346123163,
```

the quotient-deletion and sorting families agree on every labelled state:

```text
statewise symmetric difference = 0.
```

This is a fixed `GF(2)` certificate, not a theorem for the class.

## Full-class results obtained

The campaign established the following at `proved/agent` status.

1. Every representation-finite incidence algebra is l-hereditary and
   representation-directed.  Each connected component has a sincere
   directing indecomposable and is therefore a representation-finite tilted
   algebra.  Over an algebraically closed field it is strongly simply
   connected and dismantlable.  The hereditary source of the tilt need not
   be Dynkin; affine and wild hereditary sources cannot be excluded.

2. For every representation-finite tilted algebra, the AIRT two-sector word
   is reduced and its inversion sequence labels all indecomposables.  Its
   first occurrences label exactly the indecomposable projectives, and word
   reversal gives the opposite root order.

3. The AIRT order is Hom-forward.  Every Hom-forward total order is obtained
   in the same module-labelled commutation class, so the associated sorting
   antimatroid does not depend on the chosen Hom-forward linear extension.

4. Quotient closure has an exact field-free Boolean Hall description: for
   `C subset ind B` and `D=ind B minus C`, `add C` is quotient closed exactly
   when the module classes with a summand in `D` form a right ideal of the
   Boolean Hall support semiring.  This retains collective epimorphisms from
   arbitrary direct sums and yields the complete trace Horn system.

Together, these remove the choice of root word, the choice of Hom order, and
the direct-sum issue.  They do not identify the Hall/trace circuits with the
sorting circuits.

## Hard positive certificate

The seven-point specimen is representation finite by Loupias subtraction
from the positive-definite `E8` grid and is visibly non-self-dual.  Exact QPA
enumeration over `GF(2)` gives

```text
|ind B|=47,
|L_Q(B)|=|L_S(B)|=1,059,840,
R_Q(B;q)=R_S(B;q),
```

with a non-palindromic common profile.  An independent `E7` root enumeration
gives a principal Bruhat interval with the same rank distribution.  The
stronger Hom-adapted certificate then identifies all 1,059,840 labelled
states, rather than only their ranks.  The arbitrary `E7` chamber does not
give this statewise match; the Hom-adapted chamber is essential.

The durable statewise artifacts are

```text
experiments/incidence-op/e7_grid_hom_sorting_certificate.py
data/incidence-op/e7_grid_hom_sorting_certificate.json
results/incidence-op/e7_grid_hom_sorting_certificate.md
```

## Exact boundaries of the main proof routes

1. **Arbitrary PBW/PDS is false.**  For the reduced `A3` word `123212`, raw
   PBW right-ideal diagrams have profile
   `[1,3,4,5,5,3,1]` (22 states), while PDS diagrams have
   `[1,3,5,6,5,3,1]` (24 states).  Thus a proof must use the fact that the
   word comes from an actual Hom-adapted heart.

2. **Cauchon/good-order methods are sufficient only under extra hypotheses.**
   Good-order prefixes give raw-right containment in PDS, and equality follows
   from monomial straightening or plane-support completeness.  Actual
   incidence-heart words need not be commutation-equivalent to good-order
   prefixes, and their straightening may have multiple terms.  The tested
   hearts nevertheless still satisfy statewise equality.

3. **Ordinary APR cross-invariance is false.**  Radical-square-zero `A3` and
   its classical APR reflection have cross-counts 18 and 24.  Under the
   stronger Bautista deletion hypothesis, the remaining aggregate statement
   is the independent cyclic identity

   ```text
   P_R(s_i tau;t)=P_L(tau s_j;t),       s_i tau=tau s_j.
   ```

   It holds for every reduced expression of `w_0(A3)`, including the bad PBW
   word, but no general proof or strong-step counterexample was found.

4. **Dismantling gives exact base maps but no balanced fibers.**  The common
   image functor

   ```text
   F_im(N)=(N, im N(h), epi, mono)
   ```

   is fully faithful, preserves and reflects monomorphisms and epimorphisms,
   and induces surjections onto both deleted closure systems.  On all three
   doubly irreducible points of the seven-point specimen, however, the Q and S
   fiber aggregates differ at every base rank, even though the final diagonal
   profiles agree.  Hence no choice of dismantling point supplies a rankwise
   induction.

5. Dimension-vector duality, canonical matrices, pointwise
   kernel/cokernel transforms, Auslander-coordinate ideals, rejective layers,
   AR-mesh matroids, projective masses, same-boundary fibers, and Hall
   coalgebra windows all fail already on the campaign battery.  These are
   mechanism obstructions, not OP counterexamples.

## Recommended continuation

There are two honest continuations, neither presently dominates the other.

- Prove the trace--sorting circuit lemma specifically for Hom-adapted AIRT
  heart words.  The most promising local formulation is to show that every
  complete trace-minimal epimorphism is exactly a suffix-descent circuit.
- Prove the cyclic one-sided Hall identity only for strong Bautista steps and
  aggregate those steps along dismantlability.  This is weaker and bypasses
  the false arbitrary-word PDS bridge, but it currently has no statewise map.

A further coordinate, fiberwise, or arbitrary-root-word reformulation would
repeat a certified dead end.  If neither surviving lemma is to be attacked,
the appropriate owner-level pivot is to a different canonical named class,
not to another bounded incidence census.

## Proposed ledger changes

- Add the structural tilted/representation-directed theorem and the
  Hom-forward AIRT commutation theorem at `proved/agent` status.
- Add the Boolean Hall right-ideal criterion at `proved/agent` status.
- Add the fixed seven-point `GF(2)` statewise Hom-sorting result at
  `verified-computationally` status, with exact scope 47 indecomposables,
  469 nontrivial FAC rules, and 1,059,840 states.
- Record the trace--sorting circuit lemma and the strong-Bautista cyclic
  one-sided profile identity as open, target-strength residuals.
- Add the arbitrary PBW/PDS, ordinary APR, Cauchon/good-order, and all-point
  dismantling boundaries to Dead ends in their exact scopes.
- Keep graded and weak Incidence OP open.  Record explicitly that the campaign
  found no OP or weak-OP counterexample.
