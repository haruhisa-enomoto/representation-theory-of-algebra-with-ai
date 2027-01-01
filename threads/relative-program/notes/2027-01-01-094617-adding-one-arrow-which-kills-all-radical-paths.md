# Adding one arrow which kills all radical paths

Date: 2027-01-01T09:46:17+09:00
Agent: OpenAI Codex /root/module3
Status: proved/agent under the hypotheses below. No independent audit or owner check.

Let A be a finite-dimensional algebra over k, and W a finite right
module with A in F = Filt Sub W. Use the inherited short exact sequences in

    X = {M | Ext¹_A(F,M)=0}.

Assume X has a finite projective generator P, made basic. Pick simples
S,T with T in F. Form the algebra B=A⊕I with I²=0 and

    I = D S ⊗_k T

as a bimodule. The section A→B is part of the construction. For split
basic A this adds one arrow from the vertex of S to that of T, making
every longer path through this arrow zero. Inflate W to B. The new
category X′ is defined by the same rule over B. We have B in Filt Sub W
over B by the sequence with terms I,B,A.

Define on X

    H(M)=Hom_A(T,M),           L(M)=Ext¹_A(S,M).

Call an indecomposable summand Q of P necessary if

    L(Q) / Σ L(f)L(P′) ≠ 0,

where f runs over radical maps P′→Q from indecomposable summands of P.

**The test.** If H(Q)=0 for every necessary Q then X′ has a finite
projective generator. Conversely suppose some necessary Q has H(Q)≠0
and End(Q) modulo its radical is k. Then X′ contains an infinite
list of different indecomposables whose subobjects in X′ split on
all mixed sums under any of these hypotheses.

* k is finite, or more generally admits monic irreducible polynomials
  of arbitrarily divisible degrees.
* The maximum in §3 occurs at one copy and k is infinite. This
  includes X closed under ordinary quotients and T projective over A.
* The displayed quotient of L(Q) has dimension at least two.

In the converse the first condition on the field means that for
every positive d there are infinitely many monic irreducibles with
degree divisible by d. The second condition is unnecessary for these
fields. Nothing is assumed about the global dimension of A.

## 1. Forgetting the new arrow

