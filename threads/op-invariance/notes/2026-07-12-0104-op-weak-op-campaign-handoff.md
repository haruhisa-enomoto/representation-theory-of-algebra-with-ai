Date: 2026-07-12 01:04 JST
Agent: codex
Type: handoff

# OP / weak-OP campaign handoff after the full-scope pivot

## Mandate and terminal verdict

The owner broadened the campaign terminal target to any one of the following:

- prove OP or weak OP for all representation-finite algebras over an explicitly
  stated field scope (algebraically closed, finite, or arbitrary); or
- give a certified counterexample to OP or weak OP in one of those full
  representation-finite scopes.

This round did **not** reach that terminal target.  In particular, neither OP
nor weak OP is claimed proved, and no counterexample was found.  The campaign
does produce several exact structural results, three genuine nonsplit
finite-field controls, and one complete tilted-`D4` computation.  More
importantly, it isolates what a successful proof would have to do that the
standard local, Ringel, Hall, and descent mechanisms do not do.

The present handoff is therefore a forced mathematical pivot, not a resolution:
the routes below have reached precise obstructions, and the next serious step
requires choosing between a new global proof mechanism and a substantially
broader counterexample search.

## 1. The exact Auslander-algebra normal form

Let `G` be a basic additive generator and

```text
Gamma=End_A(G)^op,       I_C=Gamma e_C Gamma,       B_C=Gamma/I_C.
```

The campaign established and checked the coordinate tests

```text
C in L_Q(A)  iff  _Gamma I_C is projective,
C in L_S(A)  iff  (I_C)_Gamma is projective.
```

Equivalently, the two closures are fixed left and right boundary-colon
conditions, and their defects are the two orientations of `Tor_2`.  The
fixed-base Auslander completion and the exact hereditary envelope controls
compensate the deliberately exposed corner defect.  They do not prove that an
arbitrary attachment compensates; in fact, controlling arbitrary attachment
is target-strength.  Exact small controls also show that the full left/right
nullity distributions differ even when their zero counts agree.  Consequently
there is no statewise transpose, ordinary-matroid, or fiber-preserving
explanation waiting inside this normal form.

The relevant durable notes are:

- `2026-07-11-2339-quotient-auslander-mesh-socles.md`;
- `2026-07-11-2324-fixed-base-auslander-completion-compensation.md`;
- `2026-07-11-2341-arbitrary-corner-a3-compensation-and-circularity.md`;
- `2026-07-12-0010-boundary-colon-tor-obstruction.md`;
- `2026-07-12-0018-cauchy-binet-scope-correction.md`.

The correction is important: a genuinely aggregate maximal-minor identity is
not refuted, but none was proved.  Asking only for equality of its zero
specializations without an independent identity is equivalent to OP.

## 2. Two attractive proof packages collapse to target-equivalent gaps

### Ringel duality

The distinguished Auslander tilting--cotilting module `U` detects the two
projective-dimension-one classes, but over an algebraically closed field it can
be characteristic for a quasi-hereditary structure only when the original
representation-finite algebra is Nakayama.  Outside that class, characteristic
Ringel duality and the canonical `Gen(U)/Cogen(U)` detector are different
constructions.

Moreover, any coordinate-preserving Ringel map would preserve ranks and flags.
Exact flag counts disagree for hereditary `A3`, hereditary `D4`, and the
`x^3` lollipop.  Thus a remaining Ringel bijection would have to abandon the
coordinate incidence structure and retain only the desired rank counts; in
that form its existence is OP itself.  See
`2026-07-12-0030-characteristic-ringel-coordinate-no-go.md`.

### Hall and motivic private witnesses

Quotient-closed and submodule-closed sets are exactly the Krull-prime
coordinate right and left ideals of exact Hall support.  They are also in
bijection with basic normal and conormal modules.  Projectivized private tops
and private socles give motivic series `Phi_Q` and `Phi_S` satisfying

```text
Phi_Q mod (L) = R_Q,       Phi_S mod (L) = R_S,
```

where `L` is the Lefschetz class.  This is a clean global shadow of OP, but the
honest lifts already differ on both `A3` and the lollipop by

```text
L z^3(1+z).
```

