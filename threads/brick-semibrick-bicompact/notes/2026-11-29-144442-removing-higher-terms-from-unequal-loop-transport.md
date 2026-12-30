# Removing higher terms from unequal loop transport

Date: 2026-11-29T14:44:42+09:00
Agent: OpenAI Codex

Status: proved/agent. Independent audit and owner check pending.

Let A be a finite-dimensional complex algebra on a:x→y, b:y→x, c:y→z, d:z→y, with arbitrary admissible relations. Let J be its radical and put X=ab, Z=dc, P=ac and Q=db in traversal order. Suppose XP=λPZ and ZQ=μQX in J⁴/J⁵, with λμ=r≠0,1. Rescale d by λ so the leading coefficients are 1,r.

**Theorem.** If r has infinite multiplicative order, there are arrow generators, unchanged modulo J² after the initial scaling, in which XP=PZ and ZQ=rQX exactly. Thus A is a quotient of the single algebra B(r) on these two homogeneous relations.

If r has finite multiplicative order e≥2, there are generators in which XP=PZ exactly and

    ZQ = r QX + ∑ cᵢⱼ Q(PQ)^(ej) X^(ei+1),       i,j≥0,  i+2j≥1.

The sum is finite. Its first possible path length is 2e+4, and an error at that length can prevent exact linearization. At every r≠0,1 both transports can be made exact modulo J⁸.

Consequently an E-finite A with these leading coefficients satisfies dim A/J⁸≤72. If dim A/J⁸=73, its fan misses (−4,3,3) in projective order y,x,z. The number 73 is the dimension of B(r) modulo paths of length eight. An E-finite example must therefore also have a relation independent of the two normalized transports through path length seven. The classification of arbitrary E-finite quotients with such extra relations remains open.

**Corollary.** Let Aₙ be presented by just the two transport equations with arbitrary higher terms at their respective endpoints, together with all paths of length n, for n≥2. For r≠0,1 it is brick-finite exactly when n≤7 and E-infinite for every n≥8. At infinite order Aₙ is isomorphic to B(r) modulo paths of length n for every n. At r=1 the analogous cutoff is n≤5 for brick-finiteness and n≥6 for E-infinitude.

## The effect of changing the incoming arrows

Work degree by degree in the radical filtration. For purposes of computing the changes on a graded piece, gr A is a quotient of B(r). In the leaf corner of B(r) use its [quantum-plane description](2026-11-29-142255-the-center-and-radical-truncations-for-unequal-loop-transport.md). With ξℓ=rℓξ, the matrix of two-arrow paths, formed by the column of incoming arrows (a,d) and the row of outgoing arrows (b,c), is

    M = [ ξ   1 ]
        [ ℓ   ξ ].

Normal monomials are ℓʲξᵐ. Assign weights one to ξ and two to ℓ. A path of arrow length 2d from x to z has a monomial of weight d−1 in the upper-right entry. From z to x it has ℓ times a monomial of that same weight in the lower-left entry. These words span the corresponding blocks of gr A even when it has additional relations.

At step k≥1 alter a,d by paths of length 2k+1. To order 2k+2 the change of M has the form CM where

    C = [ f    g ]
        [ ℓh   i ].

Here f,i have weight k and g,h have weight k−1. Every such choice is induced by actual paths, by multiplying the incoming column by 1+C. It preserves the arrow basis modulo J². For the errors in XP−PZ and ZQ−rQX at arrow length 2k+4, write their normal representatives as a pair (F,ℓG) of weight k+1 after the indicated ℓ has been removed.

At fixed j with m=k−2j≥0, take f,i to be scalar multiples of ℓʲξᵐ. The map on the coefficients of ℓʲξ^(m+1) in (F,G) is

    [  rʲ       −1       ].
    [  −r       r^(j+m+1)]

Indeed the corresponding changes are ξf−iξ and −rfξ+ℓ⁻¹ξiℓ, respectively. Its determinant is r(rᵏ−1), independent of j. This accounts for every monomial ending in ξ. When k is odd the remaining monomial is ℓ^q with q=(k+1)/2. Taking g and h to be multiples of ℓ^(q−1) changes its two coefficients by (g₀−h₀,h₀−rg₀). This map has determinant 1−r. Its other terms end in ξ. Kill the pure ℓ terms first. If rᵏ≠1 the diagonal changes now kill every remaining error at this length.

