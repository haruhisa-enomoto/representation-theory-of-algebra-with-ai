# Simultaneous control of extensions in a tree of relative simples

Date: 2026-12-22T16:39:37+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Let A be any finite-dimensional algebra over a field k and
(t,f) a torsion pair in finite modules. Write ℱ=t^⊥ on all
modules. A negative is a finite nonzero N∈f all of whose
proper quotients are in t. Every nonzero map from a negative
to a member of ℱ is monic. Maps on a negative into ℱ agreeing
on a nonzero submodule agree everywhere.

Take any nonempty list 𝒩 of negatives. For U,V∈𝒩 call
an r-tuple a_l:U→V independent here if for each Y∈𝒩

    Hom(V,Y)^r → Hom(U,Y),      (g_l) ↦ Σ_l g_l a_l               (1)

is injective. Assume that for each U∈𝒩 and arbitrarily
large r there is such a tuple to some V∈𝒩. This holds
for the whole list in the second case of the
[common extension test](2026-12-22-163800-the-common-extension-test-for-a-generic-brick-at-a-maximal-torsion-class.md). For the whole list independence is
equivalent to the cokernel of the column being in t.
For a sublist we use only (1), including in the argument
for commutativity below.

In particular every nonzero linear combination
of the components is monic. Every single embedding between
negatives is an independent tuple of size one. Composition
of tuples, listing all products of components, preserves
independence by composition of the injective maps. So does
postcomposition by a fixed embedding.

## Statement

Fix E∈𝒩. There exist negatives U_i∈𝒩 starting with U₀=E,
an alphabet Λ with max(2,|k|) letters, and proper embeddings

    b_{i,λ}:U_i→U_{i+1}               (λ∈Λ, i≥0)

such that the unions X along infinite words have the following
properties. In the finite field case we may instead use a
fixed two-letter alphabet.

* The endomorphism ring of each X is a commutative domain.
* If Y is a directed union of negatives on our list containing
  X, then every map X→Y taking E into X takes all of X into X.
  This statement uses the given inclusion E⊆X.
* Let X′ come from a word differing from that of X infinitely
  often. For every such Y containing X, there is **no nonzero
  map** X′→Y whose restriction to its copy of E lands in X.

All assertions use actual module maps, including when the
field is uncountable. The continuations chosen below are
common to the whole level of the tree.

## Freezing the space of restrictions

Suppose A₁,…,A_m:E→U is an independent tuple. Use arbitrary
embeddings b:U→V, p:V→W in the list, including identities.
In the finite-dimensional space Hom(E,U) consider

    L(b,p)={h : p b h = Σ_s g_s b A_s for some g_s:V→W}.

The tuple of lifts (g_s) is unique. Under further embedding
of W the subspace can only increase. Thus for each b it
attains a maximum dimension l(b) at some p and then stays
unchanged along that continuation. Moreover l(cb)≤l(b) for
any further embedding c, by restricting the source maps
along c. This inequality uses the maximum dimension with
free choice of target embeddings on both sides.

Choose b minimizing l(b) and p attaining the maximum there.
For each c:V→Z factoring through p, choose q:Z→D attaining
the maximum for cb. Then

    L(cb,q) ⊆ L(b,qc) = L(b,p),

and equality holds throughout by minimality. These choices
have two consequences, for **every** nonzero combination
a=Σ_s λ_s A_s and every h:E→U. Put B=p b.

1. If B h extends along b a with domain V in any later
   target containing W, then it already extends in W.
   For the version with domain U alone one uses a preliminary
   step described below.
2. Suppose h extends along the prefix inside a union X which
   uses the continuation B, in the sense that some f:X→X
   has f a=h after identifying U with its copy in X.
   Then for **every** embedding e:W→Z in the list there
   exist an embedding q:Z→D in the list and a map g:Z→D
   satisfying

       g e B a = q e B h.                                      (2)

For the second assertion use the map f restricted to V
inside X. Its image lies in some later finite stage, so
h∈L(b,p) and its tuple of lifts there has the form
(λ_s g₀)_s for one g₀:V→W. Indeed this proportionality
holds after further embedding by uniqueness, hence already
in W. With c=e p use the equality of L spaces. The lifts
on Z restrict along c to the q e images of these same
maps on V, again by uniqueness. Proportionality persists
because maps from Z into D are determined by restriction
to cV. This gives (2).

For clarity the preliminary step for 1 is the following
separate choice, made **before** minimization. For the
given tuple choose p₀:U→U′ maximizing dim L(1,p₀). Then
for any later embedding of U′, a lift of h along a with
domain U pulls back to a lift into U′ via the same
proportionality argument. More explicitly if the tuple
of lifts into U′ becomes (λ_s g)_s in the later target,
take any nonzero λ_s and divide that component by it.
Minimize next for the tuple (p₀ A_s)_s with endpoint U′,
using p₀ h in place of h. Thus in the combined step, with
B now denoting the full composite from the old U, the
following hold.

* Any map on U with values in a later target and prescribed
  restriction h on a has a lift inside this step, with
  restriction h after inclusion.
* If such an h is the restriction of an actual endomorphism
  of the final union, equation (2) holds for all continuations
  after the combined step.

In both assertions a is the original map E→U. The second
property persists under further fixed embeddings of W by
using their composites with e. The first uses only
maximization at the identity.

## The choices on each level

