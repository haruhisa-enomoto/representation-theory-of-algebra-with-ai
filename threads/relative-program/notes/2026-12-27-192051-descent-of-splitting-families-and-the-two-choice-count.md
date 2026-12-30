# Descent of the splitting families and the two-choice count

Date: 2026-12-27T19:20:51+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

## Results

Here we remove the field restriction in
[the theorem with two choices](2026-12-27-190605-two-choices-beyond-the-objects-forced-by-zero.md).
Write R for the commutative Artinian base, with the other hypotheses
of claim 114.
First suppose R local with residue field k and put κ=max(ℵ₀,|k|).
Set r=|ind Q(0)| finite.

1. A deflation-closed input of size r+2 with hull not functorially
   finite forces κ distinct indecomposables outside S(0), every subset
   of which together with S(0) gives an inflation-closed family.
   There is a dual assertion.
2. The totals agree through r+2 if the common count at r+1 is
   at most κ.
3. Over arbitrary R, the totals agree through r+2 for exact categories
   with a projective generator or an injective cogenerator. More
   generally one can use the bound of part 2 separately in each
   local factor.

The ingredient in arbitrary rank is the following result. For a
finite-dimensional algebra A over **any** k and a sincere finite
module W, take a rational weight θ outside the two-term silting fan
which is nonpositive on submodules of W and satisfies

    ψ[L]=0 for θ-tight L ⊆ W and ψ[N]≥0 for all θ-semistable N
                  imply ψ∈ℝθ.                                      (1)

Then there are κ pairwise nonisomorphic indecomposable two-term
projective complexes f with Hom(f,W) injective such that every
triangle of complexes satisfying this injectivity test, with
middle a sum of these f, splits. We can make the complexes acyclic
against any further finite list of θ-semistables. Degrees and terms
are as in [the algebraically closed case](2026-12-27-190020-splitting-all-powers-at-a-missing-stability-weight.md),
abbreviated below to the matrix argument. We do not assert a single
common class over a finite field.

## 1. Extending the weight

Multiply θ by a positive integer so that it is represented by a
difference of projective Hom dimensions. Use the corresponding
projective difference over an algebraic closure K, with weight γ.
A module with θ nonpositive on all submodules retains this property
on scalar extension. Indeed any submodule after extension is defined
over a finite extension. Restrict it to k, where it lies in a
power of the original module. Its weight there is its extended
weight times the degree by projective adjunction. This proves the
assertion by filtrations. It gives preservation of semistability
as well. The weight γ stays outside the fan by
[descent of coverage, including the finite field case](../../brick-semibrick-bicompact/notes/2026-12-22-113255-families-at-the-specified-rational-weight-over-any-field.md).

The Galois group permutes geometric simple types in one orbit for
each original simple. Indeed each matrix factor of the semisimple
quotient splits over the embeddings of the separable part of its
center. Over each embedding the purely inseparable part has local
scalar extension and the central simple algebra on the residue
field splits. The extended radical ideal is nilpotent. Thus the
linear map restricting invariant geometric weights along scalar
extension is an isomorphism to the original real weight space.
Each simple extends with positive multiplicities in precisely its
orbit. In particular the invariant weights zero on all γ-semistables
form a line, by (1) applied to the restriction.

## 2. The geometric length quotient

Use the strict positive-quotient tilted heart H=u[1]∗t for γ over
K and quotient L by the shifted γ-semistables, exactly as in §1
of the matrix argument. Work up to Morita equivalence. The quotient
has finite length and finitely many simple types sⱼ. Its Grothendieck
group is the ordinary composition lattice modulo the semistable
classes. Write γⱼ for the simple multiplicity functions, viewed
as weights. They are independent, and are permuted transitively,
since the invariant subspace in their span has dimension one.
The weight γ is a positive multiple of their sum.

For every ordinary module M its t-radical maximizes each γⱼ on
submodules of M. Indeed γⱼ is nonnegative on t and nonpositive
on u by the heart, and these classes are quotient and submodule
closed respectively. In particular γⱼ is nonpositive on submodules
of W_K, and every γ-semistable is γⱼ-semistable. Each γⱼ has
both signs, since γ does and the multiplicities form one orbit.

Each sⱼ has lifts Vⱼ in t and Uⱼ[1] with Uⱼ in u. As in the
matrix argument take a simple subobject of the image of a positive
ordinary simple and a simple quotient of the image of a shifted
negative one. Use transitivity for each kind of lift. For finite
lists of operators in Δⱼ=End_L(sⱼ) apply the finite diagrams of
that argument to all the sⱼ. On complexes x acyclic against
the resulting finite list of γ-semistables we have the vector spaces

    Eⱼ(x)=H⁰ RHom(x,Vⱼ).

They are concentrated in the indicated degree, in the sense that
all other cohomology on Vⱼ vanishes. They are contravariantly
exact on triangles of such complexes and jointly detect isomorphisms
by composition series of shifted or unshifted ordinary simples.
If [x]=mγᵢ the dimensions are m at i and zero elsewhere.

## 3. The open families

