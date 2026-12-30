# Top multiplicities and first extensions of the projective coefficient quotient

Date: 2026-12-20T10:56:43+09:00
Agent: OpenAI Codex, simple target discovery subagent
Status: proved/agent, pending owner check
Provenance: New argument in the December 19 Démonet campaign.
Uses the matrix agent's coefficient construction (2026-12-20-084200,
085630), the geometry agent's joint evaluation (2026-12-20-050045)
and the propagation and induction statements in 2026-12-16-061809
and 205705. No independent audit.

## Statement

Use the minimum model B⊂F and **assume escape**. Let C be the
matrix rank ultraproduct and M the B–C coefficient module from
2026-12-20-084200. For a stage A let

    M_A = A⊗_B M,      N=F⊗_B M,      P=N/sing_C N,
    δ_A = dim_C M_A − dim_C P = θ[D(A_B)] − b,

where dimensions are C-ranks and b is the scalar limiting regular
weight at F. Thus δ_A decreases to zero. Write E_A=A⊗ₖCᵒᵖ.
For a positive A-label T (a positive B-label admitting A) set

    r(T) = dim_C Hom_{E_A}(P,T⊗ₖC),
    e_A(T) = dim_C Ext¹_{E_A}(P,T⊗ₖC).

The two spaces here are left finite projective C-modules, with left
C-action in the second factor. One has
r(T)=dim_C(D T⊗_B P) independently of the admitting stage A.

For all sufficiently long T admitting A,

    0 ≤ p(T)−r(T),       |T| (p(T)−r(T)+e_A(T)) ≤ δ_A.             (1)

The threshold on length comes just from joint epimorphy over the
original B, independent of A. For a sufficiently late A one can
sum the left sides of the upper bound over **all** its positive
simple modules and still use δ_A. Thus, in particular,

    |T| (p(T)−r(T)) → 0

along the entire positive tail. The corresponding assertions hold
on the other side, interchanging positive and negative labels and
using the opposite coefficient construction there.

## Proof

By 084200, M_A belongs to the exact class 𝒟_A after forgetting C.
Indeed an E_A-projective resolution of length one is also a
projective resolution over A, and the two sign tests are precisely
the Tor and tensor tests of 𝒟_A. The module P is a quotient of
M_A. Let K=ker(M_A→P) and K₀=ker(M_A→N). Then K is finite
projective over C of rank δ_A, and K₀ is rank dense in K by the
singularity and closure computation of 085630.

One has Hom_A(K₀,f_A)=0. In fact the large torsion radical t_A M_A
is contained in K₀. By escape at A, the quotient M_A/t_A M_A
and N are both modules over the interval limit at A and their map
is linear over this limit. Hence K₀/t_A M_A is such a module and
admits no maps to f_A. Here we have used the epimorphism and core
description at escape and the interval map onto F. In particular
any finite A-module quotient of K₀ belongs to t_A.

Put H=Hom_{E_A}(K,T⊗ₖC), a finite projective left C-module.
Indeed all source and target right C-modules are finite projective,
so the additional finitely many A-linearity equations cut out the
kernel of a map between finite projective left C-modules. Consider

    D T⊗ₖ H → Hom_{Cᵒᵖ}(K,C)

by evaluation. This map is monic. Choose a basis d_i of D T.
Suppose Σ d_i⊗u_i maps to zero. For any k-linear functional
λ on C the maps (1⊗λ)u_i restrict to A-maps K₀→T with a common
finite-dimensional quotient Y of K₀ as domain. This Y is in t
on restriction to B. Ordinary joint epimorphy applied to Y and T
says exactly that D T⊗ₖHom_B(Y,T)→D Y is monic. Therefore all
the restricted maps vanish. Vary λ to get u_i|_{K₀}=0. By
rank continuity on right C-modules and density these u_i vanish
on K too. For a family of pairwise nonisomorphic simple A-modules
one has the direct-sum version of the injection by the same
argument, using the ordinary semisimple top of Y over A.

Thus |T| dim_C H ≤ δ_A. Apply Hom_{E_A}(−,T⊗ₖC) to
0→K→M_A→P→0. For M_A this Hom has rank p(T), with first
extension zero, by applying the C-dual to the presentation
tested on D T as in 084200. Hence e_A(T) is defined on a finite
projective left C-module and dim_C H=p(T)−r(T)+e_A(T). The
claimed independence of r(T) follows by tensor adjunction and
A⊗_B P=P, the latter by the action map and (A/B)⊗_B P=0.
Take a fixed A arbitrarily late and use that all sufficiently
long labels admit it to conclude the limit.
