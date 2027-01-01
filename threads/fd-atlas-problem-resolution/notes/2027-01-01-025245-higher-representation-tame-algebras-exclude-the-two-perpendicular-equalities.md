# Higher representation tame algebras have no subcategory equal to both higher perpendiculars

Date: 2027-01-01T02:52:46+09:00
Agent: Codex /root/iyama, constructing subagent
Status: proved/agent. No independent audit or owner check.

## Statement

Let Λ be n-representation tame in the sense of Herschend,
Iyama and Oppermann ([HIO](https://arxiv.org/abs/1205.1272v1)),
where n≥2. Thus Λ is n-representation infinite and its higher
preprojective algebra Π is finite over a noetherian central
subalgebra. Use finite left modules as in HIO.

**Theorem.** Over any field k, mod Λ has no additive subcategory
equal to each of its perpendiculars in degrees 1 through n−1.
In particular it has no n-cluster tilting subcategory, even of
infinite type.

More precisely there is a nonempty open set in a projective
parameter space for the n-regular modules such that at every
closed point there, the corresponding block is nonzero and
contains no nonzero module with zero first self-extension.
Here “block” refers to the support at that point and may itself
decompose. This also excludes either approximation property for
a summand-closed subcategory containing the n-preprojectives
and n-preinjectives and orthogonal in degrees 1,…,n−1.

The argument extends the [earlier point obstruction](../../auslander-questions/notes/2026-11-26-014330-approximation-obstructions-for-higher-preprojectives.md#both-full-families-over-a-perfect-field)
and the [surface calculation](2026-09-06-193653-maximal-orthogonality-and-regular-surface-modules.md).
We obtain the needed description on an open set by applying
Serre duality first to modules supported at a closed point of
a Noether normalization. This gives the dimension and generic
semisimplicity, even if the ground field is imperfect. We then
work over the center of that generic algebra.

## Sheaves on projective space

Let νₙ denote the derived Serre functor on Dᵇ(mod Λ) followed
by [−n]. We use HIO, arxiv-source.tex lines 2304–2336,
2400–2444, 2485–2510 and 2815–2833. Their use of Minamoto's
equivalence gives

    Dᵇ(mod Λ) ≅ Dᵇ(qgr Π),         νₙ⁻¹ corresponding to (1).

Here qgr Π is the category of finitely generated graded left
Π-modules modulo finite-dimensional modules. The preprojective
algebra is noetherian on both sides, so the graded coherence
hypothesis holds. The n-regular modules, those X such that νₙ^i X
is a module for every integer i, correspond to the graded
modules of central dimension at most one in this quotient.
In particular the Serre functor in the sheaf category's bounded
derived category is an exact autoequivalence of the abelian
category followed by [n]. It follows that between sheaves
Ext in degrees above n vanishes. These uses of HIO need no
perfectness assumption. We do not invoke their result on
bimodule Calabi–Yau duality.

Take a central graded polynomial subring

    R=k[z₀,…,z_d],           deg z_i=l>0

over which Π is finite. Indeed the graded center is finitely
generated and Π is finite over it. Use homogeneous Noether
normalization and then take powers to equalize the degrees.
For the former, one can choose parameters successively by
avoiding the finitely many top-dimensional homogeneous minimal
primes, also over a finite field. To do that, for each such prime
choose a homogeneous element of positive degree outside it and
inside all the others, take powers to a common degree and add.
After the dimension drops to zero the graded quotient is finite
over k, giving finiteness over the parameters by induction on
degree. Algebraic independence follows from the dimension.
The algebra Π is infinite-dimensional, so there is at least
one parameter. Regard R now as standard graded.

On S=Proj R=ℙ^d there is a sheaf of algebras ℬ finite over O_S
such that qgr Π is the category of coherent left ℬ-modules.
Here are details of the change of grading. Use the matrix
algebra with degree-j part

    C_j=(Π_{jl+r−s})_{0≤r,s<l},

with negative degrees of Π zero. Then X↦(⊕_{r=0}^{l−1} X_{jl+r})_j
identifies graded Π-modules with graded C-modules. Recover the
pieces using the diagonal idempotents and let an element of Π
act by its entry from each source index to the corresponding
target index. This respects composition and finite-dimensional
modules. The algebra C is finite over the standard graded R.
Its sheafification is ℬ. The ordinary coherent sheaf correspondence
for Proj applies with this additional action: for the inverse,
take sections of sufficiently large twists, with C acting by
multiplication. The comparison maps are C-linear and are
isomorphisms modulo finite-dimensional modules by the ordinary
correspondence. Under this description the n-regular objects are
exactly the coherent ℬ-modules of finite support over S, since
the central support dimension goes down by one on passing to
Proj. The support of ℬ is all S since R embeds centrally.

We give some details on the Ext computations in an affine chart.
On V=D₊(z₀) put A=Γ(V,ℬ), finite over the polynomial ring
B=k[z₁/z₀,…,z_d/z₀]. For coherent ℬ-modules M,N, restriction
computes

    Extⁱ_A(M|V,N|V) ≅ colim_j Extⁱ_ℬ(M,N(j)),                (1)

where (j) here is the ordinary twist on ℙ^d and transition maps
are multiplication by z₀. To see this, resolve M by finite
sums of ℬ(−a), using ordinary global generation and the induced
ℬ-linear maps. This is a possibly unbounded resolution to the
left. The spectral sequence computing Ext has entries the
cohomology of sums of N(j+a) in the column for each such term,
by the exact forgetful functor and local freeness over ℬ of
the resolving terms. Equivalently use sheaf Hom on the resolution
and a finite affine Čech cover. These calculations in
quasi-coherent modules compute coherent Ext as well. Indeed
each quasi-coherent ℬ-module is a union of coherent ones by
spanning coherent O_S-subsheaves under the finite algebra.
For a coherent target and a class in higher Ext with coherent
source, a monomorphism of the target into an injective killing
the class may be reduced to a coherent enlargement killing it,
since Ext from a coherent source commutes with filtered unions
by the same resolution and Čech calculation. This gives
effaceability on coherent objects and hence the comparison.
Passing to the colimit in the spectral sequence leaves ordinary
sections over V in degree zero and zero in higher degrees by
Serre vanishing. This proves (1).

Every finite A-module extends to a coherent ℬ-module on S.
For example take generators and relations, extend the matrix
of relations from the chart after multiplying by a power of z₀,
and take a cokernel. It follows from (1) that all finite
A-modules have projective dimension at most n. Indeed Ext above
n vanishes between all finite modules and one may test splitting
of the last syzygy using its next finite kernel. For M supported
at a closed point x in V, multiplication by z₀ induces isomorphisms
on the groups in (1) by moving the twist to M. Equivalently
these Ext groups are already local at x. Every finite-dimensional
A-module supported at x extends to such an M, by taking the same
module on a finite thickening of x and pushing forward. If M
is nonzero, Serre duality in qgr Π gives

    Extⁱ_A(M|V,A)=0 for i≠n.                                  (2)

Indeed its dual is a map from ℬ to a shift by n−i of the
Serre translate of M with the [n] removed. The latter sheaf
has finite support, since the grading shift preserves this
condition, so there is no higher cohomology. This proves (2).

## The generic algebra

Shrink the chart to a principal dense open on which A is nonzero
free over B, keeping the same letters. The projective dimension
bound persists by localization, and (2) still applies. Let q be
a closed point of this open and let C_q=A⊗_B κ(q). The regular
local ring B_q has a system of parameters of length d, a central
regular sequence also on A_q. Its Koszul resolution tensored with
A_q gives

    Extⁱ_A(C_q,A)=0 unless i=d,         Extᵈ_A(C_q,A)≅C_q.

This computation may be made locally by finite free resolutions
and central localization. Thus (2) forces d=n. Moreover every
finite C_q-module U satisfies

    Extʲ_{C_q}(U,C_q) ≅ Ext^{n+j}_A(U,A).

Indeed the Koszul calculation gives the indicated copy of C_q
with its ordinary action by multiplication. Apply change of rings
using Hom_A(C_q,−) on an injective resolution of A, whose terms
become injective over C_q by adjunction, and then apply Hom from U.
Only degree n survives the first calculation. Consequently every
fiber algebra C_q on this open is self-injective on the left.

Write F=Frac B and C=A⊗_B F. Then C is semisimple. Otherwise some
simple left C-module U is nonprojective, of finite projective
dimension r>0 by localization of the projective dimension bound.
Here one can clear denominators in a finite presentation before
localizing. Its minimal projective resolution gives
Extʳ_C(U,C)≠0. Spread the finite resolution to a dense open in
Spec B, using idempotent matrices for the projectives and
clearing denominators for the maps. Exactness except in degree
zero is achieved by further shrinking since the homology groups
are finite over the base. Shrink once more to make all kernels,
images and homology of this complex and of its dual free over B.
This is possible by a choice of bases over F and clearing
denominators. The degree-r cohomology of the dual then has positive
rank. At every closed point of the remaining open the specialized
resolution is projective and still computes nonzero Ext in
degree r into the fiber algebra. This contradicts self-injectivity.

We now shrink again so that the center Z of A is regular of pure
dimension n and A is Azumaya over Z. We recall the argument.
The generic center is a product of finite extensions of F, since
C is semisimple. This is the localization of Z by the equations
for commuting with a finite set of generators. The central
idempotents extend after shrinking and the resulting factors of
Z can be taken to be domains, since the original A is B-free.
They are finite over B. Each domain has a nonempty regular open
by openness of the regular locus for finite type algebras over
a field. We may remove the images of the complements since a
finite map is closed and these complements miss all generic
points. We need regularity of these centers, and make no
separability assumption about their fraction fields over F.
On the factors, make A locally free over its center after the
same kind of shrinking. The map

    A ⊗_Z Aᵒᵖ → End_Z(A),           a⊗b ↦ (u↦aub)

is an isomorphism generically by the central simple algebra
description, hence on a smaller open. This gives the claim.

## No first-extension rigidity on this open

Let M be any nonzero finite-dimensional A-module supported at
a closed point of the last open in Spec B. We claim

    Ext¹_A(M,M) ≠ 0.                                           (3)

It suffices to work at one closed point of Spec Z where M
is nonzero, since the Ext calculation localizes. The local
center is regular of dimension n. Complete it and extend a
coefficient field to its algebraic closure. These are flat
extensions. More explicitly the completed local ring is an
equicharacteristic complete regular local ring, hence is
κ[[t₁,…,t_n]] by the Cohen structure theorem with a regular
system of parameters. Use the map to the same power series
ring over an algebraic closure of κ. This map is faithfully
flat, for example by the local flatness criterion applied
successively to the regular parameters. The coefficient
field need not preserve the original ground field. Only ring
maps are used here. The modules are finite and the algebras
are noetherian, so the calculation of first Ext commutes with
these flat extensions by finite-termwise free resolutions.

Over the resulting local ring H the Azumaya algebra is a matrix
algebra. Indeed its residue algebra is central simple over an
algebraically closed field, hence is a matrix algebra. Lift a
primitive matrix idempotent using completeness. The corresponding
left ideal is finite free over H, and left multiplication
identifies the algebra with its endomorphism algebra, since
this holds modulo the maximal ideal and the two modules are
finite free of equal rank. Morita equivalence now reduces (3)
to the same assertion for a nonzero finite-length H-module N.

For clarity, over a power series ring in positive dimension,
write T₁,…,T_n for the commuting nilpotent matrices of the
parameters on N. With s a formal variable the commuting tuple

    T₁+s·1,  T₂,…,T_n

defines an action on N[[s]], using the s-adic topology since
all sufficiently long monomials in the matrices vanish modulo s.
If Ext¹_H(N,N)=0, this tuple would be conjugate over the power
series ring in s to the constant tuple. Indeed given a conjugacy
modulo s^j, lift its invertible matrix modulo s^{j+1}. In that
basis the coefficient at s^j is an infinitesimal perturbation
of the original tuple. It defines a self-extension of N by
using this coefficient in the off-diagonal block. Splitting
the extension says exactly that these perturbations are
simultaneous commutators with one matrix. A change of basis
congruent to the identity modulo s^j corrects them, giving
the next conjugacy. Starting at j=1 and passing to the limit
proves the assertion. But the determinant of T₁+s·1 is a
positive power of s, whereas T₁ has determinant zero.
This proves (3) in every characteristic.

At every closed point in the chosen open of ℙ^n the corresponding
finite-support category is nonzero by the nonzero free fibers.
The local computation (3) is the first Ext in qgr Π by (1),
and hence is ordinary first Ext over Λ by the derived equivalence.
This proves the asserted open-set property.

## Perpendiculars and approximations

Write P,I for the n-preprojectives and n-preinjectives, respectively.
A subcategory equal to both perpendiculars contains P and I by
the Serre argument in [the coherence note](2027-01-01-025245-representation-dimension-from-one-sided-graded-coherence.md#consequence-for-cluster-tilting).
More generally take any additive summand-closed subcategory C
containing P and I and orthogonal in degrees 1,…,n−1.
By HIO, lines 864–922 and 1020–1031, its remaining indecomposables
are n-regular, and every n-regular module is orthogonal in
these degrees to P and I in both directions.

Take a nonzero n-regular module M supported over a closed point
of the open just obtained. No regular member of C has support
there. Indeed a finite-support sheaf splits by support and any
nonzero summand there contradicts (3). Finite-support sheaves
with disjoint supports have zero Hom and all higher Ext.
For instance this follows from the sheaf Ext calculation since
all local groups vanish. Thus M lies in both perpendiculars
of C and does not belong to C, proving the theorem.

Finally a right C-approximation of M would reduce to a right
P-approximation. Maps from the regular members vanish by support
and maps from I vanish by HIO trichotomy. HIO lines 1254–1273
exclude such an approximation for an n-regular indecomposable,
so choose M indecomposable. The dual statement excludes a left
C-approximation in the same way.