Standard stack Hall theory cannot be specialized at `L=0`, while the
unlocalized subobject coproduct is not multiplicative there.  Hence a
stable-birational congruence between the *total* private-witness spaces could
still prove OP, but asserting that congruence without a construction is again
exactly the target.  See
`2026-07-12-0044-motivic-lefschetz-zero-hall-cage.md`.

## 3. Finite-field descent did not expose a defect

The simple-fixing twists available in the checked Brauer-tree and
nonstandard-IV families collapse: connected automorphism kernels and Lang's
theorem split them, and the explicit quadratic nonstandard involution is a
coboundary.  The smallest representative over `GF(2)` has 19 indecomposables
and matching 182-state OP profiles.

The campaign then forced the Galois action to meet a known asymmetric core
through genuinely live interfaces.  Three actual `GF(4)/GF(2)` descents were
certified representation-finite and satisfy coefficientwise OP:

| form | split indecomposables | descended indecomposable orbits | states |
|---|---:|---:|---:|
| live fork | 33 | 28 | 17,664 |
| commutative live diamond | 41 | 35 | 142,848 |
| diamond plus fixed tail | 51 | 44 | 1,511,424 |

All three profiles are non-palindromic.  Their exact Horn-component
factorizations move the same local factor

```text
D(q)=1+q+2q^2+q^3+q^4
```

between different components rather than pairing individual states.  This is
the clearest positive evidence in the finite-field direction: compensation is
global even in a nonsplit, live-mesh situation.  See
`2026-07-12-0012-brauer-and-nonstandard-galois-kernel-collapse.md`,
`2026-07-12-0046-live-interface-diagram-fold-compensation.md`, and the
handedness correction
`2026-07-12-0049-live-interface-tits-handedness-correction.md`.

## 4. Complete tilted-`D4` control

For the hereditary source-star `D4` algebra over `GF(2)`, every four-subset of
the 12 indecomposables was tested for the classical tilting condition.  This
gives exactly 20 basic tilting modules, and the exact native Fac/Sub computation
on every algebra `End_H(T)^op` gives graded OP in all 20 cases.

- Seventeen targets have 12 indecomposables and the `D4` Weyl profile.
- Three targets have 11 indecomposables and the non-palindromic 168-state
  profile

  ```text
  [1,4,10,18,25,29,28,23,16,9,4,1].
  ```

This is a complete fixed-orientation `D4` result, not a theorem for all tilted
Dynkin algebras.  See `2026-07-12-0100-complete-tilted-d4-control.md` and the
paired script/data/result artifacts.

## 5. Assessment and the next genuine fork

The evidence now favors OP, and therefore weak OP, being true.  This is not
just an accumulation of small positive examples.  Deliberately exposed
one-sided defects repeatedly acquire compensating coordinates under
representation-finite completion; the compensation survives non-palindromic
profiles, genuine finite-field folds, live binomial meshes, and every classical
tilt in the first complete nontrivial Dynkin control.

At the same time, the campaign gives a strong warning about proof design.
There is no rank-preserving state bijection, no matching of full flags, no
matching of defect nullities, and no standard Hall or Ringel functor that
explains the equality.  A proof must therefore be an aggregate conservation
law mixing many coordinate states.  The most plausible proof target is an
independently derived maximal-minor or stable-birational identity on the whole
Auslander mesh, whose zero specialization yields the two profiles.  The
identity must be proved before specialization; otherwise the remaining lemma
is equivalent to OP.

For refutation, the tested families suggest looking away from trees, ordinary
fans, separated attachments, small tilted `D4`, and connected simple-fixing
twists.  The best remaining habitat is a cyclic or nonstandard chiral
representation-finite mesh, possibly a higher-Dynkin completion or a finite
field form whose automorphism component group acts nontrivially.  That search
is materially more expensive and should be chosen deliberately rather than
continued as an unbounded census.

## Proposed ledger changes

No ledger change is applied without an explicit owner instruction.  If the
owner later asks to record this campaign as progress, the scoped candidates
are:

- `proved/agent`: the characteristic-Auslander-tilting/Nakayama obstruction
  and the exact Hall/motivic `L=0` normal form;
- `verified-computationally`: the three stated live finite-field forms and all
  20 classical tilts of the fixed source-star `D4` algebra over `GF(2)`;
- keep OP and weak OP `open` in every full representation-finite field scope.
