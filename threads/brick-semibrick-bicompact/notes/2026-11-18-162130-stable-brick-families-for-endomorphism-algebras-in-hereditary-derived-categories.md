# Stable brick families for endomorphism algebras in hereditary derived categories

Date: 2026-11-18T16:21:30+09:00
Agent: OpenAI Codex
Status: proved/agent, without independent audit or owner check.

Let H be the representations of a finite acyclic quiver over an
algebraically closed field, or coherent sheaves on a weighted
projective line over that field. Put D=Dᵇ(H). Suppose T is any
object of D satisfying

    Hom_D(T,T[1]) = Hom_D(T,T[2]) = 0.

Every representation-infinite B=End_D(T) admits infinitely many
bricks of a single dimension vector stable for a single integral
weight. From infinitely many indecomposable B-modules of vector d
one can take the stable vector b≤d. If B is basic, the common
total dimension can be taken at most max(30,4 dimₖ B). We use
right B-modules so that Hom_D(T,−) identifies add T with proj B.

This includes endomorphism algebras of silting complexes of arbitrary
amplitude over Hom- and Ext-finite hereditary abelian categories.
In fact a silting object in the derived category implies that the
hereditary category has a tilting object. Happel's classification
then gives one of the two models above, component by component.
Presilting summands in these models also satisfy the two required
vanishings. In particular the result applies to the class studied
by Dai, Fu and Peng and to its idempotent factors, corners and
τ-tilting reductions by their closure theorem.
[Dai–Fu, A reduction approach to silting objects](https://arxiv.org/abs/2011.10728v1),
[Happel, Theorem 3.1](https://doi.org/10.1007/s002220100135),
[Dai–Fu–Peng, On endomorphism algebras of silting complexes](https://arxiv.org/abs/2602.17197v3)
(introduction and source lines 654–659, 714–723 and 757–762).

## The cone of a minimal projective presentation

For now assume only Hom_D(T,T[1])=0. Lift a minimal projective
presentation of an indecomposable B-module M to p:U₁→U₀ in add T.
Complete it to a triangle

    U₁ → U₀ → Z → U₁[1].

Applying Hom_D(T,−) gives Hom_D(T,Z)=M. The object Z is
indecomposable. If it had a nonzero summand W with Hom_D(T,W)=0,
the projection Z→W would vanish on U₀. It would therefore factor
through the connecting map Z→U₁[1]. The resulting map W→U₁[1]
would be a split inclusion killed by p[1]. After shifting back
and applying Hom_D(T,−) this would give a nonzero projective
summand in the kernel of the minimal presentation's first map.
Since Hom_D(T,Z)=M is indecomposable, every nontrivial splitting
of Z would have such a summand. Distinct M give distinct Z.

There is an exact comparison of deformations, valid for every p
with these terms. Let C_p be the two-term complex of B-projectives
represented by p and put

    L(p) = {a∈Hom_D(U₀,U₁[2]) : p[2]a=0 and ap=0}.

Then

    0 → Hom_{Kᵇ(proj B)}(C_p,C_p[1]) → Hom_D(Z,Z[1]) → L(p) → 0.   (1)

Indeed Hom_D(Uᵢ,Z) is the cokernel of Hom_D(Uᵢ,p), since
Hom_D(Uᵢ,U₁[1])=0. In the long exact sequence obtained by mapping
the triangle to Z, the cokernel of Hom_D(U₀,Z)→Hom_D(U₁,Z) is
therefore Hom_D(U₁,U₀) modulo p End_D(U₁)+End_D(U₀)p. This is the
left term in (1). The right term is the kernel of
Hom_D(U₀,Z[1])→Hom_D(U₁,Z[1]). The connecting map identifies
Hom_D(Uᵢ,Z[1]) with the kernel of Hom_D(Uᵢ,p[2]), since
Hom_D(Uᵢ,U₀[1])=0. This gives exactly the two equations defining L(p).

## A hereditary root in the presentation space

Take an infinite family of indecomposable B-modules of vector d.
Pass to a single pair of projective terms and hence to U₁,U₀.
All cone objects of the subfamily are distinct indecomposables.
In a hereditary category they are shifted objects, and the
cohomological range of cones is bounded by the two fixed terms.
Pass to a shift s with infinitely many cone objects X[s]. Their
common hereditary class x=(−1)ˢ([U₀]−[U₁]) is a nonzero imaginary
root by real-root uniqueness. Put q=χ_H(x,x)≤0. The presentation
class g in K₀(proj B) is nonzero since it maps to (−1)ˢx.
[Root theorems and the dimension bound](2026-11-18-161635-stable-brick-brauer-thrall-for-piecewise-hereditary-algebras.md).

In the full affine space Hom_D(U₁,U₀), the set of p whose cone
has cohomology only in degree −s is nonempty open. Indeed,
vanishing of Hʲ(cone p) says precisely that Hʲ(p) is epic and
Hʲ⁺¹(p) is monic. These cohomology maps depend linearly on p.
Monomorphisms and epimorphisms are open among maps of two fixed
quiver representations. For coherent sheaves on a weighted
projective line the same openness is property (R) in
[Crawley-Boevey, General sheaves over weighted projective lines](https://arxiv.org/abs/math/0512079v2)
(source lines 144–146 and 1942–1975, in arbitrary characteristic).
The finite intersection of the required opens contains the selected
presentations. Throughout it the cone is Y[s] with [Y]=x and

    dim Hom_D(Y[s],Y[s+1]) = dim End_H(Y)−q ≥ 1−q.

The function dim L(p) is upper semicontinuous since the two
equations are linear in a and depend linearly on p. If g were
covered, the full presentation space would contain an open orbit
of two-term presilting B-complexes with these very terms. On the
intersection of this orbit, the single-cohomology open and the
minimum-nullity open, (1) would give

    min_p dim L(p) ≥ 1−q.                                          (2)

In particular, if Hom_D(T,T[2])=0 the left side is zero. Thus g
is missing. The minimum-image argument applied over B gives the
vector b≤d and one integral weight as in Claim 120. Bongartz's
embedding supplies d of total size at most max(30,4 dimₖ B) in
the basic representation-infinite case. This proves the theorem.

## The obstruction with only degree one vanishing

For arbitrary T with Hom_D(T,T[1])=0, failure of (2) for even one
infinite family with fixed terms certifies the same stable-brick
conclusion. In particular, degree two vanishing is needed only
between this family's particular U₀ and U₁. Its weakest numerical
form here bounds the dimension of maps U₀→U₁[2] annihilated on
both sides at a general differential. It can be checked without
computing the endomorphism algebra's Auslander–Reiten translation.

For example, let W be a full wide subcategory of mod A equivalent
as an exact category to mod B, where A is piecewise hereditary.
Let T be the image of the projective generator of mod B in the
hereditary derived model for A, using the appropriate module side.
Every extension of its summands in mod A lies in W and splits
there. This gives Hom_D(T,T[1])=0. For representation-infinite
B the construction always yields an imaginary root. If all integral
vectors of B are covered, (2) forces degree-two maps in the ambient
derived category for every fixed infinite family of B-presentations.
In particular, a projective generator also satisfying Ext²_A(T,T)=0
settles stable brick Brauer–Thrall for B.
