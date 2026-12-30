# A rank formula for all arrows between two-layer modules

Date: 2026-12-24T07:11:05+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Let A be a finite-dimensional algebra over k with radical J.
Let q be the natural functor from finite left modules to
Dᵇ(A-mod), followed if desired by a triangle functor to any
triangulated category T. Let H be an additive covariant homological
functor on T with values in an abelian category. Write H also
for its evaluation on q of modules and arrows. For an additive
size on the target put ρ(f)=size of im H(f), with values in an
abelian group. Thus the ranks may be integers, real values or
arrays modulo an error group.

## 1. The formula

Suppose M,N are annihilated by J². Write the two modules as

    0 → U → M → V → 0,                 0 → U' → N → V' → 0,

with semisimple ends, taking U=JM and U'=JN for example.
Let f:M→N preserve the indicated submodules, with maps α,β
on the submodules and quotients. If A/J splits off in A as a
semisimple subalgebra K, choose K-splittings and write

    f = ( α   c ) : U⊕V → U'⊕V'.
        ( 0   β )

Write δ_M:V→U[1] and δ_N:V'→U'[1] for the connecting maps.
All entries α,β,c are module maps on the semisimple pieces.
Over a general field we describe how to choose c below.
Then

    ρ(f) = ρ( δ_M    0      0      ) − ρ(δ_M) − ρ(δ_N[−1]).            (1)
           (  β     0      0      )
           (  c     α     δ_N[−1] )

Thus the first rank on the right is taken on one matrix from
V⊕U⊕V'[−1] to U[1]⊕V'⊕U'. The same formula holds shifted by
any integer. The matrices of modules can be arbitrarily large.

Indeed use the natural short exact sequence

    0 → C_M → H(M) → L_M → 0,
    C_M=coker H(δ_M[−1]),                L_M=ker H(δ_M),

and likewise for N. The end maps for f are induced by α,β.
For a map of short exact sequences its middle image size is
the sum of the two end image sizes plus the size of the image
of the snake map ker(L_M→L_N)→coker(C_M→C_N). This follows
from the kernel part of the snake sequence.

Choose a short exact sequence with layers ker α and ker β
and middle term P, with a map to the sequence for M over
the kernel inclusions. This exists since the restriction of
δ_M to ker β is killed by α[1], hence comes from ker α by
semisimple splitting. Pushout and pullback give the map
P→M. The composite P→M→N factors through ker β→U'. Extend
this last map to c:V→U' and put f₀=f−(M→V→⁽ᶜ⁾U'→N).
In the K-split case we can use precisely the c above. Indeed
then the block diagonal part f₀ is A-linear by the two-layer
actions, and we can take P=ker f₀ with layers ker α, ker β.

For this f₀ the snake map is zero. On the upper
semisimple layers H preserves kernels since the sequences
split. The inclusion of the lower layers remains monic also
after shifting. Thus L_P maps **onto** ker(L_M→L_N),
by the commutative square for the two connecting maps. Lifting
along H(P) gives zero snake map since f₀ kills P. This argument
takes place in any abelian target, using the epimorphism onto L_P.

The remaining part factors as M→V→U'→N. Its contribution is
therefore the induced map from ker H(D) to coker H(E) using
H(c), where

    D = (δ_M,β) as a column,             E = (α,δ_N[−1]) as a row.

The image size of this induced map is exactly the block matrix
rank in (1) minus the sum of ρ(D) and ρ(E). Project its block image
to im H(D) and then quotient the kernel of this projection
by im H(E). The upper layer image has size ρ(D)−ρ(δ_M) and
the lower one ρ(E)−ρ(δ_N[−1]). This proves (1).

## 2. Consequences for singularities

Suppose now J³=0 and T is a Verdier quotient of Dᵇ(A-mod) by
a thick subcategory containing all perfects. Every arrow in T
is isomorphic to a shifted map between two-layer modules. In
the singularity category this follows by taking a sufficiently
far common cutoff of resolutions and maps on tails. The last
cokernels may be taken to be syzygies and are thus killed by
J². A further Verdier quotient uses fractions, so permits the
same description by the numerator up to isomorphisms. Thus
**all** the ranks are determined by the matrices between
shifts of semisimple modules with entries only maps of modules
and classes of first extensions, with shifts allowed. This
determination is by finite linear formulas, so remains true
under pointwise limits and linear combinations of ranks.

There is also a useful general faithfulness observation for
the ordinary singularity category D_sg(A), here with no
splitting or Loewy length assumption.

**Lemma.** In a triangle X→Y→Z→X[1], if Y≅X⊕Z then the triangle
splits. Consequently a triangle functor out of D_sg(A) reflecting
isomorphism classes of objects is faithful.

To prove the lemma, replace the triangle, after a common shift,
by the one for a short exact sequence of finite modules. This
is possible by representing its arrow Y→Z at a common stage
and adding a cover of Z. An isomorphism Y≅X⊕Z in the singularity
category gives a stable isomorphism after some common number of
syzygies, by the [calculation on tails](2026-12-24-062320-quasi-functors-to-a-singularity-category-are-represented-by-bimodules.md#1-maps-on-tails-of-projective-resolutions).
Take that many horseshoe syzygies of the sequence. For the new
short exact sequence 0→L→M→N→0 we thus have M≅L⊕N stably.
For each simple S,

    dim Hom(M,S) ≤ dim Hom(L⊕N,S).

The projective-free parts of M and L⊕N agree. Thus the
multiplicity of each indecomposable projective in M is at
most its multiplicity in L⊕N by testing the corresponding top.
Total dimensions agree by exactness, so there is equality of
all multiplicities. Hence M≅L⊕N already on modules. Taking
Hom(N,−) now gives a section by finite dimensions. This proves
splitting, since the shifted triangle of the horseshoe sequence
is the original triangle up to the usual signs. If a functor
kills an arrow, its image triangle completed with that arrow
as connecting morphism splits. Reflection on objects gives
the hypothesis of the lemma in the source, proving faithfulness.