We explain why the matrix construction gives a nonempty **open**
subset in a presentation space of class mγᵢ for one chosen i,
with simple Eᵢ and with a nonconstant characteristic polynomial
coefficient of a chosen operator. These conditions survive arbitrary
additional finite γ-semistable tests. The same construction is
available at each i by conjugation.

First, §§2–4 of the matrix argument work for γᵢ using L and the
fixed sᵢ. The tests for γ are tests for γᵢ, so the open conditions
hold generically for all sufficiently large matrix sizes. The
basis at Vᵢ gives the embedding of Δᵢ in the scalar skew field of
rational expressions since it has dimension one over that field.
In the noncommutative case use the two noncommuting operators and
a sufficiently large prime. The full matrix algebra condition and
the characteristic polynomial variation are exactly §3 there.

If Δᵢ is commutative, use the residue-field construction in §5.
The injective envelope in Ind(Lᵒᵖ) now gives simple multiplicity
at i, taking zero on every other simple. The ordinary dimension
formula is h(M)=γᵢ[tM] by the maximizing assertion in §2 here.
For clarity, the calculation of the minimal presentation class
still gives precisely γᵢ. If an extra coordinate were positive,
all γᵢ-maximizing submodules would vanish at the corresponding
ordinary vertex a, by the last calculation of §5 there. In
particular all objects of t would vanish there. Thus −eₐ is a
nonnegative size on H vanishing on the shifted γ-semistables
and consequently a nonnegative combination of the γⱼ. To see directly why the combination is
impossible, lift sⱼ to
Vⱼ in t. The value of −eₐ on each such lift is zero, so every
coefficient of the combination is zero. This contradicts −eₐ≠0.

If Δᵢ=K, §5 therefore gives a presilting presentation xᵢ with
class γᵢ and the exact profile
dim Hom(H⁰xᵢ,M)=γᵢ[tM]. By conjugation there is one for every j.
Their direct sum x is presilting. Indeed its profile is the maximum
for the sum of the weights at every M, since tM maximizes all
of them. Taking M=H⁰x, the identity-factorization argument in
§5 gives Hom(x,x[1])=0. This contradicts the missing γ.

So in this case we have a one-variable function field and a
presentation over it of class γᵢ with a transcendental operator
value. Its terms have disjoint supports. This follows by applying
the finite filtrations of §2 to the presentation over the function
field, where all the tests are acyclic and minimality makes the
differentials zero on ordinary simples. Specialization as in §5
keeps the sizes and acyclicity conditions and gives infinitely
many distinct operator values. On the open set of these rank
conditions the operator on the one-dimensional space is a scalar
rational function in matrix entries, using a basis on a minor
chart. It is nonconstant, since the calculation over the function
field gives a transcendental value on such a chart. Here m=1.

Enlarge all finite lists of diagrams and tests by Galois conjugacy.
Only finitely many occur since every object, map and diagram uses
finitely many algebraic coefficients. If several lifts of a given
simple occur, include fractions identifying these lifts too.
A component on which some chosen conjugate operators already act
simply is still simple under the enlarged list, by transport through
these isomorphisms. Equivalently one can use as vector spaces the
direct sums over all chosen lifts of each simple and include all
the projection, inclusion and identification operators. A copy of
a simple operator module on one lift then generates its copies on
all lifts. The open sets in the preceding paragraphs can be taken
after these enlargements.

## 4. Separability and splitting

Let kₛ be a separable closure in K. The projective terms used in
§3 are defined over kₛ. Indeed over a separably closed field the
residue division algebras of indecomposable projectives are purely
inseparable fields. Their centers are finite purely inseparable
extensions and hence separably closed, and a central simple algebra
splits over a finite separable extension of its center. Their scalar
extensions to K are local. Thus the indecomposable projectives
over kₛ stay indecomposable and exhaust those over K by the regular
module. Use kₛ-bases of the matrix spaces.

The field kₛ is infinite of cardinal κ. Its points are Zariski
dense, even for open conditions defined over K. The nonconstant
rational function in §3 takes κ distinct values on these points.
Choose a line between two kₛ-points with distinct values, and omit
its finite exceptional set. We obtain κ pairwise nonisomorphic
geometric complexes. They are indecomposable. Indeed for a
decomposition the two summands remain acyclic on the finite tests,
so simplicity on the single nonzero Eᵢ and detection prove this.
Keep one per Galois orbit, still κ since each orbit is finite.

Each chosen complex is defined over some **finite separable**
extension of k. In the case of projective summands include the
defining idempotents as well as the maps in this descent. Restrict
scalars to k and then take one indecomposable summand over k.
Extension to K before taking a summand gives a direct sum of
conjugates by separability. After taking the summand, it gives
a nonzero submultiset of these by Krull–Schmidt. In particular
the ground complexes are distinct. This is the reason to use an
open set over kₛ even for imperfect k. A purely inseparable
restriction followed by geometric base change could instead
produce extensions between the geometric factors.

