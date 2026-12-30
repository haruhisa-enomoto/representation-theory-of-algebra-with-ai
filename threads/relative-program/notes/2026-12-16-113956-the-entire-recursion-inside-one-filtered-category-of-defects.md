# The entire recursion inside one filtered category of defects

Date: 2026-12-16T11:39:56+09:00
Agent: Codex /root, hidden-20261216
Status: proved/agent. No independent audit or owner check.

## 1. The result

Use [the finite extriangulated setting](2026-12-16-105839-a-categorical-proof-by-passing-to-the-costable-category.md). A common parameter
of the bijection successively restricts to a hull B and passes to
B⁺ by deleting its injectives. Contravariant defects embed backwards
by induction at a restriction, by inclusion at a deletion. This gives
a descending chain of wide subcategories in the original Def C, as
in [the abelian proof](2026-12-16-111738-equidistribution-from-two-serre-subcategories-and-first-extensions.md). For covariant defects use the same
operations on the opposite side, **deleting the same objects**.
These embeddings correspond by defect duality.

Keep the original grading throughout the [matrix recursion](2026-12-16-103753-restricting-meshes-and-removing-the-two-boundaries.md).
In particular do not replace the surviving arrow degrees by one
when passing to the next step. At any stage, including just after
restriction or deletion, let A be the current category and K_A the
current matrix. Write i for the composite embedding Def A → Def C.

**Theorem.**

1. For every defect H of A the radical layers of iH in the original
   functor category solve the linear equations of elimination at all
   previous steps. Equivalently, take their values just on the
   current vertices, then extend them backwards by zero at deletions
   and by the eliminating columns at restrictions. This recovers
   all radical layers. The covariant assertion uses the rows.
2. In particular each simple of Def A becomes a brick with simple
   top and socle whose radical and socle filtrations agree in reverse.
   The degree of its pair in K_A is its **original ambient** Loewy
   length plus one. The arrow degrees on matched rows and columns of
   K_A come from the images of the original radical powers on the
   remaining irreducibles.
3. This is a filtration theorem. If one stops at any intermediate
   stage, the layer calculation for a deeper defect is a convolution.
   Its associated graded has a filtration with sections equal to the
   shifted associated gradeds of the intermediate simple defects,
   with the multiplicities specified in §5.

Thus every degree in a matched mesh at any depth can be read in C.
In particular, after taking a costable category the old radical
filtration still has meaning. An ordinary radical power in the
smaller category may give a different answer.

## 2. A strictness argument

Write K for the original matrix. Let F be a defect in C, with
covariant defect ΔF and νF = D ΔF, using the notation of
[the abelian proof](2026-12-16-111738-equidistribution-from-two-serre-subcategories-and-first-extensions.md). For x in ind C put

    v_x(t) = Σ_j length((rad^j F / rad^{j+1} F)(x)) t^j / √c_x,

where c_x is the length of the residue division ring. Call x outside
the three supports when

    Hom(F,S_x) = Ext¹(F,S_x) = Hom(S_x,νF) = 0                       (1)

in mod C. These are the top, middle and dual top tests. The middle
test also equals vanishing of Ext¹(S_x,νF).

For every such x, write u : x → θ⁻x for a minimal source in C
and z = σx for its successor, using zero if x is injective. Then

    0 → F(z) → F(θ⁻x) → F(x) → 0                                    (2)

is exact and

    (K(r)v(r))_x ≥ 0                          for 0 < r < 1.          (3)