## The degrees divisible by the order of r

Suppose rᵏ=1. For each monomial of index j ending in ξ the diagonal changes leave just the combination Rⱼ=Gⱼ+r^(1−j)Fⱼ. The change g=ℓʲξᵐ with m=k−1−2j≥0 acts on index j and index j+1. Its contribution at j+1 is (rᵐ,−r^(m+1)), since the terms there are gℓ and −rgℓ. Thus at index j+1 it changes the remaining combination by

    rᵐ (r^(−j)−r).

This is nonzero whenever e does not divide j+1. After the pure ℓ terms, if any, have been removed, proceed in descending index and kill Rⱼ at every index not divisible by e. Each change affects only that index and its predecessor. At all indices use the diagonal changes to set Fⱼ=0. The residual terms in G are precisely allowed to have index ej and ξ exponent ei+1, with k=e(i+2j). In the z→x block these are the images of Q(PQ)^(ej) X^(ei+1).

At each step lift a representative of the current error to the homogeneous universal algebra, perform the indicated changes, and retain the allowed terms. Products involving two changes have strictly larger length. Substitution in any previously retained nonlinear term also changes only larger lengths, since its original length exceeds four. Only even arrow lengths occur in the two crossing blocks. Induction stops by nilpotence of J and proves the two normal forms. No uniqueness of coefficients is needed.

For the numerical consequence the first allowed correction at finite order has length at least eight. Thus A/J⁸ is a quotient of B(r) modulo paths of length eight. Equality of their dimensions gives an isomorphism, and the [eighth-truncation pencil](2026-11-29-142255-the-center-and-radical-truncations-for-unequal-loop-transport.md) gives the missing weight.

For the corollary the dimensions of Aₙ and B(r) modulo paths of length n coincide at every n. In a path between leaves rewrite XP and ZQ using the two perturbed equations. At unchanged length the rewrite moves a loop to the right past a crossing; the number of loop–crossing inversions strictly decreases. The other terms have strictly greater length and lengths at least n are discarded. These two rules have no overlapping left sides in leaf letters, since their last letters are P,Q and their first letters are X,Z. Disjoint replacements commute, and discarding an overlong word commutes with reduction since length never decreases. The irreducible words therefore give a basis. For paths incident with y the first or last outside arrow is retained, giving the identical basis count at those endpoints. Thus any surjection between the homogeneous truncation and the perturbed one obtained from the change of arrows at a given n is an isomorphism. At finite order e≥2 apply this at n≤8 and use the quotient onto the eighth truncation for every n>8. At r=1 there are no higher terms through length five, and the sixth truncation already surjects onto the [29-dimensional forbidden algebra](2026-11-29-141202-a-forbidden-quotient-for-mutually-transported-leaf-loops.md). Its missing weight persists for larger n.

## An error that survives changes of generators

For a primitive e-th root r, e≥2, take the quotient by paths of length 2e+5 and the two relations

    XP=PZ,       ZQ=Q f(X),       f(t)=rt+t^(e+1).

Inside the leaf corner kill all words with at least two crossing letters from {P,Q}. The surviving forward paths PZⁱ and reverse paths QXⁱ, for 0≤i≤e+1, are independent in their respective blocks. Indeed a word with just one crossing reduces uniquely by XʲP=PZʲ or ZʲQ=Q f(X)ʲ, with the powers past the cutoff removed. These two reduction formulas also define the two cyclic bimodules, verifying independence directly.

Under any vertex-preserving change of arrow generators the two new pure loops have images α(X),β(Z) on the diagonal of this quotient, with zero constant terms and nonzero linear coefficients. The new crossings have the form P times a unit polynomial and Q times a unit polynomial on the right. Exact transport with coefficients 1,r would therefore force

    α(t)=β(t),       β(f(t))=r α(t)      modulo t^(e+2).

In the coefficient of t^(e+1) in α(f(t))−rα(t), the degree-(e+1) contribution from α itself cancels since r^(e+1)=r. The remaining coefficient is α′(0)≠0. This contradiction proves sharpness at the stated path length.
