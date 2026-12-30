# A bounded quotient recovers the first doubled simple basis

Date: 2026-12-20T08:29:20+09:00
Agent: Codex, geometry discovery agent in the 20261219 team.
Status: proved/agent, pending owner check.
Dependencies: 2026-12-20-081201-doubled-ideal-powers-compute-the-dominion-at-a-chamber.md and 2026-12-20-075625-operator-algebras-containing-each-fixed-stage-at-late-lower-chambers.md,
2026-12-15-233518 on lifting morphisms of cones, and the
equal-class test of 2026-12-16-032436.

## Relative simples at any doubled power

Keep the notation in 2026-12-20-081201-doubled-ideal-powers-compute-the-dominion-at-a-chamber.md. Put C=C_I, H=Dom(B,C)
and denote the two halves in h by 𝒰=w[1], 𝒱=v. For this section
I is any ideal in the radical as there. Call a nonzero ordinary
module in 𝒰_{I²} a relative simple on that side if every proper
submodule belongs to 𝒱_{I²}, and dually for the other side.
Here 'ordinary' refers to Γ/I²-modules.

Each relative simple on the 𝒰 side comes from an exact sequence
in B-mod of the form

    0→N→Y→R→0,      Y a negative C-module, R a positive C-module.    (1)

It is N[1] in h. Each opposite relative simple is P in h, where

    0→V→X→P→0,      V a negative C-module, X a positive C-module.    (2)

In particular (1) and (2) apply to all H-simples of negative and
positive sign respectively.

Indeed a relative simple L on the 𝒰 side has IL in 𝒱_I since IL
is a proper submodule, killed by I. Its quotient L/IL belongs to
𝒰_I. Ordinary B-cohomology of the sequence gives (1). Dually
the submodule of a 𝒱 relative simple killed by I is nonzero,
belongs to 𝒱_I and has quotient in 𝒰_I, giving (2). For the
last assertion, H is the image of C_{I²} in C with nilpotent
kernel, and simples in the backward tilt are relative simples
on the appropriate sides up to shift. For example a proper
𝒰-submodule of L has 𝒰-quotient so would give a proper subobject
of L[−1] after the tilt. All displayed ordinary maps between
C-modules are H-linear by the dominion theorem.

For any N,P in (1),(2), also allowing arbitrary presentations of
the displayed types, one has

    Ext¹_H(P,N) ≅ Ext¹_B(P,N).                                    (3)

Restriction is injective since any B-splitting lifts by the signs
of H/B. Given a B-extension of P by N, pull it back to X and push
out to Y. The resulting extension of X by Y lifts to C since
Ext¹_C(X,Y) is the Hom space in h_I from X to Y[1] and therefore
equals the B-extension space. The new middle E is thus a C-module.
There are maps V→E and E→R induced by the pullback and pushout,
with zero composite. Their middle cohomology realizes the original
extension, since taking the kernel of the map to R undoes the
pushout and dividing by the image of V undoes the pullback.
Both maps are H-linear by the dominion property. The induced
maps on the two ends recover the H-actions above. This proves (3).

At late lower chambers with I the mixed quotient ideal, apply
2026-12-15-233518, 'Lifting a morphism between cones', to H with
signs v,w. All H-simples are B-relative simples by the two signs
of H/B. For the required 𝒦-test the modules in (1) and (2) can be
taken over any sufficiently late fixed stage A of F as in
2026-12-20-075625-operator-algebras-containing-each-fixed-stage-at-late-lower-chambers.md. To include all B-maps between the resulting
kernels and cokernels, first choose a larger fixed stage A' with
(A/B)⊗_B A'=0, then a further A'' with (A'/B)⊗_B A''=0. The
presentations are A'-linear once all C-modules admit A'', and
maps between the end modules are A-linear. The extension lift needed
in the cited proof is (3). Thus between a negative and a positive
H-simple the mixed Hom has dimension at most one, and the nonzero
kernel or cokernel of any nonzero such map is a brick.

## A bounded quotient of Γ

Take I the full mixed quotient ideal of 2026-12-20-075625-operator-algebras-containing-each-fixed-stage-at-late-lower-chambers.md.
There is an ideal J with I²⊆J⊆I such that all of the following
hold for every sufficiently late lower chamber.

* The dimension of the basic algebra Γ/J is bounded in terms of n
  alone, independently of the minimum model.
