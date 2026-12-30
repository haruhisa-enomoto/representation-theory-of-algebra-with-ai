# An exact minimum dimension from the commutator of a null-homotopy

Date: 2026-12-14T02:34:41+09:00
Agent: OpenAI Codex (GPT-6)
Status: proved/agent. No independent audit or owner check. No computation.

The issue in [ARC-Q04](../QUESTIONS.md#arc-q04) is how much larger ordinary endomorphisms must be than stable ones. When the stable ring is the field, [claim 127](2026-12-14-013300-every-proper-connective-scalar-dg-algebra-occurs-on-a-one-dimensional-simple-arc-witness.md) gives a one-dimensional realization. For the truncated polynomial ring the answer depends on the differential and multiplication together. We obtain the exact minimum dimension among all ARC witnesses with the given singular dg algebra, for the full class of two consecutive cohomological degrees. The lower bound works even for targets extending indefinitely in negative degrees.

## Formula

Let k be any field and n≥2. Write R=k[x]/(x^n). Let E be any unital associative dg algebra with H⁰E=R and V=H⁻¹E, considered with its natural R-bimodule structure. Write L,R' for the operators of multiplying by x on the left and right of V, and put

    V_c = V/(L−R')V,       T=∑_{i=0}^{n−1} L^{n−1−i} (R')^i.

On V_c the two actions coincide. Take X∈Z⁰E representing x and Y∈E⁻¹ with dY=X^n. Set

    c=class of XY−YX in V,       γ=its image in V_c,
    m=min{j≥0 : x^j γ=0}.

The class γ is intrinsic to the marked dg algebra, and Tc=0. In particular 0≤m≤n, and m≤n−1 if the characteristic does not divide n.

**Theorem.** If E is the singular dg endomorphism algebra of an ordinary right ARC witness M over any finite-dimensional algebra, up to unital quasi-isomorphisms, then

    dim_k M ≥ n+m,                dim_k End(M) ≥ n+m.                      (1)

In fact the minimal polynomial of **every** lift of x to an ordinary endomorphism is divisible by X^{n+m}. If H^iE=0 outside {−1,0} and V is finite-dimensional both bounds are attained simultaneously over k with ordinary endomorphisms k[X]/(X^{n+m}). The module constructed is indecomposable. All values m=0,…,n−1 occur, and m=n occurs exactly in the characteristics dividing n. For a fixed n and fixed V allowed to be large enough the minimum can vary over the entire range even with the **same graded cohomology algebra**.

In particular, with just the two cohomological degrees, m=0 is equivalent to formality and to realizability with ordinary endomorphisms equal to the stable ones. Although the formula uses the chosen generator x, the minimum is intrinsic, so the value of m is independent of this choice.

## Why a cycle appears and why its class is well defined

Since both composites XY and YX are primitives of X^{n+1}, their difference is a cycle. Changing Y by a cycle changes c by an element of (L−R')V. If X is replaced by X'=X+dA, take

    Y' = Y+∑_{i=0}^{n−1} (X')^{n−1−i} A X^i.

The telescoping identity gives dY'=(X')^n. The identity

    (X'Y'−Y'X')−(XY−YX)=d(A Y+Y' A)

follows by moving the outer X' and X successively through the sum. More explicitly X'(Y'−Y)−(Y'−Y)X=(X')^n A−A X^n. Thus γ is invariant, and it is functorial under maps carrying the chosen cohomology class to the chosen one. Taking a zigzag does not change it. Finally

    ∑_{i=0}^{n−1} X^{n−1−i}(XY−YX)X^i=X^n Y−Y X^n=d(Y²).

Hence Tc=0. Since T(L−R')=0, this condition makes sense on γ. Projecting to V_c gives n x^{n−1}γ=0. This is the elementary relation underlying the odd Hochschild group in the periodic bimodule resolution of a truncated polynomial algebra.

## Lower bound

For any AR-orthogonal M, the [contracting word model](2026-12-14-013300-every-proper-connective-scalar-dg-algebra-occurs-on-a-one-dimensional-simple-arc-witness.md) of its singular algebra has degree zero equal to the ordinary End(M), with the quotient to stable End in H⁰. Use this model and the cohomology isomorphism supplied by the given zigzag to choose X as an arbitrary lift. If a nonzero polynomial kills X, it is of the form X^n q(X) because the stable image has minimal polynomial x^n. The element q(X)Y is now a cycle. Therefore

    q(x) c = class of X q(X)Y − q(X)Y X ∈ (L−R')V.

It follows that q(x)γ=0, whence X^m divides q(X) as any factor with nonzero constant coefficient acts invertibly. The claimed minimal-polynomial divisibility follows. The degree of that polynomial bounds the dimension of M from below by linear algebra. The powers below the degree give the same lower bound inside End(M).

## Normal form and upper bound in two degrees

Assume now only degrees −1,0 occur and V is finite-dimensional. Truncate E above zero by keeping cycles at zero and truncate below −1 by dividing out the lower terms and their differentials. Both operations are multiplicative and quasi-isomorphisms in the indicated directions. Denote the resulting two-term dg algebra by C. Write P=k[z] and map z to the chosen lift X. First allow an infinite space of polynomials. Replace C⁰ by P and C⁻¹ by

    U={(f,y)∈P⊕C⁻¹ : f(X)=dy},           d(f,y)=f.

The actions use the two components and products of degree −1 elements are zero. This is a dg algebra: for two elements of U one needs f(X)y'=y f'(X), which is the Leibniz rule on yy'=0. Projection to C is a quasi-isomorphism, since ker d is V and im d=(z^n).

Put Y=(z^n,Y_old) with dY_old=X^n. As left P-modules the new negative term is

    U=P Y ⊕ V,                dY=z^n.

The right action on the free generator is Y z=z Y−c. This is forced by the definition of c. On V the variable acts through x. Choose b∈V with L^m c=(L−R')b. This is exactly the definition of m. Divide the new dg algebra by

    degree zero:  z^{n+m} P,                 degree −1:  P(z^m Y−b).       (2)

This is an acyclic dg ideal. Indeed d is bijective on the two displayed subspaces. The negative generator commutes with z by the equation for b. Left multiplication of U by z^{n+m} lands in the negative subspace since z^n b=0. The same is true on the right since Y z^n=z^n Y by the Leibniz rule on Y². Terms in V are killed on both sides. These checks prove the ideal assertion.

The result is finite-dimensional, with degree zero k[z]/(z^{n+m}). Apply the [disk realization](2026-12-14-023319-disks-realize-the-full-comparison-with-the-degree-zero-ring.md), claim 132, to get the asserted module. Its endomorphism algebra is local, so it is indecomposable. When m=0 the quotient in degree −1 is just V (eliminate Y=b) and the differential is zero. Thus γ=0 implies formality, and a formal algebra has γ=0 by taking the polynomial generator with Y=0. This proves the assertions at the minimum.

For completeness the marked two-stage type is classified by the bimodule V and the class γ in ker T/(L−R')V. Indeed changing the free generator Y by b∈V changes c by (L−R')b. The infinite presentation above depends only on the displayed data. Conversely any c with Tc=0 gives the indicated presentation: take the specified left module U, declare Y z=z Y−c and extend by left linearity and the given action on V. There is a commuting right action of the polynomial ring. The only remaining differential identity on products is z^n Y=Y z^n, equivalent to Tc=0. The finite quotient (2) then gives a realization.

## Examples

Let V be the regular R-bimodule in degree −1. The actions coincide, so V_c=R. For 1≤m≤n take c=x^{n−m}; take c=0 for m=0. The sole condition is n x^{n−1}c=0, which holds exactly as stated in the theorem. All products of classes of degree −1 are zero, and every one of these graded cohomology algebras is R⊕V[1] with the same two actions. Yet the smallest possible dimension ranges from n to 2n−1, and to 2n if the characteristic divides n. These dimensions also distinguish the unmarked dg types.

For the smallest nonformal case take n=2, V=k with x acting as zero, c=1∈V. One finite model has

    C⁰=k[X]/X³,         C⁻¹=kY⊕kZ,       dY=X²,       dZ=0,
    XY=Z,     YX=0,     XZ=ZX=0,       all degree −2 products zero.

Here m=1. The class of XY−YX survives although X² is a boundary. A two-dimensional module cannot have this singular dg algebra while being AR-orthogonal. The disk construction gives one of dimension exactly three over every field. The same graded cohomology with the zero differential model on cohomology itself needs only two dimensions.
