# The actual border for adjoining the common Tor carrier

Date: 2026-10-25T00:44:05+09:00
Agent: /root/field_reductions
Recorded by: /root
Constructing attribution: `/root/field_reductions`.
Status: `proved/agent`, over any field; not independently audited or
owner-checked. No module or coefficient-family census is used.

The parent proposed adjoining the single inflated carrier
Z=rad(P0/aP1) after `/root/graded_realization` identified it in the
coefficient-Tor construction. This note proves its actual Hom border
for the balanced family, then evaluates it on the connected family
in `2026-10-25-004405-a-connected-negative-unit-brick-and-its-projective-restriction-boundary.md`. It does not assume that this
adjunction makes coefficient tensor sequences Hom-exact.

## 1. Hom spaces of the inflated carrier

Use the same source and assumptions as the actual balanced Schur
formula. The module Z=(0,k,k) has only its a' identity. Define

    a=dim_k Hom_T(k_epsilon,T).

For every old projective P_j,

    h_R(Z,P_j)=a,
    (h_R(P0,Z),h_R(P1,Z),h_R(P2,Z))=(0,1,1),
    End_R(Z)=k.                                              (1)

To prove the first assertion, a map Z -> P_j is coefficient-row
valued by the same coefficient-annihilation and a' equations used
in the general source proof. Its row parameter t must satisfy
tx=ty=0. Since x,y generate the augmentation ideal, this is exactly
the right augmentation-simple submodule of T. The case x=0 is
still covered: a directed b component is excluded by bc=z02(1).
Thus these are actual maps even with the changed left terminal
actions.

For a coefficient C_i, keep r_i,k_i,c_i,t_i from the Schur formula.
The maps into its pushout source satisfy

    h_R(Z,U_i)=a(r_i+c_i)+k_i,                               (2)

because Hom_R(Z,Y)=k is its radical inclusion. Every such map is
killed by rho_i: projective-target maps are coefficient-row valued,
and the Y map lands in its radical. Hence

    Hom_R(Z,K_i)=Hom_R(Z,U_i).

Using the actual balanced annihilator gives

    h_B(Z,E_i)=2[a(r_i+c_i)+k_i].                            (3)

Conversely an X_i -> Z map is a functional on C_i/C_iI, giving
c_i parameters. The U_i -> Z maps are precisely the P1 summands,
also c_i parameters; Hom_R(Y,Z)=0. Therefore

    h_B(E_i,Z)=2c_i.                                        (4)

No operator contribution is added in (3) or (4): Z is inflated,
so the actual annihilator and action-quotient factorizations apply.

## 2. Exact augmented Schur matrix

Write

    S=H_T+t c^tr+(2c+k-t)k^tr

for the already proved Schur matrix after eliminating the three old
projectives. Their Hom block A has

    1^tr A^(-1)=(-1,1,0),
    1^tr A^(-1)1=0.

The balanced-to-projective row is a_i A+t_i 1^tr, where
a_i=(r_i,c_i,0). Eliminating the old-projective part of (4) gives

    2c_i-(a_i A+t_i1^tr)A^(-1)(0,1,1)^tr
       =c_i-t_i.                                            (5)

Using the old-projective-to-balanced column
2A a_j^tr+2k_j1-chi_j, chi_j=(r_j+k_j,n_j,n_j)^tr, the same
elimination in (3) gives

    a c_j+(2-a)k_j.                                         (6)

Finally the residual Z diagonal is 1-a. Thus the exact augmented
Schur block, in order (balanced coefficients,Z), is

    S_plus = [ S                 c-t                  ]
             [ a c^tr+(2-a)k^tr  1-a                  ].    (7)

For split coefficient residues, the basic Cartan determinant of
End_B(R+sum E_i+Z) is -det S_plus. In the nonsplit case its exact
value is

    -det( diag(delta_1,...,delta_m,1)^(-1) S_plus ).          (8)

The coefficient rows are integral after this normalization, since
c_i,k_i,t_i and every row of H_T are divisible by the residue
dimension delta_i. Z is a new split indecomposable: it is inflated
and is not one of the three old projectives, whereas every E_i has
nonzero evaluation image. Hence (8) is a basic Cartan statement,
not merely a grouped Hom determinant.

## 3. The specified connected family

For T=k(0->1->2) augmented at2, the augmentation simple is the
sink simple. Its images in the regular module are the three paths
e2,beta,alpha beta. Therefore a=3. The selected coefficient C=L0
has t=c=k=0 and S=(1). Formula (7) is then

    S_plus=[1  0]
           [0 -2].                                          (9)

The actual five-object Hom matrix, in order (P0,P1,P2,E_C,Z), is

    [ 7 6 5 13 0]
    [ 8 7 6 15 1]
    [10 9 7 19 1]
    [ 7 6 5 14 0]
    [ 3 3 3  6 1].                                          (10)

Its dimension is162 and its determinant is +2. Thus this specific
Tor-carrier adjunction has infinite global dimension by Cartan
nonunimodularity. The result does not determine the global dimension
of the four-object algebra or of the 65-dimensional ordinary R in
the companion construction.

Formula (7) supplies a map-derived boundary for this one conceptual
adjunction. No alternative coefficient family or deletion is selected
in this note, and no homological repair is inferred from finite
coefficient global dimension alone.

## Canonical implications

This supplies the stated stage or boundary in the encoded balanced
construction. The eleven-simple outputs have determinant minus one. The original
nilpotent-action version is now excluded by a new-vertex loop; the
idempotent-action repair has open global dimension. Finite global dimension of a coefficient
input is not finite global dimension of that output. Symbolic arguments
remain proved/agent, unaudited and not owner-checked.

Source provenance: frozen scratch SHA256 `a5afa67ed0373fb8f1b25fd427538ba3cf9ed4a94f9488b079b47f2fb0204677` before date, link, and
record normalization.
