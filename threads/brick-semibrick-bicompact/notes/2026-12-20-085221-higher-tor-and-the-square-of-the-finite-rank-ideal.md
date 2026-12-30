# Higher Tor and the square of the finite-rank ideal

Date: 2026-12-20T08:52:21+09:00
Agent: OpenAI Codex, simple target discovery subagent
Status: proved/agent, pending owner check
Provenance: New argument in the December 19 Démonet campaign.
Uses “Tilting, finite rank maps and a second embedding of interval
modules”, “Two equivalences with flat modules and nonvanishing of
all mixed products” and Claim 93. No independent audit.

Assume escape. Take the countable tilting module W and its dual
V=Ext¹_B(W,B) as in those notes. In Γ=End_B W let Ξ be the
finite-rank ideal, Δ=Γ/Ξ and J its pointwise closure. Write

    W′=W/tW=R⊗_B W,       V′=V/VΞ=V⊗_B R.

For each i≥2 let

    Tᵢ = V′ ⊗_R Torᵢ^B(R,R) ⊗_R W′,

a Γ-bimodule with left action on W′ and right action on V′.

## Statement

There is an exact sequence of Γ-bimodules

    0 → T₃ → Ξ⊗_Γ Ξ → Ξ → T₂ → 0,

with middle map multiplication. Also

    Torⱼ^Γ(Ξ,Ξ) ≅ T_{j+3}                  (j≥1),
    ΞJ = Ξ,    JΞ = Ξ²,    Ξ³ = Ξ².

In particular the finite-rank ideal itself is idempotent if and
only if Tor₂^B(R,R)=0. The ring epimorphism B→R is homological
if and only if Γ→Δ is homological, meaning all higher positive
Tor of the respective target with itself vanish.

## Calculation

The two earlier notes give V∈𝒟′ on the opposite side, W∈𝒟, and

    Tor₁^B(V,W) ≅ Ξ,       V⊗ᴸ_Γ Δ ≅ V′,       Δ⊗ᴸ_Γ W ≅ W′.

Use ordinary composition in the first isomorphism. Since W′ is
an R-module, its finite submodules are in f. Thus Tor₁^B(V,W′)=0
by the opposite 𝒟-test and taking the union. Also V⊗_B tW=0,
because V is the indicated Ext-module and tW is the union of
finite members of t. Since pd V≤1 the inclusion tW⊂W gives an
isomorphism

    Tor₁^B(V,tW) ≅ Tor₁^B(V,W).

The two derived reductions along Γ→Δ imply
Ξ⊗ᴸ_Γ W≅tW and V⊗ᴸ_Γ Ξ≅VΞ, with their maps to W and V the
ordinary inclusions. Put E=V⊗ᴸ_B W with the left Γ-action on W
and right action on V. The preceding vanishing gives

    Ξ⊗ᴸ_Γ E ≅ V⊗ᴸ_B tW ≅ Ξ[1].

The map to E induced by Ξ→Γ is the isomorphism on degree −1
just computed. The associativities here and below also follow
by taking bimodule resolutions over the field, free on the
tensoring sides.

Now consider the map

    Ξ⊗ᴸ_Γ E ⊗ᴸ_Γ Ξ → Ξ⊗ᴸ_Γ E.

By cancelling the first two factors it is the map
(Ξ⊗ᴸ_Γ Ξ)[1]→Ξ[1] from multiplication. By moving the factors
beside W and V it is the inclusion-induced map

    VΞ ⊗ᴸ_B tW → V ⊗ᴸ_B tW.

Its cone is V′⊗ᴸ_B tW. For i≥1 we have

    Torᵢ^B(V′,tW) ≅ Tor_{i+1}^B(V′,W′) ≅ T_{i+1}.

Indeed Tor₁^B(V′,W)=0 by the 𝒟-test on W, using finite right
submodules of V′ in D t. All higher Tor against W vanish by
pd W≤1. For the second identification use the flatness of V′
and projectivity of W′ over R. The degree zero tensor of VΞ
with tW vanishes since VΞ belongs to lim→ D f and tW to lim→ t.
Thus the long exact sequence gives precisely the displayed
sequence and all higher Tor identifications.

Since V′J=V′ by the first earlier note and JW′=0, the bimodule
Ξ/Ξ²≅T₂ satisfies (Ξ/Ξ²)J=Ξ/Ξ² and J(Ξ/Ξ²)=0. These give
ΞJ=Ξ and JΞ=Ξ², whence Ξ²=ΞJΞ=Ξ³. Finally V′ is faithfully flat
and W′ contains a free R-summand. Thus Tᵢ detects the vanishing
of Torᵢ^B(R,R). For Γ→Δ use the two long exact sequences from
0→Ξ→Γ→Δ→0, giving Tor₁^Γ(Δ,Δ)=Ξ/Ξ², Tor₂^Γ(Δ,Δ) equal to the
kernel of multiplication and Torⱼ^Γ(Δ,Δ)≅Tor_{j−2}^Γ(Ξ,Ξ)
for j≥3. For B→R use Tor₁^B(R,R)=0 from Claim 93.
