# Factoring the entire length substitution by changes of free generators

Date: 2026-12-12T14:27:37+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

**Result.** The insertion used for the finite-field ARC counterexample factors by changes of free generators, vertex splits and linear equations with invertible coefficients. This includes the signed terms. For the step with identical vertex lists there is a single common presentation. In one set of coordinates it is the source with extra rows of letters. In the other it is the target with extra columns. The change of coordinates and its inverse are polynomial. This gives another finite adjoint construction, using just the [two cuts on words](2026-12-12-130944-cutting-words-gives-finite-adjoints-for-changing-generators-and-splitting-vertices.md). It needs neither a graph resolution of a quasi-inverse nor a correction by an auxiliary algebra.

The reason is a useful general fact about nonpositive dg presentations. In a relative presentation **first exchange every new generator of degree zero for one of degree −2**. This costs only a free pair. Every new generator is then in strictly negative degree. In the differential, any nonlinear expression in the new variables uses variables strictly closer to degree zero than the linear part. Consequently diagonalizing the ordinary derivative by elementary operations suffices to change the actual free presentation.

## 1. Stable polynomial coordinates

A presentation here is a graded free path category with finitely many vertices and generators in nonpositive degrees, with differential given by paths. Use cohomological degrees and left modules. All formulas can be taken over a field or over the integers. Let f:Q → S be a dg substitution fixing the vertices and inducing an isomorphism on H⁰.

For a presentation use the derivative complex over its ordinary ring H⁰. The generators are the letters, in their own degrees. Apply the universal derivation to each differential and reduce both coefficient words to H⁰. This gives a complex of free bimodule generators at vertex pairs. The derivative of f is a comparison over the common ordinary ring. Assume the cone passes the following test.

* Allow adding identity disks, signs, permutations, elementary shears and basis changes given by an isomorphism on a single side at a fixed opposite vertex. Require a reduction to identity disks.

