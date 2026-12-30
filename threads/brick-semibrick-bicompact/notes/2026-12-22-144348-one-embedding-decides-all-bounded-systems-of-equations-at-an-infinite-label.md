# One embedding decides all bounded systems of equations at an infinite label

Date: 2026-12-22T14:43:48+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Use A,I=[u,s],F and ℳ=𝓜_I as in the
[matrix condition](2026-12-22-144243-rational-function-fields-and-the-least-dimension-in-a-minimal-definable-category.md).
Let 𝒩 consist of the negative labels at s, the nonzero finite
objects of s^⊥ with all proper quotients in s. Write 𝒞 for the
modules every finite submodule of which embeds in a member of
𝒩. The [least category theorem](2026-12-22-080217-the-least-definable-category-with-the-finite-submodules-of-an-infinite-brick.md)
gives ℳ⊆𝒞 and every N∈𝒩 embeds in every nonzero Y∈ℳ.
The left module F belongs to 𝒞. Indeed F embeds in a product
of copies of a faithful infinite simple, which belongs to 𝒞,
and 𝒞 is definable. Conversely every negative embeds in F by
the [operator theorem](2026-12-22-091138-one-infinite-brick-determines-a-ring-epimorphism-and-two-semibricks.md).

## Uniform assertion

Suppose that (1) implies (2) in the matrix condition.
Given N∈𝒩 and d≥1 there is a single embedding α:N→N′ into a
negative with this property. For **every** pair of maps

    h:V→W,        z:V→N,          dimₖ V, dimₖ W ≤ d,

either αz factors through h or for **every** embedding
i:N′→Y with Y∈𝒞, the map iαz does not factor through h.
In particular for the coherent test

    Φ = coker(Hom(W,−) → Hom(V,−))

and every such i one has

    ker Φ(iα) = ker Φ(α).                                        (1)

The same holds on every finite power. For any m≥1 and monic
i:(N′)^m→Y in (1) replace α by its m-fold sum. Here one
uses the **same** test on all components.

All tests of these sizes vanishing on ℳ induce zero maps
on α. We may use a target of any sufficiently large size
occurring on the list. The assertion is over arbitrary k.

## Generic calculation

Fix a finite morphism problem as above with variable data.
More precisely choose vector space dimensions, bases, the
matrices of the A-actions and of h,z as affine coordinates
with the required polynomial equations. The k-points of
this affine algebraic set therefore include all the data
under consideration. We show how to treat a dense open
piece of any irreducible closed subset with dense k-points.

Choose an embedding j:N→F. Over the function field L of the
subset let M be the matrix for the unknown images of a basis
of W in an F_L-module. Its equations impose A-linearity and
the requirement that composition with h have the prescribed
values on V. Write b for the right-hand column using jz.
Thus M has entries from A→F and scalar coefficients, and
b has zero entries or linear combinations of the images by j.
There are two cases.

* If condition (1) of the matrix test holds over L, apply
  its conclusion over L. Choose 0≠x∈j(N). There is a nonzero
  right ideal on which left multiplication by x is injective,
  by right nonsingularity of F. Choose 0≠r in this ideal
  meeting (2). Then jr:N→F given by right multiplication
  after j is nonzero, hence monic since F∈s^⊥. We have a
  rational solution for the column br. Its entries involve
  only finitely many elements of F. Thus there is one finite
  A-submodule of F containing jr(N) and all coefficients of
  this solution. On a dense open subset the specialized
  maps from W land in this submodule and extend jrz along h.
  Embed the submodule in a negative and compose with jr.
  This gives a **fixed** embedding α solving all these
  problems on the open subset.
