# A three-layer reduction of AUS-036

Date: 2026-09-11T23:16:11+09:00
Agent: /root

Evidence: proved/agent. The reduction below preserves the complete
AUS-036 instance over each field. It is an equivalent-strength
reduction, not a finiteness proof or a counterexample.

Follow-up: the [symmetric refinement](2026-09-12-012813-symmetric-three-simple-reduction-preserves-relative-families.md)
uses this same three-layer embedding and reduces further to
three-simple symmetric algebras of Loewy length four. It also
sharpens the fixed-algebra finite-count boundary to dimension 30.
The constructions and bounds proved below remain valid.

A further [four-object refinement](2026-09-12-083529-three-layer-reduction-with-all-but-one-projective-and-injective.md)
adjoins two ordinary projectives and two ordinary injectives
to the image, preserves both relative families up to these
four additions, and fixes all simple approximations. The
restriction still retains the full AUS-036 question.

Let A be a nonzero finite-dimensional algebra over a field k,
put d=dim_k A, and use finite right modules. No splitting or
global-dimension assumption is made on A.

## A finite matrix algebra with three simple modules

Inside S=M₃(A), define the unital subalgebra

```
Γ(A) = [ k·1_A     A       A   ]
       [   0     k·1_A     A   ]
       [   0       0     k·1_A ]
```

Multiplication is ordinary matrix multiplication, using the
multiplication of A for the off-diagonal entries. Denote the
three diagonal matrix idempotents by e₀,e₁,e₂, and write
u₀₁=1_A E₀₁ and u₁₂=1_A E₁₂.

The strictly upper triangular matrices form rad Γ. Their square
is the copy of A in position (0,2), since A·A=A, and their
cube is zero. In particular

```
dim_k Γ = 3+3d,       Γ/rad Γ = k³,       (rad Γ)³=0.
```

The algebra is connected. Its quiver has d arrows from 0 to 1
and d arrows from 1 to 2; multiplication A⊗_k A→A gives
the relations between paths of length two.

Its global dimension is at most two. For the simple at vertex 2
this is immediate because it is projective. The radical of e₁Γ
is a sum of d copies of that simple, so the simple at vertex 1
has projective dimension at most one. There is an exact sequence

```
0 → (e₂Γ)^(d²−d) → (e₁Γ)^d → rad(e₀Γ) → 0.
```

At vertex 1 the last map is an isomorphism; at vertex 2 it is
the surjective multiplication map A⊗_k A→A. This proves the
displayed sequence and gives projective dimension at most two
for the remaining simple. Thus gl.dim Γ≤2, on either side.

## The original module category is a wide subcategory

The Morita equivalence mod A→mod S sends M to the row module
M³. Compose it with restriction along Γ⊆S, obtaining

```
E:mod A → mod Γ,       E(M)=M³.
```

Its three vertex spaces are copies of M. The elements u₀₁ and
u₁₂ act as identity maps between them, and a E₀₁ and a E₁₂
act by right multiplication by a.

**Lemma.** E is exact and fully faithful. Its essential image
W consists precisely of the Γ-modules N for which the two maps

```
N e₀ ──u₀₁──→ N e₁ ──u₁₂──→ N e₂
```

are isomorphisms. This image is wide: it is closed under kernels,
cokernels and extensions in mod Γ.

**Proof.** Exactness is vertexwise. A Γ-morphism between two
image objects has equal components at all three vertices because
it commutes with u₀₁ and u₁₂. Commuting with the other entries
then says precisely that this common component is A-linear.
This proves full faithfulness.

Conversely, use the two displayed isomorphisms to identify the
vertex spaces of N with one vector space M. The relations

```
(aE₀₁)(1E₁₂) = (1E₀₁)(aE₁₂),
(aE₀₁)(bE₁₂) = (abE₀₁)(1E₁₂)
```

make the two actions of a agree and give an associative unital
right A-action on M. Thus N≅E(M).

For a morphism between two objects with the isomorphism property,
its vertexwise kernel and cokernel have the same property. The
middle term of a short exact sequence with such endpoints also
has the property, by the short five lemma applied to each of
the two arrow maps. This proves that W is wide. ∎

In particular every Γ-extension between E(X) and E(Y) comes
from an A-extension, and

```
Ext¹_A(X,Y) ≅ Ext¹_Γ(E(X),E(Y)).
```

This is the first-extension comparison needed for AUS-036.

## Both adjoints stay finite

Restriction mod S→mod Γ has the adjoints

```
N ↦ N⊗_Γ S,       N ↦ Hom_Γ(S,N).
```

They take finite modules to finite modules because S itself is
finite-dimensional. Composing with the inverse Morita equivalence
gives a left adjoint L and a right adjoint R to E. Explicitly,

```
L(N)=(N⊗_Γ S)e₀,       R(N)=Hom_Γ(S,N)e₀,
```

where e₀Se₀=A. The right S-action on Hom_Γ(S,N) is
(f·s)(t)=f(st).

Let C⊆mod A be full and additive. If C is covariantly finite,
a left C-approximation L(N)→C_N has an adjoint
N→E(C_N) which is a left E(C)-approximation. If C is
contravariantly finite, a right C-approximation C^N→R(N)
similarly gives a right E(C)-approximation E(C^N)→N.
Conversely, approximations of E(M) by E(C), together with full
faithfulness, give the corresponding approximations of M by C.
Hence both approximation properties are individually preserved
and reflected.

