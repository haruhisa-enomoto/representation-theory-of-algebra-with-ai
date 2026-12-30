# Three ways that projectives and injectives can fail to generate

Date: 2026-12-24T02:27:38+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Work over any field k. Take a finite presentation of an associative
unital k-algebra R, allowing the zero ring. Use M_k(R) for the
[normalized ranks from matrix ultraproducts](2026-12-20-154933-ring-epimorphisms-and-faces-of-matrix-ranks.md).
Nonemptiness says that all relations can be satisfied on nonzero
finite k-spaces with arbitrarily small simultaneous errors in
rank divided by dimension. The identity is fixed. No nonvanishing
condition on the ranks of other elements is imposed.

For a finite-dimensional algebra A use finite left modules to form

    V=thick(A⊕DA),             Δ_A=Dᵇ(A-mod)/thick(A⊕DA).

For the numerical question take a limit h of dim Hom_A(−,U)/|U| on
nonzero **injective-free** U∈V. Let s_h be its values modulo maps
through injectives, computed by the linear formula of the
[one-sink construction](2026-12-24-022416-making-a-specified-approximation-problem-intrinsic-by-adjoining-one-sink.md). Ask whether there exists
such a limit with

    s_h(V')=0 for all V'∈V.                                             (1)

Every such limit has a positive stable value on some simple, since
the socle of an injective-free module is detected by stable maps
and its injective hull bounds the module size. One can equivalently
require escaping indecomposable approximants. This follows from
the finite-list argument in the one-sink construction.

## 1. The three tests

**Theorem.** There is a connected split basic finite-dimensional
A with seven simples and Loewy length at most six having all the
following equivalences. Each finitistic dimension, little or big
on either side, is at most four.

| Condition on R | Equivalent condition on A |
| --- | --- |
| R≠0 | A is not virtually Gorenstein |
| M_k(R)≠∅ | There is a limit (1) |
| R has a nonzero finite-dimensional module | There is a nonprojective finite Gorenstein-projective |

In the first row R≠0 is also equivalent to Δ_A≠0 and to existence
of a nonprojective Gorenstein-projective in arbitrary dimensions.
Both Gorenstein-projective statements work on either side, and
also for noninjective Gorenstein-injectives. The first and third
rows alone require only **four simples**, Loewy length at most five
and finitistic dimensions at most three. In either construction
the algebra comes from a one-point extension of an algebra of
finite self-injective dimension on both sides.

If R≠0, a specified module P requires ℵ₀ maps for approximation by
V on each side of the Hom pairing. In the seven-simple version
the limits in (1) always detect P. On the four-simple version
nonemptiness of M_k(R) is still necessary for (1).

All constructions tolerate a further requirement that a given
square matrix of linear combinations of the generators and 1
be invertible in R. This means adjoining the entries of a formal
two-sided inverse with the two matrix equations. One can keep
the **old algebra fixed** under this variation. Only the module
defining the one-point extension changes. In particular the left
singularity category remains fixed across the family, even though
Δ_A and virtual Gorensteinness can change.

## 2. The algebras

Use Λ on three vertices as in Section 2 of the
[seven-map construction](2026-12-24-021805-approximation-failures-and-arbitrary-systems-of-matrix-relations.md), presenting the initial
algebra before the optional matrix inversion by generators and
relations of degree at most two. We use the following two choices.

* For the four-simple version adjoin a free letter u to the initial
  presentation, unused in the relations or optional matrix, and
  take H=Λ for this enlarged presentation. Use the two marks z₀,z₁.
* For the seven-simple version use the original presentation and
  take H=Λ⊗K with K the Kronecker algebra. Use the seven marks of
  that construction.

The notation R in the theorem includes the optional inversion,
but excludes the free letter u. Implement the inversion by marking
one extra matrix between sums of the projectives at levels 1 and 0,
writing each scalar as the corresponding multiple of z₀ and each
generator as its level-zero arrow. Use the u-vertex of K in the
second version (its name is unrelated to the free letter).
As before all arrows w→w' specify maps H e_{w'}→H e_w of left
projectives. Arrange the entries of a marked matrix so that on
applying Hom into a representation one obtains the specified
matrix acting on columns. Include a marked matrix even if singular.

