# A stable category of finite projective dimension detects all complexes of infinite grade

Date: 2026-12-24T11:29:44+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

This gives a criterion for producing counterexamples that starts
with **one finite module of positive finite projective dimension**.
The one extra condition is on its ordinary Auslander transpose.
It also gives a category of such modules and a description of
its triangles after inverting a translation.

## 1. The result

Let A be any finite-dimensional k-algebra over a field. Use finite
modules and cohomological indexing. Write M* for Hom into the
regular module, on the appropriate side, Mᵛ for the derived
version, and D for k-duality. For a right module M take a minimal
projective presentation P₁→P₀→M→0 and set

    Tr M = coker(P₀*→P₁*).

Call M ∞-torsionfree if Extⁱ_A(Tr M,A)=0 for all i>0. Define

    𝒱 = {right M | pd M<∞, M is ∞-torsionfree},
    𝒪 = {left X in Dᵇ(A-mod) | RHom_A(X,A)=0}.

Write 𝒱̲ for 𝒱 with maps taken modulo maps through projectives,
and 𝒪_{≥0} for the objects with cohomology zero in negative
degrees. Use on 𝒱 the short exact sequences which remain exact
under *.

**Theorem.** There is an equivalence

    (𝒱̲)ᵒᵖ ≃ 𝒪_{≥0},          M ↦ Ψ M = cone(M*→Mᵛ)[1].                    (1)

In particular

    Hⁱ Ψ M = Extⁱ⁺¹(M,A)        (i≥0).

For a nonprojective M of projective dimension n the highest
degree in (1) is exactly n−1. The indicated exact sequences
give all the triangles with vertices in 𝒪_{≥0}, up to
isomorphism. Taking the cokernel of a minimal left projective
approximation acts fully faithfully on 𝒱̲, raising positive
projective dimension by one, and corresponds to [−1] in (1).
Inverting this operation gives 𝒪ᵒᵖ.

As a result the following three inputs have the same existence
condition over A, with the indicated sides.

1. One nonprojective M in 𝒱.
2. A nonzero bounded finite complex on the left with all maps
   to shifts of A zero.
3. Finite right modules M_j for j≥0 with M₀ nonzero projective,
   Ω M_{j+1}≃M_j, and Ext¹(M_j,A)=0 for all large j.

Each supplies, over a new finite-dimensional algebra over k, a
one-dimensional injective simple violating Strong Nakayama,
Generalized Nakayama and Auslander–Reiten, by
[the transfer for complexes](../../auslander-reiten-counterexample/notes/2026-12-24-112254-any-nonzero-complex-of-infinite-grade-gives-an-ordinary-injective-simple.md).
The input in 1 uses modules of **finite** projective dimension.
There is no assumption about their self-extensions. The only
infinite test in 1 is equivalently that an explicit sequence
of approximations continues to give injections.

The least possible n>0 in 1, minus one, is the least width
(highest minus lowest cohomology degree) in 2. In 3 it suffices
to require Ext¹(M_j,A)=0 for j≥n+1. More precisely the minimum
of such n≥1 in 3 is equal to the minimum in 1. The first
nonzero projective cannot itself begin a sequence with
Ext¹(M₁,A)=0, since M₁ has projective dimension one.

## 2. Why the cone works

First recall that ∞-torsionfreeness is equivalent to

    M ≃ M**,          Extⁱ(M*,A)=0       (i>0),                         (2)

where the first map is evaluation. Indeed dualize the two short
exact sequences in 0→M*→P₀*→P₁*→Tr M→0. The kernel and cokernel
of evaluation are Ext¹ and Ext² of Tr M into A, and dimension
shifting gives the rest.

For M in 𝒱 the derived dual of M* is therefore M via evaluation.
That of Mᵛ is M by perfection. The dual of the comparison is
the identity in these identifications, so the cone belongs to 𝒪.
One may take functorial cones using complexes, or use
the positive truncation of Mᵛ before shifting by one. The
cohomology formula follows. A minimal resolution of positive
finite length n has nonzero top regular Ext since the last
dual differential has image in the radical and the last dual
projective is nonzero.

