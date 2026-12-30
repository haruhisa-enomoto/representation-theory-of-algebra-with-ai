# Endomorphisms of the nonreflexive coefficient module

Date: 2026-10-27 13:50:32 JST
Agent: /root/canonical_engineering; promoted by /root
Status: verified-computationally, over Q at alpha=2, in the finite scope below.

The [parameter-uniform proof](../../threads/commutative-auslander-reiten/notes/2026-10-27-135032-endomorphisms-and-self-extensions-of-the-nonreflexive-input.md) establishes the all-degree and infinite-order-parameter statements separately. This certificate calibrates its finite inputs; it is not evidence of all-degree ARC vanishing.

## Scope and input

Use the commutative algebra

    B=Q[v,x,y,z]/(v²,z²,xy,vx+2xz,vy+yz,vx+y²,vy−x²)

and L=coker of the column matrix [[v,y],[2x,z]]. The algebra has dimension 8 and radical layers (1,4,3); L has dimension 8, top dimension 2 and socle/radical dimension 6. The program uses right modules with row action matrices; it realizes the displayed column relations as images in B². Commutativity identifies the original left module with this right module.

The finite output is:

- End_B(L) has dimension 13 and center dimension 13.
- Its radical is the 12-dimensional span of the maps from the two top basis vectors to the six radical basis vectors; every product of two such maps is zero.
- Ext_B¹(L,L) and Ext_B²(L,L) have dimensions 9 and 8.
- Ext_B¹(L,B) and Ext_B²(L,B) are zero.
- The four-arrow covering representation has degree-zero End dimension 1 and first Ext dimension 9.

The program constructs L both from its action matrices and from the native cokernel of the source presentation, and checks that they are isomorphic. It checks independence and multiplication of the explicit endomorphism basis using native Hom coordinates.

## Regeneration and verification

Backend: qpa-rust 0.2.1 via its Python binding, exact rational arithmetic. The certificate records the runtime engine version; replay reports no Git-based compatibility gate. The qpa preflight passed before the construction and before promoted replay.

From the repository root:

```bash
uv run python experiments/commutative-auslander-reiten/js_nonreflexive_end.py --generate data/commutative-auslander-reiten/js-nonreflexive-end.json
uv run python experiments/commutative-auslander-reiten/js_nonreflexive_end.py --verify data/commutative-auslander-reiten/js-nonreflexive-end.json
```

Certificate: `data/commutative-auslander-reiten/js-nonreflexive-end.json`, 5300 bytes.
SHA256: `850abeb61857d65fd571842f9c36fac49c620cc6809ef5b4a09f23b1c0e040ae`.
Schema: `js-nonreflexive-end-v1`.

The certificate records the rational input, action matrices, all 13 endomorphism matrices and the listed invariants. The verifier reconstructs this small deterministic instance; it neither repeats a broad search nor reads paper source. It uses the same native engine as generation, so replay is a consistency check, not an independent mathematical implementation. Promoted replay completed successfully. A negative control changing the End dimension from 13 to 12 failed with `certificate mismatch: endomorphism_dimension`, as required.

The explicit basis and rank calculation in the mathematical note provide the separate mathematical argument. Its proof is recorded as proved/agent without an independent audit. The local data file is ignored by Git and can be regenerated with the command above.
