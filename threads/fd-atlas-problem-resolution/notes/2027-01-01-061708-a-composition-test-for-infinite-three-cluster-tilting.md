# Two-sided extension reduction and a composition test for 3-cluster tilting

Date: 2027-01-01T06:17:09+09:00
Agent: Codex /root/iyama, constructing subagent
Status: proved/agent. No independent audit or owner check.

## A sufficient condition

Let T be a Hom-finite Krull–Schmidt triangulated category
with Serre functor W[3]. In particular

    D Extⁱ(X,Y) = Ext^{3−i}(Y,WX),

where Extⁱ(X,Y)=Hom(X,Y[i]). Suppose there are countably
many indecomposable isomorphism classes at most and every
W-orbit is finite. Use additive subcategories closed under
summands. Say a subcategory is finite if it has an additive
generator. We call a W-stable subcategory rigid when its
first extensions vanish internally. Its second extensions
then vanish as well.

Here is a sufficient **individual test** for a 3-cluster
tilting subcategory. The generality with two auxiliary
subcategories lets us omit some testers and choose a
smaller class of rigid objects.

Let R₀⊂R be W-stable extension-closed subcategories.
The choice R₀=R=T is permitted. The first hypothesis
below is automatic with R=T.

1. For each X≅WX and each finite rigid U⊂R₀, there
   is a finite rigid P in R₀ containing U such that
   the following two triangles give C∈R,

       X → B → P₁ →ᵃ X[1],        P₂ → C → B →ᵇ P₂[1].

   Here a is a minimal right P-approximation and b a
   minimal left P[1]-approximation.
2. For each Z≅WZ in R with Ext¹(Z,Z) nonzero, there
   is a finite rigid Q⊂R₀ such that for a minimal right
   Q-approximation a:P→Z[1] the composition map

       m_a : Ext¹(Z,P) → Ext²(Z,Z),       u ↦ a[1] u

   is injective, and at least one of these maps is nonzero,

       m_a,              Hom(Z,P) → Ext¹(Z,Z),    f ↦ a f.

   Alternatively the same test in the opposite triangulated
   category suffices. One may use either choice for each Z.

3. Every rigid W-invariant object of R belongs to R₀.
   This is automatic when R₀=R. The weaker terminal
   condition explained below is also sufficient.

**Theorem.** Under these hypotheses every finite rigid
subcategory of R₀ extends to a 3-cluster tilting subcategory
of T contained in R₀.

The test concerns only individual objects and ordinary
compositions. Its two options for detecting an extension
are useful to distinguish. If Ext²(Z,Z) is spanned by
composites through Z of two first extensions, the second
map alone with Ext¹(Z,P)=0 could never detect anything.
Indeed postcomposition by any Z→P kills Ext²(Z,Z) in
that case, and duality gives the assertion. The first
map allows both directions of first extensions between
the tester and its probe. We claim sufficiency only.


## The two triangles

Take X,P as in the first hypothesis, without requiring
the output to lie in R for now. The two triangles always
give C≅WC and mutual orthogonality of C and P in degrees
one and two. Indeed Ext¹(P,B)=0 by the right approximation.
This persists for C by the second triangle, and
Ext¹(C,P)=0 by the left approximation. Apply Serre
duality and uniqueness of minimal approximations.

We record a drop in the dimension of Ext¹(X,X) if the
test in hypothesis 2 holds for the first map a:P₁→X[1].
Restriction along X→B gives an injection

    Ext¹(B,B) → Ext¹(X,B)

since Ext¹(P₁,B)=0. By injectivity of m_a, the last space
is the quotient of Ext¹(X,X) by the image of Hom(X,P₁)
under composition with a. The image of the injection lies
in the kernel of precomposition

    Ext¹(X,B) → Ext²(P₁,B),                  e ↦ e[1] a.

Use Ext²(P₁,X)≅Ext²(P₁,B), which follows by rigidity of
P. The composite from Ext¹(X,X) to this last space is
therefore precomposition with a up to shift and sign.
Its rank is the rank of m_a: by Serre duality its dual
is postcomposition with Wa[1] from Ext¹(X,WP₁) to
Ext²(X,WX). The map Wa is identified with a by minimality
and WX≅X. Thus either nonzero map in the test gives

    dim Ext¹(B,B) < dim Ext¹(X,X).

The second triangle cannot increase this dimension.
Indeed Ext¹(C,C)≅Ext¹(C,B) since C is orthogonal to P,
and Ext¹(B,B) surjects onto Ext¹(C,B) by Ext¹(P₂,B)=0.
This proves the strict drop for the pair of triangles.

Use star notation for extensions as in the
[2-cluster tilting criterion](2027-01-01-010703-individual-rigid-presentations-and-cluster-tilting.md).
Irrespective of the drop we have

    X ∈ P[−1]*C*P[1].                                        (1)

This shape is preserved by the dual construction,
since passing to the opposite switches the order and
reverses the shifts.


## Retaining previously chosen objects

Suppose X∈R, X≅WX and X is orthogonal to the current
finite rigid U⊂R₀ in degrees one and two. If X is rigid
we can finish by hypothesis 3. Suppose X is nonrigid.

Use hypothesis 2 on Z=X⊕U_* where U_*≅WU_* generates
U. By duality of the entire construction we may assume
the ordinary orientation of the test. The approximation
a decomposes into minimal right Q-approximations

    a_X:P_X→X[1],                a_U:P_U→U_*[1].

