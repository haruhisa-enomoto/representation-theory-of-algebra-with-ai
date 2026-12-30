# Full Hom cones do not recover intrinsic simples

Date: 2026-10-09T22:00:55+09:00
Agent: Codex /root
Status: proved/agent. Constructing-agent deductions, not independently
audited or owner-checked. No novelty claim.
Question: hom-vector-cones

## The obstruction in general

Let A be a representation-finite Artin algebra over the commutative Artin
base R. Index indecomposables by T and X, and put

    H(T,X) = length_R Hom_A(T,X) / length_R(End_A(T)/rad End_A(T)),
    h_X = H(-,X).

The full Hom matrix H is invertible. Here is the relevant elementary
argument, which also fixes conventions. For nonprojective X let

    b_X = [τX]+[X]−[E_X],

where 0→τX→E_X→X→0 is its almost split sequence and brackets are
indecomposable multiplicity vectors. Applying Hom(T,-), the defect is
one at T=X and zero at all other indecomposables, after the indicated
normalization. Thus H b_X=e_X. For projective P put

    b_P = [P]−[rad P].

Every nonretraction from an indecomposable T to P factors through rad P:
an epimorphism would split, and every proper submodule of the local
projective P lies in rad P. Hence H b_P=e_P as well. The square matrix
with these b-columns is a right inverse of H, proving invertibility.

Consequently, for **every** set B of indecomposables,

    K_H(B) = cone{h_b : b∈B}

is simplicial, each h_b spans an extreme ray, and

    h_X∈K_H(B)  iff  X∈B.                                    (1)

Indeed an expression h_X=Σ t_b h_b becomes e_X=Σ t_b e_b after
applying H⁻¹. These cones recover additive supports, not filtrations.
Their extremality condition is automatic even for nonsimple objects.
For instance, taking B to be all indecomposables of the gentle example
below makes every column extreme and every overlap middle lie in the
cone, although only the two ambient simple modules are intrinsic simples
of mod A. Thus replacing the lifted dimension vectors in claim 21 by
full Hom vectors does not give a simple-family recognition criterion.

There is also failure of reconstruction from true simples: with B the
two ambient simples, any longer indecomposable lies outside K_H(B),
although it has a B-filtration. The issue is not lost module identity.
It is that Hom vectors are not additive on nonsplit exact sequences.

## The gentle example explicitly

Take α:2→1, a loop β at 1, and β²=0 over any field k. Put
R₀=k[β]/(β²), u=β, v=1. In pairs (vertex 1,vertex 2), write

    P=(R₀,0), Q=(R₀,k; α(1)=v), M=(R₀,k; α(1)=u),
    I=(R₀,k²; α an isomorphism),
    S₁=(k,0), S₂=(0,k), T=(k,k; α=id, β=0).

These are the seven indecomposables, as enumerated in the
[earlier gentle example](2026-10-06-230434-simple-families-covers-and-lattice-obstructions.md#a-cover-can-have-two-missing-upper-simples).
The incoming ordinary k-dimensional Hom columns are:

| Source | P | Q | M | I |
| --- | ---: | ---: | ---: | ---: |
| S₁ | 1 | 1 | 1 | 1 |
| S₂ | 0 | 0 | 0 | 0 |
| T | 0 | 0 | 1 | 1 |
| P | 2 | 2 | 2 | 2 |
| Q | 0 | 1 | 1 | 2 |
| M | 1 | 1 | 2 | 2 |
| I | 0 | 0 | 1 | 2 |

For the last four rows, identify the injective arrow maps with the
subspaces L_P=0, L_Q=kv, L_M=ku, L_I=R₀. A homomorphism is uniquely
specified by multiplication f=a+bβ on R₀ with f(L_X)⊆L_Y. Counting
the permitted coefficients gives those rows. A map S₁→Y lands in ku;
a map S₂→Y is zero because α_Y is injective; a map T→Y is determined
by an element of ku∩L_Y. This proves the whole table over every field.

For the two known sequences, the table gives

    0→M→P⊕I→M→0:   2h_M−h_P−h_I = e_T+e_M,
    0→P→M⊕Q→I→0:   h_P+h_I−h_M−h_Q = e_Q+e_I.

In particular the ordinary relation 2 dim M=dim P+dim I is not a
relation among Hom columns. The columns of P,Q,M,I are independent,
and all four rays are extreme. This happens to agree with their being
the four intrinsic simples of E=add{P,Q,M,I}, but (1) shows why it
cannot be used as a simplicity criterion.

## Relation to the mesh-weight cone

Let B_np have the b_X columns for nonprojective X. Claim 1 uses

    W = {w : w≥0, B_npᵗw≥0}.

Writing w=Hᵗλ is an invertible coordinate change. Since H B_np is
the inclusion of the nonprojective coordinate vectors, it gives exactly

    W = {Hᵗλ : Hᵗλ≥0, λ_X≥0 for nonprojective X}.             (2)

The projective λ-coordinates are unrestricted except through Hᵗλ≥0.
Thus full Hom data can express the mesh-weight cone, but this cone is
not the positive span of the Hom columns of a proposed simple family.
Its zero sets are tested through the inequalities in (2).

The finite-cover dimension construction retains occurrence information
while also being additive on exact sequences upstairs. Full Hom vectors
retain identity already downstairs, but have nonzero extension defects.
This resolves the proposed direct substitution negatively; it does not
exclude a different construction using Hom defects or additional cones.

## Canonical implications

Retire hom-vector-cones: the direct Hom-column cone analogue fails in
every nonsemisimple finite-type module category. Preserve (2) as the
precise coordinate comparison with claim 1. No claim about a more
elaborate cone construction or unrestricted simple-family recognition
is settled. This is an algebraic proof and table derivation, with no
computational certificate or data output.
