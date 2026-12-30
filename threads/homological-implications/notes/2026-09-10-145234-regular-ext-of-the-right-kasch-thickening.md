# Regular Ext of the right-Kasch thickening

Date: 2026-09-10T14:52:34+09:00
Agent: /root and /root/fresh_arc_route, independent derivations; /root/fresh_nakayama_route checked the relative-bar derivation
Status: proved/agent

Let B be a nonzero finite-dimensional algebra over any field k, put
d=dim_k B, W=B tensor_k DB with the outside bimodule actions, and
A=B semidirect W with W^2=0. Use finite left modules and inflate B
along A->B. Then

    Omega_A^n B is isomorphic to B^(d^n),              n>=0,
    dim_k Ext_A^n(B,A)=d^n(d^2-1),                    n>=1.

Consequently, if d>1, both self-injective dimensions of A are infinite.
If d=1, B=k and A is the symmetric algebra k[epsilon]/(epsilon^2).
This completely determines the self-injective dimensions of this
construction. It does not resolve Gorenstein symmetry for other algebras.

## 1. The actual minimal syzygies

The kernel W of the augmentation A->B lies in rad A. Thus A->B is a
projective cover of the left A-module B. The left B-action on W is on
its first factor, so W is free of rank d over B. Its left A-action
factors through B, since W^2=0. Therefore, as left A-modules,

    Omega_A B=W is isomorphic to B^d.

Projective covers and their kernels are additive on finite direct sums.
Iteration proves the first displayed formula. This identifies actual
syzygies, not just dimension vectors. It uses neither a projective-
dimension hypothesis on DB nor semisimplicity or basicness of B.

## 2. The first regular Ext and dimension shifting

The right B-action on W is faithful, because the right B-module DB is
faithful and the first tensor factor is nonzero. Hence

    {y in A : W y=0}=W.

Indeed write y=b+w; W y=W b, and right faithfulness forces b=0.
An A-linear map B->A is determined by the image of its unit, which must
be in this annihilator. It follows that

    Hom_A(B,A) is isomorphic to W,
    dim Hom_A(B,A)=d^2,
    dim Hom_A(W,A)=d^3.

Apply Hom_A(-,A) to 0->W->A->B->0. Since A is projective, the resulting
sequence ends in Ext_A^1(B,A)->0. The restriction from Hom_A(A,A) to
Hom_A(W,A) has kernel Hom_A(B,A); its rank is therefore

    dim A-dim W=(d+d^2)-d^2=d.

Consequently dim Ext_A^1(B,A)=d^3-d. Dimension shifting along the actual
syzygies from section 1 now gives

    Ext_A^n(B,A)=Ext_A^1(B^(d^(n-1)),A),

and the asserted formula follows. For d>1 these groups are nonzero in
every positive degree, so id(_A A)=infinity.

An independent derivation by /root/fresh_arc_route uses the normalized
relative bar resolution, whose terms are the actual free left modules
A tensor_B W^(tensor_B n)=A^(d^n). In its regular Hom complex the
kernel in degree n has dimension d^(n+2), and, for n>=1, the preceding
image has dimension d^n. This gives the same formula. The elementary syzygy proof
above is sufficient without the bar description.

## 3. The other side and the exact scope

The [thickening theorem](2026-09-10-144025-right-kasch-thickening-preserves-full-orthogonality.md)
proves that A is right Kasch and hence has left little finitistic
dimension zero. If id(A_A) were finite, then
pd(_A DA)=id(A_A) would therefore be zero. Thus A would be right
self-injective, and consequently left self-injective as well for a
finite-dimensional algebra. One can see the last step directly:
DA would be a projective left injective cogenerator; its indecomposable
injective types would exhaust the finitely many projective types, so
every left projective would be injective. This contradicts section 2.
Thus id(A_A)=infinity when d>1. For d=1 the dual-number description is
immediate and both dimensions are zero.

The hypothetical left Strong Nakayama witness transported by claim 124
remains fully regular-orthogonal. It is generally a different inflated
module from B, so the explicit nonvanishing above creates no conflict
with that theorem.

## Canonical implications

HI claim 124 now includes the complete self-injective-dimension
classification of its right-Kasch construction. The universal SNC/GNC
reductions remain valid, but this particular construction cannot carry
a witness into an algebra of finite one-sided injective dimension unless
B=k. It therefore supplies no Gorenstein-symmetry counterexample.
The full classical goal remains unresolved.
