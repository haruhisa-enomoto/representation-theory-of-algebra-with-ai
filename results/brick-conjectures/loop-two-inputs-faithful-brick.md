# A faithful non-τ-rigid brick in finite representation type

Date: 2026-10-04T16:15:43+09:00
Agent: /root/brick_nogap_search (QPA certificate), Codex /root (construction and integration)
Status: verified-computationally over F₅; the linked agent proof extends
this complete split census to the algebraic closure of F₅.

The [mathematical note](../../threads/brick-conjectures/notes/2026-10-04-161543-faithful-brick-with-infinite-projective-dimension-in-finite-type.md) states the algebra,
module, infinite projective resolution and scalar-extension proof. This
example refutes a proposed homological reduction. It does not refute
brick no-gap.

## Exact input and scope

Use right modules, row-vector action and traversal-order path multiplication.
Vertices: 0,1,2. Arrows: x:0→0, u:1→0, v:2→0. Relations: x²=vx=0.
The faithful brick has dimension vector (2,1,1), with
x=[[0,1],[0,0]], u=[[1,0]], v=[[0,1]]. For left modules take the opposite
algebra. The field for every engine calculation is F₅.

The certificate contains 17 pairwise nonisomorphic indecomposables,
eight bricks, and explicit maps witnessing brick accessibility for all
five nonsimple bricks. Brick dimensions are exactly 1,2,3,4. Each
endomorphism algebra has one-dimensional semisimple quotient.

Replay reconstructs the fixed modules, checks relations, isomorphism
classes, all End/rad dimensions, all projective/injective/simple seeds,
and closure under every QPA irreducible predecessor and successor.
It checks each saved accessibility map for injectivity or surjectivity.
This is a complete finite AR component, not a length-bounded enumeration.
The candidate has End dimension 1, annihilator dimension 0, self-Ext¹
dimension 0, and Hom(M,τM) dimension 1. It has ΩM≅S₀≅ΩS₀ with S₀
nonprojective, and injective dimension exactly 1.

## Local certificate and commands

Program: [verify_loop_two_inputs_faithful_brick.py](../../experiments/brick-conjectures/verify_loop_two_inputs_faithful_brick.py).
Local output: `data/brick-conjectures/loop-two-inputs-faithful-brick.certificate.json`.
SHA-256: `1a06bf47aaa0bd82e90e9169bda40ef1329592120e8a589fba979a300ac7bb97`.
The data file is ignored by Git. Regeneration changes timestamp metadata,
so a freshly generated file need not have this byte hash.

From the repository root:

```bash
uv run python tools/research_preflight.py --profile qpa
PYTHONPATH=. uv run python experiments/brick-conjectures/verify_loop_two_inputs_faithful_brick.py --generate --output data/brick-conjectures/loop-two-inputs-faithful-brick.certificate.json
PYTHONPATH=. uv run python experiments/brick-conjectures/verify_loop_two_inputs_faithful_brick.py --verify data/brick-conjectures/loop-two-inputs-faithful-brick.certificate.json
```

Generation uses complete AR knitting with no cap. Replay uses the fixed
certificate and does not run a discovery census. Both paths passed at
integration. The original diagnostic cap was 200 and its queue exhausted
at 17; the promoted complete generation also exhausts at 17.

Backend: qpa-rust 0.1.0 Python binding, Python 3.12.11.
Inputs and witness search are deterministic; no random seed is used.
No shared engine or library was changed. Replay is a computational
certificate check, not an independent mathematical audit.

## Field extension and limits

The companion note proves that a complete finite census over a perfect
field remains complete over its algebraic closure if all listed
endomorphism residues equal the base field. This applies to the 17 modules.
Hom and Ext computations, minimal projective and injective resolutions,
and the witnessed exact maps base-change. Thus the stated example exists
over the algebraic closure of F₅. No characteristic-independent census
is claimed.
