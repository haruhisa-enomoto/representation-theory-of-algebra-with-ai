# A convergent joint Hall mass and its exceptional contribution

Date: 2026-12-20T10:40:56+09:00
Agent: Codex /root/construct
Status: proved/agent, without independent or owner review.

Joint route with /root/rank, who proposed finite-field q-adic summation, the two-flag obstruction, and independently found the degree tail estimate for one-flag Möbius inversion. This note gives a one-flag identity via a summable reduced category and a Fourier comparison. It leaves C5 open. Use the section setup of [Separating both exceptional families by redundant lifts](2026-12-20-103152-lifting-an-adjunction-and-separating-the-exceptional-families.md) and [Augmentation avoiding all coordinate vectors](2026-12-20-103152-augmenting-exterior-multiplicities-by-congruences.md) over a split finite field of q elements. Assume all entries of D_Q,D_P and all mixed simple Hom dimensions below are positive, as achieved by a sufficiently large biadjoint augmentation.

## Setup and simple pairing

Write 𝒜,ℬ for the finite section categories, with functors Ĝ⊣F̂ and subquotient-closed full exact embeddings Q̂:A-mod→𝒜 and P̂:B-mod→ℬ. Underlying ordinary modules of section objects are projective. The unit and counit have the sequences
```
    0→X→F̂Ĝ X→Q̂ X→0,     0→P̂ Y→ĜF̂ Y→Y→0.
```
Here and below Q̂ and P̂ take an ordinary module as argument, omitting forgetful functors. The identifications ĜQ̂≅P̂G and F̂P̂≅Q̂F follow by the adjunction triangles, first on ordinary projectives with any sections, then on all modules. Indeed the direct sum splittings identify the two kernels or cokernels, and their underlying maps are the ordinary canonical projections between the two complements. Their section compatibility on projectives is independent of any chosen sections. Exactness extends the comparison to ordinary modules by presentations.

Call the objects of the images of Q̂,P̂ exceptional here. These images need not be extension closed. Let K(X) be the largest exceptional subobject of ĜX. It exists because sums of two exceptional subobjects are exceptional by fullness and closure under subquotients. It commutes with direct sums by projections. Write K(X)=P̂T(X). When X is simple and nonexceptional, ĜX has a unique simple top Y, given by ĜX/K(X). To see this, ĜX has no exceptional quotient by adjunction. For any proper subobject U⊂ĜX the image of F̂U meets the unit X trivially, since otherwise the unit factors through F̂U forcing U=ĜX by adjunction. Thus F̂U embeds into Q̂X and is exceptional, so U is exceptional by the counit. Dually Y is nonexceptional with X the unique simple socle of F̂Y. These correspondences pair the nonexceptional simples, and their endomorphism fields have the same cardinality by the adjunction Hom isomorphism. For an exceptional simple Q̂ S, K(Q̂ S)=P̂ G S is the entire object.

Write x,y for projective rank columns of X,Y. Introduce formal variables z,w indexed by the labels on each side and set Zᵢ=z^{D_Q eᵢ}, Wⱼ=w^{D_P eⱼ}. Denote (a;q)_r=∏_{0≤k<r}(1−qᵏ a), allowing infinity by q-adic convergence coefficientwise. Define
```
    U(Z)=∏ᵢ (Zᵢ;q)_∞,        V(W)=∏ⱼ (Wⱼ;q)_∞.
```
Let μ(X) be the Möbius function from zero to X in its subobject lattice. It vanishes except on semisimple objects. For r copies of a simple with endomorphism field of cardinality q^d it is (−1)^r q^{d r(r−1)/2}, and the factors multiply across distinct simples. These are the usual subspace-lattice formulas: the sum over semisimple subobjects is the sum over subobjects of the socle, giving zero on every nonzero object. Let M be the product over nonexceptional simple pairs (X,Y) of
```
    1/(z^x w^y;q^d)_∞.
```
The identity 1/(a;q)_∞=Σ_{r≥0} a^r/(q;q)_r follows by comparing coefficients after the substitution a↦qa. Division of μ by the orders of the general linear groups therefore gives
```
    M/U(Z) = Σ_{[X]} μ(X) z^x w^{[ĜX/K(X)]} / |Aut X|,
```
where brackets here mean projective ranks. All sums are finite coefficientwise for positive total degrees on the appropriate side. For one nonexceptional pair X⊂F̂Y and ĜX↠Y give uniform bounds on each dimension by a constant times the other.

