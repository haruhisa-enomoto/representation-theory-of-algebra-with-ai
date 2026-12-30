# Positive-gap action and restriction diagnostic

Date: 2026-10-28
Agent: /root
Status: verified-computationally over Q, at a=1 only.

## Exact scope

The [mathematical note](../../threads/commutative-auslander-reiten/notes/2026-10-28-041702-positive-gap-multiplicities-and-full-end-actions.md)
defines B, N, its four degree-zero nilpotent endomorphisms H_i, and
E=End_B(N). This computation specializes the displayed parameter to one.
No all-degree regular-target vanishing is asserted at this rational point.

| Quantity | Value |
| --- | ---: |
| dim B, dim N | 8, 20 |
| Radical layers of N over B | (4,13,3) |
| dim Ext_B¹(N,N) | 19 |
| dim R₀, where R₀=B⊗Q[s₁,…,s₄]/(s_i s_j) | 40 |
| dim End_R₀(N), with s_i acting as H_i | 21 |
| dim Ext_R₀¹(N,N) | 46 |
| Rank of restriction from Ext_R₀¹ to Ext_B¹ | 15 |
| dim E | 60 |
| dim ker(E→N), evaluation at f | 40 |
| dim End_E(N) | 8 |
| dim Hom_E(ker(E→N),N) | 60 |
| Coboundary rank from Hom_E(E,N) | 12 |
| dim Ext_E¹(N,N) | 48 |
| Rank of restriction from Ext_E¹ to Ext_B¹ | 0 |

The explicit B-linear section of evaluation is checked as a native module
map, and its composite with evaluation is the identity. The symbolic
all-degree consequence over Q(a) is proved in the note, separately from
this calculation.

## Encoding and method

The program uses qpa-rust 0.2.1 over Q. B presentations use column
matrices; native modules are right modules, and native endomorphism
multiplication applies the left factor first. All polynomial, module,
kernel, Hom, Ext and rank operations use native QPA. Python constructs
inputs and serializes exact rational coefficients.

For R₀, native first-Ext representatives are compared with a B-projective
cover through a lifted comparison map. For E, its native structure
constants give the regular representation and the evaluated N. Hom
spaces and kernels are computed using a free path presentation through
which these representations factor. The exact sequence E→N computes
Ext_E because E is projective over itself; no projectivity over the free
path algebra is assumed. The regular-to-kernel Hom map has rank twelve,
and the computed restriction kills that entire image.

The local certificate embeds the B and N presentations, module action
matrices, the H_i actions, the full endomorphism basis, evaluation and
kernel matrices, the B-linear section, restriction matrices and resulting
dimensions. The verifier rebuilds the finite objects and compares every
mathematical field. It records the backend version without using it as a
compatibility allowlist.

## Reproduction

Run from the repository root:

```bash
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/commutative-auslander-reiten/initial_gap_action_restrictions.py --generate data/commutative-auslander-reiten/initial-gap-action-restrictions.json
uv run python experiments/commutative-auslander-reiten/initial_gap_action_restrictions.py --verify data/commutative-auslander-reiten/initial-gap-action-restrictions.json
```

The generation run completed in 4.61 seconds and certificate verification
in 4.91 seconds. Both include the native section and coboundary checks
above. Syntax compilation also passed.

Local output:

- Path: `data/commutative-auslander-reiten/initial-gap-action-restrictions.json`
- Size: 15,360 bytes
- SHA256: `5be51dce4b2e9536b275cdf01d6309bfbfc7912ea94ae850baf5317573e0381c`

The data file is ignored by Git. The standalone program regenerates it
without importing another experiment or relying on an existing data file.
This is a finite diagnostic, not a counterexample certificate or an
independent audit of the input module's all-degree construction.
