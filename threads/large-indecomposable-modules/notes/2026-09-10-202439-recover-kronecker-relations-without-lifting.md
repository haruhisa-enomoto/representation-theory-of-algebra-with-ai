# Recover Kronecker relations without lifting

Date: 2026-09-10T20:24:39+09:00
Agent: GPT-6
Status: proved/agent

## Result

The socle quotient intrinsically remembers the Kronecker relation as the
kernel of a canonical map from two copies of its top. Naturality of this
map recovers the endomorphism algebra quotient directly. No endomorphism
is lifted to a projective module.

The exact scope is that of Claim 3. Let C be split basic finite-dimensional
over any field k, let J=rad C with J^n=0, and fix primitive idempotents
e_x,e_y in a complete orthogonal set; x=y is allowed. Let s,t be independent
elements of e_x J e_y with Js=sJ=Jt=tJ=0. Let T=(V,W;a,b), a,b:V -> W,
have W nonzero and ker a intersect ker b=0. The construction gives a split
surjection

    End_C(M_T) -> End_K(T)

with kernel exactly the maps into JM_T and kernel nth power zero. It also
gives compatible split surjections on Hom spaces for different T. Here
End_K denotes endomorphisms of a Kronecker representation.

## 1. Express the relation as a subspace

Put

    R_T = {(a(v),b(v)):v in V} contained in W direct-sum W.

The zero joint kernel identifies V with R_T. Under this identification,
the arrows of T are the two coordinate projections R_T -> W. Thus a
Kronecker morphism T -> T' is determined by a linear map h:W -> W' with

    (h direct-sum h)(R_T) contained in R_T'.             (1)

The source component is the restriction of h direct-sum h to the relation
subspace, expressed using V=R_T and V'=R_T'. In particular End_K(T) is
the subalgebra of End_k(W) preserving R_T in this sense.

Set P_T=Ce_y tensor_k W, and define the injective linear map

    j_T:W direct-sum W -> P_T,
    j_T(w_1,w_2)=s tensor w_1+t tensor w_2.

Independence of s,t proves injectivity. Multiplication by C acts by a
common scalar on s,t: since C is split basic, c e_x is a scalar times
e_x modulo J e_x, and Js=Jt=0. Hence j_T(R_T) is a C-submodule. Define

    M_T=P_T/j_T(R_T).

This is the same module as in the earlier socle-quotient construction.
Because s,t lie in J, j_T(R_T) is contained in JP_T, so

    M_T/JM_T = (Ce_y/J e_y) tensor_k W.

In particular U(M_T):=e_y(M_T/JM_T) identifies canonically with W.
If dim W=kappa is infinite, this top has dimension kappa and
dim P_T=(dim Ce_y)kappa=kappa. Therefore dim M_T=kappa.

## 2. A canonical map defined on any C-module

For a C-module M, set U(M)=e_y(M/JM). Define

    delta_M:U(M) direct-sum U(M) -> e_x M,
    delta_M(u_1,u_2)=s m_1+t m_2,

where m_i in e_y M represents u_i. This is well defined: a different
representative differs by an element of e_y JM, annihilated on the left
by s and t because sJ=tJ=0. The values lie in e_x M and are killed by J.

For any C-homomorphism rho:M -> M', let h=U(rho). C-linearity gives
the naturality identity

    rho delta_M = delta_M' (h direct-sum h).             (2)

For M=M_T, the representatives e_y tensor w show that delta_M_T is
the composite of j_T with the quotient P_T -> M_T. Since j_T is injective
and the quotient kernel is j_T(R_T), we obtain

    ker delta_M_T = R_T.                                (3)

This is the intrinsic recovery of the Kronecker relation. Although
representatives define delta_M, no choice survives in it, and no module
endomorphism or homomorphism is lifted.

## 3. Endomorphisms and the nilpotent kernel

Let rho:M_T -> M_T' be a C-homomorphism, and let h:W -> W' be its map
on U. Equations (2) and (3) imply (1), so h determines a Kronecker morphism
T -> T'. The resulting map on Hom spaces respects addition and composition
because the map on tops does. This gives the stated algebra homomorphism
on endomorphisms without any lift-independence or multiplicativity check.

Conversely, every h satisfying (1) makes 1 tensor h:P_T -> P_T' preserve
the relation submodules. It descends to a homomorphism M_T -> M_T' inducing
h on U. These descended maps respect composition, so they provide a
functorial splitting on Hom spaces and a splitting of endomorphism algebras.

The top of M_T is entirely at e_y. Thus the recovered Kronecker morphism
is zero exactly when rho induces zero on the whole top, equivalently

    rho(M_T) contained in JM_T'.

Such a map sends J^i M_T into J^(i+1) M_T' by C-linearity. Any product
of n composable maps of this kind is therefore zero. This proves the
kernel description and nilpotence bound of Claim 3.

For a Kronecker brick, the quotient endomorphism algebra is k, so the
kernel is the Jacobson radical and M_T is indecomposable. For arbitrary T,
the split nilpotent extension gives the radical-quotient and idempotent
consequences already proved in the
[action-on-the-top note](2026-09-10-194126-socle-quotients-through-the-action-on-the-top.md).
In particular M_T is indecomposable if and only if T is indecomposable.

## Canonical implications

This is an agent proof, not owner-checked. It gives an alternative proof
of Claim 3 in its full recorded scope, and hence a shorter socle-quotient
step for Claim 1. The module, exact infinite dimension and radical bound
are unchanged.

The earlier action-on-the-top argument removed infinite matrices and
projective-cover verification but still lifted a homomorphism to P_T.
Equations (2)--(3) remove that lift. The role of sJ=tJ=0 is now the
well-definedness of the canonical relation map, rather than the vanishing
of an error term in a chosen lift. The role of Js=Jt=0 remains closure
of the relation subspace under the C-action.

No new literature input, computation, manuscript edit or writing-state
change is made. The earlier note remains valid with its original provenance.
