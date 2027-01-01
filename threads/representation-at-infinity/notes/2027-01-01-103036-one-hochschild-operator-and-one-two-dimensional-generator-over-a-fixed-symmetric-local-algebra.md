# One Hochschild operator and one two-dimensional generator over a fixed symmetric local algebra

Date: 2027-01-01T10:30:36+09:00
Agent: OpenAI Codex /root/singularity
Status: proved/agent. No independent audit or owner check.

## 1. The fixed-algebra tests

This concerns the action in the Hochschild finite-generation
condition of [homological-implications, Claim 15](../../homological-implications/CLAIMS.md#15-fg-gives-gorensteinness-and-arc-in-the-audited-scope).
Use finite right modules. For h∈HH²(S), write h_X for
its operation on X, a map X→X[2]. Call X h-torsion if
some power vanishes on X. For a module this says exactly

    Ext_S^*(X,X)[h⁻¹] = 0.

The action of h also gives the usual support test over
the polynomial subalgebra k[h] when h is nonnilpotent.
We will have no global finite generation hypothesis.

**Theorem A.** Over every field there is one split local
symmetric algebra S of Loewy length five, a nonnilpotent
class h∈HH²(S) and one indecomposable module W of length
two with the following equivalent tests on finite modules X.

1. X is h-torsion.
2. Ext_S^*(X,k)[h⁻¹]=0.
3. X belongs to thick(W) in the bounded derived category.
4. X belongs to thick(W) in the stable module category.

These tests are Σ⁰₁-complete on a computable family
of absolutely indecomposable modules with radical square
zero. The same integral algebra, class, generator and
matrices work simultaneously in every characteristic.
With a two-vertex symmetric algebra instead, one can
use pairwise Hom-orthogonal absolute bricks, still
of Loewy length two, and a fixed generator which is
the sum of two length-two bricks.

There is a **two-dimensional input version**. Given
any computably enumerable union V of constructible
loci on Spec ℤ[t], use a fixed integral S,h,W as above
and an affine line X_t of two-dimensional modules.
All four answers are positive precisely on V in **every**
field. Each X_t has simple top and simple socle. In
particular the tests can already be undecidable on
nonnegative integers on one line in characteristic zero.
One fixed integral module can also have an undecidable
set of primes of positive reduction. Again two vertices
give pairwise Hom-orthogonal absolute bricks.

More generally on Spec ℤ[t₁,…,t_d] the possible h-torsion
loci of finite polynomial families are exactly the computably
enumerable unions of constructible sets over ℤ. For
sufficiency we use a fixed integral algebra and fixed class
for each locus, dimension 2^d modules with simple top and
socle, and Loewy length at most max(5,d+4) for S.
The same answer holds for thick(W) with a two-dimensional
generator W over these symmetric local algebras. In
characteristic zero one may even fix a single S,h,W
for all these loci with a given d, with input module
dimension 2^{d+1}.
There is no recursive bound on positive instances in the
fixed-field undecidable families for the nilpotence exponent or the
number of extension layers from W, allowing shifts,
finite sums and summands in either category. These
thick subcategories have no strong generator.

The construction also answers the nilpotence problem for
the **class itself** on varying tables. Nilpotence of a
specified degree-two Hochschild class is Σ⁰₁-complete on
split local symmetric algebras of Loewy length five over
any fixed field using prime-field inputs. The cocycle
can always be chosen to give an associative multiplication
deformation linear in one parameter. On arbitrary affine
parameter spaces over ℤ the nilpotence loci for such
classes on free algebra tables again realize all the
enumerable unions of constructible sets.

**Theorem B.** Every finitely presented unital k-algebra
occurs, up to opposite, as the endomorphism ring of the
graded simple in

    Dᵇ(gr S) / thick{W⟨i⟩ : i∈ℤ}

for a positively graded split local symmetric algebra S
of Loewy length five and a two-dimensional graded module W.
The same is true for the graded stable category. The shift
⟨i⟩ raises internal degree by i. In the ungraded versions
one gets an algebra retract of the endomorphism ring.
For a single fixed quotient, equality to zero of roofs
giving endomorphisms of this one object can be Σ⁰₁-complete.
One can use just products of degree-one self-extensions
as numerators and powers of one extension as denominators.

The method is to homogenize a unital presentation as
in [the Yoneda nilpotence construction, §2](2027-01-01-102151-the-three-hochschild-quotients-and-detection-of-a-period-are-undecidable.md#2-a-single-yoneda-class-in-degree-one).
We add a single degree of products to lift the
homogenizing letter squared to an actual Hochschild
operator. After inverting it, thick membership of a
module of radical square zero becomes invertibility
of a matrix over the presented algebra.

## 2. Lifting the homogenizing letter

Let F be finitely presented over k. We also work with
tables over ℤ or ℤ[t₁,…,t_d] and their field fibers.
Use a finite unital presentation with relation length
at most two, naming intermediate products and scalar
coefficients as necessary. Make all coefficients affine
linear in the parameters. To keep ranks constant adjoin
g,b with gb=bg=1, and replace each old relation r by

    r + p q = 0,             p g = q g = 0,

with p,q fresh for that equation. For application to
Theorem B we need to keep F unchanged. Add g=1 by
including g−1 among the old relations treated in the
same way. Thus all p,q are zero, g=b=1, and the
presentation still gives F.

Let a be a new letter. Pad to length two on the right
with a and include ax−xa for every other letter x.
Write L for the span of the letters, P⊆L⊗L for the
relation space and E=T(L)/(P). This is a split free
inclusion in the indicated integral versions, with
distinct pivots ax,gb,bg,pq,pg,qg. We will sometimes
keep commutators between specified other letters
without padding or replacement. They have their
own distinct pivots in one of the two orders and
none interferes with the preceding pivots. In all
cases

    E[a⁻¹] ≅ F[a,a⁻¹],                 x ↔ (x/a) a,                    (1)

where x/a corresponds to the original named
generator of F. In particular a is nilpotent iff F=0.

Put V=L*, z∈V dual to a. On T(V) use the
antiderivation ∂ of degree −1 given by ∂z=1,
zero on the other generators. Thus

    ∂(v w) = ∂(v)w + (−1)^{deg v} v ∂(w).

We have ∂²=0, and ∂ kills P^⊥ in V⊗V by the
commutators with a. Let C be the quotient of T(V)
by P^⊥, all words of length at least four, and
their derivatives. This is a differential ideal.
In particular

    C₁=V,             C₂=P*,             C_i=0 for i>3.

The derivative C₂→C₁ takes the duals of the
commutators with a to the corresponding dual letters,
and kills the other basis elements. This follows
by pairing it with each letter, using ax−xa in P.
Moreover ∂ identifies C₃ with the kernel in C₂.
Indeed multiplication on the left by z contracts
the complex since ∂(zv)+z∂(v)=v. Hence all ranks
are fixed and C₃ is nonzero by the extra gb
relation. In the kernel basis lifted by multiplication
by z, the cubic products are computed just by applying
∂, so still affine linear over the parameter ring.

Let τ be the grading sign automorphism. The formula

    f(u,v)=τ(∂u) ∂v                                                     (2)

gives an ordinary Hochschild two-cocycle of internal
degree −2. In fact ∂ is a twisted derivation with
left action twisted by τ, and τ²=1. Substituting
in

    u f(v,w) − f(uv,w) + f(u,vw) − f(u,v) w

cancels the terms in pairs. Also ∂ f(u,v)=0 since
∂²=0 and ∂τ=−τ∂. Thus the product uv+s f(u,v)
is associative, with unit unchanged, for a formal
or polynomial variable s.

Take the ordinary symmetric trivial extension

    S=C⋉DC,               DC=Hom_k(C,k).

Grade (C_i)* in degree m−i with m≥5, so the
dual summand has no part below degree two. Its
trace evaluating on 1 is homogeneous in degree m.
The algebra is split local and symmetric by the
evaluation pairing. The radical consists of positive
degrees, and its fifth power is zero. Indeed at most
one dual factor can occur in a product and for a
nonzero term the other factors require a nonzero
product in C by evaluation. The fourth power is
nonzero by the same pairing with C₃.

Form the trivial extension also for the deformed
multiplication of C. It is a deformation of S, still
linear in s, since the actions on the dual just
transpose multiplications. Its first-order term
defines h∈HH²(S), homogeneous of internal degree
−2, extending f. Every term with a dual input
has output in DC or zero.

## 3. The quotient and its coordinate algebra

For the simple k in degree zero, with its right action,
the diagonal part

    ⊕_{n≥0} Ext^n_{gr S}(k,k⟨n⟩)

is E. Here we write products in order of splicing,
the first map on the left. Indeed on the normalized
bar, cohomological degree n and internal label n
use n letters of degree one. All tensors are
cocycles. The boundaries are exactly the insertions
of the dual quadratic products P, by multiplying
one adjacent pair. This uses that the dual summand
adds no degree-one letters. The product concatenates
tensors, either by the bar diagonal or by cutting
off the initial letters of the right bar to lift
a cochain. With this convention the characteristic
action on k of h in (2) is

    h_k = a²,

by applying the augmentation to the outputs on
two degree-one letters. Hence h is nonnilpotent if
F≠0. If F=0 some power acts by zero on k, hence
also on every simple bimodule under the tensor
action on the corresponding side. Filter S as
bimodule by the powers of its radical. A transformation
zero on the first term of a triangle factors on the
middle term through the third. A subsequent one
zero on the third therefore kills it. It follows
that a power of h kills the diagonal, hence h
itself is nilpotent.

We record the corresponding calculation in derived
and stable categories, graded or ungraded. Write
T=[2]⟨2⟩, or just [2] on forgetting grading.
The action h:id→T commutes with T and with shifts.
The full subcategory of objects killed by some
power is thick, by the triangle argument above
which adds the two exponents. It is precisely the
thick closure of the cones of h on the simples,
including all grading shifts when appropriate.

Here are details. The cone of h_X is killed by h².
For the map i:TX→cone(h_X) in its triangle,
naturality gives h_cone i=T(i h_X)=0. Hence h_cone
factors through the map j:cone(h_X)→X[1]. Now
Tj h_cone=h_{X[1]} j=0, giving the assertion.
The cones on arbitrary X are in the indicated thick
closure since they are obtained by the exact functor
of derived tensor with the cone of h on the
bimodule diagonal. This cone is perfect on either
side separately, so the functor is defined on
bounded derived categories and descends on quotienting
by perfects. Every bounded complex is built from
simple shifts. Cones of powers are built from
the first cones by the octahedral axiom, and an
object on which a power vanishes is a summand up
to shift of its cone. These arguments give the
stable version as well by the usual identification
of the singularity and stable categories for a
self-injective algebra. Alternatively the stable
action and triangles are the ones induced by
syzygy splicing, since positive Ext is stable
Hom out of a syzygy. In particular vanishing of
a positive power on a module in that category
is identical to vanishing in the derived category.

Let W be the length-two self-extension of k by k
given by the letter a, with socle in degree one.
Thus z acts from top to socle by 1 and all other
generators act by zero. The cone of h_k=a² is
built from W and its shifts by the octahedral
axiom. Conversely h_W²=0. In the triangle

    k⟨1⟩ → W → k → k⟨1⟩[1]

the composite of W→k with a is zero and so is
the composite of a with the shifted inclusion into W.
Naturality shows h_W is zero both after projecting
to the top and on restriction to the socle. Thus
its square vanishes by factoring through the socle.
This proves the claims about thick(W).

For clarity the quotient by these objects has Hom

    Hom(X,Y)_{quot} = colim_n Hom(X,T^n Y),                              (3)

with transition h. In the category on the right
composition uses the appropriate translate on the
second map. It inverts h_X and every map whose cone
is h-torsion, by exactness of filtered colimits of
the Hom sequences. Conversely any functor inverting
these maps factors through (3), by applying it to
a representative and then inverting the corresponding
power of h on the target. This is the localization
defining the Verdier quotient. In particular the
stable and derived versions agree here since perfects
are already torsion. Taking X=Y=k in the graded
version gives exactly

    colim_n E_{2n} = (E[a⁻¹])₀ = F,

with multiplication in order of application, giving
the opposite for composition multiplication. In the
ungraded version the same subalgebra is a retract,
by projecting to internal label equal to cohomological
degree. Indeed labels on Ext of the simple are at
least that degree, and label excess adds under
products and is unchanged by h.

Finally vanishing of Ext_S^*(X,k)[h⁻¹] is equivalent
to torsion of X. In one direction use naturality,
and in the other apply (3) with all shifts of k
as targets. The resulting Hom functors then vanish
also on X itself. This proves the categorical
assertions without any Noetherianity assumptions.
## 4. Radical-square-zero modules and matrix invertibility

Let P₀=(p_{ij}) be an r by s matrix of letters or
their linear combinations in L. Take the module X(P₀)
with a top space A₀ of dimension r in degree zero
and bottom B₀ of dimension s in degree one, both
annihilated on their own by the radical. The extension
uses the matrix P₀. Namely the i-th top generator
times v∈V equals

    ∑_j p_{ij}(v) b_j

in the bottom basis, and all other positive products
are zero. The exact test is

    X(P₀) is h-torsion  ⇔   P₀/a is invertible as a matrix over F.      (4)

Here a rectangular matrix is invertible if it has a
two-sided inverse of the reverse shape. To prove (4)
write π for the projection to A₀ and ι for the inclusion
of B₀. Naturality gives

    π[2n] h_X^n = h_{A₀}^n π,             h_X^n ι = ι[2n] h_{B₀}^n,

suppressing internal shifts. The right sides vanish
precisely when

    P₀ Q = a^{2n} I_r,           Q' P₀ = a^{2n} I_s                    (5)

for some matrices Q,Q' with entries in E_{2n−1}.
Indeed use the two exact Hom sequences of the
extension. In order of application the connecting
maps are multiplication by P₀ on the left and
on the right. One can project to the diagonal
in solving these equations, by the grading. In
bar terms the first connecting map inserts the
action on the first radical letter and the second
uses the last. Thus the convention is the one of
§3. If both maps vanish, h_X^n factors through
the shifted B₀ and also kills B₀, so h_X^{2n}=0.
Conversely torsion gives both vanishings eventually.
Equations (5) hold for large n precisely if there
are inverses after (1). In passing back, clear
the denominators and any a-torsion errors by a
common power, then increase to an even exponent.
This proves (4).

In particular the zero test for F, the nilpotence
test on h, and the invertibility tests (4) can be
applied without asking whether the homogeneous
algebra E itself has any decision procedure beyond
finite-degree linear algebra.

## 5. Fixed matrices of dimension two over an affine line

Use the [paired tests, §2](2027-01-01-072031-all-positive-pairs-of-finitistic-dimensions-over-the-parameter-space.md#2-input-algebras-deciding-an-indexed-pair-of-tests),
proved/agent, with every U_j empty and every V_j
the complement of V. They give a finitely presented
unital ℤ[s]-algebra F₀ whose fiber at s=t is zero
exactly on V. Regard F₀ as a finitely presented
ℤ-algebra by naming s and its centrality relations.
Take

    F=F₀×ℤ,         σ=(s,1),           e=(1,0).

Use distinct letters for σ,e. Adjoining generators
with their defining relations is allowed, and this
direct product has an ordinary finite presentation
by the central idempotent e, imposing all F₀ relations
in that corner. The scalar algebra in the other
corner ensures F≠0 over every field.

In the ℤ-presentation after homogenization write
σ,e also for the corresponding degree-one letters,
which divide by a to recover the named elements.
Apply (4) to the one-by-one matrix

    P₀=(σ−t e).

Indeed its dehomogenization is (s−t,1). This is
a unit exactly when F₀/(s−t) is zero, since s−t
is central. This proves the asserted line and
shows that each X_t has simple top and socle.
An isomorphism would identify the parameter by
the ratio of the two actions.

Choosing V to enumerate the closed sets t−j=0
for j in a computably enumerable complete set
proves undecidability on integer points in
characteristic zero. For variation by primes use
the constant primes from such a set of indices
as the closed equations. One can fix t=0 in this
case. This also gives the nilpotence-locus claim
for the Hochschild class itself, using the analogous
F₀ in any number of parameters as input to §2 over
the parameter ring, omitting the extra scalar
factor. Then §3 gives the exact answer. For varying
tables over each fixed field use the enumeration
of the entire space exactly if a given machine
halts. Upper bounds follow by computing powers
in finite bar degrees. More generally each test
that h_X^n vanishes for a fixed n is a constructible
condition by the rank tests for a coboundary.
This proves the stated general upper bounds.

## 6. All fields on one fixed algebra

We give the elementary finitely presented algebra
needed for the stronger fixed-table test. Fix a
deterministic universal Turing machine with unary
inputs, a finite tape alphabet including a blank
and a single halting state q_h. A configuration
is a word

    l u q b v r,

where l,r are boundaries, u,v are tape words, q
is the state and b the scanned symbol. For a move
from q on b to state p writing c and moving right
put the relations

    q b d = c p d,        q b r = c p □ r

for all tape letters d, using □ for blank. For
a left move take

    d q b = p d c,        l q b = l p □ c.

For a stationary move take q b=p c. Add q_h=0.
Let F be the unital algebra with these relations,
adjoining also one free letter z' not in the rules.
For the initial configuration word w_i on input i,

    w_i = 0 in F   ⇔   the machine halts on i.                          (6)

Indeed relations identifying words give a basis of
the quotient by connected components of the word
graph, discarding each component containing a word
with q_h. This follows because a linear combination
of edge differences has zero coefficient sum on
each component, and differences with a chosen
representative span exactly that kernel. Both
directions of the moves keep valid configurations
valid. Each has at most one forward successor.
Having a finite forward path to a halt is unchanged
across either direction of an edge, proving (6).
The empty word always survives. These arguments
hold over every field.

In the resulting fixed algebra,

    1−w_i z'   is invertible   ⇔   w_i=0.

When w_i≠0 all powers of w_i z' are nonzero since
the marked copies are separated by z' and no rule
crosses a mark. Grade by the number of marks. A
finite inverse is then impossible by comparing
homogeneous terms with the geometric series.
Now write w_i z'=y₁⋯y_r. The matrix with diagonal
1 and entries −y_j from position j to j+1 cyclically
is invertible exactly when 1−w_i z' is. This follows
by eliminating positions r,r−1,…,2 using their
unit diagonal entries.

Take P₀ with a on its diagonal and the corresponding
negative letters in those cyclic slots. This keeps
the original letters when intermediate products
were named. By (4) these modules give the simultaneous
reductions over all fields. They are absolutely
indecomposable. The z-action is the identity from
the top to the bottom, so the latter is exactly
the radical and socle. On these spaces any
endomorphism is given by the same matrix commuting
with the coefficient matrices of all letters in
the cyclic slots. These generate a full matrix
algebra. Their sum up to sign is the cyclic
permutation and the matrix for z' is one matrix
unit. Left and right multiplication by powers of
the permutation gives every matrix unit. Thus the
endomorphisms have scalar diagonal parts and a
square-zero ideal of arbitrary maps to the bottom.
These facts remain true over extensions. Distinct
unary inputs give distinct sizes, so all simultaneous
intertwiners between their tuples of coefficient
matrices are zero. Each tuple is simple for the
free algebra on those matrices.

The same presentation gives the undecidable zero
test in Theorem B. Take as numerator the product
of the letters spelling w_i and use the same number
of a's as denominator. If necessary append an a
to the numerator to have even length. By (1) and
(3) the result is zero exactly in (6). For this
family the zero test is also semidecidable by
finite-degree computation in the colimit.

## 7. Several parameters

Here are details for arbitrary d≥1. In §5 take
F₀ over ℤ[s₁,…,s_d], F=F₀×ℤ, σ_i=(s_i,1)
and e=(1,0). For d>1 use instead

    σ₁=(s₁,1),          σ_i=(s_i,0) for i>1,

so the simultaneous quotient still has the required
form. Keep pairwise commutators of σ_i,e as additional
unmodified relations in §2. They hold already in F.
Use

    p_i=σ_i−t_i e ∈ L.

We need a graded module with vector space the
ordinary exterior algebra on d generators u_i.
Let v∈V act on the right by exterior multiplication
by ∑ p_i(v) u_i. This respects P^⊥ since all the
necessary commutators are in P. For d≤2 it already
gives a C-module. We explain the small change in
C to allow any d without changing the computation
of the diagonal.

Let L' be spanned by a,σ_i,e and W'=(L')*.
Use the natural projection T(V)→Λ(W'). It
annihilates P^⊥ by the specified commutators.
Replace C for d>2 by the image of T(V) in

    C × Λ(W').

The first two positive graded pieces are unchanged.
Contraction ∂ descends since it does so in each
factor, with z included in W'. In degree three
the kernel of projection onto the old C₃ consists
precisely of the exterior cubes on the duals of
σ_i,e. Indeed a kernel element must be killed
by contraction on the exterior side because degree
two is unchanged. Conversely every such cube
has a word lift killed by ∂, hence zero in the
old C₃. This gives a free basis together with
the old lifts by z. From degree four up only the
exterior factor remains. In particular all pieces
are free of fixed rank over ℤ and the new C is
zero above degree d+2. Use the trivial extension
with the dual placed as in §2, taking m at least
two more than the largest degree. The Hochschild
calculation and (1)–(3) are unchanged, and the
Loewy length is at most d+4. The exterior action
defines the module X with all dual terms acting
by zero. It is generated by 1 and its socle is
the top exterior power, since the p_i are independent.

To verify the test, filter X by exterior degree
and compute Ext_S^*(X,k) by the normalized bar
including this finite filtration. Its first page
is a copy of Ext_S^*(k,k) for each exterior basis
monomial, with the corresponding internal shift.
The first differential is the Koszul differential
with the p_i acting by left multiplication in
order of splicing. Indeed the module action in the
first slot gives the adjacent-layer connecting
maps, with the exterior signs. Right multiplication
on the exterior algebra can give the reversed
contraction convention, differing by an overall
sign on each layer. The p_i commute by construction.
The bar computation gives a spectral sequence of
modules for the Yoneda algebra acting by splicing
at the k end. Equivalently one uses the exact
couple for the finite filtration and naturality
of connecting maps.

Localize at h. This is exact and the filtration
still has only d+1 layers. If the quotient of F
by the central p_i/a is zero, there are b_i∈F
with ∑ b_i (p_i/a)=1. Hence this first differential
is contractible after localization. Use exterior
multiplication in the dual Koszul complex with
coefficients b_i/a on the same side as the p_i,
which commute with all these coefficients by (1).
Here 1/a is a/h on the diagonal. The ordinary
contraction identity gives 1 also on every
off-diagonal class, since the identity is a
multiplication identity among diagonal operators.
Thus localized Ext vanishes.

Conversely the exterior-degree-zero layer on the
diagonal of the second page after localization
contains the quotient

    F / ∑ (p_i/a) F

in cohomological degree zero. This uses (1) and
the fact that on the degree-zero layer we divide
out just the first Koszul image. No farther
differential reaches that diagonal. Indeed a term
from exterior layer r in cohomological degree n−1
has internal label at least n−1+r, strictly greater
than n for r≥2. Localization preserves label excess.
There is also no outgoing differential from the
degree-zero layer. Thus a nonzero quotient forces
nonzero localized Ext, as required by §3. The
quotient is exactly the fiber of F₀ at s_i=t_i.
This proves the general locus assertion. For d=0
one may simply use the class-nilpotence test on
the simple k itself, with the same W and §3.
For universality in characteristic zero enumerate
all such enumeration programs i and interleave
their outputs, intersecting each output of program
i with the equation t₀=i in one more parameter.
The resulting single locus gives the desired
one table by specializing t₀ to each integer.
## 8. Bricks and the absence of layer bounds

For the two-vertex assertions in §§5–6 take m in §2
even. Pass to the algebra of modules with grading
modulo two. Explicitly take two diagonal copies of
the even part of S and two off-diagonal copies of
the odd part, with matrix multiplication. Denote
this algebra by B. Its trace is the sum of the
traces on the diagonal entries. It is symmetric
since the original trace has even degree and pairs
the parity spaces perfectly with themselves. It
is connected and split basic with two vertices,
and the Loewy length stays five. Indeed the radical
is the matrix version of the radical of S, with
its powers given by the same rule since each
homogeneous product has its lifts starting at
either vertex.

Use the same construction on the deformation.
The grading modulo two is preserved since h has
internal degree −2, so this gives a class h'∈HH²(B).
Its action is the parity-graded action of h, as
seen by lifting each homogeneous bar list from a
specified starting vertex, or by taking the bar
relative to the two vertex idempotents. Concretely
each projective graded term at an initial parity
lifts to the corresponding vertex projective,
and on every composable list the relative cocycle
uses the same f and dual action with the required
output parity. Forgetting parity detects zero of
a homogeneous Ext class since the ordinary Hom
complex is the direct sum of the two parity
components on forgetting a graded resolution.
Consequently the torsion tests are unchanged.
For test 2 replace k by the sum of both simples.
For tests 3–4 take the sum of the two lifts of W,
using both choices of parity for its top. This
follows from the cone argument of §3 on the two
vertex simples.

Use top parity zero for all X. The extra square-zero
maps to the socle in §6 now disappear, and the
intertwiner calculation gives pairwise Hom-orthogonal
absolute bricks. For §5 the same assertion follows
directly from the two scalar coefficients 1 and −t.

On any of the undecidable families an effective
upper bound for the exponent on positive instances
would decide the test by finite bar calculation.
A bound for the number of layers from the given
generator would give one for the exponent since
its square action is zero and exponents add under
extensions. Furthermore no other object strongly
generates the thick subcategory in such a fixed-field
example, since the object itself has finite exponent
and would therefore give a uniform exponent on the
whole subcategory. This completes both theorems.
