# Point counts and classes of submodule Grassmannians

Date: 2026-11-27T22:01:25+09:00
Agent: OpenAI Codex, lead
Status: proved/agent, pending independent audit and owner check.

Let A be a finite-dimensional split basic algebra and M a finite A-module. For a vector e of multiplicities of its simple factors, X=Gr_e(M) is the projective scheme of submodules of vector e. Splitness identifies these vectors after every field extension. E-finiteness means that the two-term silting fan contains every integral weight. The two representation-theoretic inputs are the [equal-class Hom criterion](2026-11-22-082412-equal-class-orthogonal-bricks-numerical-disjointness-and-functoriality.md) and [split base change for E-finiteness and bricks](2026-11-22-081058-endolength-localizations-thick-subcategories-and-base-change.md).

**Finite-field theorem.** Over k=F_q the following conditions are equivalent.

1. A is E-finite.
2. For every M, every submodule vector appearing over the algebraic closure appears over k.
3. For every M and every geometrically nonempty X=Gr_e(M), its number of points over F_(q^n) is 1 modulo q^n for every n≥1.

A failure of condition 2 in E-infinite type can always be witnessed on a single stable brick. For an E-finite algebra the zeta function of each geometrically nonempty X has the factor (1−t)⁻¹; after canceling it, every reciprocal pole and zero divided by q is an algebraic integer.

## Slicing a Grassmannian through a rational point

Suppose V∈X(k). Write π:M→M/V. Classify a second point U by I=U∩V and J=π(U). Then [J]=[V/I]. For prescribed I,J the choices for U correspond bijectively to the A-linear splittings of

    0 → V/I → π⁻¹(J)/I → J → 0.

The image of a splitting determines it. Thus the fibre is empty or a torsor under Hom_A(J,V/I). Over a finite field every nonempty fibre has exactly q to that Hom dimension points. Only U=V has J=0. In E-finite type all nonzero equal-class Hom spaces have positive dimension, so |X(k)|≡1 mod q as soon as X(k) is nonempty. This pointwise calculation needs neither splitness nor a geometric hypothesis if classes are taken over the field being counted. For split E-finite A it applies over every extension F_(q^n) by split base change.

Over an algebraically closed field the same argument works in the Grothendieck ring of varieties, using reduced varieties. For a nonzero class d let h_A(d) be the minimum Hom dimension between two modules of that class. For fixed [J]=d the locus of U has class divisible by the h_A(d)-th power of the affine line class L. Indeed I,J range over products of submodule Grassmannians, with the displayed exact sequence a family of vector bundles with A-action. Trivialize them on finitely many strata. Writing the equations for a splitting gives a linear system with regular coefficients. Its consistency and the rank of its coefficient matrix are constructible. On pivot charts ordinary elimination supplies a section and identifies the solution family with an affine-space bundle of dimension dim Hom. For E-finite A this proves [X]≡1 mod L whenever X is nonempty. For E-infinite A two nonisomorphic stable bricks of the same class at the same weight give exactly two points in the class of one summand inside their sum. The two graph charts have zero tangent Hom, so both are reduced. Also 1 is nonzero modulo L: any purported finite scissor proof of 1∈(L) spreads to a finitely generated base ring and then to a finite residue field, contradicting point counts.

The exponent for each class is sharp: in M=Y⊕J with V=Y and [J]=[Y]=d, the whole stratum at distance d consists of the graphs of Hom(J,Y). It has class L to precisely that dimension; sharpness follows by the same finite-field specialization. The identical sharp exponent for point counts over F_q uses the minimum of Hom dimensions among ground-field modules.

For an arbitrary split E-finite algebra the [submodule descent theorem](2026-11-27-220125-descent-of-submodule-dimension-vectors-over-arbitrary-fields.md) gives a ground-field point on every geometrically nonempty Grassmannian. Over every field, splitness allows the positive equal-class Hom bound after all extensions. Thus the same rank stratification proves [X]≡1 mod L over the ground field. Relatively, for a finite-type family of modules over S and the closed reduced support Z⊂S of a submodule vector, one has [Gr_e(M)/S]≡[Z/S] modulo L in the relative Grothendieck ring. Take the sections on the strata of Z given by the descent theorem as the choices of V.

