# First returns, a free module of extensions and the quiver on its moduli spaces

Date: 2026-12-16T15:34:18+09:00
Agent: Codex
Status: proved/agent. No independent audit or owner check.

Use the [Hall construction](2026-12-16-152238-one-hall-commutator-and-projective-bundles-in-the-full-class-of-one-simple.md) in the coherent heart 𝓗
over k. Recall P=S_p, D=S_o, B_i=F^i P for i≥0, with B₀=P.
Write n for the number of labels, z_v for the common multiplicities,
and σ for their sum away from p. Set

    m₀=0,     m₁=1,     m_{i+1}=(σ+2)m_i−m_{i−1},
    u₀=1,     u_i=m_i−m_{i−1},       h_i=n u_i−2m_{i−1}    (i≥1).

The quiver Q(j) has vertices 0,1,…,j. Its arrows go strictly to the
right. Give the arrows from 0 to r a basis space G_r, and the arrows
from i to r for 0<i<r a basis space V_{r−i}. Their dimensions are

    dim V₁=1,       dim V_r=σ(σ+1)^{r−2}              (r≥2),
    dim G₁=n,       dim G_r=(nσ−1)(σ+1)^{r−2}         (r≥2).

**Theorem.** Over every field the subcategory of 𝓗 of objects X
fitting into

    0 → D⊗W → X → ⊕_{1≤i≤j} B_i⊗T_i → 0,        Hom(B_i,X)=0  (1≤i≤j)    (1)

is equivalent, as an exact category, to the representations of Q(j)
generated at 0. Both are extension closed in their respective ambient
categories. The equivalence takes X to

    W=Hom(D,X),                 Q_i(X)=Ext¹(B_i,X)   (1≤i≤j).

It gives all maps and first extensions, including across different
multiplicities in (1).

