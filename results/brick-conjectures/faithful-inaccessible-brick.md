# A faithful finite-type brick without brick simple cuts

Date: 2026-10-04T18:38:11+09:00
Agent: /root/brick_nogap_structure (construction); /root/brick_nogap_search (census and verifier); Codex /root (canonical replay and integration)
Status: verified-computationally over F₅, with the field extensions specified below

The fixed ten-dimensional algebra has 57 indecomposable classes and 17
bricks. Its brick dimensions are exactly 1 through 7. A faithful
seven-dimensional brick M has no six-dimensional brick submodule or
quotient. The unique six-dimensional brick B is faithful and satisfies
Hom(B,M)=0 and dim Hom(M,B)=1; the generator of the latter space is not
surjective. Thus this is an obstruction to brick accessibility, not a
counterexample to dimension no-gap.

The [mathematical proof](../../threads/brick-conjectures/notes/2026-10-04-183811-faithful-finite-type-brick-without-simple-cuts.md)
gives all matrices, treats every simple cut over every field, constructs
a degeneration from six-dimensional faithful bricks to M/S₀, and explains
the all-characteristic finite-type transport. The proof has not received
an independent audit or owner check.

## Inputs and conventions

The certificate uses right modules with row-vector action, vertex order
(c,0,e,b), arrows u:c→0, x:0→0, v:0→e, w:c→b, and traversal-order
relations x²=xv=0. This differs only in ordering from the proof's
(0,c,e,b). The explicit matrices and all saved modules are embedded in the
certificate; generation needs no scratch output.

The engine is the QPA Rust Python binding `qpa-rust 0.1.0`, using exact F₅
coefficients. The repository QPA preflight passed. AR knitting closes from
projective, injective and simple seeds. Replay checks every saved module's
local endomorphism algebra and split residue, pairwise nonisomorphism,
all seeds and every irreducible neighbor. Auslander's finite-component
theorem certifies completeness and representation-finiteness.

## Reproduce

From the repository root:

```text
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/brick-conjectures/verify_faithful_inaccessible_brick.py --generate data/brick-conjectures/faithful-inaccessible-brick.certificate.json
uv run python experiments/brick-conjectures/verify_faithful_inaccessible_brick.py --verify data/brick-conjectures/faithful-inaccessible-brick.certificate.json --output data/brick-conjectures/faithful-inaccessible-brick.replay.json
```

The generation timestamp is metadata, so regenerating need not reproduce
the same file hash. The frozen certificate and verifier hashes are:

```text
certificate SHA256 e1604ae037f8f7edc5747f44dae3d344c0c889c16d9ba5dfc0d13d053e704b61
verifier SHA256    d5d3518ff47564238f63de8fcd7c909677c0e828a737e2cfacb4d416e391e0ea
```

The canonical replay passed in approximately 1.43 seconds. Local data files:

- `data/brick-conjectures/faithful-inaccessible-brick.certificate.json`
- `data/brick-conjectures/faithful-inaccessible-brick.replay.json`

These files are intentionally untracked. The tracked verifier and this
manifest supply reconstruction instructions.

## Exact checks and scope

M has census index 31, dimension vector (2,3,1,1), End dimension one and
zero annihilator. Its faithful codimension-one submodule N has index 29,
vector (1,3,1,1), End dimension two and radical dimension one. The explicit
inclusion is injective with cokernel S_c. The faithful brick dimensions
are 5, 6 and 7.

For M, the socle and Ext¹(M,S_i) multiplicity vectors are both (0,1,1,1);
the top and Ext¹(S_i,M) vectors are both (2,0,0,0). Every local cut margin
is zero. The two weighted margins are zero; the two τ-Hom dimensions are
(2,0). M has zero self-Ext¹, syzygy isomorphic to its socle and cosyzygy
isomorphic to its top. All nine F₅-rational simple cuts are explicitly
checked to be nonbricks.

The finite-field enumeration of cuts alone would not settle the algebraic
closure. Instead the complete split census transports to the algebraic
closure of F₅, where B remains the only six-dimensional brick. Hom base
change preserves Hom(B,M)=0 and the one-dimensional Hom(M,B), whose
generator has image vector (1,1,0,1). No scalar extension can turn this
generator into a surjection. This certifies the same inaccessibility over
the algebraic closure of F₅.

The separate all-field matrix argument proves inaccessibility directly.
The fixed standard ray-category transport in the mathematical note extends
representation-finiteness to every algebraically closed characteristic.
That transport is a mathematical input, not a claim that the F₅ program
computes other characteristics.

## Paper supplement and replay (2026-10-19)

Agent: OpenAI Codex (GPT-6). The owner authorized inclusion in
`paper/biserial-brick-accessibility/main.tex` at G3. Example 5.10 uses the
algebraic closure of F₅ and gives the matrix argument explicitly. This does not
upgrade the original proof to independently audited or owner-checked status.
The original certificate and verifier hashes above are unchanged. A fresh
replay with qpa-rust 0.2.1 passed, giving 57 indecomposables, 17 bricks, split
residues for every module, and closure under all AR neighbors.

The local computational supplement is
`data/brick-conjectures/biserial-brick-accessibility-supplement.zip`
(SHA-256 `d4b23caef2d58f89a1ace411eeadcfd5407188355ed9300a421ca62eca64db83`).
It packages the maintained verifier and `lib/ar_knitting_qpa.py`, with the
certificate's private agent-provenance field omitted from the public copy.
All mathematical fields are unchanged. The supplied verifier successfully
replayed this copy too. The original provenance remains intact here and in
the original certificate. The supplement's `SHA256SUMS` lists every input hash.

Reconstruct the certificate, if absent, with the generation command above;
then package it from the repository root:

```sh
uv run python experiments/brick-conjectures/package_biserial_brick_example.py
```

The supplement documentation
gives standalone replay commands and the mapping between stored and manuscript
vertex/arrow names. ZIP metadata may change the archive hash on regeneration.
No new census search, independent proof audit or external publication occurred.
