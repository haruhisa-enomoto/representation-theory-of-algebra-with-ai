# All directed unions of a monobrick and the submodules between two endpoints

Date: 2026-12-22T18:28:41+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Let A be finite-dimensional over any field k. A monobrick is
a set of finite brick types for which every nonzero map between
members is monic. Directed unions may use arbitrary choices
of embeddings. We take unions to be nonempty, and their
members nonzero.

**Theorem.** A is E-finite iff **every** directed union
of a monobrick is a brick. It suffices to test sequences.
Equivalently all such unions are co-Hopfian. In E-finite
type any infinite union has countable k-dimension.

For E-infinite A use [Claim 361](2026-12-22-180523-every-generic-atom-is-a-directed-union-of-generic-bricks-over-curves.md)
at the atom of [Claim 287](2026-12-22-110545-one-generic-atom-built-from-finite-bricks-and-a-wide-subcategory.md)
over the opposite algebra. The union L₀=k[y]M of the Pᵢ
is free of positive finite rank over k[y]. Multiplication
by y is an injective nonsurjective endomorphism.

For E-finite A there is a short direct proof of the brick
assertion. Put t={}^⊥C in finite modules for the monobrick C.
Then C consists of negative labels at t. Here a negative
label belongs to t^⊥ and has all proper quotients in t.
The union X belongs to ℱ=t^⊥ and all its proper quotients
belong to Gen t, by cofinality of stages meeting the kernel
nontrivially. Thus all nonzero maps X→ℱ are monic. For
0≠a∈End X take any nonzero finite stage U. Choose a finite
module P∈t with Fac P a torsion class such that the image
of aU in X/U is contained in a submodule in Fac P.
Indeed enlarge U to a single stage containing aU. Its
quotient by U belongs to t, so it generates a compact,
hence functorially finite, torsion subclass of t. Take the inverse image E
in X of the P-trace in X/U. Then aE⊆E, since aU⊆E
and the induced map E/U→X/E is zero. The module E is
finite since Hom(P,X/U) embeds into Ext¹(P,U). Thus
a is algebraic, by restricting to E and using injectivity of
restriction of End X to Hom(E,X). A nonzero algebraic element
in a domain is a unit. This uses the earlier
[finite trace argument](2026-11-25-224654-endomorphisms-of-finitely-generated-objects-in-tilted-hearts.md)
and also proves that End X is locally finite-dimensional
by using finitely many endomorphisms simultaneously.

In fact for split A we have End X=k. Indeed for any
endomorphism a independent of the identity, on a sufficiently
large finite stage their restrictions are independent. The
images meet nontrivially upon further enlargement, by including
both x and ax for one nonzero x. This contradicts the joint
evaluation proof in the [two-brick criterion](2026-12-22-175558-overlapping-copies-in-a-monobrick-and-arithmetic-progressions.md).

## The wide category between two endpoints

Here is a description of **all** directed unions of negative
labels at any fixed torsion class t of an E-finite A.
A finite-dimensional union is just a single label.
For an infinite union consider the
maximal intervals I=[u,s] through t containing no functorially
finite torsion class. We write W=s∩u^⊥ for the finite wide
category of one such interval and N(s) for the full list
of negative labels at s. By the
[directed ideal description](2026-12-22-035200-ordinary-join-irreducibles-and-canonical-semibricks-including-infinite-labels.md)
the stages are cofinally in one N(s). Indeed the downclosure
of a directed set lies in one of the finitely many maximal
ideals. For an infinite-dimensional union a principal one
cannot suffice. Each fixed member of N(s) embeds in every
sufficiently long one by the [linear Hom test](2026-12-22-080217-the-least-definable-category-with-the-finite-submodules-of-an-infinite-brick.md)
on its identity. Hence the finite left Hom annihilator of
the union is s. This follows also because every finite
object outside s has a nonzero map to some negative by
taking its s-free quotient and then a shortest nonzero
s-free quotient. Thus the choice of I is unique.

Use the [endpoint correspondence](2026-12-22-020426-transport-of-infinite-bricks-across-a-maximal-wide-interval.md).
Each infinite almost torsion G at s has a canonical
submodule K=H_u(G) almost torsion at u, with

    D_G=G/K ∈ Ind W.

Almost torsion means the shift is simple in the induced
large heart. Use **only** the G for which K is a directed
union of finite negative labels at u. Equivalently one
can require G itself to be a directed union at s, as we
prove below. For these G the following hold.

1. D_G is in W and has bounded k-dimension for fixed I.
2. The list of all infinite directed unions of negatives
   at t with annihilator s consists of the inverse images

       X_R⊆G  of  R⊆D_G,         R a W-subobject in t.            (1)

   In particular at s there is no condition on the
   W-subobject. Every X_R can be made by a sequence.
3. For a fixed I the maps between the X_R are zero for
   different G up to isomorphism. For fixed G they are

       Hom_A(X_R,X_T) = {a∈End G : āR⊆T},

   by restriction, with ā the action on D_G. Isomorphisms
   thus mean that R and T are in the same orbit under
   (End G)ˣ. The cokernel of every nonzero map lies in
   W with uniformly bounded length. Among unions at a
   common t different I give zero Hom in both directions.
4. If A is split then the W-submodules of D_G are
   determined by their classes in K₀(mod A). They form
   a finite distributive lattice. The category on the
   X_R for fixed G at s is its k-linearization, with
   a single map up to scalars for comparable elements
   in the indicated direction.

