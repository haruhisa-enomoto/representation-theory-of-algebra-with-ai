# The two tilting faces detected by induction at a stage

Date: 2026-12-16T13:36:02+09:00
Agent: OpenAI Codex
Status: proved/agent, pending owner check.

We use the [minimum model](2026-12-12-213539-an-injective-epimorphism-to-a-simple-algebra-from-operators-on-long-labels.md)
over algebraically closed k. Choose the base B sufficiently late
so the hypotheses apply to the opposite cut as well, using
[Claim 105](2026-12-13-035704-the-minimum-rank-hypotheses-at-finite-stages-and-on-images-of-tilting-modules.md).
For the lower construction alone this extra choice is unnecessary.
Use left modules. For any sufficiently late finite stage S, write
U₁,…,U_a and T₁,…,T_b for its negative and positive simples.
Use M for the basis matrix of their B-classes in that order.

## Statement

There are tilting summands X=⊕ X_k and Y=⊕ Y_l, basic with a
and b indecomposable terms respectively. The summands come from
two possibly different classical tilting modules. The following
holds for ordinary finite modules Z.

    S⊗_B Z=0       iff   Z∈J=Fac X,
    Hom_B(S,Z)=0   iff   Z∈G=Sub τY.                              (1)

Here J⊂t and G⊂f, and each exhausts its side as the stage increases.
With W=Filt_B(T₁,…,T_b) we have

    {Z : Ext¹_B(X,Z)=0} = J * W ⊆ t.                             (2)

The star denotes extensions with subobject from J and quotient
from W. The semistable category for every strictly positive
combination of the projective classes of the X_k is W. There
are opposite assertions with the U_i for the Y_l.

Write g(X_k),g(Y_l) for the projective classes as columns, and
P_i,Q_j for the indecomposable projective covers of U_i,T_j over
S. There are nonnegative integral unimodular matrices A and C
such that

    [g(X₁) ⋯ g(X_a) g(Y₁) ⋯ g(Y_b)]ᵀ M = diag(−A,C),
    S⊗ᴸ_B X_k ≅ (⊕ P_i^{A_ki})[1],
    S⊗ᴸ_B Y_l ≅ ⊕ Q_j^{C_lj}.                                    (3)

In particular the two lists together are a basis of the projective
lattice. They satisfy Ext¹_B(Y,X)=0. No compatibility in the
remaining direction is claimed.

In H_J=J^⊥[1]*J the T_j[1] are simple. Every other simple embeds
in at least one U_i[1]. After shifting H_J back by one, the T_j
are exactly the positive ordinary simples at the transported cut.
All labels admitting S remain relative simple there. Every new
positive relative simple is a quotient in the new category of
one of the positive labels admitting S.

## Construction on the lower side

The kernel J of induction is the left Hom perpendicular to all
S-simples by adjunction. It lies in t. Indeed a module outside t
has a negative label quotient by taking a shortest nonzero
quotient in f. That label embeds in F, hence maps nontrivially to
an S-simple, using a finite S-submodule containing its image and
a composition series. Thus the module does too. Every member
of t is eventually killed, since a map to a positive label must
be epic if nonzero and sizes escape. Functorial finiteness of J
now follows by the [relative equal-class theorem](2026-12-16-032436-the-equal-class-test-in-a-lower-torsion-interval.md)
since J⊂t⊆K. This also shows cofinality on the lower side.

As in the [single-generator calculation](2026-12-16-132646-one-generator-for-the-kernel-of-induction-and-a-radical-in-the-ray-category.md),
J eventually contains the dual regular module. The chamber at J
therefore gives a classical tilting module H with Fac H=J.
Its summands are the projectives of H_J. The proof there that
every proper quotient of T_j belongs to J and T_j[1] is simple
uses only surjectivity of induction units from the positive side
and fullness of restriction on maps from T_j. Thus it still
applies with a arbitrary.

Define X by taking all the projective summands except those
covering the T_j[1]. In particular X contains the projectives
covering **all** unshifted simples of H_J. We claim Fac X=J.
For each omitted projective its radical inclusion induces an
ordinary surjection in degree zero, since the corresponding
simple is shifted. Covering this radical in H_J gives ordinary
surjections from sums of tilting summands onto the omitted
projective, using only radical maps. Repeat the replacement on
each omitted source. When the number of steps reaches the
nilpotence index of the radical of End_B(H), the paths still
using only omitted summands vanish. This proves the claim.

