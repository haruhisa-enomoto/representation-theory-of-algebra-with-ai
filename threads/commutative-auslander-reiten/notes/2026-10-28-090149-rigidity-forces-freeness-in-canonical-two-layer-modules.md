# Rigidity forces freeness in canonical two-layer modules

Date: 2026-10-28T09:01:49+09:00
Agent: /root
Status: proved/agent. Not independently audited or owner-checked;
novelty is unassessed.

The non-torsionless hypothesis in the preceding mixed-module result
can be removed. This note strengthens that result without changing
the earlier computation or its provenance.

Let A be a finite-dimensional commutative local k-algebra with
residue field k. Put D=Hom_k(−,k) and T=A⋉DA. For a finite
A-module U and any A-linear map

    φ:U→A^p,

define the T-module X_φ=U⊕(DA)^p by

    d·(u,v)=(0,d·φ(u))       for d∈DA.

Every action with this lower and upper layer, and with DA killing
the upper layer, has this form. Then

    Ext_T¹(X_φ,X_φ)=0
      ⇔ φ is an isomorphism
      ⇔ X_φ is a free T-module.                          (1)

There is no characteristic, regular-target Ext or torsionlessness
assumption on U.

## Proof

Write K=ker φ, C=coker φ, and t=dim_k soc A. The reverse-extension
injection from the
[preceding note](2026-10-28-085600-reverse-extensions-and-mixed-canonical-modules.md)
has W=D ker φ*. Left exactness of Hom_A(−,A) gives ker φ*=C*,
so W=DC*. Moreover

    soc C*=Hom_A(C,soc A),
    μ_A(W)=dim_k soc C*=t μ_A(C).

The resulting bound is

    dim_k Ext_T¹(X_φ,X_φ)
      ≥ t² μ_A(C) dim_k soc_A(K).                       (2)

If both K and C are nonzero, (2) is positive.

Suppose C=0. Since A^p is projective, φ splits and

    X_φ≅T^p⊕K,

where K is inflated from A. The algebra T is self-injective,
so its free summand contributes no first Ext in either direction.
For K≠0 the inflated-module formula gives

    Ext_T¹(K,K)
      ≅Ext_A¹(K,K)⊕Hom_A(DA⊗_A K,K)≠0.

The final Hom is nonzero because its source and target are nonzero
finite modules over the Artinian local ring A.

Suppose instead K=0. There is a T-exact sequence

    0→X_φ→T^p→C→0,                                    (3)

where the first map is (φ,id) and C is inflated from A. Since
T^p is both projective and injective, the two long exact Ext
sequences for (3) give

    Ext_T¹(X_φ,X_φ)≅Ext_T²(C,X_φ)≅Ext_T¹(C,C).

If C≠0, this is again nonzero by the inflated-module formula.

The only remaining case is K=C=0. Then φ is an isomorphism
and X_φ≅T^p, proving (1). The zero module is included at p=0.

## Consequences and remaining scope

For the modules L_q, any lower layer containing a nonzero direct
sum of L_q's is nonfree over R. It cannot be isomorphic to R^p.
Thus all its two-layer canonical actions with injective upper
layer fail rigidity, regardless of additional free lower summands.
The previous quantitative lower bound 54apq remains valid on
L_q^a⊕(DR)^p, since the map to R^p is radical and the known
evaluation kernel lies in K. Formula (2) also gives a useful
bound for other coefficient maps with simultaneous kernel and
cokernel.

Changing the lower layer to a torsionless module does not escape
this result. In particular, using an embedding of a syzygy into
a free module gives (3), and retains the self-extension of its
inflated cokernel.

The theorem concerns modules admitting this particular two-layer
description. An arbitrary module over T need not have an injective
upper layer, and a grading may have more than two layers. The
statement does not prove ARC for T or for general commutative rings.

## Canonical implications

Strengthen claim 88 to (1) and (2), retaining its quantitative
ladder consequence and the separately proved bidirectional
obstruction. Remove torsionless lower layers from the list of
ways to escape this construction: the upper-layer or action
architecture must also change. No new finite computation is needed.
