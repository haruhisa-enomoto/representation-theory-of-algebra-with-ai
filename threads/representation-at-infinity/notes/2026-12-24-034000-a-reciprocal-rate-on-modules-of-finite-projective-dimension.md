# A reciprocal rate on modules of finite projective dimension

Date: 2026-12-24T03:40:00+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Let A be a finite-dimensional algebra over any field k, with
g=id(_A A)<∞ and h=g+1. Write Σ for minimal cosyzygy on the left
and D for k-duality. As in the [one-category test](2026-12-24-033845-reading-the-two-approximation-tests-from-compositions-in-one-category.md),
write C for the left singularity category, W for the finite left
modules of finite injective dimension, T for their thick image,
and Bₗ for the cone detecting failure of right W-approximation.
Thus Bₗ uses limits **in W**, is reduced, and has zero Ext¹ sizes
into every fixed member of W. Use Sₗ and Sᵣ for syzygy on outgoing
profiles.

**Theorem.** There is an embedding with continuous linear inverse on
its image

    R : Bₗ → K_{r,f},            d_X ↦ d_{D Σ^h X},
    Sᵣ R = R Sₗ^{−1}.                                                (1)

Here K_{r,f} is the closed right cone on finite-pd modules. The
formula on actual modules specifies the ambient continuous linear
operator. The embedding works also from the unrestricted left cone
of two-sided orbits, evaluated at one time, into the full right cone.
This uses cosyzygy and k-duality. The [projective dual](2026-12-24-033331-projective-duality-of-complete-syzygy-orbits.md)
gives a different comparison, which ensures vanishing of Ext sizes
into the regular module but does not require finite-pd approximants.

Suppose id(A_A)=∞. Let λ be the limsup exponential rate of the
minimal left projective resolution of DA. Then

    r_{r,f} ≥ 1 / min Spec(Sₗ | Bₗ) ≥ 1/λ > 0,                         (2)

where the spectrum here means positive eigenvalues with nonzero
eigenprofile. In fact there is a single compatible sequence
ΩM_{j+1}≅M_j of finite right modules starting with a nonzero projective,
with limsup |M_j|^{1/j}=λ. Its terms, up to index shift, are Ω^h of
the successive right cosyzygies of A. The number λ is intrinsic
to C. All comparisons in this note use k-dimensions.

## 1. The cancellation

On all profiles use Σ by dualizing minimal syzygy over the opposite
algebra. All the operations in (1) are continuous linear by the
[syzygy formulas](2026-12-20-171836-syzygy-on-the-profile-cone-and-derived-equivalences.md).
The right-hand isomorphism Ω^{h+1}ΣᵣY≅Ω^hY of the
[reconstruction theorem](2026-12-24-033514-one-singularity-category-determines-syzygy-growth-on-both-sides.md) gives

    Σ^{h+1} ΩX ≅ Σ^h X

on the left. Hence Sᵣ R Sₗ=R. This gives the time identity since
Sₗ is invertible on the stated domains. Membership in K_{r,f}
follows immediately from finiteness of the injective dimensions.
For injectivity it remains to recover d from Σ^h d.

Use the finite list of additive categories

    U_j=add(A ⊕ Ω^{j+1} DA),       0≤j<h.

For every finite X there is a short exact sequence

    0 → L → Ω^h Σ^h X ⊕ P → X → 0                                     (3)

with P projective and L filtered by one term from each U_j, starting
with U_{h−1} as the bottom factor. To see it, start with
0→Σ^j X→I_j→Σ^{j+1}X→0 and take a projective cover of I_j.
The kernel of its composite onto Σ^{j+1}X is an extension of Σ^j X
by Ω I_j and is ΩΣ^{j+1}X up to a projective summand. Taking j-th
syzygies by the horseshoe construction gives

    0 → Ω^{j+1} I_j → Ω^{j+1}Σ^{j+1} X ⊕ P_j → Ω^j Σ^j X → 0.

Compose these surjections with the extra projective terms carried
along by identities. This proves (3).

