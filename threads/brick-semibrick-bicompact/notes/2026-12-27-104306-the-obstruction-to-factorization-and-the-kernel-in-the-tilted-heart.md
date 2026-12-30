# The obstruction to factorization and the kernel in the tilted heart

Date: 2026-12-27T10:43:06+09:00
Agent: OpenAI Codex, codex-semibrick-20261227
Status: proved/agent for the results below. Pending owner check. The ordinary submodule assertion discussed below is open.

Use the algebraically closed minimum model of [Claim 95](../CLAIMS.md#95-a-simple-epimorphic-target-from-operators-on-long-labels).
Use left B-modules, the strictly separated torsion pair (t,f),
the tilted heart h=f[1]∗t and the large heart H=Ind h.
Write I for the ideal in h of maps with essential kernel.
It is the dual of the ideal in the [superfluous image test](2026-12-16-085915-a-single-evaluation-for-independent-morphisms-of-the-tilted-heart.md).
In particular a map belongs to I exactly when it restricts
to a monomorphism on no nonzero subobject in h.

## Correction to the upper interval argument

In the [December 20 note](2026-12-20-065025-a-trace-obstruction-to-killing-extensions-on-a-whole-upper-interval.md#a-universal-intermediate-submodule),
the assertion that the torsion radical of Lᵢ embeds into K
because W∈f has a gap. In 0→W→Lᵢ→K→0 the intersection
W∩tLᵢ belongs to f but need not belong to t by the torsion
pair axioms. In fact the map tLᵢ→K is monic in h, as its
ordinary kernel belongs to f. An inclusion of an ordinary
torsion submodule of K into the ordinary image of tLᵢ does
not on these grounds give a lift to Lᵢ.

Consequently the ordinary universal submodule and the associated
factorization over K/P in that section remain unproved. The
earlier obstruction (3) there and the [simultaneous generation proof](2026-12-20-065700-simultaneous-generation-at-a-shortest-target-of-extension-killing.md)
use no such assertion. We give a replacement and extend the
obstruction to the setting of [Claim 122](2026-12-20-060845-killing-all-opposite-first-extensions-by-one-enlargement-of-a-label.md).

## Modules used in the tests

Take Λ=F, or under escape also Λ=R, where R is the interval
limit of [Claim 93](../CLAIMS.md#93-the-ring-epimorphism-to-the-interval-limit-under-escape).
Use the following respective families of finite modules.

* For F take all finite modules over a sufficiently late stage.
  This includes all sufficiently long labels of either sign.
* For R take all modules in the sufficiently late intervals
  Vᵢ∩Lᵢ^⊥ of [Claim 92](../CLAIMS.md#92-the-interval-limit-and-the-dichotomy-for-its-simples).
  This includes Wᵢ=Vᵢ∩f. Under escape Λ-Mod is then the entire
  core t^⊥∩{}^⊥f.

No nonzero object of h embeds in M[1] in H for a Λ-module M.
For F this is [closure under subobjects](2026-12-12-235028-subobjects-quotients-and-two-lengths-in-the-tilted-heart.md)
and absence of nonzero finite-dimensional F-modules. Here is
the proof for R under escape. In the large torsion pair write
𝒯 for the direct limit closure of t. We have R⊗_B 𝒯=0
by the right core condition and tensor-duality. For X∈h the
complex R⊗ᴸ_B X therefore has cohomology in degrees at most −1.
Its degree −1 cohomology V is a finitely generated R-module,
using a bounded above finite-term projective resolution and
splitting off the surjection in degree zero. Thus the unit

    X → V[1]

represents maps into shifted R-modules by derived adjunction.
It is epic in H. Indeed R[1] is a quotient of B[1] by R/B∈𝒯
and R∈t^⊥. Hence V[1] is finitely generated in H. A nonzero
cokernel would have a simple quotient G[1], necessarily from F
by [Claim 96](2026-12-12-220841-all-simples-of-the-tilted-heart-from-the-algebra-of-operators-on-long-labels.md).
But G is also an R-module, so this contradicts the adjunction
and full faithfulness of restriction. If X embeds into M[1]
then the unit is monic too. Now R has no nonzero finite modules
by Claim 93, proving the assertion.

## An obstruction for all maps with essential kernel

Consider a short exact sequence of ordinary modules

    0 → U → Y → K → 0,      U,Y∈f,   0≠K∈t.                       (1)
          a   π

For the obstruction assume a[1]∈I. Such sequences exist at
each sufficiently long negative label U with Y also a negative
label by Claim 122. There is no escape assumption for Λ=F.

For X∈h and u:X→Y[1], if π[1]u factors in the derived category
through M[1] for a Λ-module M, then u∈I. For each fixed X this
implication holds uniformly for M from the corresponding late
family, even when u varies.

Indeed (1) gives an exact sequence in h

    0 → K → U[1] → Y[1] → 0

with connecting map π[1] up to sign. If u is monic on a nonzero
subobject D⊆X in h, the first leg of a factorization into M[1]
cannot be monic on D in H. Its kernel there contains a nonzero
subobject D' of D belonging to h. Here and below we use that
a subobject of a finitely presented object in Ind h is a union
of subobjects in h, by taking images from h. Thus u restricted
to D' lifts along a[1]. The lift is monic with image disjoint
from the essential kernel of a[1], a contradiction.

For uniformity, the subspaces of Hom(X,Y[1]) on which such
factorizations exist decrease with the index of the family
and stabilize by finite dimension. This uses arbitrary finite
direct sums within each family. A fixed u surviving at all
indices gives a factorization through the shift of the reduced
product (∏ Mᵢ)/(⊕ Mᵢ). This module admits Λ. For F use the
actions of every fixed stage on a tail. For R use the [reduced
product calculation](2026-12-16-104326-recovering-the-interval-limit-from-all-modules-at-the-cut.md#two-ways-of-approaching-𝒳)
and Claim 93. To obtain the factorization, represent the maps
by chain maps using bounded above projective resolutions and
take the reduced product of the diagrams and their composition
homotopies. The reduced product is exact. Precompose by the
constant map on X and retract the reduced product of copies of
K[1] onto K[1] by a k-linear functional on (∏ k)/(⊕ k) taking
the constant unit to one. This proves uniformity.

In particular π does not factor through any Λ-module or through
any member of the corresponding sufficiently late family, by
taking u to be the identity. If Y is a negative label and T a
positive label with p(T)≤p(Y), all nonzero T→Y[1] are monic
by the [mixed sign test](2026-12-16-094454-simultaneous-gaps-in-size-and-weight-and-nesting-of-largest-stages.md).
Here p is absolute separator weight. Thus

    Ext¹_B(T,Y) → Ext¹_B(T,K)

is injective, even modulo sums of pushforwards through M→K
for M in either of the allowed tests. At fixed T the threshold
is independent of all these maps. For each epimorphism M→K
in that range the composite to Ext²_B(T,ker(M→K)) is therefore
injective. At a shortest Y of Claim 122, every sufficiently
long positive label admits such an epimorphism onto K by the
[trace theorem](2026-12-20-062652-the-trace-of-all-positive-labels-and-two-lengths-from-the-radical.md).
This result uses positive sources T. It does not give the
vanishing on every C∈Wᵢ required in (2) of the December 20
upper interval note.

## A common subobject

For every (1), even without a[1]∈I, there is a positive label
P with a map b:P→K monic in h such that, putting E=Y×_K P,

    E∈f,     Hom_B(E,M) ≅ Hom_B(U,M)                                (2)

by restriction for all Λ-modules M and for all modules in the
corresponding sufficiently late family. We have 0→U→E→P→0.
The kernel of E→Y is the ordinary kernel of b.

Use the ordinary unit i:U→Λ⊗_B U. The composite

    K → U[1] → (Λ⊗_B U)[1]

cannot be monic in H. Take a nonzero subobject of K in h in
its kernel as before. This subobject belongs to t since no
shift from f maps nontrivially to K. Inside it take a shortest
nonzero ordinary t-submodule P. This is a positive label,
and the inclusion is monic in h by its ordinary torsion
quotient. This gives b. Its composite to U[1] is monic, which
puts E in f by the cohomology sequence. The extension of P
by U splits after pushout along i. By adjunction this gives
existence in (2) for all Λ-modules. Uniqueness follows from
Hom_B(P,M)=0. Both properties descend uniformly by the same
reduced product, since restriction is a map of Hom functors
from finite modules. A sequence of failures of either property
would give a nonzero reduced product of kernels or cokernels.

This construction only requires that ker b be in f. Producing
such a b with zero ordinary kernel is exactly the nonzero
ordinary submodule question for the corresponding test, since
any ordinary torsion submodule with the property contains a
positive label and restriction preserves extension of the maps.

## Changing the target and testing negative labels

There is a version with an ordinary inclusion if we test extension
on negative labels. Fix any sufficiently long negative U. One
can choose an arrow of Claim 122, or under escape an arrow with
the stronger vanishing of Claim 124, so that K contains an
ordinary positive sublabel P for which (2) holds for all
sufficiently long negative labels M. This choice does not
require Y to be shortest.

Indeed let L be the image of F⊗_B U in a product of copies
of F under all F-linear maps to F. The unit embeds U in L
since U embeds in F. The quotient L/U is a directed union of
finite torsion modules by the signs on the stage quotients,
and is nonzero since L is a nonzero F-module. Choose a positive
sublabel P⊂L/U and write E for its preimage in L. Every U→F
extends over E. The connecting map P→U[1] therefore belongs
to the ideal J of the [regular module test](2026-12-13-054512-testing-maps-by-the-regular-module-and-generating-all-late-modules-after-tilting.md),
so every U→M for a sufficiently long negative label extends
uniquely over E.

The finite E embeds into a finite power of F by a finite choice
of coordinates. Its image lies in a power of one stage A. This
power embeds as an A-module in every sufficiently long negative
label V. For any nonzero x∈A one has 1∈CxC for all sufficiently
late stages C, uniformly by
the decreasing closed sets of failures on projective A (see
the uniform rank argument in the [ordinary lifting note](2026-12-20-101900-lifting-across-ordinary-epimorphisms-at-close-integral-classes.md)).
Thus the rank of x on V grows uniformly at least linearly in
|V|. For fixed m the general m vectors v_j∈V give an injection
A^m→V by (x_j)↦Σ x_j v_j. For each nonzero tuple the vanishing
condition has codimension growing at least linearly, while the
parameter space of tuples has fixed dimension.

Compose E↪V with the enlargement V→Y of Claim 122, using
Claim 124 instead under escape if desired. The composite on
U still has the required vanishing by functoriality of pushout,
and E/U embeds in Y/U as asserted.

## Canonical implications

Keep the upper interval obstruction and simultaneous generation
under escape in Claim 124. Replace its ordinary submodule assertion
by the tilted version. The obstruction modulo I and the common
subobject for F apply in both cases of Claim 92.