Equivalently one may use the diagonal resolution including vertex symbols and shifting letter symbols down a degree. The vertex terms give identity disks in the cone. We recall the elementary [rules for this test](2026-12-12-140102-finite-path-lists-give-the-integral-adjunction-on-42-vertices.md#3-checking-the-ordinary-test-after-expanding-vertices) when using it below. In the effective version give the ordinary inverse, matrix reductions and identities as expressions modulo the defining relations.

A **right equation** is an addition of two rows of generators with

    dY = 0,                  dH = Y A,                                    (1)

where A is a closed degree-zero matrix over the previous presentation, invertible in H⁰. An opposite, or left, equation has two columns and dH = A Y. Use compatible vertex lists. All entries of Y in a group have a common degree, and H is one degree lower. Identity disks are allowed on either side.

**Theorem.** There is a presentation T with two polynomial coordinate systems

    T ≅ S with left equations,               T ≅ Q with right equations.     (2)

On each side all the matrices can be taken over the original presentation on that side. The composite Q → T → S, including the original Q letters on the right of (2) and killing the extra letters on the left, is exactly f. All changes use finite formulas.

In particular, on any two weighted windows of Q and S the restriction of proper S-modules along f is realized on repeated modules by a finite right adjoint, with its left adjoint returning the objects by the counit. To see this, extend the S-module to T by zero. Adjoining the left equations is the opposite and dual of forgetting right equations, so gives this extension as a right adjoint on the indicated modules. Apply the polynomial isomorphism and forget the right equations. Use [the two word cuts](2026-12-12-130944-cutting-words-gives-finite-adjoints-for-changing-generators-and-splitting-vertices.md#polynomial-changes-of-letters) for the isomorphism and the [terminal pair calculation](2026-12-12-130944-cutting-words-gives-finite-adjoints-for-changing-generators-and-splitting-vertices.md#adjoining-a-solution-of-a-right-matrix-equation) for the equations. All their matrices act by homotopy equivalences. Heights for an isomorphism need only contain each letter of the other presentation in its own coordinates. One can change heights on either side by the identity substitution. The argument works on every field fiber of the integral data.

## 2. Exchanging degree zero for degree −2

Use the free cylinder R on Q, S and one generator s a of degree |a|−1 per Q-letter, with

    d(s a) = f(a) − a − s(da),         s(uv) = s(u)v + (−1)^|u| f(u)s(v).

The Leibniz rule gives d s + s d = f − id on the Q copy. Over S this is already a polynomial change from identity disks. Replace every Q-letter a by d(s a), in order of decreasing degree. The coefficient of a is −1 and the rest uses S or previous pairs. The projection π:R → S with π(a) = f(a), π(s a) = 0 kills those disks. It induces an isomorphism on H⁰, so Q → R does too.

Work now over Q. Call generators outside Q new. The relative derivative, keeping only symbols of the new generators, is the comparison cone in §1. Indeed the S letters contribute their own derivative and the s a give the derivative of f(a) minus the suspension of the derivative of da. Thus this relative complex passes the disk test.

For every new degree-zero y choose a word combination q in Q and v in R of degree −1 with dv = y−q. These are supplied by the ordinary inverse and relations, since R is nonpositive. More explicitly π(y−q) is a boundary by the supplied identities. Lift its primitive into S in the cylinder. The remaining error is in the span of words containing identity-disk letters over S, contracted on the first such letter. Put z = y−q. Adjoin a free pair a,b in degrees −1,−2 with db = a and da = 0. Change a to t = a+v, so

    dt = z,                 db = t−v.                                  (3)

Do this simultaneously for all y. In particular v uses none of the newly adjoined pairs. These are polynomial changes with polynomial inverses.

Split off the free pairs t,z from **all** other differentials. For precision, process the other generators by decreasing degree, placing the b's after the degree −1 group. At a generator c let q_c be its current differential with t,z set to zero. Then dc−q_c is a cycle in the span of words containing these pairs. Indeed all earlier generators except t,z now have pair-free differentials. The span contracts by applying z ↦ t, t ↦ 0 to the first occurrence of a pair letter in word order, with the tensor sign. Subtract the resulting primitive from c. This is an invertible triangular change and gives dc = q_c in the changed coordinates. The construction terminates with the free pairs split off. The remaining relative presentation has strictly negative new generators, including the b's. Keep the split pairs aside.

The test on the remaining relative derivative persists. Adding the pairs is stabilization. Translation of y by an old word has identity relative derivative. In (3) the change on a is a shear into the previous symbols. The other triangular changes give shears as well. The split pairs give identity disks and can be added back in the test. These assertions use only the ordinary comparison, so arbitrary terms of higher word length in the changes cause no problem.

## 3. Putting the differential in pairs

Reduce the remaining ordinary relative complex by the test. We can use only elementary changes, signs and permutations if we allow isolated disks carrying an isomorphism on a single side at the end. Indeed for a one-sided basis change U put the inverse change on the matching end of a new identity disk, leaving its other end fixed. Up to signs and permutation the combined matrix is elementary. Three successive shears, alternately upper, lower and upper with entries U, −U⁻¹, U, give the antidiagonal with entries U,−U⁻¹. This also works for isomorphisms of different vertex lists. Park the new disk after this operation. We can assume that all stabilizing disks are in negative degrees. One can see this directly by splitting off the first differential of a contractible complex by shears and a disk in the next two degrees, continuing until a single final isomorphism remains. For a complex ending in degree −1 the last such stabilization ends in degree −1. Its final isomorphism becomes elementary and one-sided after adding identities by the disk test, as in the [even-to-odd criterion](2026-12-12-140102-finite-path-lists-give-the-integral-adjunction-on-42-vertices.md#3-checking-the-ordinary-test-after-expanding-vertices). Stabilizing a basis change can likewise put the other end of the extra disk in the next lower degree.

Each elementary shear lifts to a polynomial change of the new letters in a single degree. Lift its two coefficient words in degree zero over Q and use the same shear. Its inverse changes the sign. There are no other new letters of degree zero. In the differential of a generator of degree j, the terms involving new letters of degree j+1 are therefore **linear**, with coefficients in degree zero of Q. All other terms use only old letters and new letters of degree strictly greater than j+1.

Choose degree-zero representatives of each isolated disk matrix on its indicated side. The actual coefficients in the linear part just described differ from these matrices, or from zero on all other entries, by degree-zero boundaries on the two sides. Indeed the degree-zero quotient of the tensor of the two nonpositive rings is the tensor of the ordinary quotients. Each difference is the differential of an explicit coefficient of degree −1. Add the corresponding signed correction to the degree-j generator, using that coefficient on a degree-(j+1) letter. The differential then has the required adjacent component exactly. Terms produced by differentiating the letter in the correction use only shallower generators. These changes are strictly triangular by degree and leave all other adjacent components unchanged.

Consequently the remaining generators form pairs. Order them by decreasing degree of their upper member Y. In the right case they have the form

    dY = u,                       dH = Y A + v,                          (4)

where A is over Q and u,v are in the algebra on Q and **earlier pairs**. To verify the assertion about earlier pairs, a term in dH outside the displayed linear part uses new letters of degree greater than |Y|. Each belongs to a pair with upper degree greater than |Y|. The same holds for dY except for possible linear entries in degree |Y|+1, which are already zero. The left case has A Y instead.

One can center each pair without changing any preceding generator. In (4) find earlier expressions y,h with

    dy = u,                       dh = y A + v.

In fact du = 0 and dv = −u A. Thus the two equations are a boundary problem in the cone of multiplication by A on rows in the earlier algebra. It contracts since the degree-zero inverse modulo relations has homotopies on both sides already in Q. Explicitly if A B = 1+dP and B A = 1+dQ₁, take

    y₀ = −v B + (−1)^(|u|+1) u P,        r = y₀ A + v,
    y = y₀ − r B,                        h = (−1)^(|r|+1) r Q₁.

Here dy₀ = u and dr = 0, so dh = r(1−B A) = y A + v. The opposite prescription gives the left case. Replace Y,H by Y−y,H−h. This proves (1) for all pairs. The identity disks put aside in §2 can now rejoin them.

At this stage we have an actual polynomial isomorphism

    S with identity disks  ≅  Q with right and left equations.            (5)

It fixes the initially specified inclusion of Q into R on the right and the initial projection π on the left, where π is extended by zero on every free stabilization pair. All changes on the Q side fixed Q.

## 4. Moving every left equation across (5)

For a left equation dH = A Y choose B inverse to A modulo the ordinary relations of Q. On the S side add a left equation with coefficient f(B). Across (5) change its coefficient to B. This is a triangular change, since f(B)−B = d(s B) in the cylinder and the upper letters are closed. The two left equations on the right of (5) now have coefficient diag(A,B). Modulo boundaries this is a product of the three shears above with a signed permutation. Lift that product to a strictly invertible polynomial matrix V over Q. Its difference from diag(A,B) is a boundary dP. Add P times the upper column to the lower column, and use V times the upper column as the new upper column. The result is an identity disk. Repeat for each left group.

On the left of (5) all added equations are now over S. On the right all are over Q and right-handed, counting identity disks either way. Projection back to S still has value f on the specified Q. This is (2).

## 5. A relative version for additional arrows

Here is a version that permits the [arrows inside one square](2026-12-12-141425-a-signed-orbit-inside-one-square.md). In each presentation distinguish ordinary old data of the nonpositive kind above, called count zero. Allow further letters of count one in any degrees, with differential preserving or decreasing total count. Require a substitution preserving the filtration by count. On the associated graded subtract a sufficiently large even multiple of count from degrees to make all count-one letters strictly negative. Assume the H⁰ isomorphism there and the disk test separately on the two generator counts in the ordinary derivative. These are meaningful since coefficients of positive count project to zero in the regraded ordinary calculation.

The same conclusion (2) holds in the **original** grading. The proof is short. Order new generators first by count, zero before one, then by decreasing original degree. In the cylinder use the same count for s a as for a. The exchange (3) takes place in count zero. When clearing its pairs the first-occurrence contraction preserves count. For the second block any term of lower count uses only the first block and the old presentation. A term in the differential of a count-one generator containing a new count-one generator has all remaining coefficients in count zero. Hence its highest adjacent part is linear over degree zero of the old count-zero presentation, exactly as in §3. More precisely all new count-zero letters now have strictly negative degrees, so none can occur beside a count-one letter in this adjacent part. Use the two disk tests separately. Within the second block the regrading just shifts the entire linear matrix by an even constant. Shifts can be reversed on its stabilizing pairs. The corrections, centering and transfer of left equations now work in order of the two blocks. The inverse matrices and relations used in them are all from count zero. This establishes the assertion without ever changing the grading of the actual dg map.

## 6. The full insertion

Use first the [unlayered signed substitution](2026-12-12-133009-a-finite-field-arc-construction-using-only-words-derivatives-and-finite-cones.md#5-taking-one-finite-step-and-returning). Its target S has six types, two for a leaf and four for the square. Its source Q is the same presentation with the two deletion tests inverted in the leaf and on every slice. Use free inverse blocks throughout. The substitution sends a state B to B ⊕ E with root E fixed, and uses the product of these changes on the square. There is also the four-type version using only the folded square with (1) and (2) of the [single-square construction](2026-12-12-141425-a-signed-orbit-inside-one-square.md#3-the-two-substitutions). Use §5 in that case, giving count one to just its added arrows. The insertion there uses the same folded w and comparison on the two slices. In either case the marked maps are computed by the symbol diagonal before repetition, and the repeated marks have the same maps by the two-column resolution of a window.

We spell out how the hypotheses here apply to the substitution.

1. In H⁰, using the regraded associated graded in the four-type version, the two [ordinary deletion tests](2026-12-12-133009-a-finite-field-arc-construction-using-only-words-derivatives-and-finite-cones.md#2-the-two-ordinary-calculations-for-insertion) give full faithfulness on the indicated sums. The required splitting uses the root first, then the two single states, then removes the joint root and the two single states from the double state. Use the [change of vertex list](2026-12-12-132203-a-finite-adjoint-pair-from-a-substitution-and-its-ordinary-derivative.md#changing-the-list-of-vertices) for each split. It adjoins three named generators with defining pairs, then passes from a freely presented inclusion i and retraction p with dη = pi−1 to their matrix entries at the two summands. All defining and splitting letters can have count zero. The factorization on dg maps fixes the old substitution when summed back into the original matrix entries. The [split word calculation](2026-12-12-130944-cutting-words-gives-finite-adjoints-for-changing-generators-and-splitting-vertices.md#splitting-a-vertex-into-two-summands) realizes each of these steps on finite windows in both directions.
2. The derivative test can be checked before these changes on the diagonal resolutions, with the source vertices expanded. On the leaf the [four root differences](2026-12-12-111932-one-commutator-compares-the-lengths-over-every-field.md#the-same-four-root-entries-split-the-relative-complex) and the remaining unitriangular block give elementary changes and basis changes on one side. The inverse blocks have one-sided pivots. On the square the comparison is the tensor of the two leaf comparisons with one identity slot removed, by the [tensor derivative](2026-12-12-133009-a-finite-field-arc-construction-using-only-words-derivatives-and-finite-cones.md#3-the-punctured-square-and-its-derivative). On the added terms the comparison uses the leaf matrix and its exchanged inverse dual, together with root identities. These are the separate tests of [the count calculation](2026-12-12-141425-a-signed-orbit-inside-one-square.md#4-counting-the-added-arrows). The same calculation applies to the six-type crossing, where the letter degrees are already strictly negative. All extra terms between successive pieces split by triangular operations on their comparison cones.
3. The test passes to the substitution after splitting. Indeed defining pairs give identity disks. On the vertex and retraction terms of a split the extra three entries of a basis change on the split vertex pivot on the two entries of δi and the complementary entry of δp. The remaining entry pivots on δ(pi−1). All other symbols compare by their own entries. Thus each preceding comparison passes the test. The cone rule for a composite follows by forming the cone of the map cone(a) → cone(ba) with entries identity and b. Splitting the common identity disk leaves cone(b), while splitting the attachment between the two contractible cones gives their direct sum up to shift. The [elementary disk criterion](2026-12-12-140102-finite-path-lists-give-the-integral-adjunction-on-42-vertices.md#3-checking-the-ordinary-test-after-expanding-vertices) allows cancellation of either admissible summand. After the vertex changes the remaining lists agree and the comparison on vertex terms is the identity. Removing that disk gives the derivative test of §1, count by count when needed.

This proves a factorization of the entire insertion. Forgetting the deletion inverses at the end is itself two successive sets of right equations with old terms, by the [inverse block calculation](2026-12-12-130944-cutting-words-gives-finite-adjoints-for-changing-generators-and-splitting-vertices.md#matrix-inversion-and-both-directions-of-travel). Their inverses are needed on the successor marks only. Thus we obtain a returning adjoint on a finite directed weighted window with no auxiliary factor. Take the height of the starting and ending window equal and large enough for the original letters. The construction gives (3) of the [one-square proof](2026-12-12-141425-a-signed-orbit-inside-one-square.md#2-one-change-to-a-differential) on the marks in the four-type version. For clarity, in the folded version take w to be the differential of the omitted mixed letter on the folded square, which is fixed by insertion. The same argument applies with t the identity. The unlayered category need not be directed, since it is only used for the symbol calculation and the signed substitution. Directedness holds on the windows.

All formulas use integral relations. For the finite word spans one can take their integral direct decompositions in the [word proof](2026-12-12-132203-a-finite-adjoint-pair-from-a-substitution-and-its-ordinary-derivative.md#uniform-formulas-and-their-scope). Finite directed resolutions implement the compositions and the [ordinary line](2026-12-12-113513-one-line-realizes-both-a-dg-algebra-and-its-successor.md) gives a single ordinary algebra and module over the integers giving an ARC counterexample over every field. The presentation theorem simplifies the required adjoint operations. The number of words in full windows can still be large.