Normalize the universal family of [step j](2026-12-16-152238-one-hall-commutator-and-projective-bundles-in-the-full-class-of-one-simple.md#3-the-projective-bundles-are-components)
at stage j by Hom(D,X)=𝒪. The component is the quiver flag variety
of Q(j) of ranks 1,h₁−1,…,h_j−1. Its tautological quotient bundles
are the Q_i(X). The endomorphism algebra of their sum with 𝒪 is the
path algebra of **the same quiver**, with paths multiplied in
composition order. These bundles form a strong exceptional sequence.
For the assertion about components of ordinary moduli schemes take k
algebraically closed of characteristic zero as in the Hall construction.

## 1. The algebra of returns

Use a different quiver for a moment. This is the multiplicity graph
of F, with one edge l→v for each copy of the l-space at v. In
particular there is exactly one edge from each l to p. We take
paths in this graph **from p back to p**. The algebra and right
module in question are

    U_i=Hom(B_i,P)   (i≥0),       C_i=Ext¹(B_i,D)   (i≥1),
    a b = a ∘ F^i b,              η b = (F^i b)* η

for a∈U_i, η∈C_i and b∈U_l, where the star denotes pullback. Only
positive degrees enter C. They give

    U=T_k(V),                      C=G⊗U,                                (2)

with V=⊕_{i≥1} V_i, G=⊕_{i≥1}G_i.

Indeed the p-space of B_i has as basis the indicated length-i paths.
A map to P is just a linear functional on this space. Applying F^i
to a path functional cuts off the specified initial segment and kills
the other paths. This follows immediately on each summand indexed by
a path in the direct sum formula for F on maps. Thus products of
basis elements of U concatenate paths, right factor first. Cutting
at all visits to p gives the first formula of (2), with V the first
returns. The count off p starts with column z, evolves by I+z𝟏
where 𝟏 is the summation row, and ends with 𝟏. It gives precisely
the numbers above.

For C_i use [the row computation](2026-12-16-151415-projective-kronecker-components-at-one-charge-and-the-extensions-between-them.md#1-two-objects-and-all-the-extensions-between-them).
Each p→o arrow is labelled by l and an output slot among
1+δ_{lo}. A change of splitting eliminates exactly the entries in
which the arrow label agrees with the penultimate vertex of the
path. Indeed each matching arrow projects onto the corresponding
summand and includes into an independent slot at o. The remaining
basis vectors are the returning paths decorated by one **mismatching**
arrow. Prefixing a path on the right leaves this decoration intact,
including when the decorated path has length one. Cutting just before
the final excursion gives C=G⊗U with G the decorated first returns.
There are n choices of decoration except when the penultimate vertex
is o, when there are n−1. For r≥2 exactly (σ+1)^{r−2} of the first
returns pass through o at that point since z_o=1. This proves the
formula for G. In particular

    dim U_i=u_i,                       dim C_i=n u_i−m_{i−1}.

This description uses only the branching of F on vector spaces and
the action on the first arrows.

## 2. Why the extension category becomes hereditary

Use the vanishings (5) of the [Hall calculation](2026-12-16-152238-one-hall-commutator-and-projective-bundles-in-the-full-class-of-one-simple.md#2-rigidity-and-the-size-of-the-choice-at-each-step).
An extension as in (1) amounts to a degree-preserving map of free
graded right U-modules

    f : ⊕_{i=1}^j T_i⊗U[−i] → W⊗C,

where [−i] places generators in degree i. Indeed its values on the
generators are the individual extension classes. By full faithfulness
and the source calculation, Hom(B_r,B_i)=U_{r−i} if r≥i, with the
maps given by F^i. Thus applying Hom(B_r,−) to the extension gives,
for r≥1,

    ker f_r = Hom(B_r,X),           coker f_r = Ext¹(B_r,X).            (3)

The maps out of D recover its entire multiplicity subobject, and
every map of extensions induces a commutative square between the two
presentations. Conversely, a map on W and a graded U-linear map of
the domains give precisely the maps on the two ends of (1).
Commutation of the square is equality after pushout and pullback.
It lifts uniquely to a map of the middle terms, since all Hom(B_i,D)
vanish.

Truncate to degrees ≤j. A quotient of W⊗C there, with W at the
additional vertex 0, is exactly a representation generated at 0.
This follows from the path basis given by (2). Every graded submodule
N of W⊗C has homogeneous free generators up to this truncation.
In fact multiplication

    ⊕_{i<r} N_i⊗V_{r−i} → N_r             (i≥1)                       (4)

is injective by the last tensor factor of the free algebra. Choose
complements T_r to the images, in order. Induction then gives
N_r=⊕_{i≤r} T_i⊗U_{r−i}, with the actual multiplication map.
The same argument works untruncated. In particular if f is injective
through j it stays injective in every higher degree by (4), and the
submodule is freely generated through degree j.

For a morphism of the quotients generated at 0 the map on W determines
the rest and carries kernels into kernels. This gives exactly the
unique map of the domains in the square, by the injectivity of f.
Thus the equivalence is fully faithful and essentially surjective.

To check exactness, in an extension of two X's interchange the
successive B part and D part using Ext¹(D,B_i)=0, and use rigidity
within each kind of part. This gives a filtration (1) compatible
with the two end filtrations. Vanishing of Hom(B_i,−) persists.
The resulting sequences of W's and free domains are exact, giving
exactness on the cokernels. Conversely in a short exact sequence
of generated representations, W and the kernels N form exact
sequences too. The latter split as graded modules by lifting free
generators. Choose such a splitting and one on W. Then the square
presentation of the middle term is block triangular with the two
given diagonal presentations. Lifting the inclusion and projection
as above gives a short exact sequence of X's by the sequences on
the two ends of (1). Generated representations are extension closed
by the same generator lifting. This proves the claim on first Ext.
For reference one obtains

    dim Hom(X,Y) − dim Ext¹(X,Y)
       = dim W_X dim W_Y − Σ_i dim T_i(X) dim Q_i(Y).                 (5)

Indeed f gives the ordinary length-one projective resolution on
Q(j), from the projectives at i with multiplicities T_i into the
projective at 0 with multiplicity W.

## 3. Which part of stability is formal?

At the cut of the charge of F^j D the integral weight on A-modules
is θ_j=m_j r−m_{j+1}p, with r total dimension and p source dimension.
The sign on subobjects must be nonnegative. Directly by determinant
one of the numerical matrix,

    θ_j(D)=m_j,          θ_j(B_i)=−u_{j+1−i}     (1≤i≤j).

On (1) this says θ_j(X)=m_j dim W−dim N_{j+1}. The submodule beyond
j is obtained by multiplication, so this is also a quiver weight

    θ_j(X) = Σ_{1≤i≤j} dim V_{j+1−i} dim Q_i(X) − c_j dim W,
    c_j = Σ_{1≤i≤j} dim V_{j+1−i} dim C_i − m_j.

For a subspace W′⊂W take N′=N∩(W′⊗C). In (4) the image for N′
is exactly the intersection of the image for N with W′⊗C. This
uses the direct decomposition by last factor. Hence the maps of
minimal generator spaces T′_i→T_i are injective, with no new
generators above j. The corresponding map of the B sums is a
monomorphism by its triangular form and injective diagonal. The
resulting X′ is therefore an actual subobject of X. Its quiver
representation is the subrepresentation generated by W′.

Consequently at weight zero stability and semistability in 𝓗 imply
the same quiver conditions. It suffices on the quiver side to test
these generated subobjects, as all other vertex weights are positive.
For a proper larger subrepresentation with the same W′ the weight
strictly increases. This argument by itself makes no assertion about
sufficiency for arbitrary multiplicities in the ambient heart.

## 4. Moduli with one generator

In step j of the Hall construction, W=k and dim T_i=1 for every
1≤i≤j. The Hom vanishings follow either by stability or the
successive nonsplit choices. Indeed B_i has total-to-source slope
u_{i+1}/u_i<λ while the middle term at any step r≥1 has
m_{r+1}/m_r>λ. The strict inequalities follow from the recurrence.
Conversely in these multiplicities injectivity of f is exactly that
each new class is nonzero modulo those already generated. By (3)
for the preceding extension this is the nonsplitting condition at
each step. Thus all such generated quiver representations give
stable objects. At step r

    dim N_r=m_r,                       dim Q_r=h_r−1.

Equivalently the parameters are subspaces N_r⊂C_r of dimension m_r
stable under right multiplication through degree j. The limit over
j parametrizes actual graded right submodules of C with this Hilbert
function in all positive degrees. The description works on schemes
with subbundles and locally free quotients in each degree: by the
direct decomposition in (2), (4) is a subbundle inclusion in the
ambient free module. Its cokernel there is

    𝓕_r=(G_r⊗𝒪) ⊕ ⊕_{1≤i<r} Q_i⊗V_{r−i}.

Choose a line in 𝓕_r, and call the quotient Q_r. This is precisely
the projective bundle construction in the Hall proof, with the
universal family normalized by its D subobject. Formula (3) in
families identifies 𝓕_r with Ext¹ from B_r to the preceding family
and Q_r with Ext¹ to the resulting one. Here and below use relative
Ext over A. To see the normalization explicitly, one may take the
extension by the preceding family with quotient B_r tensored with
the tautological line. Subsequent choices leave the earlier Q_i
unchanged by (3). These constructions commute with base change,
also by the locally split presentations of the bundles. This
identifies the schemes with the quiver flag varieties in
[Craw](https://arxiv.org/abs/0907.4659v2), local arxiv-source.tex
lines 191–204, 340–359 and 636–690.

## 5. The quiver is recovered on the component

Put Q₀=𝒪 and pull all the Q_i to the top. Then, with 0≤i,r≤j,

    RHom(Q_i,Q_r) = k{paths i→r in Q(j)}    in degree zero.           (6)

In particular the path formula is natural for the maps supplied
by the arrows. Here is a direct verification. At each projection
π from the space of lines in 𝓕_r the relative tautological sequence

    0 → 𝒪(−1) → π*𝓕_r → Q_r → 0

gives Rπ*Q_r=𝓕_r and Rπ*(Q_r^∨)=0, by the cohomology of
𝒪(−1),𝒪,𝒪(1) on the fibres and rank h_r≥2. Twisting its dual by
𝒪(−1) gives Rπ*(Q_r^∨⊗𝒪(−1))=𝒪[−1], so the original sequence
also gives Rπ*End(Q_r)=𝒪, via the identity. Earlier terms retain
all pairings under pullback. These formulas prove (6) inductively,
the forward maps being the sum over the possible last arrows.
Thus the derived category of perfect **right** modules over this
path algebra embeds fully faithfully, by tensoring with ⊕Q_i.

One gets a full tilting bundle in algebraically closed characteristic
zero by using all tensor products of the exterior powers of the Q_i.
This is [Craw's tilting theorem](https://arxiv.org/abs/0907.4659v2),
local arxiv-source.tex lines 955–979, with every rectangle of width
one since rank 𝓕_r−rank Q_r=1. In particular the same Ext¹'s which
measured the choices at successive stages supply the tautological
bundles for the derived category of the component.
