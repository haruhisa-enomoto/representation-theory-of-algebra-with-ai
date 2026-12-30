# One extra vertex over a compact perpendicular

Date: 2026-12-29T03:06:46+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

## The result

Let A be an Artin algebra over a local Artinian base, with a finite
basic list of indecomposable projectives consisting of one object a
and a list B of size m. Use B also for its additive closure. Let W
be a sincere contravariant module on the projectives. Work in
K = Kᵇ(proj A). For the radical representative of a two-term
complex X = (X⁻ → X⁺) in degrees −1,0 write δ(X) for the multiplicity
of a in X⁻. Put

    D = {X two-term : Hom(X,W)=0 in the derived category},
    D₀ = {X in D supported on B}.

Equivalently Hom(X⁺,W) → Hom(X⁻,W) is injective. Use triangles with
all terms in the indicated subcategory. Both subcategories are
extension-closed, by block triangular representatives and the Hom
sequence. Suppose

* the simple at a occurs in the socle of W,
* the torsion class {}^⊥(W|B) in mod B is compact.

Then a occurs in no X⁺ for X in D, by the first hypothesis and
radicality. Thus δ is additive on triangles in D, is nonnegative
and vanishes exactly on D₀.

**Theorem.** The projectives P₀ of D₀ have m indecomposable types.
There is an indecomposable L in D with δ(L)>0 such that

    add(P₀,L) is closed under sources of inflations in D.

Here projective means that Hom(P,D₀[1])=0 for P in D₀.
No compactness is assumed for the perpendicular to W itself.
In particular the adjoining result for
[prescribed shifts](2026-12-28-234037-adjoining-a-splitting-complex-to-prescribed-projective-shifts.md)
can be used even when the original restriction of W does not have
all simples in its socle. The conclusion here is closure at the
first end of a triangle.

## 1. Approximating by shifted objects of D₀

For every X in D take a triangle

    U_X → Y_X → X ─α→ U_X[1]                                      (1)

using a minimal left D₀[1]-approximation. To see existence, the
perpendicular to W|B is functorially finite by
[bicompactness](../../asai-bicompact/notes/2026-12-14-121509-images-finite-length-and-asai-for-artin-algebras.md).
It has a finite generator under quotients of sums, by approximating
the regular module. Take a projective presentation G on B of such
a generator. For every T in D₀ there is a map G^r → T inducing a
surjection on degree-zero modules over B. This is ordinary lifting
of presentations. The map on degree-zero modules over A is still
surjective by right exactness of induction from B, or just because
these modules are generated on B. For any two-term X, the group
Hom(X,T[1]) is the cokernel of

    Hom(X⁺,H⁰T) → Hom(X⁻,H⁰T).

Hence Hom(X,G^r[1]) → Hom(X,T[1]) is onto. Finitely many generators
of Hom(X,G[1]) suffice before minimizing. When B is empty use the
zero approximation.

In fact U_X belongs to P₀. For any triangle T → E → U_X → T[1]
in D₀, lift α to E[1] using Hom(X,T[2])=0. The lift factors
through α. Left minimality implies E → U_X splits, as claimed.
The approximation property and the Hom sequence now give

    Y_X in D₁ = {Y in D : Hom(Y,D₀[1])=0}.

Indeed the connecting map from Hom(U_X[1],T[1]) surjects onto
Hom(X,T[1]), and Hom(U_X,T[1])=0. The subcategory D₁ is
extension-closed, with D₁ ∩ D₀ = P₀. In particular if X belongs
to D₀ then both U_X and Y_X belong to P₀.

## 2. A finite list with no positive self maps

We use the following elementary independence fact. In a collection
of two-term complexes with Hom(X,Y[1])=0 for every ordered pair,
the classes of the nonisomorphic indecomposable summands in the
split projective lattice are independent. We give details to include
the base ring in the assertion.

For a finite sublist, choose radical representatives. No projective
can occur in opposite degrees, by testing the identity entry in
the maps from a negative term to a positive term modulo homotopies.
A relation would therefore give two sums with the same terms and
differentials d and e. Reduce the projective morphism spaces modulo
the maximal ideal of the base and then extend to an algebraic
closure of the residue field. Each differential has an open orbit
in the same affine space of maps. Indeed the orbit map has
surjective differential by the vanishing to the shift, which says
exactly that all maps are sums of compositions on the two sides
with that differential. The change-of-basis groups are open in
their endomorphism spaces. The two orbits meet by irreducibility.
An isomorphism descends first to a finite extension and then gives
an isomorphism of equal positive powers over the residue field,
by restriction of scalars. Lift its two matrices back to the Artinian
base. They are invertible, and their error in the chain equation
lies in the maximal ideal times the space of maps. The linear map
giving that equation is surjective by the cross vanishing to the
shift. Thus the error can be corrected by matrices with entries in
the maximal ideal times the corresponding morphism spaces, retaining
invertibility. Krull–Schmidt now gives the assertion.