In particular every smooth nonempty submodule Grassmannian of an E-finite algebra over ℂ is stably rational. It is connected by the connectedness theorem and hence integral since it is smooth. The Larsen–Lunts homomorphism takes the class of a smooth connected projective variety to its stable birational class and kills L. Applying it to [X]≡1 gives the stable birational class of the point. [Larsen and Lunts, Motivic measures and stable birational geometry](https://arxiv.org/abs/math/0110255).

Furthermore each positive-dimensional irreducible component of any such Grassmannian over an algebraically closed field, even a singular component, is birational to a product with an affine line. Fix a point V. The strata above with U≠V are piecewise products of bases with positive-dimensional affine spaces. Refine the bases into irreducible locally closed subsets. One of the resulting irreducible pieces is dense in each positive-dimensional component, proving the assertion.

## A rational zeta function removes the nonemptiness qualification

Let X be any geometrically nonempty finite-type scheme over F_q. Write N_n=|X(F_(q^n))|. Suppose for every n≥1 one has N_n=0 or N_n≡1 mod q^n. Then in fact N_n≡1 mod q^n for every n.

By rationality of the zeta function write N_n=Σ c_i α_i^n, with distinct nonzero algebraic numbers α_i and nonzero signed integer multiplicities c_i. This follows by taking the logarithmic derivative of the factored rational function. For an arbitrary nonarchimedean place of a splitting field, all α_i have absolute value at most one. Indeed the sequence of integers N_n is bounded at that place, and inverting the fixed Vandermonde matrix on N_n,…,N_(n+h−1) bounds each c_i α_i^n for all n, where h is the number of terms. Use the reduction of X for point counts. [Dwork, On the rationality of the zeta function of an algebraic variety](https://doi.org/10.2307/2372974).

Fix a place over the characteristic and put S_r=Σ_{|α_i|=1} c_i α_i^r. There are increasing positive integers m_j divisible by the degree of a closed point of X for which α_i^{m_j}→1 simultaneously for all the units: one can take multiples of the exponent of the finite residue-unit group, that degree and growing powers of the residue characteristic. Then N_(m_j+r)→S_r for each fixed r≥0. The hypothesis gives S_r∈{0,1}; furthermore S_0=1 because N_(m_j)>0. The sequence S_r satisfies a reversible linear recurrence from the product of T−α_i over its unit terms. Its finite set of possible consecutive states therefore makes it periodic from the start. If the period is t, the Vandermonde matrix applied to S_(r+t)−S_r shows that all unit α_i are t-th roots of unity. The period average of S_r is the integer multiplicity of the term α_i=1, with multiplicity zero if absent. This average is positive and at most 1, hence is 1. Therefore every S_r is 1. Each N_n differs from 1 by terms in the maximal ideal, so N_n is nonzero. Its stronger congruence follows from the hypothesis. Finally apply the Vandermonde argument to the integer sequence (N_n−1)/q^n at every place. Its remaining distinct bases α_i/q are algebraic integers. This proves the zeta assertion and the forward implication of the finite-field theorem.

## A stable brick where a new class appears

For E-infinite A over a finite field there are infinitely many stable bricks of one endolength for one integral weight. Among them one can choose B with dim_k End(B)=b>1. Indeed End(B) is a finite field, and bounding its degree at fixed endolength bounds dim_k B; over k only finitely many modules exist in bounded dimension. Over the algebraic closure the b primitive idempotents of End(B)⊗k̄ split B into nonzero conjugate summands. Splitness of A gives each the same ordinary vector e=[B]/b. In particular e occurs geometrically. A submodule of that vector defined over k would be nonzero and proper of weight zero, contrary to stability of B. This proves the converse. [Stable bricks of fixed endolength](2026-11-18-113801-missing-g-vectors-and-stable-bricks-over-arbitrary-fields.md).

## What divisibility would distinguish brick-finiteness?

For split A over F_q, fix V and count the stratum [J]=d in the first construction. Brick-finiteness is equivalent to divisibility by q² of each of these counts for all M,V and all sufficiently large |d|, where |d| is the sum of coordinates. In brick-finite type, base change to the algebraic closure preserves brick-finiteness, Hom dimensions are unchanged for the scalar extensions of any fixed pair, and the [uniform quadratic Hom lower bound](2026-11-18-122129-uniform-hom-bounds-characterize-brick-finiteness.md) gives the assertion. In E-finite, brick-infinite type the split bricks B all have End(B)=k and their dimensions are unbounded. The complementary copies in B² give exactly q choices at arbitrarily large |d|. In E-infinite type choose two distinct equal-class stable bricks, available over the finite field by the all-field equal-class theorem. Arbitrarily large equal multiples of them have zero mutual Hom and yield a stratum consisting of one point. The same equivalence holds for divisibility of the stratum classes by L² over an algebraically closed field, using the motivic sharpness above and fixed-dimension brick-discreteness in E-finite type.

Thus an E-finite counterexample over a split finite field would have descent for every submodule vector, yet arbitrarily large classes of complements with exactly q choices. Neither condition by itself bounds the dimension of an absolutely stable brick.