* Otherwise choose a row c over F_L with cM=0 and cb≠0.
  Choose one [finite stage D](2026-12-22-090839-finite-algebras-acting-on-both-lists-at-a-maximal-interval.md)
  containing j(N) and all the finitely many F-coefficients
  occurring in the data, c and cb. On a dense open subset
  the row identities specialize in D and cb remains nonzero.
  Embed the left module D as an A-module into a sufficiently
  long negative N′, possible since D⊆F. The embedding v is
  D-linear and N′ has the stage action. Indeed the defect
  of linearity factors through (D/B)⊗_B D with B the image
  of A, so is zero since D/B∈u and N′∈s^⊥. Set α=vj.
  The same reasoning shows that **every** embedding i of
  N′ into a sufficiently long negative is D-linear. A
  solution for iαz would now give zero on multiplying the
  column by c, whereas i v(cb)≠0. This is impossible.
  If i instead has target Y∈𝒞, any solution would already
  occur in a finite submodule containing i(N′). Embed it
  into a negative and then into a sufficiently long one
  to get the same contradiction.

These proofs use z as a variable too. Persistence therefore
holds for arbitrary linear combinations at each choice of h.

## Treating the exceptional sets

Use Noetherian induction on the closed subsets of the parameter
space with its k-point topology. At any step allow the maps z
to be followed by the current fixed embedding of N into a
negative. These maps are still polynomial in the data. On an
irreducible nonempty closed set take the Zariski closure with
its reduced structure. Its coordinate ring is a domain by
irreducibility of the k-points and these are dense. The generic
calculation applies and the complement of the open piece is
a proper closed subset of the current k-points. On a reducible
set treat the finitely many components successively. In each
case the earlier decisions persist under every later embedding
into a negative. This proves the assertion by induction and
then by taking the finitely many dimension pairs successively.
The [eventual embeddings of labels](2026-12-22-090839-finite-algebras-acting-on-both-lists-at-a-maximal-interval.md)
allow the extra choice of target.

Equation (1) follows by representing an arbitrary class by z.
For a test vanishing on ℳ, choose i to a nonzero member of ℳ.

For the power assertion take a tuple of classes at N for a
single test. If a component survives on the final N′, use
the step of the construction deciding that component by a
row c. At that step all components come from the same
negative with D-action. Any embedding of the final power
into Y where the tuple dies would give one into a sufficiently
long negative, by taking a finite part witnessing vanishing.
Precompose with the embeddings since the deciding step.
The component maps from that step into the long negative are
all D-linear with disjoint images forming a direct sum.
Multiplying by c gives a nonzero entry in the detected
component, and all other terms are in the other images. This
precludes cancellation and proves the assertion.

## A part independent of the matrix condition

Over any field one can always deal uniformly with the following
extensions at a fixed N, without assuming the matrix condition:

    0 → N → T → Q → 0,             Q∈s,       dimₖ Q ≤ d.

Consider those that split on pushout along **every** map of N
to every member of ℳ. There is one embedding N→N′ into a negative
splitting all of them on pushout.

In fact all such Q lie in a functorially finite torsion class
a⊆s. Use the finitely many bricks in s of dimension ≤d and
[interpolation](2026-12-22-025235-interpolation-of-torsion-classes-by-functorially-finite-ones.md).
Every Q has a filtration using these bricks by splitting
nonbricks by nonzero noninvertible endomorphisms into shorter
quotients.

The small tilted heart a^⊥[1]∗a has a finite projective
generator H by functorial finiteness (the two-term silting
correspondence). Put P=H⁰(H)∈a. An epimorphism H^m→Q
in this heart induces an epimorphism P^m→Q with kernel
in a. Indeed the kernel is the image of the degree-zero
cohomology of the heart kernel, by the cohomology sequence.

For any negative Y the pullback

    Ext¹(Q,Y) → Ext¹(P^m,Y)

is injective by Hom(a,Y)=0. In Ext¹(P,N) choose a basis of
the subspace killed by pushout along all maps of N to ℳ.
For each basis member take the coherent test measuring failure
of the extension property from N across its middle object.
These finitely many tests vanish on ℳ, so the least category
theorem gives one embedding into a negative splitting each
on pushout. Each pullback of one of the given extensions is
a tuple in this subspace. The injectivity proves the assertion.
