Date: 2026-07-13 01:25 JST
Agent: codex
Type: handoff

# Signed-mesh OP campaign synthesis: the common positive packet core, exact collision cells, and the marked-ladder frontier

## 0. Outcome

General OP remains open.  This campaign did not find a counterexample.  It
did, however, turn the signed-Eulerian proposal into a concrete proof
language and separate three tempting global mechanisms from the actual live
boundary problem.

The positive result is the following chain.

```text
ambient AR Euler matrix
  -> graded mesh polynomial F_D(u)=I-u Theta_D+u^2 T_D
  -> nonnegative two-sheet decorated-arrow lift
  -> coefficientwise same-sheet/cross-sheet cancellation
  -> Iyama's finite nonnegative ladder packets on a common strict core
  -> Q/S = old-projective/old-injective coverage of those packets.
```

The exact local differential replaces a negative `tau` shortcut by its mesh
backtrack through an unused middle.  Hereditary A3 has two such cancellations
plus one wall packet.  Hereditary D4 forces a higher `2^3` packet because
three switches share the same middle.  The folded lollipop forces an
occupied-middle collision cell: the expanded backtrack is illegal because
its middle is already used by the marked path.  Thus a successful complex
must remember support, decorated occurrences, wall roots, shared middles,
and collision flags.

Two rigorous scoped byproducts survive.

1. A permutation satisfying

   ```text
   U Phi U^(-1)=Phi^T,              U alpha=beta
   ```

   gives a grade-preserving Q/S bijection.  Hence reflection-stable
   Riedtmann configurations satisfy OP in the split algebraically closed
   scope of the audited principal-cone theorem.
2. Over a finite field, Q and S states are respectively the
   Krull--Schmidt-coordinate right and left ideals of the full Hall algebra;
   `|C|` is the pole order at `z=1` of the ideal-quotient Hilbert series.
   This repairs the old claim that Hall grading necessarily forgets the OP
   rank, although it does not give an antipode proof outside the hereditary
   coordinate locus.

The most focused remaining corank-four statement is a decorated scattering
law on ascent-active `tau`-components.  It would settle the scalar
nonperiodic `D5tau` residue, but it is not a consequence of a single
Nakayama support reflection.  The exact missing clauses are termination,
odd-parity preservation, decorated uniqueness, collision control, and
surjectivity.

## 1. The common positive packet core

For `D subset ind A`, put

```text
F_D(u)=I-u Theta_D+u^2 T_D,
G_D(u)=F_D(u)^(-1).
```

The two-sheet transfer matrix

```text
          [u Theta_D  u^2 T_D]
B_D(u) = [                     ]
          [u^2 T_D    u Theta_D]
```

is nonnegative and satisfies

```text
det(I-B_D(u))
 = det(I-u Theta_D-u^2 T_D) det F_D(u),

G_D(u)=R_same(u)-R_cross(u).                              (1.1)
```

Resolving `Theta_D` through the multiset of irreducible-arrow occurrences
gives a literal nonnegative decorated-arrow state lift.  This does not make
`F_D` a positive Schur complement: every internal positive `tau` entry
precludes that by closure of nonsingular M-matrices under principal Schur
complements.

The substantive bridge to Iyama is

```text
G_D(u) in M_D(N[u])
iff the ambient restriction has no zero-middle anomaly and the factor
    tau-category is strict.                                  (1.2)
```

On this core write

```text
G_D(u)=sum_(n>=0) L_(D,n)u^n,             L_(D,n)>=0.
```

Then the audited principal-cone theorem becomes

```text
Q(D) iff every w in D is reached by some L_(D,n) from an old p in P cap D,
S(D) iff every w in D reaches some old i in I cap D through some L_(D,n).
                                                               (1.3)
```

Thus the two sides really do live on one transpose-invariant strict packet
core.  The remaining asymmetry is only the relative old-wall marking.  The
lollipop state `D=(1,3,5,6)` shows why cancellation must precede evaluation:
`G_D(u)` is a finite nonnegative polynomial, but the unsigned ghost factor is
`1-4u^3`, so the positive double-cover walk series diverges at `u=1`.

Exact proof:

```text
2026-07-13-0049-codex-two-sheet-decorated-mesh-lift.md
```

## 2. The first differential and the forced higher cells

In an adjugate path-cycle state, let a mesh contain

```text
a=tau x -> y -> x.
```

