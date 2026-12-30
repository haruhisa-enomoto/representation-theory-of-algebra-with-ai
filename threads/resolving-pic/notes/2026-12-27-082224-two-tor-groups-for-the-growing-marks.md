# The third truncation class and a two-Tor test

Date: 2026-12-27T08:22:24+09:00
Agent: Codex /root/fresh
Status: proved/agent. No independent audit or owner check.

The truncation triangle used here comes from the lead agent
/root. The chain lifting calculation is by /root/fresh.

Use either algebra A in the [growing construction](2026-12-26-185644-growing-crossed-marks.md),
finite left modules, X=X₁⊕X₂ and T_i=Tor_i^A(B,Y).

**Theorem.** The following conditions are equivalent.

1. Ext_A^n(Y,X)=0 for all sufficiently large n.
2. T₁,T₂ are in add X.
3. Ext_A^n(Y,X)=0 for n>5.

In particular the class is thick and both marks have relative
injective dimension at most five in it. The result does not
assert that the class is contravariantly finite.

The first condition implies the second by dimension shifting,
[positive Tor rigidity](2026-12-26-185644-tor-rigidity-for-the-growing-marks.md) and the reflection of sums
of marks under Φ in the [scalar test](2026-12-26-185644-exclusion-for-the-scalar-growing-algebra.md). The reflection
uses only the pencil rule, so also holds in the enlarged case.
We prove the converse with the stated bound.

## The truncation identity

Take a projective resolution P of Y in nonnegative homological
degrees with differential ∂. Put C=B⊗_A P. For projectives L
write Lᵉ=Ae⊗_{eAe} eL and μ:Lᵉ→L for multiplication. This
notation also applies to complexes and maps. The crossed product
gives exact sequences on each projective column

    0 → Φ(B⊗_A L) → Lᵉ → L → B⊗_A L → 0,                        (1)

where Φ=U⊗_B− is exact. The connecting map on homology for (1)
applied to P is

    θ_n:T_n → Φ T_{n−2}.

It is an isomorphism for n≥3 since P and Pᵉ have homology only
in degree zero. In chains, a cycle in C is lifted to P, the
differential is lifted along μ to Pᵉ, and the next differential
belongs to Φ C. Use this sign convention throughout.

Assume T₁,T₂ are sums of marks. Then so are all T_n for n≥1.
The vanishing Ext²_B(T_i,T_j)=0 for i,j≥1 implies that the
neighboring truncation classes among them vanish. Denote by

    ξ_n ∈ Ext³_B(T_n,T_{n+2})    (n≥1)

the remaining class of three successive homology terms of C,
as in the positive Tor calculation. We claim

    (θ_{n+2})_* ξ_n = θ_n^*(Φ ξ_{n−2}) ± η_{T_n}   for n≥3.        (2)

The sign of the final term depends on the choice of Hochschild
boundary. Here η is the third class defining the crossed extension.
It is important to keep this correction term over B. Inflation
to A alone loses it.

## Projective lifts and the third class of the algebra

Use a B-projective resolution R of T_n of length at most three,
with maps d_i:R_i→R_{i−1} for 1≤i≤3. Lift its terms to sums
R̂_i of old A-projectives and its maps to D_i:R̂_i→R̂_{i−1}.
Choose H_i:R̂_i→R̂_{i−2}ᵉ for i=2,3 with μH_i=D_{i−1}D_i.
Then the image of

    D₁ᵉ H₃ − H₂ D₃

lies in Φ R₀. After composing with Φ R₀→Φ T_n it represents
±η_{T_n} in Ext³_B(T_n,Φ T_n) for the following choices.

Choose a linear section of the old diagonal onto B respecting
the vertex idempotents. Lift each matrix entry with this section.
Lift its multiplicative error to a two-cochain h:B⊗B→V⊗_{eAe} W
with the same idempotent convention. Here V,W denote the two
off-diagonal blocks. For H_i take the sum of h on the successive
entries for d_i followed by d_{i−1}, using path products in that
order for these matrices of left module maps. This works since
d_{i−1}d_i=0. The last displayed difference is the sum over triples
a,b,c of entries of

    h(a,b)c − a h(b,c).

