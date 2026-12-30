# Mixed-degree extension on the positive-gap input

Date: 2026-10-28
Agent: /root
Status: verified-computationally over Q, at a=1 only.

## Exact scope

The [proof note](../../threads/commutative-auslander-reiten/notes/2026-10-28-043738-all-tensor-actions-on-positive-gap-powers.md)
defines B,N and the endomorphisms h₁,…,h₄. The computation checks the
parameter derivative and its independent actions on the submodule and
quotient, then builds an extension for a mixed-degree matrix action.

The coefficient module N has dimension 20. In the displayed fixed basis,
the parameter derivative is d_v(u₃)=−yu₁ and all other derivative
images are zero. The h_i correction rows are

    0, 0, (0,24(v−3z),−112x), (0,2x,−y).

Native QPA checks that the resulting 40-dimensional coefficient extension
is a B-module; that each of the eight independent left/right h_i actions
is B-linear; and that all 64 ordered products of these actions are zero.
The restriction map Hom_B(W,N)→End_B(N) has rank 59, and adjoining the
identity raises the rank to 60. Thus this coefficient extension is
nonsplit.

For the 32-dimensional ring R=B[t]/(t⁴), the native row-action matrix

    t_M=[h₂  g₁],       g₁(f)=u₁,  g₁(u_j)=0,
        [ 0  h₃]

defines a 40-dimensional module M=N(1)⊕N. The program builds its
80-dimensional self-extension with the derivative in the extreme
coefficient block and β₃ in the corresponding t-correction block.
The checked quotient-module constructor verifies all B-relations,
commutation with t and the t⁴ relation. Native inclusion and projection
maps verify the short exact sequence. Its coefficient extension has the
previous nonsplit extension as the indicated direct-sum Ext component.

This is a formula check, not a new counterexample search: monogenic
couplings were already excluded. The theorem for every finite commutative
tensor factor and every multiplicity is the separate symbolic argument
in the note. No all-degree regular-target Ext claim is made at a=1.

## Reproduction and certificate

The standalone program uses qpa-rust 0.2.1 and exact rational
coefficients. Module elements and matrices use native right actions;
presentation matrices for N act on columns. All quotient, module, map,
Hom and rank operations use native QPA. Python specifies the input block
matrices and serializes exact coefficients. No earlier experiment is
imported.

```bash
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/commutative-auslander-reiten/initial_gap_extreme_blocks.py --generate data/commutative-auslander-reiten/initial-gap-extreme-blocks.json
uv run python experiments/commutative-auslander-reiten/initial_gap_extreme_blocks.py --verify data/commutative-auslander-reiten/initial-gap-extreme-blocks.json
```

Generation and verification each completed in approximately 0.09 seconds.
Syntax compilation passed. The verifier rebuilds the finite objects and
compares every mathematical field. The backend version is recorded,
without a revision compatibility allowlist.

The certificate contains the B and N presentations, the fixed basis
description and action matrices, derivative and h_i corrections,
nonsplitting ranks, mixed t-action and the lifted extension matrices.

- Local output: `data/commutative-auslander-reiten/initial-gap-extreme-blocks.json`
- Size: 5,663 bytes
- SHA256: `f8a4322a04153c842e4966df293c39d5af0fb0cd36b3da1b5d4873a5937e1cb8`

The data file is ignored by Git and can be regenerated from the tracked
program. This calculation is not an independent audit of the input's
infinite resolution or of the general tensor-action theorem.
