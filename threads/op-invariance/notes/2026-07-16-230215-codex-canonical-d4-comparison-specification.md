Date: 2026-07-16T23:02:15+09:00
Agent: codex
Type: theory
Campaign: merged-op-mechanism-selection
Strand: canonical-D4
Related strands: E-orthogonality, coordination

# Specification: the canonical D4 filtered comparison

This is the pre-construction specification required by the campaign mandate
(`2026-07-16-225544-merged-op-mechanism-selection-campaign-mandate.md`). It is
a declaration, not a progress claim. It fixes, before any construction work,
(1) which steps are claimed as general branching-vertex operations, (2) which
data are D4 instantiations, (3) the canonicity discipline, (4) the exact
success and obstruction verdicts, and (5) the verification artifacts. The
independent audit checks the eventual construction against this note.

## 0. The test configuration

Let `k` be algebraically closed, `B=k(0 -> 1 <- 2)` (inward hereditary A3),
and `A=B[P_1]` the one-point extension by the simple projective at the sink,
so `A` is the subspace (inward) hereditary `D4` algebra with `|ind A|=12`.
The packet is the full composition-hammock source deletion of the extension
simple (claims 95--96), with mesh labels and Iyama theta-recurrence exactly as
in claim 103: `4=P_1`, `6=P_0`, `7=P_2`, `9=I_1`, `2=I_0`, `3=I_2`, branching
middle `8` (multiplicity two in `theta_2`), hammock anchor arm through `5`,
and arm chains `6 -> 10 -> 2`, `7 -> 11 -> 3`, `5 -> 9 -> 1`. The arm
automorphism is `sigma=(6,10,2)(7,11,3)` fixing the anchor arm.

The comparison lives on the three arm endpoint frames of the deletion
hammock, i.e. the three `(P,I)` endpoint pairs of claim 114's common complex
`D B_E(P,I)` on this packet (the two `sigma`-swapped arm frames and the fixed
anchor frame), with the gate states of claim 110 as recorded in claim 115's
certificate (88 states per arm frame).

## 1. Steps claimed general (usable as black boxes; already proved at general scope)

- G1 (augmented bar). The finite augmented factorization bar `B_E(a,b)` with
  its selected-support filtration, functoriality, and Euler identity: the
  Euler matrix on `W=ind A-E` is `(K_(W,W))^(-1)` [claim 114].
- G2 (pivot sequence). For `E=E_0 union {x}`, the functorial support-filtered
  short exact sequence with quotient `Tot(L_x^(E_0)(a) tensor R_x^(E_0)(b))[1]`
  [claim 114].
- G3 (filtered duality). Pointwise duality followed by the finite normalized
  relative bar resolution: the functorial projective model of the hammock
  annihilator, the reversed pivot filtration, and the canonical zigzag joining
  the left- and right-dual models through the common scalar complex
  `D B_E(P,I)`, compatibly with the selected-support filtration [claim 114].
- G4 (kernel window). For an epic minimal right `add E`-approximation
  `0 -> K -> T -> W -> 0` with `Hom(add E,K)=0`, the natural
  quasi-isomorphism `B_E(a,W) ~= [Hom(a,T) -> Hom(a,W)]`, `H_1=Hom(a,K)`;
  and the conditional local theorem: a strict isolated gate window with a
  bicartesian four-sequence, an E-orthogonal boundary approximation, and no
  additional wall factors totalizes uniquely, with gate-neutral toggles
  tensoring in their Boolean support complexes [claim 115].
- G5 (occurrence comparison). The occurrence-pushout Koszul comparison
  `C_U(A) -> K_U(P)` for an injective occurrence map `A:T -> P` (natural,
  integral, equivariant, base-change compatible) and the characteristic-cycle
  staircase: exact rows `0 -> W_U(a) -> K_U(L) -> B_U(Q) -> 0` and
  `0 -> L[-m] -> W_U(a) -> B_U(Z) -> 0`, with the cycle rows
  `Z_i=im d_(i-1)=ker d_i` supplying overlap data [claims 106, 108].