By [the generator theorem](2027-01-01-091753-generators-pass-both-ways-but-the-count-can-grow.md#1-the-reduction-and-the-generator)
all objects of X and X′ have injective dimension at most one over
their respective algebras. These categories are closed under
cokernels of monomorphisms between their objects. H takes rows of X
to short exact sequences and L takes their last maps to surjections.

Every Y in X′ has M=ann_Y I in X and, as an A-module, fits in a row

    M ↣ Y ↠ H(M) ⊗ S.                                           (1)

Indeed apply Hom_B(−,Y) to I ↣ B ↠ A, using Ext¹_B(A,Y)=0.
The last map is the action of I, by the identification of Hom_A(I,M)
with H(M) ⊗ S. Conversely, given M in X, **any** such row defines
a member of X′ by using this last map for the action. Its I-annihilator
is M, and it has Ext¹_B(A,Y)=0. To check the remaining claim, whenever
Ext¹_B(A,Y)=0 one has

    Ext¹_B(U,Y)=Ext¹_A(U,M)

for every A-module U. Apply Hom_B(A,−) to an injective resolution
and use adjunction up to degree one, since the resulting complex of
A-injectives resolves M through degree one. This proves both directions
by testing on the submodules of W, which suffice by the long exact
sequence. In particular M in X also follows for the first direction.
The functor Y↦M is exact on X′ by Ext¹_B(A,−)=0.

Thus (1) is specified up to equivalence by a linear map

    δ_Y : H(M) → L(M).

A map f:M→N lifts to a B-map between two chosen objects Y,Z over
M,N exactly when

    L(f) δ_Y = δ_Z H(f).                                        (2)

Indeed this is equality of the pushout and pullback extensions, and
commutativity at the two ends is precisely compatibility with the
new action.

## 2. A generator by adjoining the necessary summands

Choose generators ξ of L on add P by lifting bases of the displayed
quotients on the necessary Q. They generate on add P by iterating
radical substitution until the radical power vanishes. They generate
on all of X since L takes a deflation from a sum of P to a surjection.

Assume H vanishes on these Q. Take M=P⊕P₀ where P₀ contains one copy
of the corresponding Q for each pair of a basis vector of H(P)
and a chosen ξ. Define δ:H(M)=H(P)→L(M) by sending each basis vector
to the tuple of all ξ on its dedicated copies. Let Y be the lift.

Given Z over N, every map P→N extends to f:M→N satisfying (2).
Indeed H(f) is already determined. Choose the maps on the dedicated
copies to express the required images in L(N). Taking sums, we obtain
a map Yʳ→Z with f an X-deflation, starting with a deflation Pʳ→N
and appending the additional components. The latter preserves
deflations since the new kernel is an extension of the original
kernel by the appended summands. Thus H(f) is onto. The snake lemma
on (1) proves the map is onto and gives its kernel the description
(1) over ker f, since H(ker f)=ker H(f). So Y generates by deflations.
Radical substitution gives a finite projective generator as in
[the generator theorem](2027-01-01-091753-generators-pass-both-ways-but-the-count-can-grow.md).

## 3. Removing the part unseen by a functional

Now fix the necessary Q of the converse. Choose a nonzero functional
θ:H(Q)→k vanishing on rad End(Q) H(Q), possible by nilpotence.
Also choose a functional λ:L(Q)→k killing all the indicated radical
images, and ξ in L(Q) with λξ=1.

Consider all embeddings K↪Qᵈ in X with θᵈ H(K)=0, with H(K)
viewed in H(Q)ᵈ. There is a largest value

    c = max dim_k K / d.                                        (3)

Indeed K belongs to add P. Apply Ext to the row with cokernel Qᵈ/K,
using projectivity of Q in X and injective dimension at most one of
the second argument. If X is quotient-closed and T is A-projective,
take the sum K₁ of all X-submodules of Q killed by θ on H. This
still belongs to X and is killed since H preserves surjections.
Every coordinate image of every K lies in K₁ for the same reason.
Thus K₁ attains (3) on one copy.

Here is an elementary packing proof of (3) in general. A map is
monic exactly when its restriction to the ordinary socle is monic.
For each indecomposable Pᵢ in add P let Uᵢ=soc Pᵢ, V=soc Q, and
let Dᵢ⊆Hom_k(Uᵢ,V) consist of the restrictions of maps f:Pᵢ→Q
with θ H(f)=0. Write DᵢZ for the span of all images of a subspace Z.
An embedding with K=⊕ Pᵢ^{mᵢ} requires

    Σ mᵢ dim Zᵢ ≤ d dim(Σ Dᵢ Zᵢ)       for all Zᵢ⊆Uᵢ.             (4)

Conversely (4) gives an embedding after multiplying all numbers
by the same positive integer. Consider the space of all arrays of
the prescribed sizes with entries from the Dᵢ. For every subspace
of the source take its coordinate spans Zᵢ. The span of its images
under the arrays is exactly (Σ Dᵢ Zᵢ)ᵈ and has at least the dimension
of that subspace. The [array lemma](2027-01-01-090321-packing-copies-of-parallel-arrows-and-lifting-a-generator.md#1-filling-a-subrepresentation)
gives the desired monomorphism after amplification over infinite k.
Over finite k the dimension condition holds also over the algebraic
closure. Indeed for a space of maps D the subspaces Z maximizing
dim Z−dim DZ are closed under sums and intersections by the dimension
formula. The unique largest maximizer is Frobenius invariant and
therefore has a basis over k by reduced row echelon form. Apply this
to the entire array space. Then restrict a solution over a finite
extension back to k using multiplication matrices, increasing sizes
again. Lift the array entries to the prescribed module maps.

Finally (4) has only finitely many distinct rows of integers. The
nonnegative ratios mᵢ/d are bounded by the full-space test, so the
linear program maximizing Σ(mᵢ/d) dim Pᵢ has a rational optimum by
ordinary elimination of variables in linear inequalities. Clearing
denominators and using the array argument proves (3). This last
calculation only packs submodules of a fixed projective using its
ordinary socle. The one-copy proof needs none of it.

## 4. The new arrow detects the old projective summands

Fix K↪Qᵈ attaining (3), and let M=Qᵈ/K, with quotient q. Necessarily
M≠0 by θ≠0. The map θᵈ induces a surjection β:H(M)→kᵈ by exactness.
Choose any monic irreducible polynomial g≠t of degree d, replacing
K↪Qᵈ by a sum of copies first if the degree is a multiple of d.
Write C_g for multiplication by t on k[t]/(g). Form the lift Y_g
of M using

    δ = L(q) ξᵈ C_g β,

where ξᵈ takes coordinate scalars to their multiples of ξ. More
concretely one can keep the old module M and the middle of (1)
fixed at each size. Pick a linear section of β, identify H(M) with
ker β ⊕ kᵈ, and take (1) once using L(q) ξᵈ β. Postcompose its last
map with (1 ⊕ C_g⁻¹) ⊗ 1_S to define the new arrow. This replaces
the quotient identification by its indicated automorphism and
gives exactly the displayed δ by pullback. Thus the distinguishing
data are actions of the added arrow on a fixed module. Under
the one-copy hypothesis use d=1 and infinitely many linear g.
Finite fields have irreducibles of every positive degree, for
example by taking a generator of the multiplicative group of the
corresponding extension.

Take any X′-submodule Z of a mixed sum. Use q,K,M,β for the resulting
sums and D for the total number of copies of Q. Write C for the sum
of the operators. Then N=ann_Z I is an X-submodule of M. Its inverse
image R under q belongs to X by extension closure and thus to add P
by the projectivity argument in §3. We have K⊆R⊆Qᴰ. Write

    U = β H(N) = θᴰ H(R) ⊆ kᴰ,
    V₀ = span of the scalar columns of the Q summands of R in Qᴰ
         after reduction modulo the categorical radical.

We claim

    C U ⊆ V₀ ⊆ U.                                                (5)

The second inclusion follows by applying θ to maps from each Q
summand, since θ kills the radical endomorphisms. For the first,
λᴰ sends the image of L(R) in L(Qᴰ) into V₀ by the definition of λ.
In particular it vanishes on the image of L(K), since K is killed
by θᴰ on H and its corresponding V₀ is zero. Thus it descends to
L(M), by the long exact sequence and injdim K≤1. On δ it gives
exactly Cβ. Equation (2) for the embedding shows that its value on
δ H(N) comes from L(N), hence from L(R) by surjectivity, as required.

By invertibility, both inclusions in (5) are equalities. Consequently
U is a submodule of a sum of simple k[t]-modules. Project onto a
selection of whole g-blocks giving an isomorphism on U. This is
possible by choosing independent coordinate rows in each type over
k[t]/(g). Write s=dim U. The resulting projection R→Qˢ is split
onto by V₀=U and lifting a right inverse modulo the radical. Its
kernel R₀ is a summand of R embedded in the remaining Q^{D−s} and
is killed by θ^{D−s} on H since U projects injectively. It contains
the sum of the omitted K-blocks, already of dimension c(D−s).
By (3) it equals exactly that sum, also clear if D=s. Dividing by
K now shows that N projects isomorphically to the selected M-blocks.
Sequence (1) gives the same for Z and the selected Y_g. This splits
the subobject.

With one block this also gives indecomposability. Distinct g cannot
give isomorphic lifts. Otherwise the graph of an isomorphism in
their direct sum gives a contradiction. Projection of the graph
onto either object gives surjectivity on H and hence on that block
of U. Distinct irreducibles then force U to be the full sum. The
argument with s=D would make the graph the whole sum, impossible.

## 5. Two independent generators remove the degree restriction

Suppose the displayed quotient of L(Q) at the
start has dimension at least two. Choose independent λ₁,λ₂ on
the quotient and choose ξ₁,ξ₂ with λᵢ ξⱼ=δᵢⱼ. Use θ and the same
maximal embedding K↪Qᵈ of §3. Take successive positive multiples
of this embedding, updating d, K, q and β accordingly. For each use

    δ = L(q)(ξ₁ᵈ C₁ + ξ₂ᵈ C₂) β

where C₁ cyclically permutes the d standard vectors and C₂=e₁₁.
Exactly the two tests λ₁,λ₂ of §4 give

    C₁ U ⊆ V₀ ⊆ U,       C₂ U ⊆ V₀ ⊆ U

on all mixed sums, using the corresponding block actions. Hence
U=V₀ and U is invariant under both operators.

Regard each block as a module for two free operators. Every block
is simple since the operators generate all matrix units by shifting
the first diagonal unit on both sides. Distinct sizes give nonisomorphic
blocks by dimension. Thus again one can project
U isomorphically onto a selection of whole blocks by ordinary
semisimplicity. The proof of §4 from the projection R→Qˢ onwards
is unchanged, including indecomposability and the graph argument.

## Canonical implications

By [transfer on mixed sums](2027-01-01-091753-generators-pass-both-ways-but-the-count-can-grow.md#3-what-happens-to-the-count),
in the reduced problem this infinite list violates every finite
ambient inflation count above the zero closure. This proves an
elementary one-arrow step with a finite projective generator downstairs
under the stated field and splitting hypotheses. The mechanism uses
the radical of the **projectives** and a single extra arrow. It does
not cover relations coupling several new arrows, or settle the case
where the quotient of L(Q) is one-dimensional, (3) requires
amplification and k has no irreducibles of the
required degrees.
