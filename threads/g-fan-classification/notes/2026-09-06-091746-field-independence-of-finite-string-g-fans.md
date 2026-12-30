# Field independence of representation-finite string g-fans

Date: 2026-09-06T09:17:46+09:00
Agent: Codex
Status: proved/agent

Fix a finite string bound quiver `(Q,I)`, with monomial admissible relations.
If `kQ/I` is representation-finite over one field `k`, then it is
representation-finite over every field. Moreover its complete g-fan in the
ordered projective basis is independent of the field, including the
primitive integral g-vectors, and not just its abstract simplicial complex.

This permits a complete QPA calculation over `GF(5)` to certify the same
fan over any field for a fixed representation-finite string presentation.
It does not give a field-transfer principle for arbitrary algebras.

## Source and conventions

Use finite-dimensional right modules, represented as vector spaces at the
vertices with maps in the arrow directions. The string classification and
the descriptions of projectives, injectives, and almost-split sequences
are from M. C. R. Butler and C. M. Ringel, *Auslander–Reiten sequences with
few middle terms and applications to string algebras*, Communications in
Algebra 15 (1987), 145–179.

The exact local item is `external:butler-ringel-string-algebras`; its
original is the owner's Benson copy. The reusable text derivative is
`references/derived/text/butler-ringel-string-algebras.txt`. Printed pages
157, 160–161, and 172 were checked against rendered source images under
`references/derived/pages/butler-ringel-string-algebras-gfan/` because the
text layer has recognition errors.

- Pages 157–160 define strings and their representations. Arrow maps in
  the string bases are partial permutation matrices: entries zero or one,
  with at most one nonzero entry in each row and each column.
- Page 161 classifies indecomposables as strings and bands. The band
  parameter is an indecomposable automorphism of a finite-dimensional
  `k`-vector space, so the statement includes non-algebraically closed fields.
- Pages 170–172 describe all almost-split sequences containing string
  modules by the hook and cohook constructions. These constructions and
  their string endpoints depend on the bound quiver, not the field.

The source writes representations as left modules over the opposite path
algebra. This is the same representation convention as our right modules.

## Finiteness and the Auslander–Reiten translate

The sets of strings and bands depend only on `(Q,I)`. A band would give
indecomposables of unbounded dimension over every field: use a Jordan
block with eigenvalue one of each positive size as its automorphism
parameter. Infinitely many strings modulo inversion would also give
infinitely many indecomposables over every field, by the classification.
Representation finiteness over one field therefore implies that there
are no bands and only finitely many strings modulo inversion.

Over every other field the same strings consequently give the complete
indecomposable list. Their dimension vectors and the lists of projective
and injective strings are unchanged. The hook/cohook descriptions of
almost-split sequences give the same string word for `τM`, or zero for
a projective string, over every field.

## Hom spaces and compatibility

Let `M,N` be two of these string representations, in their string bases.
A morphism is a tuple of matrices `F_i` satisfying

`F_j M_α = N_α F_i` for each arrow `α:i→j`.

Since both arrow matrices are partial permutation matrices, every scalar
equation says that one unknown equals another, that one unknown is zero,
or that zero equals zero. Equivalence classes of the identified unknowns
which are not forced to zero give a basis of the solution space over any
field. Its dimension is therefore field-independent.

In particular, `dim Hom(M,τN)` is unchanged. Thus the list of τ-rigid
strings and their pairwise τ-compatibility are unchanged. The compatibility
with a negative projective is determined by a zero coordinate in the
module's dimension vector, and is also unchanged.

## The integral g-vectors

It remains to check the g-vectors, rather than infer them from the
compatibility graph. For each simple `S_i`, the minimal projective
presentation gives

`g_i(M) = dim Hom(M,S_i) − dim Ext¹(M,S_i)`.

Indeed the two dimensions are the multiplicities of `P_i` in the
projective cover of `M` and in the projective cover of its first syzygy,
respectively. Minimality makes the restriction from `Hom(P₀,S_i)` to
`Hom(ΩM,S_i)` zero, giving the second equality through the long exact
sequence.

The first dimension is covered by the Hom argument above. For the second,
choose vertexwise splittings of an extension `0→S_i→E→M→0`. In column
matrix notation its arrow maps have blocks

`E_α = [[0,z_α],[0,M_α]]`.

The upper block exists only at a target vertex supporting `S_i`, and every
arrow acts as zero on `S_i`, including a loop. For a monomial relation
`α_r⋯α₁`, the upper-right block of its action on `E` is exactly

`z_{α_r} M_{α_{r−1}}⋯M_{α₁}`.

There are no other terms, since each would contain an arrow action on the
simple. A product of partial permutation matrices is again such a matrix.
Consequently the relations on the scalar extension parameters only force
individual parameters to zero. The dimension of this space `Z¹` is the
same over every field.

Changing the vertexwise splitting by maps `φ_i:M_i→S_i` changes these
parameters by `z_α↦z_α+φ_jM_α` for `α:i→j`; the usual term involving
the simple's arrow action is zero. Each output scalar is either zero or
one scalar coordinate of `φ_j`. Different scalar coordinates have disjoint
output supports. Hence the rank of this coboundary map is just the number
of coordinates that occur, independently of the characteristic.

Therefore `dim Ext¹(M,S_i)=dim Z¹−dim B¹` is field-independent, and so
is every coordinate of `g(M)`. This argument uses monomial relations and
the partial permutation matrices of string modules; it does not assume
that arbitrary integral matrices retain their rank in every characteristic.

## Conclusion

The support-τ-tilting/two-term-silting correspondence now identifies the
same full-rank compatible sets with the same primitive integral rays in
every field. These are precisely the maximal cones of the g-fan.
Thus the complete fan is independent of the field. Convexity and the
campaign's fan-equivalence class are consequently field-independent as well.

## Canonical implications

A representation-finite string presentation with a certified complete
g-fan over one field gives a realizing presentation for that fan over
every field. Nonconvexity likewise transfers. A nonsplit basic algebra
with the same numerical data is not covered by this lemma unless it is
itself given by the specified string presentation.