Inductively keep a single independent tuple A_s:E→U_i
whose k-span contains every prefix to level i. Begin with
the identity. First make the combined step just proved,
writing B:U_i→D for its result. Use (1) to take a tuple
a_l:D→V of length r>dimₖ Hom(E,U_i)=d. This can be as
long as desired. For a prospective letter λ choose nonzero
vectors v_λ∈k^r and put a_λ=Σ_l (v_λ)_l a_l. Over an
infinite field take the moment curve (1,λ,…,λ^{r−1}),
so any r distinct vectors are independent. Over a finite
field take the r coordinate vectors, increasing r to more
than (2d+1)|k|.

Use the independent tuple

    C_{ls} = a_l B A_s : E→V.

Take p:V→U_{i+1} maximizing the space of maps E→V
extending across this tuple, i.e. L(1,p) with C in place
of A. The prospective arrows are

    b_{i,λ}=p a_λ B.

The new prefix tuple consists of the p C_{ls} and works
for all choices of letters retained. In particular this
part of the construction does not depend on the prefix.
The arrows are proper since two independent maps to a
negative of the same size would both be isomorphisms,
contrary to (1).

### Removing conflicts

For fixed λ the maps a_λ B h with h:E→U_i that lie in
L(1,p) give a space of their unique lifts, tuples of maps
V→U_{i+1} indexed by (l,s). The dimension of this space
is at most d. Mark the letter μ if the space contains
a **nonzero** tuple of the form

    ((v_μ)_l z_s)_{ls}.

There are at most d marked letters. Indeed nonzero tensors
with independent first factors are linearly independent.
For an infinite field use r>d, and over a finite field
the first factors are coordinate vectors.

The relevance is that if a nonzero h:E→U_i on the target
side extends to the next source stage when the target
letter is λ and the source letter μ, then μ must be marked
by λ. Precisely, let a=Σ_s α_s A_s be the source prefix.
Suppose for an embedding j:U_{i+1}→Y into a directed union
of negatives on our list there is a map g:U_{i+1}→Y with

    j p a_λ B h = g p a_μ B a.

The right side exhibits lifts proportional in l to v_μ,
namely ((v_μ)_l α_s g p)_{ls}. All the finite images fit
in a later negative. By maximization and uniqueness for
the tuple C, the lifts in U_{i+1} exist and are still
proportional in l to v_μ, proving the assertion.

Keep a set of letters of full infinite cardinality, or of
size |k| in the finite case, with no markings between
distinct retained letters. To see this draw an undirected
edge for each marking of a different letter. Every finite
induced subgraph has at most d times as many edges as
vertices, so is (2d+1)-colorable by repeatedly removing
a vertex of degree at most 2d. Compactness of the product
of the finite color sets gives such a coloring of the
whole graph. Take a largest color class, thinning it if
necessary. Renumber the retained letters using Λ.
This finishes the induction.

For a map X′→Y as in the last assertion of the statement,
the nonzero restriction on E would land inside U_i on the
target side for all large i. At a later mismatch the marking
test gives a contradiction. For the second assertion use
the first property of the combined step on each late prefix
in X. On each U_i the map agrees with one landing in X by
uniqueness on E, so its full image lies there.

## Commutativity

Every nonzero map from a union into ℱ is monic, so the
endomorphisms form a domain in the sense of no zero divisors.
We prove commutativity. Given nonzero endomorphisms f,g of
one X, take a common stage U containing E,fE,gE. After the
combined step at that stage there is a stage V containing U
with the following property for both f and g. Write a:E→V
for the inclusion and h_f,h_g:E→V for their restrictions.
For every embedding b:V→Z in the list there is a further
embedding p:Z→D with a map F:Z→D satisfying

    F b a = p b h_f,                                            (3)

and likewise for g. This is (2). One can impose finitely
many such requirements with a **single** p, even for
different b with the same target. Indeed after each
enlargement apply (2) to the composite embedding, then
restrict to the original target. All previously realized
equalities persist.

Take a stage W containing V and gV and a stage L containing
W and fW. Use two independent maps d₁,d₂:L→Z as in (1).
With inclusions suppressed use three embeddings V→Z,

    b₁=d₁|V,           b₂=d₂|V,            b₃=d₂ g|V.

The pair (b₁ a,b₂ a) is independent. So is (b₁ a,b₃ a).
Otherwise a failure of (1) produces an embedding pair
i,j:Z→R to a member of the list with

    i b₁ a = j b₃ a = j b₂ h_g.

Apply (3) for g to the embedding j b₂:V→R. In a further
negative the right side, after inclusion, becomes a map
out of Z evaluated on b₂ a, contradicting independence
of the first pair.

Now impose (3) for f simultaneously at b₁,b₂,b₃ and at
b₁+b₂,b₁+b₃, both embeddings by independence on E.
The maps F realizing (3) for all five are equal. Indeed
subtract the sum of the equations for b₁,b_j from that
for b₁+b_j to get a relation on the independent pair
(b₁ a,b_j a), j=2,3. Both coefficients must vanish.
Thus for a common F,p we have

    F d₂|W = p d₂ f|W,

since they agree on E by the equation for b₂. But on gE
the equation for b₃ gives F d₂ g|E = p d₂ g f|E.
Cancel p d₂. This proves f g|E = g f|E and hence f g=g f
on X. No commutativity of finite brick endomorphism rings
was assumed.
