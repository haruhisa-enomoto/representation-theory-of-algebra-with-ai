# The refactored normalization and form theorem

Date: 2026-08-26T14:54:20+09:00
Agent: codex
Status: proved/agent; independent regression audit passed

## Theorem

Let `k` be algebraically closed and let `A` be a basic connected
finite-dimensional representation-finite `k`-algebra.  Put `P=ray(A)`.

1. The algebra `A` has a normed multiplicative basis containing the local
   identities and compatible with every radical power.
2. If `char(k)≠2`, then

   ```text
   A≅kP.
   ```

3. If `char(k)=2`, let `R(P)` be the intrinsic finite set of completed
   order-two folds `U=r²` with zero seam and nonzero inserted seam.  Every
   subset `Y⊆R(P)` defines an associative representation-finite marked form
   `kP_Y` with ray category `P`; every representation-finite marked form is
   relatively isomorphic to a unique `kP_Y`; the empty subset is the standard
   form; and unmarked basic forms are the `Aut(P)`-orbits on `2^{R(P)}`.
4. For an arbitrary finite-dimensional representation-finite algebra in the
   same Morita scope, decorated block matrix units give the normed basis and
   its radical layers explicitly.  Basic Morita classes retain the form
   classification; literal nonbasic isomorphism with fixed projective
   multiplicities uses `Aut(P,n)`.

No conclusion of BGRS or a later equivalent normalization/form theorem is a
load-bearing input.

## Proof assembly

### Characteristic different from two

Claim 27 constructs a literal zero-preserving semi-normalization selector.
Every nondeep contour reduces to a completed fold, directed bridge, or exact
clean diamond, and the selected representative changes are globally
compatible.  Claim 8 removes the remaining scalar contour function.  Claim
28 therefore gives a normed ray basis, all radical layers, and `A≅kP`.

### Characteristic two

Claim 29 first normalizes the given algebra to one marked seam system.  Its
fresh finite obstruction package proves full external isolation of every
critical fold.  The stem corrections are then literal normalized radial
Hochschild `2`-cocycles; self-nesting is killed by the second inserted loop,
and cross-nesting is killed by isolation.  Claim 1 makes every subset
associative and preserves its ray category and normed basis.  Protected-loop
contour exactness removes the scalar twist of the original algebra, proving
normed-basis existence.

The original one-fold private-socle toggle failed because its fold-base
presentation kernels differ by the nonzero term `r³`.  Claim 30 now uses a
different global argument.  The full AR-radical associated graded of the
projective corner is `kP`: stable ray products have additive AR grade, while
marked unstable products have strictly larger grade and disappear in the
initial multiplication.  Iyama's radical-layer and τ-realization theorems
make this standard fiber representation-finite.  The orthogonal fold
cocycles then form one affine family through `kP`; Gabriel openness and
density of every coordinate torus prove that all supports `kP_Y` are
representation-finite simultaneously.  The seam invariant and automorphism
descent complete the marked and unmarked classifications.

### Nonbasic transport

The final section of Claim 30 decorates rectangular matrix units by the
basic categorical basis.  Matrix multiplication preserves the normed rule,
and radical powers are the entrywise amplifications of the corresponding
basic radical powers.  Direct products handle disconnected algebras.

## Five-package formalization interface

The proof is deliberately frozen behind five principal packages.

1. **Ray structure.**  Zero detection and deep scalarity, three coarse
   endpoint forms, closed-chain exclusion, and coefficient-independent
   contour exactness: Claims 3, 4, 6, and 8.
2. **Endpoint calculus.**  The order-two repeated-port block and endpoint
   transport: Claims 11--13.
3. **Literal selector.**  Completed folds, directed bridges, clean diamonds,
   and their compatible zero-preserving correction order: Claim 27.
4. **Marked deformation.**  Characteristic-two relocation, full isolation,
   orthogonal stem cocycles, arbitrary-subset associativity, and marked scalar
   exactness: Claims 1 and 29.
5. **Transport and descent.**  AR-grade mesh realization of the standard
   fiber, open orthogonal deformation, complete form invariants, automorphism
   orbits, and Morita amplification: Claim 30.

Claim 28 and the present theorem are corollary assemblies.  The direct
projective complex of Claim 26 and the AR-mesh calculations of Claims 15--17
are useful audits and examples but are not load-bearing in this final proof.
The failed Claims 18--25 remain open historical attempts and are not in the
dependency closure.

## Computational boundary

The selector and isolation packages state the human finite-search or
factor-closure theorem before each exact calculation.  Their scripts certify
only the resulting bounded presentations, Cartan tests, Hom retractions,
normal bases, or integral module commutants.  QPA is used only for independent
presentation-dimension checks over `GF(5)`; every load-bearing finite
calculation is integral and characteristic-free.  Exact commands, software,
scope, and output are recorded in Claims 27 and 29 and their linked notes.

## Audit status

The first independent whole-proof audit passed every load-bearing package
except the old Claim 30 presentation equality.  An independent regression
audit then passed the repaired Claim 30 and its attachment to the present
assembly at commit `11b896a0`.  It checked:

- AR-grade multiplication on the projective corner;
- preservation of the additive injective boundary under `Gr(mod A)` and the
  Iyama realization criterion;
- protected-loop normalization of every nonzero coefficient support; and
- the application of Gabriel openness to every coordinate support.

The durable verdict is
[Independent regression audit of the AR-grade repair](2026-08-26-161147-independent-regression-audit-ar-grade-repair.md).

## Canonical implications

- The disputed one-fold presentation proof remains historical evidence only;
  no Bautista--Salmerón transport is load-bearing.
- The campaign target is complete at `proved/agent`; Lean formalization and
  paper writing remain later owner-authorized phases.
