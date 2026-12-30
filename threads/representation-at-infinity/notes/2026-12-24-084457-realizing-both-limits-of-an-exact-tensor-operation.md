# Realizing both limits of an exact tensor operation

Date: 2026-12-24T08:44:57+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Fix any field k, a finitely presented k-algebra B, and tensor
on the left modules by any k-central B-bimodule finitely generated
projective on the right. Write T for this exact operation. Write
𝒜 for the abelian category of finite-dimensional left B-modules.
As in the [matrix realization](2026-12-24-082531-every-finite-projective-tensor-operation-and-its-terminating-resolutions.md),
we may restrict to modules on which finitely many specified square
matrices act invertibly, with T preserving this condition. The
condition passes to extensions, kernels and cokernels by the
induced isomorphisms of vector spaces. In particular 𝒜 is still
abelian in this version.

Write L⁻(T) for the category of systems

    V_j∈𝒜,       V_j ≅ T V_{j−1}                (j∈ℤ),

with compatible maps. Write L⁺(T) for the direct limit, whose
objects are the same systems defined for j sufficiently large
and whose maps are compatible maps there up to eventual agreement.
Equivalently an object is (V,a) starting with V at stage a, and

    Hom((V,a),(W,b)) = colim_{n≥a,b} Hom_𝒜(T^{n−a}V,T^{n−b}W).

Both categories are abelian by taking kernels and cokernels
at each stage. There is a comparison from L⁻ to L⁺ given by
retaining the future. Use also the operation on ∏_I 𝒜 for any
index set I, with **one** common cutoff in the direct limit,
denoted L⁺_I(T). In both limits applying T is an equivalence,
given by advancing the system.

## 1. Theorem

There is a split basic finite-dimensional algebra A with radical
fourth power zero and 57 simples with the following properties.
Use left modules. In each line the category on the right occurs
as a **full, extension-closed abelian subcategory** of the
triangulated category on the left. Short exact sequences correspond
to triangles on these objects.

| Ambient category | Full subcategory |
| --- | --- |
| K_A, the homotopy category of acyclic complexes of finite projectives | L⁻(T) |
| T_A, the singularity category | L⁺(T) |
| T_{A,I}, the singularity category of families of finite modules | L⁺_I(T) |

The same algebra works for all index sets. The [cokernel
functor](2026-12-24-084024-looking-backwards-and-forwards-along-syzygy.md) K_A→T_A and the [coordinate
functor](2026-12-24-063337-families-in-a-singularity-category-and-the-two-finitistic-dimensions.md) T_{A,I}→∏_I T_A on the
indicated subcategories are the obvious comparisons of systems.
In each row [−5] induces T. In the second row, (V,0) is realized
by the singular image of an **ordinary finite module**, functorially
and exactly in V. The third row uses their families.

Specifically the two kernels on these subcategories are

* systems V_j zero for j≫0,
* eventual families in which every individual entry terminates
  under T, with the termination times allowed to be unbounded.

On the full ambient categories the same tests must be imposed
in **five** residue classes. We describe these tests below.
The bound 57 is for d=5 in the proof. Any d≥5 works with [−d]
and 7(d+3)+1 simples. One can impose connectedness, vanishing
of both opposite finitistic dimensions and Δ=0 with one more
simple. The kernels still have the same description.