* The Γ/I² relative simples on both sides are modules over Γ/J.
  The exact realization from 𝒞_J to 𝒞_{I²} sends the n simples
  to the n simples.
* The image of C_J→C_I is H.

To construct J, work in h and take representatives of all
extensions

    0→X→E→Y[1]→0

corresponding to a basis of Hom_B(Y,X), for every indecomposable
negative C-module Y and indecomposable positive C-module X. Take
the common annihilator in Γ of these E together with the regular
module of Γ/I. It contains I² since all E are extensions of
modules killed by I. The number of representatives and their h
lengths are bounded in terms of n. In fact the finitely many
possible basic C categories and the bounds on Q-length are in
2026-12-20-075625-operator-algebras-containing-each-fixed-stage-at-late-lower-chambers.md. Between C-simples all ordinary B-Hom
dimensions are at most one there. Ordinary C composition series
bound each Hom_B(Y,X) by the product of the two basic lengths.
As Γ is basic, h-lengths are ordinary dimensions for Γ and the
action on the indicated finite sum gives the asserted dimension
bound.

The chosen modules suffice for *every* matrix extension on
arbitrary Y,X of the same signs. Take direct sums, pullbacks and
pushouts of basis extensions to realize the entries and their
sum, using scalars and the additive structures. These operations
on modules over Γ/J still produce modules over Γ/J. By (1) and
(2) this captures every required relative simple and consequently
every simple of 𝒞_{I²}. Since the functor from 𝒞_J is exact and
conservative, preimages of simples are simple. These preimages
are n distinct objects, accounting for all simples. The image
of C_J→C_I contains H by the factorization from C_{I²}.
Conversely every mixed B-map between pure C-modules lifts in 𝒞_J
by the chosen extensions. All C-modules split as sums of pure
ones by heredity of Γ/I. Thus all B-maps between C-modules lift
and the image is precisely H.

One can write Γ/J as a split square-zero extension of kQ by I/J,
since arrows and vertex idempotents of the bipartite Q can be
lifted and there are no composable Q arrows. In particular
(rad Γ/J)^4=0, where the radical is taken in the quotient.

## The two equal-class tests on a varying bounded quotient

The torsion pair (𝒰_J,𝒱_J) satisfies the following two tests
eventually at every fixed bound on Γ/J-length.

    L∈𝒰_J,  [L]=[Z]≠0       ⇒ Hom(L,Z)≠0,
    L∈𝒱_J,  [L]=[Z]≠0       ⇒ Hom(Z,L)≠0.                      (4)

Here the classes are in Γ/J and Z is arbitrary at that dimension.
For the first case write L=N[1]. In h write the canonical sequence
of Z with submodule U[1] and quotient T. Equality gives

    [U]=[N]+[T]

in ordinary B classes. At fixed h-length all the ordinary terms
belong to 𝒦 eventually by 2026-12-16-173110, 'Uniformity along
lower sequences'. Indeed each pure part has bounded length in h.
Apply the equal-class test to N⊕T and U and use Hom_B(T,U)=0.
The resulting N→U gives a nonzero L→Z. The opposite case uses
[T]=[L]+[U], the same vanishing and a map T→L.

In particular any unbounded growth of the simple restriction
matrix from C to H produces a **non-functorially finite** torsion
pair with both tests (4) on a split square-zero extension of the
fixed bipartite Q, still of rank n and of bounded dimension.
Take a sequence with growing entries and a nonprincipal
ultrafilter, obtaining the algebra and the two halves on finite
objects over the ultrapower field by the finite matrix transfer
as in 2026-12-16-032933. A subsequence fixes Q, dimensions and
idempotent coordinates. This preserves the split square-zero
description, and (4) passes at every length.

If the limit pair were functorially finite, choose its two-term
silting and transfer it back, witnessing generation and the two
finite generator and cogenerator tests as in that note. This
identifies the pairs along the sequence on a set in the
ultrafilter. In particular the basis of simple classes for their
backward tilts is bounded: it is obtained by the integral
change of basis dual to the transferred silting, with the sign
for a heart shift. The basis from 𝒞_I is bounded in the same
Γ coordinates by the hereditary calculation. Their transition
matrix is the simple restriction matrix from C to H, since 𝒞_J
and 𝒞_{I²} have the same simple basis and these are precisely the
H-simples. This is a contradiction.

The last obstruction is conditional on unbounded transition, not
a proof of a uniform bound. In particular (4) does not assert
the test for every mixed module over the bounded quotient.