If the state uses the negative shortcut `a->x` and leaves `y` unused,
inserting `y` and replacing the shortcut by `a->y->x` changes the weight by
`-1`.  Deletion is inverse.  This is an actual sign-reversing local
involution, not a restatement of OP.

The three controls give the obstruction hierarchy.

- **A3:** two shortcut/backtrack pairs cancel; the remaining packet needs a
  simultaneous old-wall move.  At rank three one exact support chain is

  ```text
  aby -> ayt,
  bcy -> cxy,
  abc -> acy -> axy -> xyt.
  ```

- **D4:** the three arm switches all require the central middle.  They are
  not independent, and the saturated all-middle state has no old-injective
  anchor.  The whole Boolean `2^3` packet terminates at the simultaneous
  all-bottom state.  The Q and S accepted packets have no edge between them
  in the fixed-rank Johnson graph, so nonaccepted auxiliary states are
  forced.
- **Lollipop:** the negative cycle `(1,5)` normally cancels with the expanded
  cycle `(1,3,5)`.  When the marked root path already uses `3`, the expansion
  collides with that path, leaving one occupied-middle state.  This produces
  the exceptional harmonic multiplicity `2` and proves that bare supports or
  undecorated DR components are insufficient.

Exact proofs and topological no-go:

```text
2026-07-13-0044-codex-complementary-basis-balls-and-packet-obstruction.md
2026-07-13-0055-codex-signed-forest-mesh-switch-and-collision.md
```

The accepted complementary bases do form shellable balls, but their ordinary
activity is already asymmetric on A3:

```text
h_Q=1+6t+11t^2+6t^3,
h_S=1+6t+10t^2+6t^3+t^4.
```

Ordinary homology, shelling activity, and the natural relative pair therefore
cannot carry OP without the enlarged decorated collision complex.

## 3. What the Nakayama and `ZDelta` machinery contributes

Riedtmann's theorem identifies connected **stable** translation quivers with
`ZDelta/G`.  It does not complete an arbitrary finite transjective strict
`tau`-category.  Every partial `tau`-orbit in A3, D4, and the lollipop meets a
wall, so their stable parts are empty.  The self-injective configuration
theorem remains useful in its proper scope.

Iyama's invertible ladder gives a canonical equal-cardinality reflection

```text
s^-(A) -> s^+(B)
```

for a Nakayama pair `(A,B)`.  It explains the A3 multi-pivot rail and the
overlap responsible for the D4 coupled cascade.  It is not an OP map.  The
lollipop supplies two exact failures:

```text
s^-(2)={1,2,6}       is Q/S accepted,
s^+(3)={3,4,5}       is accepted by neither;

s^-(3)={1,3,5,6}     is Q/S accepted,
s^+(2)={2,4,5,6}     is accepted by neither.             (3.1)
```

The second right rail even has

```text
Phi_D^(-1) beta_D=(2/3,-1/3,-2/3,1/3)^T.
```

So the obstruction is not merely an empty old wall.  Intrinsic ladder
reversal does not preserve the ambient old-wall harmonic marking.

Proof, certificate, and correction chain:

```text
2026-07-13-0108-codex-zdelta-nakayama-support-reflection.md
2026-07-13-0119-codex-active-component-scattering-gap.md
2026-07-13-0121-codex-active-scattering-a3-boundary-correction.md
experiments/op-invariance/nakayama_support_reflection_controls.py
data/op-invariance/nakayama_support_reflection_controls.json
results/op-invariance/nakayama_support_reflection_controls.md
```

## 4. The exact corank-four scattering frontier

The remaining scalar nonperiodic `D5tau` residue is

```text
sum_(T active) indeg_Godd(T)
 = sum_(T active) outdeg_Godd(T),                         (4.1)
```

where vertices of `G_odd` are `tau`-components and its edges are eligible odd
decorated `sigma`-chain orbits.  A component is active when it contains an
ascent arrow `z->tau z`.

The tempting componentwise strengthening is still open.  On the lollipop,

```text
T={1,2,4,5,6},       I_T=2, P_T=1,
odd halfedges:       2->4 and 5->1.
```

But the Nakayama pair starting at `2` ends at `3`; its ladder reverses
`2->4` to `1->3`, not to `5->1`.  The lollipop has flux `1=1` only because
its unique odd edge is a self-loop.  A proof of (4.1) therefore requires an
alternating composition of decorated `sigma^2` propagation and specified
ladder-summand inversion, not one full-support reflection.

