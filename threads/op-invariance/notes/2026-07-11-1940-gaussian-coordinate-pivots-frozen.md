Date: 2026-07-11 19:40 JST
Agent: codex
Type: proof

# Gaussian coordinate pivots are frozen: exact bi-closed scope and the A2 wall

## Outcome

The state-dependent Gaussian/minimal-complex version of coordinate mutation
has an exact answer, and it is much narrower than OP.

Let

```text
Gamma=End_A(G)^op,
I_C=Gamma e_C Gamma,
0 -> I_C -> Gamma -> B_C -> 0,                                    (0.1)
```

with `C` quotient-closed, so `(I_C)_Gamma` is projective.  In the coordinate
presentation (0.1), Gaussian minimization has one legal unit pivot at every
coordinate in `C` and **no other legal unit pivot**.  The same is true after
`Hom_Gamma(-,Gamma)` duality.  Therefore

```text
Gaussian pivot support of C = C.                                  (0.2)
```

There is no nonlinear coordinate mutation: Gaussian elimination simply
remembers the original coordinate set.

Consequently the pivot output is a left-projective coordinate ideal exactly
when the input is already submodule-closed:

```text
C in L_Q and pivot ideal left-projective
  <=> C in L_Q intersect L_S.                                     (0.3)
```

Thus Gaussian pivot extraction proves a genuine but sharp sufficient theorem
on the bi-closed locus.  It cannot prove OP outside that locus.

The smallest obstruction is hereditary `A2`.  For the quotient-closed state

```text
C={S_1,E},
```

where `E` has quotient `S_1` and submodule `S_2`, all coordinate summands in
`C` cancel as contractible identity blocks.  The minimal dual residual is the
single stalk projective at `S_2`, with zero differential.  The pivots remain
`{S_1,E}`, which is not submodule-closed; the equal-rank submodule-closed
answer would be `{S_2,E}`.  Hence even a state-dependent choice has no further
Gaussian differential on which to pivot.

The mandatory controls show that this is the generic situation, not an A2
accident:

| case | Q-closed states | bi-closed/pivot successes | pivot failures |
|---|---:|---:|---:|
| hereditary A3 fork | 24 | 13 | 11 |
| hereditary D4 | 192 | 35 | 157 |
| lollipop | 20 | 11 | 9 |

This result does **not** rule out every imaginable state-dependent mutation.
It rules out the canonical information supplied by legal Gaussian
cancellation, minimalization, and their pivot supports.  A continuation must
use extra incidence outside the minimal dual complex—radical image diagrams,
ambient mutations not given by homotopy cancellation, or a new aggregate
identity.

## 1. Coordinate splitting of the presentation

The following statement is purely algebraic.

### Theorem 1 (frozen coordinate pivots)

Let `R` be a basic artin algebra, let

```text
e=sum_(c in C)e_c,            I=ReR,
```

and assume `I_R` is projective.  Regard the inclusion

```text
iota:I -> R                                                       (1.1)
```

as a morphism of projective right modules.  Then it has a canonical block
decomposition

```text
I = eR direct-sum K,             K=(1-e)ReR,
R = eR direct-sum (1-e)R,

iota = id_(eR) direct-sum kappa,                                (1.2)
```

and `kappa:K->(1-e)R` is a radical morphism.  Hence the contractible
indecomposable summands of the two-term complex `[I->R]` are exactly

```text
[e_cR --1--> e_cR],             c in C.                            (1.3)
```

After dualizing, the contractible summands are exactly

```text
[Re_c --1--> Re_c],             c in C.                            (1.4)
```

In particular, every Gaussian unit-pivot support is `C`, independently of
the order of legal cancellations.

#### Proof

Left multiplication by `e` is a right-linear idempotent on `I`.  Its image is

```text
eI=eReR=eR,
```

while its kernel is `(1-e)I=(1-e)ReR`.  This proves the first decomposition
in (1.2).  The second is the standard primitive-coordinate decomposition of
the regular module, and the inclusion respects it, giving the displayed
block map.  Since `I` and `eR` are projective, `K` is projective.

Because `R` is basic, every off-diagonal corner lies in the radical:

