# What can changing the field do to a homological conjecture?

A guide for a reader of Auslander, Reiten and Smalø, 24 December 2026

Take an algebra with a fixed multiplication table over ℚ.
Extend scalars first to ℚ(t), where t is an indeterminate,
then consider instead the field obtained by adjoining a
square root of t³−t to ℚ(t).

**Can generalized Auslander–Reiten hold over the first field
and fail over the second?** The second field is the function
field of the curve y²=x³−x. Both have exactly one independent
variable. One can even replace the constants by the algebraic
closure of ℚ throughout, so they have identical algebraic
constants.

The answer is yes, even for a symmetric algebra. For ordinary
Auslander–Reiten such a distinction is impossible. For
Strong Nakayama it is impossible for a different reason.

Here are the three rules we will arrive at. All the new
results have status `proved/agent` without an independent
audit or owner check.

| Conjecture | What can affect the answer under field extension |
| --- | --- |
| Strong Nakayama | Only a threshold for the number of algebraically independent elements |
| Auslander–Reiten | Which finite separable extensions of the base embed in the new field |
| Generalized Auslander–Reiten | Both of those, and at the critical transcendence degree also which function fields embed, allowing purely inseparable extension |

We will explain the qualifications in the last line in §6.
The key calculation concerns a pair of points on a curve.
Sections 7–8 explain how to make one field require arbitrarily
larger counterexamples than another. A [separate guide](MOVING-THE-TABLE.md)
changes the multiplication table itself.

## 1. What a witness means

Use finite left modules over a finite-dimensional algebra A
over a field k. Write A_L=L⊗ₖ A when L is an extension
field. A witness means a module which violates the relevant
assertion.

* Strong Nakayama has a witness if M≠0 and Extⁱ(M,A)=0
  for **every** i≥0. We call this infinite grade. Degree
  zero includes Hom.
* Auslander–Reiten has a witness if M is nonprojective
  and Extⁱ(M,M⊕A)=0 for i>0.
* Generalized Auslander–Reiten has a witness if M has
  infinite projective dimension and Extⁱ(M,M⊕A)=0 for
  i sufficiently large.

For the last assertion the usual wording asks for pd M≤n
if the vanishing holds above n. The two versions agree
because a finite minimal resolution of length d>0 always
gives Extᵈ(M,A)≠0, by mapping a last projective summand
into A. We abbreviate the three assertions to SNC, ARC
and GARC respectively. For a symmetric algebra the
regular module is injective. Then ARC is Tachikawa II
in the symmetric case.

If M works, it keeps working under any field extension.
Indeed, extend a resolution one term at a time. Ext in
any fixed degree commutes with extension by linear algebra.
Projectivity is equivalent to solvability of linear equations
for a splitting of a free surjection. The same test on
syzygies checks finite projective dimension in any proposed
bound. All these facts also allow us to descend a condition
on a module already given by matrices over the smaller field.

**The difficulty is that new matrices may become available.**
For example, over ℝ the equation T²=−1 has a solution on
a plane. Over ℂ it has a solution on a line. Whether the
line and its conjugate can be combined on a plane will
turn out to matter to ARC.

### The construction used in the examples

The [guide to choosing the exceptions](../representation-at-infinity/CHOOSING-EXCEPTIONS.md)
explains why we can use the following result. Start with a
finite-dimensional algebra C described by a quiver with
relations. We can select some representations by requiring
a space to vanish, an arrow to be invertible, or a matrix
of paths to be invertible. Even an enumerable list of
such matrix tests of fixed arrow types is allowed. There
are two output algebras.

* In an ordinary algebra B the selected representations
  give exactly the modules of infinite grade. All their
  maps and extensions are the ones calculated over C.
* In a symmetric algebra R they give modules with the
  same maps and extensions and no projective summands.

In both constructions one can also test **every other**
possible witness. The test takes place on bounded complexes
over C whose cohomologies are selected representations.
Here a module in degree zero is the simplest complex. For
a general complex X, maps X→X[i] in the derived category
are calculated up to homotopy after resolving the source.
For a module these are Extⁱ for i≥0. For GARC, every
witness forces a nonzero such X having no maps to X[i]
for i sufficiently large. For ARC over B the vanishing
must hold for every i>0. Over R a map in a given degree i
on the complex can fail to lift to the stable module,
but it always lifts if there is no map X→X[−i−2].
These are the parts of [the selection theorem](../representation-at-infinity/notes/2026-12-24-152915-selecting-the-category-of-exceptions-by-an-enumerable-list-of-maps.md)
used below.