- G6 (transport). Iyama invertible-pair/radical-layer transport on wall-free
  `pd>=2` windows in the standard mesh category (Bretscher--Gabriel
  standardness; Iyama's Radical Layers Theorem) [claims 89, 114].

Nothing else may be used as a general step. In particular no peeling/toggle
recurrences (claims 101--102, 110) enter the construction; they serve only as
numerical oracles in verification (Section 5).

## 2. Construction obligations (all three arm frames, sigma-coherently)

- C1 (characteristic filtration). A filtration of `D B_E(P,I)`, indexed by
  the complete Iyama characteristic of the packet, strictly compatible with
  the selected-support/Rees filtration, each of whose graded pieces is
  certified as exactly one of:
  (a) a wall-free invertible-pair window (G6);
  (b) an E-orthogonal crossed-square window (G4);
  (c) the totalized branching occurrence row on `{8_5,8_6,8_7}` with its
      mesh-diagonal quotient realized by a G5 cycle row;
  (d) a contractible identity factor.
- C2 (comparison maps). Q-to-S comparison chain maps assembled piecewise:
  invertible-pair transport on (a), the bicartesian exchange on (b), the G5
  canonical comparison (occurrence map on proper faces, identity at the
  terminal occurrence) on (c), the identity on (d). The assembled maps must
  satisfy the actual chain equations with both differentials and be
  `sigma`-equivariant.
- C3 (composites). Both composites of the two comparison directions computed
  before any minimalization, and identified with the declared canonical
  projectors (the partial-inverse equations in the sense of claim 91,
  restricted to this packet).

## 3. Canonicity discipline (the "no undeclared choice" contract)

1. Every object and map is defined by a universal property: minimal
   approximations, bar terms and differentials, pivot sequences, Koszul
   pushouts natural in `A:T -> P`, cycle rows as images/kernels, duality
   `D=Hom_k(-,k)`.
2. Standardness (G6) may be used to compute Hom spaces and verify identities,
   never to choose splittings. Any splitting appearing in an intermediate
   step must either be eliminated (work with the exact sequences) or proved
   choice-independent.
3. The only permitted order dependence is one Hom-compatible total order on
   `ind A` (claim 90's triangular scans), declared below as instantiation
   data; all constructed objects must be independent of it up to the unique
   one-shore normal form of claim 90.
4. All verification matrices are computed over `Z`, with a mod-2 base-change
   spot check (Koszul signs are load-bearing; claims 103--105).

## 4. Instantiation data (exhaustive; nothing else is D4-specific)

- I1. The algebra, packet, labels, theta values, and `sigma` of Section 0.
- I2. One Hom-compatible total order on `ind A`: by radical depth in the
  standard mesh category, ties broken by the label order of Section 0.
- I3. The three arm endpoint frames of Section 0.
- I4. Numerical oracles, used only as cross-checks and never as inputs: the
  claim 115 certificate populations (88 gate states per arm frame; the
  refuted literal-edge matchings 55/88), claim 100's current and `66/192`
  matching bound, and claim 101/102's three wave currents.

## 5. Verdicts

- SUCCESS: C1--C3 hold on all three frames with the discipline of Section 3;
  this satisfies the mandate's six acceptance criteria. Scope caution:
  success instantiates the general recipe on the first branching control; it
  does not prove the general coverage theorem (adversarial checklist 9), and
  the general theorem remains OP-strength until proved by other means.
- OBSTRUCTION I (coverage): a graded piece of the canonical filtration not of
  type (a)--(d); certified by exhibiting the piece and the failed typing.
- OBSTRUCTION II (strictness): the characteristic filtration is not
  Rees-strict; certified by the exact term where the grading jumps.
- OBSTRUCTION III (chain/equivariance): the assembled comparison fails a
  chain equation or `sigma`-equivariance; certified by the nonzero difference.
- OBSTRUCTION IV (composite): chain equations hold but a composite is not the
  declared projector; certified by the composite matrix.

Any obstruction I--IV is a mechanism kill for present purposes and is not to
be repaired by a new operator layer or terminology (mandate rule). An
assembly that succeeds only after an undeclared D4-specific choice is
recorded as OBSTRUCTION III (naturality), not success.

## 6. Verification artifacts

`experiments/op-invariance/canonical_d4_filtered_comparison.py` with paired
`data/` and `results/` outputs, checking: (V1) bar Euler matrices equal the
inverse residual mesh blocks on all frames; (V2) Rees-strictness of the
characteristic filtration; (V3) graded-piece typing (a)--(d); (V4) chain
equations and `sigma`-equivariance over `Z` and mod 2; (V5) both composites;
(V6) oracle agreement with I4. The script is direct-sum-safe where closure
predicates appear and prints the thread conventions.

## Proposed ledger changes

None now. This note is the declared audit target for strand S1; the first
ledger-relevant event is a Section 5 verdict.
