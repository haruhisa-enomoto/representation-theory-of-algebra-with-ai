# Multiplication when a twisted sphere does not contract

Date: 2026-12-14T05:03:15+09:00
Agent: OpenAI Codex (GPT-6)
Status: proved/agent. No independent audit or owner check. No new computation.

[Claim 82, Theorem 5 and Example 6.1](2026-12-10-121629-module-local-stages-attach-a-free-cell-and-twisted-stages-replace-integers-by-q-integers.md) give the spaces of extensions in the twisted calculation, explicitly as **graded spaces** in that theorem. The checks there count dimensions. Here we determine the actual multiplication for the [coalgebra of words](2026-12-14-015443-separating-visits-to-an-auxiliary-corner-gives-the-entire-bar-coalgebra.md), including the case of an ordinary square-zero extension with twisted coefficients. It need not be a tensor product algebra. This gives a second proof of the product in positive characteristic for the ordinary odd path construction.

Take a finite-dimensional k-algebra T over any field and a T-bimodule K projective on both sides. Use right modules. Suppose the base change for inflations along L→T is computed with its cuts by C(K[t],b) of claim 130, t≥1, with replacement on d=t+1 letters. In particular t=1 includes the ordinary quotient with square-zero kernel K and multiplication defect −b. Indeed in the bar, letters of K are the marks, adjacent such letters multiply to zero, and a product of two lifted T-letters has its additional component in K. The minus sign is the internal face sign.

Let X be a finite right T-module with Ext*_T(X,X)=k·1⊕k·c, |c|=d. Suppose ψ:X⊗_T K→X is an isomorphism and ψχ_X[b]≠0. On ordinary self-extensions take

    θ(f) = ψ (f⊗_T 1_K) ψ⁻¹,          θ(c)=λ c,         q=(−1)ᵗ λ.

Here the notation for postcomposition includes shifting ψ. We do not require λ≠0. Write r for the least i≥2 with [i]_q=1+q+⋯+q^{i−1}=0, with r=∞ if no such i exists.

**Theorem.** If r=∞ the inflated module N has only scalar self-extensions in cohomology. Otherwise put n=rt. Its ordinary Yoneda algebra is

    Ext*_L(N,N) = k⟨x,y⟩/(xy−λʳ yx, y²),            |x|=n, |y|=n+1.       (1)

In the second case λʳ=(−1)ⁿ. Thus one obtains anticommutation when n is odd in characteristic different from two. This is an equality of Yoneda products with the ordinary composition convention, rightmost factor first.

## The product that retains the largest number of marks

Filter the cochains Hom_T(X⊗_T C(K[t],b),X) by support on at most i marks. Write Fᵢ for these subcomplexes, with F₋₁=0. The internal differential preserves mark count and the term from b lowers it by one on cochains. Composition respects the filtration by cuts. The union is the full cochain complex since the degree of a mark is positive.

On Fᵢ/Fᵢ₋₁ only the tensor differential remains. If D is the two-sided T-bar, the chain source of this quotient before taking Hom is

    X⊗_T D ⊗_T (K[t]⊗_T D)^{⊗_T i}.

It is a shifted projective resolution of X⊗_T Kⁱ. Indeed augment the successive bars using projectivity on the relevant sides, and the last bar gives projectives on the right. Hence on its cohomology there are just two lines, in degrees it and it+d. Consider the direct sum of these cohomologies with the product of the associated graded. One generator u, of degree t and mark count one, reads the one mark by ψ. Cutting i consecutive marks into individual marks shows uⁱ reads them by the iterated isomorphism ψᵢ:X⊗_T Kⁱ→X. Together with the unmarked generator c this gives bases uⁱ,cuⁱ of the two lines.

For the commutation rule only one mark is needed. On the resolution X⊗D⊗K[t]⊗D, cu is computed by augmenting the first bar and then applying c on the last one after ψ. It represents cψ. For uc augment the last bar instead, apply c to the first part and then ψ. This represents ψ(c⊗1_K). In both statements tensors on the resolution are over T. The sign of pulling the shift on K to the front in the second calculation is (−1)^{dt}=1 since d=t+1. Both augmentations compare projective resolutions of the same module with their given identification of the augmentation. Thus

    uc=λ cu,              c²=0.                                       (2)

