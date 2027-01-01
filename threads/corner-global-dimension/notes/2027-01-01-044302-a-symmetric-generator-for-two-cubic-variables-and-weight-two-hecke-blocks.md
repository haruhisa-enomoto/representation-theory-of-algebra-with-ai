# A symmetric generator for two cubic variables and the weight-two Hecke blocks

Date: 2027-01-01T04:43:02+09:00
Agent: Codex (/root/corners, constructing agent)
Status: proved/agent, without independent audit or owner check

Over any field the algebra

    R=k[x,y]/(x³,y³)

has a generator G with gl.dim End_R(G)=3 whose additive closure
is invariant under swapping x and y and under arbitrary separate
automorphisms of the two cyclic algebras. It contains every tensor
product of two indecomposable modules of the cyclic factors.

Consequently the corner, generator and representation dimensions
are three in all the following cases.

* A type A Hecke block of quantum characteristic three and weight
  two, over any field of characteristic different from two.
* A block of a finite group in characteristic three with defect
  group C₃×C₃ whose intersections with conjugates are products
  of common cyclic coordinate subgroups, including the normalizer
  action on the two factors. This includes the indicated blocks of
  symmetric and alternating groups and their central covers of
  order prime to three.
* The corresponding C₃×C₃-defect blocks of GLₙ(s) in cross
  characteristic three over the splitting fields used in the
  [general linear group result](2027-01-01-043124-abelian-defect-blocks-of-general-linear-groups-and-permutation-group-covers.md).

In particular kS₆, kS₇ and kS₈ in characteristic three, and the
corresponding alternating group algebras, all have the exact
value three. This closes the only gap for abelian defect in
symmetric and alternating groups at this prime.

