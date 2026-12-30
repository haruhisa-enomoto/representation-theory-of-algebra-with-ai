# Quadratic radical endomorphism bounds on generating and cogenerating corners

Date: 2026-11-18T17:47:10+09:00
Agent: OpenAI Codex
Status: proved/agent, without independent audit or owner check.

Over an algebraically closed field k let A be finite-dimensional and
basic. Fix a generating corner C=uAu and a cogenerating corner D=vAv
and put P=vAu. In this note |X| denotes the k-dimension of a module;
for basic A this is its ordinary composition length. Write

    r(X) = dim rad End_C(uX) + dim rad End_D(vX).

**Theorem.** Suppose both C and D are brick-finite, and A has only
finitely many isomorphism classes of bricks of each ordinary vector.
There are c>0 and h such that every brick X generated at u, cogenerated
at v and of length ≥h satisfies r(X)≥c|X|². There is no finiteness
hypothesis on the indecomposable modules of either corner.

If u and v together cover all ordinary vertices, it suffices instead
that A has no infinite fixed-vector common-weight stable family, and
that each input brick X is stable at some integral weight, possibly
depending on X. In either version at least one restriction has
radical endomorphism dimension at least ½c|X|². There are only
finitely many pairs of vertex corners, so these bounds are uniform
over all such pairs with brick-finite corners in a fixed algebra.

## Orbits at a brick

