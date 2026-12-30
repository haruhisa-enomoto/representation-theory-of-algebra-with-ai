# One extra transcendental parameter removes the dependence on the variety

Date: 2026-12-24T16:39:54+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

The [classification of GARC over extension fields](2026-12-24-163738-the-extension-fields-giving-failure-of-generalized-auslander-reiten.md)
uses a condition on pairs of conjugates. It has an equivalent
description just in terms of field embeddings. In particular
over an algebraically closed base, among extensions of equal
transcendence degree **at most one degree** can distinguish
two answers. An elliptic curve shows that this degree can
already be one.

## 1. The rule

Let E/F be finitely generated, L/F any field extension, Ω
an algebraic closure of L. Write

    d=trdeg_F E,           l=trdeg_F L,
    F₀ = the elements of E separably algebraic over F.

Use L^{pi} for the purely inseparable closure of L inside Ω,
equal to L in characteristic zero. All embeddings below
are over F. The condition that there be some ι:E→Ω with

    ker(σι · τι : E⊗_F E→Ω) ⊆ ker(E⊗_F E→E)         for all σ,τ over L     (1)

where the last map is multiplication, is exactly the
following.

| Degree | Condition |
| --- | --- |
| l<d | impossible |
| l=d | E embeds in L^{pi} |
| l>d | F₀ embeds in L |