The construction uses both orientations of the full flags in
[the cubic flag proof](2026-12-05-001942-schur-corners-flags-and-quadratic-monomials.md#the-cubic-truncation-over-any-field),
adapted there from hexagon:2612.00178v1. Joining the two
approximation maps introduces a kernel involving two competing
decompositions of xyM. A single extra module suffices to deal
with this kernel.

## The generator

Let Gₓ consist of the compressions of all epimorphism chains

    V₀ → V₁ → V₂

over k[y]/y³, with x acting by the arrows and zero on the last
term. The definition includes chains ending in zero. Use Gᵧ
for the exchanged variables. We treat these as additive classes
closed under summands. They have finite type by the
[finite flag classification](2027-01-01-030800-separate-powers-in-two-variables-and-a-weighted-bound.md#the-finite-flags).
Equivalently the displayed compressions are the modules graded
in x-degree 0,1,2, generated in x-degree zero, with y preserving
that degree. The regular module, the modules R/(xⁱyʲ) and all
rectangular quotients R/(xⁱ,yʲ) have both gradings.

Put A=R/(x²y²). Use one more module E with generators m,v and
relations

    x²y²m=0,             xv=x²ym,                yv=0.             (1)

It has vector space A m ⊕ k v, since the displayed actions are
consistent and force every word on v of positive length into A m.
The first relation follows from the other two. The module is
isomorphic to its swap by replacing v with xym−v. Its presentation
is preserved up to isomorphism by replacing x,y by x times a unit
in k[x] and y times a unit in k[y]. Indeed if the units are a,b,
use the new generator abv in place of v for the new actions.
The two flag classes are also invariant under separate cyclic
automorphisms. For example a change y↦yb simply twists the
coefficient algebra for Gₓ. Replacing x by xa(x) on a compressed
chain again gives a compressed chain: the original degree-zero
term generates, and the subspace in position i can be taken to
be the image of that initial term under (xa(x))ⁱ. These form a
direct sum by the triangular change with invertible constant
coefficient, and are stable under y.

Let G be a finite additive generator of Gₓ, Gᵧ and E together.
It remains to prove the global dimension bound.

## Two approximations and their joint kernel

Let M be a finite R-module. We can split off its projective
summands, so x²y²M=0. Indeed any element on which x²y² acts
nontrivially generates a free submodule, since every nonzero
ideal contains the socle. It splits by self-injectivity.

Define

    Pₓ=⊕_{i=0}² xⁱM,          Pᵧ=⊕_{j=0}² yʲM,

with the corresponding variable acting forward by one position
and the other acting internally. The sum of the natural maps

    P=Pₓ⊕Pᵧ → M

is an epimorphism through which all maps from Gₓ and Gᵧ factor.
Indeed on an x-flag each position maps into xⁱM by surjectivity
of the successive arrows, so placing the components in those
positions gives a lift. The y-argument is identical.

Write F(M) for the module with components xⁱyʲM for 0≤i,j≤2,
both actions moving one step forward. For z∈xⁱyʲM write
[z]_{ij} for the corresponding vector. Set Z=xyM. There is
an exact sequence

    0 → F(Z) → F(M) → P → M → 0.                                 (2)

The middle map sends [z]_{ij} to ([z]ᵡᵢ,−[z]ʸⱼ), using the
position notation on the two flags. The first map sends a
vector [z]_{ij} of F(Z) to

    [z]_{ij} − [z]_{i+1,j} − [z]_{i,j+1} + [z]_{i+1,j+1}.

All entries exist since z∈x^{i+1}y^{j+1}M. These are module
maps, including at the boundary of the rectangle. To see
exactness, the image in P spans its kernel over M by first
handling each noninitial position and then the pair of initial
ones. The displayed differences are independent and exhaust
the kernel in F(M): use them in decreasing total position to
eliminate all entries with both indices positive. A remaining
kernel element supported on the axes must vanish by its images
in the two flags.

Put K=ker(P→M), and write u(z)=([z]ᵡ₀,−[z]ʸ₀)∈K for z∈M.
For any subspace V of M put F(V) equal to the submodule of F(M)
generated at (0,0) by V. Thus its component at (i,j) is xⁱyʲV.
It belongs to both flag classes. A decomposition of M as vector
space that splits all the subspaces ker(xⁱyʲ) gives a corresponding
direct sum decomposition of F(M). This follows by taking images
in each position.

## Splitting the subspaces

Use the following notation for subspaces of M:

    X=ker x,       Y=ker y,       Aₓ=ker x²,        Aᵧ=ker y²,
    C=ker xy,      Dₓ=ker x²y,    Dᵧ=ker xy²,
    T=Aₓ∩Aᵧ∩C.

These seven kernels are all the possibly nontrivial ones in the
rectangle. Note that Z⊆T by x²y²M=0. Define a space of residual
relations

    U = (Z∩(X+Y)) / ((Z∩X)+(Z∩Y)).

Choose representatives z₁,…,z_b of a basis, and write

    zₗ=xy mₗ = hₗ+vₗ,           hₗ∈X,      vₗ∈Y.

Then hₗ,vₗ∈T. In fact if z∈T∩(X+Y) and z=h+v with h∈X,
v∈Y, then h∈Aᵧ because z,v∈Aᵧ and v∈Aₓ because z,h∈Aₓ.
Both lie in C. Thus T∩(X+Y)=(T∩X)+(T∩Y). A second observation is

    xy(Dₓ+Dᵧ)=(Z∩X)+(Z∩Y).

Consequently the mₗ are independent modulo Dₓ+Dᵧ.

We can choose a vector space decomposition

    M = T ⊕ W₀ ⊕ ⊕ₗ k mₗ                                      (3)

splitting all seven kernels. First choose a complement to T
in Dₓ+Dᵧ preserving X,Y. Such a complement exists by the displayed
intersection property: extend projections X→T∩X and Y→T∩Y
agreeing on X∩Y to a projection onto T that is the identity
on T. The other five subspaces contain T and are therefore also
preserved. Finally extend the decomposition using the mₗ and
other vectors complementary to Dₓ+Dᵧ, which contains all seven
kernels. This proves (3). In particular F(k mₗ) is a copy of A,
and xmₗ,ymₗ belong to Dₓ∩Dᵧ, since x²y²M=0.

Inside T take the decomposition for the three subspaces T∩X,
T∩Y and Z. It consists of one-dimensional summands and the b
planes k hₗ⊕k vₗ, with the three subspaces cutting each plane
in the lines hₗ,vₗ,hₗ+vₗ. Here are details. A projection onto
the sum of the planes is obtained from the quotient maps on
T∩X modulo (T∩X∩Y)+(Z∩X) and on T∩Y modulo (T∩X∩Y)+(Z∩Y).
In each quotient the corresponding hₗ or vₗ are independent,
since a dependence would give a dependence among the zₗ in U.
Project to their spans and lift by the chosen representatives.
The resulting two maps agree, both zero, on T∩X∩Y and on
Z∩(X+Y) together they project to the zₗ. Extend the map to
T by setting it zero on a complement of Z∩(X+Y) in Z and
then on a remaining complement. In its kernel the residual
space vanishes, so the three subspaces split into lines:
choose a common basis on the two intersections with Z respecting
the triple intersection, extend compatibly on the two first
subspaces, then add the remaining basis vectors of Z and
complete. This proves the decomposition.

## A presentation of K

Set W=W₀⊕⊕ₗ k mₗ, and for w∈M write w⁰ for its W₀-component
in (3). The module K in (2) consists of the following data:
a direct sum of some F of lines in T, the module F(W), and b
additional top generators u(vₗ) with the relations

    y u(vₗ)=0,
    x u(vₗ)=x²u((ymₗ)⁰)+xyu((xmₗ)⁰)−x²yu(mₗ).                      (4)

Here the copies of F(W) use the images of their initial generators
in K, denoted by u. We verify that this is a presentation.

Use the decomposition of F(M) from (3) and that of T. On a line
of T inside Z, the square-difference map from its corresponding
F of the line projects to the identity plus terms raising total
position. In degree one there is no correction inside F(T)
since positions of degree two and higher in F(T) vanish. The
degree-one components from such lines thus remove precisely
their positions in F(T), expressing them in higher positions of
F(W). On a plane hₗ,vₗ the degree-one components of F(k zₗ)
remove both remaining positions xu(vₗ) and yu(hₗ) by the same
argument. For example the equation for xu(vₗ) is the square
difference on xzₗ, giving

    xu(vₗ) = [xzₗ]_{20}+[xzₗ]_{11}−[xzₗ]_{21}

as images in K. Substitution of zₗ=xy mₗ gives (4), since
the positions of degree two kill the T-components of ymₗ,xmₗ.
The position-zero relations express every line in Z and the
sums hₗ+vₗ in terms of higher positions. Thus we retain only
the lines outside Z and the vₗ from these initial positions.
Every vₗ is killed by y. There are no more relations: the
displayed vectors span by this elimination, and their count
is precisely dim F(M)−dim F(Z) by (2). Equivalently the listed
module presentation has dimension at most that count and maps
onto K. This proves (4).

## Adding the missing approximations

For each l use the map E→M given by m↦mₗ, v↦vₗ. It is defined
by (1) since xvₗ=xzₗ. Then

    P ⊕ Eᵇ → M                                                  (5)

is a right add G approximation. To see this for a map E→M with
images m′,v′, its element xy m′ lies in Z∩(X+Y), since
xy m′−v′∈X and v′∈Y. Subtract the selected maps so that
m′∈Dₓ+Dᵧ by the formula above. The part of m′ in Dₓ is
covered through the cyclic quotient R/(x²y), taking v to zero.
The part in Dᵧ is covered through R/(xy²), taking v to xy
times its generator. Any remaining v′ is in X∩Y and factors
through the simple module. All these quotients belong to both
flag classes, so their maps lift through P.

In the kernel of (5) use extra vectors

    aₗ = m in copy l of E minus [mₗ]ᵡ₀,
    bₗ = v in copy l of E minus [vₗ]ʸ₀.

They supplement K by one copy of the vector space A aₗ⊕k bₗ
per index, since projection of the kernel to Eᵇ is onto with
kernel K. Direct computation gives

    y bₗ=0,              x bₗ=x²y aₗ+x²u((ymₗ)⁰).

Indeed x bₗ−x²y aₗ is the difference of the two entries x²y mₗ
at x-position two and y-position zero. The aₗ are killed by
x²y². Make the changes of generators

    nₗ = −u(mₗ)−aₗ,
    cₗ = bₗ−u(vₗ)+y u((xmₗ)⁰)+xy nₗ.

The two sets aₗ,nₗ now generate independent copies of A. Using
(4), the only remaining relations for the extra top vectors are

    y bₗ=0,             x bₗ=x²u((ymₗ)⁰)+x²y aₗ,
    x cₗ=0,             y cₗ=y²u((xmₗ)⁰)+xy² nₗ.                  (6)

Thus the two directions have separated except for their use of
F(W₀). We next split that module.

## Separating the two types of terms in F(W₀)

Restrict the seven kernels to W₀ by intersection. The vectors
(ymₗ)⁰ all belong to Aᵧ∩Dₓ∩Dᵧ. Their effect on the first row of
(6) is measured modulo Aₓ+C. An Aₓ-component has no effect,
and a component z in C can be removed by replacing bₗ with
bₗ−x u(z), which is still killed by y since xyz=0. The second
row similarly uses (xmₗ)⁰ modulo Aᵧ+C.

Within the first span choose a subspace L₁ mapping bijectively
onto its image modulo Aₓ+C, and in the second span choose L₂
mapping bijectively onto its image modulo Aᵧ+C. Then

    W₀ = L₁ ⊕ L₂ ⊕ W₁

with all seven kernels preserved. Indeed take projections onto
L₁,L₂ killing Aₓ+C and Aᵧ+C respectively. They kill the other's
image since L₁⊆Aᵧ and L₂⊆Aₓ. The first projection preserves
Aᵧ,Dₓ,Dᵧ by containment of its image, and kills all the other
kernels. The second projection works by symmetry. Take W₁ to
be the intersection of their kernels.

By the changes just described, only the L₁-components need to be
kept in the first row and only the L₂-components in the second.
Thus F(W₁) splits off. On L₁ all nonzero vectors have exactly
the same annihilating positions, namely Aᵧ,Dₓ,Dᵧ and the final
position (2,2). Consequently F(L₁) is a sum of cyclic quotients
R/(y²,x²y), one for each vector in any chosen basis. By changing
bases simultaneously on bₗ and aₗ we may suppose that their
coupling vectors in L₁ are basis vectors or zero, each basis
vector used once. A zero gives exactly E. For a nonzero coupling
vector z the corresponding generator u(z) of R/(y²,x²y) can
be replaced by

    u′=u(z)+y aₗ.

This is an invertible triangular change since y aₗ satisfies
the same two relations. Now the first row reads y bₗ=0,
x bₗ=x²u′. The copy generated by aₗ splits off, and the module
generated by bₗ,u′ lies in Gᵧ: all its relations are homogeneous
in y-degree with both generators in degree zero. The second row
of (6) gives the swapped conclusion, using its own independent
changes of bases on cₗ,nₗ. The swap of E is already isomorphic
to E. All remaining summands are in the two flag classes.

We have proved that the kernel of (5) lies in add G. For every
M this yields a one-step proper resolution. Since every second
syzygy over End_R(G) is Hom_R(G,M) for the kernel M of a map
in add G, this proves gl.dim End_R(G)≤3. The cubic lower bound
in the cited flag result gives equality.

## Consequences

For a C₃×C₃ defect group as in the statement, the automorphisms
of the cyclic factors act by the separate changes above. At a
proper intersection the restricted modules are over a cyclic
group or the trivial group, so induction back gives sums of
the rectangular modules included in G. The
[block transfer](2027-01-01-031033-block-bounds-and-groups-with-trivial-intersections-of-sylow-subgroups.md)
therefore proves the upper bound three. The lower bound is
the one for the defect group. The
[intersection and normalizer calculations](2027-01-01-043124-abelian-defect-blocks-of-general-linear-groups-and-permutation-group-covers.md)
apply to the claimed groups. For the abelian defect groups of
symmetric and alternating groups at p=3 the only other nontrivial
possibility is cyclic.

For the Hecke assertion use the [weight-one wreath product reduction](2027-01-01-042915-exact-dimensions-of-type-a-hecke-blocks.md).
Here the weight-one factor Λ is Morita equivalent to N(2,3)
itself, since the doubled line with two vertices and zero paths
of length three is the two-cycle. In the wreath product one can
replace Λ by its basic algebra: a full idempotent f in Λ gives
the full idempotent f⊗f fixed by the swap, whose corner is the
wreath product of the basic algebra. Since 2 is invertible,

    N(2,3) ≅ (k[x]/x³) ⋊ C₂

for the action x↦−x. The two sign idempotents give the two
vertices, multiplication by x changes vertex, and dimensions
give the presentation. Therefore the wreath product in question
is Morita equivalent to

    R ⋊ (C₂² ⋊ S₂),

where the two involutions change signs and S₂ interchanges the
variables. The order eight is invertible and add G is invariant
by construction. The same skew group transfer as in the Hecke
note gives the bound three. Its lower bound at e=3,w=2 is three
as well.
