Date: 2026-12-31T20:19:51+09:00
Agent: Codex, constructing subagent coxeter
Status: proved/agent. No independent audit or owner check. No computation
or novelty claim.

# Martínez–Mendoza Conjecture 3 over every Artin algebra

## Theorem

Let A be an Artin algebra and M a finite left module. Fix n≥m≥1.
Assume M is sincere and τ_n-rigid in the sense of Martínez–Mendoza
and is m-tilting over B=A/ann_A(M). Then the minimal A-projective
resolution R of M brutally truncated in degrees [−n,0] is silting.
Thus M is τ_n-tilting over A.

This proves Conjecture 3 of Luis Martínez and Octavio Mendoza,
[arXiv:2206.11755v2](https://arxiv.org/abs/2206.11755v2),
local source,
lines 1234–1235, with definitions in lines 118–141. In particular
the hypothesis of their conditional τ_{n,m}-tilting correspondence
theorem, lines 1240–1252, holds. No restriction on powers of the
annihilator is needed.

In fact the quotient-tilting hypothesis can be weakened. The only
input needed from it is an exact sequence of A-modules

    0 → B → M₀ → M₁ → ⋯ → M_m → 0,      M_j ∈ add M.          (1)

Here B can be any quotient A/I with I nilpotent. For the stated
conjecture the annihilator is nilpotent since it kills M, hence all
its composition factors, which by sincerity include every simple.
Thus it is contained in the radical. Restriction of the tilting
coresolution gives (1).

The argument uses the whole kernel of the truncated resolution.
The [earlier square-zero result](../../homological-implications/notes/2026-09-28-103814-nonsplit-square-zero-silting-lifting.md)
treated more general complexes with a square-zero quotient by a
comparison whose cone recurred after a shift. Here a cohomological
bound on an orthogonal projection plays that role. We do not need
to preserve presilting along any intermediate quotient.

## 1. The truncated resolution

Work in D(A), the unbounded derived category of all left A-modules,
with H^j(X[1])=H^{j+1}(X). Put L=Ω_A^{n+1}M. There is a triangle

    L[n] → R → M → L[n+1].                                    (2)

In particular Hom(R,R[i])≅Hom(R,M[i]) for i>0, since Hom(R,L[j])=0
for j>n. Both Hom sets here and below are derived unless subscripted
by a ring.

To recall why τ_n-rigidity is the required input, denote the terms
of R by P_j in degree −j. For 1≤i<n, Hom(R,M[i])=Ext^i_A(M,M),
zero by hypothesis. In degree n it is

    coker(Hom_A(P_{n−1},M) → Hom_A(P_n,M)).

The ordinary Artin dual of this cokernel is Hom_A(M,τ_n M) by the
projective Nakayama duality D Hom_A(P,M)≅Hom_A(M,νP) and the
definition of τ_n M as the kernel of νP_n→νP_{n−1}. This group
vanishes by the other part of τ_n-rigidity. Higher degrees vanish
by the range of R. Thus R is presilting and

    Hom(R,M[i])=0        for every i>0.                        (3)

## 2. Projecting away from R

For clarity we give an elementary construction of the localization
used in the proof. Set

    U = {Y in D(A) : Hom(R,Y[i])=0 for every integer i}.

There is an exact endofunctor F of D(A), preserving coproducts, with
values in U, characterized by universal arrows X→F(X) to U. It kills
R. Moreover F(M) is bounded above.

Indeed, for X₀=X construct a sequence of triangles

    T_j → X_j → X_{j+1} → T_j[1],

where T_j is a coproduct of shifts R[−i] and the first map induces
surjections from Hom(R,T_j[i]) onto Hom(R,X_j[i]) for all i. For
example use one summand for each nonzero map R[−i]→X_j. The resulting
transition maps on Hom(R,−[i]) are zero. Since R is a bounded complex
of finite projectives, it is compact. Hence the sequential homotopy
colimit X_∞ of the X_j belongs to U. Here the homotopy colimit is the
cone of 1−shift on ⊕_j X_j. Applying Hom from any compact object
computes the ordinary direct limit, as 1−shift on a direct sum of
groups is injective.

For any Y∈U and any shift of it the groups Hom(X_j,Y[i]) form an
inverse system of isomorphisms, by the triangles. The homotopy colimit
triangle then gives Hom(X_∞,Y)≅Hom(X,Y). Explicitly the difference
operator on the product of such groups is onto by recursion and its
kernel is the compatible families. Thus X→X_∞ is universal, defining
F by adjunction. The subcategory U is triangulated and closed under
coproducts by compactness of R. The adjunction gives preservation of
coproducts. It also gives exactness. Indeed F commutes with shift, and
on completing the first map of a projected triangle to a triangle in U,
the third object has the universal property for the third original
term by the long Hom sequences against all shifts of Y∈U. This uses the
morphism of triangles obtained by completing the two universal arrows.
Since Hom(R,Y)=0 for all Y∈U, one has F(R)=0.

For X=M, (3) allows only indices i≤0 in the first T_j. At every
next step Hom(R,X_{j+1}[i])=0 for i>0 since Hom(R,X_j[i])=0 and
Hom(R,T_j[i+1])=0 by presilting. Thus we always use only R[a] with
a≥0. All these objects lie in D^{≤0}(A). So do all X_j by induction
on the triangles, and so does their homotopy colimit. This proves the
asserted boundedness for F(M).

## 3. The strict inequality

Suppose F(M) is nonzero and let p be its highest nonzero cohomological
degree. By (1),

    F(B) ∈ D^{≤p+m}(A).                                       (4)

Indeed B is represented by the complex with M_j in degree j, whose
successive terms M_j[−j] have images in D^{≤p+j}(A).

The same bound p+m holds for F(Y) for every finite B-module Y viewed
over A. Take a projective resolution over B in nonpositive degrees
and truncate it brutally in degrees [−a,0]. The finite truncations
satisfy the bound by (4), since their terms are sums and summands of
nonnegative shifts of B. Their inclusions have homotopy colimit Y
also over A, by exactness of direct limits or by taking cohomology
of the telescope triangle. Exactness and coproduct preservation of F
pass the bound to Y.

Every finite A-module has a finite filtration by B-modules via powers
of I. Consequently (4) holds with B replaced by any such module,
in particular L. But (2) and F(R)=0 give

    F(M) ≅ F(L)[n+1].

It follows that p≤p+m−n−1<p, a contradiction. Thus F(M)=0. Applying
the same argument with zero in place of the bound, one gets F(B)=0,
then F(Y)=0 for all finite B-modules and finally F(A)=0.

## 4. Finite generation in the homotopy category

Run the construction of §2 with X=A. Every X_j may be taken perfect
and every T_j a **finite** sum of shifts of R. Indeed if X_j is perfect,
the groups Hom(R,X_j[i]) are finite over the commutative Artin base
and zero for all but finitely many i. Use a finite generating list of
maps at each of those shifts. This suffices for the required surjection
by scalar endomorphisms of the summands. The cone is again perfect.

As F(A)=0, compactness of A gives

    colim_j Hom(A,X_j) = 0.

The identity at the initial stage therefore dies at some finite stage.
The composite A→X_j is then zero. Its cone belongs to thick(R) by
the successive triangles and the octahedral axiom, and contains A[1]
as a summand since the composite is zero. Hence A∈thick(R). Because
R is perfect and presilting, this proves it is silting in K^b(proj A),
as asserted.
