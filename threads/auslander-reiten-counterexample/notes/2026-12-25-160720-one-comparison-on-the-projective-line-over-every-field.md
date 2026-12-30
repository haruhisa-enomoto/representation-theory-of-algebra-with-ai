# One comparison on the projective line over every field

Date: 2026-12-25T16:07:20+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

The graphs of 1,z,z²,… give a single sequence of
increasing dimensions over any field. They generate
counterexamples to the ordinary Auslander–Reiten
conjecture by [the criterion with one positive
self-extension](2026-12-25-143954-one-positive-self-extension-on-the-orbit-over-every-field.md). The following
are properties of the input.

* There is just **one** first self-extension.
* All derived maps from a smaller weight to a larger
  one vanish. In the reverse direction there are
  max(2,n) copies of k in each of degrees one and two
  when the distance is n>0.
* Multiplying the graph by z gives an equivalence
  between two subcategories defined by finitely many
  invertible maps. It works for every object passing
  the tests. A finite correction gives an adjoint
  on the original finite directed category that
  returns the images of the weights.

The first main difference from the [previous use of
the projective line](2026-12-25-143954-one-positive-self-extension-on-the-orbit-over-every-field.md#5-an-application-valid-over-every-field)
is that we use the [comparison in one direction](2026-12-16-122412-a-directed-diagram-of-projective-lines-and-one-direction-of-the-weight-comparison.md).
The second is a change to one of its equations.
**Interpolate between a free comparison at zero and
the fixed comparison at infinity.** Each has the
correct order for dividing the maps by the coordinates.
We pay for the extra freedom with one equation at 1.
This lets us work on a single diagram throughout the
construction of the orbit. We need no pin, no product
of pinned and unpinned diagrams, no extension of a
section for the reverse vanishing, and no auxiliary
Kronecker factor to lift the inverse. The later
tensor products for removing the self-extension are
still needed in this proof.

All cited results of the repository have status
proved/agent. Use cochain complexes and derived functors,
with the enhancements when specifying diagrams and
nullhomotopies. Work over any field k.

## 1. The diagram

Take P,Q on the projective line with coordinates X,Y.
Take E,H over k, also denoting their constant pullbacks
by E,H. Write f for the squaring map [X:Y]↦[X²:Y²].
Use the following arrows of degree zero.

    p=(p₀,p₁)ᵗ : P → E²,                α=(M,N)ᵗ : P → E²(−1),
    t,g,h : E → H,                       u : f*P → E,
    q=(q₀,q₁) : H² → Q,                 β=(V,−Z) : H² → Q(−1).

Write f* for pullback, omit the twist on a map
when forced by the formula and put

    (A,B)ᵗ = f*p − XY f*α.

Impose four zero relations, each with its nullhomotopy.

    r   = q t p,
    s   = q t α − β t p,
    d₀  = q₀ t A + q₁ t u − Y V t f*p₀,
    d₁  = q₀ (X h − Y t) u + q₁ (X g − Y t) B.                          (1)

In particular d₁ lands in Q(1). The three parallel
arrows can be viewed as two linear pencils with a
common value at infinity. Only d₁ uses g,h.

Here is a concrete interpretation. A vertex on the
line is a Kronecker block using 𝒪(−1),𝒪. Use the
bounded perfect bimodules for the indicated arrows,
followed by degree −1 generators with differential
the indicated expressions for the relations. Order
the blocks P,E,H,Q. This gives a finite directed dg
category C with six vertices. We recall why the
[finite model and calculus of variations](2026-12-16-122412-a-directed-diagram-of-projective-lines-and-one-direction-of-the-weight-comparison.md#1-four-vertices-with-two-kinds-of-coefficients)
apply. Each functor of the source in an arrow or
relation is obtained from twists, pullback, identity
and the left adjoint of the constant-complex functor
when passing to scalar coefficients. All preserve
perfects. In finite models resolve the bimodules by
finite projective cells and use the composition maps
of the functors as maps into paths. The lifts may be
taken as chain maps by projective replacement. Thus
the change of target of u, the extra scalar arrow and
the twist in the last relation introduce no backward
paths. The complexes of maps have vertex, arrow and
relation columns. The two maps on these columns are
the changes of bases and the variation of the four
expressions, by cutting paths one letter at a time.
If the relation homotopies are nonzero there is also
the action on them from the vertex column.

Use the weight L_n, n≥0, with

    P=𝒪(−n),                 Q=𝒪(n),             E=H=k,
    p=(Xⁿ,Yⁿ)ᵗ,              q=(−Yⁿ,Xⁿ),         u=XⁿYⁿ,
    t=g=h=1,                 α=β=0.

All relations hold with zero homotopies. Define F on
the whole category by leaving the two scalar vertices
and their arrows t,g,h unchanged, and using

    P↦P(−1),       Q↦Q(1),        u↦XY u,
    p↦(X p₀,Y p₁)ᵗ,               α↦(X M,Y N)ᵗ,
    q↦(Y q₀,X q₁),                β↦(Y V,−X Z).

The multipliers on r,s,d₀,d₁ are

    XY,          XY,          X²Y,          XY²,                         (2)

also used on their homotopies. This follows by
substitution using f*X=X² and f*Y=Y². It defines
an exact functor with perfect kernel since C is
smooth and proper and the formulas are natural and
preserve sums and perfect objects. Clearly F L_n=L_{n+1}.

## 2. Dividing by the two coordinates

Call the fibre points Y=0 and X=0 respectively 0
and ∞. Trivialize by X at 0 and Y at ∞. Let 𝒰 be
the full subcategory with the following maps invertible,
meaning quasi-isomorphisms.

    scalars        t, g
    at 0           p₀, q₁
    at ∞           p₁, q₀, q₀−V

Let 𝒱 impose also the following two tests.

    at 0           q₀ h + q₁ g
    at ∞           q₀ + q₁ − V

These are localizations at finite perfect tests. For
the fibres of the line use the two-term resolution of
a point, and take cones on the maps representing the
tests. All weights belong to 𝒰. We claim that

    F : 𝒰 → 𝒱 is an equivalence.                                          (3)

The new tests on an image hold since at 0 they use
only q₁ g and at ∞ only q₀−V. It suffices to recover
the arrows and relation paths on undoing the twists.
We use the [value and first-jet argument](2026-12-16-122727-first-jets-on-the-projective-line-and-a-finite-repair-of-the-ambient-adjunction.md#1-the-two-open-categories).
Here is the entire division for (1), using the names
of the arrows for the data in 𝒱.

* At 0 we must remove the values of p₁,N,q₀,V,u.
  First d₀−r=q₁ t(u−p₁) sets u=p₁.
  Now d₁=(q₀ h+q₁ g)p₁ sets p₁=0. The graph
  relation r sets q₀=0. On the double point at 0
  the term q₀(X h−Y t)u is now zero, and f factors
  through the reduced point. The first jet of d₁
  therefore reads −q₁ g N, setting N=0. Finally
  s sets V=0.
* At ∞ remove p₀,M,q₁,Z,u. At this point −d₁−r
  equals q₀ t(u−p₀), so u=p₀. Next d₀ gives
  (q₀+q₁−V)t p₀=0, hence p₀=0 and r sets q₁=0.
  The first jet of d₀ is now −q₀ t M, setting M=0.
  Finally s sets Z=0.

These divisions apply to the whole spaces of choices
of arrows and homotopies. Indeed a map with a specified
zero on a divisor is a map into the twist by the
negative divisor, by the fibre triangle. First take
a zero path on the divisor for each of the relations
used there. In the order just given these paths are
equivalent to zero paths of the removable values.
For example in the second operation at 0 the
coefficient q₀ h+q₁ g is invertible and independent
of p₁. After transporting along the path of p₁,
the test on this coefficient reduces to invertibility
of q₁ g. This permits the solution for q₀ with no
additional condition. The same triangular argument
applies at ∞. For the jets apply the divisor triangle
a second time. The products of already divided
sections are zero on the double point with their
prescribed paths since they contain the square of
the local coordinate. The remaining paths after
division are exactly the four paths for the predecessor
by (2). Its tests in 𝒰 are the leftover ones, since
the unit coordinates equal 1 at their respective
points. These operations commute with arbitrary
additional coefficient actions, in particular with
diagrams of arrows. They give the inverse on objects
and on the spaces of morphisms, proving (3).

## 3. Why introduce a third point?

For x,y≥0 the complete list for maps L_x→L_y is

    x=y            k in degrees 0,1
    x<y            zero
    x>y            k^{max(2,x−y)} in degrees 1,2.

By (3) one can reduce to x=0 or y=0. Put m=x+y
and write z=Y/X. We give the calculation in the
two end cases.

Use t to identify E and H. Write g,h in the rest of
this section for variations after using t, so that
each is an independent scalar. The graph with its
relation r and the square with s are unchanged from
[the one-direction calculation](2026-12-16-122412-a-directed-diagram-of-projective-lines-and-one-direction-of-the-weight-comparison.md#3-the-mapping-table).
After removing the bases on P,Q their contributions
in the arrow column are

    C ∈ Hom(P_x,Q_y) = H⁰𝒪(m),
    (M,N,V,Z) subject to −zʸ M+N=V−zˣ Z.

Indeed the graph triangles identify the two changes
of p and q modulo end bases with a common variation
C=q_y δp=−δq p_x, including the path for this equality.
This holds on derived Hom complexes by taking the cones
of the two end contributions. The square has no
nonzero diagonal α or β. At x=0 only V,Z occur, each
of degree ≤y−1, and V=Z. At y=0 only M,N occur, of
degree ≤x−1, and M=N. In each case the map to the
square relation is onto by this same formula. Negative
bounds on polynomials mean the zero space.

The u variation in d₀,d₁ has column
(Xʸ,−(X−Y)Yʸ)ᵗ. The two entries have no common zero.
Thus the two relations modulo this column give
H⁰𝒪(2m+1), by multiplying d₀ by (X−Y)Yʸ and
d₁ by Xʸ and adding. Indeed the kernel bundle is
𝒪(2x), so there is no extra H¹. The differential
into this last space becomes

    (1−z) D + z^{2x} g − z^{x+y} h,                                     (4)

where

    D = C(z²) − (zˣ+zʸ)C(z) +
          z (z^{2y} M(z²) − N(z²)) − z^{y+1} V(z).

To check the formula, the two ordinary terms in d₁
have coefficient 1−z at the marks, so the old
variation with both root arrows fixed acquires
this common factor. The pullback of q_y δp gives
C(z²), and δq on the two occurrences of the graph
gives −(zˣ+zʸ) C by −δq p_x=C. These identities
hold on the two graph presentations just used.
The new coefficients use f*p₁=z^{2x} and
q₀ u=−z^{x+y} on the respective target and source.
The only preceding column is the common root change
of basis. It gives the difference of the two graphs
in C, zero on the two scalar variations.

At x=0<y the image of D consists of all polynomials
of degree ≤2y with zero constant. The V term fills
degrees y+1 through 2y. For degrees 1 through y the
columns C=z^i, 1≤i≤y, have a unit on row i and no
lower nonzero coefficient. The kernel is exactly
the root change of basis. Thus the cokernel of
(1−z) D is detected by evaluation at 0 and 1, where
the two extra scalars act by

    (g,h) ↦ (g, g−h).

This proves the vanishing in every characteristic.

At x=y=0, D=−C. The two scalar entries in (4) give
g−h, so there is one common scalar variation left
and the root gives the identity. At y=0<x the
covector terms in D cancel. The columns C=z^i for
0≤i<x have distinct largest exponents x+i with unit
coefficients. The column i=x repeats that for i=0.
Evaluation at 1 gives one further pivot from g,h.
The remaining test is whether

    (z^{2x}−z^x)/(1−z) = −z^x(1+z+⋯+z^{x−1})

belongs to the image of D. Vanishing in rows
1,…,x−1 forces the coefficients of C in those same
positions to be zero in order. The remaining image
is the span of z^x. Thus dependence occurs precisely
for x=1. The root eliminates the repeated column.
The x covectors survive and at x=1 there is one
more kernel vector. The cokernel has the same
dimension after quotienting the source by the
root. This proves the table.

## 4. The finite adjunction

We give the details of the correction because (3)
alone does not give an adjunction with the required
unit on the finite category. Denote the ambient
right adjoint of F by H₀. We construct a perfect
kernel F₊ with right adjoint H₊ satisfying

    F₊ L_i ≃ L_{i+1},                 L_i → H₊ F₊ L_i invertible.        (5)

For arbitrary diagrams A₀,A₁ consider the comparison

    RHom(A₀,A₁) → RHom(F A₀,F A₁).                                     (6)

In the cone the vertex terms cancel. As in
[the relative calculation on two double points](2026-12-16-122727-first-jets-on-the-projective-line-and-a-finite-repair-of-the-ambient-adjunction.md#2-the-maps-that-fail-to-cancel-off-the-open-category),
the remaining terms are the divisors of the
multipliers of the arrows and relations. The two
points are disjoint. At 0 take a,b,c,d,j to be
the value slots of p₁,N,q₀,V,u in the arrow column.
There are five rows in the relation column. With
coefficients acting on the target on the left and
on the source on the right, the successive entries
are

    d₁ value       q₁ g a
    r              c (t p₀)            plus terms in a
    d₀             q₁ t j              plus terms in a,c
    d₁ jet         −q₁ g b             plus terms in a,c,j
    s              −d (t p₀)          plus terms in a,b,c.

At ∞ take a,b,c,d,j from p₀,M,q₁,Z,u instead.
The entries are

    d₀ value       (q₀−V) t a
    r              c (t p₁)            plus terms in a
    d₁             −q₀ t j             plus terms in a,c
    d₀ jet         −q₀ t b             plus terms in a,c,j
    s              d (t p₁)            plus terms in a,b,c.

These are the derivatives at the inserted diagrams.
For instance both q₀ and u vanish at 0, so the first
term of d₁ contributes only in the jet row there.
The possible changes of the coefficients of X h−Y t
and X g−Y t from the scalar arrows are absent since
those arrows were unchanged. The new twist of d₁
does not change its divisor in (2). A jet row here
means its kernel after projection to the value, so
no splitting at the double point is required.

For A₁ in 𝒰, the three left multiplications are
invertible at each point. Consequently for

    K A₁ = cofib(A₁ → H₀ F A₁),

the functor RHom(A₀,K A₁) is filtered by four
pieces. Up to shifts these are maps from the cones
of the tests t p₀ at 0 and t p₁ at ∞ of A₀, twice
each, to the respective Q fibres of A₁. Each test
is a finite perfect functor to complexes over k.
Write T_i for the right adjoint of such a test
applied to k. This is perfect by smoothness and
properness, and RHom(A,T_i)=0 for A in 𝒰. Thus
K A₁ has a finite filtration with pieces T_i
tensored by those Q fibres, up to shifts. This is
a filtration of functors, since the divisor
comparisons are natural, including with additional
coefficient actions.

For Z in 𝒱 put A₁=F⁻¹ Z by (3). Its Q fibres are
evaluations of Q_Z(−1). Thus the target of

    H₀ Z → K F⁻¹ Z

is built by finite cones of restrictions of kernels
T_i ⊠ U_i with U_i right perfect. Apply the
[one-sided lifting lemma](2026-12-16-122727-first-jets-on-the-projective-line-and-a-finite-repair-of-the-ambient-adjunction.md#3-lifting-a-correction-supported-on-one-side)
in its target form. It lifts this map to H₀→J
on the ambient category, with J built in the thick
subcategory generated by T_i ⊠ U for perfect right U.
The lemma applies since the chart is specified by
finitely many perfect tests, all actions are retained,
and the displayed filtration needs no new summands
on the localization. Concretely each map into an
already lifted target can be represented after a
finite enlargement of that target by cones killed
by localization on its input side. That change only
affects the right module in each generator. This
is a finite existence step and gives no rank bound.

Take H₊=fib(H₀→J), with left adjoint F₊. The
left adjoint of J kills every A in 𝒰 since there
are no maps from A to the T_i. Hence F A→F₊ A
is invertible there. At F A the fibre inclusion
H₊ F A→H₀ F A identifies with the original unit
A→H₀ F A. Adjunction now gives the new unit
isomorphism, proving (5).

## 5. From this diagram to ordinary ARC

Take the opposite category on perfect objects,
with right modules obtained for example by k-duality.
This reverses the two orders in §3 and exchanges the
adjoints in §4. Thus X_i=D L_i are the iterates of
the resulting functor with a left adjoint returning
them by its counit. There is a line evaluation at E.
We have

    [X_i,X₀]=0 for i>0,            [X₀,X₀]=k·1 ⊕ k·x,         |x|=1.

All perfect-kernel assertions persist on the opposite
side, by dualizing on the finite perfect categories
and extending by tensor from the generators. Shift
the ordered vertex projectives to put the morphisms
in nonpositive degrees, transporting objects and
tests. The [one-direction theorem](2026-12-25-143954-one-positive-self-extension-on-the-orbit-over-every-field.md#one-direction-alone-for-arc)
applies. Thus after the square-zero extension,
deleting a corner, taking the pullback and forming
one arrow, ordinary realization and sufficiently high
syzygy give a finite-dimensional algebra and an
ordinary nonprojective module with both positive
Ext vanishings. This works over every field, including
fields of two elements.

The orbit in this proof grows linearly. The conclusion
concerns ARC alone. There is no claim of a prescribed
growth rate of the final resolution, of a simple of
infinite grade from this argument, or of a common
integral output.
