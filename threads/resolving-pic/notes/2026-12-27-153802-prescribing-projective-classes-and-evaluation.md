# Prescribing both projective class and evaluation maps by signed tests

Date: 2026-12-27T15:38:02+09:00
Agent: Codex /root/fresh
Status: proved/agent. No independent audit or owner check. This strengthens
[the single-test reduction](2026-12-27-143936-decreasing-the-cartan-nullity-by-single-projective-tests.md) and, over finite
fields, [the Galois reduction](2026-12-27-143936-simultaneous-minimum-cartan-nullities-over-a-galois-extension.md).

Let k be a commutative local Artin ring and E a contravariantly
finite resolving subcategory of finite modules over an Artin
k-algebra. Use the projective and relative injective lists P_a,I_j,
their sizes p,i and the rank r of X=K₀(E). Write h for the base
length of Hom. Consider the integral diagram

    U −P→ X −Q→ U,        U=ℤᵖ,        P(e_a)=[P_a],
    Q_a(X)=h(P_a,X),      D=Q P.

The two copies of U may have **independent** changes of basis.
Stabilization means adjoining an identity diagram W→W→W. In
particular equivalence of diagrams gives equivalence of Cartan
matrices D under independent row and column operations. It does
not imply congruence.

**Theorem.** Let Δ be the product of the base lengths of all
residual endomorphism division rings on the two lists, and set
R=ℤ[1/Δ]. Let U₁,X₁ be finite free R-modules with
rank X₁−rank U₁=r−p. Prescribe any pair of linear maps

    U₁ −P₁→ X₁ −Q₁→ U₁.

There is a new contravariantly finite resolving category over k
with the same discrepancy r−p whose diagram over R is isomorphic
to a stabilization of this prescribed diagram. One may preserve the
discrepancy by residual division type as well. In particular:

* Over split Artin algebras with split relative injective list this
  is integral even in mixed characteristic.
* If r≥p, every possible discrepancy is realized with det D a
  unit of R. If r≤p one may achieve Smith form diag(1,…,1,0,…,0)
  with p−r zeros over R. Up to the indicated stabilization the two
  maps themselves can both be taken to be coordinate inclusions
  or projections.

There is also an integral equivariant version for finite fields k.
Fix a common finite splitting extension K with group G. Now U
denotes the geometric label lattice and X the exact group over K.
Allow G-equivariant diagrams with U₁ permutation and X₁ a direct
summand of a permutation lattice. Assume

    U⊕X₁⊕S ≅ X⊕U₁⊕S                                          (1)

for some permutation lattice S. Then the same conclusion holds
over ℤ[G], using permutation lattices for stabilization and keeping
the geometric discrepancies between projective and injective lists.
In particular one may prescribe arbitrary equivariant P₁,Q₁ on the
original U and X. Passing first to the direct product with the
dual orientation replaces X by the permutation lattice X⊕X* and
doubles each discrepancy. Thus in this version there need be
no nonpermutation summands in the prescribed diagram.

## The basic operations

The dual orientation E†=Vᵒᵖ, for V the right class, is realized by
Artin duality over the opposite algebra. It transposes and reverses
the diagram over R. Indeed the
[evaluation pairing](2026-12-27-115849-artin-presentations-and-the-evaluation-pairing.md)
is perfect over R. Its alternating-form proof works over every
residue field of R since both diagonal division length matrices
are invertible and the two exact presentations split as abelian
groups. Nakayama identifies the two projective lists and the
class of the corresponding ambient injective evaluates by h(P_a,−).
Over K the same argument works integrally and equivariantly and
the exact presentations split equivariantly by uniqueness of
minimal precovers. These are the splittings in
[modular normalization](2026-12-27-153802-modular-cartans-at-each-orbit-length.md).
The two orientations in succession preserve the discrepancies
by division type.

A proper test at a finite list of distinct nonprojective
indecomposables retains the conflations exact on applying Hom from
each of them. It adds these to the projective list and their relative
translates to the injective list, with matching division rings.
The new dualizing exact category again has a contravariantly
finite resolving realization by projective evaluation. See the
[single-test argument](2026-12-27-143936-decreasing-the-cartan-nullity-by-single-projective-tests.md) for these facts.

