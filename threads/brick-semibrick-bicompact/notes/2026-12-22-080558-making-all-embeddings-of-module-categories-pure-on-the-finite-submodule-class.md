# Making all embeddings pure on the finite submodule class

Date: 2026-12-22T08:05:58+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Keep A, I=[u,s], N and the [least category 𝓜_I](2026-12-22-080217-the-least-definable-category-with-the-finite-submodules-of-an-infinite-brick.md).
Let L be the finite extension field acting on the infinite
semibrick of I and write

    𝒞 = {Y : every finite submodule embeds in a negative N∈N}.

This larger category is definable by the input map tests in the
least category theorem, without the common core condition. It
is closed under pure quotients, since finite submodules of such
a quotient lift. All its modules are in the large s-free class.

## The result for countable k

When k is countable the
[simultaneous realization](2026-12-22-080301-realizing-module-categories-with-countably-many-equations-at-one-infinite-label.md)

    Ψ : Mod R → 𝓜_I ⊆ Mod A

can be chosen such that **every A-monomorphism** Ψ(V)→Y with
Y∈𝒞 is pure. Here R is any nonzero locally finite-dimensional
L-algebra of at most countable dimension. We retain all
conclusions of that realization, including closure under
shifted heart subobjects and quotients at every point of I.

In fact for any A-map Ψ(V)→Y with Y∈𝒞 its kernel is in the
image of Ψ and the ordinary exact sequence onto its image
is pure. Its image is a pure submodule of Y. Indeed on
shifting, the ordinary kernel gives a heart subobject since
the ordinary image is u-free. This proves the first assertion
by full faithfulness, closure and purity of the embedding
functor. It also reduces the second to the monomorphism case.

## A single source

We first construct a simultaneous almost torsion brick G
in 𝓜_I with End G=L having the desired property on
monomorphisms. Enumerate the coherent tests Φ_1,Φ_2,…,
using countability. Start with the minimal endomorphism
brick K and the finite L-stable parts B_i⊆X_i⊆K in the
[construction with coefficients](2026-12-22-021825-module-categories-over-the-center-field-on-every-wide-interval.md)
at u, for R=L.

At step i embed X_i in some negative N₀. Among all
monomorphisms from N₀ to negatives choose one minimizing

    Σ_{j≤i} dimₖ im(Φ_j(B_i) → Φ_j(N′)),

where N′ is the target and the map includes the given arrows
into N₀. This minimum exists, and no further monomorphism
to any negative can lower **any** of the displayed dimensions.
Embed N′ in K. The restriction on X_i gives the required
nonzero L-linear map into K by the choice of X_i. Put the
whole image of N′ into the next B_{i+1}, along with the
other prescribed parts. The union G along these transitions
has the simple and endomorphism properties by the cited
construction. Each test vanishing on 𝓜_I is killed at each
step at which it is considered, by the vanishing version of
the least category theorem applied after the minimizing map.
Thus G∈𝓜_I.

For any monomorphism G→Y into 𝒞, a value of Φ_j from B_i
for i≥j can die in Y only if it dies in N′. Indeed vanishing
is already witnessed on some finite submodule of Y containing
the image of N′. Embed this finite submodule into another
negative and use minimality. Here the copy of N′ remains
embedded since all the transitions on B_{i+1} and later
terms are monic. Thus G→Y induces injections on all coherent
tests and is pure. For the equivalence with purity, in one
direction use filtered colimits of split sequences. In the
other use the tests

    coker(Hom(W,−) → Hom(V,−))

for finite systems given by a finite module V of constants,
a map V→W and a prescribed map V→G. Vanishing of that
particular class is precisely solvability.

Every embedding of **any sum** of copies of G in a member
of 𝒞 is pure. For finite sums induct by dividing out the
first copy, using closure under pure quotients. A submodule
containing a pure submodule and pure modulo it is pure by
lifting finite-module maps to the successive quotients.
For arbitrary sums every finite system uses only finitely
many summands for its constants.

## Uniformity for a finite part

Fix a nonzero finite L-stable B⊆G. For any finite list of
coherent tests Φ and fixed positive integer m there exists
a finite enlargement X⊆G such that for every map

    a:X^m → Y,     Y∈𝒞,       a|_{B^m} monic,

one has for every listed test

    ker(Φ(B^m)→Φ(Y)) ⊆ ker(Φ(B^m)→Φ(G^m)).                       (1)

The reverse containment may also be imposed by taking X
large enough to witness the vanishing of a basis of each
kernel on the right. Both properties persist on enlarging X.

To prove (1) take a counterexample for each X in a cofinal
sequence exhausting G, passing to one fixed test and an
infinite subsequence. Write X_i,Y_i,a_i for the data, and
take witnesses z_i∈Φ(B^m) in the first kernel but not the
second. With a nonprincipal ultrafilter, write k* for the
ultrapower and Y* for the ultraproduct of the Y_i. We get
a map

    G^m⊗ₖ k* → Y*

by applying the a_i on each fixed finite part and allowing
ultrapower coefficients. In particular it is injective on
B^m⊗ₖ k*, by finite dimension of B. It is injective on the
whole module. Indeed, as an A-module its source is a direct
sum of copies of G, using a k-basis of k*. Its kernel gives
a shifted heart subobject since the image is u-free. Any
nonzero such subobject contains a copy of the simple G[1].
A map from that simple to the sum involves just finitely
many summands, by finite generation of the simple. The
entries are in L, so the image of B under that column lies
in B^m⊗ₖ k* and is nonzero, impossible.

The displayed map is therefore pure by the preceding section
and definability of 𝒞. The tuple (z_i) represents an element
of Φ(B^m)⊗ₖ k*. Its image in Φ(G^m)⊗ₖ k* is nonzero by the
fixed finite-dimensional kernel test, while its image in
Φ(Y*) is zero by construction. This contradicts purity.
Allowing k* as coefficients is necessary in this proof
because the violating vectors need not be constant.

## Realizing R

Run the coefficient construction again, this time with K=G.
At step i enlarge X_i for B=B_i as in (1), with equality
of kernels for the first i tests and every m up to

    1 + max_{j≤i} dimₖ Φ_j(B_i).

The other requirements on X_i may still be imposed by the
[field construction](2026-12-22-021141-the-field-of-an-infinite-semibrick-and-the-center-of-its-pure-filtrations.md):
include the new finite data, close under L, then choose
the required enlargement. Use the same extended rows on
X_i as in the coefficient construction, monic on the direct
sum of the B_i. The resulting Ψ takes values in 𝓜_I since
all tests vanishing on G are killed eventually on the B_i.
Thus it also retains the simultaneous assertions by the
wide extension tests of the simultaneous realization.

Let b:Ψ(V)→Y be monic with Y∈𝒞. Consider an element of
Φ_j(Ψ(V)) killed by b. It is represented for some i≥j
in

    Φ_j(B_i⊗_L V) = Φ_j(B_i)⊗_L V.

This commutation follows by choosing an L-basis of V
and using linearity on the endomorphisms from L. The
element is supported in an m-dimensional subspace of V
with m in the specified range, by writing it in a basis
of the first tensor factor. Use the extended transition
on X_i tensored with those m vectors, then pass to Ψ(V)
and compose with b. This gives a map X_i^m→Y monic on
B_i^m since the original transitions are monic there.
By (1) the element already dies on G^m, hence on X_i^m
by the other inclusion of kernels. So it is zero in
Φ_j(Ψ(V)). This proves the required purity for every b.
