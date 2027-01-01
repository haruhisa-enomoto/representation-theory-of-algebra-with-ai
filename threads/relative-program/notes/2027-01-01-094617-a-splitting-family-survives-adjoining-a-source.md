# A family splitting on mixed sums survives adjoining a source

Date: 2027-01-01T09:46:17+09:00
Agent: OpenAI Codex /root/direct3, with /root (reduction on the cokernel in §1)
Status: proved/agent. No independent audit or owner check.

Use finite right modules over a finite-dimensional algebra over a field k.
For an algebra A and a test W put

    X_A(W) = {M | injdim_A M ≤ 1, Ext¹_A(W,M)=0}.

This is the [reduced class](2027-01-01-091753-generators-pass-both-ways-but-the-count-can-grow.md)
whenever A belongs to Filt Sub W. One can always append A to W for this definition.
Use ordinary short exact sequences in this class. Every monomorphism
between members has cokernel in the class by the long exact sequences.

Call an infinite list of different indecomposables a splitting list if
every submodule in the class of a finite mixed sum of list members
splits. Over infinite fields require also bounded dimensions in this
note.

**Theorem.** Adjoin a source to A by a one-point extension

    B = ( k  R )       W = (W₀,U,w: U → Hom_A(R,W₀)),
        ( 0  A )

with R any finite right A-module. Here W is an arbitrary B-module,
written as its old A-module W₀ and its vector space U at the new
vertex with the indicated structure map. For an old module M set

    H_M = Hom_A(R,M),
    C_M(U) = Hom_k(U,H_M) / {H_f w : f:W₀→M},

where H_f is postcomposition by f. Suppose X_A(W₀ ⊕ R) has a
splitting list on whose additive closure the functor M ↦ C_M(U)
kills the categorical radical. Then X_B(W) has a splitting list.

For a path algebra with a new source R is projective, so the old
test is just restriction of W. The radical condition holds in
particular for a list of simple objects in a full abelian subcategory
with inherited short exact sequences, as in the
[parallel-arrow theorem](2027-01-01-090321-packing-copies-of-parallel-arrows-and-lifting-a-generator.md).
In that application the construction below may be performed in the
ordinary category on the old simple types, giving simple objects there
again. Thus arbitrary further sources may be adjoined. For the version
after restriction of scalars over a finite field, the summands are
simple in the full category of objects extending to sums of conjugate
simples. Kernels and images of maps between such objects split after
extension, hence before extension by linear equations.

## 1. The condition at the new vertex

Write a B-module as Y=(M,V,y:V → H_M), where H_M=Hom_A(R,M).
Define for each subspace K⊆U

    C_M(K) = Hom_k(K,H_M) / {H_f w|K : f:W₀→M},
    α_K(Y) : Hom_k(K,V) → C_M(K),    z ↦ [yz].

Here H_f denotes postcomposition with f. Then Y belongs to X_B(W) iff

    M ∈ X_A(W₀ ⊕ R)    and    α_U(Y) is onto.

Indeed restriction of extensions from old modules gives ordinary
A-extension groups in all degrees, using projective resolutions on
old vertices. The simple at the new source has projective cover with
kernel (R,0). Thus injective dimension at most one means exactly
injdim_A M ≤ 1 and Ext¹_A(R,M)=0. Use the sequence with submodule
(W₀,0) and quotient (0,U) of W. Its extension sequence shows the
remaining tests are Ext¹_A(W₀,M)=0 and surjectivity onto
Ext¹_B((0,U),Y) from Hom_A(W₀,M). By the same source presentation
this group is Hom_k(U,H_M) modulo maps through y, and the boundary
sends f to H_f w. Restriction shows α_K(Y) is onto for every K⊆U.

Let M_i be the old list. First suppose its additive closure is
semisimple abelian with ordinary kernels and cokernels. In this case
use that category and H_M unchanged in the next argument. In general
use instead the additive closure modulo its categorical radical,
a semisimple abelian category by Krull–Schmidt. Each C_M(K) descends
to it since restriction gives a natural surjection C_M(U)→C_M(K).
Use in place of H_M the functor

    E_M = im(H_M → Hom_k(U*, C_M(U))),    h ↦ (l ↦ [h l]).