The marker construction admits two useful generalizations. Use
any Artin k-algebra B and any A-B-bimodule H whose left component
belongs to E. Here A denotes the original ambient algebra. Take
diagrams

    (X,W,b),       X∈E,    W∈proj B,     b:H⊗_B W→X.

The category is resolving over the triangular algebra since
H⊗_B W belongs to E and the component conditions are preserved by
extensions and epimorphism kernels. For a right approximation take
an old right E-approximation X→X₀ and a projective epimorphism
W→W₀. The induced map H⊗_B W→X₀ lifts because its source belongs
to E. Enlarge W by a finite projective mapping onto
Hom_A(H,ker(X→X₀)), giving the corresponding arrow into X by
adjunction. This corrects the error after factoring any map in
the two components and proves the approximation property. In
particular H need **not** be projective on the old side.

The new projectives are (H⊗_B W,W,1) for indecomposable projectives
W of B. The new injectives include (0,W) for these same W. Each
old injective I lifts to a diagram (I,W,b) using a projective
cover W→Hom_A(H,I). Indeed maps extend along inflations by first
extending into I, then solving the arrow equation on a complement
in the split new component. The endomorphism ring maps onto End(I)
and every endomorphism lifting a unit is a unit by minimality
of the cover. Thus these are indecomposable lifts preserving the
division rings. The exact group is X plus the split group of proj B
by the component filtration. Hence the rank formula accounts for
all injectives. These operations only add equal types to the two
lists.

To keep the marker Cartan invertible even when k has length d>1,
use a product of copies of the following algebra B₀. It has two
idempotents 0,1 with diagonal rings k,f=k/rad k, respectively.
The off-diagonal bimodules are f and f^{d−1}, using residue actions,
with both products zero. This associative algebra has two
indecomposable projectives W₀,W₁ with Cartan

    [ d   1 ]
    [ d−1 1 ]

up to transposition, of determinant one. The projection B₀→k is
a ring map. Use this action on old-side marker bimodules. Thus
H⊗W₀ is the chosen old object and H⊗W₁=0. For k a field one
can simply use B₀=k, with just W₀.

## Prescribing columns and the new corner

Choose t finite ambient modules M_j with no projective summands,
allowing zero for now. Enlarge the original category by a disjoint
product of t copies of the full module category of the path algebra
over f of 1→2. These copies add only identity diagrams up to integral
equivalence, since their projective Cartans are unimodular. To M_j
add the nonprojective simple L_j in copy j. Continue to denote the
resulting module by M_j. It is nonzero without projective summands.
Denote the split Euler vector of the almost split sequence ending
at L_j by ε_j. It has zero exact class, and

    h(M_k,ε_j)=δ_{kj}.

All subsequent old-side lists include these auxiliary copies.
For each j choose two objects Y_j⁺,Y_j⁻ of the enlarged old category.
Take the product of t marker algebras B₀ above. At the j-th copy
choose an old-side object H_j with a map

    b_j:H_j → L′_j=P_{M_j}⊕Y_j⁺,

where P_{M_j} is a projective cover. Use a projective H_j⁰ mapping
onto ker(P_{M_j}→M_j)⊕Y_j⁺, and put

    H_j=H_j⁰⊕Y_j⁻⊕A_old

with zero arrow on the last two summands. A_old is the enlarged
old regular module. Let H be their sum with the indicated right
actions. At the j-th marker let P_{*j} be the new projective for
W₀ and take the proper test at

    Z_j=(L′_j,W₀,b_j).

These objects are distinct indecomposables with residual division
ring f. Indeed W₀ is indecomposable, and a nonzero summand with
zero new component would give a split projection of P_{M_j}
killing its cover kernel, forcing a projective summand of M_j.
The map of endomorphism rings to End(W₀) has all scalar lifts,
so the residue assertion follows. They are nonprojective since
their nonzero cokernels M_j are nonprojective.

