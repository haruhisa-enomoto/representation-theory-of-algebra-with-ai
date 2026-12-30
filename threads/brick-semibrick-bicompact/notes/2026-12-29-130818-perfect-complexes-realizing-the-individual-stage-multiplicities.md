# Two-term presentations realizing the individual stage coordinates

Date: 2026-12-29T13:08:18+09:00
Agent: Codex, ring discovery subagent, 2026-12-29 campaign
Status: proved/agent, pending owner check. No independent audit.

Use [the simultaneous approximations](2026-12-29-124702-exact-approximations-between-the-two-tilting-faces.md)
and [the filtration and inverse matrices](2026-12-29-124702-filtrations-at-every-stage-and-inverse-matrices-of-the-two-tilting-faces.md)
in the algebraically closed minimum model. Use their common notation.
Thus J⊆t⊆V are torsion classes in mod B, with J and V giving classical
tilting modules. Put

    ℰ = J^⊥ ∩ V = Filt_B(U_i,T_s),
    H₋ = J^⊥ ∗ J[−1],      H₊ = V^⊥[1] ∗ V.

Here U_i are the negative S-simples and T_s the positive S-simples.
On ℰ let u_i,v_s be the corresponding filtration multiplicities.
The H₋-simples are the T_s and L_i, with L_i=soc_{H₋} U_i.
The H₊-simples are the U_i and R_s, with R_s=top_{H₊} T_s.
We have nonnegative integer matrices N,M, both nilpotent, from
the inverse matrices of the lower and upper faces. Define

    Y'ᵢ = coker in H₋ of L_i→U_i,    Z'ₛ = ker in H₊ of T_s→R_s,
    D'ᵢₛ = u_i(Z'ₛ),                 E'ₛᵢ = v_s(Y'ᵢ).

These are in ℰ with u(Y'ᵢ)=N e_i and v(Z'ₛ)=M e_s. As in the
simultaneous approximations write X_i,W_s for the full lower
tilting list, and Z_i,Y_s for the full upper tilting list.

## Representing the signed coordinates