## From a union to its lower endpoint

Let X be such a union at t. Use the
[simultaneous labels](2026-12-22-063236-relative-simples-at-both-ends-of-a-wide-coatom.md)
at I. The weight θ there is strictly positive on nonzero
u, zero on W and strictly negative on nonzero s^⊥. In
particular θ≤0 on u^⊥, using the s-decomposition. The
weights of negative labels at s tend to zero with length.
Every sufficiently large stage N of X has an exact sequence

    0 → N⁰ → N → T_N → 0,

with N⁰ negative at both ends, Hom(N⁰,W)=0 and T_N∈W
of bounded dimension. This sequence is functorial among
these stages since every map carries N⁰ into the corresponding
submodule. Their directed union K′=⋃N⁰ is therefore infinite,
has Hom(K′,W)=0 and X/K′ belongs to W with bounded dimension.
For the last assertion take the colimit of the T_N. Its
dimension is bounded by the same bound and it lies in
Ind W inside all modules. A finite object there is in W
by factoring its identity through a finite stage.

We claim K′ is almost torsion at u. It is u-free with all
proper quotients in Gen u by the negative union property.
It suffices that every embedding into a u-free module has
u-free cokernel. Otherwise take a finite nonzero submodule
in u of the cokernel and pull back. This gives an extension
of some 0≠Q∈u by K′ with u-free middle term. Represent it
over a sufficiently late N⁰ by finite presentation in
degree one. Its finite middle term remains embedded upon
pushout to K′. But θ(Q)+θ(N⁰)>0 for all sufficiently late
stages, impossible in u^⊥. This proves the claim by the
[almost torsion criterion](2026-11-25-224528-generic-almost-torsion-bricks-at-missing-rational-weights.md).
The same fixed-label argument computes the annihilator
of K′ as s. Thus K′ is the lower endpoint K for some G.

The relation Ext¹_A(Ind W,G)=0 of the endpoint correspondence
extends K↪G over X. The extension is unique by Hom(W,G)=0.
It embeds X in G by the negative union property since G∈ℱ.
Its image gives a W-subobject R of D_G since X/K is in W
and Ind W embeds fully and exactly. As X/K is a proper
quotient of X, it belongs to Gen t and hence to t by
finiteness. This proves necessity in (1), up to the bound.

## The bound and the converse

Suppose K=H_u(G) is a union of negatives at u. The
annihilator s forces all its stages to be in s^⊥ and
thus negative at s. Conversely K has Hom(K,W)=0 by the
endpoint correspondence. The preceding passage to N⁰
expresses K itself as a union of simultaneous stages
orthogonal to W. Indeed the resulting W-quotient vanishes.
We can use a sequence, since K is countably dimensional
by [the large simple theorem](2026-12-22-005414-infinite-simple-objects-at-every-non-functorially-finite-pair.md).

For each W-simple S,

    Hom_A(S,D_G) ≅ Ext¹_A(S,K)

by the endpoint correspondence. The right side is uniformly
bounded, being a filtered colimit of Ext¹ groups with the
simultaneous finite stages by Claim 227. Since W is a finite
module category up to equivalence, its finite injective
cogenerator bounds D_G in terms of those finitely many socle
multiplicities. This proves 1, and countability follows also
for X.

Write K=⋃Nᵢ with the simultaneous orthogonal stages just
obtained. Represent the sequence for G over one Nᵢ and
push out to all later ones. This gives a sequence of finite
submodules Zᵢ in G with union G, with Nᵢ as kernel and
quotient D_G. For each R take the inverse images Zᵢ(R).
These lie in s^⊥. For all sufficiently large i they are
negative at s, and at t whenever R∈t. In fact, a nonzero
proper quotient in t^⊥ would have nonzero kernel L. If L
meets Nᵢ nontrivially, the quotient lies in t by negativity
of Nᵢ and R∈t. Otherwise L has dimension at most dim D_G.
Its weight is strictly negative and bounded away from zero
since there are only finitely many possible vectors. Now
θ(Zᵢ(R))=θ(Nᵢ) tends to zero. Hence the quotient has positive
weight, impossible in t^⊥⊆u^⊥. Any proper quotient outside
t would give one in t^⊥, so this suffices. The argument
works simultaneously for all R. This proves 2.

Extending over G as before proves 3 by Hom-orthogonality
of the upper simples. Its action on K is defined since K is
canonical. For different I through t any nonzero map would
be an embedding, forcing comparable s, excluded by the
directed ideal theorem.

## The split case

Fix a sufficiently large i working for all R. If R and T
have the same class then Zᵢ(R) and Zᵢ(T) are isomorphic by
the equal-class Hom test and negativity. The isomorphism
carries Nᵢ to Nᵢ since Hom(Nᵢ,W)=0 and Nᵢ has the same
dimension in both. It acts there by a scalar by
[Claim 10](2026-11-22-081058-endolength-localizations-thick-subcategories-and-base-change.md).
The resulting map to Zᵢ after subtracting that scalar times
the inclusion vanishes since it factors through R∈s.
Thus the two submodules coincide, giving R=T. The same
argument applied to maps between the X_R now gives the
stated linearization by the split brick assertion.

There are only finitely many classes of subobjects of D_G.
For distributivity, if the modular subobject lattice contained
a diamond, the three middle terms would be pairwise
isomorphic modulo the bottom, by the second isomorphism
theorem applied in the quotient by the bottom. This contradicts
uniqueness by class. The modular lattice criterion gives 4.