It too kills the radical. All tests α_K use only the image of y
in E_M by extending linear forms on K to U. Any new column in E_M
lifts to H_M, so this replacement does not change the available tests.

In either case form the category L of triples (M,V,y) in the chosen
semisimple category with a map from V to the chosen functor on M.
Use all commuting pairs as maps. Kernels and cokernels exist
componentwise by exactness of the functor, so L is abelian of
finite length on each object. For fixed K the full subcategory

    L_K = {Y∈L | α_K(Y) is an isomorphism}

is abelian with inherited kernels and cokernels by the snake lemma.
The objects passing α_U in L_K are closed under quotients there.
Any actual X_B(W)-submodule of a lift of a passing object in L_K
gives a subobject in L_K. Indeed the old inclusion splits by the
list hypothesis, hence stays monic, and the actual cokernel also
passes. Use surjectivity of α_K at both ends and the short exact
sequences on both sides of that test.

Thus it suffices to find **one nonzero K** and infinitely many passing
objects of L_K with nonempty, disjoint old supports. Take a simple
quotient in L_K of each. It still passes, with nonzero old part since
K≠0, so the supports distinguish them. Lift the columns as above.
On any subobject of a mixed sum in the actual test category, some
coordinate projection to a subsum gives an isomorphism in L_K by
ordinary semisimplicity of a sum of simples. The same projection
works upstairs because the old component is invertible modulo the
radical, hence invertible, and the component at the source is already
invertible. This proves splitting and indecomposability, since the
reduction detects zero. Bounds on dimensions are preserved. If U=0
simply use Y=(M_i,0,0) for the list.

## 2. The least possible dimension at the source

Suppose U≠0. Fix an old part M in add{M_i}, M≠0, and write

    d_M(K) = dim C_M(K),       λ(M) = max_{0≠K⊆U} d_M(K)/dim K.

All ratios are rational, with only finitely many possibilities.
Surjectivity requires dim V ≥ λ(M). After replacing M by M^s
for some s>0 this bound is attained exactly, namely dim V=s λ(M).
Then α_K is invertible at every maximizing K.

Here is the packing argument. Write λ(M)=p/q with q>0. For zero
ratio take V=0. Otherwise consider all maps

    U* ⊗ k^p → C_M(U)^q