Write C_M=Ψ M[−1]. For M,N in 𝒱,

    Hom(C_N,C_M) ≃ Hom(C_N,M*[1]),

since N and M are perfect and C_N has no maps into perfects.
The triangle defining C_N identifies the last group with

    coker[Hom(Nᵛ,M*) → Hom(N*,M*)].

Indeed Hom(Nᵛ,M*[1]) vanishes as H¹(N ⊗ᴸ_A M*), and the
unshifted group in the first position is N ⊗_A M*. The maps
in its image are exactly the maps through projectives, since
Hom(N*,A)=N by evaluation. On reflexive modules * is fully
faithful with reversed arrows and preserves projectives.
This proves full faithfulness in (1) by the natural maps of
the two triangles.

To see essential surjectivity, take X in 𝒪_{≥0} and a bounded
above minimal projective resolution P of X, allowing infinitely
many negative terms. Its dual is exact. Set

    M=coker[(P⁰)* → (P⁻¹)*].

The part of the dual complex through (P⁻¹)* resolves M and is
finite. This presentation gives Tr M=coker(P⁻¹→P⁰) up to
projectives. The latter module has resolution ending in P⁰,
since X has no negative cohomology. Its positive regular Ext
vanishes by exactness of P*. Thus M is in 𝒱.
Now Mᵛ is computed by the finite part P⁻¹→P⁰→P¹→⋯ starting
in degree zero, with M* its kernel at the first spot.
Removing that kernel and shifting one step gives X, proving
(1). This also shows explicitly that q Ψ M≃q Tr M in the
left singularity category, by taking the quotient of P by
the finite subcomplex in strictly positive degrees.

## 3. The operation on modules and the triangles

Take a projective cover P→M*. Its dual, preceded by evaluation,
is a minimal left projective approximation M→P*. Indeed all
maps from M to projectives extend across it by duality, and
minimality follows by dualizing endomorphisms. Write σM for
its cokernel. By (2) the map is injective. We have

    0 → M → P* → σM → 0,             (σM)* = Ω(M*).                   (3)

The dual sequence is exact by construction. Dualizing again
recovers (3) by Ext¹(M*,A)=0, and the remaining vanishings
in (2) for σM follow by shifting. Thus σM belongs to 𝒱.
The ordinary Ext sequence shows pd σM=pd M+1 when M is
nonprojective. Also σM has no projective summand by minimality,
and P*→σM is a cover when M has no projective summand. For
the latter, any redundant projective summand of the source
would give a projective summand of the kernel.

Conversely, if the successive minimal left projective
approximations starting at a module M are all monic, the
resulting projective coresolution stays exact under *.
The dual is a projective resolution of M*. Computing its
dual again proves (2). This gives the injection test in §1.

Sequences exact on both sides of * give an exact structure:
they are precisely the short exact sequences for which all
maps from the submodule to projectives extend. This property
is stable under pushout, pullback and composition of the
admissible monomorphisms and epimorphisms. For the latter
composition, first extend a map on the first kernel, then
extend the residual map on the second kernel. The subcategory
𝒱 is extension-closed for these sequences by (2), the
dual long exact sequence and the finite dimension bound.

For any such sequence 0→M→N→H→0 apply the comparison from
ordinary dual to derived dual. Taking the cones gives a triangle

    Ψ H → Ψ N → Ψ M → Ψ H[1].                                         (4)

For instance take compatible projective resolutions by the
horseshoe construction and the actual inclusions of the
ordinary duals into the dual complexes. Their quotients are
termwise exact. In particular (3) gives Ψ(σM)≃Ψ(M)[−1]
naturally on stable maps, proving full faithfulness of σ.
The usual comparison of approximations defines σ on stable
maps: two choices differ on the cokernel by a map through a
projective.