In (1) use automorphisms of Ω over L. Necessity and the
first two lines are [the elementary field calculation](2026-12-24-163738-the-extension-fields-giving-failure-of-generalized-auslander-reiten.md#1-a-field-condition).
The new point is sufficiency in the last line. For d=0
this follows at once since E/F₀ is purely inseparable.
For d>0 we use a rational family of curves and the same
line argument as in [the elliptic example](2026-12-24-163427-an-elliptic-function-field-and-a-rational-function-field-give-different-answers.md#2-two-independent-parameters-always-suffice).
We include the construction to handle finite F and
inseparable extensions.

## 2. Reducing the field to a curve

Call an extension regular here if it is separably generated
and the base is algebraically closed in it. We first prove
the following fact.

> For a finitely generated regular E/F of transcendence
> degree d>0 over a perfect F, there are d−1 algebraically
> independent t_i in E such that E/C is regular of
> transcendence degree one for C=F(t₁,…,t_{d−1}).

Take a separating transcendence basis x₁,…,x_d, so that
E is finite separable over F(x₁,…,x_d). Over a perfect
field one can choose such a basis. To recall an elementary
justification in characteristic p, [E:E^p]=p^d by computing
the absolute Frobenius degrees across a finite extension
of a rational function field. Adjoin elements successively
to E^p until reaching E, each step of degree p. These d
elements are algebraically independent over F by grouping
a putative polynomial relation by exponents modulo p and
using perfection, then taking p-th roots to lower the
degree of the relation. They give a separating basis:
for the resulting rational function field K we have
E=K E^p and hence E=K E^{p^r} for every r. For r large
the p^r-th powers of a finite algebraic generating tuple
are separable over K, as required.

Write E=F(x₁,…,x_d,y) by the primitive element theorem.
Clear denominators in the minimal polynomial for y. Pick
a point (a₁,…,a_d) over an algebraic closure of F where
the leading coefficient and discriminant are nonzero,
and any root b there. All these values belong to a single
finite Galois extension F₁ of F. For each i let g_i be the
minimal polynomial of a_i over F and set

    z_i=g_i(x_i),        s=z_d,         t_i=z_i/s       (1≤i<d).

The z_i are algebraically independent. The extension of
F(t₁,…,t_{d−1},s) by E is finite separable, since each
g_i(x_i)=z_i is separable over the rational functions
and so is the further y equation.

Here is the reason for choosing the ratios this way.
There is an embedding

    E ↪ F₁(t₁,…,t_{d−1})((s))

with the indicated values of the t_i,s. First solve the
equations g_i(x_i)=s t_i, with t_d=1, by series in s
starting at a_i. At each order the new coefficient is
determined by g_i'(a_i)≠0. Then solve for y starting at b
by the same argument. Since the prescribed z_i are
independent, this defines the field embedding. The last
polynomial is the minimal one, so its root extends the
map on the rational functions.

Any element of this series field algebraic over C lies
in F₁(t₁,…,t_{d−1}). Indeed the s-valuation of a nonzero
element algebraic over the constant field is zero, by
the polynomial relation. Subtract its constant coefficient
to see it is constant. Intermediate fields of the finite
Galois extension F₁(t₁,…,t_{d−1})/C are constant extensions,
by its Galois group acting on F₁ alone. Hence the relative
algebraic closure of C in E is also a constant extension.
It must equal C since F is algebraically closed in E.
This proves the fact.

## 3. Intersecting by a line

In the regular case use §2 to write E=C(x,y) as the
function field of an irreducible plane curve P(x,y)=0
over C. Here x is a separating variable, and y generates
the finite separable extension. A rational function field
can use y=0. Use the primitive irreducible equation in C[x,y].

We recall why P is absolutely irreducible. For a finite
Galois extension C'/C, the intersection with E in an
algebraic closure is C. Thus E and C' are linearly
disjoint by Galois correspondence. After adjoining a
separable closure of C the extension is still separable
over the rational functions in x, so further purely
inseparable constant extensions are linearly disjoint
as well. This gives irreducibility over the algebraic
closure, using primitivity of the coefficients as
polynomials in x. A factorization over any larger field
would then be possible over the algebraic closure by
applying the weak Nullstellensatz to the factor equations.
In particular E⊗_C E is a domain.

Embed C in L and take u,v in L algebraically independent
over C, possible when l>d. Intersect the curve with

    y=u x+v.

The polynomial P(X,u X+v) has positive degree in X since
the top homogeneous part at (1,u) is nonzero. Choose
a root in Ω. Its two coordinates have transcendence
degree one over C: if both were algebraic, the equation
would give a dependence of u,v. Thus they give the
required embedding ι of E into Ω. Concretely x is
transcendental, since an algebraic x cannot annihilate
all the coefficients of the primitive P in y, and would
force y algebraic.

All conjugate pairs agree on C and lie on the same line.
Two equal points satisfy (1). Two different ones jointly
recover u,v by slope and intercept. Their combined
transcendence degree is therefore two over C and their
two x-coordinates are algebraically independent. Hence
evaluation of E⊗_C E at this pair is injective. Indeed
localizing at the nonzero polynomials in the two x
variables gives a finite-dimensional domain over the
rational function field, hence a field. It follows that
the kernel on E⊗_F E is just the kernel of passage to
E⊗_C E, contained in the multiplication kernel. This
proves (1) for all pairs at once.

## 4. Constants and inseparability

In general first identify F₀ with its given image in L.
It is finite over F, as is seen by taking a transcendence
basis of E/F and noting that constant algebraic extensions
preserve degree on adjoining independent variables. Pass to
the perfect closure F' of F₀, the compositum E'=EF' and
L'=LF', using the unique purely inseparable identifications.
This does not change the relevant transcendence degrees or
the automorphism group of Ω over the working field. The
field F' is algebraically closed in E'. In positive
characteristic, a sufficiently high p-power of any element
of E' algebraic over F' lies in E and is algebraic over F.
A further p-power is separably algebraic over F and thus
lies in F₀. The element was already in F'. In characteristic
zero this is immediate.

Apply §§2–3 to E'/F' and L'/F'. Restrict the embedding to E.
The multiplication and pair maps on E⊗_F E factor through
the corresponding maps for E'⊗_{F'} E'. Thus (1) follows.
This proves the table.

## 5. What this says about generalized Auslander–Reiten

For any fixed finite-dimensional algebra A/k and any
extension L/k, GARC fails over L if and only if **at
least one** of the following holds.

1. Some finitely generated extension E/k of transcendence
   degree d=trdegₖ L, on which GARC fails
   for A, embeds in L^{pi} over k.
2. Some finitely generated extension E/k of strictly
   smaller transcendence degree, on which GARC fails
   for A, has its separable algebraic constants embedding
   in L over k.

Here no effectivity assumption on k is needed. Use
[the restriction argument](2026-12-24-163738-the-extension-fields-giving-failure-of-generalized-auslander-reiten.md#3-from-any-given-algebra-to-these-field-conditions)
directly with k for F, and descend any witness to the
field generated by its entries over k for the converse.
In particular one can replace L^{pi} by L in 1 when
quantifying over *all* such E, as the witness itself
descends across a purely inseparable extension.

For algebraically closed k, if there is failure anywhere,
take the least transcendence degree d where it occurs.
It is finite by the entries of a witness. Below d there
is no failure, and above d there is always failure.
At d the embedding condition can still distinguish
fields. The [curve calculation](2026-12-24-163427-an-elliptic-function-field-and-a-rational-function-field-give-different-answers.md)
gives the example after extension of constants to the
algebraic closure of ℚ. If k has infinite transcendence
degree over its prime field, failure anywhere already
implies failure over k in the algebraically closed case.
Indeed descend the table of A to a finitely generated
F⊆k and apply the strict inequality in §1.

More generally, if two extensions of k have identical
available separable algebraic constants, failure on one
implies failure on the other whenever its transcendence
degree is strictly larger. This shows exactly where
a comparison of function fields is needed in the
classification.
