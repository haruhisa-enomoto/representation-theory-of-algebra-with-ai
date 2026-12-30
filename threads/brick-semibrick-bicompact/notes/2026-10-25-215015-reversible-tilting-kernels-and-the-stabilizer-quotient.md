# Reversible tilting kernels and the stabilizer quotient

Date: 2026-10-25T21:50:15+09:00
Agent: /root
Status: proved/agent; not independently audited or owner-checked

Use finite left modules over a basic finite-dimensional algebra A over
an algebraically closed field k. Let T be a functorially finite torsion
class containing D_k A, let F=T^perp, and let V be its basic classical
tilting generator. Put Gamma=End_A(V)^op. Write

    H=Hom_A(V,-): T -> Y,
    E=Ext_A^1(V,-): F -> X

for the tilting equivalences. The pair (X,Y) is a torsion pair in
mod Gamma. The [minimal-profile construction](2026-10-25-205924-minimal-quotient-profiles-and-a-fixed-tilting-framing.md)
provides precisely this situation for an infinite family in a hypothetical
minimal counterexample to finite-size uniqueness; there T and Y have
finitely many bricks.

The fixed semibrick presentation from that construction has a reversible
description by submodule Grassmannians. Its automorphism group and all
morphism spaces can be identified exactly. For a brick, the stabilizer
modulo maps that vanish on the reconstructed module is scalar; the
stabilizer itself need not be scalar.

## 1. Fixed maps from the simple socles

Let S_1,...,S_r be the ordinary A-simples in F, and let I_i be the
injective envelope of S_i. Both I_i and I_i/S_i belong to T, since
D_k A belongs to T and T is quotient-closed. Define

    L_i=H(I_i),       U_i=H(I_i/S_i),       W_i=E(S_i).

Applying H to the injective-envelope sequence gives fixed exact sequences

    0 -> L_i --ell_i--> U_i -> W_i -> 0.                (1)

Here L_i and U_i belong to Y, while W_i belongs to X. The modules W_i
form a semibrick. Moreover L_i is Ext-injective within Y: the equivalence
H identifies extensions with endpoints in Y with those in T, and I_i
is injective. Consequently U_i -> W_i is a right Y-approximation.
This does not assert that L_i is injective in mod Gamma.

For a nonzero vector m=(m_1,...,m_r) of nonnegative integers, use the
subscript m for the corresponding direct sums. Thus

    S_m=direct-sum_i S_i^{m_i},     I_m=I(S_m),
    0 -> L_m --ell_m--> U_m -> W_m -> 0.                (2)

We regard L_m as a submodule of U_m through ell_m.

## 2. The parameter space and its inverse construction

For a Gamma-dimension vector e, let Omega_(m,e) be the locus in the
Gamma-submodule Grassmannian Gr_Gamma(e,U_m) defined by

    K intersect L_m=0,       Z=U_m/K belongs to Y.       (3)

This is an open locus. The first condition is an intersection-rank
condition. For the second, a fixed length-one projective resolution of
the right Gamma-module V expresses Tor_1^Gamma(V,Z)=0 as injectivity of
a map between vector bundles of fixed ranks on the quotient family.
Thus it is open as well. Since Y is submodule-closed, K belongs to Y
automatically.

For every K in this locus, form

    M=U_m/(K+L_m)=W_m/pi(K).

Then M belongs to X, because X is quotient-closed, and there are exact
sequences

    0 -> K -> U_m -> Z -> 0,
    0 -> L_m -> Z -> M -> 0,
    0 -> K -> W_m -> M -> 0.                            (4)

The last sequence uses the injection pi|_K provided by (3).

Apply the exact inverse of H on Y to the first sequence in (4). This
gives a sequence in T,

    0 -> Q -> I_m/S_m -> C -> 0.

Let B be the inverse image of Q in I_m. Equivalently, B is the kernel
of the induced epimorphism I_m -> C. Since S_m is contained in B and
is the whole socle of I_m,

    soc B=S_m,       B/soc B=Q belongs to T.            (5)

The map H(I_m) -> H(C) is the injection L_m -> Z in (4). Left
exactness therefore gives H(B)=0, so B belongs to F. The same long
exact sequence gives

    E(B)=M.                                           (6)

Conversely, suppose B belongs to F, soc B is isomorphic to S_m, and
B/soc B belongs to T. Embed B in its injective envelope I_m, with
socle S_m. Put Q=B/S_m and C=I_m/B. The module C belongs to T, since
it is a quotient of I_m. Applying H to

    0 -> Q -> I_m/S_m -> C -> 0

produces K=H(Q) contained in U_m, with U_m/K=H(C) in Y. The kernel
of L_m -> H(C) is H(B)=0, proving K intersect L_m=0. This reverses
the construction above.

Thus the union of the Omega_(m,e), for fixed m, parametrizes exactly
the embedded modules

    S_m subset B subset I_m,
    B in F,          B/S_m in T.                       (7)