Use the notation

    R' = R *_k k⟨u⟩   in the first version,       R'=R[y] in the second,

where y is central. In either case R' is zero for R=0 and contains
a polynomial algebra in one letter for R≠0. In the free case
linear independence follows also by sending u to the central
indeterminate in R[t]. The maps that kill u or y retract onto R,
so R and R' have the same three existence properties in the
theorem. By construction H-diagrams in which the induced marked
maps are invertible amount to R'-actions, on the space at a fixed
base vertex o, namely 0 or (0,u). This identification holds even
in a k-linear additive category. The algebra H has global dimension
at most g, with g=2 or 3 respectively.

Put B=H⊗k[ε]/(ε²), so its modules are differential H-modules
(X,d), d²=0. For each marked map σ:P'→Q' of projectives take
the B-module

    L_σ=(P'⊕Q', d(x,y)=(0,σx)).

Let L be their sum and use

    A = ( B   0 ),        W=thick(B⊕DB⊕L) in B-mod.
        ( DL  k )

All modules on H with unspecified differential have zero differential.
Write P₀=H e_o and P=iP₀, for the inflation i:B-mod→A-mod of
the one-sink construction. That note identifies V=r⁻¹ W for
restriction r and Δ_A with the quotient T by W over B.
It also gives the asserted invariance of the ordinary singularity
category. Connectedness follows from the directed chart and L≠0.
The positive-length ideal of H has power g+1 zero. Adding ε increases
the Loewy bound by one, and the new sink increases it by at most
one more. This gives the indicated Loewy bounds and simple counts.

## 3. Differential modules

For an H-module X write Dsk(X) for the disk on X, with differential
sending one copy of X identically to the other. Maps from it into
a differential module are ordinary H-maps from X to the underlying
module. Dually maps to it are H-maps to X. Projectives over B are
disks on projectives up to summands, injectives are disks on
injectives up to summands.

