# Finite submodules at a brickless torsion core

Date: 2026-12-31T21:02:06+09:00
Agent: Codex /root/magnitude (constructing agent)
Status: proved/agent. No independent audit or owner check.

Let A be finite-dimensional over any field k with finite left module
torsion pair (t,f), U=Gen t, V={}^⊥f, and C=t^⊥∩V. This note uses
only the original tests t and f.

Call a nonzero N∈f a negative label if every proper quotient
belongs to t. Say it occurs if it embeds in an object of C.
Assume C is nonzero and has no brick. In particular these hypotheses
are necessary for a two-element fiber by
[the wide-core obstruction](2026-12-31-184503-wide-cores-and-the-obstruction-at-two-lifts.md).

**Theorem.**

1. For any nonzero X∈C and finite submodule E⊆X, X/E∉U.
2. The occurring negative labels have maximal members under
   embeddings, and every occurring label embeds into a maximal one.
   Take one representative of each such maximal type to form Σ.
   For every embedding N→X with N∈Σ and X∈C, one has X/N∈C.
3. There is a nonzero X∈C with Hom(Σ,X)=0. Every Y∈C admits a
   quotient in C∩Σ^⊥ with kernel transfinitely filtered by Σ.
   If the fiber has size two, this quotient is nonzero for every
   nonzero Y. In that case no nonzero core object is transfinitely
   filtered by Σ.

These labels are maximal among those occurring. The proof does not
require them to be maximal among all negative labels.

## Modules whose nonzero maps are monic

Suppose Z is infinite-dimensional in t^⊥ and every nonzero map from
Z to an object of t^⊥ is monic. Then Z∈C by testing finite targets.
Such a module forces a brick in C. Indeed for any nonzero x∈Z one
has Z/Ax∈U by dividing the quotient by its U-radical. Thus Z is the
union of finite submodules M containing x with M/Ax∈t. Any map
from M into Z is determined by its value at x. There are at most
max(ℵ₀,|k|) finite pointed module types. The images of the indicated
pointed embeddings cover Z, bounding its dimension by the same
cardinal.

An increasing chain of modules with this property has a union with
the property. A nonzero map out is nonzero on a cofinal family of
stages, hence monic. One can therefore enlarge by proper embeddings
until reaching a maximal such module, since choosing proper extensions
through the successor cardinal of the bound is impossible. As usual
one can realize the embeddings by inclusions by relabeling complement
bases. Every nonzero endomorphism of the maximal module is invertible,
as required. This is the pointed size argument of
[maximal negative unions](../../brick-semibrick-bicompact/notes/2026-12-22-163709-infinite-bricks-as-maximal-directed-unions-of-finite-bricks.md),
here applied without assuming that Z is a union of finite labels.
In particular an infinite strictly ascending chain of negative
labels is impossible. Its union would have the displayed monicity
property by restriction to stages.

## A quotient retaining a prescribed element

Fix X∈C and 0≠x∈X. Choose K⊆X maximal subject to x∉K and
X/K∈t^⊥. Unions of chains work by finite presentation of the tests.
Put X'=X/K∈C and write x' for the image of x. Every nonzero submodule
B⊆X' with X'/B∈t^⊥ contains x'.

For a submodule H⊆X' write cl(H) for the preimage in X' of the
U-radical of X'/H. Thus X'/cl(H)∈t^⊥ and cl(H)/H∈U. Let
L=cl(Ax'). Every nonzero map L→Z with Z∈t^⊥ is monic.
Its kernel B satisfies X'/B∈t^⊥ by extension closure. If B is
nonzero it contains x', making the map zero since L/Ax'∈U. Thus L
is finite by the preceding argument. It is a negative label, by
dividing any proposed proper quotient outside t by its t-radical.
It occurs in X'.

Now suppose X/E∈U for some nonzero X∈C and finite E. Among all
nonzero core objects admitting a finite E with this property choose
a pair minimizing dimₖ E. It is positive as U∩C=0. Use any 0≠x∈E
in the construction. X'/L is a core object and the image of E in
it has dimension strictly smaller, with quotient still in U. Thus
X'/L=0. This would give a nonzero finite X'∈C, impossible. This
proves 1.

## Maximal occurring labels

Every nonzero X∈C has an occurring label inside, for example any
simple submodule. There are no infinite strictly ascending chains
of labels, so the required maximal members exist above each one.
They form a semibrick since any nonzero map into t^⊥ from a
negative label is monic.

Take N∈Σ embedded in X∈C and choose 0≠x∈N in the preceding quotient
construction. The image N' of N in X' is a copy of N. It is contained
in L since N/Ax∈t. Hence N'=L by maximality. If X/N has a nonzero
finite t-submodule, its preimage Y in X maps into L under X→X'
since Y/N∈t. This gives a retraction of N⊆Y, impossible because
Y∈t^⊥ and Y/N∈t is nonzero. Thus X/N∈t^⊥, and quotient closure
of V gives 2.

## Removing the maximal labels

Iterate 2 on successive quotients, taking unions of the kernels at
limit stages. The remaining quotient is always in C by quotient
closure of V and finite presentation of the incoming tests. This
process stops by the set of submodules, proving the quotient
assertion of 3.

Suppose C∩Σ^⊥=0. Then every member of C is transfinitely filtered by
Σ. The category of such filtered modules is wide and Grothendieck
with simple objects Σ by the
[transfinite filtration criterion](../../brick-semibrick-bicompact/notes/2026-12-22-010304-transfinite-filtrations-by-possibly-infinite-bricks.md).
Every finite subset is contained in a finite Σ-filtered submodule.
Indeed at a successor first lift generators of the finite factor.
The submodule they generate has finite intersection with the
preceding stage. Include this intersection and the remainders of
the given elements in a finite filtered submodule of that stage
by induction, then add the lifts. Limits use an earlier stage.

Fix nonzero X∈C. Since X^ℕ∈C, a uniform finite dimension bound
suffices for a finite Σ-filtered submodule containing any prescribed
single element of X. Otherwise form a tuple of elements requiring
unbounded dimensions. A finite filtered submodule of X^ℕ containing
it projects to finite filtered submodules of X by wideness, giving
a contradiction. Hence X is a sum of submodules of uniformly bounded
length in the wide category. The sums of their socle filtrations give
a finite filtration with semisimple factors, since quotients of
coproducts of simples are semisimple. This gives a nonzero map to
a member of Σ, impossible because Σ⊆f and X∈V.

Finally, if the fiber has size two, any nonzero Y∈C has a nonzero
map to the resulting fixed nonzero X∈C∩Σ^⊥ by Claim 2. This map
kills any Σ-filtered submodule of Y by transfinite induction,
proving the last assertions of 3.

## Canonical implications

In a two-element fiber the maximal occurring finite negative labels
can be removed from any core module while keeping a nonzero core
quotient. A finite submodule with quotient generated by t already
excludes such a fiber. General existence remains open.