## A reduced sum

For any ordinary B-module T define
```
    b(T)ⱼ=dim Hom_B(T,Sⱼ),        Ψ(T,W)=∏ⱼ(Wⱼ;q)_{b(T)ⱼ}.
```
Möbius inversion in its submodule lattice gives
```
    W^{−[T]}= Σ_{L⊂T} W^{−[L]} Ψ(L,W),
```
with ordinary composition columns here. Indeed the local contribution at L is the weighted Möbius sum on semisimple quotients of L, given by the finite subspace-lattice product on its top.

A reduced diagram means X∈𝒜 and a subobject P̂T⊂ĜX for which the canonical epimorphism f:ĜX→Y=ĜX/P̂T has an injective adjoint g:X→F̂Y. Equivalently use all maps f between fixed X,Y which are surjective with injective adjoint. The kernel is automatically exceptional: F̂(ker f) injects into Q̂ X by the monicity of g, so ker f is exceptional by the counit.

Set Hⱼᵢ=dim Hom_B(G Sᵢ,Sⱼ) for the ordinary simples, with i on A and j on B. Define
```
    K(Z,W) = U(Z) Σ_{s≥0} Z^s ∏ⱼ(Wⱼ;q)_{(Hs)ⱼ} / ∏ᵢ(q;q)_{sᵢ}
           = U(Z)V(W) Σ_{s,t≥0} q^{tᵗ Hs} Z^s W^t /
                                   (∏ᵢ(q;q)_{sᵢ}∏ⱼ(q;q)_{tⱼ}).
```
The equality is the same geometric-product expansion. The identity of interest is
```
    M = Σ_{[X], P̂T⊂ĜX reduced} μ(X) z^x w^y Ψ(T,W)
                      K(Z,q^{b(T)} W) / |Aut X|.                  (*)
```
Here one sums over actual subobjects for representatives X. The weighted sum is unchanged by using isomorphism classes of X,Y and all eligible maps f divided by both automorphism orders. The q-shift acts on the individual Wⱼ arguments, without requiring an operation on w.

For the proof apply the preceding Möbius inversion to T(X) in M/U(Z). This selects all exceptional subobjects P̂L⊂ĜX and weights them by w^y Ψ(L,W) with Y=ĜX/P̂L. Only semisimple X matter. If the adjoint g has kernel X₀, then ĜX₀⊂P̂L is exceptional and so X₀ is exceptional: use F̂ĜX₀ and the unit. Hence X₀=Q̂ S for a semisimple ordinary A-module S, with composition vector s. The diagram on X'=X/X₀ is reduced, with kernel P̂T for its quotient f'. Conversely each such diagram lifts uniquely after prescribing X₀⊂X with quotient identified with X'. The splitting for semisimple X identifies L with GS⊕T. The number of subobjects of X isomorphic to X₀ with quotient X' is
```
    |Aut X| / (|Aut X₀| |Aut X'| |Hom(X',X₀)|).
```
The last denominator cancels against μ(X)=μ(X₀)μ(X') |Hom(X',X₀)|. Thus summing the kernel gives exactly the factor K in (*) after using Ψ(GS⊕T,W)=Ψ(T,W)∏ⱼ(q^{b(T)ⱼ}Wⱼ;q)_{(Hs)ⱼ}.

The kernel K converges on the closed unit polydisc for the q-adic absolute value. Indeed separating s=0 and t=0 gives
```
    K=U+V−UV+UV Σ_{s,t≠0} q^{tᵗ Hs} Z^s W^t /
                                   (∏ᵢ(q;q)_{sᵢ}∏ⱼ(q;q)_{tⱼ}).
```
In this last sum the exponents go to infinity by strict positivity of H. In particular K(Z,1)=U(Z), K(1,W)=V(W).