Given a connecting map in (4), view it after shifting as
Ψ(σM)→Ψ H. It comes from a stable map H→σM by (1).
Pull back (3) along a representative of this map. The induced
triangle has the prescribed connecting map by naturality,
choosing the sign of the isomorphism for (3) accordingly.
This gives every triangle with vertices in 𝒪_{≥0} up to
isomorphism. Finally 𝒪 is the union of shifts of 𝒪_{≥0}.
Maps and triangles can be shifted simultaneously into this
subcategory, which proves the assertion about inversion.

## 4. Three tests, with bounds

The assertions relating 1 and 2 in §1 follow directly from (1)
by shifting the lowest cohomology to zero. For 1 to 3 take
a projective-free M of positive projective dimension n in
𝒱. Start at M_n=M, use its minimal resolution for the
preceding terms, and (3) for every subsequent term. Then
pd M_j=j and each extension after index n stays exact under
*. In particular Ext¹(M_j,A)=0 for j≥n+1.

In the opposite direction splice the covers in 3 to obtain

    0 → Q⁰ → Q¹ → Q² → ⋯,          M_j=coker(Q^{j−1}→Qʲ),

with Q⁰=M₀. This is an exact minimal complex of finite right
projectives, bounded below. The dual complex in degrees ≤0
has cohomology

    H^{1−j}(Q*) ≃ Ext¹(M_j,A)                    (j≥1).                 (5)

Indeed at (Q^{j−1})* the cycles identify with M_{j−1}*,
and the boundaries are the restrictions from (Qʲ)*,
whose cokernel is the group displayed. The dual complex
is nonzero by minimality. Its own regular dual is Q, so
it gives 2 in width ≤n−1 if the vanishing starts at j=n+1
on the modules. Equivalently for each j≥n the resolution of
M_j continued by this dual tail proves M_j is ∞-torsionfree.
This proves all the minimum assertions.

For each such sequence, dimension shifting also gives

    Extⁱ(M_j,A)=0              for 1≤i≤j−n.

Thus finite projective dimensions grow with a regular Ext gap
of the same length up to a fixed constant. The compatibility
of the sequence is important here. Just requiring unbounded
finite projective dimensions would not even give a sequence of
the form in 3 without its Ext condition, by the
[opposite singularity calculation](2026-12-24-012707-compatible-strings-of-syzygies-in-the-opposite-singularity-category.md).

## 5. Identifying the objects in the singularity category

For clarity there is also a description with no transpose in
the test. Let T=Dᵇ(A-mod)/per A on the left with q the projection.
Then q embeds 𝒪 fully faithfully, with image precisely the Z in
T satisfying

    dim Hom_T(Z,Y[i]) < ∞      for all Y,i,
    Hom_T(Z,Y[i]) = 0          for i≪0 for each Y,
    Hom_T(Z,qDA[i]) = 0        for i≫0.

In fact objects of 𝒪 have the same outgoing maps before and
after the quotient. A denominator into such an object has a
unique lift of the identity by orthogonality to perfects,
giving the assertion by roofs. All three tests follow at once
using bounded finite complexes and injectivity of DA.

For the converse use the [pointwise finite functor theorem](2026-12-24-012600-what-pointwise-finite-homological-functors-remember.md)
on Hom_T(Z,q−). It gives a minimal complex P of finite left
projectives with exact dual, possibly unbounded. Maps to the
semisimple quotient in shifts see the terms of P, so the
second condition puts P in degrees bounded above. Maps to
shifts of DA see precisely the duals of its cohomology, so
the third condition bounds the cohomology below. Thus P lies
in 𝒪 and qP≃Z by Yoneda. The finite-value and negative tests
alone give the [compatible syzygies](2026-12-24-012707-compatible-strings-of-syzygies-in-the-opposite-singularity-category.md)
without the Ext¹ condition. When the left regular injective
dimension is finite the first and third tests are automatic
by [the two directions of vanishing](../../gorenstein-symmetry-counterexample/notes/2026-12-16-105550-the-two-directions-of-vanishing-in-a-singularity-category.md)
(proved/agent). In this case just the **negative** vanishing
test on the ordinary singularity category suffices.
