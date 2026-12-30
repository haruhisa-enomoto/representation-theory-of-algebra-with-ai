# Brick quotients by repeated socle simples force a family

Date: 2026-11-18T16:43:57+09:00
Agent: OpenAI Codex
Status: proved/agent, without independent audit or owner check.

Let A be finite dimensional over an algebraically closed field of any
characteristic. Let B be a brick, S an ordinary simple, and U the sum
of all simple submodules of B isomorphic to S. Suppose U≅Sʰ with h≥2.
If Q=B/U is a brick, there is an infinite family of pairwise
Hom-orthogonal bricks of one ordinary composition vector

    [B]−j[S],                  0≤j≤[B:S].                            (1)

The construction uses a nonempty open subset of a Grassmannian. It also
works in any wide subcategory of mod A with S one of its intrinsic
simples and U calculated there. In that version (1) is an equality
of ordinary vectors with j nonnegative and bounded by the multiplicity
of S in a relative composition series of B.

## Varying the socle and descending

Since B is a nonsimple brick, Hom(B,S)=Hom(Q,S)=0. A nonzero map B→S
followed by inclusion would be a nonzero noninvertible endomorphism.
Write V=Ext¹(Q,S), H=Hom(S,Q), W=Ext¹(S,S), and use the bilinear
pullback P(u,z)=u* z with values in W. The extension with middle term
B gives h independent coordinates in V. Independence follows by applying
Hom(−,S) to 0→Sʰ→B→Q→0. Let J₀ be their span.

For an r-plane J⊆V, let B_J be the extension of Q by Sʳ with coordinates
a basis of J. The isomorphism type is independent of that basis. Its
full S-isotypic socle is exactly the prescribed Sʳ if and only if

    u∈H and P(u,J)=0 imply u=0.                                    (2)

This is the connecting map in Hom(S,−). It is a maximal-rank condition
on local frames and hence open. The given h-plane J₀ satisfies (2).
At any fixed r, two distinct r-planes satisfying (2) give orthogonal
bricks. Every map preserves the full S-isotypic socle and induces a
scalar on Q. Compatibility of extension classes identifies a nonzero
scalar only with identical r-planes. A zero scalar forces the matrix
on the socles to be zero by independence of the source extension
coordinates. Maps zero on both layers vanish by
Hom(Q,S)=0. For identical frames the socle matrix must equal the
same scalar times the identity.

If dim V>h, the h-plane construction gives a family of exactly [B].
Suppose dim V=h. If any hyperplane satisfies (2), all such hyperplanes
give a family of [B]−[S]. Otherwise every hyperplane J is the kernel
of a rank-one operator P(u,−):V→W for some nonzero u∈H. Indeed J₀=V
satisfies (2), so none of these operators is zero. The rank-one locus
in ℙ(H) maps onto ℙ(V*) by taking kernels. This is a morphism by the
Segre description of rank-one operators. It follows that h'=dim H≥h.
The hyperplanes have zero common intersection, so P(H,z)=0 implies z=0.