Each g(X_k) is nonnegative on J and nonpositive on J^⊥ by the
projective dimension and the heart. In H_J the objects killed
by Hom(X,−) are exactly those filtered by the T_j[1]. Thus an
ordinary semistable module for a positive combination as in the
statement has zero J-radical and its shift is so filtered. To
see this, the radical and quotient separately have weight zero
by the two signs and the submodule inequality. Both the radical
and the shifted quotient then have zero evaluation on X, which
forces the radical to vanish. Conversely any member of W has
weight zero and is in J^⊥ together with its ordinary submodules.
This proves the semistability statement. If Ext¹_B(X,Z)=0, the
same holds for the J-torsion-free quotient by projective dimension,
so the quotient belongs to W by the heart test. The converse is
immediate, proving (2).

## Detection of simples and the matrix

For any simple V[1] distinct from the T_j[1] we have V∈J^⊥,
so some nonzero map V→U_i or V→T_j exists by the definition
of J. The latter case is impossible by simplicity. Thus V[1]
embeds in some U_i[1] in H_J. A remaining simple R is unshifted
and belongs to J⊂t. If it has no map to any U_i[1], then
Ext¹_B(R,−) vanishes on **all** S-simples and hence on all their
finite extensions. In particular the first Ext would vanish on
arbitrarily long labels since these admit S, contrary to
[Claim 96](2026-12-12-220841-all-simples-of-the-tilted-heart-from-the-algebra-of-operators-on-long-labels.md).
Again there is a monomorphism. This explains why the projectives
in X can be seen on socles, beyond their occurrence as
composition multiplicity tests.

On the U_i the g(X_k) evaluate to −A_ki, where

    A_ki = dim Ext¹_B(X_k,U_i),

since X_k belongs to J. They vanish on the T_j. The b omitted
projectives evaluate on the T_j by minus the identity matrix.
Unimodularity of M and of the tilting basis thus proves that
A is unimodular. Induce the projective resolution of X_k to S.
Its degree-zero cohomology vanishes by (1), so the induced
differential is split surjective. The projective kernel has
multiplicities given by the first Ext dimensions by adjunction.
This proves the lower part of (3).

## The upper side

Repeat over the opposite algebra at (D f,D t), giving a right
tilting summand X' with b terms and the matrix C. Dualizing
projective resolutions by Hom_{Bᵒᵖ}(−,B) and placing the result
in degrees −1,0 gives the presentations of Y. They are resolutions
since Hom_{Bᵒᵖ}(X',B)=0 by X'∈D f and the opposite regular sign.
They are minimal, with τY=D X'. Dualization and shift preserve
the tilting and summand assertions for the full tilting object
since the same vanishing holds on every term of that tilting
module. The projective classes change sign under the standard
lattice identification. This gives the other block of (3), and
the induction formula follows since dualizing finite projectives
commutes with base change. It also proves the assertion on G by
duality of (1). Finally Ext¹_B(Y,X)=0 since Hom_B(X,τY)=0.

## The transported labels

Use the [backward tilt calculation](2026-12-15-224401-vanishing-of-projectively-trivial-maps-out-of-an-object-and-a-change-of-heart.md)
at the functorially finite class J⊂t. The new ordinary category
is H_J[−1]=J^⊥*J[−1] with positive class t'=t∩J^⊥ and negative
class f'=f*J[−1]. Of its simples just the T_j belong to t'.
Indeed the remaining ones embed in U_i by the detection above.

A positive label at the old cut belongs to J^⊥ exactly when it
admits S. One direction uses the definition of J and the other
uses the [unit test](2026-12-15-235429-the-largest-stage-acting-on-one-label-and-a-quadratic-bound.md).
All these labels remain positive relative simples by the
submodule test under the tilt. For a new positive relative simple V
take a shortest nonzero ordinary t-submodule P⊆V. It belongs
to t' too, and is an old positive label admitting S. The map
P→V in the new category has nonzero image in t', so is epic
there. Its ordinary cokernel belongs to J. We do not need it
to be monic in the new category.

Now suppose U is a negative label admitting S. It lies in f.
Any nonzero f'-quotient of U is an ordinary module in f, since
J^⊥ is a torsion class of the new category. The map U→V to it
is an ordinary monomorphism with V/U∈J. Take a shortest nonzero
ordinary quotient Z of V in f. The induced map U→Z cannot vanish
and so embeds U into the negative label Z. Thus Z admits S by
the largest-stage test. This embedding is S-linear and Z/U is
a quotient of V/U, hence killed by induction. As an S-module
it must vanish. The embedding U→V now splits with complementary
summand in f∩J, hence is an isomorphism. This proves the
negative assertion.

## Canonical implications

The kernel and projective identities of Claim 123 extend to
arbitrary stage signs with the indicated matrices. We do not
assert that Tors_B(T_j) contains J in general or that A,C are
permutation matrices.
