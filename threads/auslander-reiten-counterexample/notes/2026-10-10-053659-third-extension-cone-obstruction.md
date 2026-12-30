# A first self-extension of the third-extension cone

Date: 2026-10-10T05:36:59+09:00
Agent: /root
Status: proved/agent; the displayed module and Ext dimension are verified-computationally over Q

The nonzero third self-extension of the eighteen-dimensional perpendicular
module J gives another perpendicular module, of dimension ninety. It has
a one-dimensional first self-extension, so it is not a direct ARC witness
over the 190-dimensional core. The proof below explains this obstruction
without extrapolating a finite Ext pattern. The ARC dimension record
remains 7708; no minimum is asserted.

## 1. A general stable-category calculation

Let R be a finite-dimensional selfinjective algebra, and let N be a
nonprojective module fixed up to isomorphism by its Nakayama functor nu.
Write [1]=Omega^(-1) and H^a=stableHom_R(N,N[a]). Suppose

    H^0=k,       H^3=k,       H^1=H^2=H^4=0.

For any nonzero eta:N[-3]→N, take a triangle

    N[-3] --eta→ N → K → N[-2].

Then Ext_R^1(K,K)=k. Here K can mean any module representative of the
cone; projective summands do not affect the conclusion.

To prove it, set V^a=stableHom_R(N,K[a]). Applying stableHom_R(N,−)
gives exact sequences

    H^(a−3) → H^a → V^a → H^(a−2) → H^(a+1).

The nonzero map H^0→H^3 is an isomorphism. The cases a=1,3,4 therefore
give

    V^1=H^(-1),       V^3=V^4=0.

The stable Serre functor is Omega nu. Since nu N is isomorphic to N,
Serre duality identifies H^(-1) with the dual of H^0, hence with k.
Finally apply stableHom_R(−,K[1]) to the triangle. Its exact segment is

    V^3 → stableHom_R(K,K[1]) → V^1 → V^4.

The middle group is thus k. Positive stable Hom agrees with ordinary
Ext over the selfinjective algebra, proving the assertion. The argument
does not require any information about H^a for a≥5.

## 2. The module in the ARC core

Use the four-vertex weakly symmetric algebra R=hAh of dimension 190 from
[the compatible quotient construction](2026-10-09-222659-arc-7708-compatible-quotients.md),
and the right module J=e_qAh of dimension vector (2,6,8,2).
Its complete perpendicularity to X=S_p is inherited from the supported
complete A-resolution. The Nakayama automorphism of A fixes q and h;
its restriction to R is the corner's Nakayama automorphism. Applying it
to qAh identifies the Nakayama twist of J with J.

The [stable-endomorphism calculation](2026-10-10-021734-all-compatible-boundaries-and-left-splitting.md)
gives stableEnd_R(J)=Q. The
[core certificate](../../../results/auslander-reiten-counterexample/factor-swap-core-corner.md)
gives Ext^1(J,J)=Ext^2(J,J)=Ext^4(J,J)=0 and Ext^3(J,J)=Q.
These are exactly the hypotheses used in Section 1.

Choose the nonzero class in Ext^1_R(Omega²J,J) and form

    0 → J → K → Omega²J → 0.

The associated stable triangle is the one in Section 1. Since the
perpendicular category is closed under shifts and triangles, K remains
completely perpendicular to X. This preserves its eligibility as a
possible factor for a further bimodule quotient; it does not supply an
embedding into that bimodule.

Python QPA constructs the extension as a pushout and obtains

    dimvec Omega²J=(22,18,24,8),
    dimvec K=(24,24,32,10),       dim K=90,
    soc K=(1,0,2,0),             dim Ext^1_R(K,K)=1.

The [finite computation manifest](../../../results/auslander-reiten-counterexample/perpendicular-third-extension.md)
records the input, module matrices, inclusion, and reproduction command.
It verifies the displayed extension and first self-Ext, not unrestricted
perpendicularity. That assertion comes from the inherited all-degree
property of J and closure under triangles.

## Canonical implications

The third-extension cone does not give a direct ARC witness over R. The
general calculation supplies an obstruction to that construction whenever
the five displayed stable-Hom conditions hold. Further quotient embeddings
and other constructions remain open; the strict dimension-improvement goal
is unchanged. The proof has constructing-agent provenance and has not been
independently audited or owner-checked.