Take U' to be the full S-isotypic socle of Q. It has multiplicity h'.
Then Q'=Q/U' is also a brick. To see this, compose any endomorphism
of Q' with Q→Q'. The resulting map to Q' has connecting class in
Ext¹(Q,U'), and that class pulls back to zero on U' because the map
vanishes there. In bases the entries of the class are z₁,…,zₕ' in V,
and the pullback has entries P(uᵢ,zⱼ) for a basis of H. Thus each zⱼ
is zero. The map from Q lifts to an endomorphism of the brick Q, hence
to a scalar. The quotient Q' is nonzero since Hom(Q,S)=0.

Now start again with the pair Q,Q'. The first brick has decreased in
length and its S-isotypic socle still has multiplicity at least two.
Indefinite descent is impossible. At the terminating step the variation
uses either the entire socle multiplicity or one fewer. Every preceding
quotient removed only copies of S. This proves (1). A wide subcategory
is full, abelian, extension closed, and a length category; its simples
are ordinary bricks. The same proof there gives actual A-modules and
actual orthogonality. The [ordinary Grassmannian description of a socle
cut](2026-10-25-233912-full-socle-completions-and-ordinary-grassmannian-fibres.md)
describes each individual fibre; the descent ties successive fibres
together.

The same bound (1) holds if Q is allowed to have dim End(Q)≤h. More
generally it suffices that dim End(Q)−1 is not a positive multiple of h.
Indeed on the h-plane locus near J₀ the middle term is a brick and its
full S-isotypic socle is the indicated bottom. Its isomorphism class in
this locus is exactly one Aut(Q)-orbit, with scalar stabilizer. Hence
finitely many brick classes at [B] require
dim End(Q)−1=h(dim V−h), by the Grassmannian dimension formula. If the
left side is zero, Q is a brick and the descent applies. Otherwise the
failure of this equality gives infinitely many bricks and hence an
infinite semibrick of the original vector [B].

## Common kernels and translates

Suppose A is brick-discrete, meaning finite up to isomorphism at each
ordinary vector. Let C be a nonsimple brick, S a socle simple of C
with h=dim Hom(S,C)≥2, and V=Ext¹(C,S). Both radicals of the pullback
pairing Hom(S,C)×V→Ext¹(S,S) are nonzero. Indeed if its radical in V
were zero, the same connecting-map proof used for Q' would show that
C modulo its full S-isotypic socle is a brick. The first result gives
a family. If its radical in H were zero, v=dim V could not be zero,
and v=1 would already give zero radical in V. For v≥2 apply the
hyperplane construction with C as quotient and extensions by Sᵛ⁻¹.
An admissible hyperplane yields a family. In its absence, zero radical
in H makes every hyperplane of V the kernel of some rank-one pullback,
again giving zero radical in V.

The two radicals are also the radicals of pushout into Ext¹(C,C).
For each u:S→C the two single-map kernels coincide by the
[open-orbit kernel comparison](2026-10-25-185714-open-orbit-extension-kernels-and-fixed-module-bounds.md),
since both S and C have open orbit. Thus the perfect-pairing alternative
in the [hyperplane theorem](2026-11-18-163943-hyperplanes-of-embeddings-and-extensions-and-the-socle-of-the-auslander-reiten-translate.md)
is impossible at any socle simple of multiplicity at least two. The
pullback conclusion holds for intrinsic simples in a wide subcategory
as well, using the length-category proof above. The pushout conclusion
there follows from the ambient comparison for the two ordinary bricks,
since the first extensions in a wide subcategory are the ambient ones.

For nonprojective C, duality identifies the dual pushout operators
with the restrictions of maps C→τC to Hom(S,C), with values in
Hom(S,τC). Here a nonzero S→τC cannot factor through an injective.
Consequently every repeated socle label of C has a nonzero simple copy
killed simultaneously by all maps C→τC. Also the images of their
restrictions fail to span Hom(S,τC). If some C→τC is monic, the whole
socle of C must therefore be multiplicity-free. For basic A a brick
with this property embeds in DA, the sum of the distinct indecomposable
injectives. In particular its dimension is at most dim A. Duality gives
a multiplicity-free top and the same bound if there is an epimorphism
τ⁻¹C→C. Over a brick-discrete algebra the simple bricks themselves
already satisfy the dimension bound.

More precisely, even without brick-discreteness, suppose all maps
C→τC have zero common kernel on H=Hom(S,C) for some h≥2. There is
a family of a single ordinary vector [C]+j[S] with

    −[C:S]≤j≤max(0,dim Ext¹(C,S)−1).

If C has nonopen orbit, there are infinitely many bricks and hence an
infinite semibrick of class [C]. Otherwise the kernel comparison makes
the radical of pullback in H zero. If its radical in V is zero, deletion
gives a brick quotient and (1) applies. If that radical is nonzero,
then v≥2 and there is an admissible hyperplane of V, by the preceding
rank-one argument. The corresponding extensions have class [C]+(v−1)[S].
This gives the bound while keeping every other multiplicity fixed.
[Auslander–Reiten duality](https://arxiv.org/abs/1312.6560v2),
[fixed-vector orthogonality](https://arxiv.org/abs/2407.20877v2).

## Bricks that embed after deleting a simple type

Let M be any finite module, let U be its full S-isotypic socle, and put
N=M/U. If a brick D embeds in N and Hom(D,S)=0, then over a
brick-discrete algebra dim Ext¹(D,S)≤1. To prove it, pull the sequence
for M back along the embedding. Its middle term embeds in M, so its
full S-isotypic socle is U. Condition (2) thus holds for the span of
its component extension classes. It also holds for the whole space
Ext¹(D,S). The universal extension of D by S with a basis of that
space as coordinates is consequently a brick: maps preserve its full
S-isotypic socle, D has scalar endomorphisms, and Hom(D,S)=0. If the
extension space has dimension at least two, (1) applied to that brick
and its quotient D contradicts brick-discreteness.

Suppose also Hom(D,M)=0. Then dim Ext¹(D,S)=1 since the pullback along
the embedding cannot split. Let E be the unique nonsplit extension of
D by S. It is the brick just constructed. In this case

    Hom(E,M) ≅ Hom(D,N),       Dʳ ⊆ N  implies  Eʳ ⊆ M.             (3)

Indeed every map E→M carries its S to U and descends to D→N. Given
D→N, the pullback of M has components that are scalar multiples of
the one class defining E. These scalars prescribe the map from S to U
and provide a lift E→M by extension compatibility. It is unique since
Hom(E,U)=0 by nonsplitting and Hom(D,S)=0. For an embedding Dʳ→N,
the associated r columns of scalars are independent: a nonzero linear
combination of the D-summands that splits would give a nonzero map
D→M. With h=dim Hom(S,M), a change of basis in U identifies the
inverse image with Eʳ ⊕ S^(h−r). Also dim Hom(S,D)≤1,
since the entire pullback pairing for D has zero radical in its Hom
input by (2), and a repeated socle label would have nonzero radical.

In a least brick-infinite all-wide algebra fix any S=Sᵢ occurring in
the left regular socle. At a maximal non-functorially finite torsion
pair (t,f), let C be a sufficiently large relative simple of f. For
U its full S-isotypic socle, C/U belongs to t and is annihilated by
the nonzero ideal eᵢ soc(_A A). This proper quotient algebra is
brick-finite. Also U lies in rad C since Hom(C,S)=0, so the length
of C/U is at least dim C/dim A in basic conventions. The common-copy
bound over the proper quotient gives a brick D and r≥ε dim C with Dʳ
both a quotient and a submodule of C/U. Here ε>0 depends only on A
and S. Then D belongs to t, hence Hom(D,C)=Hom(D,S)=0. Formula (3)
gives one brick E in f with Eʳ⊆C, Dʳ a quotient of C, and

    0 → S → E → D → 0,                  dim Ext¹(D,S)=1.

There are only finitely many possible D over the fixed proper quotient
and each determines E. Thus one fixed nonsplit extension has these
proportional multiplicities on a subsequence of any unbounded sequence
of such C. [Common brick multiplicities over a brick-finite algebra](2026-11-18-124136-common-brick-multiplicities-and-extensions-with-projectives.md)

Choose a nonzero quotient F of E in f of minimum length. It is a
relative simple of f, since any proper quotient outside t would have
a shorter nonzero quotient in f. The epimorphism E→F is nonzero on S
because Hom(D,F)=0, and its restriction embeds S in F. The quotient
F/S is a quotient of D in t, and is nonzero because Hom(E,S)=0.
Thus each regular socle label in this situation embeds in a strictly
larger relative simple with nonzero bounded unfaithful torsion quotient.
To iterate this step one would need a proper quotient algebra controlling
the cokernels of the embeddings of that new relative simple in large C.
The action of eᵢ soc(_A A) was controlled by the original ordinary
S-isotypic socle. Proportional copies of F in C alone do not establish
the same control.

At a maximal non-functorially finite torsion class of a brick-infinite
all-wide algebra, every simple occurring in the socle of a sufficiently
large torsion-free relative simple C occurs there at least twice. Indeed
the ordinary simples in the torsion-free class form a finite list, and
each embeds in those C with proportional multiplicity. All maps C→τC
then kill a common copy of every ordinary socle label. In particular
every such map projects to zero in the torsion-free quotient of τC,
since a nonzero map from that relative simple into the torsion-free
class would be monic. This conclusion holds without minimizing A or
assuming DA is in the torsion class.
[Proportional embeddings](2026-11-18-123323-large-semibricks-at-maximal-nonfinite-torsion-classes.md)

The brick-quotient hypothesis can fail in a brick-infinite algebra.
For the four-leaf inward star every nonsimple indecomposable has
injective leaf maps and socle supported at the central sink. A kernel
at a leaf splits off a source simple. A complement at the sink
to the span of all images splits off sink simples. The quotient by
the full sink socle is the
semisimple sum of the leaf spaces. If this quotient is a brick it has
total leaf dimension one, forcing central dimension at most one.
Nevertheless the four ordered lines in a two-dimensional sink space
give a fixed-vector brick family by their cross-ratio. Thus even in
hereditary type the existence of a pair of bricks B,B/U as above requires
further input. [The four-leaf calculation](2026-11-18-123402-extension-spaces-of-embedding-pencils-and-finite-brick-families.md)