Roughly, a resolution of one starting simple carries
the tests. A failed matrix test produces extra homology
when we tensor the resolution with a chosen row. Repeating
the test infinitely often keeps that homology appearing.
One additional vertex makes this inconsistent with the
Ext vanishings needed for a counterexample.

## 2. Infinite grade and a two-dimensional example

Consider the quiver of two arrows a,b from vertex 0 to
vertex 1. Require a to be invertible. Identify the two
spaces by a. The other arrow now describes one operator T.

Take the prime field F, for example ℚ, and require that

    f(T) be invertible for every nonzero polynomial f over F.

A polynomial matrix test can use a and b alone. For
example to apply T²+1 to v, introduce a second variable
w, impose aw=bv and return bw+av. Once a is invertible,
the enlarged matrix on v,w is invertible exactly when
T²+1 is. The same device works for higher powers.

Over a field algebraic over F no nonzero finite-dimensional
module passes. Indeed an eigenvalue in an algebraic closure
has a nonzero annihilating polynomial over F. Over F(t)
we can take

    F(t)  ⇉  F(t),                 a=1,       b=t.

The resulting B therefore satisfies SNC over the algebraic
closure of F and fails SNC over F(t). The counterexample
has total dimension two. In fact its only nonzero
positive self-extension group has dimension one in
degree one. The quiver has global dimension one, and
the usual calculation sends two scalars u,v at the
vertices to

    (v−u, t(v−u)).

Its image in the two arrow spaces has codimension one.
This gives a GARC witness too. In this example no ARC
witness occurs over any extension, as will follow from
§3. For d independent variables take a d-dimensional
cube with a pair of forward arrows in each direction,
commuting across directions. Invert the first arrows
and all nonzero polynomials in the d remaining commuting
operators. The least example has dimension 2^d.
[The cube and its extensions](notes/2026-12-24-155446-a-prescribed-number-of-independent-parameters-before-strong-nakayama-fails.md)

### Why there is always a threshold for SNC

Choose a witness over L. Its finitely many matrix entries
generate a field E over k. Choose a maximal algebraically
independent subset t₁,…,t_d of these entries. The extension

    E / k(t₁,…,t_d)

