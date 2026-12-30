# Computation: rank-two radical-cube-zero boundedness search

Date: 2026-07-21T10:56:22+09:00
Agent: codex
Status: verified-computationally

## Question and scope

Let `k=GF(2)` and let `Q` have vertices `1,2`, loops `u:1->1` and
`v:2->2`, and arrows `a:1->2` and `b:2->1`.  The computation considered
every quotient `A=kQ/I` in which every cubic path is zero and the quadratic
part of `I` is an arbitrary uniform relation subspace.  There are five
subspaces in each of the four two-dimensional uniform path spaces, hence
`5^4=625` presentations.

Every presentation has the same radical-square-zero quotient.  Its separated
quiver has underlying affine four-cycle, so these are representation-infinite
search targets rather than cases already excluded by representation-finiteness.

The all-quadratic-relations presentation is the radical-square-zero case and
was omitted here.  For each of the remaining `624` presentations, the program
enumerated every indecomposable right module of total `k`-dimension at most
`4`.  For the `214` presentations whose quadratic quotient has dimension at
most `3`, it also enumerated every indecomposable right module of total
dimension at most `5`.

For each algebra the program asked whether three pairwise non-isomorphic
indecomposables have a self-orthogonal direct sum.  Since `|A|=2`, such a
triple would refute boundedness for that algebra.

## Conventions and encoding

Paths multiply left-to-right and modules are right modules.  The four
quadratic path pairs are ordered as

```text
(uu,ab), (ua,av), (vb,bu), (vv,ba).
```

Each presentation is a four-digit base-five word.  In a path pair, digits
`0,1,2,3,4` respectively mean: both paths are relations, only the first is a
relation, only the second is a relation, their sum is a relation, or neither
is a relation.  Thus their quadratic quotient dimensions are `0,1,1,1,2`.

All-degree Ext vanishing was not inferred from a fixed Ext cutoff.  For a
source module `M`, QPA decomposes `Omega(M)` into indecomposables and closes
the resulting finite set under indecomposable summands of first syzygies.  If
the closure is `C`, dimension shifting and additivity give

```text
Ext_A^i(M,N)=0 for every i>0
```

exactly when `Ext_A^1(M,N)=0` and `Ext_A^1(X,N)=0` for every `X` in `C`.
The search rejects any closure not completed within `32` indecomposable
types.  No module in either recorded scope was unresolved.

## Implementation

- Program: `experiments/boundedness-counterexample/rank2-radical-cube-zero-rust-qpa`
- Backend: source-faithful Rust QPA stable crate API
- Crates: `qpa-core 0.1.0`, `qpa-gbnp 0.1.0`
- Toolchain: `rustc 1.89.0 (29483883e 2025-08-04)`
- Field and side: `GF(2)`, finite-dimensional right modules
- Compatibility gate: `tools/research_preflight.py --profile qpa` passed
- Exact regeneration commands: recorded in the experiment `README.md`
- Nondeterminism: none

## Output

- `data/boundedness-counterexample/rank2-rad3-through-dimension-4.tsv`
  - SHA-256: `20b4e6d46b04f1c5a4712a4518c9a5647b1bd5c14ea8eac34d605fa4a30d4738`
  - 624 unique presentation rows; no duplicate encoding
- `data/boundedness-counterexample/rank2-rad3-through-dimension-5.tsv`
  - SHA-256: `3ef6a14c023f0ff05e0dbe2081adb62394204e35b041908e59b830bbe7f9f160`
  - 214 unique presentation rows; no duplicate encoding

## Result

No compatible triple was found, and no syzygy-type closure was unresolved.
In the dimension-four scope an algebra had at most `57` enumerated
indecomposables and at most `4` individually self-orthogonal ones.  In the
dimension-five scope the corresponding maxima were `56` and `6`.  The
maximum numbers of compatible pairs were respectively `2` and `4`, but none
formed a triangle.

Thus these exact finite scopes contain no boundedness counterexample.  This
does not address modules above the recorded dimensions, other fields, other
quivers, or the universal conjecture.
