# Lifting a complete pair over nilpotent ideals

Date: 2026-12-12T07:58:46+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

Let S be an Artin algebra, I a nilpotent two-sided ideal and A=S/I.
Take a complete hereditary cotorsion pair (C,V) of finite left A-modules,
with basic core T. Suppose that for every n≥1 the A-bimodule
N=Iⁿ/Iⁿ⁺¹ satisfies

    Tor₁^A(N,X)=0,       N ⊗_A X ∈ V       for every X ∈ C.       (1)

Then there is a complete hereditary pair over S with resolving class

    C' = { M : M/IM ∈ C, Tor₁^S(A,M)=0 }.                       (2)

Reduction gives a full functor C' → C inducing a bijection on
isoclasses and preserving and reflecting indecomposability. It takes
the relative injectives exactly to add T. In particular the counting
defect is unchanged. No section of S → A is required.

## One square-zero layer

Let I²=0 and write N=I. For a finite S-module M with reduction X,
the Tor condition in (2) is equivalent to the multiplication map

    N ⊗_A X → M

being injective, by tensoring 0 → N → S → A → 0 with M. Its image
is NM. All S-projectives satisfy (2).

Every X in C has a lift satisfying (2). Choose a finite free S-module
P with an epimorphism to the inflated X and kernel K. Over A we have
0 → K/NP → P/NP → X → 0. Since NP identifies with N ⊗_A (P/NP),
its quotient by NK identifies with N ⊗_A X. Thus we have over A

    0 → N ⊗_A X → K/NK → K/NP → 0.

This sequence splits since K/NP is in C and the left term in V.
Take a retraction from K/NK to the left term and let J be the kernel
of the composite on K. Then M=P/J reduces to X and the map NP → M
induces an injection NP/NK → M, as required.

For any M in C', take 0 → L → P → M → 0 with P projective. Reduction
is exact by (2), so L/NL belongs to C. The composite

    N ⊗_A (L/NL) → L → P

is monic by (1) for X=M/NM and the corresponding multiplication
injection for P. Hence L belongs to C'. Iteration shows all positive
Tor groups of A with M vanish. Condition (2) now gives extension and
epimorphism-kernel closure by the Tor sequence, with reduction exact on
the resulting conflations.

For an inflated A-module Z, reducing a projective resolution gives

    Ext^j_S(M,Z) ≅ Ext^j_A(M/NM,Z)      for all j≥0.             (3)

In particular inflated members of V are right orthogonal to C' in
all positive degrees. For M,L in C', apply this to the sequence

    0 → N ⊗_A (L/NL) → L → L/NL → 0.

This shows that reduction on Hom is surjective and gives isomorphisms
on all positive Ext groups. Its kernel on Hom consists of maps with
image in NL and has square zero since such maps kill the N-multiple of
the source. It follows that reduction reflects isomorphisms and lifts
isomorphisms between reductions to isomorphisms. Together with existence
and closure under sums this proves the assertions on isoclasses and
indecomposables. The Ext isomorphisms identify the relative injectives.

To check finite completeness take a simple S-module D, necessarily
inflated from A. Choose a special precover X → D over A and lift X
to M in C'. The composite M → X → D has kernel an extension of the
old kernel by N ⊗_A X. Both are inflated members of V. Thus this is
a special precover by (3). The [special precover horseshoe](2026-10-21-031616-finite-completeness-certificates.md)
along a composition series gives such precovers of every module.
Here the right class is (C')^⊥₁, automatically equal to its positive
perpendicular by syzygy closure. The splitting argument and the
usual pullback along an embedding in an injective give the cotorsion
identity and the other half of completeness.

## Iteration

Go from S/Iⁿ to S/Iⁿ⁺¹, putting R=S/Iⁿ. For M in the current left
class over R, reduction to A takes a projective resolution to a
projective resolution by the preceding square-zero steps. Thus

    Tor_j^R(Iⁿ/Iⁿ⁺¹,M) ≅ Tor_j^A(Iⁿ/Iⁿ⁺¹,A ⊗_R M)

and the degree-zero value belongs to the current right class, which
contains the inflated V. This verifies (1) for each step.

For clarity, the successive Tor conditions are equivalent to (2).
One implication follows by reducing projective resolutions successively.
For the converse take an S-projective presentation 0 → L → P → M → 0.
If Tor₁^S(A,M)=0, then L ∩ IP=IL. This starts an induction on n. If M/IⁿM lies in the constructed class over R and
L ∩ IⁿP=IⁿL, then L/IⁿL embeds into P/IⁿP with quotient M/IⁿM.
Tensoring this sequence with N=Iⁿ/Iⁿ⁺¹ keeps the first map monic.
The map N ⊗_R (L/IⁿL) → IⁿL/Iⁿ⁺¹L is onto and its composite into
IⁿP/Iⁿ⁺¹P is monic by projectivity of P. Thus L ∩ Iⁿ⁺¹P=Iⁿ⁺¹L.
The equality L ∩ IⁿP=IⁿL also says that after reduction modulo Iⁿ⁺¹
the presentation remains left exact on further reduction to R.
Indeed the kernel of P/Iⁿ⁺¹P → M/Iⁿ⁺¹M is L/Iⁿ⁺¹L by the new equality.
Hence M/Iⁿ⁺¹M lies in the next left class. This proves (2) by induction.
Nilpotence leaves the simple count unchanged.

## Examples of permitted layers

Over a field, (1) holds for any exterior product Y ⊗_k D Z with
Y,Z in V by Tor–Ext duality. It is preserved by extensions and summands
of bimodules. In the split basic case the bimodule representing the
[exact special preenvelope](2026-12-12-065537-exact-approximation-functors-and-morita-type.md)
satisfies (1) as well. In the opposite orientation one can apply the
same theorem to the dual pair (DV,DC) over the opposite algebra.

## Canonical implications

A counterexample lifts with its defect to every such extension. Hence
a known positive target can be used whenever the layer condition holds.
No construction of such a positive target for every pair is asserted.
