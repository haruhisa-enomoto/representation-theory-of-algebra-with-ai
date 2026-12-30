# Multiplication of binary forms gives the ordinary algebra over every field

Date: 2026-12-25T17:41:32+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Here is an ordinary presentation for the algebra carrying
the [sequence of graphs](2026-12-25-160720-one-comparison-on-the-projective-line-over-every-field.md).
The arrows and relations can be written down before
introducing any complexes. The two hereditary pieces
are Kronecker quivers. Between them we ask for equalities
of binary forms and retain the coefficients expressing
these equalities by the equation of the diagonal. This
explains both the extra arrows and how the weights act
on them. It is the ordinary algebra from [the six
generators](2026-12-25-161333-one-map-of-complexes-and-a-module-in-the-lowest-degree.md#4-the-input-over-every-field-consists-of-ordinary-modules).

Sections 1–5 give the algebra, the modules and the
ordinary Ext comparisons by linear algebra, including
the multiplicities in the original orbit. Section 6
identifies the construction with the projective line.
Sections 7–8 use the successor to give **one integral
algebra and module** working over every field. The
minimal projective resolutions can be chosen integrally
as well. The Betti numbers for the resulting ARC
witness grow as the fifth power. The step constructing
the successor still uses the geometry of the line.
All internal results cited here have status proved/agent.

## 1. Three rules for multiplying pencils

Write S_j=k[X,Y]_j for binary forms of degree j,
with S_j=0 for j<0. A pencil C means two maps

    X_C,Y_C : C₋ ⇉ C₊.

For example take C(n)=(S_{n−1} ⇉ S_n) by multiplication,
for n≥0. Use subscripts C,D on X,Y to indicate
which space they act on and suppress identity factors.

For two pencils C,D here are three maps ∂ from a
space of coefficients to a space of expressions.
Write CᵢDⱼ for Cᵢ⊗Dⱼ. The subscripts on ∂ record
the change in total degree.

    ∂₀ : C₋D₋ → C₊D₊
           w ↦ (X_C Y_D − Y_C X_D)w

    ∂₋₁ : (C₋D₋)² → C₋D₊ ⊕ C₊D₋
           (v,w) ↦ (X_D v+Y_D w, −X_C v−Y_C w)

    ∂₁ : C₋D₊ ⊕ C₊D₋ → (C₊D₊)²
           (v,w) ↦ (Y_C v+Y_D w, −X_C v−X_D w).

For C=C(i), D=C(j), with i,j≥0, each ∂ is
injective and its cokernel is S_{i+j+t} for ∂_t.
For t=0 multiply the factors. For t=−1 multiply
and add the two results. For t=1 multiply the two
results by X and Y respectively, then add.

Indeed view these as polynomials in two separate
pairs of variables before multiplication. The two
square matrices in the last two rules have determinant
up to sign the nonzero polynomial

    Δ = X_C Y_D − Y_C X_D.

So all three maps are injective. Their images are
killed by the indicated multiplications, which are
onto by splitting monomials. Counting dimensions
proves the assertions, also for a zero index.

We need one more operation on a pencil, substitution
of X²,Y². Define

    (φC)₋=C₋⊕C₋,               (φC)₊=C₊⊕C₋,
    X_{φC}(u,v)=(X_C u,v),      Y_{φC}(u,v)=(Y_C v,u).

For C(n) this is C(2n). Indeed in degree 2n−1 take
X u(X²,Y²)+Y v(X²,Y²). In degree 2n take
a(X²,Y²)+XY b(X²,Y²). In these coordinates multiplication
by X and Y gives exactly the two displayed maps.

## 2. The presentation

Work over any field k, with finite left modules.
There are six vertices grouped in the order

    dual pencil C*       →       E       →       H       →       pencil D.

The first two spaces are C₊* ⇉ C₋* with arrows dual
to X_C,Y_C. The last two are D₋ ⇉ D₊. E,H are
single spaces. The star means vector-space duality.
It only serves to write a map Cᵢ*→Dⱼ as a tensor.

Take these arrows, with pairs meaning two independent
maps of the given type.

    p₀,p₁ : C₊*→E,             M,N : C₋*→E,         u : (φC)₊*→E,
    t,g,h : E→H,
    q₀,q₁ : H→D₊,              V,Z : H→D₋.

In particular u consists of two arrows. Write

    A=(p₀,−M),        B=(p₁,−N),             p̄=(p₀,0)

for maps from (φC)₊* to E. Use the following four
expressions in the corresponding spaces on the
right of §1. Composition is from right to left.

    r  = q₀ t p₀ + q₁ t p₁
    s  = (q₀ t M + q₁ t N, −V t p₀ + Z t p₁)
    d₀ = q₀ t A + q₁ t u − Y_D V t p̄
    d₁ = (q₀ h u + q₁ g B, −q₀ t u − q₁ t B).

For **each** expression in the table take an extra
unknown w in the indicated coefficient space. Each
of its components as a map between vertex spaces is
another arrow from the left pencil to the right.
The entire list of defining relations is

    expression       rule         pencils          equation
    r                ∂₀           C,D              r  = ∂₀ w_r
    s                ∂₋₁          C,D              s  = ∂₋₁ w_s
    d₀               ∂₀           φC,D             d₀ = ∂₀ w₀
    d₁               ∂₁           φC,D             d₁ = ∂₁ w₁.             (1)

For example the first equation in terms of maps is

    q₀ t p₀ + q₁ t p₁ = Y_D w_r X_C* − X_D w_r Y_C*.

In the last two rows expand φC using §1, including
the identity entries, so no extra vertices occur.
Equations are equalities of parallel paths extended
linearly. They may contain individual arrows, which
one can eliminate. No minimality is required.
This defines a finite-dimensional ordinary algebra A₀
since every arrow goes forward in the six vertices.

### A module for each nonnegative integer

Put C=D=C(n), E=H=k and

    p₀=Xⁿ,     p₁=Yⁿ,       q₀=−Yⁿ,     q₁=Xⁿ,        u=XⁿYⁿ,
    t=g=h=1,                 M=N=V=Z=0.

The expressions in (1) all multiply to zero in §1.
Thus there is **exactly one** choice of the remaining
arrows. Call the module L_n. For instance w_r is the
quotient

    ((Y_C X_D)^n − (X_C Y_D)^n)/(X_C Y_D − Y_C X_D).

At n=0 the arrow w_r has zero domain and w_s,w₀,w₁
are zero too. Thus L₀ is simply four lines on the
occupied vertices, with the indicated scalars.
Both blocks grow by the familiar Kronecker rules,
a preinjective on the left and a preprojective on
the right. The equation for r expresses the
ordinary graph condition. The two d rows compare
squaring by substitution with applying the graph
twice, using the intermediate value u.

## 3. Why there are no further equations in the resolution

The ordinary algebra has global dimension at most two.
Here is a direct verification, also useful for computing
Ext without bundles.

In the path algebra all paths through a relation have
just an initial path inside the first pencil and a
final path inside the last. For fixed initial and
final vertices the resulting linear combinations
are independent. To check this project to the paths
through the extra arrows w of (1), which are
disjoint for the four rows. Dualizing on these
finite path spaces gives exactly the four maps ∂
in (1) with C,D each an injective pencil of one
of these forms,

    k ⇉ 0,                        k² ⇉ k  by the projections.

Indeed in the first pencil take duals of path spaces
from the fixed initial vertex to the two vertices.
In the second take duals of path spaces from the
two vertices to the fixed final vertex. Concatenation
on the two sides gives precisely the pencil maps.
A path using an extra arrow consists of the choice
of its two ends and one such path on either side,
which gives the asserted tensor coordinates.

For these arguments we need surjectivity of ∂.

* For ∂₀ the last pencil either has D₊=0 or has
  its two projections, so it suffices that the
  images of the two maps of the first pencil span
  the target. This holds also for φC by its formula.
* For ∂₁ it suffices to use the term with D₋, since
  (Y_D,−X_D) is onto D₊².
* For ∂₋₁, if either target vertex of a pencil is
  zero the assertion follows from the other pair
  of projections, or the output is zero. With two
  projection pencils, in the first input tensor v
  a matrix entry contributes its row via column 1
  and its column via row 1 with sign. In w use
  column 2 and row 2. Thus the off-diagonal entries
  of the two matrices give the four separate outputs.

This proves independence, in particular of all the
relation multiples together. For clarity, resolve a
simple at vertex i by the vertex projective, then the
sum of target projectives of arrows from i, then
the sum of terminal projectives for the relations
starting at i. The second differential splits off
the initial arrow in each term of a relation. Before
passing from paths to the quotient, every nonempty
path splits uniquely in this way. The relations with
a nonempty prefix are precisely the ones already
killed in the individual arrow summands. Independence
from these and from one another proves injectivity
of the last differential and exactness at the arrow
terms. A relation ends in the last pencil, so its
terminal projective has no further relations. All
arrows act by zero on the vertex simples, which
exhaust the simples by directedness. This proves
the bound.

Equivalently, one can use the usual three terms
for a variable module, with one vertex summand,
one arrow summand and one relation summand per
corresponding generator. Each term uses the
projective at the end tensored with the space at
the start. The differentials for arrows take the
difference of the two actions. In a relation split
each path at each successive arrow. This gives a
complex by telescoping. The simple calculation
proves exactness for it by filtration, since its
terms before taking homology are exact functors
of the module. Thus to compute [L_i,L_j] one may
form the two matrices of changes of bases and
linearizations of (1).

The entire algebra and all L_n can be formed integrally
with finite free underlying groups. Indeed in the
independence argument projection to w has full column
rank in every characteristic, so the integral map
has torsion-free cokernel by integer diagonal reduction.
In §1 the sequences ending in multiplication are
exact integrally by the same argument, giving the
unique integral w's.

## 4. Projective multiplicities on the opposite side

For a vertex i write S(i) for its simple. Here are
the dimensions of Extʲ(S(i),L_n) for j=0,1,2.

    i                         j=0          j=1          j=2
    C₊*                        0            0            3n+2
    C₋*                        0            3n+1         0
    E                          0            2            0
    H                          0            4n+1         0
    D₋                         0            n+2          0
    D₊                         n+1          0            0

In particular A₀ has global dimension exactly two.
Over the opposite algebra the Betti polynomial of
the vector-space dual of L_n is

    n+1 + (8n+6)z + (3n+2)z².                                           (2)

Indeed the Ext groups count the projective summands
of the minimal resolution since all simples are scalar.

For the last four rows, there are only the spaces at
the vertex and at the heads of the outgoing arrows.
Every map in this test except at the sink is injective
by looking at just one outgoing arrow.

For C₋* the three dimensions before taking cohomology
are n,8n+5,4n+4. The first map is injective since w_r
on L_n is an isomorphism from S_{n−1}* to S_{n−1}
by the geometric sum in §2. For n≥1 the last map
is onto already on the w's. In fact put C=(k ⇉ 0)
and D=C(n) in (1). The targets for s,d₀ are filled
since X_D,Y_D span S_n together and φC is the pair
of projections. For d₁ this pair of projections
suffices. There is no target for r. At n=0 the
d₁ row still has this pivot. For s,d₀ use the
arrows N and the second component of u, respectively.

For C₊* the dimensions before taking cohomology
are n+1,3n+3,5n+4. The first map is injective.
Indeed the two internal arrows of C* have zero
common kernel for n>0, and at n=0 one uses p₀.
There is an exact sequence of vector spaces obtained
by retaining only the two internal arrows, p₀,p₁
and the r row,

    0 → S_n* → (S_{n−1}*)² ⊕ k² → S_n → 0.                              (3)

The two maps compose to zero by r. The last map is
onto for n>0 since w_r is invertible and X_D,Y_D
span the output. For n=0 either p variation suffices.
Counting dimensions gives exactness in the middle.
After this, d₀ detects the remaining u arrow by the
nonzero coefficient q₁=Xⁿ. The only remaining arrow
variation is the second component of w₁ on the
C₊ summand. Its map by ∂₁ is injective by §1 with
C=C(0). This proves the first row.

## 5. An ordinary extension proof of the one direction

We prove from (1) that in all characteristics

    [L₀,L_n]=0    for n>0,        [L₀,L₀]=k in degrees 0,1 only.         (4)

Brackets include Hom. The Euler characteristic is zero
by §4, adding the alternating sums of the rows at
C₊*,E,H,D₊. These are exactly the composition factors
of L₀. Hom is zero for n>0 because q₀,q₁ in the target
are independent whereas their sum in the source is
zero. This kills the H component of any map, hence
the E and D components. The first step of (3) kills
the C component. For n=0 all four scalars have to
agree, giving just the identity up to scalars.

It remains to see all extensions

    0 → L_n → U → L₀ → 0.

Choose vector space splittings and write δ for the
upper-right blocks of arrow matrices. A change of
splitting adds the usual difference of actions at
the two vertices. Use t to identify the two scalar
spaces, taking δt=0. Write g',h' for δg,δh afterwards.
They are independent of the remaining changes at E,H.

In D the quotient pencil (0 ⇉ k) is projective,
so that the D pencil is simply C(n)⊕C(0).
Consequently δq₀,δq₁ are polynomials of degree ≤n
in z=Y/X on the chart X=1. Similarly δV,δZ have
degree ≤n−1. There are no variations of M,N since
the C₋* of the quotient is zero. In particular the
s row gives δV=δZ, since the w_s of both modules are
zero by §1 and no component of δw_s is available.
Write

    A(z) = −δq₀(z)−δq₁(z),                     v(z)=δV(z).

### Evaluating the two pencils

We can evaluate (1) at z without knowing the lift
of the left Kronecker pencil. Namely take a vector
b₊ in its C₊* over k(z) projecting to 1 in the
quotient and satisfying

    Y_C* b₊ = z X_C* b₊,                   b₋=X_C* b₊.

Such a lift exists since Y_C*−z X_C* is surjective
on the subrepresentation, by injectivity of
multiplication by Y−zX on binary forms. On the
right evaluate S_n,S_{n−1} at (1,z), so the two
arrows in D are read as 1,z. For the quotient at
D₊ use its ordinary scalar. Let a(z),b(z) be the
upper components of p₀ b₊, p₁ b₊ respectively.
Their lower components are both 1. Applying the
first row of (1) gives

    −zⁿ a(z)+b(z)=A(z),

because ∂₀ evaluates to zero. This equality holds
for any lift.

At φC take the plus vector (b₊(z²),z b₋(z²))
and the minus vector (b₋(z²),z b₋(z²)). By the
formula in §1 these satisfy the same two equations
with X_{φC}*,Y_{φC}*. Let u'(z) be the upper
component of u on this plus vector, whose lower
component is 1. For d₁ read the first output plus z
times the second. Now both ∂₀ and ∂₁ evaluate to zero,
and the upper components of d₀ and d₁ read

    −zⁿ a(z²)+u'(z)−A(z)−z v(z) = 0,
    (1−z)(−zⁿ u'(z)+b(z²)−A(z)) + g'−zⁿ h' = 0.

Multiply the first by (1−z)zⁿ and add. This gives
an equation in polynomials,

    (1−z)(A(z²)−(1+zⁿ) A(z)−z^{n+1}v(z)) + g'−zⁿ h' = 0.                 (5)

In particular no choice of the rational lift remains.

### Splitting the extension

For n>0 evaluation of (5) at 0 and 1 gives
g'=g'−h'=0. The kernel on A,v in the parentheses
has dimension one. Indeed v fills degrees n+1
through 2n, and for each i=1,…,n the column A=z^i
has lowest term −z^i. This already gives 2n pivots
in degrees 1,…,2n, and there are 2n+1 variables.
The kernel is spanned by A=1−zⁿ, v=0. This is
precisely the change of the common splitting of E,H,
up to sign.

At n=0 the equation says (z−1)A+g'−h'=0,
so A=0 and g'=h'. The common variation of g,h
is free. Giving both that upper entry and all other
variations zero satisfies every row of (1), since
q₀ u + q₁ B vanishes at weight zero.

In either case we can thus arrange A=v=g'=h'=0
after subtracting that extension if applicable.
Since δq₀+δq₁=0, changing the splitting at D₊
kills both. The r equation is now exactly the
kernel calculation (3), so a change of splitting
at C₊* kills the two internal arrow variations
and δp₀,δp₁. As at the end of §4 the d₀ and d₁
equations then force the remaining u and w₁
variations to vanish. The extension splits.
This proves (4) by the calculation of Hom and
the Euler characteristic.

## 6. Identification with the projective-line construction

This section verifies that the [successor on graphs](2026-12-25-162711-four-evaluation-cones-give-the-successor-on-the-two-kronecker-blocks.md#3-the-four-cones)
acts on these very modules. It is unnecessary for
(2) or (4). Use cochain conventions, the perfect
derived categories and their finite directed models.

### The three diagonal resolutions

For a complex F on the projective line use the pencil

    C₋=RΓ F(−1),                 C₊=RΓ F

with the two multiplications by X,Y. This is the
Kronecker description by 𝒪,𝒪(1), equivalently the
resolution with differential Y X_C−X Y_C from
C₋⊗𝒪(−1) to C₊⊗𝒪. Use G for the complex giving D.
The three two-term rules in §1 in degrees −1,0 give

    RΓ((F ⊗ᴸ G)(t))                                                      (6)

where the twist is on the sheaf **before** taking
sections, for t=0,−1,1. Indeed on the product of
the two lines the corresponding matrices resolve
the sheaves on the diagonal with twists t,

    𝒪(−1,−1)       → 𝒪
    𝒪(−1,−1)²      → 𝒪(−1,0) ⊕ 𝒪(0,−1)
    𝒪(−1,0) ⊕ 𝒪(0,−1) → 𝒪².

Use the same formulas with the coordinate sections.
The matrices have determinant ±Δ, and along the
diagonal the last two have rank one. The cokernel
maps are the restrictions, addition and the pair
(X,Y), respectively. This proves exactness, for
example by eliminating a unit entry locally on
the diagonal. Tensor these resolutions with F⊠G
and take derived global sections. This proves (6),
including the indicated multiplication maps from
the expression terms. It also gives the Kronecker
description itself by applying the first resolution
to one factor and pushing to the other.

For f:[X:Y]↦[X²:Y²], the pencil of f*F is φC by
the even and odd decomposition in §1. In detail
f_*𝒪=𝒪⊕𝒪(−1) with generators 1,XY and
f_*𝒪(−1)=𝒪(−1)² with generators X,Y in the
indicated grading. These are free decompositions
on both coordinate charts by separating powers
modulo two. The action of the coordinates is
the one in §1, so the formula follows by tensoring
with F and taking sections.

### Reading arrows and relations

In the notation of the [diagram of bundles](2026-12-25-160720-one-comparison-on-the-projective-line-over-every-field.md#1-the-diagram)
take F=P^∨ and G=Q, where ∨ denotes the derived
bundle dual. Thus the first block is contravariant
in the pencil C and its actual vector spaces are
C₊*, C₋*. Equivalently the two projective generators
for the P block are 𝒪(2)[−1],𝒪(1)[−1] in this
order. Indeed duality on the line gives
D RΓ(P^∨)=RΓ(P(−2))[1], and the analogous formula
with −1 gives the other vertex. The duality here
can also be checked on the generators 𝒪,𝒪(1)
by the two-chart pairing into H¹𝒪(−2), then by
closure under shifts and cones.

The arrows P→E and P→E(−1) are exactly the p
and M,N arrows. Those out of f*P use (φC)₊.
The arrows out of H use D₊ and D₋. By (6) the
four relations in the bundle diagram use exactly
the four two-term complexes in (1). The map
f*p₀−XY f*M uses (p₀,−M) in the decomposition
of φC, and Y V uses Y_D V. The factors X and Y
in the last relation are the two components for
the last resolution in (6). For the twist −1,
one multiplies the two types of sections by adding
the outputs of the two summands, accounting for
the sign in s. Thus each expression on the line
has the displayed representative in the degree-zero
term of the corresponding two-term rule.

Specifying a nullhomotopy of that expression gives
exactly the extra map w into degree −1 and a
nullhomotopy of the remaining difference with ∂w.
More explicitly the complex in (6) has two terms
L→R. For a cycle a taking values in R a primitive
in its total complex has components w of internal
degree zero in L and h of internal degree −1 in R,
with dw=0 and dh=a−∂w, with the corresponding choice of total signs.
This is a free degree-zero arrow for each component of w
and a degree −1 relation letter for each equation (1).
The description uses the actual maps of functors
on the pencils. Indeed the restrictions of the three
resolutions onto the diagonal realize precisely the
products of sections, also for complexes and additional
coefficient actions. Passing to these two-term models
therefore preserves the spaces of choices, including
their homotopies. Alternatively replace the arrow
bimodules by complexes of projectives. Every term in
the displayed two-term rules is evaluation at a pair
of vertices, and the maps are the indicated path
expressions.

This finite dg model is quasi-isomorphic to the
ordinary algebra A₀. At most one relation letter
can occur in a word. The differential on words with
one such letter is the inclusion of the relation
multiples proved injective in §3. Its cokernel in
degree zero is exactly A₀. This identifies the
generators and the modules, since on line bundles
the unique solutions w are precisely those of §2.
In particular the [comparison on all weights](2026-12-25-160720-one-comparison-on-the-projective-line-over-every-field.md#3-why-introduce-a-third-point)
and the [four evaluation cones](2026-12-25-162711-four-evaluation-cones-give-the-successor-on-the-two-kronecker-blocks.md#4-the-successor-and-the-ordinary-algebra)
apply to this presentation. There is no need to
compute the endomorphism algebra of a new set of
generators to obtain the six-vertex algebra.

## 7. One integral construction and the series at the bottom

Write D for duality over the ground ring in this
section, and put C=A₀ᵒᵖ. Use the successor G of the
[four evaluation cones](2026-12-25-162711-four-evaluation-cones-give-the-successor-on-the-two-kronecker-blocks.md#3-the-four-cones).
We specify the remaining choices before choosing k.

### A fixed finite complex

Use §6 over ℤ. On either end the formula expressing
a sheaf by the two evaluations follows by the same
resolution of the diagonal. For perfect complexes it
is an equivalence with perfect pencils. Indeed the
inverse given by the two-term formula recovers both
evaluations with their two arrows, by the cohomology
of 𝒪(−2),𝒪(−1),𝒪, or by testing it on the two vertex
projectives. All diagonal sequences and the description
of the squaring map in §6 hold over ℤ by their local
proofs. The duality pairing there is unimodular, as is
seen on 𝒪,𝒪(1). The finite dg model with one negative
letter at a time maps by a quasi-isomorphism to A₀
also over ℤ by §3.

Construct the bimodule complex W₀ for D G D on C.
Here are details on making the choice once.

* Evaluate on the regular left module C with its
  commuting right C action. Dualize, apply the
  insertion and the ten reverse operations in the
  linked recipe and dualize back. For insertion
  use multiplication by the displayed powers of X,Y
  with their zeros on the corresponding divisors.
  For the four cones use evaluation and the chosen
  homotopy. No division by a field element is needed.
* These instructions work with the extra action over
  ℤ and commute with derived scalar extension. Indeed
  evaluations on each pencil, point and double point
  use finite complexes of free cells, using the
  sections X,Y and their products for the divisor
  triangles. Twists of a pencil can be computed from
  two adjacent terms by the Euler sequence. All maps
  of the diagonal resolutions are integral. Every
  intermediate free extension by a homotopy in the
  recipe is directed, using sums, tensor products,
  duals of free terms and cones of projective cells.
  In passing across the quasi-isomorphism to A₀,
  restrict and extend scalars using the directed
  bar resolution. In particular the result is perfect
  over ℤ at each vertex pair. It suffices here to
  perform the recipe and identify it after base change
  over each field. We need no lifting of isomorphisms
  selected separately over different fields.
* Use a bounded representative by bimodule projectives
  of finite rank. To see existence, resolve over the
  vertices of C⊗Cᵒᵖ. Order the pairs compatibly with the
  two directions. Bar terms for strict paths terminate,
  since the order is finite. They are sums of vertex
  projectives with perfect integral coefficients by
  freeness in §3. Replacing these coefficients by
  bounded finite free resolutions and taking successive
  cones gives the asserted representative. This also
  justifies working throughout with derived maps of
  finite cell models. Evaluation on C determines the
  tensor functor on perfect objects since it does so
  on sums of projectives and on their complexes.

Let [m,m+w] be the range of the representative. Our
convention is that [m] lowers degrees by m. Over
each field k, writing X_j=D L_j, we have

    W₀ ⊗ᴸ_C X_j ≃ X_{j+1},              X_j ≠ 0.

In particular m≤0≤m+w, since W₀ is right projective
termwise. Set

    W=W₀[m],    n=3(2+w),    d=n+1,    λ=d+m+1.                          (7)

Thus W occupies [0,w] and d−w+1≤λ≤d+1.

### The ordinary algebra at the bottom

Take the [ordinary algebra R of complexes with one
chain map](2026-12-25-161333-one-map-of-complexes-and-a-module-in-the-lowest-degree.md#1-a-rule-for-an-arbitrary-complex-of-bimodules)
over ℤ. Its representations are complexes U of C-modules
in [−d,0] with one chain map W[d]⊗_C U→U. Let M be
X₀ placed at −d and e the scalar vertex E there.
The extra map is zero. This algebra is finite free
over ℤ. Indeed put S=C⋉J with J=W[d] a square-zero
ideal. In the column of R for layer i<0 one takes
the pairs a,δa for a in the basis of S with
i+deg a≥−d. Here δ is the differential. At i=0 take
just S. This is the [column calculation](2026-12-12-163836-placing-the-square-zero-ideal-below-the-starting-resolution-gives-the-module-directly.md#2-the-degree-gap-and-ordinary-ext)
by commuting δ past each coefficient.

Every field fibre is split basic with one simple for
each vertex and layer. Indeed over ℤ the augmentation
to the vertex scalars has nilpotent kernel. A word
with two J entries reduces to zero after commuting
δ, since ∂J⊆J and J²=0. In the quotient killing J,
a word in the kernel uses the directed radical of C
and at most one δ after commuting. Thus the kernel
over k is precisely the radical.

On any such fibre the conclusions of the linked
construction hold with p=2, a=1, h=2+w. For the
hypotheses use (2),(4) and the unit isomorphism
on each L_j given by the four cones. Duality turns
this into the counit for the left adjoint on X_j,
which gives the comparison against C. Thus

    [M,M]=k in degrees 0,1,        Ext^{>2+w}(M,R)=0,
    [M,P_j]=0 for 0≤j≤n in a minimal resolution P of M.

### How the layers contribute to the resolution

Write b_U(z) for the series counting indecomposable
projective summands with multiplicity by index in a
minimal projective resolution of a module U over a
field. We claim

    b_M(z)=(1+z+⋯+z^d) Σ_{r≥0} z^{λr} (r+1+(8r+6)z+(3r+2)z²).            (8)

Indeed, for a simple C-module S_v placed at layer i,
−d≤i≤0, [the comparison from the lowest degree](2026-12-25-161333-one-map-of-complexes-and-a-module-in-the-lowest-degree.md#2-maps-out-of-the-bottom)
identifies Extʲ from M with

    Hom_{D(S)}(X₀[d], S_v[j−i])
      = ⊕_{r≥0} Ext_C^{j−i−d−λr}(X_r,S_v).                            (9)

To see the equality extend the first argument to C
along S→C. The relative bar over C has r-th term

    J ⊗_C ⋯ ⊗_C J ⊗_C X₀[r] ≃ X_r[λr],

with r copies of J. The differential between terms
vanishes by the zero action and zero multiplication.
For instance resolve X₀ first by C-projectives,
inflate, and use the normalized bar with a leading
S factor to resolve over S. The induction terms use
complexes of C-projectives by our choice of W₀.
Exactness follows by inserting the unit before
normalization, and filtration by length gives a
projective cell resolution. After tensoring down
to C the first face vanishes too. The positive shift
λ makes each fixed degree finite. This proves (9).
Compare [the growth calculation for ordinary syzygies](2026-12-16-104150-ordinary-syzygies-translate-the-marks-and-betti-numbers-read-the-size-of-the-iterates.md).
Summing (9) over the layers and vertices and using (2)
gives (8).

In particular the coefficients grow on the order of
j+1. For the upper bound only boundedly many values
of r contribute to any coefficient. For the lower
bound use r=⌊j/λ⌋ in the first term of the parenthesis,
since 0≤j−λr≤d.

## 8. The double mapping cylinder over ℤ

Apply [the double mapping cylinder](2026-12-25-172218-an-elementary-proof-of-arc-failure-from-a-cycle.md#2-the-diagram-and-the-module)
to this R,M,e. In brief, add a sink t for maps
U→M⊗U_t to get B. In B⊗B take the boundary by
forgetting (t,t). Join two copies of R by an arrow
from each e to a new sink o. Each end of the
cylinder uses B⊗B⊗R. Its functor to the middle
restricts to the boundary on the first two factors,
uses the given module on its own branch and M
times evaluation at e on the other. The middle
receives the two maps as in that link. Denote
the algebra by Γ and the complementary modules
there called X,Y by A,B′ here, to avoid confusion
with X₀ and the cone algebra B.

All are finite free over ℤ. For the algebra this
follows by taking duals of the free M at the sink,
tensor products, corners, and the last-row blocks
obtained by applying the two functors to the regular
module. In particular these operations specialize to
the stated algebras and modules over every field.
The vertex augmentation still has nilpotent kernel
by triangularity, tensor products and taking corners.

Over every field Ext⁴_Γ(A,B′) is a line. Over ℤ
take any generator of this group, shift at the
source three times, and use its extension

    0 → B′ → Z → Ω³ A → 0,                  K=Ω^{n+1} Z.                (10)

The extra step beyond n ensures the absence of
projective summands. We justify all these integral
choices and the assertions about K below. In
particular **one** Γ and one K over ℤ suffice.

### The extension and the covers

The integral Ext group is free of rank one, and a
generator remains nonzero over every field. Indeed
the relative free bar resolution over ℤ is split as
a complex of abelian groups, with terms of finite
rank, and remains a resolution on any base change.
The cochains into B′ are finite free in each degree.
Their fourth cohomology has rank one by the rational
calculation. For each prime p the universal coefficient
sequence injects its reduction modulo p into a line.
Thus it has no p-torsion, and that injection is
onto. This also shows the assertion over field
extensions. Dimension shifting uses the ordinary
projectives over Γ, and the short sequence obtained
splits over ℤ since its quotient is free there.

In (10) the syzygies can be made using projective
resolutions over ℤ which become **minimal** over
every field. To prove it, write B_M=b_M(z) in (8).
By [the elementary cylinder proof, §§7–8](2026-12-25-172218-an-elementary-proof-of-arc-failure-from-a-cycle.md#scope-of-the-argument)
the Betti series over each field are

    b_{B′}=(B_M+z²)² B_M,
    b_A=b_{B′}+z ((B_M+z²)²−z⁴)(2B_M+z).

Thus the total numbers at each index are independent
of the field. Here is the integral argument for either
module. If U is the current syzygy, starting with the
given module, take U modulo the vertex augmentation
ideal times U. This is a finitely generated abelian
group whose dimension after scalar extension to any
field is the total at the current index. The same
rank and reduction argument shows it is free.
Lift a basis at each vertex and use the corresponding
sum of vertex projectives to map to U. The map is
surjective by nilpotence of the ideal and is a cover
on every field fibre. Its kernel is free over ℤ and
specializes to the kernel, as U was free. This proves
the assertion by induction. Resolve Z by horseshoe
using the two resolutions. All the cross terms are
radical on every fibre since they connect different
blocks of Γ, as in [the splicing argument](2026-12-25-172218-an-elementary-proof-of-arc-failure-from-a-cycle.md#6-why-the-last-extension-has-no-positive-self-extensions).
Thus these syzygies also specialize as stated.
In particular K is free of finite rank over ℤ.

### Properties on every fibre

For every field k, the module K_k over Γ_k is an
indecomposable ARC witness with

    [z^j] b_{K_k} = [z^{j+n+4}] b_A + [z^{j+n+1}] b_{B′}.

The coefficients grow on the order of (j+1)⁵ and
are eventually quasi-polynomial of period dividing λ.
Indeed the series in (8) has denominator (1−z^λ)²
and the two displayed expressions use at most its
cube. For the lower bound use the triple convolution
of (8), with the first two indices between j/4 and j/3.

For the Ext vanishings and nonprojectivity apply
[the cylinder theorem](2026-12-25-171449-a-double-mapping-cylinder-and-two-complementary-constant-diagrams.md#2-algebraic-form-and-the-exact-test-for-the-maps)
with opposite branches, a=1, h=2+w. Its bound on the
complex of finite-component maps follows already
from the projective test in §7, since h−d≤−5.

Here is a check of indecomposability. Use Q for
the quotient of Hom of resolutions by finite-component
Hom as in [the proof of that theorem](2026-12-25-171449-a-double-mapping-cylinder-and-two-complementary-constant-diagrams.md#5-the-single-comparison).
It gives H⁰Q(Z,Z)=k. Indeed H⁰Q(Ω³ A,B′) is
Ext³(A,B′)=0, the reverse direction vanishes and
the two scalar diagonal maps must agree on the
nonzero extension. This group is unchanged for K.
Since K has zero positive regular Ext, its degree-zero
endomorphisms modulo projective factorizations equal
H⁰Q(K,K). To see this use the finite-component subcomplex
RHom(K,Γ)⊗ᴸ_Γ K. It has no positive cohomology and at
zero its map to ordinary endomorphisms is the usual
evaluation Hom(K,Γ)⊗_Γ K→End(K). Finally K has no
projective summand. In the minimal cover sequence of
Ωⁿ Z any projection from K to such a summand extends
over the cover since Ωⁿ Z already has zero positive
regular Ext. This would split the summand off the
cover inside its radical. Thus a decomposition of K
would give a nontrivial idempotent in the field k.

For any nonzero commutative ring T one still has

    pd_{Γ_T} K_T=∞,              Ext^{>0}_{Γ_T}(K_T,K_T⊕Γ_T)=0.

As in [the integral conclusion for a different
projective-line construction](2026-12-16-124815-a-join-and-a-finite-arc-module-from-the-projective-line.md#6-ordinary-conclusion),
a finite projective resolution would specialize to a
finite one over each residue field. All syzygies would
be T-projective inductively since K_T is. Use again the
relative free bar over ℤ, now for K. Its cochains into
K⊕Γ have zero positive integral cohomology by the field
calculations and finite generation. By the universal
coefficient sequence in each positive degree, using
also the next one, the same holds over T. This last
assertion concerns the two Ext tests and projective
dimension, with no assertion of indecomposability over T.
