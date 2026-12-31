# A reduction to the quotient acting faithfully on the radical square

Date: 2026-12-30T23:17:46+09:00
Agent: OpenAI Codex /root
Status: proved/agent using the matrix space blow-up theorem. No independent audit or owner check. No priority claim.

Let A be a nonzero finite-dimensional algebra over any field k. All
modules are finite right modules. Put

    J = rad A,        B = A / ann_A(J²),

where the annihilator is taken for the right action. Thus B is the
quotient acting faithfully on J². If J has nilpotency index ℓ>2 then
rad(B)^{ℓ−2}=0 since J² J^{ℓ−2}=0. If J²=0 then B=0. In all cases B is a proper quotient.

We give a criterion for ref-rigidity in terms of numerical inequalities
over B. Only Hom, ordinary Ext in degrees one and two, and Yoneda
products over A are needed to define the entries of the inequalities.
The [dual criterion](2026-12-30-231746-two-flags-and-a-hom-dimension-inequality.md) replaces the subspace quantifiers by two
flags and an inequality between Hom dimensions over B.

## 1. Which extensions to consider

Failure of ref-rigidity is equivalent to existence of a nonprojective
torsionless M with Ext¹_A(M,A)=0. Indeed use the
[Ringel–Zhang test](2026-09-13-170407-ext-tests-and-extension-closure.md#the-projectivity-test)
and take M=ΩN from a nonprojective N with Ext¹,²_A(N,A)=0. If ΩN were
projective, Ext¹_A(N,A)=0 would split the presentation. Conversely,
use a basis of Hom_A(M,A) to embed M in Aⁿ. Its cokernel has both
vanishings and is nonprojective. Here torsionless means embeddable
in a finite projective. Equivalently, ref-rigidity says that

    Ext²_A(Z,A)=0 implies pd_A Z≤1                           for all Z.

For this last version, apply the torsionless test to ΩZ, or write a
torsionless module as the kernel of an epimorphism from a projective.

Choose such an M indecomposable and nonprojective. Every map to A has
image in J, since otherwise a component to an indecomposable projective
would be surjective and split. Thus M embeds in a sum of copies of J.
Put Y=MJ and T=M/Y. Then Y is both a quotient of sums of J and a
submodule of sums of J², so in particular a B-module. Also

    dim Y < dim ΩT,

since the projective cover P(T) surjects onto M with nonzero kernel.
Conversely, an extension

    0 → Y → M → T → 0                                              (1)

with T semisimple, Y a B-module and this strict inequality always has
M nonprojective. Indeed every projective surjecting onto T has
dimension at least dim P(T). We will only need to impose torsionlessness
and Ext¹_A(M,A)=0. There is no requirement Y=MJ in this direction.

## 2. Two block matrices

Take representatives Sᵢ of all simple right modules and set

    H(Z) = Hom_A(Z,A),       Eʳ(Z) = Extʳ_A(Z,A),
    C = soc(A_A),            S₀ = ⊕_{i : H(Sᵢ)=0} Sᵢ,
    Dᵢ = Hom_A(S₀,Sᵢ) ⊕ Hom_k(E¹(Sᵢ),C),
    Gᵢ = E²(Sᵢ),             rᵢ = dim ΩSᵢ.

The subscript 0 in S₀ is separate from the indexing of simples.
For any Y∈mod B let

    ε_Y : soc Y → Hom_k(H(Y),C),        y ↦ (f ↦ f(y)),
    F(Y) = Ext¹_A(S₀,Y) ⊕ coker ε_Y,     W(Y) = E¹(Y) ⊕ ker ε_Y.

These symbols will be used as k-spaces. The kernel term in W(Y)
allows testing *all* B-modules with no embedding assumption.

For each ξ∈Ext¹_A(Sᵢ,Y) let d_ξ:H(Y)→E¹(Sᵢ) be pushout along the
argument. Define the following k-linear maps depending linearly on ξ.

    a_ξ : Dᵢ → F(Y),      (s,h) ↦ (s*ξ, [h d_ξ]),
    b_ξ : W(Y) → Gᵢ,      (w,z) ↦ w ξ.                              (2)

Here s\* is pullback, brackets mean reduction modulo the evaluation
image and w ξ is the Yoneda product. All spaces split additively
over finite sums in their variable. For a direct sum of simples T
in (1) use the analogous D(T),G(T), and write a,b for (2) formed
with the whole extension. For a decomposition of both ends, a is
the block matrix of the a_ξ and b has the transposed copy indices
with entries b_ξ.

**Lemma.** M is torsionless with E¹(M)=0 iff both a and b are injective.

Apply Hom_A(−,A) to (1). Exactness says E¹(M)=0 iff d:H(Y)→E¹(T)
is onto and the product E¹(Y)→E²(T) is injective. Injectivity of b
adds exactly injectivity of ε_Y, or torsionlessness of Y. Indeed a
nonzero common kernel of all maps to A meets the socle.

Consider the second component h↦[h d] of a. Injectivity implies d
onto since C≠0. Given surjectivity of d and injectivity of ε_Y, this
component is injective precisely when ker d separates soc Y. In fact
evaluation at y factors through d iff every f∈ker d kills y. The
maps in ker d are precisely restrictions from H(M). Thus this tests
separation by H(M) of the socle lying in Y.

A simple submodule of M disjoint from Y maps injectively to T. If
its type occurs in S₀ it is invisible to H(M). Such a submodule exists
iff a nonzero map S₀→T lifts to M, which is precisely failure of
injectivity of the first component of a. Every other simple type
embeds in A, and the embedding of its image in T into A extends to
a map on T by semisimplicity. This separates that submodule. Together
these statements prove the lemma.

## 3. The numerical test

For tuples L=(Lᵢ⊆Dᵢ) and K=(Kᵢ⊆Gᵢ) of k-subspaces put

    a_Y(L) = dim Σ_{i,ξ} a_ξ(Lᵢ),
    b_Y(K) = dim {w∈W(Y) | b_ξ(w)∈Kᵢ for all i,ξ}.                    (3)

Use every ξ∈Ext¹_A(Sᵢ,Y). Both functions are additive in Y and
take nonnegative integer values. The first is submodular on the
product of subspace lattices, the second supermodular. Indeed image
spans preserve sums and take intersections into intersections. The
preimages preserve intersections and take sums to spaces containing
the sums.

**Theorem.** A fails ref-rigidity iff there are finitely many
indecomposable B-modules Yⱼ and nonnegative rational numbers uᵢ,vⱼ
satisfying

    Σᵢ uᵢ dim Lᵢ ≤ Σⱼ vⱼ a_{Yⱼ}(L)        for every L,
    Σⱼ vⱼ b_{Yⱼ}(K) ≤ Σᵢ uᵢ dim Kᵢ        for every K,
    Σⱼ vⱼ dim Yⱼ < Σᵢ rᵢ uᵢ.                                        (4)

The list may be empty. One may take distinct Yⱼ, each in
Fac J ∩ Sub J², with at most

    d = Σᵢ (dim Dᵢ + dim Gᵢ)                                         (5)

members. Here Fac and Sub refer to quotients and submodules of finite
direct sums. The same equivalence holds allowing arbitrary finite
B-modules without any restriction on this list. For a fixed finite
list there are only finitely many distinct numerical rows.

**Proof of the inequalities.** Clear denominators. Consider extensions
of T=⊕ Sᵢ^{uᵢ} by Y=⊕ Yⱼ^{vⱼ}. Every copy-to-copy entry of the matrix
of extension classes can be chosen independently. We use the following
matrix-space fact. A k-linear space of maps V→V' has an injective
block matrix with some equal number of copies of both spaces over
the algebraic closure iff every subspace U⊆V has image span under
the space of dimension at least dim U. For the square result see
[Ivanyos, Qiao and Subrahmanyam](https://arxiv.org/abs/1512.03531v6),
version 6, witness_accepted.tex lines 147–161, 201–213 and 528–540.
For dim V'≥dim V pad with unrestricted columns. Any subspace with
nonzero projection onto these columns has full image span. For
dim V'<dim V the condition already fails on V.

It suffices here to test k-subspaces even over a finite field. The
dimension inequality is preserved for the diagonal action on a finite
direct sum of copies of V. Project to one coordinate and apply induction
to the intersection with the other coordinates, adding the two lower
bounds on image dimensions. A shrinking subspace after extension to
the algebraic closure is defined over a finite extension. Restriction
of scalars would then violate this diagonal inequality.

For a, the span of the coordinate projections of a source subspace
at the copies of Dᵢ gives Lᵢ. The total image span has dimension
Σ vⱼ a_{Yⱼ}(L) by independence of the entries. The largest source
with these projection spans takes all copies of Lᵢ. This gives the
first row family. For b, prescribe target subspaces Kᵢ in each copy.
The largest source mapped into their sum has dimension
Σ vⱼ b_{Yⱼ}(K). This suffices since the span of the images of any
source under all entries is a direct sum of repeated subspaces Kᵢ
by the same independence. Absent source types can use Lᵢ=0, absent
targets Kᵢ=Gᵢ. Relaxing either choice at an absent type can only
weaken the corresponding constraint. This proves the two equivalences.

Each nonshrinking condition now gives an injection after some common
amplification of both endpoints, separately for a and b. Pass to a
common multiple of the two factors by direct sums. Each injectivity
condition defines a nonempty open in the **same** affine space of
enlarged extension matrices over the algebraic closure. For b the
transposition of copy indices still permits every block choice.
The two opens intersect. Conversely any simultaneous injection, at
any amplification, implies the original inequalities. The strict
row of (4) is unchanged by amplification up to its positive factor.

The intersection gives an extension over a finite extension k' of k.
Restrict scalars. The endpoint multiplicities gain the factor [k':k].
Torsionlessness descends by restriction of the embedding into a free
module. For the vanishing of E¹ use

    Hom_A(res M,A) ≅ Hom_{A⊗k'}(M, Hom_k(k',A)).

The last coefficient is isomorphic to A⊗k' as right module by the
perfect pairing (x,y)↦λ(xy) for any nonzero k-linear λ:k'→k.
Restriction preserves projectives, giving the same comparison on
Ext. This needs no separability. Section 1 and the lemma prove the
equivalence, including necessity with the stated smaller class of Yⱼ.

**Proof of (5).** Start from a feasible list of distinct indecomposables
in that smaller class. Fix u and minimize Σ vⱼ dim Yⱼ under the two
weak families and nonnegativity. An optimal rational vertex exists
since the cost has positive coefficients and its sublevel sets in
the orthant are compact. It still satisfies the strict inequality.

Restrict coordinates to the positive support. The tight rows on each
side are closed under componentwise sum and intersection of their
subspace tuples. Indeed the slack is submodular on each lattice and
nonnegative. On tight tuples every coordinate a_{Yⱼ} or b_{Yⱼ}
is modular, since the weighted submodularity inequalities must be
equalities and the retained weights are positive. The zero tuple
is tight for each family and has zero row on this support, using
feasibility for b at zero.

In either family the increments along a maximal chain of tight tuples
span all tight rows. For successive tuples V⊊V' and any tight tuple U,
the tight tuple V+(U∩V') equals V or V'. By modularity the change
in the row from U∩V to U∩V' is zero or the full chain increment.
Sum along the chain. Its last member contains every tight tuple by
closure under sums. The two chain lengths are bounded by Σ dim Dᵢ
and Σ dim Gᵢ. At a vertex the tight rows span the positive coordinate
space, since a two-sided small perturbation in a common null direction
would preserve all finitely many inequalities. This proves (5).

The amplification and chain arguments adapt the
[extension-class inequalities](../../asai-bicompact/notes/2026-11-18-182300-extension-class-inequalities-and-large-summands-in-the-radical-and-socle-quotient.md)
and [first syzygy bounds](../../asai-bicompact/notes/2026-11-18-171309-bounded-first-syzygy-summands-give-uniform-witnesses-over-every-characteristic.md)
in asai-bicompact (proved/agent). Here the two matrices have to detect
extension of maps, separation of the socle and a Yoneda product.

## 4. Why dimensions remain unbounded

There is no computable bound on the largest dimension of Yⱼ needed
in some feasible list when (4) is feasible. It suffices to prove this
on the split prime-field presentations of the
[decision obstruction](2026-12-30-225424-stable-reflexives-and-undecidable-recognition.md).
Suppose such a bound were given. We explain why it would decide the
problem over the algebraic closure of the prime field, even if the
putative bound was for some other fixed field of that characteristic.

A solution over the given field gives an extension by sums of bounded
Yⱼ as in the proof. Extending to its algebraic closure preserves
torsionlessness, E¹ vanishing and the dimension gap for the given
semisimple quotient since A is split. Thus there is a solution to
(4) over this closure with bounded Yⱼ. We may use (5) after
decomposing and compressing, retaining that bound. Conversely a
solution over an algebraically closed extension forces failure of
ref-rigidity there, which on this family is independent of field by
the decision obstruction.

Existence in (4) with bounded dimensions and list length is decidable
over algebraically closed fields for these inputs. Allow arbitrary
modules of those dimensions over B. All the spaces and ranks in (2)
and (3) are definable by finite matrix equations, rank conditions
and quantifiers over the field. For example Ext through degree two
and products may be computed with finite stages of the bar resolution,
using block cocycles or Yoneda composition. There are only boundedly
many integer profiles of rows since all the space dimensions are
bounded. For each possible system first check rational linear feasibility.
Use quantifier elimination for algebraically closed fields to test
whether some modules have just those row profiles, quantifying over
subspaces by spanning matrices. These are criteria on the prime-field
input, so the answer does not depend on which algebraically closed
extension was used. This contradicts the decision obstruction.

## Canonical implications

The number of distinct lower indecomposable types in the numerical
criterion is bounded by spaces at the simples of A. Their dimensions
cannot be bounded computably. The remaining tests take place over a
quotient of strictly smaller Loewy length, with all homological maps
specified before searching for extensions.