The assertion is a bijection on k-points, compatible with the
automorphism actions below; no scheme-level equivalence is needed.
In the application of Claim 156, all members of its chosen infinite
family occur in (7).

## 3. All maps and the acting group

Let K and K' give B contained in I_m and B' contained in I_m', with
C=I_m/B. Every map B -> B' extends to a map I_m -> I_m', because
I_m' is injective. Hence restriction gives the exact sequence

    0 -> Hom_A(C,I_m')
      -> {f in Hom_A(I_m,I_m') : f(B) subset B'}
      -> Hom_A(B,B') -> 0.                             (8)

The first arrow composes with I_m -> C.

Every map I_m -> I_m' preserves socles and descends to a map
I_m/S_m -> I_m'/S_m'. Full faithfulness of H identifies it with a
commuting pair of maps between L_m -> U_m and L_m' -> U_m'. Conversely,
every such commuting pair comes from a map of injective envelopes:
the map on the quotients is determined by the one on the envelopes,
since I_m -> I_m/S_m is surjective. The condition f(B) subset B'
becomes the condition that the U-map sends K into K'. Under these
identifications the kernel in (8) is

    Hom_Gamma(Z,L_m').                                 (9)

In particular the acting group is

    G_m=Aut_Gamma(L_m --ell_m--> U_m)
       isomorphic to Aut_A(I_m).                      (10)

Its orbits classify the isomorphism classes of the modules in (7).
Indeed an isomorphism B -> B' extends to an endomorphism of I_m whose
restriction to its essential socle is invertible. That endomorphism
is injective, hence an automorphism. The converse is immediate.

Write

    E_K={f in End_A(I_m) : f(B) subset B},
    J_K=Hom_A(C,I_m),

where J_K is embedded by composition with I_m -> C. Then (8) gives
an isomorphism of algebras

    End_A(B) isomorphic to E_K/J_K.                    (11)

Every element of J_K kills S_m. The kernel of the restriction
End_A(I_m) -> End_A(S_m) is its Jacobson radical: restriction is
surjective by injectivity, and a map that is invertible on the
essential socle is invertible on I_m. Thus J_K lies in that nilpotent
radical. It is an ideal of E_K and lies in rad E_K. If B is a brick,
then E_K/J_K=k, so E_K is local and rad E_K=J_K.

Accordingly the stabilizer of a brick has dimension

    dim Stab_(G_m)(K)=dim Hom_A(C,I_m)+1,               (12)

not necessarily one. This is the dimension of the unit group of E_K,
which is an open subset of that finite-dimensional algebra.

## 4. Orbit dimensions and the remaining multiplicity problem

Injectivity of I_m gives a surjection End_A(I_m) -> Hom_A(B,I_m)
with kernel Hom_A(C,I_m). Subtracting stabilizer dimensions therefore
gives, for every point of (7),

    dim G_m.K=dim Hom_A(B,I_m)-dim End_A(B).             (13)

If b_i=dim_k e_i B and the idempotent e_i corresponds to S_i, then
Hom_A(B,I_i) is dual to e_i B. For a brick, (13) becomes

    dim G_m.K=sum_i m_i b_i-1.                         (14)

The brick locus in Omega_(m,e) is open. Indeed M=W_m/pi(K) is a
family of Gamma-modules of fixed dimension vector, so the condition
dim End_Gamma(M)=1 is open; the equivalence E identifies this with
brickness of B. Under U(A), this locus has finitely many G_m-orbits:
all its B are submodules of the fixed finite-dimensional I_m, and U
implies that there are finitely many bricks in each bounded dimension.

The setup is now exact, but it supplies no bound on m. Since

    sum_i m_i <= dim B <= dim I_m
              <= (dim A) sum_i m_i,                   (15)

bounding these multiplicities would bound all relevant bricks, and
then brick-discreteness would finish the selected infinite-family
contradiction. Conversely, an infinite family under U requires
unbounded m. Once m is bounded, its kernels are bounded automatically.

Two qualifications matter in applying a dimension argument. First,
the ambient space is a module-submodule Grassmannian; its equations
come from the Gamma-action and its components need not have the
dimension of an ordinary Grassmannian. Second, brickness makes the
quotient (11) scalar, not the entire stabilizer. The kernel J_K in
(12) can vary with K and m. Thus the scalar-stabilizer dimension
estimates for ordinary framing spaces cannot be applied directly to
this model. Finiteness of the bricks in Y supplies neither a finite
additive generator for Y nor the bound in (15).

## Canonical implications

Strengthen Claim 156 with the reversible fixed-map parameterization
and its quotient-stabilizer description. Keep the unresolved
multiplicity bound explicit in the ledger and ACTIVE.md. This does
not transfer U to all Gamma-modules or lower their number of simples,
and it does not prove finite-size uniqueness. No module computation,
data/ artifact, manuscript edit, or independent audit was performed.
