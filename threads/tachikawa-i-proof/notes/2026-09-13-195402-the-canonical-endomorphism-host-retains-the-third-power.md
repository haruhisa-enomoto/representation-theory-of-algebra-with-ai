# The canonical endomorphism host retains the third-power obstruction

Date: 2026-09-13T19:54:02+09:00
Agent: /root
Status: proved/agent specialization and relative-category obstruction;
the general endomorphism comparison is proved/literature

Let A be finite-dimensional over any field k. Put W=DA, M=A direct_sum W,
and Gamma=End_A(M)^op, using ordinary composition in End_A(M) and finite
left modules. Assume Ext_A^{>0}(W,A)=0. Then M is self-orthogonal.
This note checks whether passing to this canonical generator-cogenerator
or its perpendicular category eliminates the unresolved trace quotient.

## 1. The regular Ext groups of the host

Chen--Xi, *Virtually Gorenstein algebras of infinite dominant dimension*,
[arXiv:2509.04990v1](https://arxiv.org/abs/2509.04990v1), contains the
general comparison in the lemma labelled `WG` and its proof. Exact local
source: references/items/arxiv/2509.04990v1/source/VGADM-arxiv.tex,
lines 431-451. The version was checked against the current arXiv record.
With the composition convention above, its conclusion for a
self-orthogonal generator-cogenerator M is

    domdim Gamma=infinity,
    Ext_Gamma^i(D Gamma,Gamma)=Ext_A^i(nu_A M,M),       (1)

where nu_A M=DA tensor_A M and i>=0. Only vector-space identifications
are used here. This is an existing comparison, not a newly found
implication.

The side normalization can also be checked directly. Hom_A(M,-) turns
an injective resolution of M into a projective-injective resolution of
the left regular Gamma-module. The generator condition makes M a
projective right Gamma-module, and

    M tensor_Gamma D Gamma
      =D Hom_(Gamma^op)(M,Gamma)
      =D Hom_A(M,A)=nu_A M.

Applying tensor-Hom adjunction to that resolution gives (1). Thus no
unproved finite projective dimension of the left A-module M is used.

In our canonical case put N=W tensor_A W. Then nu_A M=W direct_sum N.
For i>0, all summands of Ext_A^i(W direct_sum N,A direct_sum W) except
Ext_A^i(N,A) vanish: targets W are injective, and Ext_A^i(W,A)=0 is the
hypothesis. Hence

    Ext_Gamma^i(D Gamma,Gamma)=Ext_A^i(N,A), i>0.      (2)

By [homological-implications:118](../../homological-implications/notes/2026-09-10-111054-derived-dual-powers-and-the-extremal-homology-defect.md),
the hypothesis makes W tensor_A^L W=N, and

    D(W tensor_A^L W tensor_A^L W)=RHom_A(N,A).

Combining with (2) gives the exact equivalence

    Ext_Gamma^{>0}(D Gamma,Gamma)=0
      iff W tensor_A^L W tensor_A^L W is concentrated in degree zero.

Thus passing to Gamma supplies infinite dominant dimension, but does
not supply its Tachikawa-I vanishing. That additional vanishing is
exactly the previously unresolved third-power condition. It is not
obtained merely by adjoining DA to A.

## 2. Relative projectivity does not remove the ordinary obstruction

Consider the full subcategory of finite A-modules

    E={X : Ext_A^{>0}(M,X)=0=Ext_A^{>0}(X,M)}.

It contains add(M) and is extension-closed. Monic left and epic right
add(M)-approximations exist, since M is a finite generator-cogenerator.
The approximation property and self-orthogonality of M show that their
cokernels and kernels stay in E. These give E its usual Frobenius
exact structure, with relative projective-injectives add(M).

That is not ordinary projectivity or injectivity over A. In fact, if A
is not self-injective, the same two trace quotients explicitly obstruct
ordinary closure of E.

First, let 0->A->I^0->C_1->0 start the ordinary minimal injective
resolution. Claim 2 gives

    Ext_A^1(C_1,A)=A/tr_A(DA)!=0.

Here A,I^0 belong to add(M), but C_1 does not belong to E. Thus E is
not closed under ordinary cokernels of monomorphisms between its
objects.

Second, let 0->Omega W->P_0->W->0 be the ordinary projective cover
sequence. The full hypothesis gives Ext_A^1(W,P_0)=0. Applying
Hom_A(W,-) therefore gives

    Ext_A^1(W,Omega W)=End_A(W)/[projectives]!=0.

The quotient is nonzero because its identity vanishes precisely when
W is projective. The image of Hom(W,P_0) consists of all projective
factorizations: a map from any projective module to W lifts to P_0.
Here P_0,W belong to add(M), but Omega W does not belong to E.
Thus E is not closed under ordinary kernels of epimorphisms either.

Both failures are conditional on a hypothetical non-self-injective A
satisfying the full hypothesis. They are not constructed counterexamples.
Using relative approximations avoids those failures by making A and W
relative projective-injectives from the outset. It does not prove their
ordinary injectivity or projectivity, and it does not retain the
ordinary cosyzygy sequence inside E.

## 3. The remaining finiteness condition is not supplied

The possible shortcut from closure under filtered colimits to virtual
Gorensteinness was checked against Beligiannis, *On Algebras of Finite
Cohen-Macaulay Type*, arXiv:1305.2311v1. Local source:
references/items/arxiv/1305.2311v1/source/arxiv-source.tex.
Lines 1420-1428 state definability of the category of all
Gorenstein-projective modules for Artin algebras. Lines 1519-1524
give the stronger virtual-Gorenstein criterion: every such module
must be a filtered colimit of finitely generated Gorenstein-projective
modules. Closure under those colimits is not the equality required
by this criterion.

No finite-approximation theorem for the canonical host Gamma was
established here. Likewise, the hypotheses of Chen--Xi's theorem at
source lines 209-212 include both virtual Gorensteinness of the
endomorphism algebra and orthogonality of nu_A M to M. In this case
the latter is exactly (2), so that theorem does not remove the
third-power gap. This is a scope check, not a claim that those
additional hypotheses are impossible or that the full theorem was
needed as a proof ingredient here.

## Outcome

This route returns to the existing third-power obstruction and to an
unproved finite-approximation property. It provides no new general
vanishing theorem. The ordinary syzygy and cosyzygy tests identify why
relative projectivity cannot supply the missing embedding. The
universal Tachikawa-I proof goal remains open.

No new claim-catalog entry is added for this specialization of the
literature comparison and the existing trace and third-power claims.
There were no algebra-engine runs or new data files.
