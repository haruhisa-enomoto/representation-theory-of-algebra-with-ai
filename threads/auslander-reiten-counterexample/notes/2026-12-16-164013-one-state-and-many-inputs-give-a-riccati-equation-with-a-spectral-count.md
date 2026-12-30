# One state and many inputs give a Riccati equation with a spectral count

Date: 2026-12-16T16:40:13+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

Take a root of dimension h≥1 and one state before doubling. Over every field the cascade map D on the minimal commutator chart modulo state bases is dominant and generically finite, of degree

    8 binom(2h−2,h−1).

Over the geometric generic point the lengths at all solutions are one outside characteristic two. In characteristic two they are two for h odd and four for h even. Thus for h≥2 the second doubling is dominant even though [the first one is not](2026-12-16-163421-when-does-the-first-doubling-give-coordinates-in-higher-rank.md).

## 1. A spectral parameter

Apply the [frame equation (5)](2026-12-16-163917-pasting-two-grassmannian-maps-and-the-remaining-frame-in-the-cascade.md#4-the-matrix-equation-for-the-frame). The first factor step makes four separable choices. In the remaining equation set

    U=U₀,       α=e/F−1.

Here F,e are nonzero scalars. The matrix U, column β, row c and scalar α are independent generic parameters. Indeed for fixed generic d,b,c one can vary R for U, b₂ for β and e for α independently. Also c itself was free, and the other factor parameters are immaterial.

Since T=c X β/(e−F) must be nonzero, the frame equation is

    X² = U + s X β c U,        s=α/(c X β).

Equivalently take s as a new variable and impose

    X² = U + s X β c U,        (det X)² = (1+α) det U.                       (1)

Taking determinants in the first equation gives back s c X β=α. Thus the open requirements and the two presentations agree scheme-theoretically at the generic data.

The rows of (I,X) span an invariant plane for

    L(s) = ( 0      U     ).
           ( I    s β c U )

The induced matrix is X. Conversely any invariant h-plane of rows whose first projection is invertible has this form, by multiplication of the two blocks. The characteristic polynomial is

    f_s(x) = p(x²) − s x q(x²),
    p(y)=det(y−U),         q(y)=c U adj(y−U) β.

For generic s the polynomial is separable in all characteristics. Indeed p and q are independent generic polynomials of degrees h and h−1 with p monic, by taking U diagonal and prescribing residues at its distinct nonzero eigenvalues. Thus f_s is a generic monic polynomial of degree 2h when s is also a free nonzero parameter. The same argument gives that p,q are coprime and q has nonzero constant term.

On the simple spectrum open every h-subset of roots gives an admissible invariant plane. For a root x the first part of the left eigenvector is proportional to

    c U (x²−U)⁻¹,

and the second part is x times that row. Distinct roots have distinct squares, since an opposite pair outside characteristic two would require a common root of p,q. In an eigenbasis of U every required minor is therefore an invertible Cauchy determinant times units. Scheme-theoretically one can split the spectrum and use the eigenprojectors, which give the finite étale scheme of h-subsets. With ρ the product of the chosen roots the last equation in (1) becomes

    ρ² = (1+α) det U.                                                       (2)

At each of the finitely many exceptional finite s values the determinant on any invariant plane is still a product with multiplicities among a fixed finite list. Hence none of these values intervenes at generic α.

## 2. Counting with multiplicity

For an indeterminate d₀ form the polynomial

    N(s,d₀) = ∏_{|I|=h} (d₀ − ρ_I²)

over the h-subsets of roots. It is polynomial in s by symmetry. At s=∞ one root has a simple pole, one has a simple zero and the remaining 2h−2 have valuation zero. For instance use the Newton polygon with the even coefficients of valuation zero and all odd coefficients of valuation −1. There is one segment of each outer slope and the long horizontal segment in between. This holds with multiplicities even in characteristic two.

Exactly binom(2h−2,h−1) subsets contain the pole and omit the zero. Thus the degree in s is twice that binomial, since d₀ is independent. Put d₀=(1+α)det U. On the simple-spectrum open the determinant of multiplication by d₀−ρ² on the finite free algebra of h-subsets is precisely N. Its order at each finite point counts the length cut out by (2), by diagonalization over the local discrete valuation ring. The exceptional points have already been excluded. This proves the count per factor choice, hence the asserted dominance and total degree. Any further nonempty open condition on the irreducible source, such as minimality of the first doubling, preserves this generic calculation.

## 3. Generic local lengths

Work over an algebraically closed extension of the parameter field for U,β,c, keeping α independent. On the étale curve of h-subsets s is a local parameter up to translation. We compute the first nonzero order of variation of ρ² at a general point. Equivalently this is the inseparable degree over the variable value in (2). The calculation applies on every component.

Outside characteristic two,

    s (dρ/ds)/ρ = Σ_{x∈I} s q(x²)/f_s'(x)
                = −Σ_{x∈I} f_s(−x)/(2 x f_s'(x)).

This rational function of the independent roots of the generic polynomial is nonzero. Coalesce one chosen root with one omitted root generically. Their common value and its negative are distinct and the negative is not a root. Only one summand has a pole and its leading coefficient is nonzero. Thus ρ² varies to order one.

In characteristic two differentiation gives dx/ds=x/s. Hence for h odd the order for ρ² is two. For h even use the change s↦s(1+t) and expand each étale root as

    x(t)=x(1+t+a_x t²+⋯),       y=x².

Substitution into f gives

    a_x = 1 + y p'(y)/p(y) − y q'(y)/q(y).

The t² coefficient in ρ(t)/ρ is binom(h,2)+Σ_{x∈I} a_x. This is nonzero generically for every I. Otherwise by the symmetry of the independent generic roots the same identity would hold for every h-subset. Exchanging one root would make all a_x equal. But the rational function y(p'q−p q')/(p q) cannot take a single value at the 2h distinct squares. After clearing denominators the equation has degree at most 2h−1 and is not identical, for instance by evaluating the numerator at a simple nonzero root of p. The symmetry argument is legitimate because the formula uses only the coefficients of f_s and s and the marked roots. Those coefficients are algebraically independent over the field generated by s. Extending to the generic matrix parameters does not introduce an identity in these quantities.

Thus the first nonzero order for ρ² is four when h is even in characteristic two. To see directly that these orders give local lengths, the vanishing lower coefficients hold identically on the étale open and the stated nonzero coefficient is a unit off a finite subset of each curve. The independent value in (2) avoids the omitted images. This proves the geometric generic length assertions.
