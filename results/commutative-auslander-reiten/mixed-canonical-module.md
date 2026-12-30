# Exact simultaneous cubic lift and surviving first Ext

Date: 2026-10-27 13:02:20 JST
Agent: /root/canonical_engineering; filtered argument by /root; promoted by /root
Status: verified-computationally over F₂ for finite ranks and Ext; proved/agent for the filtered-deformation consequence. Not independently audited or owner-checked.

For the weighted pair R₅₈,X₆₁ with H_X=(2,27,29,3), every cubic canonical-ring direction admits an exact weight-one module correction. The 2114×1176 constraint matrix has rank 1176 and kernel dimension 938. Weight bounds make each linear solution an exact polynomial family. The chosen solution for the coefficient functional (x₁²x₂)* has first self-Ext dimension 90 at t=1; simultaneous weight dilation identifies every nonzero fiber, including the generic fiber after scalar extension.

The native graded Hom dimensions in internal weights −3,…,3 are (0,0,0,1,41,55,6). The degree-one change-of-basis map has rank 883 from its 924-dimensional domain, and its composite with the constraint matrix is zero. Consequently Ext¹ of internal weight one has dimension 938−883=55. The [filtered bar argument](../../threads/commutative-auslander-reiten/notes/2026-10-27-130220-coupled-lifts-and-surviving-extensions.md) proves all 55 classes survive every positive-weight deformation with this associated graded pair. This includes all cubic directions and all 938 correction parameters; the exact numerical t=1 test alone has only its one-pair scope.

Run from the repository root:

```sh
uv run python experiments/commutative-auslander-reiten/mixed_canonical_module.py --generate data/commutative-auslander-reiten/mixed-canonical-module.json
uv run python experiments/commutative-auslander-reiten/mixed_canonical_module.py --verify data/commutative-auslander-reiten/mixed-canonical-module.json
```

Manifest:

- Data: `data/commutative-auslander-reiten/mixed-canonical-module.json` (local, ignored), 5,663,149 bytes.
- SHA-256: `b99e140a36d30583ac86b8b32cf24a92b57d98fed1d7106c479cd893cb27e44a`.
- Backend: qpa-rust 0.2.1, exact GF(2), Python 3.12.11 through uv; right matrix modules with row actions.
- Inputs: all A/U presentation supports, the complete canonical multiplication and cubic cocycle, homogeneous X actions, the full constraint matrix, saved correction, graded Hom and sparse gauge data are embedded. Native module constructors check relations; graded Hom uses the finite covering quiver with an arrow for every positive-weight basis action.
- Generation reads [mixed-canonical-input.json](mixed-canonical-gauge.md) and [canonical-cover-modules.json](canonical-cover-modules.md). Their manifests supply upstream regeneration. Verification needs only its own certificate, with no source TeX or imported experiment.
- Validation: source-independent replay from `/tmp` exited zero in 26.358 seconds and recomputed all recorded quantities, including Ext¹=90. Altering the saved identity action was rejected before Ext with `certificate mismatch: canonical_actions`.

Promotion adds a generation mode to the standalone verifier; it leaves the certificate bytes and mathematical replay unchanged. The promoted generation mode was exercised separately against the preserved mathematical results. No claim of intrinsic nongradedness or an ARC witness is made.