The exact next lemma is:

> For every active `tau`-component, construct a multiplicity-preserving
> bijection from eligible incoming decorated odd-chain halfedges to eligible
> outgoing ones, proving termination, parity, collision-freeness, and
> surjectivity.

This lemma would settle the scalar chain-to-chain `D5tau` residue.  It would
not by itself prove the ordered refinement or general OP.

## 5. Hall and Auslander pivots: exact useful interfaces

Over a finite field, with Hall product ordered as quotient then subobject,

```text
C Q-closed iff J_C is a coordinate right ideal,
C S-closed iff J_C is a coordinate left ideal,                (5.1)

Hilb(H_A/J_C;z)=product_(X in C)(1-z^length(X))^(-1).          (5.2)
```

The A3 joint quotient survives with Hall coefficient `Q-1`, so this uses the
correct direct-sum closure.  A graded antipode would preserve the pole order,
but it leaves the coordinate locus already on A2.  No fixed Hall--Groebner
degeneration repairs all states.  In the `k[x]/(x^3)` lollipop corner, Green
multiplicativity fails by exactly `-(Q-1)/Q`, after the degree-two identity
forces the ordinary bicharacter twist.  Thus no nonhereditary antipode is
being assumed.

On the Auslander side, Q and S are the coordinate points in the left/right
projective-kernel open loci of the ideal quiver-Grassmannian.  Standard Quot
deformation theory tests

```text
Ext^1(B,B), Ext^2(B,B),
```

while one-sided projectivity tests the universal coefficient group
`Ext^2(B,Gamma)`.  A2 already has a non-Q coordinate simple with both
self-Ext groups zero and nonzero `Ext^2(B,Gamma)`.  Distinct coordinate
quotients cannot lie in one connected flat or perfect family; the natural
unit action fixes every two-sided ideal, and A2 has noncoordinate
left-/right-projective fixed ideals.  Restricting to coordinate ideals leaves
the disconnected Boolean scheme, where rank-pushforward equality is OP
itself.

Exact notes:

```text
2026-07-13-0350-codex-hall-ideal-pole-and-lollipop-green-obstruction.md
2026-07-13-0110-codex-auslander-moduli-discreteness-and-smoothness-obstruction.md
```

These are pivots and obstructions, not reasons to discard Hall or derived
methods categorically.  A future version must add a genuinely higher
coproduct or a noncoordinate moving compactification whose boundary
cancellation returns to the coordinate states.

## 6. Recommended continuation

The highest-value next attack remains the marked coupled-ladder complex.

1. Build cells

   ```text
   (support D, old-wall root, marked path/cycle,
    decorated mesh occurrences, occupied/shared-middle flags).
   ```

2. Use shortcut/backtrack insertion as the first differential.
3. Add higher cells resolving shared-middle overlaps; D4 fixes the first
   required cubical relation.
4. Prove the active-component scattering lemma as the first global
   confluence theorem.  This gives an independently useful corank-four
   scalar result even if Booleanization remains open.
5. Only then attack Booleanization: the target is one unit per support whose
   wall-harmonic vector is entrywise positive, not preservation of its
   coordinate multiplicities.  The lollipop vectors `(1,2,1,2)` and
   `(1,1,2,1)` forbid a multiplicity-refined claim.

If scattering fails in genuine AR scope, preserve the first counterexample
as a corank-four certificate and pivot to the proven wall-reversing
configuration class or to another class theorem.  Do not return to ordinary
M-matrix lifts, undecorated Nakayama supports, fixed Hall initial ideals, or
smooth coordinate Quot loci; the controls above close those exact forms.

## Proposed ledger changes

None without owner instruction.  If the owner later records this campaign:

- add the two-sheet determinant/character identity, the common strict packet
  core, and the local mesh-switch lemma as `proved/agent`;
- add the wall-reversing AR-symmetry corollary as a scoped
  `proved/agent` class theorem;
- record full Nakayama-support reflection as refuted by (3.1), and record the
  stable-only scope of Riedtmann's `ZDelta` theorem;
- add the Hall coordinate-ideal/pole and Auslander projective-kernel moduli
  formulations as exact interfaces, with their stated A2/lollipop
  obstructions;
- keep the decorated scattering lemma, the marked coupled-ladder complex,
  Booleanization, corank four, and general OP open.
