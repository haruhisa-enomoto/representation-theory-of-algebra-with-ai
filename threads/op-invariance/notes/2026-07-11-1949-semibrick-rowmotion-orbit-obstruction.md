Date: 2026-07-11 19:49 JST
Agent: codex
Type: computation

# Semibrick rowmotion does not localize the extension-fiber cancellation

## Outcome

The extension-closure fiber theorem in
`2026-07-11-1856-semibrick-extension-fiber-obstruction.md` showed that pairing
the Q and S fibers indexed by the same semibrick fails already in hereditary
`A3`.  The natural repair is to let the torsion-lattice rotation mix
semibricks before comparing fibers.  This note tests that repair exactly.

For the unique semibrick `S_T` generating a torsion class `T`, put

```text
kappa(T) = Filt(Sub S_T),
rho(T)   = left-perp(kappa(T)).                              (0.1)
```

Here `kappa(T)` is a torsion-free class and `rho(T)` is again a torsion
class.  In every fixed control below, (0.1) is a permutation of the torsion
classes.  Two increasingly weak candidate statements both fail.

1. No fixed power `rho^a` pairs all Q fibers termwise with the corresponding
   S fibers, already for hereditary `A3`.
2. More importantly, summing the same-semibrick fiber defects over a whole
   `rho` orbit does not vanish.  In hereditary `A3`, **all three** orbits have
   nonzero graded defect.

The exact `A3` orbit defects are

```text
length 2:   q^4+q^5,
length 4:  -q^4+q^5,
length 8:        -2q^5.                              (0.2)
```

They cancel only after different rowmotion orbits are combined.  Thus the
canonical multi-semibrick migration still does not isolate OP into smaller
invariant pieces; its final cancellation is global.

Hereditary `D4` and the lollipop fail orbitwise as well.  Crossing and bowtie
happen to pass the orbitwise test, but those later successes cannot rescue a
mechanism refuted by the mandatory hereditary controls.

The paired certificate is

```text
experiments/op-invariance/semibrick_rowmotion_fiber_probe.py
data/op-invariance/semibrick_rowmotion_fiber_probe.json
results/op-invariance/semibrick_rowmotion_fiber_probe.md
```

with command

```text
bash tools/uv-run python experiments/op-invariance/semibrick_rowmotion_fiber_probe.py
```

## 1. Exact finite construction

Work over `GF(2)` with right modules.  From the exact QPA Hom matrices, the
script declares an indecomposable `X` to be a brick precisely when every
nonzero element of `End(X)` is invertible.  A subset of bricks is a semibrick
when all Hom spaces between distinct members vanish in both directions.

For a set `S` of indecomposables define the two Hom orthogonals in the usual
way.  The generated torsion and torsion-free classes are calculated as

```text
T(S) = left-perp(S^perp),
F(S) = (left-perp S)^perp.                                (1.1)
```

In each control the script verifies, rather than assumes, that semibricks
index all torsion and torsion-free classes bijectively.  Formula (0.1) is then
computed directly and asserted to be a permutation.

The Q closure family uses all Hom-image spans, so quotients of arbitrary
finite direct sums are present.  The S closure family uses the independent
joint-kernel computation.  Each Q-closed class `C` is placed in the fiber of

```text
left-perp(C^perp),
```

and each S-closed class `D` in the fiber of

```text
(left-perp D)^perp.                                      (1.2)
```

Thus the two fiber partitions are exactly those of the hand-proved interval
theorem, not a single-object approximation.

## 2. Mandatory controls

The complete summary is:

| algebra | `|ind A|` | semibricks | same-semibrick mismatches | `rho` orbit lengths | bad orbits | fixed powers giving termwise equality |
|---|---:|---:|---:|---|---:|---|
| `A2` | 3 | 5 | 0 | `2,3` | `0/2` | `0` |
| hereditary `A3`, `1->2<-3` | 6 | 14 | 5 | `2,4,8` | `3/3` | none |
| hereditary outward `D4` | 12 | 50 | 35 | `2,3,3,6,6,6,6,6,6,6` | `10/10` | none |
| lollipop | 7 | 5 | 2 | `2,3` | `2/2` | none |
| crossing | 13 | 106 | 66 | `2,6,10,10,10,10,10,12,36` | `0/9` | none |
| bowtie | 11 | 20 | 12 | `2,6,6,6` | `0/4` | none |

For every row, the semibrick count agrees with both the torsion-class and
torsion-free-class counts.  The full Q and S profiles also agree, as required
for these certified OP-positive controls.

The `A3` decomposition (0.2) is especially informative.  It does not merely
say that a proposed pointwise pairing chose the wrong power.  Orbit sums are
unchanged by cyclic reindexing, so **no** rowmotion shift can repair them.
The positive and negative pieces at ranks four and five migrate between
different orbits.

## 3. Route verdict

The semibrick interval theorem remains useful structural information, but its
canonical torsion-lattice dynamics do not provide the missing aggregate
identity.  Three levels are now separated.

1. Same-semibrick fibers fail by the hand `q^3` versus `q^4` witness already
   recorded.
2. A fixed rowmotion power fails termwise on `A3`, `D4`, and the lollipop.
3. Even rowmotion-orbit sums fail on every orbit of those three controls.

Consequently, reopening the semibrick route requires an operator that moves
mass between distinct rowmotion orbits and an independent proof of its
cancellation.  Merely summing all orbit defects is the original OP identity.

No field-independent theorem or OP counterexample is claimed from this
`GF(2)` calculation.  The exact obstruction is the fixed six-algebra scope
above.

## Adversarial audit

- Direct-sum Fac closure and independent joint-kernel Sub closure are used.
- Brickness is tested from every linear combination in the exact `GF(2)`
  endomorphism space; `dim End=1` is not silently assumed.
- The semibrick/torsion bijections and permutation property of `rho` are
  asserted by the verifier for every case.
- Crossing/bowtie successes are reported but not promoted into a conjecture.
- The result refutes an organizing mechanism, not OP.

## Proposed ledger changes

None without owner instruction.  If recorded, mark semibrick-rowmotion orbit
cancellation as refuted computationally by hereditary `A3`, with the three
exact defects (0.2), and cite the paired fixed-scope certificate.  Keep the
semibrick interval theorem itself unchanged.
