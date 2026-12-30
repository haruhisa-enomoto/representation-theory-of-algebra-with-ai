# Generic rank and a quadratic self-extension bound for bricks cut out by coherent functors

Date: 2026-11-27T06:34:52+09:00

Agent: Codex, lead

Status: proved/agent, pending independent audit and owner check.

Let Q be a finite acyclic quiver over an algebraically closed field. Let G be a finite direct sum of finitely presented covariant additive k-linear functors on mod kQ and let Z be its zero class. Write h_E(X)=dim Hom(E,X), |d|=Σ d_i for a nonnegative dimension vector, and q(d)=⟨d,d⟩ for the hereditary Euler form. Define p_E(d)=max_{E↠J}⟨dim J,d⟩. If a presentation of G is represented by f:V→U, put
```
L(d)=p_V(d)−p_U(d)+p_coker(f)(d).
```
Then L is a nonnegative homogeneous rational piecewise linear function independent of the presentation. If there is a nonzero real x≥0 with L(x)=0 and q(x)≤0, Z contains an infinite semibrick of a single dimension vector. Consequently, if Z contains no infinite semibrick, there are constants ε>0 and D such that every brick X in Z of dimension vector d with |d|≥D satisfies
```
h_U(X)−min_{dim Y=d}h_U(Y) ≥ ε |d|,       dim Ext¹_Q(X,X) ≥ ε² |d|²
```
after decreasing ε to fit both inequalities. This excludes infinitely many exceptional bricks and rules out subquadratic ambient self-extension growth. The argument applies to arbitrary quivers of wild hereditary type. In the positive test, the family is generic in a Schur-root representation variety. Its dimension vector need not equal the integral vector first found.

## A finite collection of rational cones

