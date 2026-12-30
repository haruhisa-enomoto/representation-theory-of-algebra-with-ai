# Lifting the opposite family by ordinary module quotients

Date: 2026-12-29T09:04:04+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Here is a shorter replacement for the [lift of the splitting family](2026-12-27-190605-two-choices-beyond-the-objects-forced-by-zero.md#1-lifting-a-family-from-the-homotopy-category).
It uses only quotients of finite modules and their minimal presentations.
In particular it requires no choice of additional components on the
objects forced by zero. Compare the [submodule test and the exact case](2026-12-29-033514-ordinary-submodule-tests-for-the-two-term-category.md).

Let C be idempotent complete and extriangulated, Hom-finite over a
commutative Artinian ring, with enough projectives. Let T be finite
and closed under deflation targets. Write Z=Q(0), Z′=S(0) for the
objects forced by deflations from zero and inflations into zero,
and A=T/[Z]. Put W=D C(p,−)|T, where p is a projective deflating
onto a generator of T and D is Artin duality. Use covariant modules
for quotients and regard W as a contravariant A-module.

More generally the same proof works with any finite W on T
for which W(f) injective detects deflations in both directions.
Such W vanishes exactly on Z by testing 0→a. See the
[local form of the counting theorem](2026-12-29-093306-one-finite-count-without-ambient-ar-serre-duality.md).

## The module attached to an inflation

For a conflation X ─i→ a ─f→ b with a,b in T put

    N(i) = im(C(a,−)|T → C(X,−)|T) = coker T(f,−).

Let X(T) consist of these modules vanishing on Z. Equivalently
take all finite covariant modules on A whose minimal projective
presentation A(b,−)→A(a,−) has differential induced by a map d:a→b
with W(d) injective. Indeed a map in T is a deflation exactly
when W sends it to an injection, by [projective lifting and cancellation](2026-12-29-081457-both-approximations-to-a-hull-from-one-module-category.md).
For a module vanishing on Z the minimal presentation over T
reduces to the minimal one over A. The generator term T(a,−)
has no summand on Z. Its kernel reduces by quotienting out
the maps through Z, exactly the trace of its values on Z. Both projective
covers remain covers on the surviving vertices since this trace
lies in the module radical there. Conversely a general presentation
over T reduces to one over A, and removing identities and zero
relation terms preserves the injection test. These observations
give the equivalence in both directions because W vanishes on Z.

For N in X(T) let K(N) be the first term of a conflation given by
its minimal projective presentation over T. This is well defined
up to isomorphism and additive. Every conflation as above with
N(i)=N satisfies

    X ≅ K(N) ⊕ z′,       z′ in Z′.

Indeed a presentation differs from the minimal one by identities
and zero relation terms. A zero target component of a deflation
lies in Z, giving a first term in Z′. The module N embeds in
C(K(N),−)|T, so K(N) is nonzero for N nonzero.

**Proposition.** The inflation sources into K(N), allowing summands
from Z′, are exactly

    K(M) ⊕ z′,      M in X(T) a quotient of N,      z′ in Z′.

For an inflation u:Y→K(N) compose with i and complete. The new
third term lies in T by deflation closure. Thus N(iu) is the
image of N under precomposition by u, and Y has the indicated
form. Conversely lift N→M to minimal presentations. On the
projective covers the lift is a split epimorphism since it is
onto modulo the radical. Hence the corresponding map a_M→a_N
is split monic. Complete the square of deflations. The induced
map K(M)→K(N) is an inflation since its composite into a_N is,
by cancellation. Summands from Z′ can always be added by direct
sum with an inflation into zero.

## Every subset

Suppose Nᵢ are distinct indecomposables of X(T) such that for
every finite sum N of them, each quotient M of N in X(T) is
isomorphic to a subsum, counting multiplicities. Put Xᵢ=K(Nᵢ).
Then every subset of the Xᵢ together with Z′ is inflation-closed
by the proposition. To allow targets in Z′ compose with the
projection killing them, itself an inflation.

Each Xᵢ is indecomposable. Some summand inclusion yields nonzero
image of Nᵢ by precomposition. Thus that summand contains Xᵢ.
For repeated Xᵢ=Xⱼ=X put Nᵢ,Nⱼ inside C(X,−)|T. Applying the
proposition to the diagonal gives Nᵢ+Nⱼ. This nonzero module is
isomorphic to just one of them, since otherwise X would contain
two copies of itself. Hence the submodules are comparable by
length, with equality only for equal indices. Finite length gives
finite fibers. As Z′ is finite by [partial suspension](2026-12-27-165731-closed-singletons-and-simple-objects.md),
an infinite list gives equally many distinct types outside Z′.

## Application to the finite-count problem

Over an algebraically closed field, under the hypotheses of
[the finite-count theorem](2026-12-29-080151-one-finite-count-gives-the-hull-preserving-bijection.md),
suppose the hull of T is not functorially finite. By
[direct approximation](2026-12-29-081457-both-approximations-to-a-hull-from-one-module-category.md),
the left Hom-perpendicular of W over A fails to be functorially
finite. The module W is sincere because C(p,a)=0 for a in T
forces a deflation 0→a by cancellation. Thus
[the tensor theorem by lifting projections](2026-12-29-091509-splitting-all-quotients-of-generic-powers-by-lifting-projections.md)
gives exactly the family of modules
required above. This proves Fact 2, including for nonmonic
inflations. The dual follows by working in the opposite category.

For comparison, over a local Artinian base any [splitting family](2026-12-29-081457-splitting-on-all-sums-by-generic-matrices-and-a-trace.md)
of differentials over A gives such Nᵢ by taking the covariant
cokernels. Radical complexes passing W are minimal presentations,
since a redundant relation would violate sincerity of W. For
a quotient, lift to minimal presentations over A as before.
The map of two-term complexes from the quotient presentation
to the original has split monic negative component. Hence its
cone is two-term, and passes W by the Hom sequence. Splitting
makes the quotient presentation a subsum, as required. This
last argument works over the Artinian base after [lifting
differentials through the central radical](2026-12-27-192051-descent-of-splitting-families-and-the-two-choice-count.md#5-passing-through-the-central-radical).
