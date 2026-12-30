# Cutting off one fibre of an orbit by clearing denominators

Date: 2026-12-25T11:34:14+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Here is a finite lifting argument for a family with an automorphism.
There is only one open subset. The kernel we need on it is just the
identity. We will obtain it by finite cones, lifting maps by
multiplying by powers of a single linear form. This avoids comparing
the restrictions of a possibly infinite bimodule in two variables.

Use left modules over a field k. All tensors and Hom are derived,
unless specifying a complex. Use cochain grading. A perfect object
is one built from finite projective cells by cones, shifts and
summands. Write thick for that closure and D for k-duality.

## The criterion

Let X be projective space of dimension r−1 and B a sheaf of directed
dg algebras with n ordered vertices. The diagonal entries are O_X
and the entries in the forward direction are bounded complexes of
vector bundles which are finite sums of line bundles in each degree.
There are no backwards entries. Let 𝒞 be the thick closure of
the B e_i(a), the vertex projectives twisted by the line bundles
O_X(a), for all integers a. Use the enhanced category of complexes.
Let T be an enhanced exact autoequivalence of 𝒞. Assume the following.

* E is a perfect complex at a k-point x₀, meaning the pushforward
  of a perfect complex over the fibre B(x₀). Some vertex of E gives
  k up to shift. Each TⁱE, i>0, is similarly at a point x_i.
* A hyperplane t=0 contains x₀ and none of the x_i for i>0.
  Write U for t≠0.
* There are perfect right B-complexes D_a with D_a ⊗_B E=0
  whose restrictions generate all the right vertex projectives on U
  by thick closure. Tensors here are sheaf tensors over B.

Then we get an ordinary finite-dimensional k-algebra with a
one-dimensional injective simple of infinite grade. More specifically
on the product with a fixed three-vertex diagram we obtain a perfect
kernel acting as zero on the initial marked object and as the identity
on **everything over U**, with the same identity for its right adjoint
over U. Taking one inverse step after this kernel gives the adjunction
before the square-zero extension. The directed dg algebra at this
stage has 3nr vertices. No size assertion about the final algebra
is implicit.

## 1. Why the calculation is finite

Here and below relative bimodules have both actions over O_X. In
particular a kernel acts by tensor at the same parameter. Use the
analogous twisted vertex generators for right modules and relative
bimodules. We recall the elementary projective-space calculations we
need.

* Just r consecutive twists of each generator suffice. The Koszul
  complex of the r coordinates, tensored by any twist, expresses
  either extreme twist by the others. It is exact since locally one
  coordinate is a unit. The Koszul complex of r−1 independent
  coordinates cutting out a point shows that pushed-forward fibre
  projectives, hence E and the other point objects, belong to 𝒞.
  In a chart through the point these coordinates are polynomial
  variables and the complex resolves the residue field.
* For the twists 0,…,r−1 the endomorphisms of their sum have finite
  total cohomology and, within each vertex, are directed by increasing
  twist with scalar diagonal. In fact O_X(b) has finite total
  cohomology, zero for −r<b<0, and just k for b=0. To see this use
  the usual coordinate affine cover. For a Laurent monomial of total
  degree b the Čech terms correspond to nonempty subsets of the
  coordinates containing the indices with negative exponents. If
  that set of indices is nonempty and proper, adjoining or deleting
  one remaining index contracts the complex. With no negative indices
  only degree zero survives, and with all negative only the top
  Čech degree. There are finitely many monomials in those two cases.
  The same calculation with the bounded entries gives finiteness
  between any generators.
* A map between restrictions of two such perfect complexes K,L to
  U is represented by a global map K→L(m) for some m≥0, after
  identifying O_X(m) with O_U by tᵐ on U. More precisely the colimit
  of the graded Hom groups for these twists, with transition t, is
  the graded Hom on U. For vertex pairs this is ordinary localization
  of the entries. On each chart in the Čech calculation trivialize
  O(1) and take the colimit by multiplication by the local equation
  for t. This computes the sections on the intersection with U.
  Filtered colimits are exact and there are finitely many terms.
  Pass to cones and summands in each argument. This proves the
  assertion for relative bimodules as well.

The ordering first by vertex (with the appropriate direction for
projectives) and then by twist gives a finite directed model. Indeed
take derived Hom on the generators, keep just scalar identities on
the diagonals and omit the acyclic reverse entries. This dg
subcategory is quasi-fully faithful. The generators identify their
thick closure with perfect modules over the opposite of their
endomorphism algebra, first on representables and then on cones and
summands. Shifting the generators successively if necessary puts
every forward cohomology in nonpositive degrees. This gives a proper
connective model. The identity kernel is perfect over the relative
enveloping algebra by the finite relative normalized bar resolution
over the vertices. Its terms are vertex pairs tensored with strings
of strictly forward entries and there are no strings of length n.
The same argument over k works for the finite directed model. Thus
there proper modules, including proper bimodules, are perfect.

## 2. The three vertices