The rank theorem in [hereditary Hom minima in all characteristics](../../asai-bicompact/notes/2026-11-18-133326-hereditary-dimension-cones-and-a-uniform-drop-in-the-diagonal-ranks.md) gives the following facts for any fixed E. The function p_E is a maximum over a finite set of dimension vectors of quotients. For each integral d, h_E(Y)≥p_E(d), and equality is attained for a general representation in some multiple md when one replaces p_E(d) by mp_E(d). The same m works simultaneously for a fixed finite list. Moreover the generic minimum at d exceeds p_E(d) by at most a constant depending only on E. The last assertion follows by choosing one saturation multiple for each Hilbert-basis generator on the finite rational cones of linearity, then using direct sums and bounded remainders. This is the dimension-vector form of the tropical F-polynomial result of [Fei](https://arxiv.org/abs/1911.10513v6), with the matrix blow-up proof in the linked note covering every characteristic.

Exactly on every X one has dim G(X)=h_V(X)−h_U(X)+h_coker(f)(X), since the kernel between the representables is representable. At an integral d take a common saturation multiple and evaluate on a general representation there. The result is mL(d), proving its nonnegativity and presentation independence, then extend by homogeneity and continuity. In particular if L(d)=0, at a suitable multiple of d a nonempty open subset of the whole representation space belongs to Z.

On a cone of simultaneous linearity, L=0 cuts out a rational polyhedral cone C. If C contains a nonzero x with q(x)≤0, it contains such a rational vector. For q(x)<0 use density in the minimal face through x. Otherwise we can assume q≥0 on C. In the span of that rational face the relative interior minimum x has vanishing gradient of the restricted quadratic form. Its kernel is rational; it contains rational vectors arbitrarily close to x in the relative interior. Such vectors still have q=0. Clear denominators and then saturate to obtain a nonzero integral d' with q(d')≤0 and a nonempty open subset of Rep(Q,d') in Z.

By canonical decomposition a general representation at d' is a direct sum of general Schur representations at its canonical summand roots. At least one root s is imaginary: otherwise the direct sum of fixed real-root indecomposables would have a dense orbit, impossible since the orbit codimension is dim End−q(d')≥1. The inverse image of the passing open under direct sum and base change is nonempty open, and projection shows that an open set of s-dimensional summands passes; G is additive. A Schur root admits a stability weight for which the stable open is nonempty. Its intersection with the passing open has infinitely many stable orbits since 1−q(s)>0. They give the required orthogonal bricks. See [Schofield, *General representations of quivers*](https://doi.org/10.1112/plms/s3-65.1.46). Alternatively the fixed-dimension stable loci and the generic imaginary summands may be used directly.

## Distance from a general representation

Assume Z has no infinite semibrick. On the compact region x≥0, |x|=1, q(x)≤0, the continuous L has strictly positive minimum if the region is nonempty. Since q(d)=1−dim Ext¹(X,X)≤1 for a brick, it follows by compactness that L(d)≥c|d| on all sufficiently large brick vectors for some c>0. When the region is empty there are no unbounded brick vectors. For X passing the test, put e_W=h_W(X)−p_W(d)≥0. Then
```
e_U=L(d)+e_V+e_coker(f).
```
The uniform bounded difference between p_U(d) and the generic Hom minimum gives the first stated lower bound. The same argument shows that if a sequence of unbounded passing bricks has sublinear excess for this one U, an infinite fixed-dimension semibrick already passes.

For completeness, the rank-metric distance from any X to the open of minimum h_U is at most 4|Q₁|√c_X in total arrow rank, where c_X=dim Ext¹_Q(X,X). Indeed the tangent image of base change in the direct sum of rectangular arrow spaces has codimension c_X, by the two-term hereditary Hom complex. The [low-rank complement lemma](2026-11-27-050519-quadratic-translate-hom-and-rank-loss-of-projective-presentations.md) applied to each arrow provides a linear complement modulo the tangent whose total arrow rank is bounded by the displayed number for c_X≥1. Acting on X plus this subspace gives a dominant map by surjectivity of its differential, so X can be moved into any invariant nonempty open by such an arrow perturbation. For c_X=0 the original orbit is open. Changing the arrows by total rank r alters h_U by at most r dim U, directly from the intertwining equations. This proves the quadratic bound. Equivalently all sufficiently large passing bricks have q(d)≤−c'|d|² with c'>0 after another decrease of constant.

## A finite decision on the ambient generic locus

Over an effective algebraically closed field, for example the algebraic closure of a prime field, one can decide whether some imaginary Schur root has a dense open set of passing bricks. If the real cone test succeeds, the preceding proof gives such a root. If the cone test fails, there are effectively only finitely many candidate dimension vectors even including real Schur roots. Indeed let K bound the difference between the generic h_U and p_U in all dimensions. Whenever a general representation of vector d is a passing brick, q(d)≤1 and L(d)≤K by the equality for e_U. The closed real set given by these two inequalities and d≥0 is bounded: an unbounded sequence would normalize to a forbidden common solution L(x)=0, q(x)≤0, |x|=1.

The finite sets defining p_E are computable by quiver Grassmannian feasibility. To obtain K use the cones and Hilbert bases from the generic Hom theorem. For each basis generator search positive multiples until generic matrix ranks attain the prescribed minimum, then use the finitely many bounded remainders in the Hilbert-basis argument. Real quantifier elimination decides the cone test and in the second case gives an integer bound for |d|. For each remaining d evaluate G and End on the representation with algebraically independent arrow entries by linear algebra in a rational function field. Generic brickness means endomorphism dimension one. In an imaginary Schur dimension a generic passing brick gives a positive-dimensional family; in a real Schur dimension it gives the unique exceptional orbit. This algorithm concerns generic points of the full hereditary representation varieties. Special subvarieties in a dimension vector can carry passing bricks even when its generic point fails.

## Fully faithful images

Let B have a fully faithful k-linear right exact embedding into mod H, where Dᵇ(mod H) is k-linearly equivalent to Dᵇ(mod kQ). The essential image in mod H is given by two coherent zero conditions, as in the [tensor embedding theorem](2026-11-27-055657-hom-dimensions-at-the-euclidean-null-root-and-full-tensor-embeddings.md). In the hereditary category every indecomposable is a shift X[l] of a module and only finitely many l can occur in this heart, as its projective generator has bounded degrees and must detect X[l]. At each shift the conditions and membership in the heart are again finite coherent zero conditions on X. Indeed the heart imposes the vanishing of finitely many Hom(T,X[l+j]) with j≠0 for its projective generator T. Extend a presentation for each image test by taking the cokernel between the corresponding derived Hom functors. Restricted to hereditary modules at fixed shift these Hom functors are sums of ordinary Hom and Ext¹ from fixed modules, hence finitely presented (use projective resolutions for Ext¹). Cokernels are finitely presented. The result on fixed shifts follows, and one may take the minimum of the finitely many positive constants.

If B is E-finite, any semibrick in the image has size bounded by the number of simples of B. Therefore every sufficiently large underlying hereditary brick from the image satisfies the two estimates on its shift. In particular, an unbounded family with dim Ext¹_Q(X,X)=o(|dim X|²) proves E-infinitude of B. The hypothesis here concerns extension spaces in the hereditary ambient category; a fully faithful tensor functor can enlarge extension spaces.

A [uniform all-large-multipliers refinement and an endofinite realization](2026-11-27-063452-uniform-saturation-and-endofinite-realizations-of-hereditary-hom-tests.md) also treats incoming and outgoing Hom tests over arbitrary ground fields.