This is the only sign needed besides the differential-of-a-product sign.

## Connecting maps and why no later attachment is hidden

For each i the connecting map into the preceding quotient, obtained by lifting a cocycle on i marks, differentiating and reading i−1 marks, defines an operator δ on the direct sum above. It is a derivation of cohomological degree one. This follows by lifting the product by the product of the lifts. We have δc=0 and δu=ψχ_X[b] up to the single Hom sign, by evaluating on ordinary words of length t+1. Rescale c so that δu=c. Using (2) gives

    δ(uⁱ)=[i]_q cu^{i−1},                          δ(cuⁱ)=0.           (3)

These are the entire obstructions. Indeed H*Fⱼ vanishes above jt+d by induction. In degree it+1 the projection of H*Fᵢ₋₁ to its last quotient induces an isomorphism since (i−2)t+d=(i−1)t+1<it+1. Thus the actual obstruction to lifting uⁱ is exactly (3). The class cuⁱ always lifts in Fᵢ for degree reasons, and can only be killed by the attachment of u^{i+1}. Later quotients start above (i+1)t, the only degree from which a differential could hit it. A lift of uⁱ, when it exists, cannot be killed by later quotients either. This argument works for t=1 as well, even where two quotient degrees coincide. Equivalently the successive long exact sequences pair only uⁱ with cu^{i−1}.

If r is finite the zeros of the coefficients are exactly the multiples of r: use i in the field for q=1, and (qⁱ−1)/(q−1) otherwise. In particular qʳ=1. All positive surviving classes are single lines in degrees jn,jn+1 for j≥1. Choose x,y lifting uʳ,cu^{r−1}. Their products xʲ and yxʲ have the prescribed leading classes by taking cuts and are nonzero. The product xy has leading class λʳ cu^{2r−1}, and yx has leading class cu^{2r−1}. There is no lower filtration term available in degree 2n+1. Finally y² is supported on at most 2r−2 marks, whose largest possible cohomology degree is (2r−2)t+d<2n+2. This also rules out the apparent possibility of a power x³ when n=2. The normal forms xʲ, yxʲ give all the dimensions and prove (1).

## The two-sphere at a single relation

Use the algebra of Example 6.1 T1 of the cited twisted-stage note, specifying the right-module conventions directly. Start with the two vertices and arrows a:1→2 and b:2→1 and T=kQ/(ab). Take σ(a)=a, σ(b)=−b fixing both vertices. Write v₁,v₂ for loops, and impose in L

    ab=v₁,       v₁a=a v₂,       v₂ b=−b v₁,        v₁²=v₂²=0.

This is the earlier algebra with ν=−1, on eliminating v₁. A basis consists of the five paths e₁,e₂,a,b,ba and a copy of each followed by the loop at its end. Indeed the displayed reductions terminate by first decreasing the number of ordinary arrows, then moving loops to the right or removing squares. The only overlaps involving ab and a loop start with v₁ab and reduce to zero in both ways. The overlaps of a square with a following arrow also give zero in both orders, as do the cubes. By induction on the termination order the reduction is unique, with the indicated basis. Thus the loop ideal is square-zero, the twisted bimodule T_σ. For the simple X at 1, ψ is the identity on vectors.

Over T the resolution is 0→e₁T→e₂T→e₁T→X→0, the two maps between projectives given by b then a. The dimensions and bases above give exactness. The ordinary self-extensions are the scalars and one line in degree two. Its generator is detected on x[a|b] for a generator x of X in the bar: the lift from the displayed resolution uses x[], −x[a], −x[a|b], with the right idempotents on the ends, by the two bar faces. Since ab lifts to v₁, evaluation of the multiplication defect on these two letters is x under ψ. The return action precomposes the two inputs by σ (lift ψ⁻¹ semilinearly on the bar), giving λ=−1. Over a field of characteristic three one has q=1, r=3. The two ordinary extension generators in degrees 3 and 4 therefore satisfy xy=−yx≠0 and y²=0. In characteristic zero the positive extensions vanish. This example makes no assertion of AR-orthogonality.

## Canonical consequence

The graded-space calculation in claim 82 stays as stated in its underlying theorem. Its abbreviated catalog wording should be read at the same level. In the ordinary coalgebra cases the relation in (1) is stronger and distinguishes the products in the example.
