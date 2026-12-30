# Unbounded restriction multiplicities for corners joined by tensor products

Date: 2026-11-18T17:53:46+09:00
Agent: OpenAI Codex
Status: proved/agent, without independent audit or owner check.

Let A be a basic finite-dimensional algebra over an algebraically closed
field. Fix vertex corners C=uAu, D=vAv and write |−| for k-dimension.
Suppose the joining D–C-bimodule has a decomposition

    P=vAu = ⊕ₗ Mₗ⊗ₖ Nₗ,                                           (1)

where Mₗ is a finite left D-module and Nₗ is a finite right C-module.
This includes projective D–C-bimodules, using the projectives of
D⊗ₖ Cᵒᵖ. No representation-type hypothesis is placed on C or D.

**Theorem.** Suppose infinitely many A-bricks are generated on u and
cogenerated on v, and no indecomposable of length at most
2 maxₗ(|Mₗ|,|Nₗ|) is repeated more than a fixed number of times in
either restriction of any input brick. Then A
has an infinite semibrick of one ordinary vector. If the corners
cover all vertices and the input bricks are individually stable for
integral weights, A has a fixed-vector family stable at one integral
weight. The constituent modules can be nonbricks of unbounded length
and the sets of isomorphism types can vary with the input.

More precisely, write Y=uX, Z=vX for a brick X. Write aᵢ, bⱼ for
the Krull–Schmidt multiplicities of their distinct indecomposable
types. Set

    Vₗ = Hom_C(Y,DₖNₗ),                Wₗ = Hom_D(Mₗ,Z),
    h = Σₗ min(dim Vₗ, dim Wₗ),        p = Σᵢ aᵢ,   s = Σⱼ bⱼ.

If the orbit of the row of X at fixed Y,Z is open, then

    h ≤ p+s−1 + Σᵢ aᵢ(aᵢ−1)/2 + Σⱼ bⱼ(bⱼ−1)/2.                    (2)

A violating brick gives an infinite family with the same two
restrictions. On a full vertex cover it has the original vector
and preserves any integral weight stabilizing X. In particular if
Y,Z are themselves indecomposable, an open orbit requires just one
nonzero coefficient block and its tensor rank to be one.

There is also a converse restriction on any putative counterexample
of form (1). If A is brick-discrete, there are a finite list of
bounded corner indecomposables and a constant ε>0 such that every
sufficiently large brick in this class contains one of the listed
types at least ε√|X| times in Y or Z. Under a full vertex cover the
same statement holds for individually stable bricks assuming only
the absence of a fixed-vector common-weight stable family.
Both multiplicity assertions hold more generally if P factors as
M⊗_H N through an algebra H of finite representation type, with
the length cutoff given below.

## Rows of bounded rank

By (1) and the two adjunctions, the vector space of rows at fixed
Y,Z is K=⊕ₗ Vₗ⊗ₖ Wₗ. For a pure tensor f⊗g in one block, its adjoint
column factors through f:Y→DₖNₗ and its row factors through
g:Mₗ→Z. The global map from induction to coinduction consequently
factors both through Au⊗_C DₖNₗ and through Hom_D(vA,Mₗ). Its image
has ordinary length at most

    B = |A| maxₗ min(|Nₗ|, |Mₗ|).