is finite, since the remaining entries are algebraic.
Write F' for the lower field. Simply regard the module
as one over A_{F'}. Its dimension grows by the degree
of E/F'. It still has infinite grade.

To see why, a free resolution over A_E restricts to
one over A_{F'}. For the regular dual choose any nonzero
F'-linear functional λ:E→F'. The multiplication pairing
(x,y)↦λ(xy) is nondegenerate. So composing the maps to
A_E with λ on coefficients gives exactly the whole
complex of maps to A_{F'}. This works even for inseparable
extensions.

We now have a witness over a purely transcendental field
in d variables. Every extension of transcendence degree
at least d contains such a field. Taking the least possible
d proves the threshold rule. There is also the possibility
that no field has a witness.
[The general descent argument](notes/2026-12-24-155309-two-different-rules-for-how-a-change-of-field-can-create-a-counterexample.md#4-strong-nakayama-detects-transcendence-degree)

## 3. Rigidity and algebraic constants

For ARC there is one extra condition already in degree one,

    Ext¹(M,M)=0.

Such modules are called rigid. It has a useful consequence.
Over an algebraically closed field k **every rigid module
over an extension comes from k up to isomorphism**.

Here is the argument behind this statement. Record the
finitely many entries of the module matrices. They satisfy
polynomial equations for the module law. The complex
which calculates Hom and Ext¹ starts with changes of
basis and then possible changes of the action. More
explicitly the first three spaces for two modules U,V are

    Homₖ(U,V) → Homₖ(A⊗U,V) → Homₖ(A⊗A⊗U,V).

The first map takes a linear map f to the differences
a f(u)−f(a u). The second asks whether an off-diagonal
entry in a block triangular action respects multiplication.
The middle cohomology is Ext¹, by writing a short exact
sequence using a vector space splitting.

For U=V=M, rigidity means that the two ranks add to
the middle dimension. Keep minors witnessing those
ranks nonzero. By the Nullstellensatz there is a point
with entries in k satisfying these equations and
inequalities. Call the module there M₀. Now use the
same three spaces with source fixed at M₀ and target
varying. At the point M₀ the middle is still exact.
After keeping two such minors nonzero, ordinary pivoting
shows that the kernel of the first map has a basis varying
by rational formulas near that point. Hence the identity
map at M₀ lifts to a map to the original module with
nonzero determinant. This gives the desired isomorphism.

Over general k one can pass first to an algebraic closure.
Only finitely many elements algebraic over k are needed
for a model there. A further argument descends a positive
sum of copies to a finite **separable** extension of k
inside L. Take a normal field of definition and fix the
elements invariant under the automorphisms over L in its
separable part. Every conjugate of the model over this
fixed field becomes isomorphic to the same original
module over the algebraic closure. Restriction to the
fixed field then gives a filtration by copies of that
module after scalar extension. Rigidity splits every step.

Thus ARC fails over L exactly when it fails over some
finite separable extension of k which embeds in L. By
the primitive element theorem, this asks whether **one
of a list of separable polynomials has a root**.
[The proof including inseparability](notes/2026-12-24-155309-two-different-rules-for-how-a-change-of-field-can-create-a-counterexample.md#1-a-descent-argument-using-just-linear-equations)

This also proves the ARC assertion about the two-arrow
example. It has no counterexamples at all over algebraic
fields, where no nonzero complex can have selected
cohomology. So it has no ARC witnesses anywhere.

## 4. Why complex conjugation matters to ARC

We can make the root condition literal. Start over ℝ
with F=ℂ and the F-bimodule

    U=ker(F⊗_ℝ F → F),

where the arrow is multiplication. Use three vertices
0,1,2, each with algebra F, and arrows

    0 ── F ──→ 1 ── U ──→ 2,           0 ── F ──→ 2.

This means the arrow actions are maps out of the tensor
products of the indicated bimodules with the source
spaces. Set the two-step product to zero. Require that
the space at 1 vanish and that the direct arrow act
by an isomorphism. A selected module T(V) is just V
at 0 and 2, with the identity across.

The projective cover induced from 0 has kernel V at 1.
The next kernel is U⊗_F V at 2, which is projective.
So the only possible positive extensions are

    Ext²(T(V),T(W)) ≃ Hom_F(U⊗_F V,W).

Over ℝ the bimodule U has left F-dimension one.
This group is nonzero whenever V,W are nonzero.
It excludes **all** ARC witnesses in the two outputs
of the selection theorem. Indeed for a bounded complex
with extreme nonzero cohomologies T(V) in degree l
and T(W) in degree u the same group appears as the
maps to its shift by u−l+2. All other cohomology pairs
have smaller maximum degree since the global dimension
is two. This highest map survives in the symmetric case
too, by the negative-degree bound of §1.

Over ℂ the vertex algebra becomes

    ℂ⊗_ℝ ℂ ≃ ℂ × ℂ.

Multiplication over the new base has kernel consisting
of the two **off-diagonal** components. A module supported
on just the first factor at both vertices thus has
no positive self-extensions. But its conjugate has support
on the second factor. The two have a nonzero extension
between them. Putting them together loses self-orthogonality.

This is a connected example with ARC true over ℝ and
false over ℂ, and the same applies to Tachikawa II for
the symmetric output. For a general separable polynomial f,
use k[z]/(f) in place of F. The diagonal part of the
kernel on a field factor of degree d has dimension d−1
over that factor. So a single factor works just when it
has degree one.
[The calculation for any separable polynomial](notes/2026-12-24-155309-two-different-rules-for-how-a-change-of-field-can-create-a-counterexample.md#3-realizing-root-conditions)

## 5. What happens without rigidity?

GARC allows finitely many nonzero groups, possibly
including Ext¹. Its field dependence can therefore
involve genuine families of modules. But the problem
with putting conjugates together remains, since high
Ext must still vanish **between** them.

The construction that handles this uses the vector space
of all linear maps between two representations U,V of a
finitely presented algebra. For an operator x on them we
can use the two operations

    φ ↦ φ x(U),                    φ ↦ x(V) φ.

They commute with one another. We can ask for a matrix
of expressions in such operations to act invertibly.
The [pair construction](notes/2026-12-24-163338-testing-two-representations-against-each-other-by-all-high-extensions.md) makes eventual Ext vanishing
exactly the simultaneous success of any enumerable list
of these tests.

Here is the idea. Represent the input by a quiver with
three layers, so a letter goes from one layer to the next
and a distinguished link should be invertible. There are
enough layers for quadratic relations. Longer products
use names for intermediate answers. Put this diagram
twice, at the source and target of another triangular
algebra, with an intervening algebra H. The direct arrow
must identify the two copies and the component at H
must vanish.

The path **through H** still contributes to extensions.
Resolve the input on the left of that path, and use
the output on the right as a target for Hom. The
differentials along that resolution can be prepared
by a finite program acting on matrices as explained
in the [second guide](../representation-at-infinity/ONE-ORBIT.md#5-how-a-single-extra-test-can-remove-all-exceptions).
The variables of U travel with the resolution. The
variables of V come from applying Hom. A test is just
what is left of one block in the differential after
eliminating auxiliary entries. Different blocks occupy
disjoint pairs of summands. When a test fails, it
does so infinitely often. Passing all of them leaves
no Ext above degree two for the indicated modules.

The theorem also checks every other possible witness.
A nonzero bounded complex giving eventual self-Ext
vanishing forces all its cohomology pairs to pass.
One reason the proof works is that the computation
only uses the diagram of the **first** arrows between
two successive layers. This diagram has no relations.
Its path algebra is hereditary, so every bounded complex
splits there into its shifted cohomologies. A bad pair
cannot be hidden by a cancellation between several
degrees of the original complex.

### Apply it to an elliptic curve

Use the algebra ℚ[x,y]/(y²−x³+x). Its finite modules
are commuting matrices X,Y with Y²=X³−X. Print every
polynomial h on two pairs of variables over ℚ such that

    h(x,y,x,y) is nonzero in ℚ[x,y]/(y²−x³+x).

This is effective by division by the monic relation in y.
Use the two copies of the variables by precomposition and
postcomposition. Over an algebraic closure commuting
matrices have simultaneous triangular forms. Thus all
tests pass exactly when

    h(P,Q) ≠ 0  for all the printed h and all ordered pairs
    of joint eigenvalue points P,Q, including P=Q.

Indeed on the space of linear maps the two sides act by
the dual matrices on the source and the usual matrices
on the target. Every pair of diagonal entries occurs.

A point on the curve is called generic over ℚ if its
x-coordinate is transcendental over ℚ. Its only polynomial
relations are then consequences of the equation of the
curve. Taking h in just one coordinate shows that every
point used in a passing module must be generic.

Suppose the working field L has one independent variable
over ℚ. Let P be such a point and Q any conjugate over L.
Both belong to the eigenvalue list. The field generated
by the two points still has just one independent variable.
The tests say that every identity on (P,Q) also holds
on (P,P).

**This forces Q=P.** Indeed take rational functions in
the coordinates of P. The coordinates of Q generate
a finite extension of this field. Replacing Q by P
respects all relations by the tests, so gives a map
from that extension back into the first field, fixing
the first field. A field homomorphism is injective,
so the two tuples must coincide.

In characteristic zero, being fixed by all conjugations
means P was defined over L. Conversely, a generic point
in L gives a module on a line passing every test. We have
proved that at transcendence degree one, GARC fails in
the constructed example exactly when L contains the
field of the elliptic curve.

### Why a second variable changes the answer

Take two independent elements u,v. Intersect the curve
with the line y=u x+v. Its points solve a cubic. They are
generic and all conjugates are still on the line. Two
distinct ones determine the slope and intercept, so they
generate a field of transcendence degree two. This means
there is no relation between them except their respective
curve equations. In particular every printed h is nonzero
on that pair. Using multiplication on the finite extension
generated by one of the points gives the required module
over L.

This argument gives the following table.

| Transcendence degree over ℚ | GARC in the example |
| --- | --- |
| 0 | Holds |
| 1 | Fails just when the field contains a generic point of the curve |
| At least 2 | Fails |

Why is there no generic point over ℚ(t)? For a short
proof one can use formal derivatives of rational functions
in one variable. Suppose x(t) is nonconstant. The
differential dx/y is nonzero and has no poles, even at
infinity. At y=0 use dx/y=2 dy/(3x²−1). At a pole of x
its order is 2b and y has pole order 3b, so the differential
has order b−1≥0. But a rational differential with no
finite poles is a polynomial times dt, and every nonzero
one of these has a pole at infinity. This proves the
impossibility, even over the algebraic closure of ℚ as
constants.
[The proof of the whole example](notes/2026-12-24-163427-an-elliptic-function-field-and-a-rational-function-field-give-different-answers.md)

## 6. The general field rule for GARC

Here is the precise result for any A over k. Choose all
finitely generated field extensions E/k on which A has a
GARC witness. Each uses finitely many independent variables,
say d. For a working field L/k let l denote its transcendence
degree. Each E gives a sufficient condition for failure,
as follows.

| Comparison | Condition contributed by E |
| --- | --- |
| l<d | None |
| l=d | E embeds over k into the purely inseparable closure of L |
| l>d | The elements of E separably algebraic over k embed over k into L |

GARC fails exactly when **some** E contributes a condition
that holds. In characteristic zero the purely inseparable
closure is L itself. In characteristic p it consists of
elements of an algebraic closure whose p^m-th power lies
in L for some m.

The last line is the useful direction. Every witness
is already defined over a field generated by its entries.
Why can we sometimes trade this field for a different
one with more independent variables?

The ranks of two consecutive maps in a complex determine
whether the middle term is exact. Keep a minor of each
of those ranks nonzero. For Ext between a pair of modules
the entries of the maps can be taken polynomial in the
two actions, by using the bar resolution. Thus if no
polynomial nonzero on the diagonal becomes zero on a
conjugate pair, vanishing on the diagonal carries over to
that pair. Restriction of scalars then works because all
the conjugates have the required vanishings between them.

One extra variable always suffices for the line argument
of §5 after matching the separable constants. To see
the geometry, view a d-dimensional function field as
a curve over a field in d−1 independent variables. We
need the curve to stay irreducible over the algebraic
closure of these constants. The [proof with ratios of
parameters](notes/2026-12-24-163954-one-extra-transcendental-parameter-removes-the-dependence-on-the-variety.md#2-reducing-the-field-to-a-curve)
obtains this over finite fields too. It takes coordinates
vanishing at a smooth point and uses the ratios of the
first d−1 to the last. We now have two variables left
for the slope and intercept of the line. Two distinct
conjugate points recover them, exactly as before.

In particular, when k is algebraically closed, if there
is failure anywhere, take the least degree d where
failure occurs. Below it the answer is always yes.
Above it the answer is always no. **Only at d can
the geometry of a particular field matter.** Here yes
and no refer to the assertion of GARC.

There is also a converse construction. The exact rule
for the allowed lists of E is in
[the classification](notes/2026-12-24-163738-the-extension-fields-giving-failure-of-generalized-auslander-reiten.md#2-classification).
It yields a connected symmetric algebra giving the same
GARC answers on all extensions as any given algebra A.
Every failure on the new algebra has a witness with
Extⁱ=0 for i>2, even if the original witnesses require
a larger bound. This uses [four copies of the cycle
construction](notes/2026-12-24-163558-one-finite-presentation-for-point-and-conjugate-pair-conditions-of-unbounded-arity.md#2-four-cycles-of-the-same-size)
to work with as many coordinates as the list requires.

## 7. Counting how large a counterexample must be

Let us return to ARC. Knowing that a counterexample
exists leaves one obvious question. How far up in
dimension do we have to look?

For one family there is an exact formula. Take a program
that prints integers. Count only distinct integers.
Let t be the number printed, possibly infinite. Then
the associated algebra satisfies

    t finite      smallest dimension of a witness = 3(t+1),
    t infinite    no witness.

This works both for ARC and for Tachikawa II on the
respective ordinary and symmetric outputs. In the
ordinary example even the smallest nonzero module of
infinite grade has that same size. There is just one
witness of minimum size, up to isomorphism.

### How can a minimum count outputs?

Take the marked cycle of the [first guide](../representation-at-infinity/REALIZATION.md#3-two-ways-of-walking-around-a-circle).
On the example with n states in addition to the root,
its forward permutation W returns the root for the first
time at step n+1. The inverse returns then as well.
Compare two ways of visiting two copies of the states,
alternately and consecutively. The comparison is given
by matrix equations. Each time a new integer appears,
require that there be one further step without a return.

This alone explains why the example of size n+1 passes
when n≥t. To get a lower bound one must control *every*
solution of the equations, including ones which do not
look like cycles. The [deletion calculation](../representation-at-infinity/notes/2026-12-24-153957-exceptional-modules-of-a-prescribed-minimum-size-by-testing-returns-to-a-root.md#3-deletion)
proves that the basic comparison has a nonzero root
space E on every nonzero finite solution. Passing the
first return test splits off a copy of E from the state
space. Removing it gives a solution of the same kind
with the remaining tests. Thus after t tests the total
dimension is at least (t+1) dim E. At equality with
t+1, undoing these deletions gives back exactly the cycle.

The quiver used for the equations has three layers.
This accounts for the factor three. Two more steps are
essential. The cycle has no positive self-extensions
over that quiver. And cutting a complex to obtain an
ordinary module, or using the extra functional in the
symmetric construction, cannot produce a smaller witness.
The [size estimate](../representation-at-infinity/notes/2026-12-24-154222-the-first-cohomology-degree-and-the-exact-minimum-size-of-a-witness.md) bounds the dimension
from below by that of the first nonzero cohomology group.
Together these observations give the [exact minimum](../representation-at-infinity/notes/2026-12-24-154357-the-smallest-counterexample-can-count-every-output-of-a-program.md#1-two-families).

Already over ℚ the multiplication table of an entire
family can depend affinely on **one scalar** and have
constant dimension. At positive integer parameters,
the programs can enumerate all computably enumerable
sets. There is no bound on the finite minimum in terms
of that algebra dimension. There is not even a computable
bound in the parameter.

## 8. Choosing the fields and the smallest witnesses together

A cycle can also record a polynomial f. Number its n
unmarked positions from 0. Two blocks of the comparison
send position i to positions 2i and 2i+1 when available,
with a modification suppressing the first step 0→0.
Reading the binary digits of n−1 can now execute a
prescribed finite sequence of additions and multiplications.
A scalar z at the root is required to satisfy f(z)=0.
No new self-extension arises when the root is simple,
because f(z+εa)=0 with ε²=0 forces f'(z)a=0.

Different lengths can carry different polynomials.
We test at a given length by looking just for the first
return at that step. A useful feature of the equations
is that for two representations of root dimensions e,e'
in the three-layer algebra they give

    dim Hom − dim Ext¹ + dim Ext² = e e'.

All higher Ext vanish. Now suppose we have an ARC witness,
possibly coming from a complex. At the lowest cohomology
take a simple subobject M in the selected category, and
at the highest a simple quotient N in that category.
Their Ext² must be zero, by the same extreme-degree
argument as in §4 and the long exact sequences. The
formula forces a nonzero Hom, so M and N are isomorphic.
If the common root dimension is e, then

    e² ≤ dim End M ≤ e.

The last inequality holds because End M is a division
ring acting on the nonzero root space. Thus e=1 and
Ext¹(M,M)=0. We have recovered a **rigid representation
with a scalar root** from any possible counterexample.
This is the reason polynomials really control the answer.
[The equations and the exclusion argument](notes/2026-12-24-160042-which-extension-fields-admit-an-auslander-reiten-witness.md#5-excluding-all-other-witnesses)

For a fixed finite base field 𝔽_p this gives a particularly
sharp answer. The positive extension degrees n where ARC
can fail on a fixed algebra are exactly the sets with
the following two properties.

1. If n belongs, every multiple of n belongs.
2. Membership has the form “there exists u such that
   for every v a certain computable test on n,u,v
   passes”, with u,v natural numbers. This is called
   a Σ⁰₂ condition.

The first property is ordinary ascent of counterexamples.
For the second, guess a module and then check one Ext
degree at a time. Conversely, irreducible polynomials
of degree n detect exactly the multiples of n. Give
each proposed u its own length and exclude that length
when a v fails. The same result works for Tachikawa II.

One fixed algebra can therefore have ARC true over 𝔽_p
and false over every proper finite extension, with the
smallest witnesses eventually larger than **any computable
function of the extension degree along prime degrees**.
Use lengths at least as large as the time by which all
halting programs among the first n have halted. An
incorrect time can eventually be rejected, so the rule
is of the permitted form. Prime extension degrees prevent
smaller divisor degrees from supplying another witness.
[The fixed algebra examples](notes/2026-12-24-160042-which-extension-fields-admit-an-auslander-reiten-witness.md#7-examples-on-one-fixed-algebra)

The [integral version](notes/2026-12-24-161559-one-integral-algebra-prescribes-the-finite-fields-giving-counterexamples.md)
allows the characteristic to vary as well, with one
integer multiplication table. An example can satisfy
ARC over ℚ, even over every extension of ℚ of any chosen
bounded degree, yet fail over every prime field. The
minimum witness dimension can again eventually exceed
every computable function of the prime.

I find the pair calculation the most useful lesson here.
For SNC the regular module is a fixed target, so restricting
scalars works directly. For ARC rigidity keeps the field
of definition algebraic. For GARC the test between two
different conjugates survives as a separate condition.
For a given algebra I would ask which concrete features
of its representations can identify the critical degree
for GARC. There cannot be an algorithm for all tables,
even starting from rational tables and taking algebraic
closures. In §7 the same families control GARC and give
failure over **every** extension or **none** according
as the number of outputs is finite or infinite.
