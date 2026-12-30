# Summands of the coefficient presentation at an extremal separator

Date: 2026-12-20T09:46:00+09:00
Agent: OpenAI Codex, simple target discovery subagent
Status: proved/agent, pending owner check
Provenance: New argument in the December 19 Démonet campaign, using
the coefficient construction of the matrix subagent in 2026-12-20-084200,
085630 and 090000 and Claim 95. No independent audit.

Use the minimum model B⊂F, finite stages A, matrix rank ultraproduct C,
coefficient presentation M and induced presentation N of 084200.
Write S=F⊗ₖCᵒᵖ, M_A=A⊗_B M, S_A=A⊗ₖCᵒᵖ, P=N/sing_C N.
Let θ lie on an extremal ray of the cone of weak separators over B.
Extremal rays suffice to test vanishing of the limiting regular weight
since the cone is closed and pointed in finite dimension, and the
limiting regular weight is linear there by the stage formula.
For a finite stage write L_A=(dim e_i A e_j) in the original
coordinates. Composition vectors on finite projective C-modules with
a B-action use dimensions over C of e_i times the module.

## Result

Every nonzero S-summand Z of N^m, m finite, is induced from summands
Z_A of M_A^m at all sufficiently large stages, compatibly with the
quotient maps between the M_A. At all such A the class of the
projective resolution of Z_A over S_A, measured via dimensions over C
and written in original projective coordinates, is cθ for the same
c∈(0,m]. In particular the composition vector of Z_A equals c L_A θ.

No such Z is projective over C. When b>0 the composition vector of
Z/sing_C Z is c b_F, hence nonzero. In particular for m=1 the canonical
surjection N→P does not split on any nonzero S-summand of P. These
statements have opposite versions.

## Descent and the numerical class

An idempotent of N^m descends to an idempotent of M_A^m over S_A
at a finite stage. Indeed Hom_S(N^m,N^m) is the filtered colimit
of Hom_{S_A}(M_A^m,M_A^m) by adjunction and finite presentation over
B⊗ₖCᵒᵖ. This is an isomorphism of rings with respect to extension of
scalars on the right-hand system. Thus idempotency holds eventually.
Let Z_A be the corresponding image. Adjunction gives
A′⊗_A Z_A=Z_{A′} thereafter. All transition maps are surjective
by 084200, hence so are their restrictions on the summands.

The two-term resolution in 084200 gives Z_A a resolution by finite
projectives of length at most one. Indeed Z_A is finitely presented,
being a summand of a finitely presented module, and has projective
dimension at most one. For a projective over S_A decompose its top
modulo rad A using the matrix blocks of A/rad A. Each multiplicity
space is a finite projective right C-module. The projective itself
is a sum of the corresponding primitive A-projectives tensored with
these spaces. An isomorphism on tops lifts since the source is projective
and the ideal (rad A)⊗Cᵒᵖ is nilpotent, by lifting both inverse maps.
Subtract the resulting C-dimensions and use the projective lattice
isomorphism of Claim 95 to write the class as a real vector g in
the original coordinates. Then Z_A has composition vector L_A g.
The same g works at every larger stage since Tor₁^A(A′,M_A)=0
by the induced resolutions, and hence this holds also for Z_A.

For X∈t_A the map D X⊗_A d_A is monic, where d_A is the differential
of the induced presentation. For X∈f_A it is surjective. Both
assertions follow by restriction to B and the tests of 084200.
These tests hold on each summand since they concern Tor₁ and tensor
with M_A. Thus g and mθ−g are weak separators for the restricted pair.
In particular

    0 ≤ g[X] ≤ mθ[X]    for X∈t_A,
    0 ≥ g[X] ≥ mθ[X]    for X∈f_A.

Every sufficiently long B-label admits A. On the remaining labels
there are only finitely many composition vectors, with strict signs
at θ. Hence θ±εg have the correct weak signs on all labels for
sufficiently small positive ε. These suffice on t,f by the finite
label filtrations. Extremality forces g=cθ with 0≤c≤m. Since
Z_A is C-projective and surjects onto nonzero Z, one has c>0.

## Passage to F

The kernel of Z_A→Z is the increasing union of the kernels of
Z_A→Z_{A′}. Its rank closure is a summand with quotient Z/sing_C Z
by 085630. In particular the composition vector of this quotient
is c b_F by the formula for Z_{A′} and the stage limit 005445 of
2026-12-13. If Z were projective over C, the kernel of Z_A→Z
would be finitely generated over C. Then it would stabilize at one
finite stage. This is impossible as L_{A′} θ decreases strictly
in at least one coordinate at every strict stage enlargement, by
the strict negative test on the nonzero dual of the increment.
Finally a section over a summand P₀⊂P gives a summand of N isomorphic
to P₀ via N→P→P₀ and the section, contrary to the preceding conclusion.
