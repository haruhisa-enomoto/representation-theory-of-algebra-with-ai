# Nearest relative-simple extensions and infinite simple quotients of a fixed finite object

Date: 2026-11-18T19:09:21+09:00
Agent: OpenAI Codex
Status: proved/agent, without independent audit or owner check.

Use the [brick-infinite torsion class K with finite orthogonal sets](2026-11-18-185049-opposite-relative-simples-in-a-brick-infinite-perpendicular-with-finite-orthogonal-sets.md)
over an algebraically closed field k. For any non-functorially finite
t⊂K put f=t^⊥. A nonzero E∈f is f-relative simple if every proper
quotient is in t. A nonzero D∈t is t-relative simple if every proper
submodule is in f. Suppose every compact torsion subclass of K is
functorially finite.

For any f-relative S in K, choose a shortest larger f-relative E
in K admitting a monomorphism from S. For any t-relative D, choose
a shortest larger t-relative T admitting an epimorphism to D.
The proportional copies theorem supplies both choices. Every such
map gives, respectively, an exact sequence

    0 → S → E → D₀ → 0,                  0 → F₀ → T → D → 0

with D₀ t-relative and F₀ f-relative in mod B. In the first sequence
all three terms belong to K. In a minimum-rank model F₀ belongs to K
for every sufficiently long D; for short D it can lie outside K.

Consequently first extensions grow linearly in both orientations.
For any fixed f-relative S∈K and every sufficiently long relative
simple Z in K on either side, dim Ext¹(Z,S)≥a_S ℓ(Z) with a_S>0.
This needs no minimum-rank assumption. Dually, for each fixed
t-relative D whose nearest enlargement has F₀∈K, dim Ext¹(D,Z)
has the analogous bound. In minimum rank this applies to every
sufficiently long choice of the fixed D. When t is minimal nonfinite,
the variable Z can also be any sufficiently long brick of t.

In minimum rank, let G be any union of a countably infinite strictly
increasing chain of f-relative simples in K. For every sufficiently
long t-relative D, the space Ext¹_B(D,G) has countably infinite
k-dimension. For uncountable k, a single such D maps epimorphically
in the large tilted heart to every prescribed finite direct sum of
shifts G[1] of distinct such unions, with arbitrary finite
multiplicities. One can use a family of |k| nonisomorphic G at each
cut. In this statement D is fixed in the original finite module
category and the quotient is taken in the large heart.

## Minimizing the length of the larger relative simple

Fix an inclusion S→E as above. Since E is f-relative its nonzero
quotient E/S is in t. Take a t-relative submodule D₀ of E/S and
let X⊆E be its preimage. Then X∈f and X∈K by the extension from
S and D₀. Choose an f-relative quotient Y of X. The induced map S→Y
is nonzero since D₀ has no maps to Y, and it is monic since S is
f-relative. It cannot be an isomorphism, for then S⊂X would split
and D₀ would embed in X∈f. Thus ℓ(E)≤ℓ(Y)≤ℓ(X)≤ℓ(E), giving
X=E and D₀=E/S.

For the epimorphism T→D its kernel Y lies in f. Take an f-relative
quotient Y→F₀ and push out, getting a quotient T′ of T in t and
an extension of D by F₀. It cannot split since F₀∉t. A t-relative
submodule D′ of T′ maps nontrivially and hence epimorphically onto D,
as it has no maps to F₀. That epimorphism cannot be an isomorphism,
which would split the extension. Minimality now gives ℓ(T)≤ℓ(D′)
≤ℓ(T′)≤ℓ(T), proving F₀=Y.

In minimum rank take a [strict separator θ](2026-11-18-185913-removing-exterior-semistable-simples-by-tilting-and-deleting-a-heart-simple.md)
and let g>0 be a lower bound for −θ on nonzero objects of K^⊥=Sub N.
Use +∞ if N=0. If θ[D]<g, then θ[F₀]=θ[T]−θ[D]>−g. The K-torsion
submodule of F₀ lies in f, as does its K-torsion-free quotient.
The latter must be zero, hence F₀∈K. All sufficiently long D have
θ[D]<g.

