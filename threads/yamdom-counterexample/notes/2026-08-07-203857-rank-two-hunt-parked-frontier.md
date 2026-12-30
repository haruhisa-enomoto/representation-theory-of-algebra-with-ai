Date: 2026-08-07T20:38:57+09:00
Agent: codex
Type: exploratory handoff checkpoint

# Rank-two depth-three hunt: parked frontier

## Owner disposition

The owner parked the rank-two self-injective depth-three rigidity hunt on
2026-08-07 because the remaining routes had become difficult relative to
their expected value.  Do not resume this strand without new owner direction.

The exact target remains open: find a connected basic self-injective algebra
`A` with exactly two simple modules and an indecomposable nonprojective module
`M` such that `Ext_A^i(M,M)=0` for `i=1,2,3`.  The rank-two record remains
`phi(M)=3`; no module with three initial vanishing self-Ext groups was found.

## Final bounded computations

These are exploratory exact cells from the final session, not promoted
computational certificates.  QPA ran single-process under address-space caps;
no background algebra process remained at parking time.

For the order-three semilinear descent of the six-vertex higher zigzag algebra
`Z^2_3` from `GF(8)` to `GF(2)`, the base matrices satisfy

```text
A B = 0,                 B sigma(A) = C sigma^2(C),
```

where `sigma` is Frobenius.  The exact low-dimensional cells were:

- dimension pair `(1,2)`: `8,128` raw solutions and `8` semilinear
  isomorphism classes; no class was rigid in degrees one through three;
- dimension pair `(2,2)`: `778,240` raw solutions and `15` semilinear
  isomorphism classes; the only class with profile `[0,0,0,0]` was
  projective, while the best nonprojective profile was `[0,6,6,0]`.

A split indecomposable summand `L` of the near-miss orbit module has self-Ext
profile `[0,0,0,0]`, but the three rotated summands have cross-Ext in degrees
two and three.  A bounded Auslander--Reiten traversal through radius five
visited `36` isomorphism classes of total dimension at most seven.  Every
rotation-orbit sum rigid through degree three in that cell was projective.
This is a radius-five result, not a component census.

The other exact fold tested was `Z^3_2`, the symmetric Nakayama algebra on an
oriented four-cycle with Loewy length five.  Its half-turn has two vertex
orbits.  Over `GF(4)`, all `16` nonprojective indecomposables were grouped into
the eight genuine half-turn orbit sums.  For lengths one and four their
profiles were `[0,0,2,2]`; for lengths two and three they were `[2,2,2,2]`.
Thus this smallest nonsplit rank-two Nakayama fold again hits the degree-three
wall.  The calculation also corrected a false intermediate identification:
the four length-four uniserials all have dimension vector `(1,1,1,1)`, so
dimension vectors alone do not identify rotation partners.

## Nonsplit higher-representation frontier

The split two-simple `3`-representation-finite route is already closed by the
linked canonical note.  The final session derived the following candidate
extension to genuinely nonsplit species, but did not finish its source audit,
so it is a resumption lemma rather than canonical proved state.

Let `D=diag(p,q)` record the `k`-dimensions of the two simple endomorphism
division rings, and write the projective Cartan matrix as

```text
C = [x y]
    [z w].
```

The injective Cartan matrix is `D^(-1) C^T D`, and the `3`-Coxeter trace is

```text
tr(Phi) = -2 + (q z - p y)^2 / (p q det(C)).
```

Finite global dimension gives `det(C)=+-1`.  Finite Coxeter order leaves the
split order-three case and two genuinely new numerical cases only:

- order four with division-size ratio `p:q=2:1` or `1:2` (a `B_2` pattern);
- order six with ratio `p:q=3:1` or `1:3` (a `G_2` pattern).

Writing the off-diagonal entries of the injective Cartan matrix as `(c,b)`,
the reduction becomes the integral equation

```text
b c = y z,               (c-y)(z-b) in {1,2,3}.
```

The higher Auslander--Reiten orbit equations then force the order-four case
to be `2`-homogeneous and the order-six case to be `3`-homogeneous.  What was
not settled is whether an actual two-simple `3`-representation-finite species
with relations realizes either numerical pattern.  Tensor products do not
produce one: every pair of semisimple blocks contributes at least one simple
after Morita reduction, while a rank-one finite-global-dimension factor is
semisimple and adds no genuine higher dimension.

## Honest resumption map

Three materially different directions remained:

1. audit and either realize or exclude the nonsplit `B_2/G_2`
   `3`-representation-finite species above;
2. test the only other two-orbit coordinate-rotation higher-zigzag folds,
   namely `Z^1_3` and `Z^1_4`; the `Z^2_3` and `Z^3_2` folds are already
   negative at the stated scopes;
3. return to the split fractional-Calabi--Yau route with a genuinely
   nonmonomial two-simple global-dimension-four base passing
   `Hom(DLambda,Lambda)=0`.

The recent assertion that every twisted fractionally Calabi--Yau algebra has
an acyclic Ext-quiver must not be used as a theorem: arXiv:2604.19582v1 states
it as an open conjecture and proves only its equivalence with the analogous
acyclicity conjecture for `d`-representation-finite algebras.

## Canonical implications

- Park the rank-two hunt with no witness and no improvement over `phi=3`.
- Preserve the two exact negative fold cells and the nonsplit `B_2/G_2`
  numerical frontier for any owner-directed resumption.
- Do not restart broad module censuses or uncapped Auslander--Reiten
  traversal; the final session's computations were deliberately small and
  single-process after an earlier out-of-memory failure.
