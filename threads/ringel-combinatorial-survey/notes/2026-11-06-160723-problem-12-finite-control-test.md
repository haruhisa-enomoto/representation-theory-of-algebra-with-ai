# A finite control test for a reflected winding functor

Date: 2026-11-06T16:07:23+09:00
Agent: Codex

Status: proved/agent. Constructing-agent proof, not independently audited
or owner-checked. This reduces a particular global control construction
to a finite Hom-space calculation. It does not prove that the test
always passes and does not resolve Problem 12 for arbitrary tame algebras.

## 1. One pair detects every nonzero ideal on L

Let K be the Kronecker algebra with arrows from vertex 1 to vertex 2,
and let L be its exact subcategory without simple direct summands.
Write P₁ for its projective of dimension (1,2), and I₁ for its injective
of dimension (2,1). Both belong to L. In the notation X=(V,W;α,β),
the joint-kernel and joint-image conditions defining L are

```text
ker α∩ker β=0,       im α+im β=W.
```

**Detection lemma.** Every nonzero ideal J of the additive category L
has J(P₁,I₁)≠0.

Indeed, take a nonzero f:X→Y in J. Its V-component f_V is nonzero,
because f_V=0 would force f_W to vanish on both arrow images in X.
Choose x∈V_X with f_V(x)≠0. Joint injectivity in Y implies that at
least one of α_Y f_V(x), β_Y f_V(x) is nonzero. Choose a linear form
φ on W_Y detecting such a vector. The element x determines a map
a:P₁→X, and φ determines a map b:Y→I₁. The two coordinates of
bfa∈Hom_K(P₁,I₁) are precisely

```text
φ(α_Y f_V(x)),       φ(β_Y f_V(x)).
```

Thus bfa is nonzero and belongs to J.

Consequently, for any faithful additive F:L→mod A and any additive
class C of A-modules,

```text
F Hom_L(X,Y) ∩ [C](FX,FY)=0 for every X,Y
```

is equivalent to the same assertion just for X=P₁,Y=I₁. Apply the
lemma to the inverse image under F of the factorization ideal [C].
This criterion concerns directness of the control decomposition;
it does not by itself assert that all extra morphisms factor through C.

## 2. The reflected winding construction

Let B=kQ/J be a finite-dimensional string algebra over an algebraically
closed field k. Let w:S→Q be a primitive cyclic winding of length
ℓ≥2, with no directed path mapping into J, as in
[the winding-control theorem](2026-11-06-143921-problem-12-band-control.md).
Choose a sink q of S and order its two incoming arrows.

For X=(V,W;α,β)∈L, set

```text
Q_X = (W⊕W)/{(vβ,−vα):v∈V},
```

and let j₀,j₁:W→Q_X be the coordinate maps. Put W at every vertex
of S except q, put Q_X at q, put j₀,j₁ on its ordered incoming
arrows, and put identities on all other arrows. Push down along w;
call the resulting B-module T(X).

Joint injectivity makes V→W⊕W a monomorphism, so Q_X and T are
exact functors on L. The other arrow relations hold by the winding
hypothesis. A diagonal morphism between two such representations is
specified by maps f_W,f_Q commuting with j₀,j₁. The map f_W⊕f_W
then preserves the displayed kernel, giving a unique f_V commuting
with α,β. Thus diagonal morphisms are exactly T Hom_L(X,Y).
The functor is faithful since f_W=0 forces f_V=0 on L.

For α=I,β=J_n(λ), the quotient identifies j₁ with j₀J_n(λ).
Thus T contains every band module of w for λ≠0, at every size n.
Let

```text
N=T(I₁)=w_*(the interval S\{q}).
```

This is the indecomposable string module of dimension ℓ−1 obtained
by removing q. The usual Kronecker indecomposables show that N is the
only indecomposable T-image of that dimension, and N can be a summand
of T(Y) only from an I₁ summand of Y. Here are the explicit coefficient
shapes establishing the assertion. Reflection sends P_n to P_{n+1}
and I_n to I_{n−1}. After push-down their coefficient paths unwrap
the cycle and have respectively ℓ(n+1)+1 and ℓn−1 vertices. At
regular parameters 0 and ∞ the coefficient path has ℓn vertices;
at the other parameters it is the primitive band of size n. These
are indecomposable strings or bands by the string-algebra classification.
Only n=1 in the preinjective case has dimension ℓ−1.

## 3. A finite candidate control class

Let C₀ be the direct sum of one representative of each push-down
of a nonempty interval of S with fewer than ℓ vertices, excluding
every representative isomorphic to N. Choose a minimal left almost
split map

```text
u:N→E.
```

For an injective N use N→N/soc N; E=0 is permitted when N is
simple injective. Set C=add(C₀⊕E).

**Finite control theorem.** T is controlled by C if and only if

```text
T Hom_K(P₁,I₁) ∩ [C](T(P₁),N) = 0.                 (1)
```

In particular, (1) is a finite linear-algebra test: the first space
has dimension two, and the second is spanned by all composites of
basis maps T(P₁)→C_i→N through the finitely many control summands.

The remaining proof establishes that every non-diagonal morphism
already factors through C, independently of (1).

## 4. The exceptional full-length overlap

We need one refinement of the overlap argument. A graph component of
a map T(X)→N whose image meets every position of N must be diagonal.

