# Bounded semistable submodules and extension-free lifts of relative simples

Date: 2026-11-18T18:58:27+09:00
Agent: OpenAI Codex
Status: proved/agent, without independent audit or owner check.

Let K be a functorially finite torsion class in finite left B-modules
over an algebraically closed field. Write K^⊥=Sub N for a finite
cogenerator N. Assume each brick of K has only finitely many bricks
in K orthogonal to it on both sides. Fix a non-functorially finite
t⊂K with f=t^⊥ and a nonzero weak separator θ. Assume that t=T_θ,
W_θ∩K=0, every integral weight nonpositive on submodules of N is
covered, and the unnormalized θ-values on the relative simples
in K of growing length tend to zero on both sides. These properties
hold in the [minimum-rank model](2026-11-18-185351-covered-stability-walls-and-strict-separation-in-a-minimum-rank-perpendicular-model.md).
Write W=W_θ. Its objects have weight zero and all their submodules
have nonpositive weight. Ordinary length is denoted by ℓ.

Every sufficiently long t-relative simple D has a quotient D₀ and
an epimorphism D₁→D with the following properties. Both D₀,D₁ are
t-relative simples of weight θ[D]. The kernels belong to W and
have length bounded independently of D. One has

    Hom_B(W,D₀)=0,                  Ext¹_B(D₁,W)=0.

For any sufficiently large relative simple Z on either side in K
and epimorphism Z→D₁, the ordinary kernel belongs to K∩f. The same
is true for arbitrarily many copies of the chosen quotient, with
the permitted multiplicity tending to infinity as θ[D] tends to zero.

## The weight-zero category

Every θ-stable brick S lies outside K and embeds in N. Indeed a
nonzero map to N is monic since a proper nonzero quotient of S has
strictly positive weight. Its image lies in the largest θ-semistable
submodule of N. There are only finitely many stable isomorphism
types, all in K^⊥. Each is f-relative, as all its proper quotients
are in T_θ=t. The category W is their extension closure.