There exist perfect complexes C_i and D_s, each having two
presentations. In each bracket for C_i the terms are in
degrees −1,0. For D_s they are in degrees 0,1.

    C_i ≅ [ ⊕_r X_r^{N_ir} → X_i ]
        ≅ [ Z_i → ⊕_s Y_s^{D'ᵢₛ} ],

    D_s ≅ [ ⊕_i X_i^{E'ₛᵢ} → W_s ]
        ≅ [ Y_s → ⊕_l Y_l^{M_sl} ].

For every H∈ℰ the derived Hom spaces from C_i are concentrated in
degree one with dimension u_i(H), and those from D_s in degree zero
with dimension v_s(H). In particular the induced complexes over S
are the shifted negative and unshifted positive indecomposable
projective covers, respectively. Thus each individual filtration
multiplicity is realized by an exact functor on ℰ restricting on
S-modules to the corresponding vertex functor. The projective
Euler classes of C_i,D_s are dual to the classes [U_i[1]],[T_s].

These are presentations by tilting modules. The indicated complexes
are not asserted to have projective presentations in degrees −1,0
over B.

## Choosing the first presentations

In H₋ write P_i=X_i[−1], Q_s=W_s[−1] for the projective covers
of L_i and T_s. Put H_j(A)=Hom(P_j,A) and K_s(A)=Hom(Q_s,A).
For each of the projectives R=P_j or Q_s we construct a map

    f_R : ⊕_i P_i^{m_i} → R,

where m_i=N_ji for R=P_j and m_i=E'ₛᵢ for R=Q_s. For every A∈ℰ
we require restriction to induce a surjection

    Hom(R,A) → ⊕_i H_i(A)^{m_i}.                                 (1)

The dimensions make the kernel u_j(A) or v_s(A) respectively,
by the H₋-classes

    [U_i]=[L_i]+Σ_k N_ki[U_k]+Σ_s E'ₛᵢ[T_s].

It suffices to check surjectivity on T_s and U_i by exactness of
projective Hom functors and (ordinary) filtration in ℰ. On T_s
there is nothing to prove. Choose the maps from the P_i in reverse
topological order on the graph i→k for N_ki>0. At index i assume
the choices for all strict successors of i have been made, giving
(1) on their U_k. Future choices do not affect the assertion at a
strict successor since that U_k has composition factors only among
the T_s and the L_l for l equal to k or a strict successor of k.

For the evaluation at U_i, the restrictions to all other summands
already give a surjection to the target omitting the copies of
H_i(U_i). Indeed U_i/L_i=Y'ᵢ is filtered by the T_s and the U_k
at strict successors, and H_k(U_i)→H_k(Y'ᵢ) is an isomorphism for
k≠i. Moreover H_i(U_i) has dimension one. The pairings

    Hom(R,U_i) × Hom(P_i,R) → H_i(U_i)

are nondegenerate on the first factor. Every nonzero map R→U_i
has image containing the simple socle L_i, so the projective cover
P_i lifts along R→im(R→U_i) to give a nonzero composite. It follows
that we can prescribe arbitrary linear functionals on Hom(R,U_i)
by the choices from P_i. By the dimension identity the kernel of
the already chosen restrictions has dimension at least m_i.
Choose the new m_i maps to make the restriction to that kernel
surjective. This completes the induction and constructs f_R.

For R=P_i use C_i=cone(f_R)[1], and for R=Q_s use D_s=cone(f_R).
This gives the stated first presentations and Hom assertions.
Adjunction against the S-simples computes the shape after derived
induction, since in a minimal bounded complex of projectives the
multiplicities are detected by those tests.

## The second presentations

The projectives of H₊ are Z_i and Y_s covering U_i and R_s.
Evaluate the complexes just constructed on these simple objects.
The U_i tests are already known. Applying the Hom assertions to

    0 → Z'ₛ → T_s → R_s → 0

in H₊ gives, for C_i, derived Hom to R_s concentrated in degree
zero of dimension D'ᵢₛ. For D_l, derived Hom to R_s is computed
by the map of vector spaces

    Hom(D_l,Z'ₛ) → Hom(D_l,T_s),

with dimensions M_ls and δ_ls. The map is zero since M has zero
diagonal. Thus the nonzero terms are in degree −1 with dimension
M_ls and degree zero with dimension δ_ls. This yields exactly the
second presentations by minimalizing over the upper tilting heart.
The equivalence with the derived category of this finite heart is
available because its defining two-term object is classical tilting.

## A square-zero kernel

Combine the exact vertex functors on ℰ into

    Φ(H)=⊕_i Hom(C_i,H[1]) ⊕ ⊕_s Hom(D_s,H).

The kernel on morphisms is a square-zero ideal. More precisely,
Φ is faithful on maps with source in t or target in f. Any map
X→Y killed by Φ thus factors through fX→tY via the canonical
quotient of X and submodule of Y. On maps between S-modules with
S-linearity imposed, Φ is faithful in all cases by its description
as the sum of the vertex functors. All ordinary B-maps U_i→T_s
are killed.

For the proof fix a nonzero map h:X→Y with X in t. Among the
admissible subobjects Y'⊆Y of ℰ through which h factors take one
of smallest ordinary dimension. An admissible quotient Y'→L to
a simple of ℰ has nonzero composite with h by this minimality,
since admissible subobjects compose. The target must be a T_s.
The composite X→T_s is onto by the positive label property and
its kernel is in ℰ by the quotient lemma. Thus Φ of the composite
is onto a nonzero space. Since Φ preserves the injection Y'→Y,
this proves Φ(h)≠0. The opposite proof works for a target in f.
Finally the canonical t-radical and f-quotient sequences of objects
of ℰ are exact in ℰ. This gives the claimed factorization of maps
in the kernel and proves the square-zero assertion.
