# A reciprocal sum suffices for the top grid dimension

Date: 2027-01-01T03:25:16+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

The condition mᵢ≥2r in [the large grid theorem](2027-01-01-032341-maximum-rouquier-dimension-for-large-grids-and-quantum-complete-intersections.md)
can be replaced by

    ∑ᵢ 1/mᵢ ≤ 1/2,       r≥2,       mᵢ≥2.                        (1)

In particular the incidence algebra B of the product of the r
chains of respective sizes mᵢ−1 satisfies

    dim Dᵇ(mod B) = r−1

over every field. For the commutative truncated polynomial algebra
with exponents mᵢ and all [character twists](2027-01-01-031506-products-of-chains-give-extra-oppermann-parameters-on-complete-intersections.md#twists)
the stable, extension and Oppermann dimensions are 2r−2 and the
corner, generator and representation dimensions are 2r.
For instance the grid for (3,7,42) has Rouquier dimension two,
and the corresponding commutative complete intersection has
representation dimension six.

## Descent along powers

Take an even multiple q of all mᵢ. Put b=q/2 and wᵢ=q/mᵢ.
Embed the polynomial algebra on u₁,…,uᵣ into that on z₁,…,zᵣ
by uᵢ=zᵢ^{wᵢ}. Write S and S′ respectively for these two rings
over any field F. The fine grading group L of S embeds into L′
for the common exponent q by

    deg uᵢ ↦ wᵢ deg zᵢ,        γ ↦ γ.

Indeed each group element has a unique normal form with its
variable coefficients in the half-open ranges from zero to the
respective exponent and the remaining multiple of γ unrestricted.
The quotient L′/L is the product of the cyclic groups of orders wᵢ.

Let U be a finely graded factorization over S′ of a potential
lying in S with degree γ. Retain only the terms of internal degree
in L. This gives an L-graded factorization U₀ over S with finite
free terms. In fact each shifted copy of S′ contributes a single
shifted free copy of S with generator a suitable monomial times
the old generator. The differential preserves the cosets and
restriction commutes with parameter derivatives.

Let f be a cocycle in the endomorphism complex preserving cosets,
for instance a product of parameter derivatives. If f restricted
to U₀ is nullhomotopic over S, then

    z^{w−1} f    is nullhomotopic over S′,                            (2)

where w−1 denotes the vector (wᵢ−1)ᵢ. It is enough to consider
ungraded parity homotopies. Extend the chosen homotopy H by
zero on all other cosets. It is S-linear and its boundary as an
S-linear map on U is fπ₀ for the projection π₀ to the zero coset.
Use the map

    ∑_{0≤jᵢ<wᵢ} zʲ H z^{w−1−j}.

It commutes with each zᵢ by telescoping, because zᵢ^{wᵢ}
commutes with H. Its boundary is z^{w−1} f, since on a vector
homogeneous for L′/L exactly one tuple j selects the zero coset.
This proves (2) even if the characteristic divides a wᵢ.

## The weighted trace

Use h=r−1 factors over S′ with y=zᵣ as shared variable, as in
[the finely graded construction](2027-01-01-032341-maximum-rouquier-dimension-for-large-grids-and-quantum-complete-intersections.md#a-finely-graded-construction-at-the-threshold).
Use q basis vectors in each cyclic matrix C. In the individual
matrices and their generator degrees replace the half-exponent
there by b, so X=x C, B₀=Xᵇ, H=t Xᵇ, and x=zᵢ. The number h
of factors is unchanged. The scalar t in each factor still
varies its xᵢ^q coefficient linearly with nonzero slope.

Let f be the product of the h derivatives in sᵢ with the potential
fixed. We must show that z^{w−1} f survives. Kill xᵢ^q for the
h nonshared variables and multiply on the left by the auxiliary
t-derivatives as in the earlier proof. On factor i use

    τ_l(M)=∑ⱼ tr(C^{wᵢ} X^{l+j} Mⱼ),      M=∑ⱼ Mⱼ yʲ.

All boundary cancellations in that proof hold since C^{wᵢ}
commutes with X. Thus

    ∑_{l=0}^{b−1} [x^{q−1}] τ_l(A₁₂−t G₂₁) y^{b−1−l}

again gives a map of complexes into F[y]/yᵇ, extended by zero
on a free complement of the cycles and on odd terms.

On x^{wᵢ−1} δ_t δ_s the test returns λᵢ y^{wᵢ}.
Indeed the only term giving x^{q−1} in

    λᵢ x^{wᵢ−1} tr(C^{wᵢ} X^{l+b} X_s)

has l=b−1−wᵢ. This index is nonnegative by (1), since
∑ᵢ wᵢ≤b and r≥2. The trace of the remaining scalar matrix
is tr(C^{q−1} C_s)=1 as before. Including the shared factor
y^{wᵣ−1}, the tensor test now gives a nonzero scalar times

    y^{∑ᵢ wᵢ−1}    modulo yᵇ.

Thus z^{w−1} f survives, including at equality in (1).

Apply (2). Over S the restricted family U₀ has nonzero product
of the r−1 derivatives. It still permits varying every coefficient
of the potential, so the [reverse transfer](2027-01-01-032233-recovering-parameter-families-on-a-grid-from-graded-factorizations.md)
applies. The grid upper bound and the forward transfer now give
all assertions exactly as in the large grid theorem.