```text
(1-e)Re subset rad R.                                             (1.5)
```

Therefore

```text
K=(1-e)ReR subset (1-e)rad R.                                     (1.6)
```

So `kappa` has image in the radical of its projective target.  It cannot have
an isomorphism component between indecomposable projective summands: a split
projective summand cannot lie in the radical, by Nakayama.  Thus `kappa` is a
minimal/radical differential and admits no legal Gaussian unit cancellation.

The identity block on `eR` is the direct sum of (1.3), one copy for each
primitive coordinate in `C`.  Projective duality
`Hom_R(-,R)` preserves isomorphisms and radical morphisms, so it turns these
into (1.4) and leaves the complementary differential radical.  This proves
the theorem.  ∎

### Corollary 2 (maximal valid scope)

Return to the Auslander algebra `Gamma`.  The rejective correspondence gives

```text
C quotient-closed  <=>  (I_C)_Gamma right-projective,
C submodule-closed <=>  _Gamma(I_C) left-projective.               (1.7)
```

By Theorem 1, the pivot support is `D(C)=C`; hence it has the correct size
automatically, but its coordinate ideal is left-projective if and only if
`C` is also submodule-closed.  This proves (0.3).

Bi-closed states are the module categories `mod(A/J)` under the existing
annihilator correspondence.  Thus the Gaussian construction succeeds on
exactly the already-understood annihilator cells; it creates no transport
between the genuinely one-sided states.

## 2. Relation to Ringel's strongly exact complexes

Ringel's construction quotients strongly exact projective complexes by
trivial/contractible complexes before applying projective duality.  In the
coordinate presentation, the summands (1.3) are precisely those trivial
complexes.

This forces a dichotomy.

- If the contractible pivot support is recorded, it is exactly the original
  set `C` by Theorem 1.
- If the contractible summands are discarded, as in the strongly exact
  quotient, the only coordinate-size record is discarded with them.  The
  remaining minimal complex is the dual of `kappa`; it has no legal unit
  pivots.

This is not the earlier trace-rigidity statement.  Trace rigidity concerns
the abstract dual module `Hom(I_C,Gamma)` and its trace.  Theorem 1 instead
classifies every invertible matrix entry in the **embedded coordinate
presentation** and proves that Gaussian minimalization itself is frozen.

Nor is it the fixed-Serre obstruction.  No uniform Serre direction or fixed
permutation is chosen here; the statement allows the Gaussian algorithm to
inspect each state separately and still proves that its legal pivot support
cannot move.

## 3. The smallest obstruction by hand

Let `A=k(1->2)` with indecomposables

```text
M_1=S_1,       M_2=S_2,       M_3=E,
```

where `E` has quotient `S_1` and submodule `S_2`.  In the right-module
convention its Auslander algebra is

```text
R=k(1 -> 3 -> 2)/(the length-two path).                            (3.1)
```

Take the quotient-closed state

```text
C={1,3}={S_1,E}.                                                   (3.2)
```

The coordinate ideal is exactly

```text
I_C=R(e_1+e_3)R=e_1R direct-sum e_3R,                              (3.3)
```

a direct summand of `R_R`; the quotient is `e_2R`.  Thus the coordinate
resolution splits as

```text
[e_1R -> e_1R] direct-sum [e_3R -> e_3R]
direct-sum [0 -> e_2R].                                           (3.4)
```

Dualizing and Gaussian-minimizing cancels the first two identity blocks and
leaves the stalk left projective `Re_2`.  Therefore

```text
pivot support={1,3},       minimal residual support={2},           (3.5)
```

and the residual differential is zero.

The pivot support has the required size two but is not submodule-closed,
because it contains `E` and omits its submodule `S_2`.  The residual support
is coordinate but has size one.  The actual size-two submodule-closed state
is `{2,3}`.  No further legal Gaussian pivot exists in (3.4) to choose it.

This is the smallest possible nonlinear-pivot obstruction: unlike the earlier
grade-defect example, the input state itself is quotient-closed, and unlike
the Serre calculation, both the cancellation order and direction may depend
on the state.  The failure is that the only legal pivots are the frozen
coordinate identities.

