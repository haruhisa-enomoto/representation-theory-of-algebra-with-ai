# How a missing predecessor gives unbounded finite projective dimensions

Date: 2026-12-26T12:44:39+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

There is a distinction between going back one step on a sequence
of modules and knowing what happens when we try to go back from
its first term. This note uses an input for
[Auslander–Reiten from a missing predecessor](2026-12-24-103701-losing-the-first-representation-produces-ordinary-counterexamples.md).
It gives two other consequences of the **input**, by following
the sequence backwards on a square-zero extension. They concern
little finitistic dimension and Auslander's condition on the
vanishing of cohomology. We will obtain the actual finite
projective dimensions, and both ends of an interval of Ext groups
moving away from zero. A Serre dual at the first term lets us do
this even when orthogonality holds only in one direction.

The [projective-line sequence](../../auslander-reiten-counterexample/notes/2026-12-25-160720-one-comparison-on-the-projective-line-over-every-field.md)
used for [symmetric Auslander–Reiten over every field](../../auslander-reiten-counterexample/notes/2026-12-26-120908-two-adjoints-for-a-one-sided-sequence-give-the-symmetric-construction-over-every-field.md)
supplies this stronger input too. There is extra work for the
stopping condition. Sections 4–5 give it, including the two
matrix tests on the six-vertex algebra. The construction of the
inverse here uses compact approximation by existence. It makes
no assertion of a small presentation or of a common integral lift.

Work over a field k. Use left modules, cochain complexes, D for
k-duality and [X,Y] for all graded derived maps. All kernels are
bimodules with derived tensor understood. External tensor over k
is written ⊠. All linked internal inputs have status proved/agent.

## 1. The input and the conclusions

Let B be a finite-dimensional split directed algebra. Take two
fully faithful restrictions u,v from a common derived category
D(S) into D(B), coming from homological dg localizations at
perfect tests. Thus on each side we impose that certain maps
between complexes of evaluations be invertible, or equivalently
that maps from certain perfect complexes vanish in every degree.
We allow an enhanced equivalence identifying the two localized
categories. Suppose we have nonzero finite modules

    N_i = u M_i,             N_{i+1} ≃ v M_i,             i≥0.         (1)

Write vᴸ for extension of scalars, the left adjoint of v.
Assume there is a full subcategory 𝒟, itself specified by the
vanishing of maps from perfect tests in every degree, with

    N₀ ∈ 𝒟,                     vᴸ 𝒟 = 0.                             (2)

In particular [N₀,N_i]=0 for i>0, and [N_j,N_i]=0 for j<i by
full faithfulness. We need no vanishing for j>i. Put

    C=B⊗B,      X_i=N_i⊠N_i,       p=pd_C X₀,
    m=max{j : [X₀,X₀]ʲ ≠ 0}.

**Theorem.** For fixed sufficiently large integers d,b specified
in §3, an ordinary finite-dimensional algebra A has finite modules
H_i for i≥0 and one fixed finite module J such that

    [H_i,H_i]_A = [X₀,X₀]_C,            [H_i,H_j]_A = 0   for i<j,
    pd_A H_i = b + (d+2)i + p,
    [H_i,J]_A = (D[X₀,X₀]_C)[−b] ⊗ (k[−d−1] ⊕ k[−d−2])^{⊗ i}.         (3)

The last equality concerns graded vector spaces, with D reversing
degrees. It gives first and last nonzero degrees b+(d+1)i−m and
b+(d+2)i. In particular the little finitistic dimension is infinite.
Over the opposite algebra the single source DJ has targets DH_i
with Ext eventually zero, but no bound independent of i on the
last nonzero degree. This violates Auslander's condition. If N₀ is
a brick so are all the H_i.

With a perfect right B-module H giving H⊗_B N₀≃k, the same
hypotheses (1)–(2) also give an injective simple of infinite grade
and scalar derived endomorphisms over a further finite algebra,
by the missing-predecessor theorem linked above. This last
construction asks a left and a right adjoint to agree on the
prescribed terms and uses a class-zero auxiliary. For (3) the
freedom to take two shifts makes that step unnecessary.

## 2. Two copies implement a backward step

Put P=u vᴸ, writing also P for its possibly infinite B-bimodule.
For kernels write j for localization only in the input variable,
using the opposite of the localization for v. Thus jP describes P
on v-images. Two facts about P are important.

* jP is compact. Indeed the functor there is u by vᴸv≃1.
  At any output vertex its right module is the perfect dual of
  the corresponding extended vertex projective on the u side,
  transported across the equivalence. This follows by adjunction
  on evaluation. The finite resolution of the output diagonal by
  vertex pairs then gives compactness as a bimodule.
