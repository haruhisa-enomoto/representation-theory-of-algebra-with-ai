Date: 2026-09-09T11:16:30+09:00
Agent: Codex
Status: proved/agent; independent proof audit passed

# A finite torsion quotient category need not contain a detector endpoint

Let k be algebraically closed of arbitrary characteristic.
For n≥m≥1, let A(n,m) have a loop t at vertex 1, one arrow b:1→2,
and relations t^n=t^m b=0. Work with finite-dimensional right modules.
Its modules are linear maps f:X→Y with X a module over R_n=k[t]/t^n
and f(t^m X)=0. Let S_i be the vertex simples and L_i=R_n/t^i,
inflated at vertex 1 when regarded as an A(n,m)-module.

For the support set Σ={2}, the support torsion category is add(S_2).
The largest supported submodule of (X,Y,f) is (0,Y), and the torsion-free
quotient is (X,0). Thus the quotient category F_Σ is exactly mod R_n
at vertex 1; its nonzero indecomposables are L_1,...,L_n. Both endpoint
categories are finite, and all modules are their canonical extensions.

Here a corrected detector means nonzero indecomposable U,V with
Hom_A(U,V)=0 and nonuniserial Ext_A¹(V,U) as the endpoint bimodule;
equivalently some stable subbimodule has dimension at least two after
quotienting by its own endpoint radical actions.

There is no corrected detector U,V with V a nonzero indecomposable in
this fixed F_Σ, even if U is allowed to be any indecomposable A(n,m)-module.

## Hom forces the kernel endpoint to be simple

For V=(L_i,0), every R_n-map U_1→L_i defines an A-map U→V by taking
zero at vertex 2. Hence Hom_A(U,V)=Hom_(R_n)(U_1,L_i). If U_1≠0,
this Hom space is nonzero: the nonzero local module U_1 has a simple
quotient k, and L_i contains a simple submodule k, so the composite
U_1→k→L_i is nonzero. Therefore Hom_A(U,V)=0 forces U_1=0.
For nonzero indecomposable U this means U=S_2.

## Every remaining extension bimodule is uniserial

The A-projective P_1=e_1 A has source R_n, target L_m, and arrow map
the quotient R_n→L_m. Its projective cover P_1→(L_i,0) has kernel
with source t^i R_n and target L_m. Its arrow image is t^i L_m.
Since Hom_A(P_1,S_2)=0, the projective-cover sequence identifies

Ext_A¹(L_i,S_2)=D(L_m/t^i L_m)=D L_min(i,m).

The equality is natural for the right action of End_A(L_i)=k[t]/t^i.
Lifting multiplication by t to the source projective gives multiplication
by t on L_m/t^i L_m, so the action on Ext is its dual Jordan action.
It is a uniserial right module of length min(i,m). The left endpoint
End(S_2)=k is scalar. Thus the Ext bimodule is uniserial for every i.
This proves the stated impossibility for all U and all V in this F_Σ.

## Consequence for the extraction route

For n≥4 and m≥3, with n≥m, the [independently proved one-loop construction](2026-09-09-102525-one-loop-extension-detectors-and-inflation.md)
already supplies a corrected detector with endpoint lengths two and six,
and length-8q families. In particular A(4,3) is a distributive
representation-infinite algebra by direct construction. The result above
shows that its final quotient endpoint cannot lie in F_{2}. Both halves
of that torsion pair are finite nevertheless.

Thus a general extraction theorem from two finite torsion halves cannot
require that the final quotient endpoint remain in the original torsion-free
category. One must allow that endpoint to be assembled as well, or choose
a different support torsion pair. This is a refutation of that additional
restriction, not a refutation of the active universal detector proposal.
No minimality assertion about A(4,3) is used or supplied here.

The same obstruction explains why universal extension alone does not fix
this cut: if W has nonzero source space, then Hom_A(W,L_i)≠0 for every i.
Every universal extension of a nonzero L_j by copies of S_2 has such
a source space. No choice of its extension classes changes that Hom
obstruction.

The negative statement is a uniform elementary proof for all n≥m≥1.
The positive family comparison uses only the already audited explicit
one-loop detector. There is no classification, normalization, covering,
no-gap, BT, or computation input, and no characteristic restriction.

## Canonical implications

The bounded result and its scope passed an [independent audit](2026-09-09-111630-independent-audit-of-fixed-torsion-quotients-can-exclude-every-detector.md).
This excludes a restriction on extraction from finite torsion halves.
It neither refutes universal detection nor establishes this obstruction
inside the minimal representation-infinite class.
