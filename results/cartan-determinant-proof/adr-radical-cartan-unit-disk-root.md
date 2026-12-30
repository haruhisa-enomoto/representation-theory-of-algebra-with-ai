# Computation: ADR radical-Cartan unit-disk root

Date: 2026-07-23T23:08:07+09:00
Agent: codex; witness found by internal agent `radical_root_search` and
independently rerun by lead codex
Status: verified-computationally

## Question and scope

Test whether finite global dimension forces the radical-layer graded Cartan
determinant

```text
D_A(t)=det C_(gr_J A)(t)
```

to have no zero in the open complex unit disk. The computation verifies one
explicit characteristic-zero ADR algebra; it is not a search over all ADR
algebras.

## Conventions and encoding

The QPA engine uses right modules. In standard function-composition notation,
its basic quiver presentation is

```text
B = Q<x,y>/(x^2,y^3,yx-xy^2),
G = B + B/J^3 + B/J^2 + B/J,
A = End_(mod-B)(G)^op.
```

In the proof thread's left-module convention this is

```text
C = B^op = Q<x,y>/(x^2,y^3,xy-y^2x),
A = End_C(C + C/J^3 + C/J^2 + C/J)^op.
```

The computed matrix has one row per right indecomposable projective and one
column per right simple. Layerwise its `(i,j)` entry is

```text
dim e_i(J^p/J^(p+1))e_j
  = [J^p A e_j/J^(p+1) A e_j:S_i],
```

so numerically it is already the thread's left simple-row,
projective-column matrix. Path products in the displayed QPA presentation use
the QPA right-module convention. One may instead take the ordinary
endomorphism ring throughout: its radical-layer matrix is the transpose, its
determinant is identical, and its global dimension is the same.

## Implementation

- Program:
  [`verify-adr-radical-cartan-root-python-qpa.py`](../../experiments/cartan-determinant-proof/verify-adr-radical-cartan-root-python-qpa.py)
- Backend and version: source-faithful qpa-rust Python binding `0.1.0`
- Coefficients and module side: `Q`, right modules
- Relevant dependency versions: Python `3.12.11`, SymPy `1.14.0`
- Preflight:
  `uv run python tools/research_preflight.py --profile qpa`
- Exact command from repository root:
  `uv run python experiments/cartan-determinant-proof/verify-adr-radical-cartan-root-python-qpa.py`
- Seed or nondeterminism: none; the construction and exact linear algebra are
  deterministic.

## Output

- Machine-readable certificate:
  `adr-radical-cartan-unit-disk-root.json`
- Certificate verifier: the program above reconstructs the QPA algebra,
  computes every projective radical series, and compares the full payload to
  the checked certificate.
- Decisive invariants:

  ```text
  dim B=6,       Loewy length(B)=4,
  dim A=48,      Loewy length(A)=9,
  gldim A=4,     det C(A)=1.
  ```

## Result

The exact projective-row radical-layer matrix is

```text
[1+t^2+t^3+t^5+t^6+t^8  t+t^3+t^4+t^6+t^7  t^2+t^4+t^5  t^3]
[t+t^2+t^4+t^5+t^7      1+t^2+t^3+t^5+t^6  t+t^3+t^4    t^2]
[t+t^3+t^4+t^6          t+t^2+t^4+t^5       1+t^2+t^3    t  ]
[t^2+t^4                t^2+t^3              2t           1  ]
```

and exact expansion gives

```text
D_A(t)=1-t^2+t^3.
```

Since `D_A(-1)=-1` and `D_A(0)=1`, it has a real zero in `(-1,0)`.
More precisely, the unique zero inside the unit disk is `-1/rho`, where
`rho^3=rho+1`, so the associated cyclic-Euler coefficient growth rate is
`rho`, approximately `1.324718`.

On the positive interval,

```text
D_A(t)=1-t^2(1-t) >= 23/27 > 0.
```

Thus the witness does not test the positive-real root forced by a negative
ordinary Cartan determinant.

Finite global dimension also follows without the bounded engine calculation:
Auslander's ADR lemma, quoted by Saorin at
`references/derived/text/saorin-monoid-gradings-cartan.txt`, lines 379--381,
applies to every local algebra of this form. Saorin's lines 524--526 give the
six-element basis and Loewy length of the opposite source algebra used here.

Although the exact computation is over `Q`, it gives a witness over the
campaign's algebraically closed characteristic-zero field after scalar
extension to `Qbar`. The split semisimple quotient makes the radical layers,
the displayed matrix, and `D_A(t)` invariant under this extension. Base
change of the computed projective resolutions preserves global dimension
four.

## Canonical implications

- Finite global dimension does not make `D_A(t)` zero-free in the open unit
  disk.
- By Igusa's formula, exponential radical-graded relative-cyclic Euler growth
  can occur and be canceled completely by the radical-filtered cyclic
  spectral sequence of a finite-global-dimension algebra.
- This one-branch witness has no positive root. The separate
  [`fiber-adr-positive-roots.md`](fiber-adr-positive-roots.md) family shows
  that seven fiber-product branches do produce two roots in `(0,1)`, so the
  positive-real zero-free strengthening also fails.