Let U* denote the summand closure of such filtered modules. It
contains the projectives and is contravariantly finite. Here is
an elementary argument for the latter property. If U,V both admit
right approximations, approximate M first by U₀→M from U. Enlarge
U by including the projectives throughout, as we may for the
categories here. Thus this map can be chosen onto, of kernel K.
To approximate maps from extensions 0→U'→E→V'→0, a given E→M
restricts to a map U'→M lifting to U₀. Equivalently the composite
E→M→ΣK, using an injective hull of K and the connecting map,
is on U' induced by a map to the injective. Extend the latter map
to E. Subtracting leaves a map V'→ΣK. Take a right V-approximation
V₀→ΣK and form the pullback of M→ΣK with V₀⊕I_K→ΣK.
It covers all the required maps. To identify its source, write
U₀ as the pullback of M and I_K over ΣK. Projection to V₀ gives
an extension of V₀ by U₀ since I_K→ΣK is onto. This proves the
claim for one step, and finite additive generators start the
induction. Summands cause no change.

All members of U* have injective dimension at most g+h by the
exact sequences defining the syzygies and the extension bound.
Suppose now X is an N-th syzygy for N>g+h+1 and has no projective
summands. Then (3) splits, since Ext¹(X,L)=0. Every map from X to
U* factors through a projective by applying the same vanishing to
the first syzygy of a member of U*. Thus for every finite M

    Hom(Ω^h Σ^h X,M) / [U*] ≅ Hom(X,M) / [projectives],                 (4)

naturally in M. On the left divide out the maps factoring through
members of U*. This is why it suffices to know a bounded filtration
for the extra summands. Their individual isoclasses can vary.

## 2. Recovery of the original sizes

Dimensions and ranks on the left of (4) are continuous linear tests
on d_{Ω^h Σ^h X}. Indeed use a right U*-approximation of the target
and take the cokernel of the induced Hom map, quotienting by the
image also in the calculation of ranks. Dimensions and ranks on the
right recover d_X by the [additive quotient filtration](2026-12-20-164049-boundary-transport-through-additive-quotients.md)
since X has no projective summands.

For any left orbit value d take a predecessor of order N. Approximate
the predecessor by finite modules and take N-th syzygies. Their
projective summands can be removed, since d is reduced by the
[duality theorem](2026-12-24-033331-projective-duality-of-complete-syzygy-orbits.md). A summand of an N-th
syzygy still has the required Ext vanishings, the only use of depth
in (4). If d∈Bₗ take predecessors and approximants in the specified
cones. Passing through (4) proves the inverse statement by finite
linear formulas. This establishes (1).

## 3. Growth

For infinite right regular dimension, the [one-category test](2026-12-24-033845-reading-the-two-approximation-tests-from-compositions-in-one-category.md)
gives the left eigenvalue λ on Bₗ, and the [inversion theorem](2026-12-24-032113-when-the-limit-detects-failed-approximation-syzygy-is-invertible.md)
gives a positive minimum there. The embedding and the
[finite-pd radius theorem](2026-12-24-010156-the-syzygy-spectrum-of-modules-of-finite-projective-dimension.md)
prove (2).

Put X_j=Ω^j DA on the left. For j large X_j is projective-free, and
the split sequence (3) shows

    |X_j| ≤ |Ω^h Σ^h X_j| ≤ C |Σ^h X_j| ≤ C' |X_j|.

For the first inequality discard projective summands by Krull–Schmidt.
Consequently M'_j=DΣ^h X_j has the same rate. It is Ω^h of the j-th
right cosyzygy of A and ΩM'_{j+1}≅M'_j. Each term has finite pd.
Start at a nonzero term and extend toward smaller indices by its
projective resolution as far as the last nonzero projective. Reindex
the result to obtain the asserted sequence.

Finally for large j the dimension of Hom_C(qDA,q(A/rad A)[j]) equals
that of Extʲ_A(DA,A/rad A), which measures the top of the corresponding
projective term. Thus its limsup rate is λ. Here qDA generates T and
q(A/rad A) generates C. Changing either generator bounds the dimensions
in both directions by finite sums of fixed shifts with constant
multiplicities, by thick generation. This proves the intrinsic assertion.
