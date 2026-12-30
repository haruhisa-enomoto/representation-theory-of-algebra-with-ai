Date: 2026-07-16T16:30:47+09:00
Agent: codex
Type: theory
Campaign: representation-directed-op-invariance
Strand: hammock-current
Related strands: mesh-reciprocity, Iyama-characteristics

# Boolean unit-layer theorem and the Iyama-wave gate

## 1. Outcome

The scalar framed peeling identity of claim 101 admits an exact, order-free
block form for a whole simultaneous unit-row layer.  Its fibers are Boolean
cubes, not arbitrary collections of subsets.  This supplies a concrete
principal-pivot realization of the Boolean/Koszul object proposed in
`2026-07-15-06300-chatgpt-independent_new2.md`, Sections 5--6.

On the mandatory inward `D4` control, the canonical simultaneous layers,
paired consecutively, recover the previously observed three waves without
choosing an internal sink order.  The second wave contains not merely one but
two coefficientwise copies of the first-wave negative debt.  The coefficient
two numerically matches the two injective end-wall arms in claim 99.  A
functorial labeling of those two copies is still open.

## 2. Order-free Boolean unit-layer theorem

Let `K` be an invertible integral matrix, and let `U` be a set of indices whose
rows are the corresponding unit rows.  With `W` the remaining indices, order
the matrix as

    K = [ I_U  0 ] .
        [  C   L ]

Give each selected index `v` a commuting weight `w_v`.  Fix a selected
residual set `E0 subset W`, put `F0=W-E0`, and write
`H= L_(F0,F0)^(-1)`.  For `u in U`, define

    C1_u(E0):  -H C_(F0,u) >= 0,

    C2_u(E0):   L_(E0,F0) H C_(F0,u) - C_(E0,u) >= 0.

When `E0` is a Q package for `L`, put

    G_Q(E0) = {u in U : C1_u(E0) and C2_u(E0)}.

Then the Q packages over `E0` are exactly the selected layer sets

    A subset U such that U-G_Q(E0) subset A.

Equivalently, their fiber enumerator is the Boolean-interval polynomial

    w_(U-G_Q(E0)) product_(u in G_Q(E0)) (1+w_u).       (2.1)

On the S side, a fiber over `E0` exists exactly when `E0` is an S package for
`L` and every `C1_u(E0)` holds.  When it exists, every `A subset U` is
allowed, so the fiber enumerator is

    product_(u in U) (1+w_u).                           (2.2)

Thus

    F_Q(K) = sum_(E0 in Q_L)
               w(E0) w_(U-G_Q(E0))
               product_(u in G_Q(E0))(1+w_u),          (2.3)

    F_S(K) = product_(u in U)(1+w_u)
               sum_(E0 in S_L, all C1_u) w(E0).        (2.4)

These identities hold for arbitrary commuting weights and require no OP
assumption.

### Proof

For a layer choice `A`, let `B=U-A` be the omitted part.  The complementary
principal block and its inverse are

    K_(B union F0,B union F0)
      = [ I_B       0       ],
        [ C_(F0,B) L_(F0,F0)]

    inverse
      = [ I_B              0 ],
        [ -H C_(F0,B)      H ].

Nonnegativity of this inverse gives `C1_u` for every `u in B`.  The Q boundary
gate gives the Q gate for `L` together with `C2_u` for every `u in B`; selected
unit rows impose nothing.  Hence `B subset G_Q(E0)`, proving (2.1) and (2.3).

For S, the inverse condition gives `C1_u` for `u in B`, while the transposed
boundary gate gives the same `C1_u` for `u in A`.  Therefore every `C1_u`
must hold independently of `A`; after that, `A` is free.  This proves
(2.2)--(2.4).

The experiment checks these statements as literal family equalities, not only
as polynomial equalities.

## 3. Canonical layer telescope

For the directed AR mesh matrix, recursively remove the entire set of current
unit rows.  Directedness makes `K` triangular in a Hom-compatible order, so
this produces canonical simultaneous layers

    U_0,U_1,...,U_m.

Applying (2.3)--(2.4) at each layer gives an order-independent refinement of
claim 101's telescope.  Pairing consecutive layers from the exposed boundary
defines canonical two-layer peel blocks.  This pairing is intrinsic as a
matrix filtration; identifying it with consecutive terms of every complete
Iyama characteristic is a further statement, discussed below.