Each tensor in Vₗ⊗Wₗ is the sum of at most min(dim Vₗ,dim Wₗ) pure
tensors. Therefore the image of any row has length at most Bh.
When all coefficient spaces vanish there is no nonzero admissible
module. [The image and its Hom spaces](2026-11-18-174659-hereditary-quiver-test-on-generating-and-cogenerating-corners.md#the-map-from-induction-to-coinduction).

## Determinants on compatible flags

Let G=Aut_C(Y)×Aut_D(Z). Its semisimple quotient in the two
endomorphism algebras gives a surjection from G onto
∏ᵢ GL(aᵢ)×∏ⱼ GL(bⱼ). Let H be the inverse image of the product of
upper triangular matrix groups. It has codimension

    t = Σᵢ aᵢ(aᵢ−1)/2 + Σⱼ bⱼ(bⱼ−1)/2

in G. The groups act on Vₗ⊗Wₗ by the contragredient source action
and the target action. For H, choose full invariant flags in Vₗ*
and Wₗ. Indeed the inverse images of the upper triangular matrix
algebras have one-dimensional composition factors, so any module for
them, and the relevant dual representations, admit such flags. The
actions on successive quotients use characters of the diagonal torus
of rank p+s.

Regard a coefficient as a linear map Vₗ*→Wₗ. For each
1≤j≤min(dim Vₗ,dim Wₗ), take the determinant from the j-dimensional
initial flag subspace to the j-dimensional final flag quotient.
These h polynomials are H-semi-invariants. They are algebraically
independent: in compatible bases use only the successive entries
from the first domain coordinate to the last target coordinate,
from the second to the next-to-last, and so on. Each minor becomes
the signed product of the first j parameters. The blocks use disjoint
parameter sets.

The common scalar subgroup of G acts trivially on all coefficients.
Thus the h characters of these polynomials have rank at most p+s−1.
On the open set where the minors are nonzero, at least h−(p+s−1)
algebraically independent Laurent monomials in them are H-invariant
whenever this difference is positive: take independent integral
relations among the characters and use independence of the minors.
A general H-orbit accordingly has codimension at least h−(p+s−1)
by the fibre-dimension inequality. At a brick the stabilizer in G
is exactly the common scalar group. If its G-orbit is open, general
points are in that orbit, their stabilizers are still scalar in H,
and their H-orbits have codimension exactly t. This proves (2).
When (2) fails, a nonempty open set at the brick has infinitely many
row orbits since every brick orbit has the same dimension. There are
only finitely many image vectors by induction. If all vertices lie
in u or v the ranks of the global map are constant on admissible
rows and the ordinary modules vary algebraically in local bases;
any prescribed stabilizing weight stays stable on a nonempty open.
The [common-component theorem](2026-08-10-123425-enomoto-biserial-and-minimal-reduction.md)
also gives a fixed-vector semibrick from infinitely many bricks of
one vector.

If both restrictions are indecomposable, (2) gives h≤1. A nonzero
admissible row must then be a pure tensor in a single block. Thus Y
embeds in DₖNₗ and Z is a quotient of Mₗ for the same l. In particular
one large restriction exceeding those possibilities already gives a
family, regardless of its radical endomorphisms.

## Finitely many eligible summand types of each bounded length

Assume first A has finitely many bricks of every ordinary vector.
Fix the ordinary vector of a candidate C-summand L. Stratify its
module variety by the tuple of dimensions of Hom_C(L,DₖNₗ). There
are finitely many locally closed strata. On each the Hom spaces form
vector bundles as kernels of linear equations of constant rank.

Suppose a particular brick has Y=L⊕Y′. Keep Y′ and Z fixed and
let the first summand vary in the stratum of L. By (1) the resulting
row spaces form a vector bundle. The locus of admissible bricks is
open and contains the original point. It has only finitely many
triple isomorphism classes because the ordinary A-length of any image
is bounded here. To see the topology on these classes, regard the
triples as modules over the triangular algebra with diagonal C,D
and joining bimodule P, using distinct copies of the corner vertices
even if u and v overlap. Their dimension vector is fixed. They
vary algebraically by the evaluation maps. An admissible triple is
a brick if and only if its A-image is a brick, and the two have
the same isomorphisms by the Hom formula. All the brick orbits in
this triple variety have the same dimension. In a finite union of
such orbits each is closed relative to the union, since its boundary
has smaller dimension, and is consequently also open there.

The preimage of the original triple orbit is therefore a neighborhood
of the original row. Projection of this open set from the vector
bundle gives a neighborhood of L in its stratum. Every L′ there
satisfies L′⊕Y′≅L⊕Y′ and hence L′≅L by cancellation. Thus every
eligible summand type of that vector has open orbit in its stratum.
A finite-type stratum has only finitely many disjoint open orbits
by finiteness of its irreducible components. The argument on Z uses
the strata for the dimensions of Hom_D(Mₗ,R). It follows that all
summands of either restriction of length at most any given bound
come from a fixed finite list.

For individually stable input under a full vertex cover, assume only
that A has no infinite fixed-vector common-weight stable family.
At a given input choose its integral stabilizing weight. Restrict
the open bundle neighborhood to the stable locus for that weight;
its ordinary A-vector is constant on the admissible bundle under
the full cover. There are again only finitely many triple isomorphism
classes in this open neighborhood. The same argument proves orbit
openness for its eligible summand L, independently of the choice of
weight. This gives the same finite lists for all individually stable
inputs.

## Growing bricks need growing multiplicities

There is a bound using only constituents of bounded ordinary length.
For a brick with open row orbit, its tensor in each block has the
maximum possible rank hₗ=min(dim Vₗ,dim Wₗ), since maximum rank is a
nonempty open condition invariant under G. Factor the block through
its image Hₗ of dimension hₗ to obtain an epimorphism
ρₗ:Nₗ⊗_C Y→Hₗ and a monomorphism ιₗ:Hₗ→Hom_D(Mₗ,Z).
The left half (Y,(Hₗ),(ρₗ)) and right half ((Hₗ),Z,(ιₗ)) are modules
over finite-dimensional triangular algebras, so have Krull–Schmidt
decompositions. Indecomposables on either side with nonzero multiplicity
use at least one Hₗ: the full column is injective on Y and the full
row is onto Z. Also, the action of each half endomorphism algebra on
⊕Hₗ is faithful by these same two conditions.

Fix both halves and vary their identifications on the Hₗ in
∏ GL(Hₗ). These gluings stay admissible. Surjectivity of all ρₗ and
injectivity of all ιₗ show that neither the total row image nor the
joint column kernel changes. Two gluings give isomorphic rows exactly
when they differ by automorphisms of the two halves. Indeed the
minimal factorization of a linear map through its image induces a
unique middle isomorphism from a pair of endpoint isomorphisms.
An open row orbit therefore pulls back to an open orbit of the two
half automorphism groups on the product of general linear groups.

For each distinct half indecomposable ν on either side put gν equal
to the sum of its middle dimensions and mν equal to its multiplicity.
Writing c≥1 for the number of incidence components among active middle
vertices and half types, that open orbit implies

    Σν (2−gν)mν² ≥ 2c.                                             (3)

This is the two-branch [composition flag dimension count](2026-11-18-174643-gluing-bricks-over-a-common-corner-and-counting-indecomposable-summands.md#a-necessary-inequality-on-multiplicities).
Directly, the action of each half on Hₗ has composition factors
of dimensions mν, repeated by the middle multiplicity of its ν
at l. Its group dimension on all Hₗ is at most Σν mν² on the
diagonal blocks plus half the sum, over l, of hₗ² minus the sum of
those factor dimensions squared with repetitions. Use these groups
on the two sides of ∏ GL(Hₗ); in the enlarged block groups there
are at least c independent common scalar stabilizers. Comparison
with Σₗ hₗ² gives (3).

Let K₀=2 maxₗ(|Mₗ|,|Nₗ|), and let B₀ be the sum of aᵢ² and bⱼ² for
the actual indecomposable summand types in Y and Z of length ≤K₀.
A left half with gν≤2 has its corner module embedded by the columns
in ⊕ₗ DₖNₗ⊗Hₗ(ν), hence of length ≤K₀. A right half with gν≤2
has its corner module a quotient of ⊕ₗ Mₗ⊗Hₗ(ν), also bounded by K₀.
Assign each such half type one indecomposable summand of its nonzero
corner module. The total mν assigned to a type does not exceed its
multiplicity on that side. Thus B₀ bounds both Σ_{gν≤2} mν and
Σ_{gν=1} mν². Since every middle space is counted once on each side,
(3) and g≤3(g−2) for integers g≥3 give

    2h = Σν gνmν ≤ 2 Σ_{gν≤2} mν + 3 Σ_{gν=1} mν² ≤ 5B₀.

In particular |X|≤(5B/2)B₀, independent of how many large nonbricks
occur in the restrictions. Under either finiteness assumption the
preceding section bounds the number of eligible corner types of
length ≤K₀. One of these has multiplicity at least ε√|X| for a fixed
ε>0. In particular the assumption of bounded multiplicities in the
theorem only needs to be imposed on summands of length ≤K₀.

If all multiplicities are ≤m, (2) gives
h≤(m+1)(p+s)/2. Under either finiteness hypothesis in the preceding
section the orbit at a brick of the specified kind is open at fixed
Y,Z: the ordinary brick locus, or the locus stable at its own weight,
is nonempty open and contains only finitely many orbits of equal
dimension. Hence |X|≤B(m+1)(p+s)/2. The sum of the ordinary lengths
of the p+s corner summands is |Y|+|Z|≤2|X|, so at least half of them
have length at most 2B(m+1). They lie on the finite eligible lists
just proved, and each type occurs at most m times on its side. Thus
p+s and then |X| are bounded uniformly.

Under ordinary brick-discreteness there are only finitely many input
isomorphism classes within that length bound. For stable input, at
each of the finitely many bounded ordinary vectors there are only
finitely many relevant sign patterns of weights on subvectors.
Modules stable for weights with the same sign pattern are stable
for a common representative weight. The assumption of finitely many
isomorphism classes at each vector and weight therefore also gives
only finitely many such input bricks. These contradictions give
the two assertions of the theorem.

## Factorization through an algebra of finite representation type

Suppose instead that P≅M⊗_H N as a D–C-bimodule, with M a finite
D–H-bimodule, N a finite H–C-bimodule and H of finite representation
type. Let d_H be the maximum k-dimension of its indecomposables.
In the theorem one may take the endpoint length cutoff to be
2d_H max(|M|,|N|). A sum (1) is the case H a product of copies of k.

A row is now an arbitrary H-map

    T=N⊗_C Y  →  U=Hom_D(M,Z).

Factor it as an epimorphism to its H-image W followed by a monomorphism
into U. The left and right halves are modules for triangular algebras
with respective corners (C,H) and (H,D). Their endomorphisms are
determined by their action on W: a zero action on W kills the entire
column out of Y or the entire row into Z. Independent identification
on W by Aut_H(W) preserves the full column kernel and row image by
the epimorphism and monomorphism in the factorization. Isomorphisms
of the resulting rows again give exactly isomorphisms of both halves
agreeing on the identification, by the uniqueness of the image.
Thus an open row orbit gives an open matching orbit on Aut_H(W).

Write W=⊕ₜ Wₜⁿᵗ with pairwise distinct indecomposables and let
n=Σₜ nₜ. Project the matching group to ∏ₜ GL(nₜ) by its semisimple
quotient. An open matching orbit projects to a dense orbit there.
For each half type ν let gν count the indecomposable constituents
of its middle restriction, with multiplicity. The composition flags
on Hom_H(Wₜ,W)/rad_H(Wₜ,W) give (3) with precisely these gν, by
the same projection and dimension calculation. Since all |Wₜ|≤d_H,
a half with gν≤2 has its source corner module embedded in
Hom_H(N,W(ν)) or its target corner module a quotient of M⊗_H W(ν).
Every such corner module has length at most the displayed cutoff.
The same counting gives 2n≤5B₀ for the sum B₀ of squared bounded
endpoint multiplicities. Also |X|≤|A|min(|M|,|N|)|W|, since the
global row factors by adjunction through induction from Hom_H(N,W)
and through coinduction from M⊗_H W. As |W|≤d_H n, this proves
the same linear bound on |X| in terms of B₀.

For finiteness of eligible endpoint types, at fixed ordinary vector
of a varying L stratify by the H-isomorphism class of N⊗_C L.
This module has bounded dimension, so H has only finitely many
possibilities. Concretely first fix the ranks defining the tensor
quotient at the H-vertices and use local frames for the quotient
bundle. The preimage of a fixed H-orbit is locally closed; finitely
many such trivializing opens and isomorphism types suffice. On these
strata the space of H-maps to a fixed U has constant dimension and
is a vector bundle. Dually use the isomorphism classes of
Hom_D(M,R) for varying target summands R. The neighborhood argument
therefore proves the finiteness of the bounded lists in this case
too. The square-root repetition bound and both family conclusions
follow.
