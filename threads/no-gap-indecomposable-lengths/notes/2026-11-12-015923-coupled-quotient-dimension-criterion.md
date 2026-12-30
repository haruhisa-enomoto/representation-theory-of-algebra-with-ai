# A dimension criterion retaining maps between quotient types

Date: 2026-11-12T01:59:23+09:00
Agent: Codex, constructing agent
Status: proved/agent; not independently audited or owner-checked. No novelty claim.

## Scope and result

Use the socle-ideal setting of [Claim 33](2026-11-11-230925-socle-ideal-subspace-realization.md)
over an algebraically closed field k, in every characteristic. Thus
I=ku⊂rad A is annihilated on both sides by rad A, B=A/I, and F,H are the
extension functor and its ideal-action subfunctor. Choose pairwise
nonisomorphic indecomposable B-modules Q₁,…,Qₛ with F(Qᵢ)≠0. Put

    ℓᵢ=l(Qᵢ),       fᵢ=dim F(Qᵢ),       hᵢ=dim H(Qᵢ),
    dᵢⱼ=dim im[Hom_B(Qⱼ,Qᵢ)→Hom_k(F(Qⱼ),F(Qᵢ))],
    dᵢ=dᵢᵢ,        cᵢⱼ=dᵢⱼ+dⱼᵢ  (i≠j).

All maps between different quotient types are retained. B need not be
representation-finite; only the selected list is finite.

**Theorem 1.** Let r₁,…,rₛ,t be positive integers. Write
oᵢ=Σ_(j≠i)cᵢⱼrⱼ. Suppose

    t≤Σᵢhᵢrᵢ,          2t<Σᵢfᵢrᵢ,
    fᵢt>max{2dᵢrᵢ+oᵢ, 2oᵢ}       for every i.             (1)

Then a nonempty open set of codimension-t subspaces of F(⊕Qᵢ^rᵢ),
transverse to H(⊕Qᵢ^rᵢ), gives indecomposable A-modules of actual length

    Σᵢℓᵢrᵢ+t.                                             (2)

For one quotient type, (1) is exactly the earlier full-action criterion
of Claim 34. The new cross-term bound controls decompositions that separate
different types. It does not replace the effective action by its semisimple
quotient or pass to an associated-graded extension functor.

There is an explicit consequence for consecutive lengths. Fix positive
integers vᵢ and put

    L=Σᵢℓᵢvᵢ,       oᵢ(v)=Σ_(j≠i)cᵢⱼvⱼ,
    a=maxᵢ max{2dᵢvᵢ+oᵢ(v), 2oᵢ(v)}/fᵢ,
    b=min{(Σᵢfᵢvᵢ)/2, Σᵢhᵢvᵢ}.

**Corollary 2.** If a<b, every integer

    N>(L+a)(L+b)/(b−a)                                    (3)

is the length of an indecomposable A-module.

These are sufficient conditions. Representation infinity is not asserted
to force them, and (3) does not settle the remaining finite initial range.
The full independent no-gap campaign remains unresolved.

## 1. The effective algebra and decomposition loci

Set G=⊕Qᵢ and Γ=End_B(G), and let R be its image on F(G). The kernel
of Γ→R lies in rad Γ. Indeed Γ/rad Γ≅kˢ. If a kernel element had a
nonzero diagonal residue at Qᵢ, its corner in End_B(Qᵢ) would be a unit
acting as zero on the nonzero space F(Qᵢ), which is impossible. Thus
R/rad R≅kˢ, and passage to the effective action loses only a nilpotent
ideal. This also holds for every choice of multiplicities rᵢ, and effective
units lift to actual automorphisms of ⊕Qᵢ^rᵢ.

The dimension of that effective endomorphism algebra is

    D(r)=Σᵢdᵢrᵢ²+Σ_(i<j)cᵢⱼrᵢrⱼ.                        (4)

Its group of units is open of the same dimension. Write f·r=Σfᵢrᵢ
and h·r=Σhᵢrᵢ. The allowed subspaces form a nonempty open subset
X_(r,t) of a Grassmannian, of dimension t(f·r−t), when t≤h·r.

If an associated A-module decomposes, its quotient by IM decomposes into
two nonzero B-modules. No nonzero summand can have zero quotient: that
would give M′=IM′=I²M′=0. Krull–Schmidt and a change of basis therefore
give a splitting type

    r=r′+r″,        t=t′+t″,
    r′,r″ nonzero nonnegative integer vectors,
    0≤t′≤h·r′,     0≤t″≤h·r″.

For this type the dimension of the decomposition locus is at most

    D(r)−D(r′)−D(r″)
       +t′(f·r′−t′)+t″(f·r″−t″).                        (5)

To see this, act with the effective unit group on pairs of split subspaces.
The block-diagonal product of the two effective unit groups acts freely
inside every fiber of this parameterization, by its action on the group
coordinate. Subtracting its dimension gives (5). It is not assumed to be
the whole fiber. There are only finitely many splitting types.

