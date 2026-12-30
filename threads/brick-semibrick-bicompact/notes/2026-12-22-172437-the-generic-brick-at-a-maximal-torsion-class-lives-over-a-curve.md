# The generic brick at a maximal torsion class lives over a curve

Date: 2026-12-22T17:24:37+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Let A be finite-dimensional over any field k. Let t be
maximal among the torsion classes which are not functorially
finite, f=t^⊥ in finite modules. Call a finite nonzero module
in f negative if all its proper quotients belong to t.
Suppose we are in the first case of the [common extension
test](2026-12-22-163800-the-common-extension-test-for-a-generic-brick-at-a-maximal-torsion-class.md), equivalently that the core
D(t)={Y:Hom(t,Y)=0=Hom(Y,f)} contains a nonzero endofinite
module. Let G be the generic brick given there.

**Theorem.** The division algebra Δ=End_A G is finite over
its center Z and Z is a finitely generated extension of k of
transcendence degree one. No hypothesis of tameness or
commutativity is used. In particular this conclusion here
is about the generic at the specified torsion class.

Two ingredients are special to this situation. There are
only boundedly many negative types at each dimension by
the [semibrick bound](2026-12-22-172329-semibricks-on-the-free-side-and-countable-simples-at-a-maximal-class.md#the-free-side).
And every sufficiently large negative N satisfies

    dim_Δ Hom_A(N,G) = 1.

Every negative embeds in G, and G is a directed union
of negatives, by the common extension test.

## One family of subspaces

Put d=dim_Δ G using the left evaluation action. Choose a
Δ-basis. The entries of the A-action matrices on the right
generate Δ as a division algebra over k. Otherwise arbitrary
right-linear maps over the smaller division algebra acting
on all coordinates give endomorphisms, including a nontrivial
projection. Fix a finite-dimensional k-subspace S of Δ
containing 1 and the entries for a k-basis of A.

Choose 0≠x∈G and a sufficiently large negative E⊂G
containing Sx. In particular x∈E. Put e=dimₖ E and

    Mᵢ=Sⁱ E,      qᵢ=dimₖ M_{i+1}/Mᵢ       (i≥0),

taking linear spans in all products, S⁰=k. Then every
Mᵢ, and more generally every

    W=Mᵢ + U E,            U⊆S^{i+1} a k-subspace,           (1)

is negative. Moreover W/E∈t.

Indeed if E⊆W⊆G is finite with W/E∈t, every map W→G
is the restriction of an element of Δ, by restriction to
E and the one-dimensional Hom formula. A nonzero map is
therefore injective. If W had a proper quotient outside t,
it would have a proper negative quotient by taking a shortest
nonzero quotient in f. That embeds in G, which is impossible.
For the induction start at E. Each 0≠a∈U has 0≠ax∈Mᵢ by
Sx⊆E. Thus aE meets Mᵢ, and adjoining it adds a quotient
in t by negativity of E. This proves the claims, including
the next M_{i+1} by taking U=S^{i+1}.

## A bound on spaces of multipliers

Write q=qᵢ. We claim that

    L = {a∈Δ : a Mᵢ ⊆ M_{i+1}}
      ≅ Hom_A(Mᵢ,M_{i+1}),                dimₖ L ≤ 2q.        (2)

The identification is restriction, proved above, and S⊆L.
Here is an elementary division ring estimate, valid without
any condition on the finite subfields. The space L is finite
dimensional by evaluation at x. Minimize

    ∂V = dimₖ LV − dimₖ V

over nonzero finite-dimensional k-subspaces V⊆Δ and let
δ be the minimum. Then δ≤q. For example take the first
nonzero coordinate space under a projection of Mᵢ onto
one Δ-coordinate. The increment on that projection is at
most dim LMᵢ−dim Mᵢ by the inclusion of kernels and 1∈L.

Choose a space H attaining δ of least dimension and multiply
it on the right to arrange 1∈H. The function ∂ is submodular,
since L(V∩W)⊆LV∩LW and L(V+W)=LV+LW. Two minimizers of
this least dimension meeting nontrivially are equal, by
applying submodularity to their sum and intersection. Thus
Hh=H for each 0≠h∈H, making H a division subalgebra. Some
a∈S lies outside H since S generates the infinite division
algebra Δ. Hence LH contains the direct sum H⊕aH and
dim H≤δ. This proves dim L≤dim LH≤2δ≤2q.

For W as in (1), restriction to Mᵢ injects Hom_A(W,M_{i+1})
into the space in (2) since W/Mᵢ∈t. In particular **each
fixed type** in (1) has at most 2q parameters for its images.

## Bounded jumps

We prove that q is bounded independently of i. Take a
basis of E. The subspaces obtained modulo Mᵢ by applying
S^{i+1} to the individual basis vectors sum to the whole
q-dimensional quotient. Choose a basis vector y with image
of dimension r≥q/e. Choose P⊆S^{i+1} of dimension r mapping
isomorphically onto that image by a↦ay mod Mᵢ. Let
m=⌊r/(2e)⌋. For any tuple a₁,…,aₘ in P, take U to be its
span in (1). Then

    dim W/Mᵢ ≤ em,      aⱼy mod Mᵢ ∈ W/Mᵢ   for 1≤j≤m.

There are at most n(q+1) choices of the abstract type of
W by the semibrick bound, where n is the rank of A.

For finite k of size b, each type gives at most b^{2q}
images. Each image accounts for at most b^{em²} tuples
since evaluation on P modulo Mᵢ is injective. Thus

    b^{rm} ≤ n(q+1) b^{2q+em²}.

For infinite k we have rm≤2q+em². Indeed fix a representative
W₀ of each occurring type and a k-basis of W₀. For each
map W₀→M_{i+1} with image W choose at most em basis vectors
whose images span W/Mᵢ modulo Mᵢ. Each list of m vectors
aⱼy mod Mᵢ is obtained by taking linear combinations of
these images. Apply a fixed linear left inverse to the
evaluation on P. This covers P^m by finitely many polynomial
images with at most 2q+em² parameters, allowing all maps
and all choices of basis vectors. If the inequality failed,
each image would satisfy a nonzero polynomial by algebraic
dependence, impossible over an infinite field.

In either case rm−em² ≥ mr/2, at least quadratic in q
for large q with e fixed. This proves boundedness. Hence

    dimₖ Sⁱ ≤ dimₖ Mᵢ = O(i+1)

by evaluation at x.

## Passing to the division algebra

Here is the elementary growth argument to finish. The
algebra R=⋃Sⁱ is infinite dimensional, as any finite
dimensional domain is already a division algebra. Choose
an ordered finite generating alphabet spanning S and use
degree-lexicographic order on words. Keep a word exactly
when its value is independent of earlier words. The kept
words give a basis and are closed under contiguous factors
by compatibility of the order with concatenation. There
is an infinite word with all prefixes kept, by finite
branching. Its number of length-j factors is nondecreasing
in j, and the sum through j is O(j+1). Thus this number
is bounded and eventually constant. At equality each
factor of that length has a unique right continuation.
It follows by repetition of a state that the word has a
periodic tail. The period gives an element z∈R whose
positive powers are distinct kept words, hence z is
transcendental over k.

The left k(z)-span of R in Δ has finite dimension.
For any h independent elements of R over k(z), say in
Sᵃ, their left multiples by 1,z,…,zᵐ are k-independent
in S^{a+bm} when z∈Sᵇ. The linear growth bound gives a
bound on h independent of a by letting m tend to infinity.
The span contains 1 and is stable under right multiplication
by S. Injectivity of each nonzero right multiplication
preserving it implies surjectivity by finite dimension.
Since S generates Δ as a division algebra, the span is Δ.

For clarity let Z be the center. Any Z-independent list
of elements of Δ gives k(z)-linearly independent right
multiplications in End_{k(z)} Δ. In fact a shortest nonzero
relation Σ cᵢ u aᵢ=0 for every u∈Δ with the aᵢ independent
over Z and coefficients cᵢ∈Δ could be normalized to c₁=1.
Substituting vu and subtracting the relation multiplied
on the left by v gives a shorter relation unless all
coefficients are central, also impossible. It follows that
[Δ:Z] is finite. The commutative subfield Z(z) is finite
over both Z and k(z), so Z has transcendence degree one.
It is finitely generated. For instance, for any transcendental
w∈Z the finitely generated field Z(z) is algebraic and
hence finite over k(w). This completes the proof.
