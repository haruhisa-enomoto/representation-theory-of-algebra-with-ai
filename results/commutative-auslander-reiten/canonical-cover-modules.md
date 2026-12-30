# The first changed-module test over the canonical cover

Date: 2026-10-27 12:26:59 JST
Agent: /root/canonical_engineering; promoted by /root
Evidence: exact finite computation over GF(2), using qpa-rust 0.2.1;
not independently audited or owner-checked. Scope: the single parameter
`l=e1`, with the three modules specified below. No assertion about all
parameters or all modules is made by this computation.

Let A and U be the 30-dimensional commutative Gorenstein algebra and
31-dimensional module in section 3 of Boehmler--Marczinzik,
arXiv:2608.09701v1. The script parses the original source's 91 quadratic
supports and six linear module-presentation entries. Its source hash is
`f392d335883016ee8ea07323a5ad867167f03fca82b3fc4454c313baf8e4ee3f`.
Native QPA quotient and module operations reconstruct A and U and confirm
their dimensions and the module radical layers `(2,25,4)`.

The canonical socle monomial is `sigma=x1^2*x3`. The element dual to x1
under multiplication A1 x A2 -> A3 is

    u=x1*(x2+x3+x4+x6+x8+x9+x10+x11+x12+x14).

Native multiplication verifies `x_i*u=delta_i1*sigma`. The action of u on U
has rank one, while sigma annihilates U.

Set B=A[epsilon]/(epsilon^2). Let C consist of pairs `a+epsilon*b` with
the constant coefficient of b equal to the x1 coefficient of a. The basis
used is `1`, the fourteen elements `x_i+delta_i1*epsilon`, a basis of A2,
sigma, and the 29 elements of `epsilon*m_A`. Thus dim C=59. Let

    c=sigma+epsilon*u,    R=C/(c),    V=U+epsilon*U.

The C multiplication table is generated from native A products; the native
QPA structure-constant algebra and ideal quotient construct R. The script
checks that c annihilates the radical of C. R has dimension 58, radical
layers `(1,15,27,14,1)`, and one-dimensional socle. It is therefore a
commutative Artinian local Gorenstein algebra.

The row-action matrix for `a+epsilon*b` on V is
`[[a_U,b_U],[0,a_U]]`. Native QPA checks the C representation, the central
endomorphism c, and its square-zero property. Its rank is one. Define

    X=coker(c:V->V), Y=ker(c:V->V), H=ker(c)/im(c).

Kernels, cokernels, images, and induced submodule quotients are all native
QPA operations. To descend to R, the program lifts each R quiver generator
to C, applies its pair action on V, and transports that action through the
native inclusion or projection maps. The native R module constructor checks
the complete defining relations for each resulting module.

| Module | Dimension | Radical layers | Top | Socle | Projective | Self-Ext1 dimension |
| --- | ---: | --- | ---: | ---: | --- | ---: |
| X | 61 | (3,27,28,3) | 3 | 4 | no | 90 |
| Y | 61 | (14,26,17,4) | 14 | 4 | no | 451 |
| H | 60 | (14,26,17,3) | 14 | 4 | no | 486 |

For Y and H, the Ext computation uses the native vector-space dual, which
has top dimension four. Finite-dimensional duality identifies its first
self-Ext over the opposite algebra with the first self-Ext of the original
module. This avoids forming a projective cover with fourteen summands.
The direct X calculation has top dimension three. No higher Ext has been
computed; the lead agent's separate uniform grading obstruction makes
higher-degree testing of this module-change family unnecessary.

## Compact presentations

The native generic structure-constant-to-quiver conversion constructs all
paths shorter than the Loewy length, which is unnecessarily large here.
The script instead constructs finite border presentations while keeping all
linear-algebra operations in QPA. Native radical powers give a basis of
the radical modulo its square. Breadth-first multiplication by these
generators selects a basis of words, using native preimage tests over the
one-vertex no-arrow algebra. For every selected basis word and generator,
its product is either added as a new basis word or expressed as a relation
in earlier basis words.

These relations present the algebra: they express right multiplication on
a spanning set containing 1, so every word reduces to its span. Their
images vanish in the original structure-constant algebra, and the selected
images are linearly independent. Native quotient construction confirms
dimension and admissibility. The C presentation has 15 arrows and 827
relations; the R presentation has 15 arrows and 813 relations. Both
conversions together take less than one second in this run.

## Reproduction and manifest

The [ring construction](../../threads/commutative-auslander-reiten/notes/2026-10-27-122659-canonical-kernel-extensions-and-quartic-covers.md) identifies this native quotient with the canonical extension at λ=F∘∂/∂x₁. Run from the repository root:

```sh
uv run python experiments/commutative-auslander-reiten/canonical_cover_modules.py --generate data/commutative-auslander-reiten/canonical-cover-modules.json
uv run python experiments/commutative-auslander-reiten/canonical_cover_modules.py --verify data/commutative-auslander-reiten/canonical-cover-modules.json
```

Manifest:

- Data: `data/commutative-auslander-reiten/canonical-cover-modules.json` (local, ignored), 389,035 bytes.
- SHA-256: `02470643a93179c639b1bd4e05b8680589fa826d404a15b667d75fc57644e1b3`.
- Backend: qpa-rust 0.2.1, exact GF(2), Python 3.12.11 through uv.
- Scope: l=x₁*, the displayed ring and three modules, and their first self-Ext only.
- Conventions: right matrix modules, row-vector action, one-vertex border presentations for C and R; native duality for the Y,H first-Ext calculations.
- Inputs: the certificate embeds all 91 quadratic supports, six module-presentation columns, complete sparse C multiplication table, quotient element and lifts, R generator images, all three action-matrix systems, and invariants. The source hash is provenance; replay does not read the source.
- Validation: generation and source-independent replay succeeded. Replay ran from `/tmp` using absolute program/certificate paths and `uv run --project .`, recomputed all three Ext dimensions in 144.315 seconds, and ended with `stage=verified`. Altering the saved identity-square product to zero was rejected before Ext with `certificate mismatch: C_multiplication`.

The promoted program has no cached-Ext shortcut. It reconstructs native inputs and modules, compares them with the certificate, and recomputes the three first-Ext dimensions. Promotion preserves program and certificate bytes. The wider [Hilbert obstruction](../../threads/commutative-auslander-reiten/notes/2026-10-27-122659-universal-seed-output-obstruction.md) is a separate agent proof; this finite replay is not evidence for uncomputed parameters or degrees.