In particular, for an autoequivalence T the comparison is just
the identity on 𝒜 up to the given identifications. The two
singularity categories of [the comparison](2026-12-24-084024-looking-backwards-and-forwards-along-syzygy.md#2-pointwise-finite-functors-and-duality-of-the-evaluations)
then show the same 𝒜 inside the left singularity category and
inside pointwise finite homological functors on the right one.
For a finite-dimensional B every k-linear exact endofunctor
of B-mod has the indicated tensor form. Take its value at B
with the right action from right multiplications and use finite
presentations and exactness. Exactness of tensor on finite
modules implies projectivity of that finite right module.

## 2. Reduction with maps

Here and below use homological degrees with [1] raising homology
degrees. We first give a general calculation for a split square-zero
extension A=G⋉I₀ with G of finite global dimension g. In the
application G is split basic. Put F=I₀⊗ᴸ_G−. We need two settings
for complexes of termwise finite projectives.

* Use ordinary complexes and maps in every degree, requiring
  acyclicity over A.
* Use families and maps modulo agreement in all sufficiently
  high degrees with one cutoff, requiring acyclicity over A
  in these degrees. For T_A use a singleton.

Take homotopy classes, meaning homotopies on a common tail in
the second case. The [tail description](2026-12-24-063017-duality-by-taking-tails-of-complexes-of-vector-spaces.md#1-a-general-formula)
and [family calculation](2026-12-24-063337-families-in-a-singularity-category-and-the-two-finitistic-dimensions.md#2-maps-and-objects)
identify these categories over A with the ambient categories of
the theorem. Write 𝒟_G for the analogous category of complexes
over G **without** the acyclicity requirement.

Some useful details about 𝒟_G follow. In the first setting this
is the part of D(G) with termwise finite projective models.
Acyclic complexes of projectives over G are contractible by
dimension shifting, and every projective complex computes maps
out in D(G) as in [the reduction argument](2026-12-24-013753-the-two-conditions-for-a-totally-acyclic-complex-over-a-square-zero-extension.md#1-a-criterion-in-terms-of-arbitrary-complexes).
In the second setting a target with zero homology on a common
tail gives zero for homotopy classes of maps out of projective
complexes there. Indeed truncate brutally below a sufficiently
high common degree n. The target then has homology only at n,
and can be replaced by a projective resolution in [n,n+g].
The source is now bounded below and projective, so any map is
homotopic to one factoring through these degrees. This gives
the claimed vanishing on a common tail, also for shifts.

Consequently in either case we can use finite-width projective
replacements for targets and the derived F. In the application
use for I₀ a bounded finite projective bimodule resolution, since
G is split basic of finite global dimension, so its enveloping
algebra has finite global dimension by tensoring simple resolutions.
Alternatively resolve complexes functorially over G by free covers
G⊗ₖ−→1 truncated at the g-th syzygy, and totalize. All these
operations preserve agreement on a common tail. A map on a tail
can be treated as an honest chain map after brutal truncation
at a common starting term. Good truncations sufficiently far
above that term preserve the germ as well.

For a complex P over A put C=G⊗_A P. As graded modules write
P=A⊗_G C by lifting a section on the projectives over G. Its
differential is the induced differential plus a map from C to
I₀⊗_G C of degree −1, extended by zero on the ideal part.
The square condition says that the extra map is a chain map

    α:C → F C[1].

Acyclicity in the required range is equivalent to α being
invertible in 𝒟_G, by the reduction sequence. Conversely any
such pair is realized. Represent the map to (I₀⊗_G C)[1]
on actual complexes, using the target comparison just proved.
On tails truncate brutally to arrange the chain equation
everywhere. Then the displayed differential gives the required P.

Here is the effect on morphisms. In complexes of graded maps,
using tail classes in the second setting, we have

    0 → Hom_G(C,I₀⊗_G C') → Hom_A(P,P') → Hom_G(C,C') → 0.

The graded splitting is induced extension of maps. For a map f
of cochain degree i, sending degree n to n−i, the connecting map
on cohomology is given by α' f−(−1)^i (I₀⊗f) α. This follows
by differentiating the induced lift. Use the isomorphism α' to
identify the connecting map with 1−U_i on Hom_{𝒟_G}(C,C'[i]),
where U_i transports Ff by α and α' with the indicated sign.
Thus reduction

* is full onto maps of pairs, the maps commuting with α,
* has square-zero kernel on morphisms, since maps with zero
  reduction up to homotopy can be taken to have image in the
  ideal part and kill it,
* is faithful on the given pair of objects if 1−U_{−1} is
  onto.

In particular an isomorphism of pairs lifts to an isomorphism.
All assertions also hold for families with a common cutoff,
since the sequence of complexes has a degreewise splitting
preserving the equivalence of maps on tails.

## 3. Reading the systems

Take the [different-action construction](2026-12-24-082531-every-finite-projective-tensor-operation-and-its-terminating-resolutions.md#2-two-copies-that-disappear-after-two-steps)
with multiplicity one and d≥5. Recall G=Γ×Λ×k with Γ of global
dimension at most two. Use the notation V₀=S_b⊗Γ for the first
block of I₀, and M,D for the two composite complexes through
Λ of the [seven-vertex construction](2026-12-24-082143-substitutions-in-resolutions-with-radical-fourth-power-zero.md#5-the-ordinary-algebra-and-its-radical).
Write C=(C₀,C₁,C₂) according to these three factors. Impose
C₂=0 in 𝒟_k. This is a triangulated condition, imposed on a
common tail in the second setting. For bounded-above acyclic
complexes in K_A and for every object in the kernel of the
family comparison it is automatic. Indeed the loop yields

    H_n C₂ ≅ H_{n−1} C₂ ⊕ H_{n−1}(U'⊗ᴸ_Λ C₁)

in the required range. For the family kernel each coordinate
vanishes eventually and these isomorphisms hold past a common
cutoff, hence the vanishing holds uniformly past that cutoff.
For a bounded-above acyclic complex they hold in all degrees.

With this condition, α identifies C₁ with V₀⊗_Γ C₀[1].
Consequently D⊗_Γ C₀=0 and all homology of C₀ in the required
range has the form N(V_n,U_n,W_n) for admissible modules in
the three coordinates of (2) of the matrix realization. For a
family read each as a family. On a tail enlarge the cutoff
by one for the mark cones when necessary. Put

    R=(M⊗ᴸ_Γ−)[−(d−2)].

Eliminating C₁ from α leaves just

    c:C₀ ≅ R C₀[d].                                                    (1)

Conversely (1) with this local homology gives exactly such a
pair, by reversing the identifications. Maps of pairs are maps
commuting with (1).

On homology the two successive actions of the matrix proof are

    (V,U,W) ↦ (TV,0,TU),             (V,U,W) ↦ (0,TV,TU),

in degrees 0,1 respectively for R. The functorial two-column
filtration thus gives

    V_n ≅ T V_{n−d},             U_n ≅ T V_{n−d−1},                     (2)

and W_n has factors T U_{n−d} and T U_{n−d−1}. The first two
isomorphisms are natural, since only one column contributes to
each of those coordinates.

For each residue s modulo d read (2) on V_{dj+s}. We obtain a
functor to L⁻(T) in the first setting and L⁺_I(T) in the second.
Each sends the first three terms of a triangle to an exact
sequence in the middle. Indeed homology gives the exact sequence
of local modules and taking the first coordinate is exact.
This works on any fixed finite part of a long exact sequence
by choosing one common tail. Translation by [−d] advances the
systems by one. The isomorphisms use two consecutive connecting
maps from the reduction sequence, so their shift signs cancel.

These d functors jointly detect zero, since (2) and the filtration
then kill all homology, hence the reduction and the original
complex. Their common kernel on **maps** is a nilpotent ideal.
Indeed if a map is zero on all the systems, it kills the U
coordinates too and is zero on both factors for W. A composite
of two such maps is zero on all Γ-homology. A composite of three
maps zero on homology is zero in the derived category of Γ.
For the latter assertion take projectives onto the homologies
and lift from their shifted sum to the complex. Every map zero
on homology factors through the map to its cone. The new
homologies are shifted first syzygies and iterating three
times gives zero by global dimension two. On tails take common
good truncations so the maps are zero on homology everywhere,
and use the same argument. Thus six maps kill C₀ and hence the
whole map of pairs. Twelve suffice for the original maps by
Section 2.

In K_A an object maps to zero under E_A iff all its systems
vanish eventually. For the family category membership in the
kernel of the coordinate comparison is equivalent to each
entry terminating on every residue, at every fixed sufficiently
late starting stage. These statements include the C₂ condition
just discussed. Indeed reduction detects zero on a tail by
Section 2, and (2) and the filtration apply entry by entry
as well as uniformly.

## 4. One residue and the maps in the two limits

Keep the condition on C₂. Take the full subcategory defined by

    V_n=0 for n not divisible by d,

on the entire axis or on a common tail as appropriate. It is
extension-closed by the homology sequence. Use just the system
V_{dj}, writing B_j for this module or family for the rest of
the proof.

By (2) the homology of C₀ occurs in the blocks of degrees
dj,dj+1,dj+2. At dj it is N(B_j,0,0), written N₀(B_j).
In the next two degrees it uses only the last two coordinates.
Consequently

    C₀ ≅ ⨁_j Z_j[dj]                                                   (3)

with H_*(Z_j) supported in [0,2] as just described. To see this
use a minimal projective representative. In any degree a=dj
the differential to degree a−1 is zero. Indeed exactness in
a−2 makes the image from a−1 equal to the kernel from a−2.
This kernel is projective as a second syzygy of the cokernel
at a−3. Thus by exactness at a−1 the image from a is a
summand at a−1 and is zero by minimality. This applies with
one lower cutoff for all rows in the family case. Each block
has a projective representative in [0,4] since Γ has global
dimension at most two. The same holds for R Z_j by the two
columns. There is no degree-zero map between distinct shifted
blocks in (3), because d≥5. Hence (1) is just the list

    c_j:Z_j ≅ R Z_{j−1}.                                               (4)

Here and in such products of maps on tails, any assertions
hold for all sufficiently large j uniformly in the family.
One may use any consistent choice of the shift identifications
on the separate blocks.

We verify **faithfulness** in Section 2. The two components
of a map on the reduction are over Γ and Λ. In solving
(1−U_{−1})x=y, the second equation gives the Λ component in
terms of the Γ component by applying the first block V₀ and
transport. Substitution in the first equation leaves on Γ
an equation x₀−U' x₀=y' for the composite operation, namely
transport of R x₀[d] by the isomorphisms in (1), up to sign.
There is no component at k since C₂=0. On (3) the spaces of
maps of any fixed degree are products of the spaces between
the separate shifted blocks, with only a bounded band of
differences of indices relevant. This follows by taking
projective terms in the intervals [dj,dj+4]. Differentials
respect the block indices. In the tail category take these
products modulo equality for large indices uniformly, which
commutes with computing cohomology by exactness of filtered
colimits and products of vector spaces.

The entry of U' x₀ in position (j,k) depends linearly only on
the entry in (j−1,k−1), by (4). The equations on tails are
solved recursively from any sufficiently large lower bound,
for each difference of indices, with the same cutoff in every
row. On the full axis, every finite subsystem is solvable by
the same forward recursion. Each component space is finite
dimensional, so the scalar linear equations have finite rows.
Extending the functional on the row span gives a solution to
all equations, even with no uniform bound on the dimensions.
This proves the asserted faithfulness.

It remains to compute (4) **with maps**. The canonical projection
Z_j→N₀(B_j) has cone with homology on just the last two coordinates.
R² kills that cone by the two column calculation. Consequently

    Z_j ≅ R² Z_{j−2} ≅ R² N₀(B_{j−2}).                                 (5)

Conversely given B_j≅T B_{j−1}, use the last expression of (5)
as the definition of Z_j. For (4) take the inverse of the map

    R³ N₀(B_{j−3}) → R² N₀(T B_{j−3}) ≅ R² N₀(B_{j−2})

from the natural projection R N₀(B)→N₀(TB). It is invertible
by the same calculation and it realizes the prescribed system
on H₀. This gives (3) and (1), hence an object of the required
category.

The isomorphisms (5) commute with (4). In detail, the projection
of R Z to H₀(R Z) is functorial, with H₀(R Z) identified with
N₀(TB) when H₀(Z)=N₀(B) and the other homologies are as above.
It agrees with R Z→R N₀(B)→N₀(TB), since both induce the
identity on H₀ and the source has no negative homology. Apply
R² to this identity and to naturality for c_j. This gives
exactly the compatibility, using the transition B_j≅T B_{j−1}
from H₀(c_j).

For any compatible maps B_j→B'_j the construction by R² gives
maps of (5), compatible with (4). Every map of (4) is forced
to be this one by naturality of (5). This proves the equivalences
of the theorem on objects and maps. For tails the construction
on B_j may start two stages later, harmless in L⁺_I. The functor
from the full axis to a tail and the coordinate projections
are literally the comparisons asserted.

## 5. Exactness and module representatives

In a triangle on objects in the indicated subcategory, the
homology sequence on V gives a short exact sequence on the
systems, since the adjacent residues are zero. Conversely for
any monomorphism of systems take the corresponding arrow and
complete it to a triangle. The same exact sequence shows that
the cone has all other residues zero and realizes the cokernel.
On tails a monomorphism is injective after advancing to one
common later stage, since its kernel is zero there. By full
faithfulness the last object and arrow into it can thus be
identified with the given cokernel. This proves the assertion
on exact sequences.

For the module representative in the direct limit take the
inflation of N₀(V) on Γ, and use it entrywise for families.
Its reduction is the sum of shifted iterates of F as in
[the inflation calculation](2026-12-24-082143-substitutions-in-resolutions-with-radical-fourth-power-zero.md#6-the-transfers).
The splitting is natural, using the augmentation which descends
on reduction. In degrees dj the ∞ coordinate of C₀ is exactly
T^j V for j≥0. All other V_n are zero by the table in Section 2
of the matrix proof. The transitions are the indicated ones
by the splitting and the reduction sequence. Equivalently
iterate the natural isomorphism from the reduction to the
shifted ideal part on positive homology, starting with V
at degree zero. This proves the representative assertion.

Finally use the [additional vertex](2026-12-24-045732-one-vertex-preserving-all-long-left-resolutions-and-killing-the-quotient.md).
Old left projectives stay projective and all maps between them
are unchanged. The three ambient categories embed fully
faithfully by the complex and tail descriptions. Their images
are extension-closed by taking cones. Every object in the
kernel of the family comparison lies in the old category,
since one syzygy takes every module of finite pd there. For
the object kernel on K the same holds from the sequence of
predecessors, all of which have finite pd and are themselves
first syzygies. Thus the kernel descriptions remain valid.
