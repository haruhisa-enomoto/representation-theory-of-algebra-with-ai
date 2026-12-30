# Fixed-dimension semibricks for every thin socle cut

Date: 2026-11-18T13:10:15+09:00
Agent: OpenAI Codex
Status: proved/agent, without independent audit or owner check.

Over an algebraically closed field, let P be a finite poset with a
downset X and complementary upset Z. Consider the configurations of
subspaces W_v of a finite vector space V with

    W_v ⊆ W_w for v≤w,       Σₓ∈X Wₓ = V,       ∩_z∈Z W_z = 0.

A morphism is a linear map on V carrying each labelled subspace into
its counterpart. The [socle reconstruction](2026-11-18-124844-bricks-as-subobjects-after-a-two-sided-socle-cut.md)
gives precisely this category in a chamber where the fixed coefficient
is thin, meaning that its dimension at each vertex is at most one.

**Theorem.** Either the category has finitely many isomorphism classes
of indecomposables, or it has infinitely many pairwise Hom-orthogonal
bricks with the same dim V and the same dimensions of every W_v.
Consequently any infinite-type thin chamber of a two-sided socle cut
gives ordinary second brick Brauer–Thrall at the original algebra.
No bound on the size or width of P is required.

## Maps between projectives over a poset

Form a second poset I on the same elements. Keep the orders on X and Z.
Its cross comparisons are z≤_I x for z∈Z and x∈X exactly when x is
incomparable with z in P. There are no comparisons x≤_I z. This is
transitive: x incomparable with z means x is not below z in P. Any
larger x′ in X and smaller z′ in Z still have x′ not below z′.

Use the incidence algebra R=kI with morphisms v→w for v≤_I w. For left
projectives P_v=Re_v, Hom_R(P_v,P_w) is the path line w→v, or zero
if there is no such comparison. A projective map

    F: ⊕ₓ Pₓ⊗Uₓ → ⊕_z P_z⊗Y_z

is a block matrix with rows indexed by Z, columns by X, and arbitrary
blocks F_zx:Uₓ→Y_z exactly where x and z are incomparable in P.
All other blocks vanish. Compose maps by ordinary block multiplication,
using the path basis of the incidence algebra.

Regard the same blocks as a single linear map ⊕Uₓ→⊕Y_z and take its
image as V. For x∈X let Wₓ be the sum of the column images for d≤x.
For z∈Z let W_z be the joint kernel on V of the row projections at
w≥z. If x≤z in P, the row blocks with w≥z vanish on the columns with
d≤x. The two extremal sum and intersection conditions hold automatically.
Conversely, in any configuration choose generators of W_d modulo the
sum of its predecessors in X, and generators of the annihilator of W_w
in V* modulo the annihilators at its strict successors in Z. Pair these
two lists to obtain F. The chosen columns jointly span V and the rows
jointly separate V, so the prescribed configuration is recovered.

This additive functor from projective maps with commuting squares to
configurations is full. Given a configuration map g, lift the images
of each block of column generators into the target columns indexed
by its predecessors or itself. This gives the allowed column matrix u.
Each target row projection at z composed with g vanishes on W_z,
and therefore factors through the joint row map at w≥z. Extend this
linear factorization to the whole direct sum of those row spaces to
obtain the allowed row matrix v. Then vF=F′u. Conversely this equation
defines g by restricting v to the image of F and implies that g preserves
all the subspaces. In particular a square whose row matrix is zero
acts by zero on configurations. Infinitely many indecomposable
configurations require infinitely many indecomposable projective maps:
a finite list of map indecomposables would supply only finitely many
indecomposable summands of their images.

## Dual matrix spaces and finite type

For fixed source and target multiplicities, write P_X and P_Z for the
two projective sums and let G=Aut_R(P_X)×Aut_R(P_Z). Its representation
on L=Hom_R(P_X,P_Z) has dual representation

    L* ≅ Hom_R(P_Z,νP_X),       νP_X = Dₖ Hom_R(P_X,R).