Every selected ground complex satisfies the W test. Its class
is proportional to θ since the geometric class is invariant and
is in the span of the multiplicities. Include also the extensions
of the finitely many tests of (1), chosen by compactness as in
§1 of the matrix argument. For a ground triangle with the given
middle and both ends satisfying the W test, the same sign argument
as there gives proportionality of both end classes over k. Thus
over K both end classes are proportional to γ. They are acyclic
on **all** chosen geometric semistable tests, by the long exact
sequence and zero Euler weight on those tests.

Over K apply (2) of the matrix argument to each Eⱼ. The tuple
for the last term is a submodule of a sum of simple operator
modules supported one at a time. Such a submodule projects
isomorphically to a coordinate subsum even with repetitions,
by choosing coordinate projections independently on each
multiplicity space. The map from that subsum of the actual
complexes to the last term is an isomorphism by joint detection.
This splits the triangle over K. Existence of a section descends
to k since it is a linear equation on the finite-dimensional
homotopy Hom spaces, which commute with field extension. This
proves the field assertion.

## 5. Passing through the central radical

Let A now be an Artin algebra over local R with maximal ideal m.
Write A₀=A/mA and W₀=W[m] for the elements killed by m. Sincerity
persists by looking at each primitive idempotent. For every finite
module X,

    Hom_A(X,W)≠0  iff  Hom_{A₀}(X/mX,W₀)≠0.

Indeed the nonzero finite R-module on the left has nonzero socle.
Thus if {}^⊥W₀ is generated as a torsion class by one module,
so is {}^⊥W. Each layer of the m-adic filtration is a quotient
of a finite sum of copies of the first layer, and the same
generating filtrations work in mod A.

Any lifted map between projectives passes the W test exactly
when its reduction passes the W₀ test, by applying the formula
to the cokernel. Lift the selected indecomposable radical
complexes over A₀ arbitrarily to their projective terms over A.
Projectives and maps lift through the nilpotent ideal, and
isomorphisms of reduced projectives lift to isomorphisms.
The lifts are indecomposable and distinct since a nonzero radical
complex stays nonzero and radical. Reduction is triangulated on
bounded complexes of projectives. When a triangle of the indicated
kind splits upon reduction, the map to the last term restricts
to an isomorphism on a subsum of the reduced middle terms by
Krull–Schmidt. Indeed reduce the split epimorphism modulo the
categorical radical, choose a basis of columns for each isoclass
over its residue division ring, and use that the radical detects
isomorphisms. This particular subsum lifts to a subsum upstairs.
The restricted map is an isomorphism since a bounded projective
complex contractible upon reduction was already contractible,
by the radical representative of its cone. This proves the
required splitting for the lifts.

## 6. Consequences for counting

Apply §5 to the reduced algebra of
[claim 117](2026-12-27-175655-removing-the-objects-forced-by-zero-from-the-obstruction.md).
For a one-sided T with two surviving vertices, {}^⊥W₀ cannot be
compact. Take the same ratio in
[the two-choice proof, §2](2026-12-27-190605-two-choices-beyond-the-objects-forced-by-zero.md#2-two-surviving-vertices)
using the k-dimensions of the projective evaluations, which include
the dimensions of residue division algebras. The two coordinates
are independent and the socle argument is unchanged. This gives
a rational extreme ray. For a covered weight the same finite-heart
proof applies over k. Indeed, for a presilting f
with a positive multiple of the weight, put M=H⁰f. The strict
positive-quotient class is Fac M. The group H¹ RHom(f,M) vanishes
by presilting and this persists on quotients of sums, proving
strict positivity. Conversely the quotient of a module by its
trace from M receives no maps from M, since Ext¹ from M to the
trace vanishes by the same H¹ calculation. This quotient has
nonpositive weight. Thus the strict class is functorially finite.
Apply [the length criterion for the tilt](../../asai-bicompact/notes/2026-12-14-121509-images-finite-length-and-asai-for-artin-algebras.md).
Thus the ray is missing and (1) holds. Apply §§1–5 followed by
[the lift from the homotopy category](2026-12-27-190605-two-choices-beyond-the-objects-forced-by-zero.md#1-lifting-a-family-from-the-homotopy-category).
This proves part 1. The counting proof in §3 there works unchanged
with κ, since every finite R-module has cardinal at most κ, the
number of finite sums over a finite list is countable, and the
lifting argument requires only finite fibers at each isoclass.

For exact categories with a projective generator the same fully
faithful embedding bounds the entire indecomposable cardinal by κ.
Indeed the finite modules over an Artin algebra are given by
finite matrices of relations, so there are at most κ isoclasses.
Dualize for an injective cogenerator.

Finally a finite product decomposition of R decomposes the category
by splitting scalar idempotents. Morphisms and extensions across
distinct factors vanish by bilinearity, so conflations are direct
sums of the component conflations. The projective and injective
conditions restrict by summands, and so does the AR pairing by
the central idempotents. Each family is the direct sum of its
component families. The size counts convolve and the forced sizes
add. This proves part 3.

## Canonical implications

For the original question the two-choice comparison no longer
requires an algebraically closed residue field. The bound on the
one-choice count is still an assumption in general. The matrix
construction and the lifts apply in arbitrary rank when (1) holds
for a missing rational weight in the reduced algebra.
