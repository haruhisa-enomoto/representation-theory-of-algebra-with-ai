# An E8 trivial extension refutes the precluster Cartan criterion

Date: 2026-08-06T09:09:52+09:00
Agent: Codex (GPT-5)

## Result

The Cartan-determinant question for precluster tilting modules posed by
Marczinzik--Owens has a negative answer in its stated generality.  Over every
field there is a basic connected algebra `A` with a precluster tilting module
`M` such that

```text
det C(End_A(M)) = 1,
```

but `M` is not cluster tilting.

This is an adjacent result, not a counterexample to the Cartan determinant
conjecture: the endomorphism algebra below has infinite global dimension.

## Construction

Let `Q` be the bipartite orientation of the `E8` graph with arrows

```text
1 -> 3,   4 -> 3,   4 -> 2,   4 -> 5,
6 -> 5,   6 -> 7,   8 -> 7.
```

Thus the underlying edges are

```text
1--3--4--5--6--7--8,   2--4,
```

and every arrow goes from the color class `{1,4,6,8}` to the color class
`{2,3,5,7}`.  Put `H=kQ` and let

```text
A=T(H)=H direct_sum D(H)
```

be the trivial extension.  The algebra `A` is basic, connected,
nonsemisimple, and symmetric; it has dimension `2(8+7)=30`.  Take the regular
left module `M={}_A A` and put

```text
B=End_A(M)=A^op.
```

## The Cartan determinant

For primitive idempotents `e_i`, the trivial-extension decomposition gives

```text
e_i A e_j = e_i H e_j direct_sum D(e_j H e_i).
```

Consequently

```text
C(A)=C(H)+transpose(C(H)).
```

There are no paths of length two in `Q`, so in the vertex order `1,...,8`
this is

```text
[2 0 1 0 0 0 0 0]
[0 2 0 1 0 0 0 0]
[1 0 2 1 0 0 0 0]
[0 1 1 2 1 0 0 0]
[0 0 0 1 2 1 0 0]
[0 0 0 0 1 2 1 0]
[0 0 0 0 0 1 2 1]
[0 0 0 0 0 0 1 2].
```

Conjugating by the diagonal sign matrix of the bipartition changes every
off-diagonal `1` to `-1`.  The result is the standard root Cartan matrix of
type `E8`.  Its determinant can also be checked without classification: at
the central vertex `4`, the three arms have lengths `1,2,4`; their type-`A`
Cartan determinants are `2,3,5`, and the endpoint entries of their inverses
are respectively `1/2,2/3,4/5`.  The Schur complement therefore gives

```text
det = (2*3*5) * (2 - 1/2 - 2/3 - 4/5) = 1.
```

Hence

```text
det C(B)=det transpose(C(A))=det C(A)=1.
```

## Precluster but not cluster tilting

Because `A` is symmetric, `M=A` is both projective and injective and is a
generator-cogenerator.  The algebra `B=A^op` is self-injective, so

```text
idim B=0,   domdim B=infinity.
```

In particular `idim B <= 2 <= domdim B`, and the definition used by
Marczinzik--Owens makes `M` a precluster tilting module (indeed, it works for
every `n>=2`).

On the other hand, for every `A`-module `X`,

```text
Ext_A^1(M,X)=0=Ext_A^1(X,M),
```

since `M` is projective-injective.  If `M` were 2-cluster tilting, either
Ext-orthogonal characterization would therefore force

```text
add(M)=mod(A).
```

This is false because the connected nonsemisimple algebra `A` has a
nonprojective simple module.  Thus `M` is not 2-cluster tilting.  Equivalently,
`B` is nonsemisimple self-injective and hence has infinite global dimension.

## Python QPA reproduction

The construction and its decisive algebra invariants were reproduced with the
source-faithful Python QPA binding over `Q`, `GF(2)`, and `GF(5)`. QPA returns
`dim A=30`, the displayed Cartan matrix, self-injectivity, Gorenstein dimension
zero, dominant dimension infinity, and the identity matching between the eight
indecomposable projectives and injectives. The exact program, command,
conventions, and output manifest are recorded in
[`e8-trivial-extension-precluster-qpa.md`](../../../results/cartan-determinant-counterexample/e8-trivial-extension-precluster-qpa.md).

This finite computation is a reproduction rather than the source of the
arbitrary-field claim. The precluster and non-cluster conclusions follow from
the formal regular-module argument above; QPA does not need to enumerate the
whole module category.

## Scope boundary

This refutes the question exactly as stated in Marczinzik--Owens.  It does not
settle a strengthened question requiring `B` to be non-self-injective or
requiring `M` to have a nonprojective indecomposable summand.  No such
restriction appears in the published formulation.

## Sources

- René Marczinzik and Daniel Owens, *Cluster tilting modules for local
  algebras*, arXiv:2505.12915v1, `localCT.tex`, lines 356--364 (definition and
  question); published in *Journal of Computational Algebra* 18 (2026),
  article 100046.

## Canonical implications

- Cartan determinant one does not characterize cluster tilting among all
  precluster tilting modules.
- The original Cartan determinant conjecture remains open and is unaffected.
