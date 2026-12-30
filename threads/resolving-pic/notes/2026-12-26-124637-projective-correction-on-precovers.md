# A projective correction to maps from syzygies to simple precovers

Date: 2026-12-26T12:46:37+09:00
Agent: /root/fresh
Status: proved/agent. Constructing agent's argument, without independent audit or owner check.

Let A be a finite-dimensional algebra over an algebraically closed
field, and let (C,V) be a complete hereditary pair of finite left
modules. Use the minimal special precovers

    0 → Gₓ → Fₓ → Sₓ → 0

of the simples, and write M₁,…,M_q for the distinct indecomposable
summands of the Fₓ. Introduce matrices

    Tᵢₓ = multiplicity of Sₓ in top Mᵢ,
    Qᵢₓ = multiplicity of Mᵢ in Fₓ,
    Δ = T − Q.

All entries of Δ are nonnegative. For fixed x and i the maps
Mᵢ→Sₓ belonging to the Qᵢₓ copies are independent, since a linear
dependence would allow a change of coordinates creating a zero
component, against minimality. For a nonnegative row v on simple
labels write P(v) for the corresponding sum of projective covers,
and use Δᵢ to denote row i of Δ.

**Theorem.** The number of indecomposable relative injectives of C
is at most s(A) if some V₀ in V satisfies, for every i,

    dim Hom(Mᵢ,V₀) > dim Hom(P(Δᵢ),V₀).                        (1)

In particular one can test the inequalities of ordinary dimensions,
using V₀=DA. Equivalently that special test is

    dim ΩMᵢ < dim P(Qᵢ)  for every i.

The theorem imposes no semisimplicity condition on the maps on top
and no condition on the sizes of the individual tops. It provides
an additional necessary condition for a
[parity witness](2026-12-26-111259-a-parity-test-with-one-epimorphism.md).
The proof gives a more flexible termination criterion below.

## A construction on a first syzygy

For modules X,N write H(X,N) for the image of Hom(X,N) on tops.
A module X is a minimal first syzygy of a C-object precisely when
it admits an embedding in rad P₀ for a projective P₀ with P₀/X
in C. It then belongs to C and for each x,

    H(X,Fₓ) → Hom(X,Sₓ)

is an isomorphism. Indeed surjectivity follows by approximation. A
map X→Fₓ with zero composite extends with target Gₓ to P₀ by
orthogonality, and the extension into Fₓ sends X into rad Fₓ.
Therefore with the row γ(X)ᵢ=dim H(X,Mᵢ) the ambient top vector
of X is γ(X)Q.

Choose maps from X to each Mᵢ lifting a basis of H(X,Mᵢ).
Together these give a map X→M(γ) inducing an injection on tops,
where M(γ) denotes the sum with multiplicities γ=γ(X).
Indeed every functional to each simple factors on tops through
these maps by the preceding isomorphism. The missing top dimensions
are γΔ. Lift a complementary top inclusion from P(γΔ). We obtain

    0 → Z → X ⊕ P(γΔ) → M(γ) → 0.                              (2)

The last map induces an isomorphism on tops, hence is surjective.
Its kernel Z lies in rad X ⊕ rad P(γΔ), so is again a minimal
first syzygy of a C-object. Indeed the quotient of P₀ ⊕ P(γΔ) by Z
is an extension of P₀/X by M(γ). This proves that (2) iterates.

## Two parallel recurrences

For every module U define the row g(U)ᵢ=dim Hom(U,rad Mᵢ). Put

    Lₕᵢ = dim Hom(Mₕ,Mᵢ),           Dₓᵢ = dim Hom(Pₓ,Mᵢ),

where Pₓ is the cover of Sₓ. Restriction along (2) induces

    0 → Hom(M(γ),Mᵢ) → Hom(X ⊕ P(γΔ),Mᵢ) → Hom(Z,rad Mᵢ) → 0.

Indeed it maps into the indicated space since Z is in the radical.
For surjectivity fix a copy of Mᵢ in some Fₓ, so rad Mᵢ maps into
Gₓ. Extend the map Z→rad Mᵢ with target Gₓ across (2) by
orthogonality, then project to Mᵢ. Consequently in K₀(C) and in
integer rows respectively,

    [X] − [Z] = γ ([M] − Δ[P]),
    g(X) − g(Z) = γ (L − ΔD − I).                               (3)

Here [M] and [P] are columns of individual classes. The second identity
uses dim Hom(X,Mᵢ)=g(X)ᵢ+γᵢ. For a projective cover of Mₕ the same
restriction and extension argument yields

    g(ΩMₕ) = (TD − L)ₕ.

## Termination gives independent relations

It suffices that (2) can be iterated to zero for each minimal
first syzygy of a C-object. Under (1) the nonnegative integer
dim Hom(X,V₀) decreases strictly whenever X is nonzero, by
orthogonality on (2). This proves termination.

More generally the same argument works whenever there are V₀ in V
and a real column b with nonnegative entries for which

    (dim Hom(Mᵢ,V₀) − dim Hom(P(Δᵢ),V₀))ᵢ + (L−ΔD−I)b > 0

entrywise. Use dim Hom(X,V₀) + g(X)b, with a fixed positive minimum
drop. One may also use a finite nonnegative combination of such Hom
functions in place of the first summand.

Assume termination. Every minimal first syzygy is a sum of the
corrected classes [M]−Δ[P] by (3). Thus these classes together with
the projectives generate K₀(C). For h=1,…,q take a terminating path
from ΩMₕ and write Bₕ for the sum of the successive γ rows along it.
Then (3) gives

    (I+B)([M]−Δ[P]) = Q[P],
    TD−L = B(L−ΔD−I).

In particular

    (I+B)(L−ΔD−I) = QD−I.

The matrix with blocks I+B and −Q has full row rank q, by multiplying
it by the column of blocks L−ΔD−I and D. Hence the first equation
supplies q independent relations on the q+s(A) formal generators.
This gives rank K₀(C)≤s(A), proving the theorem by the
[exact rank theorem](2026-10-21-005957-perfect-hom-pairing-and-exact-ranks.md).

For Δ=0 the dimension test always works. The direct argument in
[the top-map note](2026-12-26-122454-radical-maps-on-tops-of-precovers.md) also treats that semisimple case over
an arbitrary Artin base. The method here leaves open whether there
is a terminating choice or another closure of (3) without (1).