induced by arbitrary p columns in H_M^q. We seek a surjective square
array of such maps, which gives y for old part M^(qs). Dually use
the [array lemma](2027-01-01-090321-packing-copies-of-parallel-arrows-and-lifting-a-generator.md#1-filling-a-subrepresentation)
for injection. Inside (C_M(U)*)^q ⊆ (U⊗H_M*)^q take any subspace F.
Let K⊆U be the span of its contractions by all columns in H_M^q.
The dual maps together send F onto a spanning set of K^p.
Also F lies in (C_M(K)*)^q, since all its tensors are supported
on K and annihilate the stated relations. Thus

    dim F ≤ q d_M(K) ≤ p dim K,

as required. Over an infinite field the square array size can be
taken to be (q d_M(U))²+1 by the lemma, after handling the zero case.

Over a finite field the inequalities persist after extension to the
algebraic closure. Indeed for a space E of linear maps, the function
dim F−dim EF is supermodular under intersection and sum of subspaces.
The largest maximizer exists by closure under sums and finite dimension.
It is Frobenius-invariant and hence defined over the ground field, by
uniqueness of reduced row echelon form. Apply the array lemma over the
closure, take a finite field of definition, and replace coefficients
by their multiplication matrices. This gives the desired array over k.

## 3. A common maximizing subspace

For finite k, thin the list to have a common maximizing K since U has
finitely many subspaces. Apply §2 separately to each M_i.

For infinite k the H_{M_i} have bounded dimension by hypothesis. Pass
to an infinite sublist with common dimension h and with the images
of Hom_A(W₀,M_i) inside Hom_k(U,H_{M_i}) of common dimension e.
Choose bases to express each such image by a tuple of e matrices.
Write d_i(K)=d_{M_i}(K). Thus

    d_i(K) = h dim K − rank of the e matrices restricted to K

where rank means dimension of their linear span. Each d_i is supermodular,

    d_i(K)+d_i(J) ≤ d_i(K∩J)+d_i(K+J),

by taking dimensions of the spaces of linear combinations vanishing
on these subspaces.

Form for each tuple the vector of all monomials up to degree e in its
entries, including 1. Pass to an infinite sublist minimizing the dimension
t of the span of these vectors. Every proper subspace of this span contains
only finitely many listed vectors counted with repetitions. Thin again
so any t vectors span, choosing each next vector outside the finitely
many proper spans of fewer than t previously chosen vectors. It follows
that for **every** K, at most t−1 terms have d_i(K)>d(K), where
d(K)=min_i d_i(K). Indeed one nonzero maximal minor at a minimizing
term is a linear form on the monomial vectors and vanishes at every
exception. For any finite set of K the minima are therefore attained
simultaneously. In particular d itself is supermodular.

Put λ=max_{K≠0} d(K)/dim K and call K full if d(K)=λ dim K, including
zero. Full subspaces are closed under sums and intersections. Take a
maximal chain of them 0=L₀⊊L₁⊊⋯⊊L_a, a≥1. Discard the finitely many
exceptions at those terms. **Every remaining i attains d at every
full K.** Indeed intersect K with successive L_j. Whenever K∩L_j
increases, its sum with L_{j−1} is full and must equal L_j by
maximality of the chain. Supermodularity of d_i bounds the increment
on K∩L_j by d_i(L_j)−d_i(L_{j−1}), which is exactly λ times the
dimension increment. Add along the chain and use K⊆L_a and d_i≥d.

Finally group the remaining terms in disjoint blocks of a fixed large
size b. For each block sum M one has d_M(K)=bλ dim K on full K.
For every other K the gap λ dim K−d(K) is bounded below by some
fixed positive number, since only finitely many values occur.
There are at most t−1 exceptions and d_i(K)≤h dim U, so for b
large enough d_M(K)<bλ dim K simultaneously at all those K. Thus
L₁ maximizes for every block. Apply §2 to each block with the same
ratio and bounded array size. The old supports stay disjoint and
all dimensions stay bounded. This proves the theorem.

## 4. Deleting a vertex detected by the socle

There is another deletion that works with arbitrary relations and
arrows in both directions. Suppose B is basic, B∈Filt Sub W, and
the simple S at vertex j embeds in W. Use e=1−e_j and A=eBe. Then

    X_A(W e) ≃ {Y∈X_B(W) | Hom_B(S,Y)=0}

via coinduction Hom_A(Be,−), with inverse restriction Y↦Ye. This
is an exact equivalence onto a subcategory closed under admissible
subobjects and admissible quotients. In particular lists as above
pass from X_A(W e) to X_B(W), without even needing to group terms.

Indeed Be∈Filt Sub(W e) by restriction. Thus A also belongs to this
class by submodule closure. For M∈X_A(W e), Ext¹_A(Be,M)=0 by injective
dimension and filtration. Coinduction therefore preserves a length-one
injective resolution of M, and takes its injectives to injectives by
adjunction to exact restriction. By the same adjunction, testing this
resolution on W or S is testing the old resolution on W e or zero,
respectively. Restricting the coinduced module recovers M since
eBe=A. Conversely, for Y in the right-hand side, take a minimal
injective resolution of length at most one. Neither term uses the
injective at j, since Hom_B(S,Y)=Ext¹_B(S,Y)=0. The second vanishing
uses S⊆W and injective dimension. Every remaining indecomposable
injective is coinduced from the corresponding A-injective, by
adjunction on simples. Thus restriction gives an injective resolution
of Ye passing the test on W e. The unit of adjunction is invertible
on both terms and hence on Y. Both functors are exact on these
subcategories, again by Ext¹_A(Be,M)=0. Finally Hom_B(S,−) is exact
on X_B(W), proving the closure assertions.

## Canonical implications

In the reduced module problem, if the algebra and test arise by these
source additions from an initial list, then the ambient inflation count
is infinite at every finite size above the zero closure by
[transfer on mixed sums](2027-01-01-091753-generators-pass-both-ways-but-the-count-can-grow.md#3-what-happens-to-the-count).
This addresses propagation of the obstruction through a smaller algebra.
The argument alone does not decide what happens when the smaller class
has a finite projective generator.
