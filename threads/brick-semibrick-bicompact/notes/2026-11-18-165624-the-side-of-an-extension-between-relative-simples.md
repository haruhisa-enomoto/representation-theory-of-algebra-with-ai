# The side of an extension between relative simples

Date: 2026-11-18T16:56:24+09:00
Agent: OpenAI Codex
Status: proved/agent, without independent audit or owner check.

Let (t,f) be a torsion pair in finite-dimensional modules over an algebra
A over an algebraically closed field. Let E be a relative simple in f
and D a relative simple in t. Thus every proper quotient of E is in t,
and every proper submodule of D is in f. Write ℓ for composition length.

## Nonsplit extensions belong to one side

Every nonsplit extension 0→E→Z→D→0 has middle term in t or in f.
Indeed a nonzero torsion submodule Y of Z maps onto D, because its
image is a torsion submodule of D and it cannot be contained in E.
If Y∩E=0 the extension splits. Otherwise Z/Y is a proper quotient
of E, hence is in t, which puts Z in t.

If A is brick-discrete, all the nonsplit extensions of this particular
D by E have their middle terms on the same side. For any fixed vector,
membership in t and in f are open conditions on the module variety.
A module outside t has a nonzero map to a relative simple of f of
length at most its own, by taking a least-length nonzero f-quotient.
Dually a module outside f admits a map from a relative simple of t
of bounded length. There are only finitely many such bricks at bounded
length, so both open conditions follow from semicontinuity of Hom.
Choose a linear section from Ext¹(D,E) into the space of extension
cocycles. It gives an algebraic family of middle terms. The punctured
extension space, when nonempty, is irreducible and is covered by the
two disjoint open membership loci.

## A pencil of maps determines which side

Suppose every wide subcategory of mod A is functorially finite and
dim Hom(E,D)≥2. Then Ext¹(D,E)≠0, and

    ℓ(E)<ℓ(D)  implies all nonsplit extensions of D by E are in f,
    ℓ(D)<ℓ(E)  implies all nonsplit extensions of D by E are in t.

Lengths cannot agree since every nonzero E→D is monic or epic and the
two objects belong to different sides. Consider the first case. Every
nonzero E→D is then monic. Since A is brick-discrete, the
[hyperplane argument for embeddings and extensions](2026-11-18-163943-hyperplanes-of-embeddings-and-extensions-and-the-socle-of-the-auslander-reiten-translate.md)
gives Ext¹(D,E)≠0. For every nonzero z there is a nonzero u:E→D with
u₍*₎z=0. In fact the pushout pairing either has a nonzero radical in
Hom(E,D) or takes values in a line, and dim Hom(E,D)≥2.

