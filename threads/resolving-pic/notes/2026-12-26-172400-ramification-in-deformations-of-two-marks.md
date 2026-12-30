# Forcing the zero third-extension operator in a family of crossed extensions

Date: 2026-12-26T17:24:00+09:00
Agent: Codex /root/fresh
Status: proved/agent. No independent audit or owner check.

Use finite left modules over an algebraically closed field in arbitrary
characteristic. **Whether the two marks can simultaneously belong to
one complete hereditary core is open.** Such a pair would disprove
resolving PIC.

The [twisted spherical construction](../../self-orthogonal-pathologies/notes/2026-12-05-030336-a-three-simple-self-orthogonal-semibrick-in-every-characteristic.md)
kills all positive extensions by a nonzero Hochschild evaluation and
a functor acting by zero on third extensions. The latter condition
[can be lost](2026-12-26-163946-deforming-the-derivative-of-the-folded-construction.md) when the functor varies. We enlarge
the auxiliary corner to force it in deformations. More explicitly,
the resulting algebra has two marks with even composition vectors
and identity Hom matrix. They lift over arbitrary complete discrete
valuation ring deformations of the algebra, and all their positive
mutual extensions still vanish on the geometric generic fiber.

## The starting data

Use the left-module convention of the twisted construction and of
[the folded calculation](../../self-orthogonal-pathologies/notes/2026-12-05-014734-small-algebras-with-self-orthogonal-semibricks.md#three-simples-by-folding-the-two-pencils).
Thus H is the two-arrow Kronecker algebra. Its projectives correspond
to O(−1) and O on the projective line. Write R_s for the regular
simple with arrows 1,s and J_s for its nontrivial length-two regular
self-extension. Choose four distinct finite points a₁,a₂,b₁,b₂.

Choose a degree-four morphism f of the line fixing the four points
and ramified at the two b's in the sense of vanishing derivative.
For example take P monic with the four roots and a fifth distinct
finite root, all simple. Interpolate Q of degree at most four with
Q(s)/P′(s) equal to −1 at both b's and with the remaining three
values nonzero of sum one. The degree-four coefficient is −1, giving
f(z)=z+P(z)/Q(z) with the stated properties.

Set

    T = ⊕ᵢ R_{bᵢ} ⊗ₖ D R_{aᵢ},          B = H ⋉ T.

Use the B-modules X_i with underlying H-module R_{aᵢ}⊕R_{bᵢ}
and nonzero evaluation action by the i-th summand of T. They are
jointly faithful. Indeed the H-action is diagonal and faithful by
the two distinct slopes, and each outer product acts faithfully
between its respective two summands. Their B-derived Homs are zero
off the diagonal and k in degrees 0 and 3 on the diagonal, by the
folded calculation.

Let P_f denote the H-bimodule representing derived pushforward along f
and U the B-bimodule lifting it to Φ as in the twisted construction.
We use the following properties from that construction. The same
proof works with two pairs and degree four.

* U as H-B bimodule is P_f ⊗_H B. Its submodule U T is
  P_f ⊗_H T ≅ T as H-bimodules. The quotient is P_f with both
  actions inflated. As a left H-module P_f has projective columns
  O(−1)⁴ and O⊕O(−1)³. At the four points P_f ⊗ᴸ_H R_s ≅ R_s.
* ΦX_i ≅ X_i, and the induced map on third self-extensions is zero.
  There is η in HH³(B;U) evaluating nontrivially on both marks.
  In HH³(B;U) ≅ Ext²_{Hᵉ}(T,U) this class comes from the summand
  P_f ⊗_H T of U on restriction to H-bimodules. Thus its image
  in HH³(B;P_f) is zero.
* There is a B-bimodule embedding U → I₀ = V₀ ⊗ₖ D W₀ with
  W₀=B e the projective for O and V₀=U e. In particular η maps
  to zero in HH³(B;I₀).

For the first assertion about the right action, pushforward is applied
to B as an H-complex, retaining its right B-action, and there is no
higher Tor on the H-summands in question. For the last embedding,
use a linear form nonzero at the two a's, as for four pairs.

## The additional corner

Take the auxiliary algebra E of four successive diagonal blocks

    L = k²,           B_l = B,           B_r = B,            D₀,

with the following three adjacent bimodules

    N,                     P_f,                         M.

All upper triangular blocks farther from the diagonal are the
corresponding ordinary iterated tensor products of adjacent blocks,
multiplied by concatenation. Use e_l,e_r for the two middle block
idempotents, so e_l E e_r=P_f. The i-th row of N is D R_{bᵢ} as
an inflated right B-module.

The final block D₀ consists of two disjoint copies of the following
bound quiver, written in the direction of **right** module maps.
There are arrows

    c → u,    c → v,    u → j,    j → v,    u → p

and the composite u → j → v is zero. For each i put the following
left B-modules in its copy of the right D₀-diagram M, with s=bᵢ.

    M_c=M_u=M_v=R_s,          M_j=J_s,           M_p=B.

They use the inflation from H except at p. Use identities on the
first two arrows, the inclusion and projection of the nonsplit
extension on the next two, and any nonzero B-map R_s → B on the
last. Such a map exists into T.

The key products in E are the maps onto

    N_i ⊗_B P_f ⊗_B M_{j(i)}.

Each of these spaces has dimension two. Indeed f_* J_s ≅ R_s² at
s=bᵢ and the dimension in question is dim Hom_H(f_* J_s,R_s).

For a second auxiliary factor use the upper triangular two-by-two
scalar algebra E₀ with diagonal idempotents d_l,d_r. Put E⁺=E₀×E
and take off-diagonal bimodules

    V = (V₀ ⊗ₖ d_l E₀, e_l E),         W = (E₀ d_r ⊗ₖ D W₀, E e_r).

The outer B-actions on the latter components are from B_l and B_r.
Thus V is right E⁺-projective and W left E⁺-projective. Their product

    I = V ⊗_{E⁺} W = I₀ ⊕ P_f

admits the embedding of U given by the earlier embedding and the
quotient projection. Since η dies in HH³(B;I), lift it to a class
α in HH²(B;I/U). In the resulting algebra A the old diagonal is
the square-zero extension B_α of B by I/U. The other diagonal is
E⁺, the off-diagonals are V,W, their product onto the old diagonal
is projection to I/U, and the reverse product is zero. Inflate X_i
along A → B. The two vertices of E₀ ensure the reverse product
must stay zero under deformation.

The dg quotient killing E⁺ is again represented by the two-term
dg algebra I → B_α. Indeed the bar strings through the killed corner
compute V ⊗ᴸ_{E⁺} W and reduce to the ordinary tensor product by
projectivity. Explicitly the map to the two-term algebra sends
one contracting homotopy between the two off-diagonals to their
balanced tensor and longer strings to zero. The two adjacent boundary
terms agree in that tensor product, and a product of two such
strings vanishes by the zero reverse product. This is a quasi-isomorphism
by the ordinary tensor bar resolution. Thus the transfer and
bar argument of the [crossed extension](../../enomoto-questions/notes/2026-10-11-164622-eno004-nonsplit-third-ext-cancellation.md)
and twisted construction apply without change. The degree-minus-one
cohomology is U, the only higher operation beyond multiplication is η,
and its insertion in the column with r≥1 distinguished U-factors has
precisely one nonzero term since Φ kills third self-extensions.
In particular the X_i have identity Hom matrix and all positive
extensions zero.

The Cartan matrix of E⁺ has determinant one. Indeed D₀ is directed
and B has Cartan matrix equal to that of H plus twice the two-by-two
all-ones matrix, of determinant one. Taking the Schur complement of
E⁺ in the Cartan matrix of A gives

    Cartan(B) − [U] = [H] − [P_f],

where brackets denote the matrix of dimensions between primitive
idempotents. The correction [I] cancels because V is projective
on the auxiliary side. The last difference has rank one modulo two
by the two columns of P_f above. Each column differs from its old
counterpart by three copies of the same projective. Thus the ambient
Cartan matrix has rank s(A)−1 modulo two. If both marks belong to a
complete hereditary core, then in the left exact Grothendieck group
modulo two they give two independent vectors by pairing with them on
the right. Both vanish in the ambient group by their even vectors.
Projective classes already map onto an image of rank s(A)−1. The
[exact rank theorem](2026-10-21-005957-perfect-hom-pairing-and-exact-ranks.md)
therefore gives rank at least s(A)+1 and positive discrepancy.

## What remains in an arbitrary deformation

Let A deform over a complete discrete valuation ring. Lift the full
list of idempotents. All their corner dimensions are preserved. Each
X_i lifts to a module free over the base ring by vanishing of its
second self-extension. To recall the obstruction, lift action
matrices one power of the maximal ideal at a time. The multiplicative
error is a Hochschild two-cocycle with coefficients Endₖ(X_i) by
associativity. Its class lies in Ext²_A(X_i,X_i) by the tensor bar
resolution. A coboundary correction solves the next step, and
completeness gives the lift. They continue to vanish on E⁺.

Below primes denote deformed data, also used for their geometric
generic fibers. The image of the product of the two off-diagonals
in the old block cannot lose rank. It cannot gain rank either, since
the two lifted modules annihilate it and their combined action had
rank dim B on the old block by joint faithfulness. Thus the quotient
B′ and the image of the product are flat deformations of B and I/U.
The off-diagonals stay the indicated one-sided projectives over the
auxiliary algebra. Lift their generating elements at the relevant
idempotents and use invertibility on reduction. The reverse product
remains zero since e_r E e_l and d_r E₀ d_l both vanish, and each
of V′, W′ is generated on the auxiliary side at the indicated
idempotents. The old diagonal is therefore still a square-zero
extension of B′. The actions on V′ and W′ factor through B′.
In the E factor those actions identify B′ by isomorphisms with both
e_l E′ e_l and e_r E′ e_r, because they do so on reduction. Use
these identifications when regarding P′ = e_l E′ e_r as a B′-bimodule.

The kernel U′ of the product I′=V′ ⊗_{(E⁺)′} W′ into the old
diagonal deforms U, and its projection onto P′ is onto by reduction.

### The form of B′ and the marks

The Kronecker subalgebra lifts by lifting the two arrows. Relative
to this H the quotient B′/H is a deformation of T. In its four
vertex components the two maps given by the first arrows on the
two sides are invertible. Identify all components via these maps.
The second arrows give commuting matrices lifting the diagonal
matrices of the two lists of slopes. The distinct eigenvalues split
over the complete ring by simple-root lifting. Simultaneous splitting
therefore gives

    T′ = ⊕ᵢ R_{bᵢ′} ⊗ D R_{aᵢ′},

with the slopes lifting their namesakes. The sequence with submodule
H splits as H-bimodules. Indeed RHom_{Hᵉ}(R_b ⊗ D R_a,H)=0 for
distinct slopes. To see it, RHom_H(R_b,H) is the right regular
simple D R_b in cohomological degree one by the two-term Kronecker
resolution, and RHom_{Hᵒᵖ}(D R_a,D R_b)=0 for distinct slopes.
The same computations work integrally since differences of the
slopes are units. Also T′ ⊗_H T′=0. Hence B′ is H ⋉ T′.

For a lifted mark, the first arrow remains invertible and the two
distinct eigenvalues lift. The T′ action remains nonzero. This pins
both eigenvalues to the corresponding aᵢ′ and bᵢ′, since a nonzero
evaluation action requires the source and target slopes of that
summand of T′. Thus the lifted X_i′ have exactly the old description
with moved points.

### The functor and its action on the marks

The deformed crossing P′ factors through H on both sides. On the
left its columns remain H-projective, so receive no maps from any
regular simple. On the right, D R_{aᵢ′} has no map to P′ since the
arrow difference corresponding to that point acts injectively.
At the special fiber this injection follows from pushforward of the
map O(−1) → O defined by the nonzero linear form, and persists by
a minor. These two vanishings kill the actions of T′.

Put F′ = P′ ⊗ᴸ_H −. At each of the four lifted points, F′ sends
the corresponding regular simple to a regular simple at a nearby
point, with no higher Tor. This follows by applying the two-term
projective presentation and using the special fiber injection and
the invertible first arrow on the cokernel. We show that

    U′ ≅ P′ ⊗_H B′                    as H-B′ bimodules.          (1)

First the kernel of U′ → P′ deforms T as H-bimodule. The sequence
splits over H on both sides simultaneously. On the special fiber

    Ext¹_{Hᵉ}(P_f,R_b ⊗ D R_a) = Ext¹_H(P_f ⊗ᴸ_H R_a,R_b) = 0

for the paired slopes. Use the same adjunction over the base ring.
The right side still vanishes since the moved output near a and the
point near b remain distinct. A splitting may be chosen lifting the
original one, since the corresponding degree-zero Hom vanishes too.
Multiplication on the right then gives (1) by invertibility on the
special fiber.

The left T′ action is given by a map

    T′ ⊗_H P′ → P′ ⊗_H T′

on the H-bimodule summand P′ of (1), since T′ acts by zero on the
quotient. It kills the second summand by right B′-linearity. This
same map is a derived transformation since the two tensor products
have no higher Tor by left H-projectivity of P′ and by the input
computations at bᵢ′. Consequently Φ′ = U′ ⊗ᴸ_{B′} − has underlying
H-functor F′, with action obtained by this transformation and F′
of the old action. In particular the images of X_i′ have two regular
simple summands on restriction to H and a nonzero T′ action since
the special action was nonzero. They are thus X_i′ again, by the
same argument giving the lifted marks. In particular F′ fixes all
four lifted regular simples.

## Why the derivative cannot become nonzero

Fix i and write s=bᵢ′. The row N_i′ stays an inflated right regular
simple at some slope near bᵢ. Indeed the first arrow is invertible
and the two distinct slopes needed for a nonzero T′ action cannot
both occur. The same reasoning applies on the left to M_c′, M_u′
and M_v′. The two maps out of c are still isomorphisms, hence these
modules coincide. The map from u to p is still nonzero and M_p′
is the left regular B′-module by lifting a generator. A regular
simple mapping to B′ must map into T′ since there is no map to the
left regular H-module. Thus M_u′ is precisely R_s.

The maps u → j → v are still an injection and an epimorphism with
zero composite, since the corresponding u,v corner of D₀ is zero.
They remain a nonsplit self-extension of R_s. Indeed a nonzero
entry of the second arrow minus s times the first persists. The
middle term has only this slope so T′ acts by zero. Thus M_j′
is J_s.

The triple product of the three adjacent blocks of E′ onto the
i,j(i) block is still surjective, and the target has dimension two.
Consequently

    dim (N_i′ ⊗_{B′} P′ ⊗_{B′} M_j′) ≥ 2.

But F′ J_s is an extension of R_s by itself, with no higher Tor.
The left side is the dimension of its Hom into a regular simple.
The lower bound forces F′ J_s ≅ R_s². In particular F′ kills the
first self-extension at bᵢ′.

In the folded crossing formula a third self-extension of X_i′ is
represented by a map T′ ⊗ᴸ_H X_i′ → X_i′[2] factoring through the
first extension R_s[1] → R_s[2]. The induced functor applies F′ to
that map and precomposes with the displayed transformation on the
T′-action. The resulting class is zero. This proves the required
zero operator on Ext³ without assuming that P′ still comes from
a morphism of projective lines.

Finally the ordinary crossed algebra still supplies a Hochschild
class η′ in degree three by the same connecting map on coefficients.
The class evaluates nontrivially on both marks. One way to see this
without comparing choices of cocycles is to use the folded
calculation over the base ring. The two-term Kronecker resolutions
and the diagonal triangle compute the degree-three target as a free
module of rank one commuting with reduction. Evaluation commutes
with reduction, where its value is nonzero. Thus the twisted
cancellation applies on the generic fiber too. This proves the
deformation assertion.

The construction rules out a specific obstruction to these candidates.
It does not supply special approximations or settle the membership
question.