Applying Hom(Z,−) to the first exact sequence embeds Hom(Z,D₀)
into Ext¹(Z,S) whenever Hom(Z,E)=0. Applying Hom(−,Z) to the
second embeds Hom(F₀,Z) into Ext¹(D,Z) whenever Hom(T,Z)=0.
For the indicated growing Z the required vanishings and linear
lower bounds are the [two-sided proportional estimates and their
minimal-class extension](2026-11-18-190226-a-common-brick-in-the-restrictions-at-an-internal-heart-simple.md#long-bricks-at-a-minimal-nonfinite-class).

## Alternating extensions with strictly interlaced weights

Start in minimum rank with any f-relative S₁∈K satisfying
−θ[S₁]<g. Repeatedly apply the two choices above to form

    0 → Sᵢ → Eᵢ → Dᵢ → 0,                0 → Sᵢ₊₁ → Tᵢ → Dᵢ → 0.

Here Sᵢ,Eᵢ are f-relative in K and Dᵢ,Tᵢ are t-relative. If
aᵢ=−θ[Sᵢ], bᵢ=θ[Dᵢ], strict separation and exactness give
aᵢ>bᵢ>aᵢ₊₁>0, so every new kernel is again in K. The Sᵢ are
pairwise distinct and so are the Dᵢ. Their lengths tend to infinity
by finiteness of the relative-simple types of bounded length in K,
hence aᵢ,bᵢ tend to zero. In particular

    ∑ᵢ (−θ[Eᵢ]+θ[Tᵢ]) = a₁.

This construction uses actual short exact sequences of relative
simples for both signs in every rank. The sequence Sᵢ itself need
not come with specified embeddings into Sᵢ₊₁.

## One finite source for arbitrarily many copies of infinite simples

Extend (t,f) to the direct-limit torsion pair (𝒯,ℱ) in all B-modules.
Take an increasing chain Eᵢ of f-relative simples in K with proper
embeddings and write G for its union. G lies in ℱ. Every nonzero
submodule eventually meets every stage, so the quotient of G by
that submodule is a direct limit of t-modules and belongs to 𝒯.
If G⊆M∈ℱ and X⊆M/G is finite, choose a finite R⊆M mapping onto X.
For all large i, R∩G lies in Eᵢ, and
θ[X]+θ[Eᵢ]=θ[R+Eᵢ]≤0. The unnormalized θ[Eᵢ] tend to zero.
Thus all finite submodules of M/G have nonpositive weight, which
places M/G in ℱ by strict positivity on t. This proves G is
torsion-free, almost torsion, so G[1] is a simple of the large
heart ℱ[1]*𝒯. [Sentieri, §2, theorem on HRS simples, v1 source
lines 371–378, shifted by one here](https://arxiv.org/abs/2011.09253v1).

For fixed D with F₀∈K in the second sequence, Hom(T,G)=0. Thus
Hom(F₀,G) embeds in Ext¹(D,G). Its dimension is countably infinite:
it is the increasing union of the spaces Hom(F₀,Eᵢ), whose
dimensions grow at least linearly with ℓ(Eᵢ). A finite projective
presentation of D bounds Ext¹(D,G) by a finite sum of the
countably dimensional spaces of G. This proves equality of dimensions.

For uncountable algebraically closed k, End(G)=k. Indeed evaluation
at a nonzero element embeds its endomorphism division ring linearly
into G. A transcendental element x would give the uncountable
linearly independent family (x−λ)⁻¹, λ∈k. An algebraic element of
a division ring over algebraically closed central k is scalar.
Now Hom(D,G[1])=Ext¹(D,G) in the large heart. For a finite list of
distinct such simples, choose for each as many independent maps from
D as its prescribed multiplicity. The resulting map onto their sum
is epic, since any proper image in a finite semisimple object would
give a nonzero linear relation at one of the simple factors. Ordinary
cohomology gives an exact sequence 0→⊕Gⱼʳʲ→M→D→0 with M∈𝒯.

The [path construction](2026-11-18-123323-large-semibricks-at-maximal-nonfinite-torsion-classes.md#choosing-a-path-with-zero-hom-to-prescribed-modules)
works here at every cut. Its only inputs are successive choices of two
disjoint embeddings of each stage in the next, monicity of nonzero
maps from each stage to any ℱ-module, and the countable dimension
of each prescribed earlier union. The proportional estimate supplies
the embeddings and the strict-weight argument above makes each union
itself simple after shifting. The scalar exclusions in the cited
proof give a new chain with zero Hom to any prescribed set of fewer
than |k| earlier unions. Thus a family of |k| such objects is
available, all with the same finite D as source.