The B-modules of finite projective dimension, in arbitrary dimensions,
are exactly the acyclic ones (zero homology). In fact every finite
projective resolution gives acyclicity by the long homology sequence.
Conversely, for an acyclic module with cycles Z take a projective
surjection P'→Z over H, lift it into the module along the differential,
and map Dsk(P') to the module using the lift. The result is surjective
on the cycles and quotient by cycles, hence surjective, with acyclic
kernel having cycles the indicated syzygy. After g steps the cycles
are projective and the module splits as a disk. This proves the
bound g, also over the opposite algebra. The injectives in particular
have projective dimension ≤g on both sides, proving the assertion
on the self-injective dimensions of B. Section 5 of the one-sink
construction gives the bounds for A.

We claim that in **arbitrary** left B-modules

    Y∈W^{⊥₁}  ⇔  the underlying H-module is injective
                 and H(Y) inverts all the marks.                         (2)

Here H(Y)=ker d_Y/im d_Y denotes homology. The disks on all finite
H-modules belong to W by acyclicity. Testing Ext¹ on them gives
the underlying injectivity, by the disk adjunction and its exactness.
For an injective underlying module, every extension by Y splits
on the H-modules, so Ext¹_B(X,Y) is the space of homotopy classes
of maps X→Y[1], where [1] negates the differential. Indeed the
off-diagonal differential specifies just such a map, and changing
the splitting adds a homotopy. Maps into Y modulo B-injectives
are the homotopy classes into Y, since a null-homotopy factors
through a disk on its injective underlying module. The same applies
to Y[1].

Taking homotopy classes from a stalk projective H e_w gives
H(Y)_w. The cone triangle for σ tests exactly the invertibility
on those spaces. In detail, maps from L_σ and its shifts vanish
up to homotopy iff the induced maps on these groups are bijections
in all shifts. This follows directly from the cone sequence on the
complex of maps. The cone is isomorphic to its shift by a sign
on one summand. Hence Ext¹ vanishing on it suffices. Conversely
vanishing in both shifts on all the cones and disks gives vanishing
on the entire thick subcategory. Indeed Hom into Y in the category
of differential modules, computed by the ordinary mapping complex
of the unfolded periodic complexes with periodic maps and the two
signs, is exact on the underlying terms for short exact sequences,
by H-injectivity. Its long cohomology sequence gives two out of
three. This proves (2).

Any H-module Z inverting the marks is obtained as H(Y) in (2).
Take the sum of the terms of an injective H-resolution of length
≤g and fold the differential onto that sum. The homology is Z
and the terms are injective. This may be done functorially, by
embedding into Hom_k(H,Z) via the action, repeating on the cokernel
and stopping with an injective final cokernel by global dimension.
This preserves finiteness and permits commuting actions on Z.

An acyclic Y with injective underlying module is an injective disk.
Indeed its cycles are cosyzygies of themselves in arbitrary order,
hence injective. Thus by (2) and Section 3 of the one-sink construction,
noninjective Gorenstein-injectives exist over A exactly for R≠0,
and finite ones exist exactly when R has a nonzero finite-dimensional
representation.

For clarity, in finite dimensions the existence statements transfer
to Gorenstein-projectives on either side. The Nakayama equivalence
on finite projectives and injectives carries totally acyclic
complexes to totally acyclic complexes, by the two exactness
tests using the regular module and its dual, and reflects
contractibility. Vector-space duality exchanges sides. For
arbitrary dimensions, vanishing is equivalent on both sides to
Δ_A=0 by the [counting and duality arguments](2026-12-24-002328-how-large-a-minimal-approximation-must-be.md)
as in Section 1 of the [square-zero criterion](2026-12-24-013753-the-two-conditions-for-a-totally-acyclic-complex-over-a-square-zero-extension.md).
In particular Δ_A=0 precisely for R=0.

## 4. Failure of approximation

There is a split embedding

    (R')ᵒᵖ → End_T(qP₀).                                                 (3)

In fact each σ is invertible in T. Embed its source stalk into
Dsk(P')⊕Q' by the inclusion into the cycles of the disk together
with σ. The cokernel is L_σ up to a sign, and the disk is perfect.
The inverted arrows in the opposite category now give an R'-action,
exactly as for [the seven maps](2026-12-24-021805-approximation-failures-and-arbitrary-systems-of-matrix-relations.md). For the splitting
use the H-diagram Z on the regular left R'-module with all marks
invertible. The folded injective resolution Y above retains the
commuting right R'-action. Hom into Y modulo injectives is the
restriction of a cohomological functor on T by Section 2 of the
[counting theorem](2026-12-24-002031-counting-approximations-in-a-verdier-quotient.md), since Y∈W^{⊥₁}.
This construction respects the right action. One can also compute
the functor directly on a bounded complex by mapping into the
bi-infinite exact complex of injective disks on the underlying
module of Y, with cycles alternating between Y and Y[1]. Both
cycles satisfy (2). On the stalk projectives the functor gives
exactly Z with its right action. Thus the induced map into the
opposite endomorphism ring of the regular right module splits (3).

For R≠0 this endomorphism space is infinite-dimensional. Thus A
is not virtually Gorenstein, since Δ_A is not Hom-finite. The
object P requires infinitely many maps on both sides, since
finiteness in either direction would make its endomorphism space
finite by the counting theorem. Countability suffices by finite
generation. When R=0 the quotient is zero as proved above, giving
virtual Gorensteinness.

## 5. Necessity for the numerical test

By Section 4 of the one-sink construction it suffices to test
injective-free limits on W with all stable sizes zero on W.
Use only here the notation s(X) for such a stable size.
Each marked map σ induces an isomorphism on stable Hom into the
approximants in the category of families modulo negligible rank.
Here are details, since B itself need not be self-injective.

For an inclusion X→Y with cokernel L'∈W, the kernel of the
restriction map on Hom modulo injectives into U has dimension at
most s_U(L'). Indeed a factorization through an injective on X
extends to Y in the first leg, so subtracting it gives a map via
L'. The cokernel has dimension at most dim Ext¹_B(L',U)≤s_U(Ω L').
For the last inequality every map out of the syzygy factoring
through an injective extends across the middle projective.
Both bounds are negligible here. Use the inclusion from Section 4
and discard the summand Dsk(P'), since its stable size is zero.
This proves invertibility for every mark.

The stable size at P₀ must be positive. Otherwise all the stalk
projectives have size zero by the z and, when present, β marks.
We give the generation argument for arbitrary B here. For every
short exact sequence 0→X→Y→Z→0 one has

    s(Y)≤s(X)+s(Z),       s(Z)≤s(Y)+s(ΣX).

The first inequality
is the same kernel argument as above. For the second, push out
along X→I_X to get the exact sequence from Y into I_X⊕Z with
quotient ΣX, the cosyzygy of X. These inequalities are valid
before passage to a limit.

Cosyzygies preserve short exact sequences up to injective summands
by the injective horseshoe construction. All iterated cosyzygies
of the disks have zero stable size since the disks belong to W.
From 0→P_w→Dsk(P_w)→P_w→0 for each stalk projective P_w, the
pushout sequence and the second inequality give

    s(ΣP_w) ≤ s(P_w)+s(Σ Dsk(P_w)).

Applying the same argument on the cosyzygies of the pushout sequence
gives inductively zero for all s(Σ^i P_w). A finite projective
H-resolution now gives zero on every stalk and its cosyzygies
by the second inequality. Every finite differential module is an
extension of two stalks, by its differential image and the quotient
by that image. Thus s vanishes everywhere. This contradicts the
positive value at a semisimple generator.

The action of the chart on the stable spaces in the matrix
ultraproduct therefore gives a unital action of R' on a nonzero
space of finite size, and normalization gives M_k(R)≠∅. This
proves necessity and detection at P.

## 6. Realization in W for the seven-simple version

Start with λ∈M_k(R) and take the genuine finite Λ-modules Z_i
from Section 6 of the [seven-map construction](2026-12-24-021805-approximation-failures-and-arbitrary-systems-of-matrix-relations.md).
Thus in the scale n_i each vertex has limiting size one and all
marked maps, including the optional matrix, become invertible.
Indeed restricting an action of R to the initial presentation
gives the finite Λ-diagram in the rank ultraproduct, and the
repair for finite-dimensional Λ does not change any ranks.

Tensor Z_i with the Kronecker module with α=1 and β=J_N the
nilpotent shift of size N. Fold an injective H-resolution of this
finite H-module as in Section 3. The resulting differential module
U_{i,N} has size O(n_i N) by the fixed functorial construction.
It belongs to W. In fact the stalk of the original H-module is
in W by the filtration of the Kronecker module by copies of the
cokernel of β. Tensor the projective resolution of Z_i with the
two-term projective resolution of that cokernel. Filtering by
the former resolution expresses the folding by the β-cones.
The augmentation to the stalk has acyclic cone, so belongs to
the same subcategory in the sense of membership of its two ends.
To spell this out, the mapping cone of a map X→Y is the cokernel
of X→Dsk(X)⊕Y with its disk inclusion and the given map. All
finite disks and acyclic modules are in W. Thus a map with acyclic
cone preserves membership in W in both directions. Apply this
also to the injective resolution.

Take limits first over i, then as N→∞, in scale n_i N. At P₀ the
stable value tends to one by the homology calculation of Section 3.
Every marked cone has stable value zero in the limit, also after
shift. This follows from the kernel and cokernel on homology of
each mark. The extra β tests have relative kernel and cokernel
1/N after the first limit. Since the terms of the targets are
injective over H, these stable sizes are computed by homotopy
classes. Their triangle inequalities in both shifts for every
short exact sequence of finite sources, as in Section 3, prove
the required vanishing on W.

Remove all injective summands of the approximants. This preserves
every stable value, retains membership in W and gives sizes still
bounded above and bounded away from zero in this scale, the latter
by the value at P₀. A cluster point after ordinary normalization
has the required properties. Apply Section 4 of the one-sink
construction to obtain (1). This proves sufficiency.

## 7. Strict distinctions

Take R to be the presented Leavitt algebra with a free module
isomorphic to two copies of itself. It is nonzero with M_k(R)
empty. Take instead the first Weyl algebra in characteristic zero.
Now M_k(R) is nonempty but no nonzero finite-dimensional module
exists. Both assertions were checked in Section 7 of the seven-map
construction. Taking R=k gives the third possibility, and R=0
the fourth. Thus all possible patterns of the three rows occur
with the stated bounds.
