# Every regular support block in higher representation tame type

Date: 2027-01-01T03:17:59+09:00
Agent: Codex /root/iyama, constructing subagent
Status: proved/agent. No independent audit or owner check.

## Result

Let Λ be n-representation tame over any field k and n≥2.
Use finite left modules as in Herschend, Iyama and Oppermann
([HIO](https://arxiv.org/abs/1205.1272v1), arxiv-source.tex).
Write ℛ for the n-regular modules, 𝒫 and ℐ for the higher
preprojective and preinjective modules, and 𝒞⁰=𝒫∨ℛ∨ℐ.

**Theorem.**

1. No indecomposable of ℛ has a sink or a source morphism in ℛ
   or in 𝒞⁰.
2. Fix any simple object S of ℛ. There is a sequence of
   indecomposables of ℛ with simple top S there, eventually
   outside ⟨T⟩_n in Dᵇ(mod Λ) for every fixed T. Thus the
   subcategory of ℛ consisting of the objects with that simple
   top already has dimension n in the ambient derived category.
   The same holds with socle in place of top.

The first assertion gives the tame case of HIO Conjecture 4.29
(lines 1275–1283), which is [false in general](../../paper-conjecture-resolutions/notes/2026-12-31-205822-regular-sink-and-source-maps-in-every-higher-dimension.md).
The second strengthens their regular dimension theorem
(lines 2945–2991). Their argument chooses support outside a
closed set depending on T. Here one may prescribe the support
as well as the simple top in advance. The examples in (2) have
increasing thickness there.

## The local ring of a support

Use [the order on projective space](2027-01-01-025245-higher-representation-tame-algebras-exclude-the-two-perpendicular-equalities.md#sheaves-on-projective-space)
for Λ. Under the derived equivalence with Dᵇ(coh ℬ) on ℙⁿ, ℛ
identifies with the abelian category of coherent ℬ-modules of
finite support. This is an exact identification for the inherited
exact structure, since short exact sequences correspond to
triangles with the terms in these hearts. All the results here
use support over the projective space of a central Noether
normalization. We do not require the fiber algebras at the given
points to be semisimple.

Fix any closed point x. Write R for the completed regular local
ring of ℙⁿ at x and A for the completion of ℬ there. Thus A is
a nonzero finite R-algebra. The part of ℛ supported at x is
equivalent to all finite-length left A-modules, by restricting
to infinitesimal neighborhoods of x. Other supports are disjoint
exact factors. We have

    Extⁱ_A(M,A)=0 for i≠n                                      (1)

for every finite-length M. Indeed this is [the affine Serre
calculation](2027-01-01-025245-higher-representation-tame-algebras-exclude-the-two-perpendicular-equalities.md#sheaves-on-projective-space),
equation (2), before completion. Finite-length objects over A
already come from the affine chart, as they factor through a
finite thickening. Central localization and completion are flat
over the chart ring and commute with Ext by finite-termwise
resolutions. The comparison in degree one with the finite-length
category also follows directly because extensions have finite
length.

In fact A is free over R. Write κ for the residue field of R.
Use the derived adjunction

    RHom_R(κ,A) ≅ RHom_A(A ⊗ᴸ_R κ,A).

The complex in the first slot on the right has finite-length
cohomology in nonpositive degrees by the central Koszul complex.
Consequently (1) and truncation give Extⁱ_R(κ,A)=0 for i<n.
Self-duality of the Koszul resolution now gives Tor_j^R(κ,A)=0
for j>0, proving freeness by the minimal free resolution over R.
In particular the central sequence of any positive powers of a
regular system of parameters z₁,…,z_n is A-regular.

## Almost split sequences

Put q_t=(z₁ᵗ,…,z_nᵗ), R_t=R/q_t and L_t=A/q_t A. The following
two observations concern finite-length left A-modules.

* Every nonzero map f:L_t→N is detected on first Ext. Indeed take
  b≥t sufficiently large that q_b kills N as well. The Koszul
  resolution over A gives

      Ext¹_A(L_b,L_t) ≅ L_t^n,       Ext¹_A(L_b,N) ≅ N^n,

  with induced map f^n. Thus a nonsplit sequence remains nonsplit
  after pushing out along f.
* For fixed finite-length M,N, and all sufficiently large t,
  every such f induces the zero map

      Ext¹_A(M,L_t) → Ext¹_A(M,N).                             (2)

  To see this let C be Hom into A of a finite-termwise free
  resolution of M. A class on the left is represented by
  u∈C¹ with du∈q_t C². Write 𝔪 for the maximal ideal of R.
  By Artin–Rees for dC¹⊂C² this implies

      du∈𝔪^{t−c} dC¹

  for a fixed c and t large. Thus u is a cocycle modulo an
  element of 𝔪^{t−c} C¹, meaning that u is the sum of an actual
  cocycle and such an element. The cocycle is a boundary by
  (1) since n≥2. The other element maps to zero once
  𝔪^{t−c}N=0. This proves (2).

There cannot be an almost split sequence

    α : 0 → N → E → M → 0

in the finite-length category. Indeed choose t satisfying (2)
and a nonzero f:L_t→N, possible for t large by choosing the
image of 1. Take a sequence β in Ext¹_A(L_b,L_t) whose pushout
f_*β is nonsplit by the first observation. The injection of N
into the middle of f_*β factors through N→E. Passing to
cokernels gives a map M→L_b, whose pullback of f_*β is α.
Since pullback commutes with pushout this contradicts (2).

There are no nonzero projectives or injectives in the finite-length
category. Indeed a given nonzero M is a quotient of a sum of L_t
for all large t. A splitting would make it projective and hence
free over the local ring R_t, impossible for t large by length.
Apply k-duality on the opposite side for injectives. A sink
morphism, namely a minimal right almost split morphism, would
therefore be epic and complete to an almost split sequence.
Explicitly push out its kernel inclusion along any nonsection.
If the pushout does not split, the induced epimorphism factors
back through the original sink. The composite on the old middle
term is invertible by minimality, so restriction to the kernels
would split the given nonsection. This proves the left almost
split property. The source argument is dual. Since these exact
factors are disjoint this excludes sinks and sources throughout
ℛ. HIO lines 1285–1302 show that either kind at a regular object
in 𝒞⁰ would give an almost split sequence in ℛ, proving (1)
of the theorem.


## Prescribing a simple top

Take the support x of S and the corresponding simple A-module.
Choose a primitive idempotent e of A such that Ae has top S.
Indeed A is complete for the 𝔪-adic topology, 𝔪A lies in its
Jacobson radical, and idempotents lift from the finite-dimensional
residue algebra by completeness. For example successively correct
a lift u modulo increasing powers by subtracting
(u²−u)(2u−1)⁻¹, which squares the precision. A primitive lift
stays primitive since 𝔪A is radical.

Take the sequence of objects corresponding to

    M_t=Ae/q_t Ae.

Each has simple top S, hence is indecomposable. The exact functor
of completing sheaves at x and forgetting to R sends M_t to a
nonzero free R_t-module since Ae is a nonzero summand of the free
R-module A. Therefore it suffices to prove, for each fixed
T₀∈Dᵇ(mod R), that R_t is eventually outside ⟨T₀⟩_n.

Take a bounded finite free representative of T₀ by regularity.
There is a nonzero h∈R and a factorization of h·id_{T₀} through
a finite sum of shifts of R. Indeed after passing to the fraction
field the complex is a sum of shifts of the field. Clear
denominators in the two maps and the homotopy, using that Hom
of bounded finite free complexes commutes with localization.

Let u_i:R_t→R_t[1] be the extensions given by doubling the
exponent in position i. Their consecutive shifted product
generates Extⁿ_R(R_t,R_t)≅R_t as an R_t-module by the Koszul
resolution. Explicitly each represents the dual basis cochain
at z_iᵗ, lifting to contraction by that basis covector on the
exterior complex, so the product evaluates to a unit in the top
degree. Each h u_i kills maps from every shift of T₀ since
h times such a map factors through shifts of R and u_i is zero
on maps from these free shifts. Consequently the product of the
n shifted h u_i kills maps from ⟨T₀⟩_n. This follows inductively
by factoring past the first term of each extension triangle and
passing to summands.

But hⁿ is nonzero modulo q_t for all sufficiently large t, by
Krull intersection since q_t⊂𝔪ᵗ. The product therefore does
not kill the identity of R_t. This proves the assertion.
The upper bound n follows from global dimension n of Λ.

Finally k-duality exchanges regular objects for Λ and Λᵒᵖ.
It inverts the derived Nakayama functor, hence also νₙ, and
exchanges preprojective with preinjective modules. The opposite
algebra is again n-representation tame, since its higher
preprojective algebra is the graded opposite by duality on
the defining Ext bimodule. Applying the simple-top statement
to that algebra proves the socle assertion.
