# A functional on degree −2 maps classifies the lifts of a resolution

Date: 2026-12-24T14:38:00+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Use A,W,V,R,c,T and the two coefficients a,b from the
[one extra vertex construction](2026-12-24-142656-one-extra-vertex-for-the-four-tests-of-total-acyclicity.md).
In particular V=DA⊕DW on the right, R is symmetric and
eRe=A⋉DA with e=1−c. We classify every finite module for
which the forward growth coefficient a vanishes. There is
also a description of those with both coefficients zero.
Use complexes with cohomological indices so the relevant
infinite tail runs to the left.

## 1. A category of pairs

Write ℰ for the full subcategory of D_sg(A) represented by
bounded finite X with

    RHom_A(X,A⊕W) bounded,  equivalently V ⊗ᴸ_A X bounded.            (1)

Here D_sg is the bounded finite derived category modulo
bounded projective complexes. Condition (1) is invariant under
maps with perfect cone. The subcategory is thick and Hom-finite
by [the stable map formula](2026-12-24-134025-isolating-one-injective-simple-and-every-term-of-its-resolution.md#2-maps-in-the-singularity-category).
Write H^j(X,Y)=Hom_ℰ(X,Y[j]). Form the following additive
category of pairs. Its objects and maps are

    (X,ξ),               ξ∈D H^{−2}(X,X),
    f:(X,ξ)→(Y,η),       f∈H⁰(X,Y),
    η(f[−2] h) = ξ(h f)       for every h:Y→X[−2].                    (2)

D denotes duality over the field. Use ordinary composition.
The functional on a direct sum uses the diagonal blocks and
is zero on the other two blocks.

Let 𝒲⁺ be the full subcategory a=0 of the stable category
of finite left R-modules. It is thick since this is eventual
vanishing of the positive extensions to T. Then

* There is a full essentially surjective functor from 𝒲⁺
  to (2) with square-zero kernel ideal, detecting isomorphisms.
  Thus (2) classifies the objects, including their direct
  sums and indecomposables. The first component is an exact
  functor to ℰ given by derived reduction A ⊗ᴸ_R − modulo
  perfects, killing only zero objects. The lift taking ξ=0
  has a functorial choice on ℰ using derived induction.
* For M,N with data as in (2), set B^j(X,Y)=D H^{−j−1}(Y,X).
  The stable maps in all degrees fit into a long exact sequence

      ⋯ → B^j(X,Y) → Hom(M,N[j]) → H^j(X,Y)
                     → B^{j+1}(X,Y) → ⋯ .                             (3)

  The connecting map for j=0 tests (2), and §4 gives it in
  every degree. In particular when both functionals vanish
  the stable maps split naturally as H^j⊕B^j.
* The objects with a=b=0 are exactly the pairs where X is
  a cycle of a complete minimal complex of finite projectives
  satisfying all three exactness conditions L, DA⊗_A L,
  DW⊗_A L. This condition on X is taken up to isomorphism in
  ℰ and allows zero. There is **no further condition on ξ**.
  The classification for b=0 alone is the opposite one on
  the right with DW, by duality.

The formula for the maps of pairs uses only degree zero.
In particular the assertion about a quotient with square-zero
kernel does not assert that this quotient has the same triangles.

## 2. Complexes on a tail

For bounded-above complexes L,L' of finite projectives with
bounded homology, write C_p(L,L') for the ordinary product
mapping complex over A, C_f for its subcomplex of finite
support and C=C_p/C_f. A cochain in C is a germ of matrices
at the negative end. Its differential in degree j is
d' f−(−1)^j f d. Its cohomology is H^j(X,Y) in the singularity
category, X,Y represented by L,L'. Recall that a cocycle on
the tail is represented by a map of common brutal truncations
after shifting the target. Projection to the truncation
has perfect cone. Conversely a homotopy equivalence modulo
bounded complexes is invertible on tails by a contraction of
its cone there. More precisely a denominator whose cone is
homotopy equivalent to a bounded complex has such a contraction.
A tail homotopy makes the map of truncations homotopic to
one supported in the last degree, which factors through a
projective stalk there. This proves the identification with
maps in the quotient, including composition, as in the
stable map formula above.

Over R this calculates stable maps since R is symmetric:
syzygy is invertible on the stable category, so stabilization
adds no maps or objects. A projective complex for a member of
𝒲⁺ can be chosen minimal, with all sufficiently negative terms
in add(Re). Conversely an exact negative tail with terms in
add(Re) gives a member of 𝒲⁺. It suffices to stop the complex
at a finite place to obtain a bounded-homology representative.
A nonminimal tail causes no problem because maps to T on
those terms are already zero.

Reduce such a tail by A⊗_R − to L. Its exactness sufficiently
far to the left and (1) follow from the c-part and the
filtration of the e-part in
[§3 of the construction](2026-12-24-142656-one-extra-vertex-for-the-four-tests-of-total-acyclicity.md#3-actual-complexes-and-exact-windows).
In each old position identify the original projective with
Re⊗_A L^i, lifting the identity on reduction. This is possible
on sums of indecomposable projectives, or by lifting a basis
of the top and using the nilpotent kernel DA of eRe→A.
Use νL=DA⊗_A L. Then the differential is

    d_L + z_X,         z_X:L→νL of degree 1 on the tail.               (4)

Indeed a matrix between induced projectives is an ordinary
matrix over A and a matrix with entries in DA. Composition
of two matrices of the second kind is zero. Precomposition
by an ordinary matrix is ordinary precomposition, and
postcomposition uses ν. Thus (4) squares to zero exactly
when z_X is a cocycle on the tail.

Let B_p(L,L')=Hom_A^•(L,νL') and define B_f,B by the same
support convention as for C. Changing the lifts of the
identity adds a coboundary to z_X in B(L,L). Conversely
any class in H¹B(L,L) can be used. Equation (4) defines
a differential after removing a finite end and it gives
an exact negative tail by the same two component tests.
This proves existence. Reduction is the exact functor
in §1 since bounded complexes with bounded derived reduction
are preserved by triangles and the reduction of perfects is
perfect. If L represents zero its minimal tail vanishes.
So does the original minimal tail. To obtain the zero-class
lift on objects and arrows use Re⊗ᴸ_A − on representatives
of (1), which takes values in bounded homology and takes
perfects to perfects.

## 3. Tail duality

We prove a natural identification

    H^j B(L,L') ≃ D H^{−1−j} C(L',L).                                (5)

On finite projectives P,Q the trace pairing of
Hom(P,νQ) with Hom(Q,P) is perfect. Indeed for free modules
use the diagonal entries of the product in DA evaluated
at 1 and restrict to summands. Moving an ordinary matrix
past the trace applies ν on the other side. For complexes
use the sum of these traces with sign (−1)^i at term i,
called Str. For a product b h with at least one factor of
finite support this is defined in degree zero and vanishes
on differentials of finite support elements of degree −1.
This follows by canceling the two adjacent contributions,
using the trace identity just given.

Pairing by Str(b h) gives maps of complexes, with dual
differential in degree j given by (−1)^{j+1} times
precomposition by the differential. In the following
diagram the C entries have arguments L',L.

    B_f   →   B_p
     ↓         ↓
    D C_p →   D C_f

The right arrow is an isomorphism, by dualizing a direct
sum. The left arrow is a quasi-isomorphism. Indeed the
opposite pairing gives C_p≃D B_f as complexes, with the
graded bidual sign. The cohomology in each degree of C_p
is finite, being a derived map between bounded finite
complexes. Thus the same holds for B_f and the evaluation
map to its bidual is a quasi-isomorphism. Passing to cones
gives (5), since the cone below is D C shifted by [1].
In particular the degreewise statement uses the algebraic
dual, with no topological choice of a dual of products.

It is useful that naturality holds for **tail** maps of
degree zero. Explicitly the pairing in (5), up to overall
sign which we fix by this formula, is

    (b,h) ↦ Str(d(b̃ h̃)),                                               (6)

for any lifts of the two cocycles, in degrees j and −1−j.
Here d(b̃ h̃) is a matrix of finite support even when
b̃ h̃ itself has infinite support. To see the formula, in
the cone on the top row use the lift (b̃,−d b̃). On the
bottom row extend the functional Str(b̃ −) from C_f to C_p.
Subtract the boundary from this extension in the second
component of the cone. On h̃ the remaining functional is
−Str((d b̃) h̃) + (−1)^{j+1} Str(b̃ d h̃), giving (6) up to
the stated overall sign. The differential on a matrix
product is the graded derivation.

Associativity therefore gives naturality at one end. At
the other end, to move a degree-zero tail map f past the
trace write g=b̃ h̃ of degree −1. The two products compared
are ν(f̃) g and g f̃. The traces of the terms involving dg
agree by cyclicity. The other terms cancel because the
trace of ν(d f̃) g is minus that of g d f̃ by the signs at
adjacent indices, and d f̃ is finitely supported. This
also verifies naturality when upper cuts used for the maps
were different.

## 4. Lifting maps and identifying the two-sided objects

The tail complex of R-maps between (4) and its counterpart
with z_Y is the direct sum C(L,L')⊕B(L,L') as a graded
space. Its differential on (f,b) in degree j is

    (d f,  d b + z_Y f − (−1)^j ν(f) z_X).                            (7)

Thus B is a square-zero ideal and the cohomology sequence
is (3), with connecting map given by the last two terms
of (7). Use (5) to take ξ,η corresponding to the two
classes of z. By (6) in degree 1 the connecting map at
j=0 paired with h is exactly the difference in (2). This
proves fullness and independence of choices, the latter
also by using the identity of a stable object between any
two choices. The maps killing the first component are
represented entirely in B by exactness, hence their pairwise
products vanish. A lift of an isomorphism has a lift of its
inverse on both sides up to square-zero errors, so is
invertible. This also proves the assertion on direct sums
since sums lift and a zero pair comes only from zero.

By [the face description](2026-12-24-135505-two-fixed-points-and-every-orbit-avoiding-one-vertex.md#1-statement),
a=b=0 means avoidance of c on the entire minimal complete
resolution. Reducing this resolution gives the claimed
condition on X. Conversely start with such a complete L
and any functional, using X represented by the upper cut
of L at degree zero with last cokernel the given cycle.
Transport along isomorphisms in ℰ by (2). Every corresponding
cocycle z on the negative tail extends to all degrees. Having
defined z^i, the next component must satisfy

    z^{i+1} d^i = −ν(d^{i+1}) z^i.

The right side kills ker d^i by exactness and the preceding
equation. Extend from im d^i by injectivity of νL^{i+2}.
The resulting (4) is minimal because all added entries
are radical. It is exact on both components by the three
tests. This proves sufficiency for both coefficients to
vanish.

## 5. A dg version for objects lifted from the derived category

Suppose X is represented by a bounded finite complex with
RHom_A(X,A)=0 as well as (1), and let M be its zero-class
lift. Set E=RHom_A(X,X) modeled by C_p(L,L). Then the
stable thick category generated by M is equivalent to

    per(E ⋉ DE[1]),                                                     (8)

using perfect **right** dg modules and the usual graded
dual bimodule and shift signs. The trivial extension has
square-zero second summand. Indeed C_p→C is a quasi-isomorphism
since mapping from X kills perfects and hence inverts all
denominators. The dg endomorphism algebra of the lifted
tail is C⋉B by (7), with z=0. Its pullback E⋉B maps to it
by a quasi-isomorphism. Over E the diagram of §3 is a
diagram of dg bimodules by the graded trace identity, using
the dual actions from the product pairing. More explicitly
the right action on a functional φ is (φ a)(h)=φ(a h),
and (a φ)(h)=(−1)^{|a|(|φ|+|h|)}φ(h a) on homogeneous
elements. These signs are exactly those from moving ν(a)
to the end of the product under Str. The cone argument,
with the projections to B and with D C[1] mapping into
the lower cone, gives a zigzag of quasi-isomorphisms of
E-bimodules between B and DE[1], using D C→D E in the
last step. Each map induces a quasi-isomorphism of trivial
extensions over E.

Finally the category of tails has the usual shifted maps
and cones. Its homotopy category on bounded-homology
representatives over R is the stable category by §2.
The right dg Yoneda functor of the lift is fully faithful
on its shifts, hence on its stable thick closure by triangles
and summands. This closure is idempotent complete since
finite stable modules split idempotents, by removing
projective summands and using the radical factorization
ideal. Thus the image is precisely the perfect category.
The same generator argument for extension of scalars along
each dg quasi-isomorphism proves (8).