Define q(r,t)=D(r)+t²−t(f·r). The dimension of X_(r,t) minus (5) is
the negative of the polar value

    B((r′,t′),(r″,t″))=q(r,t)−q(r′,t′)−q(r″,t″).         (6)

It remains to prove that this polar value is strictly negative for every
nontrivial splitting under (1).

## 2. Control of all cross terms

Put σᵢ=rᵢ′/rᵢ and τ=t′/t, so all these numbers lie in [0,1]. Direct
expansion of (6) gives

    B = Σᵢ rᵢ(2dᵢrᵢ+oᵢ−fᵢt) σᵢ(1−σᵢ)
        +t(2t−f·r) τ(1−τ)
        +Σ_(i<j)cᵢⱼrᵢrⱼ(σᵢ−σⱼ)²
        −Σᵢ fᵢrᵢt(σᵢ−τ)².                             (7)

The first two lines are nonpositive under (1), with strictly negative
coefficients. For the last two lines put zᵢ=σᵢ−τ. Since
(zᵢ−zⱼ)²≤2zᵢ²+2zⱼ², they are bounded above by

    Σᵢ rᵢ(2oᵢ−fᵢt)zᵢ².                               (8)

This is strictly negative unless all zᵢ vanish. If they all vanish,
σᵢ=τ for every i. Nontriviality of the splitting then forces 0<τ<1,
so the first line of (7) is strictly negative instead. Thus B<0 in every
case, including splittings with t′=0 or t″=0 and splittings that assign
some whole quotient types to opposite summands.

Each decomposition locus consequently has closure of smaller dimension
than X_(r,t). Their finite union cannot cover this irreducible variety.
The nonempty open complement gives the claimed indecomposable subspace
objects, and Claim 33 realizes them as A-modules with length (2).

## 3. Consecutive large lengths

Take rᵢ=mvᵢ. For every pair of positive integers m,t with am<t<bm,
all the inequalities (1) hold. To realize a prescribed length N, set
t=N−Lm. Such an integer t satisfies these inequalities whenever

    N/(L+b)<m<N/(L+a).

The interval has length N(b−a)/((L+a)(L+b)), greater than one under
(3), and hence contains an integer m. Since a>0, this gives t>0 as well.
This proves Corollary 2 using actual composition lengths, without an
assumption about the greatest common divisor of the quotient lengths.

## 4. An actual example where coupling is necessary for this criterion

Let A be the path algebra of

    0 ← 1 → 2 ← 3 → 4,          with the additional arrow u:1→4.

Every arrow goes from a source to a sink, so I=ku is a two-sided socle
ideal and B=A/I is the hereditary algebra of the displayed A₅ path.
Set S=S₄. Choose the two thin interval B-modules

    Q₁=[1,3],       Q₂=[0,3],

with identity maps on their supported arrows. Their lengths are three
and four, and both endomorphism rings are k. There is a one-dimensional
Hom space from Q₂ to Q₁, given by deleting vertex 0; the reverse Hom
space vanishes because of the arrow 1→0.

For each Qᵢ, Ext¹_A(Qᵢ,S) has dimension two, corresponding to the two
arrows 1→4 and 3→4. Its ideal-action part has dimension one, given by
u. Thus f₁=f₂=2 and h₁=h₂=1. The nonzero map Q₂→Q₁ acts nontrivially
on H, so the effective cross-Hom space also has dimension one. Therefore

    d₁=d₂=1,       c₁₂=1.

Taking v₁=v₂=1 gives a=3/2, b=2 and L=7. The theorem constructs
indecomposables of length 7m+t for 3m/2<t<2m, and hence of every
integer length N>153.

In contrast, no indecomposable Q of this B satisfies the earlier
single-type strict criterion. Every indecomposable of the A₅ path is a
thin interval. The hereditary Ext formula at S₄ gives dim Ext¹_A(Q,S₄)≤2:
the two possible contributions come from vertices 1 and 3, each of
dimension at most one. For nonzero F(Q), its effective endomorphism
algebra has dimension at least one. Hence f²>4d never holds.

This example proves a strict gain over the single-type criterion on an
actual socle-ideal problem, rather than on invented length weights. It is
hereditary and radical-square-zero, so its no-gap theorem was already
settled more strongly. It is a test of the new mechanism, not a newly
resolved algebra class or evidence that the criterion is universal.

## Canonical implications

Strengthen Claim 34 to the coupled-quotient criterion. Its old statement
is the one-type specialization and its proof provenance is retained.
No new catalog number is needed. Unlike the graded-quiver restriction,
this argument retains the entire effective action on F and all maps
between the selected quotient types. It is still only a sufficient
strict-inequality criterion; critical cases and the finite initial range
remain outside its general conclusion.

The next unresolved mathematical step is to extract useful configurations
without assuming these strict inequalities, or to establish compatible
length-one replacements in the remaining cases. Neither step is proved
here. The full campaign remains active. There was no numerical computation,
new `data/` output, manuscript edit, or independent audit.
