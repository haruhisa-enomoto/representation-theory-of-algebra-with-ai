# Computation: five control tests for a weighted-surface string quotient

Date: 2026-11-06T16:12:29+09:00
Agent: Codex
Status: verified-computationally over GF(3), in the finite scope below.
The passage from these tests to controlled functors uses a constructing-agent
theorem, not an independent audit of that theorem.

## Question and scope

Verify condition (1) of
[the finite control theorem](../../threads/ringel-combinatorial-survey/notes/2026-11-06-160723-problem-12-finite-control-test.md)
for three specified primitive cyclic words and five choices of sink.
The computation concerns the single pair T(P₁),T(I₁) and the specified
finite control class for each case. It is not a census of all bands or
all homogeneous tubes.

## Conventions and encoding

The coefficient field is GF(3). Modules are right modules, matrices act
on row vectors, and paths are written in traversal order. Vertices are
0,1,2, corresponding to vertices 1,2,3 of the cited source. The arrows are

```text
e:0→0, a:0→1, h:1→1, b:1→2, u:2→2, c:2→0.
```

The string algebra Γ is the quotient by the twelve monomial relations

```text
ab, eahbu, ee, ahbuc, bc, hbuce,
hh, bucea, ca, uceah, uu, ceahb.
```

Its dimension is 27. Uppercase letters in a word mean formal inverse
arrows. A sink position is a zero-based position in the cyclic word,
with the word's first letter starting at position zero.

For each case, the program builds T(I₁), T(P₁), all proper interval
push-downs other than T(I₁), and the indecomposable ranges of irreducible
maps starting at T(I₁). These ranges generate the same additive class
as the middle object of a minimal left almost split map. Native QPA
operations compute Hom bases, compositions, isomorphisms, radicals of
endomorphism algebras, irreducible maps, and the relevant ranks.

## Implementation and output

- Program and fixed-case verifier:
  [band_syzygy_control.py](../../experiments/ringel-combinatorial-survey/band_syzygy_control.py).
- Backend: `qpa-rust` 0.2.1, read from runtime package metadata.
- Machine-readable certificate:
  `data/ringel-combinatorial-survey/band-syzygy-control.json`.
- Deterministic inputs; no sampling or search seed.
- Regeneration command, from the repository root:

```bash
uv run python experiments/ringel-combinatorial-survey/band_syzygy_control.py
```

The verifier checks the algebra dimension, cyclic words and their
primitivity, forbidden subwords, module relations, the one-dimensional
semisimple endomorphism quotient of T(I₁), and the ranks below. The
certificate includes all control-module matrices, the source-pair
matrices, and coordinates of the source maps and control factorizations
in the computed Hom basis. The `data/` file is local and untracked;
the program and decisive invariants here suffice to regenerate it.

## Results

Here h is dim Hom_Γ(T(P₁),T(I₁)), and c is the dimension of the
subspace factoring through the candidate control class. In every row,
the two source maps are independent and their span intersects that
factorization subspace trivially.

| Word | Initial vertex | Sink | Short controls | Total controls | h | c | Intersection |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CUce | 0 | 0 | 8 | 10 | 4 | 2 | 0 |
| CUcE | 0 | 3 | 8 | 10 | 3 | 1 | 0 |
| AeCuBh | 1 | 0 | 26 | 28 | 6 | 4 | 0 |
| AeCuBh | 1 | 2 | 26 | 28 | 6 | 4 | 0 |
| AeCuBh | 1 | 4 | 26 | 28 | 6 | 4 | 0 |

All five tests pass. These ranks are the certified computational scope.

## Consequences and field extension

Extend scalars to k=an algebraic closure of GF(3). Hom spaces of the
specified finite-dimensional modules, their composition maps, and the
displayed rank conditions commute with this extension. The string
T(I₁) is absolutely indecomposable; the program also checks that its
endomorphism algebra modulo its radical is GF(3). Its left almost split
map remains left almost split after extension. For the noninjective
case this follows from Auslander–Reiten duality: the almost split
extension spans the simple socle of the relevant Ext module, and both
the duality and this split one-dimensional socle commute with scalar
extension. For an injective string, its quotient by the socle has the
same property directly.

Thus the five conditions (1) hold over k. The finite control theorem
then proves control on all of L, including all dimensions and both
transjective directions, for these five functors. This last conclusion
is a theoretical consequence of the finite calculation and the agent
proof; it is not a computational enumeration of L.

For the ambient weighted surface algebra Λ, replace each pair of
monomial relations above by its equality and add

```text
abu=eea=bce=hhb=cah=uuc=0.
```

This is the weight-one, parameter-one algebra in Example 5.10 of
Erdmann–Skowroński, *Weighted surface algebras*,
[arXiv:1703.02346v3](https://arxiv.org/abs/1703.02346v3).
The source TeX is
`references/items/arxiv/1703.02346v3/source/arxiv-source.tex`:
the presentation is at lines 3324–3388; the tame symmetric theorem
is at lines 491–510; the socle description is at lines 3039–3045;
and the largest string quotient is at lines 7228–7262.
The socle is generated by the length-six g-cycles, which vanish in Γ.

Therefore section 6 of the finite control theorem applies to Λ→Γ.
It gives controlled exact embeddings on L containing all first
syzygies over Λ of the band modules for these three words, at every
nonzero parameter and every Jordan-block size. No classification of
all homogeneous Λ-tubes is asserted. In particular, this does not
resolve Problem 12 at its full scope.

## Canonical implications

These five finite checks supply concrete applications of the control
criterion to a non-special-biserial ambient algebra. They replace the
previously unproved control step for these specified syzygy families.
The criterion for other windings and the general tame-target question
remain unresolved.