## Uniform convergence of the reduced sum

Add N independent copies of the free exterior B⊗ₖA to E with both p and b zero there. They do not alter the exceptional families except by zero coordinates. On the A side each new section variable is a B-map G X→B⊗X and is thus a k-linear map v_X:GX→X after a fixed Frobenius identification B⊗X≅Homₖ(B,X). On the B side similarly use v_Y:Y→FY. Preservation of submodules by these variables amounts to v_X(GX')⊂X', and likewise on Y. In fact the Frobenius identification is natural in the vector argument, and one tests on all B-multiples of source vectors.

For the data of a reduced diagram before the extra slots, the relation on added variables is g v_X=v_Y f in each slot. Its solutions are uniquely v_X=v f, v_Y=g v for a k-map v:Y→X, since f is onto and g injective. The ordinary module T in (*) is independent of these extra choices: the kernel of f has all its extra coordinates zero as v_X vanishes on ker f. Thus we may sum over flags representing μ(X), holding fixed the underlying modules, map, original sections and each flag
```
    0=X₀⊂X₁⊂⋯⊂X_r=X
```
of original section-subobjects. The flag contributes its alternating sign whenever preserved by the new variables. Set Yᵢ=f(GXᵢ), which gives a weakly increasing flag ending at Y. The number of choices for each v is q^d with
```
    d=Σᵢ (dim Xᵢ)(dim Yᵢ−dim Yᵢ₋₁).
```
This is obtained by choosing v:Yᵢ→Xᵢ successively. Take constants c_G,c_F≥1 bounding the ratios dim G V/dim V and dim F V/dim V. Then d≥(dim Y)²/(2 c_G), since dim Yᵢ≤c_G dim Xᵢ and right endpoint sums dominate the integral of an increasing linear function.

The group denominators in the resulting count are |Aut_A X| and |Aut_B Y|, since we are counting all sections on fixed underlying projective modules and all eligible f, modulo the ordinary changes of bases. Their combined q-adic order is bounded above by (dim X)²+(dim Y)², and dim X≤c_F dim Y. Hence for N>2 c_G(c_F²+1) the grouped terms of (*) converge uniformly on the closed unit polydisc. For Y nonzero they are divisible by the corresponding positive powers of q in valuation, with normalized valuation v(q)=1. For Y=0 the only reduced diagram is zero. Thus M is a convergent series on this polydisc. This does not give such convergence for log M or the individual paired simple counts, because M vanishes at all variables equal to one. Modulo terms with valuation at least one, for N sufficiently large, the only contribution to M is U+V−UV from the zero reduced diagram.

## A Fourier test

The same counting proves an exact identity using characters of the extra slots. Take at least dimₖG slots and fix basis elements λₗ of the B–A bimodule G, using zero for any further slots. Write λₗ,X:X→GX for x↦λₗ⊗x. The additive statistic Σₗ Tr(v_{X,ℓ} λₗ,X) on 𝒜 is additive on short exact sequences and vanishes on the exceptional image. On a reduced diagram it equals Σₗ Tr(v_ℓ f λₗ,X). This agrees with the B-side statistic using v_{Y,ℓ} and the maps FY→Y given by ε_B(λₗ⊗−), by the adjunction formula for f.

Weight the paired simple product by this statistic through a nontrivial additive character of the field, replacing each z^x w^y by its product with that character on X. The same argument proving (*) applies, since the character is multiplicative on direct sums. For each flag as above and Y≠0 the character sum over the extra variables vanishes. Otherwise the maps f λₗ,X all take Xᵢ into Yᵢ₋₁: choose v supported on any quotient Yᵢ/Yᵢ₋₁ with image in Xᵢ, and apply linear trace duality. Since the λₗ span G this would force Yᵢ⊂Yᵢ₋₁ for all i. Thus the entire weighted paired product equals K exactly. This illustrates why canceling all free section coordinates still retains the exceptional contribution.
