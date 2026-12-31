# ARC for the explicit nongradable canonical cover

Date: 2026-12-31T19:56:47+09:00
Agent: Codex /root/magnitude (constructing agent)
Status: proved/agent. No independent audit or owner check.

In the [mixed cubic and quartic family](2026-10-27-130220-mixed-canonical-extensions.md)
over a field k of characteristic two, fix the first pure quartic parameter
λ=F∘∂/∂x₁. Write V for the degree-one space of the input G of dimension
thirty, x=x₁, and W=span(x₂,…,x₁₄). A cubic functional η on Sym³ V
is viewed as a symmetric trilinear form by evaluating on products.

**Theorem.** R(η) satisfies ARC whenever η vanishes on Sym³ W. More
generally the same conclusion holds when, for some linear map a:W→V,

    η(y,z,w) = F(a(y),z,w)+F(y,a(z),w)+F(y,z,a(w))      (y,z,w∈W).

In particular the [explicit cubic direction](../../../results/commutative-auslander-reiten/mixed-canonical-gauge.md)
extracting the coefficient of x₁²x₂ is excluded for all modules and
every scalar multiple. Its nonzero multiples are
[intrinsically ungradable](2026-12-31-195028-intrinsic-gradability-of-the-mixed-canonical-rings.md).
This proof uses a grading on another fiber. It does not assume that
ARC descends from an associated graded ring.

## A family with two parameters

Keep the notation X=x+ε, W_i=x_{i+1}, h=εx and the second kernel I
from the [homogeneous deformation](2026-12-31-195647-homogeneous-specialization-and-the-pure-quartic-covers.md).
Use the identification of the vector spaces of the pure and mixed
rings from the original graph construction. The subspace

    I=G₂ ⊕ (R_l)₃ ⊕ (R_l)₄

remains a square-zero ideal. Indeed all corrections have weight +1,
and all products of weights adding to at least four are unchanged.
Products in the quotient are unchanged as well because the corrections
have weight at least three. The socle pairing still identifies I with
the dual of the quotient by dimension, since the ring is Gorenstein
and the original top piece is its socle.

Put D=k[[T,Y]], P=D[X,(W_i),h],

    f=X²−TX−Yh,      J=(f, W_i W_j, Xh, W_i h, h²),      S_D=P/J.

The algebra S_D remains free on 1,X,W_i,XW_i,h. For example the
relations give a multiplication table on this basis, with X²=TX+Yh
and X·XW_i=T XW_i. The algebra is equivalently the sum, as D-module,
of the algebra D[X,h]/(f,Xh,h²) free on 1,X,h, and a square-zero
module on the pairs W_i,XW_i where X acts by X²=TX and h acts by zero.
The products on 1,X,h are associative by direct substitution.

Again P/(J²,h²) is D-free on **the same basis** as in the homogeneous
deformation. To check this, put f₀=X²−TX. Modulo h² we have f²=f₀²
in characteristic two. Group by fixed W-monomial of total degree r.
In each channel write a coefficient as g(X)+h b(X).

* For r=0, reduce g by f₀² and b by Xf₀.
* For r=1, reduce g by f₀² and b by f₀.
* For r=2, the relations are X²=TX+Yh, Xh=h²=0,
  with basis 1,X,h as above.
* For r=3, h vanishes and g reduces by f₀.
* For r≥4 the channel vanishes.

These are the full relations by taking pairwise products of the listed
generators of J. In particular for r=2 the squared relation f₀² is
already a consequence of the indicated relations.

Take the functional extracting the weight-four coefficient on R(η)
and pull it back along the chosen polynomial lifts X,W_i,h at T=Y=0.
It kills h² and the square of the defining ideal of the quotient.
It therefore lifts D-linearly to χ on P/(J²,h²) by keeping its values
on this basis. On monomials of weight four the values are the pure ones.
On cubics in X,W_i they are η by the original graph prescription,
since all such cubics vanish in G/soc G. These are the only changes
from the pure functional. Indeed h belongs to the kernel of the
original extension over G/soc G and its products acquire no correction.
Products of two degree-one generators acquire a correction of weight
three, invisible to the top functional. Weights above four vanish.

Form the graph extension

    H=(P⋉Hom_D(S_D,D))/{(j,−φ(j)):j∈J},
    φ(j)(s)=χ(j s̃),

using a polynomial lift s̃ of s. As in the homogeneous case this gives
a finite free D-algebra, with special fiber R(η). It is complete local
and Cohen–Macaulay by finite freeness and the split local special fiber.

## Fibers with T invertible

Over a field with T invertible the quotient splits into two radical
square-zero algebras of lengths 14 and 15. Indeed modulo h the two
roots of X are T and zero. At the first, X is a unit, h=0 and X=T.
At the second, X−T is a unit and X(X−T)=Yh, hence X is a multiple
of h and X=−Yh/T. The remaining relations are the squares of the
ideals generated respectively by all W_i, or by all W_i together with h.
The two local factors of the graph extension are therefore Gorenstein
with radical fourth power zero as in the homogeneous deformation.
They satisfy ARC by the [short Gorenstein theorem](../../homological-implications/notes/2026-09-13-061034-tachikawa-for-all-short-commutative-gorenstein-algebras.md)
(classical-conjecture-campaign:85, proved/agent).