This direct sum assertion follows by taking projective
covers over the finite-dimensional endomorphism algebra
of a generator of Q. As Ext²(Z,Z) is concentrated on
the X,X block, injectivity implies

    Ext¹(U,P_X)=0,         Ext¹(Z,P_U)=0,

and m_{a_X} is injective. If m_a was nonzero so is
m_{a_X}. If the other map in the test was nonzero,
it too remains nonzero on the X,X block.

Form the triangle

    U₀ → P′ →ᵗ P_X →ᵖ U₀[1]

using a minimal left U[1]-approximation p. Then
P′ belongs to R₀ and is W-invariant, and E=add(U,P′)
is rigid. Indeed Ext¹(P′,U)=0 by approximation and
Ext¹(U,P′)=0 by the preceding vanishing and rigidity.
Also Ext¹(P′,P_X)=0 by Ext¹(U,P_X)=Ext¹(P_X,P_X)=0.
Together these give Ext¹(P′,P′)=0.

The composite a_X t is a right E-approximation of X[1].
There are no maps from U, and all maps from P′ factor
through t by Ext¹(U,X)=0. Any endomorphism h of P_X
lifts to P′ since ph factors through p, by completing
the resulting square to a morphism of triangles. This
proves the approximation property using that of a_X.

Moreover Ext¹(X,P′)→Ext¹(X,P_X) is an isomorphism
and Hom(X,P′)→Hom(X,P_X) is onto by orthogonality to
U. Thus a_X t passes both requirements of the test.
Removing redundant summands to make the approximation
minimal preserves them, since a zero summand contributes
nothing to either image. Use the pair of triangles with
E and this minimal approximation. The new C is in R by
extension closure and is orthogonal to E, and has strictly
smaller first self-extension dimension. This accomplishes
the step while retaining U.

## The terminal condition and conclusion

In place of hypothesis 3, the following is enough: every rigid W-invariant object of R orthogonal
to a current reservation can be expressed as in (1)
with all the terms in a finite rigid enlargement of that
reservation inside R₀, and with the outside shifts as shown.

Starting with any finite reservation and any W-invariant
tester, first use hypothesis 1 to reach an orthogonal
X in R. Repeat the strict reduction for nonrigid X. It
terminates by the decreasing dimension, and the terminal
condition finishes the construction. All occurrences of
(1) combine into one such expression with all three
terms in a single finite rigid enlargement, since
consecutive factors in the same shift of a rigid category
combine by splitting. For R₀=R the terminal condition is
automatic.

Do this for the sums of the W-orbits of all indecomposables
in succession, retaining the finite reservations, and
take their union A. Every object is a summand of an object
in A[−1]*A*A[1]. The same therefore holds in A*A[1]*A[2]
by shifting the tester and also in A[−2]*A[−1]*A.
The first of these last two expressions gives right
approximations by rigidity and the second left ones.
Every X with Ext¹(X,A)=Ext²(X,A)=0 splits off a term
in A, since its inclusion into an object in A*A[1]*A[2]
factors through the first term. Serre duality gives the
opposite perpendicular equality. This proves the theorem.


## Restricting to objects with one empty cohomology residue

Take a triangulated category of periodic complexes with the
standing finiteness and Serre assumptions and period divisible
by three. Assume W preserves the cohomology residues modulo
three. Set R₀=R to be the subcategory with cohomology zero
in residue one. It is extension-closed. Suppose there are
finite rigid W-stable subcategories L concentrated in residue
zero with the following property. For any fixed finite list
in R and any Y in T one can choose such L with Ext¹ from
L to the list zero, and with maps L→Y[1] jointly covering
cohomology in residue zero. Then in applying the theorem it
suffices to verify the composition test just on R.

Here is the precise reduction. One may use (1) twice in
the first hypothesis: its only purpose is to reach an
orthogonal tester in R, and the two expressions combine
by the same splitting argument as in the conclusion.
First take the two triangles with the given reservation U
to reach a tester Y orthogonal to U in both degrees.
Use the assumption with U as the finite list. For each
generator L₀ of L take

    L₀ → L′ → U₀ → L₀[1],

with last map a minimal right U-approximation. The new
objects lie in R and together with U generate a finite
rigid W-stable category P, by the dual of the modification
argument in the proof. Every map L₀→Y[1] lifts to a map
L′→Y[1] by Ext²(U,Y)=0. Thus a minimal right P-approximation
of Y[1] surjects on cohomology in residue zero. In the
triangle Y→B→P₁→Y[1], this makes HⁱB zero for i≡1,
since HⁱP₁=0. The next triangle preserves this by extension
closure, proving the reduction.

For example the stated condition on L holds in the analogue
of the [fivefold construction](2027-01-01-015909-an-infinite-two-cluster-tilting-subcategory-in-a-finite-module-category.md)
with six factors, W=ω[3] and period divisible by six.
Use the W-orbits of T(−n) for large n, with T the external
tilting bundle there. The orbits are rigid: check first
Ext for T by tilting, and the group in ordinary degree
four into the ω twist by Serre duality and vanishing of
second Ext for T. Ext¹ to the finite list vanishes by
Serre vanishing and the empty residue condition. The maps
needed to cover cohomology exist by negative generation
with T and T⊗ω. They lift by the periodic Ext spectral
sequence, since positive Ext into the fixed cohomology
sheaves vanishes for n large. This verifies the reduction
hypothesis only. The composition test is open here.