Apply this to P₀. Its classes span the lattice on B by (1) for b[1]
with b in B. Thus it has precisely m indecomposables. All summands
of Y_{a[1]} together with P₀ also have the vanishing of the
preceding paragraph. Indeed the maps to P₀[1] vanish by D₁, and
those to Y_{a[1]}[1] vanish by (1) and the two-term degrees. Since
δ(Y_{a[1]})=1 there is one new indecomposable A₁ with δ=1. Put

    P = add(P₀,A₁).

In D₁ the category P is closed under deflations. In fact if
R → P′ → Z is a triangle there with P′ in P, then Hom(P,Z[1])=0
by the two-term degrees and the vanishing to P′[1]. Also
Hom(Z,P[1])=0 by D₁ and (1) for a[1]. Applying Hom(Z,−) gives
Hom(Z,Z[1])=0. Independence then forces Z in P. The category P₀
is closed both ways in D₁ by additivity of δ.

## 3. The new test on P

For a map d:P′ → P″ in P, complete to a triangle

    Y → P′ ─d→ P″ → Y[1].

This is a conflation in D₁ exactly when d evaluates injectively on

    W′ = D H⁰(−)|P ⊕ Hom(−,W[1])|P,

where the D on the right is Artin duality on the underlying base
modules and Hom is derived. Indeed Y is two-term exactly when
H⁰d is onto. The only extra term of the cone shifted back is in
degree 1 and surjectivity splits it off by projectivity. The
vanishing of Hom(Y,W) then says precisely that the second evaluation
is injective by the Hom sequence. Vanishing to D₀[1] is automatic
by the same sequence and the degrees.

Every such map on P₀ splits as an epimorphism since its first term
is in P₀ and P₀ has no maps to P₀[1]. Hence W′ restricted to P₀
has all simples in its socle. Otherwise take a map to the missing
vertex whose components generate all radical maps to it on P₀.
This is a radical deflation, a contradiction. The simple at A₁
belongs to the socle of W′ on P. Otherwise use the same argument
on P to obtain a radical deflation to A₁. Composing repeatedly
on its A₁-summands eventually gives zero components from A₁ by
nilpotence of the endomorphism radical. The remaining map from P₀
is still a deflation by the test, contrary to δ. In particular W′
is sincere.

Apply [the prescribed-shift theorem](2026-12-28-234037-adjoining-a-splitting-complex-to-prescribed-projective-shifts.md)
on this additive category P. We obtain a radical map d with an
indecomposable two-term complex over P and a triangle in D₁

    L → A₁^s ⊕ P′₀ ─d→ P″₀ → L[1],       s>0,    P′₀,P″₀ in P₀.

Thus δ(L)=s. It has no P₀ summand. The projection to such a summand
would extend across the first map since Hom(P″₀,P₀[1])=0 and split
a zero column off d.

For any inflation into L^r ⊕ P‴₀ in D₁, compose with this first map
on the L-summands. The composition axiom gives a factorization of
d^r with zero columns added through two deflations. The intervening
object lies in P by deflation closure. The triangle of these
composable maps, now in the homotopy category of P, has middle the
complex d^r plus shifts of P₀. It splits by the prescribed-shift
theorem. Thus the first factor as a complex is a sum of copies of
d, shifts of P₀ and contractible terms, by minimal representatives.
Taking its shifted cone back in K shows that the source of the
inflation is in add(L,P₀). Applied to an indecomposable summand of L
this proves indecomposability, since L has no P₀ summand.

## 4. Restoring all triangles

Take any triangle R → F → Z → R[1] in D with F in add(P₀,L).
Then R belongs to D₁ by the Hom sequence and the degrees.
Use (1) for Z. Since Hom(F,U_Z[1])=0 the pullback of (1) to F
splits. The common-target diagram gives a triangle

    R → F ⊕ U_Z → Y_Z → R[1]

in D₁. Since U_Z belongs to P₀, §3 applies. This puts R in
add(P₀,L), proving the theorem for D.
