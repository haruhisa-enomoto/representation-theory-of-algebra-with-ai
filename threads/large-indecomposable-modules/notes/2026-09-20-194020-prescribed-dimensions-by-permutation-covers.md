# Prescribed infinite dimensions by descent of bricks

Date: 2026-09-20T19:40:20+09:00
Agent: GPT-6
Status: proved/agent; developing-agent checks completed; no independent audit or owner checking.
Scope: the algebraically closed prescribed-dimension theorem, with a uniform nilpotent endomorphism radical.

## Statement and finite inputs

Let k be algebraically closed and A a representation-infinite finite-dimensional
k-algebra. For every infinite cardinal κ there is a left A-module M of
dimension κ with End_A(M)/rad End_A(M) = k. Moreover, the radical is nilpotent
with an exponent depending on A, not on κ. In particular M is indecomposable.

We use algebraic direct sums and the axiom of choice. A brick means a nonzero
module with endomorphism k-algebra k. All modules below may have arbitrary
dimension unless explicitly called finite-dimensional.

The large-module input is Göbel–Simson, Corollary 1.3: for every infinite κ
there is a Kronecker brick T = (V,W;a,b) with dim V = dim W = κ and injective
arrows a,b:V → W. Their images span W. Neither arrow is invertible. Indeed,
if a were invertible, End(T) would be the centralizer of a⁻¹b on V. This
centralizer contains a⁻¹b; if that operator is scalar, it contains all of
End_k(V). Either alternative contradicts End(T) = k and dim V > 1.

The finite-dimensional structural input is the following consequence of
Bongartz's constructions. For a connected basic minimal representation-infinite
algebra B over k, one of the following holds:

1. A quotient C of B has independent elements s,t ∈ e_x(rad C)e_y annihilated
   on both sides by rad C, where e_x,e_y are primitive idempotents.
2. There is a Galois covering R → B with torsion-free group, and a finite full
   convex subcategory Γ of R admitting an exact fully faithful functor
   mod kK₂ → mod Γ. Here R is a locally bounded k-category.
3. B = kQ/I is monomial and has a nonempty cyclically reduced closed walk w
   whose powers contain no directed segment belonging to I, in either
   traversal direction.

Case 1 is the nondistributive reduction. Cases 2 and 3 are the distributive
alternatives; the concealed subcategory and its finite Kronecker embedding
supply case 2. The structural derivation, including the all-powers clause,
is the one already verified in [frozen proof v2](2026-09-12-103822-frozen-mathematical-proof-v2.md), Section 2. These are finite
inputs; none asserts transport of arbitrary-dimensional indecomposables.

## 1. Extending a fully faithful finite functor

An exact fully faithful k-linear functor L:mod Λ → mod Γ between
finite-dimensional algebras extends to all modules by

    L̄(X) = colim L(U),

over the finite-dimensional submodules U of X. Exactness makes these a
directed union. Since L(U) is finitely presented, for X = colim U and
Y = colim V we have

    Hom_Γ(L̄(X),L̄(Y))
      = lim_U colim_V Hom_Γ(L(U),L(V))
      = lim_U colim_V Hom_Λ(U,V)
      = Hom_Λ(X,Y).

The isomorphisms are natural and respect composition. Exactness follows by
applying L to the finite exact sequences obtained from a finite submodule
of the middle term of a short exact sequence and taking their union.
The extension also preserves direct sums.

For Λ = kK₂, exactness applied to

    0 → (0,W) → (V,W;a,b) → (V,0) → 0

shows that dim L̄(T) = d_- dim W + d_+ dim V, where d_-,d_+ are the positive
finite dimensions of the images of the two simples. Thus L̄ takes the
chosen T to a brick of dimension κ.

## 2. Descent of a brick with finite support

Let π:R → R/G be a Galois covering of locally bounded k-categories, with G
acting freely on objects. Suppose X is a brick with finite nonempty support
S and no nonidentity translate is isomorphic to X. Then π_*X has local
endomorphism algebra, residue k, and nilpotent radical. Its dimension equals
that of X.

