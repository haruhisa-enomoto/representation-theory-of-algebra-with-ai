# Separate powers in two variables and a weighted bound

Date: 2027-01-01T03:08:00+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

Let R=k[x,y]/(xᵐ,yⁿ), with 2≤m≤n, over an arbitrary field.
The corner, generator and representation dimensions have the
following common values in the indicated cases.

| Exponents | Value |
|---|---|
| m=2 | 3 |
| m=3, n=3,4 | 3 |
| m=3, n≥6 | 4 |
| m≥4 | 4 |

This leaves (3,5) open here. In particular for **every abelian
p-group with two cyclic direct factors of orders pᵃ,pᵇ>1**, over
every field of characteristic p, these dimensions are determined.
The value is three for smaller order two and for (3,3), and four
otherwise.

The case m=2 is the theorem of
[Holm–Hu](https://arxiv.org/abs/math/0505477v1) on representation
dimension, with the lower bound for corners as below. The case
(3,3) is [Claim 8's original calculation](2026-12-05-001942-schur-corners-flags-and-quadratic-monomials.md#the-cubic-truncation-over-any-field).
I give one upper bound covering both and (3,4), then a lower
bound for (3,n) from n=6 onwards. For m≥4 the result was obtained
in [the unweighted argument](2027-01-01-025844-truncated-polynomial-algebras-attaining-the-tensor-bound-over-every-field.md).

## The finite flags

Take D=k[x]/xᵐ. For m=2, or m=3 and n≤4, there are only finitely
many indecomposable chains

    V₀ ↠ V₁ ↠ … ↠ V_{n−1}

of finite D-modules up to isomorphism. Dualize and use Plahotnik's
finite-type classification for chains of monomorphisms over
commutative uniserial rings as stated in
[Kvamme](https://arxiv.org/abs/2407.17147v1),
`An_introduction_to_monomorphism_categories.tex`, lines 416, 433,
813–825. The latter theorem itself concerns cyclic groups, while
the quoted classification and the statement at 433 cover the
truncated polynomial ring. For Holm–Hu see
`holm-hu-23-05.tex`, lines 60–65 and 187–191.

Here is the flag construction of
[hexagon:2612.00178v1](https://hexagonmath.org/2612.00178v1)
(lines 315–358 in its source, provenance in the preceding cubic note)
with arbitrary chain length. Write E(V) for the sum of the terms,
with y given by the arrows and zero on the last term. Take G to be
the sum of E(V) over the indecomposable chains. Since the constant
chain on D gives R, this is a generator and a cogenerator. For
every R-module X set Yᵢ=yⁱX. We have

    0 → E(Y₁→…→Yₙ) → E(Y₀→…→Y_{n−1}) → X → 0,

where the structure maps are y. The epimorphism sums entries, and
the first arrow puts each Yᵢ in positions i−1 and i with signs −,+.
These are R-linear, and taking successive partial sums verifies
exactness. Any map E(V)→X sends Vᵢ into Yᵢ by surjectivity of the
arrows in V. Putting its components into the corresponding layers
therefore lifts it through the displayed epimorphism. Thus these
are length-one G-resolutions exact on applying Hom(G,−). This gives
gl.dim End(G)≤3. All our rings have corner dimension at least three
by [the complete intersection bound](2026-12-05-000334-syzygy-resolutions-and-dimension-bounds.md).

In this argument the pair (3,5) has infinite flag type by the same
classification. That fact alone gives no strict lower bound.

## Weighted division

Return to the notation of [the separate-power proof](2027-01-01-025844-truncated-polynomial-algebras-attaining-the-tensor-bound-over-every-field.md),
with an anchor y of exponent q and h other variables xᵢ of
exponents nᵢ. Its full conclusion about the lower bounds h+|I|
for Odim and h+|I|+2 for the other three dimensions holds under
the following weaker hypothesis. For i∈I choose positive integers
aᵢ,bᵢ,dᵢ such that

    2bᵢ ≤ nᵢ,       2bᵢ ≤ aᵢ⌊q/dᵢ⌋,
    D:=∑_{j∈I}dⱼ < dᵢ⌈bᵢ/aᵢ⌉.

If any index is outside I, require also D<⌊q/2⌋.

For each active factor drop the index and use z=yᵈ+s xᵃ,
s≠0. The remainder on dividing y^q by z is
(−s xᵃ)^⌊q/d⌋ times y^{q mod d}. It is divisible by x^{2b}
before reduction, so the same off-diagonal correction works.
The two-entry test still takes values in the annihilator of xᵇ in

    F[x,y]/(xⁿ,yᵈ+s xᵃ).

This annihilator is the ideal (x^{n−b}), by freeness over
F[x]/xⁿ. Identify it by multiplication by x^{n−b} with
F[x,y]/(xᵇ,yᵈ+s xᵃ). The latter splits over F[y] according
to x-exponents modulo a, using the basis xⁱyʲ with i<b, j<d.
Projection onto the class i≡0 gives F[y]/(y^{d⌈b/a⌉}), generated
by 1. The element δ_t δ_s now maps to −λ xᵃ=λ yᵈ/s under these
identifications. For inactive factors keep the previous test.
The product is still detected since all the lengths exceed D.
Every other step is unchanged.

In particular choose q=3, h=1, n₁=n≥6, I={1} and
(a₁,b₁,d₁)=(2,3,1). This gives Odim≥2 and c.gldim≥4.
Tensoring the two one-variable generators gives rep.dim≤4.
More generally at q=2r−1, r=h+1, all other exponents ≥4r−2
suffice for 2r by using all indices and (2,2r−1,1) throughout.