The wide-image lemma likewise implies that extension closure
is preserved and reflected. Full faithfulness preserves
indecomposability and direct-summand decompositions.

**Theorem.** If C⊆mod A satisfies all AUS-036 hypotheses,
then E(C)⊆mod Γ(A) does too, and

```
P(E(C))=E(P(C)),       I(E(C))=E(I(C)),
```

up to isomorphism. Thus the two indecomposable relative counts
are preserved exactly, including whether either is infinite.
Over every fixed field, AUS-036 is equivalent to its restriction
to connected elementary algebras with three simple modules,
radical cube zero and global dimension at most two. ∎

Unlike the earlier Hom-image construction, this functor has a
wide essential image on the whole source module category and
both adjoints on finite modules. Those facts establish the
required preservation here.

## A self-injective version with six simple modules

Apply the [two-fold trivial-extension reduction](2026-09-11-225853-relative-finiteness-reduces-to-self-injective-algebras.md)
to Γ=Γ(A). Set B=T₂(Γ), let F be first-block inflation, and
put C̃=add(FE(C)∪proj B). Then

```
dim_k B = 12d+12,       B/rad B = k⁶,
P(C̃)=add(FE(P(C))∪proj B),
I(C̃)=add(FE(I(C))∪proj B).
```

The algebra B is Frobenius with a Nakayama automorphism whose
square is the identity. Each relative count increases by exactly
six, and C̃ is extension-closed and functorially finite. B is
connected: each Γ block is connected, and DΓ connects the blocks.

Moreover (rad B)⁴=0. To check this explicitly, set J=rad Γ.
The diagonal part of rad B is J in both blocks, and the
off-diagonal parts are DΓ. A nonzero product containing an
off-diagonal term contains exactly one such term. The
off-diagonal part of (rad B)^m is therefore spanned by

```
J^p (DΓ) J^q,       p+q=m−1.
```

For a∈J^p, b∈J^q and f∈DΓ, evaluation of afb at x∈Γ
is f(bxa). This is zero when p+q≥3 because J³=0. The
diagonal part vanishes already in degree three. Hence the
fourth radical power is zero. The third is nonzero: J²≠0,
and J²(DΓ)≠0 by the evaluation pairing.

Consequently the full question also reduces, over each field,
to connected elementary self-injective algebras with six simple
modules, radical fourth power zero, and subcategories containing
all ordinary projectives.

## The adjacent smaller self-injective class is finite

For comparison there is a direct positive result one radical
power below this reduction. Let B be elementary self-injective
with s simple modules and (rad B)³=0. Then any finite rigid
B-module has at most 3s pairwise nonisomorphic indecomposable
summands. In particular each relative family of any
extension-closed subcategory has at most 3s indecomposables;
functorial finiteness is unnecessary in this class.

Indeed, every nonprojective indecomposable B-module X is
annihilated by (rad B)². If this failed, some morphism
pB→X from an indecomposable projective would be nonzero on
p(rad B)². This latter submodule lies in the simple essential
socle of the indecomposable projective-injective pB. The map
would therefore be monic, then split since pB is injective,
contradicting the choice of X. Now apply the two-layer rigidity
bound of Claim 27 to all nonprojective summands, giving at most
2s, and add at most s ordinary projective summands. An infinite
relative family would have a finite subset exceeding this bound.

There is no analogous bound depending only on B for the next
class. Claim 28's fixed 15-dimensional Beilinson algebra A₀
has rigid functorially finite subcategories C_r with exactly r
indecomposables, for every positive r. For the fixed algebra
B₀=T₂(A₀), of dimension 60 with six simples and radical
fourth power zero, the categories

```
add(F(C_r)∪proj B₀)
```

are rigid, extension-closed and functorially finite, with r+6
relative projectives and r+6 relative injectives. Each category
is finite. These examples refute a uniform bound, not AUS-036.

## Source comparison

The triangular algebra is standard. Amnon Neeman, Andrew Ranicki
and Aidan Schofield, *Representations of algebras as universal
localizations*, Math. Proc. Cambridge Philos. Soc. 136 (2004),
105–117, [arXiv:math/0205034v2](https://arxiv.org/abs/math/0205034v2),
defines the lower triangular version with scalar diagonal and
entries in a k-algebra S below the diagonal. See the local TeX
`references/items/arxiv/math-0205034v2/source/arxiv-source.tex`,
lines 861–881, Definition `DAi.6`. Reversing the vertex order
gives the algebra used here. Lines 1023–1062, Theorem `TAi.11`,
identify the full matrix algebra as its universal localization
for n≥3. The explicit module and adjunction proofs above
verify the AUS-036 transport directly.

Higher extensions need not be preserved: the source's dual-number
example at lines 1064–1084 has nonzero Tor₂ for this localization.
No higher-Ext preservation is used in the reduction.

## Canonical implications

The general field-wise target can be attacked among three-simple
radical-cube-zero algebras of global dimension at most two, or
among six-simple self-injective algebras with radical fourth
power zero. Both are full-strength reductions. The latter class
already admits arbitrarily large finite relative counts for one
fixed algebra. The adjacent self-injective radical-cube-zero
class has the 3s bound above. The existence or impossibility of
an infinite relative family in the reduced class remains open.
No computation or data output was produced.