Their ordinary vectors are independent and W is equivalent to a
finite-dimensional module category. Take a rational weight near θ
in the intersection of their linear annihilators with the closed
cone C_N of weights nonpositive on submodules of N. Such points are
dense by rational polyhedrality. Near enough to θ all the indicated
strict submodule signs persist. Scaling this weight to an integral
one gives a covered point, and each chosen S is simple in its
semistable category. That category is a two-term reduction. Its
simple classes are independent in the ambient group, by extension
to the simple basis of a two-term heart. The Serre subcategory on
the specified simples is W and is equivalent to modules over a
quotient of the finite reduction algebra. In particular it has a
finite injective cogenerator J consisting of one injective envelope
per simple. For W=0 take J=0. [Numerical reduction](https://arxiv.org/abs/1905.02180v2),
[simple-minded classes of a covered semibrick](2026-11-18-182758-stable-brick-families-from-equal-composition-classes-and-one-way-zero-hom.md).

## At most one independent embedding of each exterior simple

For every simple S of W and t-relative simple D with ℓ(D)>ℓ(S),
we have dim Hom_B(S,D)≤1. Otherwise choose a nonzero u:S→D. It
is monic by relative simplicity and Hom(D,S)=0. If pushout by u
were injective on Ext¹(D,S), the [morphism-pencil theorem](2026-09-05-115621-morphism-pencils-and-yoneda-injectivity.md)
would give an infinite common-vector semibrick of quotients of D.
Those quotients are in K, contradicting finite orthogonal sets.
There is therefore a nonsplit extension 0→S→Z→D→0 killed by this
pushout. Its middle is in t or f by the [elementary extension
dichotomy](2026-11-18-165624-the-side-of-an-extension-between-relative-simples.md#nonsplit-extensions-belong-to-one-side).
Here θ[Z]=θ[D]>0 forces Z∈t.

Let p:Z→D be the given quotient. The vanishing of the pushout lifts
u to a map b:Z→D independent of p. Every nonzero map in their pencil
is epic since Z∈t and D is t-relative. Each kernel has class [S]
and belongs to f. For a map other than a multiple of p, its restriction
to S is monic, so p embeds its kernel as a proper submodule of D.
The kernel has weight zero and is therefore in W. The independence of
the W-simple classes forces it to be isomorphic to S. The dual of
the [degree argument for a line of embeddings with fixed brick
quotient](2026-11-18-165012-unique-extensions-between-relative-simples-and-the-limit-of-unfaithful-enlargements.md#a-projective-line-of-embeddings-with-a-single-brick-quotient)
now gives [D]=m[S] for a positive integer m. This contradicts θ[D]>0.

It follows that every W-submodule of such a D, once its length exceeds
the lengths of all W-simples, embeds in J inside W. Each simple has
multiplicity at most one in its intrinsic socle. Thus every W-submodule
has ordinary length at most c=ℓ(J). For ℓ(D)>2c the sum of two
W-submodules is proper and lies in f. Its weight is the negative of
the weight of their intersection, hence is nonnegative. Membership
in f makes the weight zero. The sum is then in W. There is consequently
a largest W-submodule V of D.

The quotient D₀=D/V is t-relative. A nonzero torsion submodule of a
proper submodule of D₀ would lift to a proper submodule of D of
strictly positive weight, which is impossible. Also Hom(W,D₀)=0.
For a simple S of W, a nonzero map S→D₀ must be monic once ℓ(D₀)
exceeds every ℓ(S). This holds for all sufficiently long D since
ℓ(V)≤c. The inverse image of S would give a larger W-submodule of D.
For an arbitrary W-source, induct on a filtration by its simples.

## Enlarging the top and controlling ordinary kernels

Let m be the smallest θ-value of a proper nonzero quotient of any
W-simple, using +∞ if there are no such quotients. It is positive
because the list of vectors is finite and all the quotients lie in t.
For a t-relative C with 0<θ[C]<m, every nonsplit extension of C by
a W-simple S has t-relative middle Z. The extension dichotomy puts Z
in t. Any nonzero torsion submodule T of Z maps onto C, and its
intersection with S cannot be zero without splitting the extension.
If T were proper, Z/T would be a proper nonzero quotient of S of
weight θ[C]−θ[T]<m. This is impossible. Hence all proper submodules
of Z are in f.

Start with sufficiently long D, so 0<θ[D]<m. While a nonsplit extension
by a W-simple exists, pass to its middle. Each step keeps the weight
fixed, preserves t-relative simplicity and adds to a W-submodule that
is the kernel over the original D. This kernel always has length at
most c by the socle bound. Termination yields D₁ with Ext¹(D₁,S)=0
for every W-simple and thus Ext¹(D₁,W)=0 by filtrations. An f-relative
E∈K orthogonal to D is orthogonal to D₁ as well, since E has no maps
to the exterior kernel and D₁∈t.

Let g>0 be the least absolute value of a strictly negative weight of
a submodule of N, or +∞ if there is none. Each object of Sub N has
weight zero or at most −g. Filter a submodule of a finite power of N
by the kernels of projections onto successive coordinates; the
successive factors are submodules of N. For a relative simple
Z∈K on either side consider an epimorphism Z→D₁ˢ with nonzero kernel L.
All proper submodules of Z are in f if Z is t-relative, and they
are in f by submodule closure if Z is f-relative. Thus L∈f. If

    s θ[D] − θ[Z] < g,

the K-torsion-free quotient of L has weight zero. Indeed both it and
the K-torsion submodule of L lie in f: the latter is a submodule of L
and the former lies in Sub N⊂f. The total weight exceeds −g.
Consequently this quotient L′ is in W. Every map Z→L′ is zero since
Z∈K, and Ext¹(D₁ˢ,L′)=0. The quotient map L→L′ must therefore vanish
by the long exact sequence. This proves L∈K∩f. In particular the
test applies for fixed s when D is sufficiently long and then Z has
sufficiently small absolute weight. For any prescribed sequence of
multiplicities one may first take successively smaller θ[D] and then
choose Z with those copies as quotient, by [two-sided proportional
quotients](2026-11-18-185049-opposite-relative-simples-in-a-brick-infinite-perpendicular-with-finite-orthogonal-sets.md).

Suppose also that copies Eʳ of a fixed f-relative simple E∈K
orthogonal to D are embedded in Z. They lie in L and the actual
middle module M=L/Eʳ is now in K. If T=tM and F=M/T, the preimage
of T in L belongs to f and the quotient of Z by that preimage
belongs to t. The latter is a nonzero quotient of a t-object or a
proper quotient of an f-relative simple. Hence

    0 ≤ θ[T] ≤ r(−θ[E]),          0 ≤ −θ[F] ≤ s θ[D].

This bounds both sides separately for every choice of the embedding
and surjection. For fixed Z,r,s, the middle modules for all these
choices have the same ordinary vector in K. Establishing zero Hom
between two of them would give a finite witness.
