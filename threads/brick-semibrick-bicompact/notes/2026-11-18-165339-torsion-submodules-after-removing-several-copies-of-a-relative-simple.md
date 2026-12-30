# Torsion submodules after removing several copies of a relative simple

Date: 2026-11-18T16:53:39+09:00
Agent: OpenAI Codex
Status: proved/agent, without independent audit or owner check.

Let (t,f) be a torsion pair over a basic finite-dimensional algebra A over
an algebraically closed field. A relative simple E of f belongs to f and
has every proper quotient in t. It is a brick and every nonzero map from
E to an object of f is monic. Fix a finitely generated torsion class
t₀⊆t. Say that E admits no enlargement over t₀ if no larger relative
simple contains E with cokernel in t₀. Equivalently every embedding E→C
with C in f has cokernel in t₀⊥.
[Single-copy characterization](2026-11-18-165012-unique-extensions-between-relative-simples-and-the-limit-of-unfaithful-enlargements.md#chains-and-compact-torsion-subclasses)

## The fewest copies needed for a specified map

Let U have dimension h, let E⊗U embed in C∈f, and put Q=C/(E⊗U).
For any D∈t set V=Ext¹(D,E). There is a natural injection

    δ : Hom(D,Q) → V⊗U,
    im δ = ker(V⊗U → Ext¹(D,C)).

Indeed Hom(D,C)=0. For a nonzero map b:D→Q, let U_b be the image of
V*→U obtained by contracting δb. Then b lifts through
C/(E⊗U')→Q exactly for those subspaces U'⊆U containing U_b. The
connecting class for this lifting problem is the image of δb in
V⊗(U/U'). In particular the fewest copies that need to be removed
for b is the matrix rank of δb. A lift of a monomorphism is monic.
For monic b the preimage of D in C is a direct sum of E tensored
with a complement of U_b and a submodule Z of C fitting into

    0 → E⊗U_b → Z → D → 0.

The component extension classes on a basis of U_b are linearly
independent. These assertions follow by writing δb in a basis
adapted to U_b and using additivity of Ext in its second argument.

In a least brick-infinite algebra in which every wide subcategory is
functorially finite, the unfaithful torsion bricks form a finite set.
If Q contains any nonzero unfaithful torsion submodule, choose a
nonzero torsion submodule D of least length inside it. This D is a
t-relative simple and is unfaithful. The same D embeds after removing
at most dim Ext¹(D,E) copies, hence at most a constant depending only
on E and the torsion pair. In the other direction, an unfaithful
torsion submodule in any partial quotient has nonzero torsion image
in Q, killed by the same ideal. Its image cannot vanish since the
kernel of the partial quotient onto Q is a sum of copies of E in f.

Take t₀ containing all unfaithful torsion bricks, and suppose E admits
no enlargement over t₀. For every D∈t₀, every nonzero tensor in
δ Hom(D,Q) has rank at least two, since a rank-one tensor would lift a
nonzero map through a single-copy quotient. In particular the
unfaithful t-simple D just obtained satisfies dim Ext¹(D,E)≥2 and
Hom(E,D)≠0. Indeed Hom(D,E)=0, and if Hom(E,D)=0 the projective
line of nonsplit extensions on two independent classes consists
of pairwise Hom-orthogonal bricks. Maps between middle terms
preserve the bottom by orthogonality, act by scalars on the two
ends and obey the equality of extension classes. This contradicts
brick-discreteness. If E is longer than every unfaithful torsion brick,
any such nonzero E→D is surjective. A map that is neither monic nor
epic would have nonzero image in both t and f.

More generally, if no removal of fewer than r copies lifts any nonzero
map D→Q, with 1≤r≤min(h,dim V), then

    dim Hom(D,Q) ≤ (h−r+1)(dim V−r+1).

The projectivization of δ Hom(D,Q) misses the matrices of rank at
most r−1. Their affine cone has codimension (h−r+1)(dim V−r+1),
by choosing the image subspace and then a surjection onto it. The
projective dimension theorem gives the bound, including r=1 by the
original injection. If r exceeds either matrix dimension, Hom(D,Q)=0.

## Rigid relative simples and projectives

Assume A is brick-discrete. Suppose E admits no enlargement over t₀,
Ext¹(E,E)=0, and its ordinary socle is multiplicity-free. Then
for every embedding Eʳ→C∈f, its cokernel belongs to t₀⊥.

Put H=Hom(E,C). Evaluation E⊗H→C is monic. Indeed for each simple S
in the socle of E the restriction H→Hom(S,C) is injective because
every nonzero map E→C is monic. As each S occurs just once, evaluation
is monic on the entire socle, hence on the entire module. For
Q=C/(E⊗H), applying Hom(E,−) gives Hom(E,Q)=0 by rigidity. If Q
contained a nonzero t₀-submodule it would contain a brick D∈t₀, by
taking a least-length nonzero t₀-submodule. Then Hom(E,D)=Hom(D,E)=0,
so dim Ext¹(D,E)≤1 by the projective-line argument above. Its inclusion
in Q gives a nonzero tensor of rank at most one, contrary to the
single-copy characterization. Thus Q∈t₀⊥. Any embedded Eʳ is given
by r independent vectors in H, so its cokernel extends Q by E^(dim H−r)
and also belongs to t₀⊥. The same proof works whenever evaluation into
every C∈f is monic, without the multiplicity-free assumption.

If E is an ordinary simple, the conclusion holds even with
self-extensions. In that case evaluation has image the full E-isotypic
socle, and any brick D embedding in its quotient with Hom(D,E)=0
already has dim Ext¹(D,E)≤1 by
[descent through full socles](2026-11-18-164357-brick-quotients-by-repeated-socle-simples-force-a-family.md#bricks-that-embed-after-deleting-a-simple-type).

If E=Aeⱼ is an indecomposable projective relative simple, End(E)=k
gives eⱼAeⱼ=k. Every proper submodule lies in rad E and has zero
j-coordinate. Its quotient is a brick since it is generated by one
vector at its one-dimensional j-coordinate. An isomorphism of two
such quotients takes that generator to a scalar multiple of the
other, so their kernels in E coincide. Brick-discreteness for the
finitely many possible vectors makes the submodule lattice of E finite.
Its socle is consequently multiplicity-free, and it is rigid.

In a least all-wide counterexample at a maximal non-functorially finite
t, such a projective E admits an enlargement with unfaithful cokernel.
Take a larger relative simple
C∈f receiving E. Its quotient by the evaluation image AeⱼC is in t,
is killed by the nonzero ideal AeⱼA, and is nonzero since C is a brick
and cannot be a sum of copies of E. Take a t-relative simple D inside
this quotient. Its j-coordinate is zero, so Hom(E,D)=0. Orthogonality
gives dim Ext¹(D,E)≤1, and the connecting tensor for D is nonzero.
Thus D embeds after removing just one copy of E. In its preimage Z,
the extension by E is nonsplit. A least-length nonzero quotient of Z
in f receives E monomorphically. Equality with E would split the
extension, so this quotient strictly enlarges E. Its cokernel is a
quotient of D and is killed by AeⱼA.
[Existence of larger relative simples](2026-11-18-123323-large-semibricks-at-maximal-nonfinite-torsion-classes.md#embeddings-of-finite-relative-simples)

## A bounded generator accounting for the whole ordinary socle layer

Fix an ordinary simple S=Sᵢ in f and a nonzero ideal I with
IC⊆soc_S C for every finite C, for instance I=eᵢ soc(_A A) when
this is nonzero. Suppose B=A/I is brick-finite. The torsion class
t_B=t∩mod B is functorially finite in mod B. Take a support
τ-tilting P with Fac_B P=t_B. Form the universal A-extension

    0 → Sᵃ → P̃ → P → 0,       a=dim Ext¹_A(P,S),

with components a basis, and write G=P̃/t(P̃), with V₀ the image of
Sᵃ in G. Then G∈f and G/V₀ is a quotient of P in t_B. For every
C∈f satisfying Hom(C,S)=0 and N=C/soc_S C∈t, one has

    Hom_A(G,C) ≅ Hom_B(P,N),           Gᵐ → C onto for some m.

The generating maps can be chosen so their images on V₀ already
span soc_S C. In fact N is a B-module. Put U=soc_S C≅Sʰ. Each
map P→N determines a unique map Sᵃ→U by comparing its pulled-back
extension class with the chosen basis of Ext¹_A(P,S). The extension
comparison gives a lift P̃→C, unique since Hom(P,U)=0. Conversely
all maps P̃→C send Sᵃ into U. They factor through G since C∈f.

Choose a surjective right add(P)-approximation Pᵐ→N. Its kernel K
belongs to t_B. Indeed over the idempotent quotient supporting P the
module P is τ-tilting. The approximation kernel is perpendicular to
τP by the Wakamatsu lemma there, and this perpendicular category is
Fac P. [Adachi–Iyama–Reiten, version 4, TAUTILTING5.tex lines 726–743 and 859–868](https://arxiv.org/abs/1210.1036v4)

As Hom(K,S)=0, pullback Ext¹_A(N,S)→Ext¹_A(Pᵐ,S) is injective.
The h components of the extension of N by U are independent since
Hom(C,S)=0. Their pullbacks stay independent, which says exactly
that the m bottom maps Sᵃ→U jointly span U. The lifts cover both U
and its quotient N, hence generate C. At a maximal non-functorially
finite t in a least counterexample this applies to every sufficiently
large f-relative simple C at a regular socle label S. It also applies
to sufficiently large t-relative simples C at that same label. Here
N∈t because t is quotient closed and Hom(C,S)=0; every map
t(P̃)→C is zero once C is longer than t(P̃) since any nonzero such map
would be surjective. Thus the lifts again factor through the same G.

This generator covers the whole prescribed socle in all those modules.
It may have several copies of S and need not be a relative simple.
The unresolved case includes nonprojective relative simples admitting
no single-copy enlargement, and unbounded faithful successive quotients.