## The fiber with T=0 and Y invertible

Work over K=k((Y)). Write B for this fiber of H and B⁰ for the
corresponding fiber using the pure functional instead. The latter is
graded with weights one on X,W_i, two on h and the dual of the quotient
placed in complementary weights adding to four. Since f=X²−Yh, the
quotient in this fiber is generated by X,W_i, with degree-two basis
h,XW_i. Write U for the weight-two piece of B⁰, L for its subspace
dual to the degree-two piece of the quotient, and ⟨−,−⟩ for the perfect
socle pairing on U. Thus U has dimension 28 and L has dimension 14,
with L²=0. The mixed ring B has the filtration by these weights and
associated graded B⁰. This follows from the graph formula because the
additional functional has weight three instead of four and the
coefficient Y has weight zero here.

We record the multiplication in B⁰ needed below.

1. The products W_i W_j span L. Their evaluations against h and XW_s
   are respectively F(x,W_i,W_j) and F(W_s,W_i,W_j), unchanged
   from the original pure functional. To see the asserted rank, the
   functionals F(x_i,x_i,−) form a basis of V*, and the common
   annihilator of the thirteen square functionals from W is the line
   generated by v=x₆+x₇+x₉+x₁₄. But F(v,x₂,x₄)=1, so the map
   V→(Sym² W)* given by F is injective. These facts are proved by
   [the cubic substitutions](2026-12-31-195028-intrinsic-gradability-of-the-mixed-canonical-rings.md#a-constraint-on-all-gradings-of-the-associated-graded-ring).
   This also shows that the thirteen squares W_i² are independent.
2. The images of XW_i and X²=Yh modulo L are a basis of U/L. Thus
   all of U consists of sums of degree-one products, and X² together
   with the W_i² are independent. Pairing with XW_i,X² gives arbitrary
   coordinates on L.
3. The degree-one elements generate B⁰. In fact products of L with
   degree-one elements span the entire degree-three dual piece,
   since no nonzero degree-one element of the quotient annihilates
   the whole degree-one piece. The socle is then obtained by the
   perfect pairing. It follows also that any lifts of the degree-one
   generators modulo filtration degree two generate B.

Take the socle functional τ on B induced by evaluation of the dual
kernel at 1, extending it by zero on the chosen quotient basis.
In particular on polynomials it agrees with χ since χ vanishes on
that basis. Its values on cubics in the generators are η. In the
channel X²W_i or X³ these monomials are still among the chosen
basis of P/(J²,h²). Its values on quartics are those of B⁰.

We can now choose lifts of the degree-one generators for which τ
vanishes on cubics. A change by a linear map b:V→U at weight two
changes the cubic values by

    ⟨b(p),qr⟩+⟨b(q),pr⟩+⟨b(r),pq⟩,

where products on the right are in B⁰. This formula is exact because
two corrections would give weight at least five.

First choose b on W to cancel η there. In the more general case of
the theorem lift a(y) into U by sending the basis x,W_s of V to
h,XW_s respectively. Part 1 gives exactly the desired change.
This step is unnecessary when η vanishes on Sym³ W.

Next choose b(X) to cancel the residual entries at X³ and XW_i²
by the independence of X² and W_i². Here the two equal terms
involving b(W_i) cancel in characteristic two. The remaining entries
at XW_iW_j form an alternating matrix in i,j. Add elements of L to
b(W_i), prescribing their pairings with XW_j to give the strict
upper triangle of that matrix. Prescribe their pairings with X²
independently to cancel the entries X²W_i. These last changes do
not affect triples from W because L²=0.

To see that these lifts identify the whole algebra with B⁰, also
cancel the lower moments. Add to τ a functional supported on U to
cancel the values on squares of the new generators, possible by
part 2. Remove the remaining alternating matrix of quadratic values
by adding weight-three corrections to the generators using the
perfect pairing of weights one and three, again taking a strict
upper triangle. Neither operation affects higher moments. Finally
adjust the functional on weights zero and one to vanish on the unit
and the generators. It is still nonzero on the socle. It now has
identical values on every polynomial in the lifted generators to
the pure socle functional of B⁰. A polynomial is a relation precisely
when its product with every polynomial has functional value zero,
by generation and nondegeneracy of the Gorenstein pairing. Hence
B≅B⁰.

The pure algebra B⁰ has ARC. Indeed keep Y fixed and nonzero in K
and perform the same graph construction with the pure functional
over K[T]. The basis proof above works unchanged. This family is
homogeneous with T of degree one and Y of degree zero. Its generic
fiber satisfies ARC by the splitting with T invertible. The
[homogeneous specialization theorem](2026-12-31-195647-homogeneous-specialization-and-the-pure-quartic-covers.md)
proves the assertion.

## Return to the original mixed ring

Every height-at-most-one prime of D either avoids T or equals (T).
We have proved ARC for all local factors over the corresponding residue
fields. Flatness and integrality identify the heights of primes of H
and their contractions. At height one, regular-element ascent along
a uniformizer of D localized there gives ARC for the localization of H.
The [codimension-one criterion and regular-element equivalence](2026-10-27-093818-literature-and-status.md#checked-statements-and-scope)
(Claims 2 and 4) give ARC for H and then for H/(T,Y)=R(η). This
argument uses the second parameter to handle the ungradable special
fiber without giving it a grading.