## 4. Mandatory first-contact controls

The paired exact probe computes the full `L_Q` and `L_S` families using all
Hom-image spans for Fac and the independent joint-kernel criterion for Sub.
Since Theorem 1 identifies pivot support with `C`, a pivot succeeds precisely
on their intersection.

| case | `|ind A|` | `|L_Q|=|L_S|` | bi-closed successes | Q-only failures | smallest failure |
|---|---:|---:|---:|---:|---|
| hereditary `A3`, `1->2<-3` | 6 | 24 | 13 | 11 | `{1,4}` |
| hereditary `D4`, outward star | 12 | 192 | 35 | 157 | `{5,6}` |
| lollipop `a x=0, x^3=0` | 7 | 20 | 11 | 9 | `{1,3}` |

The module numbering is the deterministic QPA order used by the existing
faithful certificates.  Two witnesses have a transparent shape:

- In hereditary `A3`, module `1` has dimension `(1,1,0)` and module `4` is
  `S_1`; `{1,4}` contains the quotient of module `1` but omits its simple
  submodule at the middle vertex.
- In the lollipop, module `1` has dimension `(1,1)` and module `3` is the
  source simple; `{1,3}` is quotient-closed but omits the simple socle at the
  loop vertex.

The fixed artifacts are

```text
experiments/op-invariance/coordinate_gaussian_pivot_probe.py
data/op-invariance/coordinate_gaussian_pivot_probe.json
results/op-invariance/coordinate_gaussian_pivot_probe.md
```

with command

```text
bash tools/uv-run python experiments/op-invariance/coordinate_gaussian_pivot_probe.py
```

These controls do not provide the proof of Theorem 1; they measure how much
of each mandatory example lies outside its sharp bi-closed scope.

## 5. Route verdict

The Gaussian/minimal-complex program has now been separated into what is
proved and what remains genuinely open.

1. **Legal unit pivots:** completely classified.  Their support is exactly
   `C`, so they succeed exactly for bi-closed states.
2. **Residual minimal complex:** its differential is radical and has no
   Gaussian unit pivots.  Treating a nonzero radical path as a scalar pivot
   would cancel nonisomorphic projectives, is not a chain-homotopy
   equivalence, and depends on choices of bases/path representatives.
3. **More elaborate state-dependent mutation:** not refuted in full.  It
   would have to use extra ambient incidence or a prescribed sequence of
   genuine tilting mutations, then independently prove coordinate output and
   rank preservation.  The A2 state (3.2) shows that this information is not
   present in the residual differential itself.

Therefore “Gaussian/minimal-complex pivots produce the coordinate partner”
is refuted, while a separately defined nonlinear mutation remains open only
as new mathematics.  Unspecified existence of such a partner is still
target-strength.

## Adversarial audit

- The theorem assumes `C` quotient-closed exactly where projectivity of
  `I_C` is needed; no nonclosed state is used as the main obstruction.
- Gaussian cancellation means cancellation along an isomorphism/unit between
  isomorphic indecomposable projectives.  Radical nonisomorphisms are not
  silently treated as field-matrix pivots.
- The A2 obstruction is distinct from the already-recorded trace-rigidity,
  grade-defect, and fixed-Serre failures.
- The control computation uses quotient closure under direct sums, not only
  quotients of one selected module.
- The result refutes a mechanism, not OP.  Hereditary A2/A3/D4 satisfy OP;
  the lollipop also has matching profiles in the certified scope.
- No coordinate bijection is claimed beyond the bi-closed locus.

## Proposed ledger changes

None without owner instruction.  If recorded, add Theorem 1 and Corollary 2
as `proved/agent`: legal Gaussian pivot support of the dual coordinate
presentation is exactly `C`, so the construction yields a left-projective
coordinate ideal exactly on bi-closed states.  Record hereditary A2 state
`{S_1,E}` as the smallest hand obstruction, and the fixed A3/D4/lollipop
scope as `verified-computationally`.  Leave separately prescribed nonlinear
tilting mutation open; mark only the Gaussian/minimal-support implementation
as refuted.