Use the [three-vertex diagram](../../representation-at-infinity/notes/2026-12-24-103701-losing-the-first-representation-produces-ordinary-counterexamples.md#2-three-extra-vertices)
W from the earlier lifting argument. We recall it because this
time only the right tests are needed. The arrows are

    0 → 1     ℓ, x, y of degrees 0,1,−1,
    1 → 2     m, a of degrees 0,0,                 ax=0.

Take the marked module Z with k v₀ ⊕ k v₁ at every vertex in
degrees 0,1 respectively. The links ℓ,m are identities, x takes
v₀ to v₁, y takes v₁ to v₀, and a projects to v₀. Other basis
images of x and y are zero.

Write P_i=e_i W. The two cones of the links between these right
projectives vanish on Z. So does the twisted complex which evaluates
on a left module N as

    N₀ ⊕ N₁ ⊕ N₂[−1],          differential
    ( d₀       0       0 )
    ( x        d₁      0 )
    ( (m−a)ℓ   a     −d₂ ).

The square is zero by ax=0, and on Z the three pairs of basis
vectors cancel. The three test classes span the projective lattice:
the links identify the three classes, and the last test has
class P₀+P₁−P₂. We will use precisely this addition rule.

## 3. Lifting the identity

Put C=B⊗ₖW and X₀=E⊠Z. Call a perfect relative C-bimodule on U
liftable if it is the restriction of a perfect relative C-bimodule
K on X with K⊗_C X₀=0. Use only finite sums, shifts and cones
in the lifting procedure below.

Liftable objects are closed under cones of **all** maps between
them. Clear the denominator as in §1. The twist of the target
still kills X₀. In particular the liftable objects form a full
triangulated subcategory 𝒜. Every vertex pair over U is a summand
of an object of 𝒜. Indeed fix an output projective, and for the
input use the D_a with any right vertex projective of W. These
products lift and their thick closure contains every such pair
by hypothesis. The summands of a triangulated subcategory are
closed under cones, by extending a map by zero on complementary
summands. The assertion follows.

Here are the details that remove the need to lift summands. If V
is any object of this thick closure, then V⊕V[1] is liftable, by
taking the cone of the complementary projector on a liftable sum.
Modulo adding liftable summands on either side, direct sum classes
therefore form an abelian group. The class of a shift is its
negative. A zero class means the object itself lifts, by taking
the cone of the inclusion of the added summand. A triangle
A→B'→D'→A[1] gives [B']=[A]+[D']. Indeed the cone of

    D' ⊕ D'[1] → A[1] ⊕ A[2]

with the connecting map on the first terms and zero on the others
is B'[1]⊕A[2]⊕D'[2], hence liftable. This proves the rule directly.

Fix now an output vertex and a right vertex of B. For the right
W-entry insert each of the three tests of §2. All these products
lift because they vanish on Z. By the addition rule all three
corresponding vertex pairs have zero class. This works for every
output and input, so **each vertex pair lifts**. The relative
diagonal C|_U now lifts by its bar resolution in §1. The coefficients
there are built from the restrictions of twists of O_X, trivial
on U. Denote the resulting global kernel by K.

Both K⊗_C− and its right adjoint restrict to the identity on U.
Indeed the right adjoint uses the relative left-module dual of
K, which commutes with restriction and is perfect, as is seen on
vertex pairs. For the latter claim, the dual of a vertex projective
over O_X is a finite complex of bundles resolved on the other
side by the same finite bar resolution. The unit and counit
restrict to the standard ones for the identity. For complexes
supported at points of U these statements hold globally since
the kernels act over X and the assertion can be checked locally.

## 4. The orbit and the output

On the product category extend T trivially in the W variable.
This can be done by exterior product of its bimodule with the
identity. Put A=K⊗_C− and

    G = (T⁻¹ ⊠ 1) A,           F = Aᴿ (T ⊠ 1),
    X_i = Tⁱ E ⊠ Z.

Then G is left adjoint to F, G X₀=0 and

    F X_i ≃ X_{i+1},                    G F X_i → X_i invertible

by §3 since the test after T lies over U. The product model of
§1 has 3nr vertices. The kernels, read on the generators with
their commuting actions, give proper bimodules in that model
and act by tensor, as is checked on the generators and then on
their thick closure. Shift F by a common large integer h to
make its kernel connective. Shift G by −h and X_i by ih. This
leaves X₀ unchanged. By [dimension shifting](2026-12-25-113249-a-single-comparison-removes-self-extensions-and-keeps-the-source.md#1-the-regular-dual-by-dimension-shifting)
the inflation M of X₀ over the square-zero extension Q has
infinite grade.

We include how to read the line needed in [the single comparison](2026-12-25-113249-a-single-comparison-removes-self-extensions-and-keeps-the-source.md#2-one-comparison-for-all-self-maps).
Take the right test evaluating the given vertex of E with a
compensating shift. In the W factor use just the first two
terms of the last test in §2 with lower off-diagonal differential
x. Give it the commuting left action of D₀=k[ε]/(ε²), |ε|=−1,
by y in that same off-diagonal position. Both composites with
the added differential are zero. On Z one pair cancels, and
ε takes the remaining v₁ to the remaining v₀. After shifting,
this is the free D₀-module. Transport the product test to the
finite model and induce it on the right to Q. This gives a
proper left D₀, right Q bimodule L with

    L ⊗_Q M ≃ D₀    as left D₀-modules.

The test before induction is perfect on the right and Q is proper.
Take R=Q⊗D₀ᵒᵖ and M'=M⊠k for the augmentation of D₀. Then
L⊗_R M'≃k by associativity. M' still has infinite grade by the
external Hom formula. The single comparison and the preserved
source give the claimed ordinary injective simple. All proofs in
the cited thread notes have status proved/agent.