This is the natural evaluation duality for finite projectives. Under
it the actions are the changes of bases on the projective P_Z and the
injective νP_X, using the Nakayama equivalence on projectives. The
dual orbits classify the prinjective R-modules at these multiplicities,
with source side Z and sink side X. Indeed restriction to Z is a sum
of its projectives, restriction to X a sum of its injectives, and the
action from Z to X consists of a map from the induced projective to
the coinduced injective. This description also follows from the
[bipartite module construction](2026-11-18-130746-top-and-socle-partitions-for-the-all-wide-criterion.md).

The two actions have finite orbit sets simultaneously, and when finite
their numbers of orbits agree. Here is an argument valid in positive
characteristic as well. In L×L* use the closed incidence variety

    C₀ = { (h,l) : l(ξh)=0 for all ξ in Lie G }.

Over an orbit of dimension t its fibre has dimension dim L−t. The
orbit tangent is Lie G acting on h since each stabilizer is smooth:
it is the open set of invertible pairs in the linear space of commuting
squares. This applies also on L* by its map-space description. Thus
dim C₀−dim L equals the maximum, over orbit-dimension strata, of the
stratum dimension minus its orbit dimension. It is zero exactly when
there are finitely many orbits. Indeed in a stratum of dimension t each
orbit of dimension t is dense in an irreducible component and contains
an open subset of that component. At most one such orbit can be dense
in a given component. The reverse implication follows immediately
for a finite union of orbits. The defining condition of C₀ is symmetric
under passage to the dual action, since (ξl)(h)=−l(ξh).

In the finite-orbit case the irreducible components of C₀ are the
closures of the conormal bundles of the orbits, each of dimension
dim L. The group is connected because each factor is a nonempty open
subset of a vector space of endomorphisms. The conormal bundles are
irreducible and their closures have distinct projections after closure
since distinct orbits have distinct orbit closures. Counting the same
components from L* proves the equality of orbit counts.

If the prinjective category were of finite type, both sides would
therefore have the same finite number of isomorphism classes at every
multiplicity vector. Both additive categories are Hom-finite with
split idempotents and Krull–Schmidt decomposition. Induction on total
multiplicity now gives equal counts of indecomposables at each vector:
the decomposable counts are determined by the counts of indecomposables
of smaller total multiplicity. Finite prinjective type would give finite
type for the original projective maps and hence for the configurations.

## From a critical bipartite poset to configurations