Suppose the middle term Z of z were in t. Lifting u gives a map
b:Z→D linearly independent of the given quotient p. Every nonzero
map in their pencil is epic, by relative simplicity of D. Its kernel
K has vector [E] and lies in f. For a scalar multiple of p this is
immediate. Otherwise the restriction to E is a nonzero multiple of
the monomorphism u, so p embeds K as a proper submodule of D since
ℓ(K)=ℓ(E)<ℓ(D). Under all-wide approximation the equal vectors of E
and K ensure Hom(E,K)≠0. This map is monic and hence an isomorphism.
The pencil therefore consists entirely of epimorphisms with kernel
isomorphic to E. The dual of the [degree argument for a projective
line of embeddings](2026-11-18-165012-unique-extensions-between-relative-simples-and-the-limit-of-unfaithful-enlargements.md#a-projective-line-of-embeddings-with-a-single-brick-quotient)
gives [D]=m[E] for a positive integer m. This contradicts
Hom(D,Eᵐ)=0 at equal nonzero vectors. The dichotomy puts Z in f.
Applying the result to the vector-space dual torsion pair over the
opposite algebra gives the second case.

In the first case, for every T∈t and any nonzero x:T→D, pullback
x*:Ext¹(D,E)→Ext¹(T,E) is injective. Otherwise x lifts to a nonzero
map from T into a nonsplit middle term in f. If Hom(T,D)≠0, this gives

    dim Ext¹(T,E) ≥ dim Hom(T,D) + dim Ext¹(D,E) − 1.

Indeed the kernel of the combined bilinear map on the tensor product
contains no rank-one tensors. In projective space it is disjoint from
the Segre variety, whose dimension is the sum of the two vector-space
dimensions minus two. The dual estimate in the second case is
dim Ext¹(D,C)≥dim Hom(E,C)+dim Ext¹(D,E)−1 whenever C∈f receives E.

## Weights at a non-functorially finite torsion class

In a brick-infinite all-wide algebra take t maximal among non-functorially
finite torsion classes. For every fixed f-relative simple E, the
first case of the pencil theorem holds for every sufficiently large
t-relative simple D, by the [proportional embeddings](2026-11-18-123323-large-semibricks-at-maximal-nonfinite-torsion-classes.md#embeddings-of-finite-relative-simples).
For a real weight θ nonnegative on t and nonpositive on f this gives

    0 ≤ θ[D] ≤ −θ[E]                 for all sufficiently large D.

This is an absolute bound, before dividing by dimension. Such a
nonzero weakly separating weight exists: every finite list of objects
in t generates a functorially finite torsion subclass of t. Its
chamber weight strictly separates the list from f. The corresponding
closed hemispheres on the unit sphere have the finite intersection
property.

Suppose the torsion pair also has the dual proportional quotient
property: every fixed t-relative simple D is a quotient with
proportional multiplicity of every sufficiently large f-relative
simple E. Then θ tends to zero on all relative simples of either side
as their lengths tend to infinity. To prove it, form a chain of
[shortest strict enlargements](2026-11-18-165012-unique-extensions-between-relative-simples-and-the-limit-of-unfaithful-enlargements.md#chains-and-compact-torsion-subclasses)
E₁⊂E₂⊂⋯ with t-relative simple successive quotients Dⱼ. The
nonnegative numbers θ[Dⱼ] have partial sums at most −θ[E₁], so
inf_D θ[D]=0. Applying the dual pencil theorem to fixed D and large E
gives 0≤−θ[E]≤θ[D], hence convergence on all f-relative simples.
Their values approach zero, so the original pencil theorem gives
convergence on all t-relative simples. The argument only needs both
proportional properties and existence of the shortest-enlargement chain.
They hold at every non-functorially finite torsion class of a least
rank-three all-wide counterexample, by the
[rank-three interpolation theorem](2026-11-18-123323-large-semibricks-at-maximal-nonfinite-torsion-classes.md#rank-three).

There are concrete consequences when θ is strictly positive on nonzero
t-objects and strictly negative on nonzero f-objects, as at the missing
ray of a least rank-three counterexample. Fix a nonzero torsion subclass
t₀=Fac P⊆t. Among the finitely many vectors of nonzero quotients of P
let m₀ be the minimum θ-value. Every nonzero object of t₀ has value
at least m₀>0: it contains the nonzero image of a map from P and its
quotient by this image is still in t. For any embedding Eʰ→C with C∈f,
if the quotient contains a nonzero t₀-submodule D then

    h (−θ[E]) ≥ θ[D] ≥ m₀.

Indeed the preimage of D belongs to f. This also bounds the matrix
rank of the connecting tensor of every nonzero map from P into the
quotient: it lifts after removing exactly that many copies, and its
nonzero lifted image belongs to t₀. Thus every sufficiently large
f-relative simple E admits no t₀ enlargement even after removing any
fixed number of copies in any torsion-free module. If
(−θ[E]) dim Ext¹(P,E)<m₀, the same exclusion holds for every number
of copies, by the [exact rank bound](2026-11-18-165339-torsion-submodules-after-removing-several-copies-of-a-relative-simple.md#the-fewest-copies-needed-for-a-specified-map).
In particular it holds eventually on any sequence with
ℓ(E)(−θ[E]) tending to zero, since P is fixed and a finite projective
presentation bounds dim Ext¹(P,E) by a constant times ℓ(E).

If Eᵢ∈f and Dᵢ∈t are relative simples on this torsion pair and both
lengths tend to infinity, then for any fixed positive integers p,q
the distance between p[Dᵢ] and q[Eᵢ] tends to infinity in the
ordinary composition lattice. Otherwise some difference vector v
would occur on an infinite subsequence. On that subsequence θ[v]
would be strictly positive and tend to zero, which is impossible.
These restrictions allow dimension vectors that approach the
irrational separating hyperplane with unbounded differences.

## Direct limits of successive extensions in rank three

At such a strictly separated two-sided pair, every increasing union
G of a chain of f-relative simples with unbounded lengths is
torsion-free, almost torsion in the large torsion pair (T,F) obtained
by direct limits. Indeed G∈F. A nonzero submodule eventually meets
each term Eⱼ nontrivially, so the quotient of G by that submodule
is a direct limit of t-objects. If G embeds in M∈F and N is a finite
submodule of M/G, choose a finite R⊂M mapping onto N. For large j
the finite intersection R∩G lies in Eⱼ. Since R+Eⱼ lies in f,

    θ[N]+θ[Eⱼ] = θ[R+Eⱼ] ≤ 0.

The convergence gives θ[N]≤0 for every finite N⊂M/G. Under strict
separation each finite N then belongs to f if all its submodules
have nonpositive weight: a nonzero torsion submodule would have
positive weight. Thus M/G∈F. These are the almost torsion conditions.
Such modules are simple objects in the large tilted heart. The
[earlier direct-limit construction](2026-11-18-123323-large-semibricks-at-maximal-nonfinite-torsion-classes.md#rank-three)
selected a chain approaching weight zero; the convergence here gives
the conclusion for every increasing chain of relative simples.

In a least rank-three counterexample, over any algebraically closed
field, there are a finite f-relative simple E, arbitrarily large
f-relative simples C, and a projective line of embeddings E→C on
which all but finitely many directions fail to factor through any
inclusion E→F of f-relative simples with t-relative simple quotient.
The same pencil persists in an increasing union H of such C.

To prove this, take any increasing unbounded chain defining H as
above. It contains every finite f-relative simple by proportional
embeddings. Write Δ=End_A(H), a division ring since H is almost
torsion. H has infinite dimension over Δ because a
[generic brick would violate all-wide approximation](2026-11-18-115428-infinite-bricks-and-real-separating-weights.md#a-finite-witness-from-a-generic-brick).
For some ordinary simple S in its socle, Hom(S,H) has infinite
dimension over Δ acting by postcomposition. Otherwise the socle would
have finite Δ-dimension. With J=rad A and Hₗ annihilated by Jˡ,
evaluation at a k-basis of J embeds Hₗ₊₁/Hₗ into a finite sum of
copies of Hₗ/Hₗ₋₁, Δ-linearly. Nilpotence of J would then make H
finite-dimensional over Δ.

Start with the k-plane spanned by two Δ-independent maps S→H. For
the current f-relative simple E and plane W⊆Hom(E,H), there are
only finitely many possible inclusions i:E→F up to scalar and
isomorphism when F/E is t-relative simple. This follows from the
length bound using proportional embeddings and the uniqueness of
the extension. Each restriction Hom(F,H)→Hom(E,H) is injective
since Hom(F/E,H)=0. If the images cover W, one of them contains W
because k is infinite. Lift the two selected maps uniquely along
that arrow. If this continued indefinitely, the resulting increasing
chain would have almost torsion union G and the two compatible maps
G→H would be Δ-independent by their restrictions to S. Between two
simple objects of the large heart, Hom has dimension at most one
over the endomorphism ring of the target. Thus the process reaches
an E for which each successor image meets W in at most a line.
Their finite union misses all but finitely many points of ℙ(W).
The images of a basis of W lie in one finite stage C of the original
chain H. Any factorization there or in a later stage would also give
one in H. This proves the asserted finite pencil.

There is also a cardinal bound. Finite brick types form a countable
set and the arrows just used are unique up to scalar for their two
endpoints. Hence the chains of these arrows have at most continuum
many direct limits up to isomorphism. For |k| larger than the
continuum, the [large semibrick construction](2026-11-18-123323-large-semibricks-at-maximal-nonfinite-torsion-classes.md#choosing-a-path-with-zero-hom-to-prescribed-modules)
gives |k| pairwise distinct almost torsion H. All but at most continuum
many have zero Hom from every direct limit of the indicated arrows.

There is always an inclusion across which some embedding of a
prescribed E extends into any of these H. More precisely, minimize
the length of a nonzero torsion submodule D of H/uE over all
embeddings u:E→H. Such finite submodules exist since the nonzero proper
quotient belongs to T and is generated by its finite torsion
submodules. A minimizing D is a t-relative simple. Its inverse
image Z∈f is actually an f-relative simple. For every nonzero map
g:Z→H the restriction v to E is nonzero and monic. The induced image
in H/vE is a quotient of D, and is nonzero because otherwise g would
retract the nonsplit extension onto E. By minimality that image has
length ℓ(D), hence g is monic. If a proper quotient of Z were outside
t it would map onto a finite f-relative simple, which embeds in H.
This would give a nonmonic nonzero map Z→H. Thus Z is f-relative.
For the E and plane above, all but finitely many directions are
excluded from this global minimum.

There is a uniform finite version. Fix E and an integer c≥0. In a
sufficiently large f-relative simple C minimize the same length
using embeddings from any subspace of Hom(E,C) of codimension c.
Then every minimizing inverse image Z is f-relative simple. The
[linear-condition bound](2026-11-18-165012-unique-extensions-between-relative-simples-and-the-limit-of-unfaithful-enlargements.md#finding-an-actual-submodule-inside-a-prescribed-larger-relative-simple)
bounds ℓ(D), hence ℓ(Z), solely in terms of E and c. If Z has a
proper f-relative quotient R, its restriction on E is monic and R/E
belongs to t. The possible R form a finite list by the length bound.
For large C, dim Hom(R,C)>c for every R on the list, by proportional
embeddings. Restriction to E injects this space into Hom(E,C) since
Hom(R/E,C)=0. Some nonzero restriction therefore meets the prescribed
subspace. The resulting map Z→R→C is nonmonic; its image modulo E is
a nonzero torsion quotient of D of smaller length. This contradicts
minimality. Thus these minimizing Z are among the finite list of
actual relative-simple successors of E, independently of c once C is
sufficiently large for that c. This finite statement only requires t
maximal non-functorially finite and the all-wide hypothesis.

## An unfaithful brick shared by two unbounded endpoints

For a fixed brick-finite algebra B, let Xᵢ,Yᵢ be sequences with both
lengths tending to infinity and dim Hom_B(Yᵢ,Xᵢ)≥c ℓ(Yᵢ)ℓ(Xᵢ), c>0.
After passage to a subsequence there is one brick W, constants a,b>0,
epimorphisms Yᵢ→Wʳⁱ and monomorphisms Wˢⁱ→Xᵢ, with
rᵢ≥a ℓ(Yᵢ) and sᵢ≥b ℓ(Xᵢ). Equality of the vectors is unnecessary
under this Hom assumption.

For a proof, pass to limits along the finite list of bricks of B,
normalizing Hom(W,Xᵢ) by ℓ(Xᵢ) and Hom(Yᵢ,W) by ℓ(Yᵢ). Let t' be
generated by the bricks with zero incoming limit. Every brick in t'
has zero incoming limit, using a filtration by quotients of sums of
the generators. If every brick in f'=(t')⊥ also had zero outgoing
limit, a finite cogenerator J of f' would give
ℓ(Yᵢ/t'Yᵢ)≤ℓ(J) dim Hom(Yᵢ,J)=o(ℓ(Yᵢ)). Here J is filtered by
f'-bricks. Filtering t'Yᵢ by t'-bricks bounds dim Hom(t'Yᵢ,Xᵢ) by
ℓ(Yᵢ) times the largest incoming dimension on that finite list,
which is o(ℓ(Xᵢ)). The exact sequence for Yᵢ now contradicts the
lower bound on Hom. Work over the basic algebra when bounding Hom by
the product of lengths.

Choose a shortest f'-brick W with positive outgoing limit. Every
proper submodule has outgoing dimension o(ℓ(Yᵢ)), uniformly by its
brick filtration. In the incidence of maps to W and proper submodules
containing their images, the parameter spaces of submodules have
bounded dimension. Thus a linear subspace of maps of dimension
proportional to ℓ(Yᵢ) consists off zero of epimorphisms. The
[simultaneous-copy argument](2026-11-18-124136-common-brick-multiplicities-and-extensions-with-projectives.md#a-common-brick-over-brick-finite-algebras)
gives Yᵢ→Wʳⁱ as asserted. Every proper quotient of W belongs to t',
or it would have a shorter f'-brick quotient with positive outgoing
limit. W itself has positive incoming limit since it is outside t'.
The proper quotients have incoming dimension o(ℓ(Xᵢ)), uniformly
again, so the dual incidence and simultaneous-copy arguments give
the asserted embeddings of W.

Now take a least brick-infinite all-wide algebra A, a regular left
socle label S=Sⱼ in f, and sequences of relative simples Eᵢ∈f,
Dᵢ∈t of lengths tending to infinity with dim Ext¹(Dᵢ,Eᵢ)=1. Such
sequences occur along shortest enlargements. Put I=eⱼ soc(_A A),
B=A/I, Xᵢ=Eᵢ/soc_S Eᵢ, Yᵢ=Dᵢ/IDᵢ, and hᵢ=dim Hom(S,Eᵢ).
Both modules are over the brick-finite algebra B. Since Hom(Dᵢ,Eᵢ)=0,
the connecting map gives

    dim Hom_B(Yᵢ,Xᵢ) ≥ hᵢ dim Ext¹_A(Dᵢ,S) − 1.

The regular socle [action and extension bounds](2026-11-18-164213-the-injective-trace-of-the-translate-and-maps-from-large-bricks.md#the-two-radicals-at-each-regular-socle-label)
make the right side at least a positive multiple of ℓ(Eᵢ)ℓ(Dᵢ) for
large i. Thus ℓ(Xᵢ) and ℓ(Yᵢ) are also proportional to those
respective lengths. The common brick W is a quotient of Dᵢ and lies
in t. Its embedding in Xᵢ, together with Hom(W,Eᵢ)=Hom(W,S)=0,
gives dim Ext¹_A(W,S)=1 by [isotypic socle
descent](2026-11-18-164357-brick-quotients-by-repeated-socle-simples-force-a-family.md#bricks-that-embed-after-deleting-a-simple-type).
Let W̃ be the unique nonsplit extension of W by S. It is a brick
in f and its sᵢ copies embed jointly in Eᵢ. In particular,

    Dᵢ → Wʳⁱ onto,        W̃ˢⁱ → Eᵢ monic,
    rᵢ ≥ a' ℓ(Dᵢ),         sᵢ ≥ b' ℓ(Eᵢ)

for some positive constants on the subsequence. The two copies are
carried by opposite endpoints of the successive extension. These
conditions still allow faithful successive endpoints of unbounded
length with dim Hom(Eᵢ,Dᵢ)≤1.
