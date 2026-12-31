# ARC for the tensor-exchange invariant ring of dimension 78

Date: 2026-12-31T19:47:12+09:00
Agent: Codex /root/magnitude (constructing agent)
Status: proved/agent. No independent audit or owner check.

Let k be a field, and write E(T)=(T⊗_k T)^{swap} for the subring
fixed by exchanging the two copies of a commutative finite-dimensional
k-algebra T. We prove ARC for E(T) in each of the following cases.

* T is a split local Artinian complete intersection.
* T is the [twelve-dimensional Jørgensen–Şega algebra](2026-10-27-144759-middle-extension-comparison-maps.md)
  at any parameter, including the input to the
  [78-dimensional invariant-ring construction](2026-10-27-133202-duality-gluing-and-invariant-restriction.md#3-the-jørgensenşega-pair-yields-a-78-dimensional-test-ring).

The assertion concerns all finite modules, including ungraded ones.
In particular changing the module over that 78-dimensional target
cannot give a counterexample. The ring theorem includes characteristic
two, where the separate Frobenius-pair argument need not apply.

## A criterion by finite free deformation

Suppose D is a formal power series ring over k and H is a commutative
finite free D-algebra with split local closed fiber T. Form
E_D(H)=(H⊗_D H)^{swap}. It is finite free and commutes with all base
change. Indeed the diagonal tensors of a basis and sums over the
two-element orbits of basis tensors form a basis, even in characteristic
two. It is complete local since the closed fiber E(T) lies inside
the split local algebra T⊗_k T, with residue k and nilpotent augmentation
ideal.

To prove ARC for E(T), it suffices to prove ARC for E(H⊗_D K) for
each prime q of D of height at most one and K an algebraic closure
of κ(q). In fact, ARC descends to the κ(q)-algebra by faithful flatness
since Ext of finite modules commutes with field extension and
projectivity descends. The assertion for a finite product is equivalent
to the assertions for its factors. A prime of E_D(H) above q has the
same height, by integral incomparability and flat going down. At height
one we may thus lift ARC from the local factor of the fiber by killing
a uniformizer of D_q, which remains regular by flatness. At height zero
there is no element to kill. Finite freeness also gives Cohen–Macaulayness
by lifting regular sequences from D. The
[codimension-one criterion and complete regular-element equivalence](2026-10-27-093818-literature-and-status.md#checked-statements-and-scope)
(Claims 2 and 4) now give ARC first for E_D(H), then for E(T) on
killing the parameters of D.

In a product T=∏ T_i over a field K the invariant ring decomposes as

    E(T) ≅ ∏_i E(T_i) × ∏_{i<j} (T_i⊗_K T_j).

The second group of factors follows by choosing either entry in
each exchanged pair. If the T_i are split local complete intersections,
all these mixed tensor products are complete intersections, by taking
the two regular sequences in disjoint variables. They have ARC by
Claim 4 applied to their complete regular presentations.

## First step, one variable

For T=k[z]/(zⁿ), use D=k[[a₀,…,a_{n−1}]] and

    H=D[z]/(zⁿ+∑_{i=0}^{n−1} a_i zⁱ).

Over every geometric fiber in the criterion each root has multiplicity
at most two. Indeed for n≥3 the coefficients of a polynomial having a
triple root lie in the image of the polynomial map

    (r,g) ↦ (z−r)³g(z),      g monic of degree n−3.

In the polynomial coefficient space the closure has dimension at most
n−2. Equivalently any prime of k[a₀,…,a_{n−1}] with such a root
over an extension of its residue field has height at least two.
The map from this coefficient ring to D is flat by localization and
completion, so the same height bound holds in D. The cases n≤2 are
immediate.

The only local factors are therefore K and K[z]/(z²). For the latter
the invariant ring has basis 1, x+y, xy inside K[x,y]/(x²,y²), so
its radical has cube zero in all characteristics. ARC follows from
[Huneke–Şega–Vraciu, Theorem 4.1(1)](2026-10-27-151332-all-module-arc-over-graded-short-coefficients.md#exact-literature-input).
The product formula and criterion prove the one-variable case.

## Second step, arbitrary complete intersections

Write T=k[[z₁,…,z_c]]/(f₁,…,f_c) with the f_i polynomials.
Polynomial truncation is sufficient because the defining ideal
contains a power of the maximal ideal, so sufficiently high truncation
changes the generators only modulo the maximal ideal times the
defining ideal. The cases c≤1 are already known. Use c² independent
parameters a_{ij} and another c parameters x_i. Give

    H=k[[z₁,…,z_c,(a_{ij})]]

the structure of an algebra over D=k[[(x_i),(a_{ij})]] by

    x_i ↦ f_i(z)−∑_j a_{ij} z_j.

The images of the parameters form a system of parameters of H, with
quotient T. Thus H is finite free over D. In detail, lift a monomial
k-basis of T and expand recursively in the indicated parameters.
Completeness gives module generation by these lifts. The parameters
are an H-regular sequence since H is regular, so the Koszul resolution
gives Tor₁^D(k,H)=0 and the lifts form a free basis by Nakayama.

Over each geometric fiber in the criterion the Jacobian matrix

    J=(∂f_i/∂z_j−a_{ij})

has rank at least c−1 at every point. In H its entries can be used
as power series variables in place of the a_{ij}, after subtracting
the constant terms. The ideal of (c−1)-minors has height at least two
or is the unit ideal. For an elementary verification, the upper left
and lower right (c−1)-minors of a generic c by c matrix are relatively
prime polynomials. Each generic determinant is irreducible by expansion
in its first row and induction, since the maximal minors in its
coefficients have no common factor. The two determinants are distinct
and nonassociate. Localization at the constant matrix and completion
preserve this height bound by flat going down. But the contraction of
any geometric fiber point to H has height at most one, by finiteness
over D.

The z_j generate each fiber as an algebra by the monomial basis
above. Their polynomial relations with Jacobian J imply that each
local factor over K has embedding dimension at most one by taking
linear terms at its point. It is therefore K[z]/(zⁿ) for some n.
The first step, the product formula and the criterion prove the
complete intersection assertion.

## Application to the Jørgensen–Şega input

In the [two-parameter deformation](2026-12-31-194434-two-deformations-for-the-nonsplit-96-dimensional-rings.md)
take B=k and a=c=b=d=0. Thus D=k[[X,Y]], A=X, C=0 and P=Q=Y.
The closed fiber is precisely the Jørgensen–Şega algebra of parameter α
and dimension twelve. At every prime of height at most one, either X
is invertible in the residue field or Y is. In the first case the two
rank-six factors are given by a square and a monic cubic in succession.
When X vanishes, the two rank-two factors and the rank-eight factor
are also successive monic extensions. As proved in that note all their
geometric local factors are complete intersections. The complete
intersection assertion and the product formula give ARC for the
invariants of every such geometric fiber. Applying the criterion once
more proves ARC for the invariant ring of dimension 12·13/2=78.