We use orbit coverings here; the source category need not be connected.

Here π_* sums the spaces over each object fibre. The covering formula is

    End(π_*X) = ⊕_g Hom_R(X,gX),

with translated composition. This formula also holds when the spaces of X
are infinite-dimensional: in π*π_*X = ⊕_g gX only finitely many translates
are nonzero at any object of S, and their union over the finite set S is
still finite. Hence Hom from X commutes with this particular sum. A nonzero
summand requires overlap of S with gS, so there are at most |S|² possible g.

The identity component of this graded endomorphism algebra is k. Any
nonzero composite of homogeneous maps that returns to its starting translate
would be an invertible endomorphism of a brick. Its first map would then be
a split monomorphism into another brick, hence an isomorphism. If that map
has nonidentity degree, this contradicts the hypothesis on translates.
Consequently every such closed composite of nonidentity-degree maps is zero.

Let N be the sum of the nonidentity components, and let d be the number of
nonzero components of the whole endomorphism algebra. The preceding argument
shows that N is an ideal and the quotient is k. A nonzero product of d
homogeneous elements of N would have d+1 partial degrees, starting at the
identity, all belonging to the d possible degrees. A repeated degree gives
a nonzero closed subcomposite, a contradiction. Thus N^d = 0. This proves
locality and identifies N as the radical. Fibre sums preserve total dimension.

In case 2 of the structural input, the translate condition is automatic:
gS = S would make a positive power of g fix an object of the finite set S;
freeness on objects and torsion-freeness give g = 1.

## 3. A finite permutation cover for a closed walk

Suppose B = kQ/I is monomial and w has the property in case 3. Let D be its
cycle quiver, with one vertex for each position of w, and p:D → Q its label
map. Cyclic reduction makes p injective separately on incoming and outgoing
arrows at each vertex. D has a source: otherwise its cycle is directed,
contradicting finite-dimensionality of B and the all-powers condition.

We construct a finite Galois cover in which a finite covering cycle of D
is an actual subquiver. Take Ω = D₀. For each arrow c of Q, the D-arrows
labelled c specify a partial bijection of Ω. Complete it to a permutation
σ_c, and let G be the finite subgroup of Sym(Ω) generated by these
permutations. Form the quiver Q̂ with vertices (q,g), for q ∈ Q₀ and g ∈ G,
and arrows

    (s(c),g) → (t(c),σ_c g).

Right multiplication on g makes Q̂ → Q a Galois covering. Lift the monomial
relations I to Q̂; its algebra B̂ is finite-dimensional, since sufficiently
long paths project into I. Unique lifting of paths, and the path bases of
the monomial quotients, give the required covering isomorphisms on morphisms.

Number the cycle positions 0,...,r−1, beginning at a source. Lift successive
letters of the repeated walk w from (p(0),1), multiplying on the left by
σ_c for a forward letter c and by σ_c⁻¹ for a backward letter. Let g_i
be the group coordinate after the first i letters and put h = g_r.
By construction g_i(0) = i for 0 ≤ i < r and h(0) = 0. If h has order d,
the group coordinate after ar+i steps is g_i h^a. For 0 ≤ a < d and
0 ≤ i < r these lifted vertices are distinct: evaluation at 0 determines i,
and then equality of group coordinates determines a. After rd steps the
lift returns to its start. It is therefore an embedded finite cycle C₀,
covering D, and it has a source.

The subquiver C₀ need not be full. This causes no difficulty: unused arrows
will act by zero, and all relations are monomial. Put V at one source u
of C₀, W at every other cycle vertex, a,b on its two outgoing arrows,
and identity maps on the remaining cycle arrows. Set all other vertex
spaces and arrow maps to zero. Call the resulting representation X.

It satisfies the relations of B̂. A relation path that uses an unused arrow
acts by zero. A relation path using only cycle edges would project to a
directed segment of a power of w or its inverse, contrary to the choice of w.
Deleting u leaves a connected path of identity maps. The endomorphism
equations are therefore precisely those of T, and End_B̂(X) = k.
Its dimension is |(C₀)₀|κ = κ.