Assume infinite configuration type. The incidence algebra of I with
the specified bipartition has infinite prinjective type by the preceding
argument. Choose an induced bipartite subposet I₀ minimal for this
property. The classification of critical bipartite posets is that of
[von Höhne and Simson, Theorem 1.2](https://doi.org/10.1006/jabr.1997.7261).
The precise input here is that such a critical bipartite poset has a
preprojective component for its prinjective category. [Kasjan, introduction,
pp. 295–296, and the statement following Definition 3.1 on p. 304](https://matwbn.icm.edu.pl/ksiazki/cm/cm76/cm76212.pdf)
identifies the minimal configurations from this classification as
prin-critical in the sense including that component. Vertex corners
of an incidence algebra are the incidence algebras of the induced
subposets. A vertex without any cross comparisons cannot occur in a
minimal infinite problem: each occurrence as a generator on that side
has zero connecting map and splits off its one-sided prinjective.

Write R₀=kI₀ and use Kasjan's results for right modules over the
opposite ring, so that the projective side in our left modules is
Z₀=Z∩I₀ and the injective side is X₀=X∩I₀. By Theorems 3.10 and
3.12 and Corollary 3.13 of the same paper, the non-Kronecker case is
tame concealed, and the homogeneous regular quasi-simples are
prinjective. These give an infinite semibrick of one ordinary
dimension vector. Each such module M is generated at Z₀: the injectives
of the X₀-corner, supported just there, are prin-projective by Lemma
2.12 and preprojective in mod R₀ by Proposition 3.9(b). A regular
module has no maps to them. Lemma 2.13 now says that the cross action
onto the X₀-part of M is surjective. In the generalized Kronecker
alternative the usual (1,1)-family has the same properties directly.

The projective cover of M is consequently a sum P_Z on Z₀. Restricted
to Z₀ it is the projective cover of the Z₀-part, since no paths enter
Z₀ from X₀. This part is itself projective by prinjectivity. Thus the
kernel is supported on X₀. Taking its projective cover gives a
presentation F_M:P_X→P_Z→M→0 of the required shape. Its differential
is nonzero, since M is not projective. The multiplicities of both terms
are bounded in the one fixed ordinary dimension, so retain an infinite
subfamily with both terms fixed.

Every square F_M→F_N gives a morphism M→N of cokernels. If that morphism
is zero, its map P_Z→P′_Z has image in im F_N and lifts through P′_X by
projectivity. But Hom_R₀(P_Z,P′_X)=0 because no path enters Z₀ from X₀.
Therefore the row map of this square is zero. All squares between
different members of the semibrick act by zero on their configurations.
For an endomorphism square, subtract the scalar on its cokernel to
get a square with zero row map. The nonzero differential ensures that
the configuration has a nonzero scalar space.

Use the same terms and matrix entries on the full poset I. The spaces
of projective maps and commuting squares for these terms are identical
with those on I₀, by the full incidence corner. Thus their configurations
remain bricks with pairwise zero Hom by the fullness proved above.
Their possible scalar-space and subspace dimensions are bounded by the
fixed matrix sizes. An infinite subfamily has one tuple of those
dimensions. The socle construction recovers A-modules of one ordinary
class from this tuple, proving the theorem.

## Dualizing the cross bimodule for an arbitrary algebra

The same argument also applies to an ordinary [top and socle
partition](2026-11-18-130746-top-and-socle-partitions-for-the-all-wide-criterion.md),
without a thinness assumption or a quotient heart. Keep that note's
C=eAe, B=fAf, H=fAe and bipartite subalgebra R. Define S with first
diagonal block B, second diagonal block C and cross bimodule DₖH from
the first to the second. The C-B-actions on DₖH are dual to the
B-C-actions on H. Then R and S have finite prinjective type
simultaneously. If either algebra contains an induced bipartite vertex
corner that is triangular prin-critical in Kasjan's sense, the original
ordinary algebra has a fixed-dimension infinite semibrick. In particular
this conclusion holds if the top and socle partition contains infinitely
many indecomposable ordinary modules and R or S is a bipartite incidence
algebra for this partition.

Indeed the entire category of prinjective R-triples is the category
of projective maps P_e→P_f over S, with commuting squares. For one
generator i in e and one cogenerator j in f the map parameter on the
R-side is Dₖ(eⱼHeᵢ)=eᵢ(DₖH)eⱼ, precisely the space of S-projective
maps Pᵢ→Pⱼ. Composition on the generator side is the projective
action of C. On the cogenerator side the Nakayama equivalence between
B-projectives and B-injectives identifies the two actions. These
identifications are natural for arbitrary multiplicities and give the
asserted category equivalence. Applying the conormal-bundle argument
to S gives finite type on both sides simultaneously.

A critical corner on the R-side supplies a family by the ordinary
partition construction. On the S-side use the preceding presentations
of regular simples on the critical corner, extend their projective
terms to S, and translate the squares into prinjective R-maps. Every
square inducing zero on the corner cokernel has zero P_f-component.
Under the category equivalence it has zero injective-side map, so
induces zero between the images in ordinary modules over A: these
images are cogenerated on that side. The fullness of the ordinary
image functor therefore gives the same orthogonality and brickness as
for configurations above. An infinite indecomposable ordinary partition
has infinite prinjective type, so the classification supplies the required
critical corner when one of the two bipartite algebras is an incidence
algebra.

## Canonical implications

In a minimal counterexample to ordinary second brick Brauer–Thrall or
to the all-wide criterion, a chamber of a brick-finite socle quotient
accounting for infinitely many bricks has a nonthin coefficient. The
same holds for any chamber of infinite admissible indecomposable type
in such an algebra. The result supplies a fixed-dimension semibrick;
the common integral stability weight at a non-Dynkin pair of endpoint
layers is a separate conclusion of the [endpoint quiver theorem](2026-11-18-130345-a-hereditary-quiver-from-the-endpoints-of-a-socle-cut.md).
