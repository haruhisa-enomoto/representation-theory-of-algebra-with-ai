# The intermediate simple and the ordinary extension tests for every balanced partial row

Date: 2026-11-18T12:52:56+09:00
Agent: Codex /root
Status: proved/agent, without independent audit or owner check.

Keep the simple projective P=Γe₀, the full first-product image I=J e₀ and the Lie kernel L=N(k,0) from the [597-dimensional construction](2026-11-18-125222-coupling-the-balanced-row-by-a-nonsplit-extension-with-all-field-comparisons-exact.md). Allow any ordinary right row B of dimension vector ℓ(1,4,6,4,1), ℓ>0, such that B⊗_Γ^L L=0, and any nonzero h:B→e₀J. Use any extension 0→L→M'→I→0 for the first product. All its iterated field comparisons are isomorphisms. The intermediate simple has a shifted copy of itself in its second, third or fourth signed tensor, for every h, whether or not h splits onto its image. For a finite right regular side this simple must therefore be absent from certain field kernels in each of the six old regular cones. These give explicit ordinary Hom and Ext requirements on B.

## A return by the fourth tensor

Write Q for the signed tensor over the triangular base, i for old inflation and T for its intermediate simple. The hypotheses give Q(iL)=0 and B⊗J^j⊗L=0 at every j≥0. As before, QT=iM'[1] and Q(iM')=Q(iI).

Let Z=im h as a right submodule of e₀J. It cannot be supported solely at vertex four. Otherwise a quotient of B onto a copy of the right S₄ would split, since S₄=e₄Γ is right projective. Its tensor with L is e₄L≠0, contradicting B⊗L=0.

There is n between one and three for which the ordinary tensor Z⊗J^{⊗n}P is nonzero. Apply the [reflection](2026-11-18-103149-regular-dimensions-of-the-336-dimensional-algebra-and-its-corners.md), which identifies it with the fourth row of the ordinary J^n-tensor of a nonzero left submodule Y⊂J e₄. Its highest occupied vertex t is at least one by the preceding observation. For t<4, take n=4−t. The [right-projective presentation](../../openai-homological-counterexample-audit/notes/2026-10-19-111823-gamma336-elementary-proof-audit.md) raises the highest occupied row by one with nonzero ordinary tensor until row four is reached. For t=4, the left-projective presentation of J e₄ has all its relations at row zero. A subspace of dimension y₄ in the top therefore generates 5y₄ independent dimensions at row three. The Euler characteristic of e₄J⊗^L Y is 2(y₃−4y₄)>0, and that right row has pd at most one, so the ordinary tensor is nonzero already at n=1.

The surjection B→Z on ordinary tensors gives a nonzero B⊗^L J^n P at one of these depths. Take the earliest nonzero derived field complex B⊗J^n P. Its Euler characteristic is zero since (dim B)ᵀG⁻¹=ℓwᵀ, wᵀA=0 and n≥1. It has a nonzero component in a strictly positive homological shift. The target e₀J⊗^L J^n P is ordinary, since J^n P is ordinary and supported through vertex n≤3 and the relations of the right row e₀J are supported at four. Thus h tensored with J^n P vanishes on this shifted field summand.

All earlier intermediate rows on the orbit from iI are zero by the choice of n. At Q^{n+1}T the structural arrow factors through the map just tested. Because P is projective this zero part splits off as T in shift at least two, as in the [nonsplit-row calculation](2026-11-18-125222-coupling-the-balanced-row-by-a-nonsplit-extension-with-all-field-comparisons-exact.md). Hence T survives every tensor. The return bound is attained by that example.

## Necessary tests on the regular inputs

All Hom and Ext groups here are in ordinary right Γ-modules. At original vertex d set Z_d=D(e_dJ). The p component of the source of the old regular evaluation is B⊗Z_d. Its triangular arrow factors through (h⊗Z_d):B⊗Z_d→e₀J⊗Z_d. Any cohomological kernel of this map gives a split shift of the recurrent T in the tensor source. It maps to zero in the injective evaluation target D(e_dΛ). Thus finite right regular dimension requires, for every d and every i≥0,

    Extⁱ(e₀J,e_dJ) → Extⁱ(B,e_dJ) surjective.

At the intermediate vertex the same argument with Z=D B applies, except that the degree-zero scalar evaluation can absorb one dimension. Concretely scalar evaluation is dual to the identity of B. Finiteness here requires

    Extⁱ(e₀J,B) → Extⁱ(B,B) surjective for i≥1,
    End(B) = k id_B + {g h : g∈Hom(e₀J,B)}.

The first row e₀J has right pd one; hence Extⁱ(B,J)=Extⁱ(B,B)=0 for i≥2. It is generated at zero, whereas the right rows e_dJ have zero space at zero for d=2,3,4. Thus Hom(B,e_dJ)=0 for these three d. Their Euler characteristics against B vanish since (dim B)ᵀG⁻¹J_cᵀ=0, so Ext¹(B,e_dJ)=0 as well. In particular RHom(B,e_dJ)=0 for all three rows.

Finally χ(B,B)=0 by the balanced vector. Therefore dim Ext¹(B,B)=dim End(B) under these requirements. The row e₀J has a projective presentation with two generators at zero and two relations at four, so χ(e₀J,B)=2b₀−2b₄=0. Surjectivity on first extensions now implies

    dim Hom(e₀J,B) = dim Ext¹(e₀J,B) ≥ dim End(B) ≥ 1.

These are necessary conditions for the prescribed finite side. The argument does not give sufficiency.

## Canonical implications

The return of the intermediate simple cannot be postponed beyond the fourth tensor while retaining this balanced partial row and the killed Lie kernel, even with arbitrary nonsplit row maps. For a candidate in this class, the unresolved task is to absorb all recurrent components in the regular evaluations. The ordinary Ext-surjections above, the three derived orthogonalities and a nonzero map back from e₀J to B are necessary for that to occur.