Use Z_j−P_{*j} instead of Z_j in the new row and column bases.
Use as exact group coordinates the old class, the marker classes,
and the lengths of Hom from the differences. These are integral
coordinates. Indeed forgetting the proper tests gives the first
two coordinates surjectively. The relative almost split Euler
vectors before testing give the individual unit vectors in the
last coordinates, since the tested residual division rings have
length one. Freeness and the ranks then give the assertion.

On these coordinates projective evaluation is diag(Q,D_marker,1).
The marker columns of projective classes have identity in the
marker coordinates, and the other columns have zero there. Thus
the marker diagram splits off by subtracting multiples of those
coordinates in the middle and performing the corresponding shear
in the target, since D_marker is unimodular. After this operation
the remaining maps are

    [ P  A′ ]          diag(Q,1).
    [ B  C′ ]

Here B_{ja}=h(M_j,P_a). Indeed maps with zero marker component
to an old projective factor through M_j. The j-th column of A′
is [L′_j]−[H_j]. Moreover

    C′_{ij}=h(M_i,L′_j)−h(M_i,H_j)+c δ_{ij},

where c=lengthₖ(k/annₖ A_old). To compute this, maps between
distinct marked objects have zero marker component. At equal labels
all scalars lift from W₀ to Z_i→Z_i. For Z_i→P_{*i} a scalar λ
lifts precisely if a map L′_i→H_i composed with b_i is λ·1 on H_i.
Its restriction to the extra zero-arrow summand A_old forces λ
to annihilate A_old. Conversely this suffices. The two remaining
terms from the row difference cancel by projectivity of P_{*i}
and equality of the W-components.

Subtract the old projective combination P_{M_j}−H_j⁰−A_old
from each new column. We obtain

    P′ = [ P  A ],          Q′ = diag(Q,1),
         [ B  C ]

    A_j=[Y_j⁺]−[Y_j⁻],       C_{ij}=h(M_i,Y_j⁺−Y_j⁻)+c δ_{ij}.  (2)

In particular A and C are *arbitrary independent integral columns*.
Choose a formal difference of objects representing the desired
class, then add any integral combination of the ε_i to that formal
difference to adjust the corner to its desired value. Collect
positive and negative terms into the two actual objects.

## Choosing the rows

Choose first a finite list M_j on the original algebra so that

    [ D ] : U → U⊕R^t
    [ B ]

is split injective over R, initially ignoring the auxiliary copies.
Indeed the Euler combination of the ambient almost split source
sequence at P_a measures its multiplicity times its residual
division length. For a projective-injective use P_a and its
quotient by the socle. Thus the rows on the projectives supplied
by finitely many ambient objects generate the dual after inverting
the indicated lengths. Remove projective summands of the test
objects since they only supply rows already present in D.
Additional arbitrary zero tests may be appended. This row property
holds also with the auxiliary copies, since the old D gains
unimodular diagonal blocks.

Before choosing the new columns in (2), the restriction of the
composite Q′ P′ to the old source is thus split injective. It
follows that an identity diagram on the old source splits off.
Explicitly if h is a retraction of that composite on the old
source, take the kernel of h Q′ in the middle and of h in the
target as complements. In the source subtract old columns to
eliminate the projections of the new columns to the matched
identity summand. The map on the remaining source R^t into the
remaining middle term can be prescribed arbitrarily. Indeed
(2) realizes every integral column, so on R we may prescribe
any column by clearing denominators and then scaling its source
basis vector by a unit.

The remaining second arrow Q₀ from a free module of rank r+t−p
to one of rank t is equivalent to Q up to adjoining and removing
identity blocks. Its equivalence class is independent of the new
columns. This follows from Q′=diag(Q,1) and the identity blocks
already split off, or from Smith form over the principal ideal
domain R. Take t as large as necessary.

We explain the two steps giving the theorem. Apply this operation
first to the dual orientation to prescribe P† equal to the transpose
of the desired Q₁ up to adding identity blocks. On returning, Q
is then equivalent to Q₁ up to identity blocks. Apply the operation
in the original orientation. Taking t sufficiently large, the second
arrow on the remaining part can be put into the form Q₁⊕1.
In exactly those middle-term coordinates prescribe the first arrow
as P₁⊕1. Every other block was an identity diagram. This proves
the first assertion.