The extra terms h(ab,c) and h(a,bc) of the Hochschild differential
sum to zero since consecutive differentials compose to zero.
This gives the signed third cocycle of the crossed extension.
Its sum followed by the augmentation is its evaluation on T_n.
Indeed the comparison from R to the ordinary bar resolution
relative to the vertex idempotents sends each projective generator
to the sum of the tensors of its successive entries followed by
the augmented final generator, with initial factor the starting
idempotent. All inner products sum to zero, as does the last
action by the augmentation relation, which proves the chain
map identity.

## Lifting the homology comparison

Represent the identity on T_n by partial comparison maps
f_i:R_i→C_{n+i} for i=0,1,2, with

    ∂ f₀=0,        ∂ f_i=f_{i−1}d_i.

The obstruction to taking f₂ is the adjacent Ext² class, hence
zero after adjusting f₁. The cycle f₂d₃ followed by passage to
homology represents ξ_n. This rule for the three-term class is
the usual connecting calculation for the truncation triangle:
lift the map into the first homology through its cycles, and lift
the consecutive differentials through the boundaries. The
intermediate obstruction is the component in the neighboring
homology. The ambiguity in the final class from the intermediate
choices vanishes since both neighboring truncation triangles split.
Equivalently, the map from the top homology to the shift of the
lower two-term part lifts uniquely in the derived category to the
shift of the bottom homology.

Choose lifts F_i:R̂_i→P_{n+i} of f_i for i=0,1,2 and choose
A_i:R̂_i→P_{n+i−1}ᵉ satisfying

    μ A_i = ∂ F_i − F_{i−1}D_i,

using zero terms for negative indices. These lifts exist by (1)
and projectivity. For i=0,1,2 set

    E_i = ∂ᵉ A_i + A_{i−1} D_i + F_{i−2}ᵉ H_i,

omitting inapplicable terms. Applying μ gives zero, so E_i is a
B-map R_i→Φ C_{n+i−2}. They satisfy

    ∂ E₀=0,      ∂ E_i = E_{i−1}d_i.

For the last equation at i=2 use (∂F₀)ᵉ=0 and A₀D₁D₂=0.
Indeed ∂F₀=μA₀ factors through the auxiliary projectives, and
e applied to any map from an old projective into an auxiliary
one vanishes by the zero reverse product. The same reverse
product kills the composite from an auxiliary projective through
an old one back into auxiliary projectives. In particular it
kills A₀μH₂. We have also (∂F₁)ᵉ=F₀ᵉD₁ᵉ and A₁D₂D₃=0.

The map E₀ represents θ_n on the augmentation. Consequently
E₂d₃ represents θ_n^*(Φ ξ_{n−2}) by the comparison rule just
used, now in Φ C. Exactness of Φ takes the split truncation
windows to the corresponding windows of Φ C.

On the other hand F₂D₃ lifts f₂d₃ and

    ∂ F₂D₃ = μ(A₂D₃ + F₁ᵉ H₃).

Applying the connecting map to this cycle therefore gives the
class represented by

    ∂ᵉ(A₂D₃ + F₁ᵉ H₃)
      = E₂D₃ + F₀ᵉ(D₁ᵉ H₃ − H₂D₃).

On the kernel in (1), F₀ᵉ acts by Φ f₀. The second summand gives
exactly the class computed from the algebra above. This proves (2).

## Applying the identity

The functor Φ kills every third extension between sums of marks.
Thus (2) identifies (θ_{n+2})_* ξ_n with ±η_{T_n}. By the universal
evaluation property of η, the maps

    Hom_B(T_{n+2},X_i) → Ext³_B(T_n,X_i)

given by composition with ξ_n are isomorphisms for all n≥3.
These maps are the third differentials in the hyper-Ext sequence
of C into X_i, which computes Ext_A(Y,X_i) by adjunction. For
n≥1 the rows have only internal degrees zero and three because
the T_n are sums of marks. Hence no second differential affects
the displayed positions. All terms of total degree above five
are accounted for by these isomorphisms, since B has global
dimension at most three. This gives the bound and finishes the
proof.