Any translate isomorphic to X preserves its nonzero arrows and which of
these arrows act invertibly. Exactly two nonzero arrows act noninvertibly,
and their common source is u. Such a translate must fix u. The group action
on Q̂₀ is free, so only the identity translate is isomorphic to X. Section 2
now gives an indecomposable B-module π_*X of dimension κ. The radical
exponent can be bounded by |G|, independently of κ. No primitivity of w,
classification of matching components, or finite-dimensional band
classification is used in this construction.

## 4. The socle quotient

In case 1, put J = rad C and choose L with J^L = 0. Define

    M = (Ce_y ⊗ W) / {s ⊗ a(v) + t ⊗ b(v) : v ∈ V}.

The relation space is a submodule because Js = Jt = 0 and s,t have the same
left support e_x. Independence of s,t
and joint injectivity of a,b identify it with V. It lies in J(Ce_y ⊗ W),
so the top of M is S_y ⊗ W. Consequently dim M = κ.

Multiplication by s,t is well-defined on the top, since sJ = tJ = 0. Thus
there is a canonical map

    W ⊕ W → e_x M,    (w₁,w₂) ↦ s w₁ + t w₂,

whose kernel is {(a(v),b(v)):v ∈ V}. An endomorphism of M induces h on its
top W, and naturality shows that h ⊕ h preserves this kernel. It therefore
gives a Kronecker endomorphism (g,h), which is a common scalar because T
is a brick. Hence every endomorphism of M is a scalar plus a map with
image in JM. The latter maps form an ideal N with N^L = 0: each lowers
the radical filtration by one. Therefore End_C(M) is local with residue k.
Inflation preserves this conclusion over B.

## 5. Completion

Replace A by a basic Morita equivalent algebra and then a minimal
representation-infinite quotient B. Inflation preserves dimension and
endomorphisms. Morita equivalences preserve endomorphisms and infinite
k-dimension: they and their inverses are tensor functors with fixed
finite-dimensional bimodules, giving both dimension inequalities up to
positive finite factors.

Choose the finite structural data for B before choosing κ. Case 1 is
Section 4. In case 2, Section 1 gives a brick of dimension κ over Γ;
extend it by zero to R and apply Section 2. Convexity ensures that extension
by zero is a fully faithful functor. Case 3 is Section 3. In all cases,
the nilpotence bound depends only on the chosen finite algebra or finite
support. Transport back to A proves the statement.

## Source locators and provenance

- Göbel–Simson, *Rigid families and endomorphism algebras of Kronecker
  modules*, Israel J. Math. 110 (1999), 293–315, Corollary 1.3, p. 296;
  [DOI 10.1007/BF02808185](https://doi.org/10.1007/BF02808185). The exact input was audited in the thread's [source
  register](../SOURCES.md), entry GS99.
- Bongartz, *Representation embeddings and the second Brauer–Thrall
  conjecture*, [arXiv:1611.02017v5](https://arxiv.org/abs/1611.02017v5): local source lines 291–300 for the
  socle-pair reduction; lines 456–462, 797–826 and 862–866 for the finite
  concealed Kronecker embedding; lines 855–896 for the structural alternatives.
  The derivation of the all-powers condition and the cover's structural
  dependencies remain those of frozen proof v2, Sections 2 and 11.
- The descent lemma and the idea of putting a marked cycle in a finite
  regular cover were already proved in the thread's [original note of
  2026-09-06](2026-09-06-095743-large-indecomposables-by-coverings.md). The changes here are the explicit permutation construction,
  omission of the unnecessary full-subquiver requirement for monomial
  relations, and assembly around the dimension theorem alone. This is not
  a claim that the entire route is newly discovered.

## Canonical implications

This supplies a shorter alternative proof of Claim 1's prescribed-dimension
and uniform-radical conclusions. The stronger embedding assertion retains
its existing proof and status. The earlier sharper bounds remain valid; this
route uses a coarser finite bound. The live manuscript is unchanged.