To prove this, its source projection has ℓ−1 vertices and therefore
is S\{r} for some vertex r. Its range projection is S\{q}. The
two labeled, oriented paths are isomorphic. If the isomorphism
preserves cyclic order, extend it to a rotation of the cycle. All
edges except the two at r match. Comparing multisets of signed arrow
labels forces the two omitted signed labels to equal those at q.
Since q is a sink, one label is positive and one negative. Thus r
is a source or sink. If r is a sink, the signs fix their order too,
so the rotation matches the whole cycle. Primitivity forces the
diagonal rotation. In the remaining case r is a source.

A reversal cannot give another case when ℓ≥3. The corresponding
reflection exchanges r and q. If they are distinct and nonadjacent,
the matching at q, reflected back, supplies the missing matching at r;
this would be a forbidden automorphism. If they are adjacent, their
common edge is fixed by the reflection, while the opposite fixed edge
or fixed vertex lies in the matched path. A fixed edge would have to
reverse its arrow; at a fixed vertex the two matched incident arrows
would have the same label and direction, violating local injectivity.
When r=q, the other fixed edge or vertex gives the same contradiction.
For ℓ=2, the only non-diagonal choice deletes the other vertex, which
is a source.

It remains to rule out a nonzero map when r is a source. Its two
outgoing boundary arrows enter the source interval S\{r}. All
target arrow maps on N are identities. Each boundary equation forces
the neighboring map block to vanish, except possibly at q, where it
forces that block to annihilate one of j₀,j₁. Along the interval,
identity arrows propagate vanishing on every component remaining
after q is removed. The block at q annihilates both j₀ and j₁,
using the two interior equations, or one interior and one boundary
equation if q is an endpoint. Joint surjectivity of j₀,j₁ makes this
last block zero as well. The component map is zero, as required.

Consequently every non-diagonal graph component of a map T(X)→N
has image supported on a proper subset of the positions of N.
That image is a sum of shorter interval strings. This statement is
about an individual graph component with injective coordinate
projections, not an assertion that arbitrary submodules of a string
module are sums of strings.

## 5. Factoring all extra maps

The fiber-product block decomposition from the winding-control note
applies to the present arrow maps j₀,j₁ as well. Its diagonal
component gives T Hom_L(X,Y); every other component is a path with
fewer than ℓ vertices and injective projections to S. The image of
one component, regarded as a representation of that finite path,
decomposes into interval representations. Pushing down gives a
factorization through intervals of length at most ℓ−1.

Every interval not isomorphic to N lies in C₀. Consider the remaining
factorizations through copies of N. First split Y into its I₁
summands and its other indecomposable summands. The same source
projection on T(Y) preserves the block decomposition. The component
maps to the N summands factor through shorter intervals by section 4.
The complementary T-image has no N summand. Every map from N to that
complement is therefore a non-section and factors through u:N→E.
This proves that all non-diagonal maps factor through C.

Write O(X,Y) for the vector space of non-diagonal maps. We have proved

```text
Hom_B(TX,TY) = T Hom_L(X,Y) ⊕ O(X,Y),
O(X,Y) ⊂ [C](TX,TY).
```

If (1) holds, the detection lemma makes [C] disjoint from the source
Hom spaces for every pair. Decomposing an arbitrary element of [C]
in the displayed sum now shows [C]=O. This is precisely control.
The necessity of (1) is immediate.

## 6. Inflation and syzygy transport

Suppose A is selfinjective and B is a quotient string algebra, with
soc A in the kernel of A→B. Inflate T and its control modules to A.
All their Hom spaces and factorizations through these control modules
are unchanged. Thus a passed test (1) gives the same control over A.

Every T(X) is projective-free: its action annihilates soc A, whereas
every nonzero indecomposable projective A-module has nonzero product
with soc A. A map from a projective-free module to an indecomposable
projective has image in its radical. Otherwise it is surjective by
Nakayama and splits, giving a projective summand in the domain.
Hence every projective factorization between T-images induces zero
on tops.

The top of T(X) is the direct sum of a W-space at each peak of S.
Thus a map zero on tops has zero diagonal W-block at every peak.
Its diagonal component is a source morphism, which has the same
W-map at every non-q position; that W-map is zero, and joint
surjectivity forces its Q-map to be zero. Every projective
factorization therefore lies in O=[C]. We may add all projectives
to the control class without changing the ideal on the image.

Finally, putting a generator W at each peak gives natural minimal
projective covers P⊗W→T(X). They are surjective because every
non-peak position is generated along the winding and j₀,j₁ are
jointly surjective. The top calculation proves minimality. The
projective-valued functor is exact, so
[the syzygy transport lemma](2026-11-06-121703-problem-12-syzygy-transport.md)
applies. Its kernel is a controlled exact embedding on L containing
all Ω_A M_n(λ). As before, identifying a particular family as an
actual whole homogeneous A-tube is a separate hypothesis when using
this to answer Problem 12 for that tube.

## Canonical implications

The directness condition for any proposed control class on L can be
checked at P₁,I₁ alone. For the reflected winding functor above,
the specified finite class already accounts for all extra maps, so
that single check is also sufficient for control. Over a selfinjective
algebra with a socle-killing string quotient, a passed check supplies
controlled syzygy realizations. Whether the check always passes, and
how to cover tame tubes outside these winding constructions, remain
unresolved.