Exact results on the mandatory controls are:

- inward `A3`:

      [0,2] | [5] | [3,4] | [1],

  with paired currents

      z(x+1)(xz+x+1),  0;

- inward `D4`:

      [1,2,3] | [0] | [9,10,11] | [8] | [5,6,7] | [4],

  with the same three currents as claim 101;

- equioriented `A4`:

      [0] | [1] | [2,4] | [3,5] | [6,7] | [8] | [9],

  with two nonnegative currents followed by two zero currents.

This is mechanism evidence on the existing controls, not an extension of the
indecomposable census.

## 4. D4 has a two-copy next-wave capacity

Let

    N = x^4 z^4 (x+1)(z+1)

be the negative part of the first canonical `D4` wave.  The second wave is

    P_2 = x^3 z^3 (x+1)(z+1)(2xz+x+z+2).

Therefore

    P_2 = 2N + x^3 z^3 (x+1)(z+1)(x+z+2).             (4.1)

The two old injective end walls are `I_0=2` and `I_2=3`; their translation
partners in the next exposed layer are the two hammock vertices `10,11`.
Thus (4.1) has exactly the capacity expected from the first term
`Hom(I_0 direct-sum I_2,-)` of claim 99's compulsory resolution.  At present
this is an exact multiplicity match, not yet a proved identification of the
two polynomial copies with the two functor summands.  A likely chain map is
the diagonal from the debt packet into the two wall summands; it would be
equivariant under the arm swap and injective in every characteristic.

## 5. Relation to Iyama's complete characteristic

Iyama's mesh operator is `phi^+=1-theta^++tau^+`, and his radical-layer
objects satisfy

    theta_n^+ X = (theta^+ theta_(n-1)^+ X
                    - tau^+ theta_(n-2)^+ X)_+.

More importantly, the complete ladder retains the maps

    C(-,tau^+ theta_(n-1)^+ X)
       -> C(-,theta_n^+ X) -> Jac^n(-,X) -> 0

before minimal cancellation.  These are
`references/items/arxiv/math0307392v1/source/TAU4new.tex`, lines 404 and
414--419.

This distinction is essential.  A vertex may occur in several radical layers,
and a translation can cross more than the next two disjoint peel layers when
the AR quiver is not equipped with a global length function.  Therefore a
universal proof must not identify the disjoint vertex-layer telescope with the
Iyama ladder after taking positive parts.  It must lift (2.1)--(2.4) to the
occurrence-labelled complete ladder, totalize, and only then minimalize.  This
is exactly the provenance warning already forced by claims 90 and 99.

The Boolean unit-layer theorem supplies the missing local object for such a
lift: each residual package carries an actual Boolean cube of layer choices.
The remaining theorem is now precise.

> **Occurrence-wave transport gate.** Construct from Iyama's ladder maps a
> filtration-preserving chain map between the Q and S Boolean layer cubes such
> that every negative current class maps injectively into positive current in
> a later tau-related occurrence wave.  Prove that totalization and subsequent
> minimalization preserve the old/hammock grading.

On `D4`, this map must realize the proposed diagonal into the two end-wall
summands.  Proving only polynomial capacity, or assuming reciprocity for the
framed residual, does not close the gate.

## 6. Reproducibility and status

- script: `experiments/op-invariance/source_hammock_bigraded_current.py`
- data: `data/op-invariance/source_hammock_bigraded_current.json`
- summary: `results/op-invariance/source_hammock_bigraded_current.md`
- command: `uv run python experiments/op-invariance/source_hammock_bigraded_current.py`

The Boolean unit-layer theorem and order-independent layer telescope are
proved/agent.  The three displayed control decompositions and (4.1) are
verified-computationally by exact arithmetic.  The occurrence-wave transport
gate remains open.

## Proposed ledger changes

- Add the Boolean unit-layer theorem as a proved/agent refinement of claim
  101, with exact Q Boolean intervals and the all-C1 S Boolean fiber.
- Record the canonical simultaneous-layer telescope and the `D4` two-copy
  capacity `P_2=2N+positive`.
- Replace a literal “next disjoint layer” target by the occurrence-labelled
  Iyama-wave transport gate; retain complete ladder terms before positive-part
  cancellation or minimalization.