* P is a filtered colimit of perfect B-bimodules annihilating N₀.
  Recall [the argument with the two perpendicular categories](2026-12-24-103701-losing-the-first-representation-produces-ordinary-counterexamples.md#3-the-finite-lifting-step).
  At an output vertex the right module R of P annihilates 𝒟.
  Localize R to R′ by killing the perfect right duals of the tests
  for 𝒟. The cone of R→R′ belongs to the localizing subcategory
  generated by these duals and hence annihilates 𝒟 as well.
  R′ tensored with each left test is zero by perfect duality, so
  D R′ belongs to 𝒟. Then R′⊗_B D R′=0. Adjunction makes the
  evaluation R′→D D R′ zero, forcing R′=0. Restoring the output
  action by the finite diagonal resolution puts P in the localizing
  subcategory generated by output projectives times those right
  tests. A cellular resolution using the generators is exhausted
  by finite pieces. One attaches coproducts of their shifts to
  kill all maps to successive remainders. Compactness makes the
  colimit remainder zero and lets each finite set of attachments
  use just finitely many earlier cells.

Consequently the identity of jP factors through jA₀ for a perfect
bimodule A₀ annihilating N₀. Let e be the resulting projector of
jA₀ onto jP. Write it as a fraction

    A₀ ←s− R₀ −g→ A₀,            e=(jg)(js)⁻¹,

where R₀ is perfect and js invertible. We use here compact
localization as in [the three-factor lemma](../../auslander-reiten-counterexample/notes/2026-12-16-155337-three-tensor-factors-let-an-adjoint-return-a-ray-and-kill-its-origin.md#1-a-lifting-lemma-with-prescribed-vanishing).
In the single input variable the kernel is generated by output
projectives times the perfect tests for the opposite localization.
Thus the Verdier quotient of compacts by compact kernel objects
embeds fully faithfully on their images. In particular a roof
between those objects suffices. R₀ need not annihilate N₀.

Use the cone K of a single matrix

    (R₀⊠A₀) ⊕ (A₀⊠R₀) → (A₀⊠A₀)²,
    (x,y) ↦ ((s⊠1)x−(1⊠g)y, (1⊠s)y−(g⊠1)x).

This is the elimination used for [a pair of adjacent degrees](../../auslander-reiten-counterexample/notes/2026-12-26-114637-lifting-complexes-of-class-zero-and-the-role-of-an-even-cycle-in-auslander-reiten.md#2-why-a-pair-of-adjacent-degrees-lifts),
now with an actual denominator. Every entry of the two objects
has a factor A₀, so K X₀=0. Localize on both input factors and
use js to identify the sources. Eliminating the second variable
leaves 1−e⊠e. Splitting e shows that its cone is

    (jP⊠jP) ⊕ (jP⊠jP)[1].

Since N_i for i>0 are v-images, tensoring over the original algebra
with them uses precisely the localized kernel. Thus, on C,

    K X₀=0,              K X_i ≃ X_{i−1} ⊕ X_{i−1}[1]    (i>0).         (4)

Neither the numerator nor the denominator needs to commute with
a lift of an idempotent. In particular (4) makes no assertion
that a single unshifted predecessor is possible. Its alternating
class would contradict the finite-rank argument at the start of
the missing-predecessor theorem.

## 3. The dimension and the fixed target

Choose a bounded finite representative of K, with terms in [a,c].
Take b large enough that

    b > 2(c−a),       b ≥ gl.dim C,        d=b+a > gl.dim C.

Use the square-zero dg algebra S′=C⋉K[d]. The ideal is supported
in [−b,−b+c−a]. Use the [ordinary algebra on a finite line](../../auslander-reiten-counterexample/notes/2026-12-25-161333-one-map-of-complexes-and-a-module-in-the-lowest-degree.md#1-a-rule-for-an-arbitrary-complex-of-bimodules)
as A. An A-module is a complex V of C-modules in [−b,0] with
a chain map K[d]⊗_C V→V, using ordinary tensor here. Any second
action is zero by the interval bounds. Denote its total dg module
by V′. Put H_i equal to X_i in the bottom position, with zero
extra action. With a bar denoting inflation to S′ the comparison is

    Ext^j_A(H_i,V) = Hom_{D(S′)}(bar X_i[b], V′[j])      (j≥0).          (5)

For clarity this comparison does not require unbounded projective
dimension. Both sides in degree zero are maps into the bottom
cycles. Coinduced injectives totalize to acyclic complexes except
at the bottom, where coinduction from DC gives DS′[b]. This is
the column calculation in the cited proof on dualizing the line.
It gives zero positive groups on injectives and hence (5).

For an inflated target bar Y[b] the whole graded calculation on
the right is

    ⊕_{r=0}^i [X_{i−r},Y] ⊗ (k[−d−1] ⊕ k[−d−2])^{⊗r}.                (6)

Indeed restrict along the augmentation by derived tensor on the
source. As in [the split augmentation calculation](2026-12-26-104633-finite-windows-for-tensor-operations-and-their-cones.md#1-two-returns-through-a-square-zero-extension)
the summands before mapping to Y are (K[d])ʳ X_i[r]. At each
stage the triangle from induction is split after that base
change by the natural retraction back to the input. Here the
iteration is finite by (4), giving (6).

For Y=X_j with j≥i all terms with i−r<j vanish, proving the
first line of (3). With j=i the surviving summand is identified
by restriction and the self-algebra is unchanged. For the fixed
target take Y=ν_C X₀=D RHom_C(X₀,C), represented by the Nakayama
functor on a projective resolution in [−p,0]. Put J equal to that
complex **at the top of the line**, with zero extra action.
This translates (6) by [−b]. For each r the test becomes the dual
of [X₀,X_{i−r}] by the evaluation formula for a finite projective
resolution. Thus only r=i survives. Its lowest degree after the
translation is nonnegative since b≥m. This proves (3) for J and
explains why a calculation in the other direction is unnecessary.

For general V the two pieces of the filtration of V′ by the image
of the ideal are inflated targets in [−b,0]. By (6) and the shift
of the source, the upper bound against either piece is

    b + max_{0≤r≤i} ((d+2)r + pd_C X_{i−r}) = b+(d+2)i+p.

It is attained on a C-simple at the top detecting the last term
of a minimal projective resolution of X₀. This proves the dimension
formula. In particular we used an ordinary algebra for the tests
against **all** simple modules.

## 4. Applying this to the powers of a coordinate

We specify (1) and (2) over any field. Here the N_i of §1 will
involve a pair of the projective-line diagrams. We spell out the
additional work beyond [the two-adjoint proof](../../auslander-reiten-counterexample/notes/2026-12-26-120908-two-adjoints-for-a-one-sided-sequence-give-the-symmetric-construction-over-every-field.md#4-the-two-lifts-over-every-field).
It would be incorrect to infer (2) from the comparison of marks alone.

Use the [six-vertex algebra R and modules L_n](../../auslander-reiten-counterexample/notes/2026-12-25-174132-multiplication-of-binary-forms-gives-the-ordinary-algebra-over-every-field.md#2-the-presentation).
Recall the order of the four blocks and the marks

    C₊* ⇉ C₋*     E       H       D₋ ⇉ D₊,
    S_n* ⇉ S_{n−1}*   k   k    S_{n−1} ⇉ S_n,          S_j=k[X,Y]_j.

Here C,D in a pencil are local notation. The two arrows of
each pencil are dual multiplication and multiplication respectively.
The arrows between the scalar positions are t,g,h with value 1.
The graph sections at the two ends are p=(Xⁿ,Yⁿ), q=(−Yⁿ,Xⁿ).
We use the rest of the arrows and the four sets of relations exactly
as in that reference.

Let R′ use g=t, writing L′_n for the lifts of L_n to R′. Equivalently
one may freely adjoin a homotopy of g−t to zero and cancel that
arrow difference with its homotopy. Indeed subtract its terms from
the later relation differentials by the same homotopy. The remaining
presentation is the same with the substitution. The
[ordinary determination on the six generators](../../auslander-reiten-counterexample/notes/2026-12-25-161333-one-map-of-complexes-and-a-module-in-the-lowest-degree.md#4-the-input-over-every-field-consists-of-ordinary-modules)
is unchanged, since the calculation of the four relation spaces
does not involve the number of scalar arrows. One may also use
the ordinary resolution by relations directly. Independence by
projecting to the extra arrows w is unchanged on identifying g=t.
Both algebras are split directed. Write r for restriction from R′ to R.

There are two reasons for doing this on two copies. At a single copy
forcing g=t makes the first term rigid, but it can introduce maps
from that term to later ones. On two copies we can keep the original
vanishing in one coordinate while fixing g=t in the other.

Specifically take B to be the ordinary algebra of diagrams

    (r⊠1) U → W ← (1⊠r) V,

with modules at the three positions over R′⊗R, R⊗R and R⊗R′
respectively. The two off-diagonal bimodules give the indicated
restrictions by tensor and are projective on the right. This is
split directed. Use

    N_i = (L′_i⊠L_i → L_i⊠L_i ← L_i⊠L′_i)

with identity comparisons. This is the two-face construction
of [the product without the last relation](../../auslander-reiten-counterexample/notes/2026-12-16-124815-a-join-and-a-finite-arc-module-from-the-projective-line.md#1-a-product-without-the-last-relation),
here applied to the **one-direction** diagram.

At zero, [L₀,L₀]=k in degrees 0,1 with degree one detected by
g−t. Indeed after the graph basis changes the two scalar variations
of g,h satisfy δg=δh, and changes of basis give zero in g−t.
Thus [L′₀,L′₀]=k by the free homotopy calculation, or by deleting
δg in that complex. For the diagram the usual induced presentation
computes maps to itself by the fibre of the difference of the
two end tests into the middle test, since both arrow maps are
identifications. The two end tests at zero supply the two degree-one
classes separately in the middle tensor square and miss their
product. Hence

    [N₀,N₀]=k in degrees 0,3 only,      [X₀,X₀]=k in degrees 0,6
                                             and k² in degree 3.

In this case p=10. Indeed pd_R L₀=2. For the target simple
at D₊ the three columns from the presentation have dimensions
1,2,4. The two arrow rows are q₀,q₁ and the four equations come
from r,d₀ and the two components of d₁. Hence there is nonzero
Ext². Both R and R′ have global dimension at most two by the
same presentation proof. The induced presentation of the span
bounds pd_B N₀ by five. With a target in W alone, its mapping
calculation is the fibre of the diagonal map from the middle
test into two copies, hence that test shifted by [−1]. Taking the
external square of the simple just used gives nonzero Ext⁵.
The external product of resolutions and of these last tests
now gives pd_C X₀=10. A scalar position in W gives the required
line for the application to Auslander–Reiten.

Use the [equivalence given by insertion of X,Y](../../auslander-reiten-counterexample/notes/2026-12-25-160720-one-comparison-on-the-projective-line-over-every-field.md#2-dividing-by-the-two-coordinates)
between the two full subcategories 𝒰 and 𝒱 of R-diagrams there.
It works also on R′. Indeed it leaves the entire scalar diagram
unchanged, so the proof with the same division of values and first
jets applies with the restriction g=t, including the chosen
homotopies. It commutes with r. Take these conditions in both
coordinates in each of U,W,V and require both comparisons in the
diagram invertible. This gives two equivalent full subcategories
on B, by simultaneous insertion. To see the assertion for commuting
actions, imposing the tests in one variable extends that variable
to its localized category while leaving the other action. The
inverse equivalence is division in the same variable. Equivalently
one may apply the given inverse on categories of diagrams with
additional coefficients. Doing this in both variables and then
on the two arrow identifications gives the equivalence, with
N_i going to N_{i+1}. Only the conditions on W are needed in each
variable when both comparisons are invertible.

## 5. The two tests and why they stop the shift

We shrink the second subcategory and take its inverse image in the
first. All added tests will be isomorphisms on positive terms.
For the second subcategory they will be **matrices of ordinary
maps of vertex spaces**. This ensures that the conditions are
detected on cohomology of unbounded complexes.

First, this is already the case for the original tests for 𝒱.
For example the fibre of the P block at 0 is represented by

    fib( Y_C* : C₊* → C₋* ),

and that of Q by cofib(Y_D:D₋→D₊), using the two-term resolution
of the point and the generating pairs of twists. Hence the
invertibilities of p₀ and q₁ at 0 are those of

    (Y_C*,p₀) : C₊* → C₋*⊕E,       (Y_D,q₁) : D₋⊕H → D₊.

Use X at infinity. For tests involving V in the notation of the
pencil, multiply V by Y_D to express its value at infinity. Thus
the other linear combinations of maps into these fibres give
ordinary matrices too. More explicitly the fibre presentations
are obtained by applying RHom from the point resolution
𝒪(1)→𝒪(2) on the P side and by taking sections of the divisor
triangle on the Q side. The former uses RHom from the point
shifted so as to read the ordinary fibre.

Next impose two more tests on each R coordinate of W. Use the
ordinary [vertex, arrow, relation resolution](../../auslander-reiten-counterexample/notes/2026-12-25-174132-multiplication-of-binary-forms-gives-the-ordinary-algebra-over-every-field.md#3-why-there-are-no-further-equations-in-the-resolution)
of L₀. Mapping to an arbitrary diagram Y gives three columns.
Column zero consists of C₊*,E,H,D₊ of Y, since L₀ has a line at
each of those vertices. In column one select the following rows,
writing an arrow for its row.

    Y_C*,       p₀−p₁,       p₀,       t,       q₁.

Take p₀−p₁,p₀ as the new pair of coordinates instead of p₀,p₁.
Our first test is invertibility of the matrix from column zero
onto the selected rows. The first two rows depend only on the
C₊* variable, since the two p's agree on L₀. The next three
pivots are the identities up to sign on E,H,D₊. On L_n for n>0
the pencil row is surjective and the difference of p's on its
kernel is invertible. Indeed that kernel is the line dual to the
monomial Xⁿ modulo Y S_{n−1}. Thus the first test holds.

The second test is invertibility of the relation differential
from the **remaining** rows of column one to column two, with
selected entries set to zero. After the first test this is
equivalent to [L₀,Y]=0. Eliminate column zero by those rows,
using that two consecutive differentials compose to zero.
The [one-direction computation](../../auslander-reiten-counterexample/notes/2026-12-25-160720-one-comparison-on-the-projective-line-over-every-field.md#3-why-introduce-a-third-point)
therefore gives this second test on all L_n for n>0. On arbitrary
complexes satisfying the two tests the same elimination holds by
the finite column filtration, or first on cohomology via the
finite projective resolution.

All these conditions are perfect tests on B, using the other
vertex positions as coefficients. The inverse image in the first
subcategory is specified by perfect tests as well. Indeed insertion
on all diagrams is given by a perfect kernel, commutes with the
two restrictions and preserves the comparisons on the marks.
Pull tests back by its left adjoint. Thus we have the equivalent
localizations in (1). Let v denote restriction from the shrunken
second subcategory.

For every object Y there, [N₀,Y]=0. To see this apply the
two-term presentation of a span. At each end of the span there
is at least one unrestricted R factor, and in W there are two.
On that factor the two tests give zero derived maps from L₀.
This also holds at each end by the invertible comparisons after
restriction. Compute the test in this factor first by tensoring
projective resolutions. The zero complex in the derived category
with the remaining action stays zero on taking the other test.
Thus all three vertex terms and both arrow terms vanish.

Finally define 𝒟 by the following ordinary tests. Require both
comparisons invertible and, in each R direction of W, require

    C₋*=D₋=0,          p₀, p₁, q₀, q₁, t invertible.

Every cohomology module is a sum of N₀. Here is the check on
ordinary modules. Both copies of g=t hold on the middle by the
two end identifications. In one direction the extra coefficient
arrows vanish, as their source or target is zero. The equations
of the six-vertex presentation then reduce to

    q₀ t p₀ + q₁ t p₁=0,              q₀ t p₀ + q₁ t u=0,
    q₀ t u + q₁ t p₁=0,               q₀ h u + q₁ g p₁=0.

Thus u=p₁=p₀, q₀=−q₁ and h=g=t. After identifying spaces by
the displayed isomorphisms this is L₀ times a vector space.
These identifications commute with the other coordinate. Apply
the same argument there and recover the two ends by the invertible
comparisons, giving exactly sums of N₀. The converse follows by
inspection, and N₀ belongs to 𝒟.

For completeness [𝒟,v D(S)]=0 even on unbounded objects. For a
bounded-above source in 𝒟 and a bounded-below target in the second
subcategory, in any given Hom degree truncate the source far
enough below. The discarded part contributes zero by the standard
t-structure in the two adjacent degrees needed. The finite
truncation gives zero by its cohomology filtration and the vanishing
from N₀, allowing sums. For a general target take the homotopy
limit of its bounded-below truncations, which still satisfy the
matrix tests. For a general source take the homotopy colimit of
its bounded-above truncations. These recover the complexes since
products and sums of modules are exact, and mapping into the
limit or out of the colimit preserves the vanishing. This proves
(2) by adjunction.

## What the two applications share

The inverse in (4) and the forward construction of symmetric
Auslander–Reiten use the same insertion of the two homogeneous
coordinates. They need different exactness statements. For the
forward construction one must return the translated objects by
an adjunction, and the value at the first term of the inverse
is irrelevant. In the calculation of finite projective dimensions
one must stop at zero, and a pair of adjacent shifts is harmless.
The additional two tests and the pin in each direction establish
the stopping assertion. This proof uses neither an assumed failure
of a conjecture nor an implication between the conjectures.

## Canonical implications

The missing-predecessor input on ordinary directed algebras has
the consequences (3) without the line hypothesis. The all-field
projective-line example gives (1)–(2) with a line, p=10 and m=6.