Fix one brick X as in the statement and put Y=uX, Z=vX,
K(Y,Z)=Hom_D(P⊗_C Y,Z). The [induction-to-coinduction
description](2026-11-18-174659-hereditary-quiver-test-on-generating-and-cogenerating-corners.md#the-map-from-induction-to-coinduction)
realizes the admissible rows as a nonempty open subset of K(Y,Z).
Their isomorphisms are the action of Aut_C(Y)×Aut_D(Z). End is the
kernel of a linear map varying algebraically with the row, so the
brick locus is open. Each brick has stabilizer kˣ. There are only
finitely many possible ordinary A-vectors, since every image is a
quotient of the fixed induced module. Under brick-discreteness, the
nonempty open brick locus cannot be a finite union of smaller
dimensional orbits, all of which have the same dimension. Therefore

    dim End_C(Y) + dim End_D(Z) − dim K(Y,Z) = 1.                 (1)

For the stable variant, if u and v together cover the vertices then
the ranks of the induced-to-coinduced map at every vertex are fixed
by Y and Z throughout the admissible open. Its images form algebraic
families in local bases. For any θ stabilizing X, θ-stability thus
gives a nonempty open locus there. Finiteness of isomorphism classes
of that vector at that weight again implies (1).

## Passing from arbitrary indecomposables to two finite lists

Suppose there are bricks Xₙ of length dₙ→∞ with r(Xₙ)/dₙ²→0.
Decompose Y=uXₙ=Y₀⊕Y₁ into its brick and nonbrick indecomposable
summands respectively, with their full multiplicities. If the
nonbrick types have multiplicities mₛ, each of their endomorphism
rings has nonzero radical, so

    Σ mₛ² ≤ dim rad End_C(Y₁) ≤ dim rad End_C(Y).
    dim End_C(Y₁) = Σ mₛ² + dim rad End_C(Y₁) ≤ 2r(Xₙ).

The restriction of the radical to a direct summand here is the
radical of its endomorphism ring, by the Krull–Schmidt description.
The uniform endomorphism bound on a brick-finite category gives
dim End_C(Y₁)≥c_C|Y₁|², so |Y₁|=o(dₙ). The same argument on D gives
Z=vXₙ=Z₀⊕Z₁ with |Z₁|=o(dₙ). [Uniform Hom bounds on brick-finite
algebras](2026-11-18-122129-uniform-hom-bounds-characterize-brick-finiteness.md).

The brick types in Y₀ and Z₀ range over finite lists. Pass to a
subsequence on which every multiplicity divided by dₙ converges,
and retain just the labels of positive limit. The remaining ordinary
length is o(dₙ). The retained lists Lᵢ on C and Rⱼ on D are separately
semibricks: a nonzero Hom between two distinct retained summand
types contributes the product of their multiplicities to the radical,
contradicting r(Xₙ)=o(dₙ²). Write aᵢ,bⱼ for the limits, and Y′,Z′
for the sums on the retained labels. Neither side is empty, as
generation and cogeneration imply dₙ≤dim(A)|Y| and dₙ≤dim(A)|Z|.

## The nonpositive point and the families it forces

The point (a,b) belongs to the [rational cone for the two retained
lists](2026-11-18-174659-hereditary-quiver-test-on-generating-and-cogenerating-corners.md#the-quiver-and-the-cone-of-admissible-multiplicities).
Indeed fix k-subspaces Uᵢ⊆Lᵢ and test the injective adjoint column
on the sum of Uᵢ tensored with their multiplicity spaces. The
images in Hom_D(P,Z′) are bounded by the right side of the column
inequality at those multiplicities. The discarded targets contribute
at most (dim P)|Z/Z′|=o(dₙ) extra dimensions, where Z/Z′ denotes
the discarded direct summand. Divide by dₙ and take the limit.
For any Vⱼ⊆Rⱼ*, apply the same argument to the injective dual
row on the retained target covectors. The discarded source contributes
at most (dim P)|Y/Y′|=o(dₙ). This proves both cone inequalities.

For any corner modules H,T one has dim K(H,T)≤(dim P)|H||T|.
By additivity in the two variables this gives
dim K(Y,Z)−dim K(Y′,Z′)=o(dₙ²). Also
dim End_C(Y)=Σ mₛ²+dim rad End_C(Y), now over all summand types.
The contribution to Σ mₛ² from discarded types is at most the
square of their total length and hence o(dₙ²). The analogous
statements hold for Z. Dividing (1) by dₙ² yields

    q(a,b) = Σᵢ aᵢ² + Σⱼ bⱼ² − Σⱼ,ᵢ dim K(Lᵢ,Rⱼ) aᵢbⱼ = 0.

This nonzero point in the rational cone produces an infinite
fixed-vector semibrick in mod A. In fact the retained lists are
jointly stable with independent classes on their brick-finite
corners, so the family is stable at one ambient integral weight.
Both consequences follow from the [hereditary quiver
test](2026-11-18-174659-hereditary-quiver-test-on-generating-and-cogenerating-corners.md#finiteness-and-the-fixed-vector-semibrick). This
contradicts either hypothesis and proves the positive lower bound.

For fixed finite lists of arbitrary indecomposables on corners which
need not be brick-finite, the same proof gives the quadratic bound
under brick-discreteness on all sufficiently large bricks whose
restrictions are sums from those lists. Indeed a retained nonbrick
type of positive normalized multiplicity would by itself contribute
a positive quadratic term to r. All remaining discarded types belong
to finite lists, so their total length is o(dₙ) directly. The
nonzero limiting point produces a fixed-vector family as before;
here an ambient stability weight need not exist.

## Nonsimple bricks

For a nonsimple brick its ordinary top and socle have disjoint
simple supports: a common simple would give a nonzero noninvertible
endomorphism through it. Choose u supporting the top and v its
complement supporting the socle. Then X is generated at u and
cogenerated at v. Both corners are proper. In a minimum-rank
Demonet counterexample all proper corners are brick-finite by
E-finite descent and rank minimality. Thus every sufficiently large
individually stable brick there has quadratic radical endomorphisms
on at least one side of **every** such partition. This includes
any distribution of vertices absent from both its top and socle.
[Corner descent](2026-11-18-174058-stable-brick-families-over-self-extensions-of-a-corner-brick.md#the-two-simple-objects)
and [the characterization by stable families](2026-11-18-113801-missing-g-vectors-and-stable-bricks-over-arbitrary-fields.md).