Indeed the last map is onto by the top condition. If z exists,
the first map is injective, since its kernel is the socle at z
and ν transports this to the socle at x. The composite vanishes
by the mesh relation. The length equality follows from the Euler
identity (5) of [the lifting theorem](2026-12-16-112616-when-higher-ar-translation-sends-selected-simples-to-simples.md) in degree two. At x
the contributions of the top, relations and translated socle are
all zero. Each occurrence of S_y in F contributes the two ends
minus the middle of the AR mesh at y. Equivalently one can use
[defect reduction](2026-12-16-110522-the-new-meshes-are-radical-layers-of-induced-defects.md#5-recovering-the-middle). In passing from
these multiplicities to lengths multiply by c_x and use rotation
of the valuations. Across a nonempty pair c_x = c_z. If x starts
an empty pair, both F(x) and F(z) vanish by (1) and the source
and sink tests, so no comparison of their residue lengths is needed.
This proves (2), including when z = 0.

The last map of (2) takes the j-th radical step onto the (j+1)-st,
by factoring the first radical map from x. The first map takes
the j-th step into the (j+1)-st. Hence the weighted length of its
image, filtered from the middle, is at most r times the weighted
length at z. This follows by summing the length inequalities for
quotients by filtration steps with weights (1−r)r^j. Subtracting
the image length from the middle length and shifting by one gives
(3). **Equality even for one such r forces strictness of the first
map with shift one** since all the weights are positive. In that
case (2) gives exact sequences

    0 → gr^{j−1} F(z) → gr^j F(θ⁻x) → gr^{j+1} F(x) → 0             (4)

in each degree, using zero for negative layers. The top condition
accounts for degree zero at x.

For a single hull B, take F induced from any defect in B. All x
outside B satisfy (1) by [the wide embedding](2026-12-16-110522-the-new-meshes-are-radical-layers-of-induced-defects.md). Put
D₀ = ind C ∖ ind B, G₀ = K_{D₀D₀}⁻¹ and R₀ = −G₀ K_{D₀B}. Then

    v_{D₀} = R₀ v_B + G₀ (K v)_{D₀}.                                (5)

Evaluate at sufficiently small positive r. All matrices on the right
are convergent and nonnegative. Every column of G₀ has a positive
entry at a projective vertex, by
[boundary detection, §4](2026-12-16-103753-restricting-meshes-and-removing-the-two-boundaries.md#4-why-paths-from-the-boundary-suffice).
But F vanishes on projectives. Thus (3) must be equality throughout
D₀. This proves (4) there and (5) reduces to v_{D₀} = R₀ v_B.
This gives a second proof of the radical-layer formula for induced
simples. It only needs the inequality at small positive r.

## 3. Why the equations survive every deletion

Let F = iH. For each previous stage j let F_j be the image there.
On each label surviving to that stage the three tests (1) are
unchanged. Indeed, across a restriction r with left and right
adjoints L,R the two objects upstairs are LF_j and Rν_j F_j.
Adjunction handles Hom and equation (8) of
[the abelian proof](2026-12-16-111738-equidistribution-from-two-serre-subcategories-and-first-extensions.md) handles Ext¹ against a surviving simple.
Across deletion both objects are in the same Serre subcategory,
and ν restricts, so Hom and Ext¹ are unchanged. The identical
argument applies to ΔF on the covariant side.

Thus all vertices ever omitted at a restriction satisfy (1) for
the original F. This uses the three tests just before that restriction,
where (6) of the abelian proof gives their vanishing. Values at a
surviving vertex are always the original values of F as a module,
with the same residue lengths. At an earlier deletion the values on
the vertices deleted at that step are zero. All these assertions
apply also to ΔF. In particular the original v restricted to any
stage vanishes at the projectives of that stage, and its counterpart
for ΔF vanishes at the injectives there.

Now proceed forward through the matrices with the vector v, always
retaining its original grading on the surviving vertices. Inductively
the product of the current matrix with this restricted vector is
the restriction of K v. At a deletion this is immediate because
the removed coordinates vanish. At a restriction repeat (5) using
the current matrix. Its three terms use the current G₀,R₀ and the
corresponding restriction of the *original* K v. The last vector
is nonnegative on the new omitted set by (3). The graded restriction
theorem applies to the current matrix, whose boundary labels are
the actual ones by [the regrading comparison](2026-12-16-110522-the-new-meshes-are-radical-layers-of-induced-defects.md#6-forgetting-the-grading-between-steps).
Hence every column again reaches a current projective and the last
term vanishes. This proves the elimination identity and the inductive
product assertion by block multiplication.

For convergence one may use a single sufficiently small interval
of positive r for the entire finite sequence, since the matrices
are obtained from polynomial matrices by sums, products, principal
restrictions and inversions with invertible constant term. Identities
on that interval give identities of formal series. For ΔF apply
the transpose argument, using the current injectives at each step.
This proves part 1 and strictness (4) for every previous omission.
It is important to use each stage's own boundary to detect the
error in (5).

## 4. The simple objects and the arrows

Let H be the simple at y in Def A with current pair a → y of
degree n. Then Δ_A H is the simple at a. Their embedded radical
vectors on the surviving vertices are concentrated at y and a
in degree zero. They are simple *on these vertices*, by restriction
of values and length one. Their original tops are also simple at
these labels since top supports are unchanged on survivors,
absent at every deletion by zero values, and absent at every
restriction omission by (1).

By §3 the full vectors are exactly the two successive eliminating
vectors, normalized by √c_y and √c_a respectively. The endpoint
identity of [the restriction theorem, §5](2026-12-16-103753-restricting-meshes-and-removing-the-two-boundaries.md#5-rigidity-of-a-positive-coefficient)
composes. To see this put the pair at times 0 and n. On undoing a
deletion both endpoints and their pairing remain. On undoing a
restriction, every contributing matched row and column at their
two prescribed times expand into matched rows and columns of the
previous matrix, with equal normalized coefficients at paired times
and all times inside that interval. This is precisely the endpoint
identity applied separately and added with the contributing weights.
Iterate back to K.

As each original pair advances by two, the first possible column
term is at time two, with unit coefficient at σa. The last is the
unit at y. The original Loewy length is therefore n−1. All layer
degrees on the two sides correspond in reverse, adding to n−2.
The argument of [the defect theorem, §4](2026-12-16-110522-the-new-meshes-are-radical-layers-of-induced-defects.md#4-recovering-translation-and-loewy-length)
now gives the simple socle at σa and equality of radical and reversed
socle filtrations. If n = 2 this is simply the original pair.
The brick property also follows from full faithfulness.

For the arrows, put Z equal to the union of the surviving labels and
all earlier boundary deletions. Additively A is the full subcategory
on Z modulo the deleted objects. This is just transitivity of
restriction and ideal quotient on those labels. By (1) the minimal
presentation of F uses only Z. Its restriction to Z is simple at y.
Thus F is the induction of that simple from the full additive
subcategory on Z, by (5) of the abelian proof. For any surviving
x the same map as in (2) of [the filtered pairing note](2026-12-16-113351-radical-filtrations-on-irreducibles-and-reflection-functors-on-defects.md)
gives a surjection

    F(θ⁻x) → Irr_A(x,y),

taking the (d−1)-st radical step onto the image of J_C^d(x,y).
Here the irreducible space in Z and in A coincide since the maps
through deleted objects are radical squared. The arrow calculation
there applies unchanged: the product K v on the survivors is
K_A v_A, and the original pairing of the two full eliminating
vectors gives the two endpoint terms. Summing the remaining lengths
gives the full irreducible length because the current matched column
has the correct middle multiplicities by the comparison theorem.
This proves injectivity and the graded formula. Dualize for a
matched row. This proves part 2.

## 5. A filtration giving the convolution

Fix any intermediate A, let H be an arbitrary defect there, and
put F = iH. Regard H as the restriction of F to the surviving
labels, with the actions through the indicated quotient. Give H
the filtration H_p by the restrictions of rad_C^p F to those
labels. Each H_p is an A-submodule, because the filtration is
stable under all maps in C. Its successive quotients are semisimple
since every radical map in A lifts to a radical map in C. They
belong to Def A by the Serre property. Put E_p = iH_p ⊆ F and
let m_{zp} be the multiplicity of the simple s_z in H_p/H_{p+1}.

The E_p are generated by their values on the surviving labels.
Indeed the top at every other vertex vanishes, by (1) for an
omission and by zero values for a deletion, also for iH_p.
Hence E_p ⊆ rad_C^p F. Exactness of i gives

    E_p / E_{p+1} ≅ ⨁_z (i s_z)^{m_{zp}}.                            (6)

On this quotient consider the filtration induced by intersecting
E_p with rad_C^d F before taking the quotient. Its d-th step contains
rad_C^{max(0,d−p)}(E_p/E_{p+1}), by the preceding containment.

In fact these filtrations are equal. Part 1 is linear extension
from the surviving values, so at each original vertex the radical
layer polynomial of F is exactly the sum of the layer polynomials
of i s_z multiplied by m_{zp} t^p. Summing the preceding length
inequalities over p at a given d therefore gives equality. Indeed
the left lengths sum to the length of rad_C^d F and the right ones
give the same tail of that polynomial. Consequently every containment
is equality. Passing to the associated graded gives a filtration of
gr_C F by graded submodules whose sections are the associated gradeds
in (6) shifted by p, as asserted. No splitting of this filtration
is claimed.

## Canonical implications

The common flags of wide subcategories have a filtration in the
original mod C which computes the entire inherited grading, even
across boundary deletions. This gives a composition law for radical
layers through nested hulls and a realization of the graded simple
objects at any depth.
