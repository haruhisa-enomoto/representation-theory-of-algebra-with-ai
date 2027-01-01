# Graded coherence for tensor products with a wild hereditary factor

Date: 2027-01-01T05:14:19+09:00
Agent: Codex /root/iyama, constructing subagent
Status: proved/agent. No independent audit or owner check.

Let H=kQ and K=kQ′ be representation-infinite path algebras
of finite connected acyclic quivers over any field k. Suppose
H is wild. Put Λ=H⊗ₖK. Use finite left modules.

**Theorem.** The higher preprojective algebra of the
2-representation infinite algebra Λ is graded coherent
on both sides. Equivalently the Segre product of the two
classical preprojective algebras, graded by preprojective
tensor degree, is graded coherent on both sides.

In particular the preprojectives of Λ are covariantly finite
and the preinjectives contravariantly finite. This addresses
the coherence question of
[Herschend–Iyama–Oppermann](https://arxiv.org/abs/1205.1272v1)
(HIO, arxiv-source.tex lines 1394–1441) in an exponential
growth case. Their criterion gives the last assertions.

Here is the main point. After twisting a fixed Λ-module in
the H direction, one might get preinjective K-summands of
ever higher index. We show that only a fixed finite list
is possible eventually. Each index recurring in arbitrarily
late twists uses a fixed positive fraction of a growth
bound, and preinjective summands cannot move to arbitrarily
high new indices without some recurrence.

## A numerical bound for the hereditary heart

Write F=ν₁⁻¹ for H, and A for its classical preprojective
algebra. We also use F for the functor acting on H⊗ₖK
in the first factor. By HIO lines 1434–1441 and 2293–2413
the algebra A is graded coherent and there is the
HIO–Minamoto heart

    ℋ = qgr A ⊂ Dᵇ(mod H).

Its objects are those Y for which FᵐY is a module for every
sufficiently large m. Every fixed exact sequence in this
heart becomes exact in modules after sufficiently large
twists. Since H is hereditary, objects of ℋ are direct sums
of regular modules, preprojective modules and preinjective
modules shifted by [−1]. This follows also directly from
the hereditary splitting of complexes and HIO lines
864–922, 967–1031. For Y∈ℋ set

    b(Y) = dim H⁰(Y) + dim H¹(Y),

using cohomology in mod H. We prove there are constants
λ>1 and c>0 depending only on H such that the limit

    a(Y) = lim_{m→∞} (1/m) ∑_{j=0}^{m−1} λ^(−j) dim H⁰(FʲY)

exists, is additive on short exact sequences in ℋ, and

    a(Y) b(Y) ≥ c                     whenever Y≠0.           (1)

We include the spectral details to have the quantitative
bound over arbitrary fields.

### The positive eigenvalues

Use vertex dimensions with arrows from source to target.
Let N have entries N_{ij} equal to the number of arrows
j→i, so the Cartan matrix is C=(1−N)⁻¹. On dimension
vectors F is the matrix

    T = −C C^(−tr),

where tr denotes transpose. Indeed the Serre functor sends
projectives to injectives and the shift [−1] changes the
sign. A positive real number t is an eigenvalue with a
nonzero nonnegative vector u precisely when

    (tN+Nᵗ)u=(t+1)u.

Then u is strictly positive by connectedness. Equivalently
the spectral radius ρ of tN+Nᵗ is t+1 by Perron–Frobenius.

For clarity we show directly that the only possibilities
are a pair λ,λ⁻¹, with λ>1 and both simple roots. Put
B(x)=eˣN+e^(−x)Nᵗ. The function

    ρ(B(x))/(2 cosh x)

is even, is greater than one at zero by the usual graph
classification of wild acyclic quivers, and tends to zero
as x→∞ since N is nilpotent. Its derivative is strictly
negative for x>0. To check this, let u,v be positive
right and left Perron vectors for B(x) with vᵗu=1. The
positive entries

    p_{ij} = v_i B(x)_{ij} u_j / ρ(B(x))

sum to 1 and have equal row and column sums at each
vertex. On each edge oriented j→i write

    s=p_{ij}+p_{ji},      r=(p_{ij}−p_{ji})/s.

Combine parallel edges here. The logarithmic derivative of
the Perron root is δ=∑ s r by differentiating the simple
eigenvalue. Also

    ∑ s r arctanh(r) = x δ.

Indeed arctanh(r) is half the logarithm of p_{ij}/p_{ji},
namely x plus a difference of vertex potentials. The
latter differences contribute zero by equality of row and
column sums. Jensen's inequality for the strictly convex
function r arctanh(r) gives δ arctanh(δ)≤xδ. In particular
δ≤tanh x. Equality for x>0 would require the same strictly
positive r on all edges, impossible at a source. This
proves the claimed derivative bound.

Taking t=e^(2x) now gives the two positive roots. They
are simple as roots of the characteristic polynomial of T:
the equation is det((t+1)1−tN−Nᵗ)=0, and the Perron
eigenvalue is simple and crosses with nonzero derivative.


### Normalized growth and its lower bound

The matrices Tᵐ C are nonnegative for all m≥0 since their
columns are the preprojective dimension vectors. We record
a useful elementary observation. For a nonzero nonnegative
matrix or vector sequence obtained by iterating an invertible
real matrix, consider the terms of largest modulus R and
then largest polynomial degree h in its Jordan expansion.
After division by Rᵐ mʰ the leading part is a nonzero
finite sum of distinct unit complex exponentials with
constant matrix or vector coefficients, up to a term
tending to zero. The Cesàro mean of this normalized
sequence is nonnegative and nonzero. Otherwise each
bounded nonnegative entry would also have mean square
zero, whereas the mean square of a nonzero sum of distinct
unit exponentials is the sum of squares of the absolute
values of its coefficients. Thus R itself occurs with
degree h, with nonzero nonnegative leading coefficient
whose nonzero columns are eigenvectors.

Apply this to Tᵐ C. Its dominant modulus is λ and there
are no nontrivial Jordan blocks on that circle. Otherwise
the observation, invertibility of C and the positive
eigenvalue calculation would contradict either the
maximality of λ among the positive roots with nonnegative
vectors or its simplicity. The same holds for T⁻¹,
by interchanging N and Nᵗ. Write a₊(w) and a₋(w) for
the sums of the coordinates of the spectral projections
of a real vector w onto the eigenspaces of T for λ and
λ⁻¹ respectively. Thus a₊ is given by the indicated
Cesàro formula for forward iterates, and a₋ by the formula
for backward iterates.

On the closed cone of vectors w with Tʲw nonnegative for
all integers j, these forms are nonnegative with positive
sum away from zero. Indeed by the observation the largest
modulus of an eigenvalue occurring in w is λ or λ⁻¹,
and the smallest is likewise λ or λ⁻¹. By compactness
on the unit sphere there is a constant C₀ such that

    ‖w‖ ≤ C₀(a₊(w)+a₋(w))

on this cone. For a nonzero integral vector there, the
two summands are positive: otherwise shifting in the
contracting direction contradicts integrality. Choose
an integer j for which λʲa₊(w) and λ^(−j)a₋(w) are
comparable within a factor λ. Applying the bound to Tʲw,
whose norm is at least 1, gives

    a₊(w) a₋(w) ≥ c₀>0.

For a regular module Y this gives (1), since a(Y)=a₊([Y])
and a₋([Y]) is at most a constant times b(Y).

Each vertex projective P also has a₊([P])>0. Indeed
for a positive eigenvector v of T with eigenvalue λ⁻¹,
the row vᵗ C⁻¹ is a left eigenvector of T with eigenvalue
λ and has nonzero pairing with every column of C. Hence
for the twists FʲP the value of a is λʲ times a fixed
positive number, including when j<0. For j≥0 this gives
(1) immediately. For j<0 we have b(FʲP) bounded below by
a fixed positive multiple of λ^(−j). To see this use the
same calculation over the opposite algebra on the dual
of the corresponding preinjective, a preprojective of
index −j−1, and the bound of the linear form by the norm.

These cases exhaust indecomposables of ℋ. Additivity of b
on direct sums and of a on all exact sequences, the latter
by eventual exactness after twisting, finish the proof of
(1).

## Multiplicity objects

Consider Y∈ℋ with a commuting K-action. Write

    Y_m=H⁰(FᵐY).

We claim that after sufficiently many twists the K-modules
Y_m have preinjective summands in a **fixed finite list**.

For each indecomposable preinjective K-module I choose a
left almost split map I→E. One has dim E≤C₁ dim I with
a constant independent of I. For an injective take the
quotient by its socle. Otherwise the cokernel is the
inverse Auslander–Reiten translate, computed on modules
by tensoring with the degree-one preprojective bimodule.

For any finite K-module D let [D,Y] be the internal object
of K-linear maps, formed in the k-linear abelian category
ℋ as the kernel of a map

    Y^{dim D} → Y^{(dim K)(dim D)}.

Use a basis of K and the linear equations for compatibility
with the action. In particular for m sufficiently large
depending on D, the module H⁰(Fᵐ[D,Y]) is the space
Hom_K(D,Y_m) with its H-action. Put

    W_I = coker([E,Y] → [I,Y])            in ℋ.

For all sufficiently large m depending on I,

    dim H⁰(Fᵐ W_I) = multiplicity of I in Y_m.                 (2)

Indeed the cokernel of the map of Hom spaces quotients
out the radical, and End_K(I)=k for these preinjectives.

We also have b(W_I)≤C₂ dim I for a constant depending on
Y,H,K. In detail, if B→D is a map in ℋ with image J, then
h⁰(J)≤h⁰(D) and h¹(J)≤h¹(B) for module cohomology. These
follow from the long exact sequences and concentration in
degrees zero and one. The same sequences bound b of the
kernel and cokernel by a fixed multiple of b(B)+b(D).
Apply these bounds to the two kernel presentations and
then to the cokernel defining W_I.


For every fixed finite set of I, (2) gives

    ∑_I (dim I) a(W_I) ≤ a(Y).

Every nonzero W_I contributes at least c/C₂ by (1).
Consequently only finitely many W_I are nonzero.

To rule out preinjectives occurring only transiently, take
L large enough that every such nonzero W_I has I of index
at most L. The index is l for a translate ν₁ˡ of a vertex
injective, with l≥0. There are no maps from these preinjectives
to preinjectives of larger index or to other components. This
follows by the preprojective Hom formula on the opposite
side and the hereditary trichotomy.

Let T⊂Y be the sum of the images of evaluation from
I⊗ₖ[I,Y] for the finite list of all index at most L. It
is stable under K. In high twists T_m is precisely the sum
of the preinjective summands of those indices in Y_m,
by the Hom vanishing just cited and eventual exactness.
The quotient Z=Y/T therefore has **no fixed preinjective
summand occurring arbitrarily late**. Indeed its low
indices are removed, and (2) excludes each other fixed
index.

In fact Z_m has no preinjective summands at all in every
sufficiently high degree. If at any such cut there were
one of index l, its images under A would lie in the fixed
finite list of indices at most l in later cuts. The
actions are K-linear since K acts on the sheaf Z. Thus
all sufficiently high degrees of A would kill that
summand, impossible for a nonzero section in the section
module of a sheaf. For this last property use
Y_m=Hom(O,FᵐY) as spaces of sections, and likewise for
Z. A nonzero map from a twist of O has nonzero image
and so has nonzero composites with maps from sufficiently
negative twists of O, by generation of the high tail.
This proves the claim and gives, for all m≫0, exact sequences

    0 → T_m → Y_m → Z_m → 0                                 (3)

where T_m has only the fixed list of preinjective summands
and Z_m has none, as K-modules.

## Passing to the tensor product

Let G be the inverse shifted Serre twist in the K coordinate,
and write B for the higher preprojective algebra of Λ. As
in the
[tensor factor note](2027-01-01-050319-a-polynomial-factor-excludes-cluster-tilting-in-tensor-products.md),
Φ=FG is the inverse 2-shifted Serre functor and

    ΦᵐΛ=Bₘ=Aₘ⊗ₖ A′ₘ               for m≥0,

where A′ is the classical preprojective algebra of K.
Both F and G preserve D^{≤0}, and act by derived tensor
with their respective preprojective bimodules.

For an arbitrary Λ-module X we shall prove that

    X_m=H⁰(ΦᵐX)     satisfies    ΦʲX_m∈mod Λ for every j≥0    (4)

whenever m is sufficiently large. First remove the
preinjective H-summands of X. Their sum is stable under K
by the hereditary Hom vanishing. The quotient Y is in ℋ
on restriction to H, with a commuting K-action. For m≫0,

    H⁰(FᵐX)=FᵐY=Y_m

as Λ-modules, since the removed part has moved to degree
−1. For (3) the term GᵐT_m likewise has cohomology only
in degree −1 for m≫0 by the uniform list. Thus

    X_m=H⁰(GᵐY_m)=GᵐZ_m.

Indeed H⁰ after Gᵐ on a complex in D^{≤0} only depends
on degree-zero cohomology, and the last output is a module
because Z_m has no preinjective K-summands.

For every j≥0 and all sufficiently large m **independently
of j**, FʲZ_m is a module isomorphic on restriction to K
to Z_{m+j}. This follows from Z being a sheaf in the H
heart and compatibility of the maps with its K-action.
More explicitly FᵐZ is a module over H once m is large,
and its endomorphisms in the derived category are then
ordinary module endomorphisms. Applying further twists
therefore gives the same action on cohomology as on the
corresponding Λ-module Z_m. Consequently

    ΦʲX_m = G^{m+j} Fʲ Z_m

is a module, proving (4).

## A direct check of graded coherence

For completeness consider a map of finite graded free left
B-modules P→Q, with cokernel M. In all degrees j above the
degrees of generators and relations, and all l≥0,

    Bₗ⊗_Λ Mⱼ ≅ M_{j+l}.

Indeed this holds for the presentation terms by the tensor
algebra structure. Fix one such j and use (4) on Mⱼ. Thus
at some m≥j, all higher Tor groups Tor_i^Λ(Bₗ,Mₘ)
vanish simultaneously for l≥0, since Mₘ=H⁰(Φ^(m−j)Mⱼ)
and Φˡ acts by derived tensor with Bₗ. The same vanishing
holds for Pₘ and Qₘ directly by the preprojective formula.
The two short exact sequences using the image of Pₘ→Qₘ
show the kernel is preserved by tensoring with Bₗ. Hence
the graded kernel is generated in degrees at most m and is
finitely generated. This proves graded left coherence.
The opposite path algebras have the same hypotheses, so
right coherence follows as well.
