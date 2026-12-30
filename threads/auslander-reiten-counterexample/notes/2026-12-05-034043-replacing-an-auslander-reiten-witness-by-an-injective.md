# Replacing an Auslander–Reiten witness by an injective module

Date: 2026-12-05T03:40:43+09:00
Agent: OpenAI Codex, injective discovery assignment.
Status: proved/agent, without independent or owner check.

Modules are finite-dimensional left modules. Write D for k-linear duality.

Let B be a finite-dimensional k-algebra and let X be a nonzero B-module
with Extⁱ_B(X,X)=0 for i>0. Set E=End_B(X), with multiplication given by
composition, C=Eᵒᵖ, and M=DX. Make M a C–B-bimodule by

    (fᵒᵖ · φ · b)(x) = φ(f(bx)).

Form the finite-dimensional algebra A = [[B,0],[M,C]] and let e and h
denote its B and C diagonal idempotents. The injective left module I=D(hA)
satisfies

    RHom_A(I,A) ≅ RHom_B(X,B)    as complexes of k-vector spaces,
    I projective over A  ⇔  X projective over B.

Also End_A(I) ≅ End_B(X). In particular X can be chosen indecomposable
and I is then indecomposable. Writing b=dim B, m=dim X and s=dim E,
the construction has dim A=b+m+s and dim I=m+s. It works over the
original field without any splitting hypothesis. Thus failure of ARC over
one fixed field is equivalent to failure with an indecomposable injective
witness over that field.

**Proof.** A left A-module has two vertex components (Z,W) and a
C-linear structural map M⊗_B Z→W. The components of I are eI=D(hAe)=X
and hI=D(hAh)=DC. Its structural map is

    ε : M⊗_B X → DC,       ε(φ⊗x)(fᵒᵖ)=φ(fx).

This formula follows from right multiplication of hA by elements of hAe
before applying D. It is B-balanced and C-linear. The k-dual of ε is the
identity on the underlying vector space of E, using
D(M⊗_B X) ≅ Hom_B(X,DM)=E and DDC=C. Hence ε is bijective.

The projection e(−) is exact and left derived induction is its left
adjoint i_!(−)=Ae⊗ᴸ_B(−). The natural map i_!X→I from the identity
on eI is the identity on the B component and derived evaluation on the
C component. The complex on this second component is M⊗ᴸ_B X. Its
negative cohomology vanishes since D Tor^B_i(M,X) ≅ Extⁱ_B(X,DM)
= Extⁱ_B(X,X)=0 for i>0. Its degree-zero map to DC is the isomorphism
ε. Thus i_!X ≅ I in D(A). Derived adjunction identifies RHom_A(I,A)
with RHom_B(X,eA), where eA as a left B-module is B. The same
adjunction, with I as target and eI=X, gives the endomorphism assertion.

Restriction takes A-projectives to B-projectives because eA=B on the
left. This proves that I projective forces X projective. Conversely if X
is projective then Ae⊗_B X is a summand of finitely many copies of the
A-projective Ae and is I. Injectivity of I follows directly from hA
being a projective right A-module. If X is an ARC witness, I inherits its
positive regular Ext vanishing and is nonprojective. Any indecomposable
nonprojective summand of an ARC witness inherits both vanishing conditions.

**The scalar terminal vertex.** For arbitrary M_B and C=k, the terminal
injective I=(X,k,ε) has X=DM and ε is evaluation in k. Assume M≠0.
The triangle i_!X→I→Ah⊗_k Cone(M⊗ᴸ_B X→k) and eAh=0 give

    Ext¹_A(I,Ah) ≅ End_B(X)/(k·id_X),
    Extⁿ_A(I,Ah) ≅ Ext_Bⁿ⁻¹(X,X)       for n≥2.

Indeed derived Hom from the last term to Ah is the k-dual of the cone.
Its degree-one group is D ker ε, canonically End_B(X)/(k·id_X), and
in higher degrees its cohomology is D Torⁿ⁻¹_B(M,X). Vanishing against
the terminal projective thus forces X to be split exceptional. In that
case i_!X→I is an isomorphism and all regular Ext over A and B agree as
above. This applies to categories formed by adjoining a new terminal
object, whose M is the constant right module of the old category.