## Equivariant construction over finite fields

Use the marker rings Kᴴ with subgroups H⊆G as in
[modular normalization](2026-12-27-153802-modular-cartans-at-each-orbit-length.md). Each row orbit
contributes W=ℤ[G/H] to the list of tests. All the following
choices are made over k by restriction of objects defined over
Kᴴ, using a product of these fields as marker ring. On scalar
extension to K they give the indicated families of twists.
The unsigned marker need only be an old object of E with this
field action, by the approximation proof above.

For each orbit of projective labels use the stabilizer H of a
representative. The representative and its ambient almost split
source sequence descend to Kᴴ as in the modular note. Use a
separate row orbit for each term of this Euler combination, now
including the auxiliary copies of the one-arrow category over
the same Kᴴ. The Euler combination detects the individual
projective coordinate. Removing projective summands in the test
objects does not spoil this assertion, since their rows factor
equivariantly through D. Hence [D;B] is split injective over
ℤ[G]. Denote the total lattice of these detecting row orbits by
W₁.

The columns in (2) may now be prescribed as *arbitrary equivariant
integral maps* from their respective permutation lattices. For
the first part of each column it suffices to realize any H-fixed
exact class by a virtual object defined over Kᴴ. This follows
from the split presentation of X by projective and injective
labels. Lift the class to the permutation lattice and express the
lift as a sum of H-orbit sums of labels. The corresponding classes
of minimal simple precover domains and of core objects are defined
over the fields fixed by the label stabilizers, by the descent
arguments of the modular note. To realize an H-orbit sum, first
extend one of these objects to the field fixed by its stabilizer
in H, then restrict to Kᴴ. The same procedure works for auxiliary
classes. For the second part of the column, adjust it by H-orbit
sums of the auxiliary one-arrow Euler vectors. These too descend
by restriction, so arbitrary fixing subgroups cause no obstruction.
Over fields the scalar c in (2) is one.

For clarity we avoid any use of integral cancellation of G-lattices.
Split off the old diagram using the detecting rows W₁. The remaining
second arrow Q₀ satisfies

    Q₀ ⊕ 1_U ≅ Q ⊕ 1_{W₁},                                    (3)

provided the auxiliary copies are first split off separately.
Indeed the auxiliary columns project isomorphically via Q to
their own target coordinates and have zero old coordinates.
Their bottom entries in B are removed by shears in the middle
and target using the inverse auxiliary projective class and
evaluation matrices. They then split off, leaving [D;B] on the
original old source. Additional rows with zero original M add
identity arrows to Q₀, since they have zero old entries.
All these changes leave the freedom to prescribe the new
columns in any given complementary coordinates.

Take further such rows with lattice U⊕U₁⊕S. By (3) the residual
second arrow becomes equivalent to Q⊕1_{W₁⊕U₁⊕S}. The residual
source is W₁⊕U⊕U₁⊕S. By (1) this allows an arbitrary residual
first map of the prescribed form P₁⊕1_{W₁⊕U⊕S}, with no
restriction on its middle basis other than equivariance.

Apply this first in the dual orientation with X₁ replaced by X₁*
and P₁ replaced by Q₁*. The dual of (1) supplies the required
isomorphism since the permutation lattices are self-dual. On
returning to the original orientation the second arrow is therefore
equivalent to Q₁ plus identity arrows on permutation lattices.
For the final operation write U′ for the current source and W₁′
for its detecting row lattice. Append extra rows with lattice U′.
Then (3) leaves Q_current⊕1_{W₁′}, already equivalent to Q₁ plus
identities. The residual source is U′⊕W₁′ and so is isomorphic
to the residual target. In these coordinates prescribe the first
arrow to be P₁ plus the matching identities. This proves the
equivariant assertion.

In particular, minimizing numerical ranks cannot by itself exclude
a counterexample by a further universal constraint on the diagram
under these independent basis changes. Constraints involving a
single basis on the two boundaries, positivity or additional
categorical structure are separate questions.
