# The noncommutative plane and the quantum factorials of the ARC extension

Date: 2026-12-16T11:45:12+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

In the [family of binary quadratics](2026-12-16-112956-a-length-two-divisor-on-the-projective-line-governs-the-last-arc-step.md) the exceptional extension exists exactly when all power maps separate a length-two divisor. There is a second, noncommutative, geometric picture of **the same family**. Invert the extension arrow. The two polynomial endpoints become lines in a plane, and exceptionality is unique expansion in the monomials xⁱyʲ in that order. The [quantum integers](2026-12-16-113525-integers-quantum-integers-and-units-as-regular-ext-differentials.md) in the ARC test become **quantum factorials** in this expansion. The factorial formula below works over ℤ[q], including q=0.

## 1. Identifying the two endpoints

Use the shifted point Q=Y[1] and P=X. The dg model of the two endpoints in the quadratic construction is freely generated over a commutative base T by the two loops x,y in degree two and arrows z,h:P→Q in degrees zero and three. Only h has a differential, up to choice of its sign,

    dh = a z x² − b y z x + c y² z.

Here multiplication is in composition order. This follows by shifting the [free model of the mixed complex](2026-12-16-112956-a-length-two-divisor-on-the-projective-line-governs-the-last-arc-step.md#4-specializing-the-complexes). In the [quotient contracting Cone(z)](2026-12-16-114307-exceptional-extensions-are-ordered-factorizations-in-the-milnor-quotient.md) the dg endomorphism algebra becomes

    D = T⟨x,y,h⟩,                dh = a x² − b y x + c y².                  (1)

To verify strict inversion, first take just the free arrow z. The map from the quotient to the strict groupoid sends the cone contraction to j z⁻¹ l in the notation of the quotient calculation. Its differential is the identity. It is a quasi-isomorphism on the endpoints. Indeed the end of the cone over the free arrow splits as T plus a contractible two-term complex, and the normalized bar for maps Q→P reduces to T at length zero. This works also over T by the split contraction in each positive length and the increasing length filtration, giving an actual homotopy equivalence of T-complexes (split the unit and lower length in the contraction correction). All other endpoint complexes follow by the two homotopies for z. Freely adjoining x,y and then h preserves this comparison. Filter first by the number of h letters and within a graded piece use the decomposition at all new letters. The intervening old complexes compare by tensor products of homotopy equivalences. There are no extra relations with the contraction, since each word through the cone expands uniquely at its visits into the two shifted summands. Hence one can set z=1 and identify the two objects, giving (1).

Give x and y weight one and h weight two. In weight n the highest possible degree is 2n. Cohomology in that degree is the weight n part of the **ordinary graded** algebra

    U = T⟨x,y⟩ / (a x² − b y x + c y²).                                 (2)

Over a field, for F=a x²−b xy+c y² nonzero other than a multiple of a coordinate square, D→U is a quasi-isomorphism. Here is an elementary verification. If ac=0 and b≠0, use leading word yx, ordering y>x if c=0 and x>y with comparison from the right if a=0. The leading pair has distinct letters. If ac≠0, split F=c(y−r x)(y−s x) after field extension and put x′=r x, t=y−x′ and q=s/r. The noncommutative relation becomes, divided by c,

    x′ t − q t x′ + t².                                                    (3)

Use leading word x′t. The argument with this monic leading word works over arbitrary rings whenever the given coordinate change is invertible. Filter the weight n words by their expanded leading word, replacing each h by that pair. At a fixed expanded word, basis elements mark a subset of occurrences of the pair. No occurrences overlap. The differential removes one mark with alternating signs. If any occurrence exists this cube is contractible by insertion of a chosen mark when missing. Words avoiding the pair give the remaining basis in degree 2n. The filtration is finite, and descent over fields is immediate.

Thus over every field the following are equivalent for the actual extension C, including the degenerate specializations.

* C is exceptional.
* The map k[x]⊗k[y]→U by ordered multiplication is an isomorphism of graded vector spaces.
* Dₙ≠0 for every n≥1, where D₁=1, D₂=b, Dₙ₊₁=b Dₙ−ac Dₙ₋₁.

Indeed outside the exceptions this is [the ordered factorization theorem](2026-12-16-114307-exceptional-extensions-are-ordered-factorizations-in-the-milnor-quotient.md) together with the [determinant criterion](2026-12-16-112956-a-length-two-divisor-on-the-projective-line-governs-the-last-arc-step.md#5-consequences-of-the-determinant). At a coordinate square there is already an ordered dependence in weight two. At F=0 the ordered words miss yx. In both cases D₂=0 and exceptionality fails. The distinction between (1) and (2) matters at such fibres.

## 2. A projective orbit in the plane

Suppose a and c are units. The linear automorphism

    σ(x)=c y,                 σ(y)=b y−a x

of T[x,y] makes (2) a graded twist of the ordinary plane. In fact use the product v ⋆ w = v σ^i(w) on homogeneous elements, i the weight of v. On words of length n the map is obtained by applying 1,σ,…,σ^(n−1) to successive tensor factors. This invertible map sends the spaces generated by the adjacent relation in (2) onto the spaces generated by the ordinary alternating tensor. In the first pair the image is ac(x⊗y−y⊗x), and in every later pair both factors are acted on by a common power of σ. This proves the assertion over the base ring.

Put Lⱼ=σʲ(x). Its y coefficient is c Dⱼ for j≥1 by the characteristic polynomial of σ. Up to a unit, xⁱ y^(n−i) corresponds to

    ∏_{0≤j≤n, j≠i} Lⱼ.                                                    (4)

In particular over a field the rank of ordered multiplication at weight n is exactly the number of **distinct projective lines** among L₀,…,Lₙ. Factor the product of all repeated factors leaving one of each kind, and evaluate the remaining products at the individual zeros of the distinct lines. Thus the first failure is the first return of the line of x. If that return takes m steps the rank is min(n+1,m) in every weight n. The associated projective transformation is diagonalizable with eigenvalue ratio the ratio of the two slopes of F when these are distinct, and is nontrivially unipotent in projective coordinates at a double slope. In the latter case its order is p in characteristic p and infinite in characteristic zero. Both claims follow from the characteristic polynomial λ²−bλ+ac and the fact that x is cyclic.

On the boundary ac=0, b a unit, the leading-word argument already gives the ordered basis. At the integral axes the relation is yx=0. The same conclusion now comes from the absence of a reverse product.

## 3. Integral diagonalization

Take a=q, b=1+q, c=1 over ℤ[q] and set t=y−x. The relation becomes (3) with x′=x. Write [j]=1+q+⋯+q^(j−1), [0]=0, [j]!=∏_{r=1}^j [r] and [0]!=1. In each weight n the matrix of the ordered multiplication map into U is equivalent over ℤ[q] to

    diag( [0]!, [1]!, [2]!, …, [n]! ).                                   (5)

In particular this formula needs no division by q or by any q-integer.

Indeed tʲ x^(n−j) is a basis by (3). Replacing x at the right by y gives a triangular change to the basis tʲ y^(n−j), since the relation never decreases the t count. The relation gives

    x tʲ = qʲ tʲ x − [j] t^(j+1) = qʲ tʲ y − [j+1] t^(j+1).

Hence, using Gaussian binomial coefficients,

    xⁱ y^(n−i) = ∑_{j=0}^i (−1)ʲ {i choose j}_q [j]! tʲ y^(n−j).          (6)

This follows by induction, since the coefficients after removing the displayed signed factorials obey G(i+1,j)=qʲ G(i,j)+G(i,j−1) with G(0,0)=1 and zero off the triangle. The matrix G is unit triangular. This proves (5).

When q is invertible the same computation concerns interpolation on the orbit x+[j]t of §2. Equation (4) is the family of polynomials omitting one interpolation node at a time. Equation (6) continues to work when the projective transformation becomes singular.

For general a,c units one can pass to the faithfully flat free quadratic algebra adjoining a root r of F(1,y)/c. Then s=b/c−r, rs=a/c, and r,s are units. In the rescaled coordinates of (3), Dⱼ=(cr)^(j−1)[j]_(s/r). Thus the ideals of size l minors of the ordered map, already on the base, are the principal ideals generated by the product of the first l entries of

    1, D₁, D₁D₂, …, D₁⋯Dₙ.

Indeed U is free in each weight by §2, and ideals of minors commute with base change and descend by faithful flatness.

## 4. What the factorials measure

For q=1 the ordered map in weight n has integral cokernel ⊕_{j=2}^n ℤ/(j!). At the two-point extension C its degree-2j obstruction is the **single** two-term differential j. At the marked symmetric simple the latter gives a summand ℤ/j in degree 2j+3 by [the computation over ℤ](2026-12-16-113525-integers-quantum-integers-and-units-as-regular-ext-differentials.md#2-one-order-over-ℤ). For q=0 all the factors in (5) are 1. This gives a precise bridge from the characteristic-zero integer calculation to an integral mechanism. It applies to the two-polynomial construction and does not identify all earlier characteristic-zero realizations with that construction.

For context, Conner and Goetz, [arXiv:1811.10069v2](https://arxiv.org/abs/1811.10069v2), source Classification_and_regularity_of_3D-TTPs_Revisions_.tex lines 453–534, give the field criterion for quadratic graded twisted tensor products of the two polynomial rings in their normal form. Where b=1 the specialization of their recurrence here is fₙ(ac,0)=Dₙ₊₂. This follows from their initial values and recurrence by elimination of e. The plane criterion belongs to that theory. The arguments above explain why it tests the ARC extension and keep track also of integral ordered multiplication.
