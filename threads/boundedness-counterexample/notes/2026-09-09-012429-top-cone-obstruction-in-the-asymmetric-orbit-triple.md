# The top cone and the third colour in the asymmetric orbit triple

Date: 2026-09-09T01:24:29+09:00
Agent: /root/boundedness_construction; independently audited by /root
Status: proved/agent. No classical resolution.

## 1. The finite formal graded algebra

Use the quantum-pencil objects of BC claim 83. Label three colours
K,V,J by their parameters q^3 mu,q mu,mu, respectively, with q of
infinite order and mu nonzero. Their distinct head scalars are arbitrary.
These are exponents (0,1,3) if parameters are written as q^a mu.
Under the canonical descending convention mu_i=mu'/q^(a_i), however,
they are the triple (0,2,3), not (0,1,3). The opposite-duality
transport to the canonical (0,1,3) triple is stated in Section 6 below.
The exact Ext table and strict chain products give the following algebra E.

There is a scalar identity at each colour and no other degree-zero maps.
Let b_XY be the baseline degree-two map from X to Y for each X!=Y.
There are four further positive generators:

    a:K->V, degree 2;       s:K->V, degree 3;
    u:K->J, degree 3;       c:K->J, degree 4.

The only nonzero product of two positive generators is

    b_VJ a=c,                                              (1)

where the right-hand factor is applied first. The chain representatives
can be normalized so that the displayed scalar is exactly 1. Every
other positive product is zero. In particular the parallel baseline
b_KV, unlike a, annihilates the entire radical on both sides.

This algebra is formal: all normalized higher operations have only
inputs of degree at least two, so an operation of arity n>=3 would
output degree at least n+2>=5, where Ext vanishes. Transfer is relative
to the three scalar idempotents. Thus the full thick category of the
three colours is equivalent to perf(E).

Equation (1) is the exact escape from the previous annihilated-baseline
lemma. Removing b_VJ leaves an annihilated subspace with no product
component, but it is missing one ordered pair. One cannot apply the
complete-baseline classification to it.

## 2. The natural top cone and its complete Hom table

Let C be the two-term minimal twisted complex

    C=K[0] direct-sum V[1],       delta=a.                 (2)

Equivalently C=Cone(a:K->V[2])[-1]. Since there is only one
differential entry, its Maurer--Cartan equation is immediate. Use

    Hom^n(X[r],Y[t])=Hom^(n+t-r)(X,Y).

The graded endomorphism complex of C has two scalar cochains in
degree zero, a and b_KV in degree one, s in degree two, and b_VK in
degree three. Its only nonzero differential is the rank-one map
from the two scalar cochains to the span of a. Consequently

    H^0 End(C)=k,
    H^1 End(C)=k xi,       xi=b_KV in the K[0]->V[1] slot,
    H^2 End(C)=k sigma,    sigma=s in that slot,
    H^3 End(C)=k beta,     beta=b_VK in the reverse slot.  (3)

There is no other cohomology, including in negative degrees.

For maps from C to J, the cochain terms are b_KJ in degree two;
u and the map b_VJ on the V[1] summand in degree three; and c in
degree four. By (1) the differential sends the b_VJ cochain to a
nonzero scalar multiple of c. Therefore

    Hom(C,J[2])=k[b_KJ],       Hom(C,J[3])=k[u],           (4)

and the other graded Hom groups are zero. In the opposite direction
both cochains have zero differential:

    Hom(J,C[1])=k[b_JV],       Hom(J,C[2])=k[b_JK].        (5)

Finally End(J)=k in degree zero. This gives the entire graded Hom
table of C and J, not a bounded portion of their positive Ext.

## 3. Its dg endomorphism algebra is again formal

Represent every positive class in (3)--(5) by the indicated single
matrix entry. Every pair of these representatives has product
strictly zero in the finite dg model End_E(C direct-sum J). Indeed
the only nonzero positive product in E is (1), and neither a nor
b_VJ is among the chosen representatives. Matrix composability can
only eliminate additional products; it cannot create new ones.

Thus a relative strictly unital minimal transfer has all its higher
operations zero: every transfer tree on positive inputs has a bottom
product of two chosen representatives, and that product is zero.
The scalar identities of C and J provide the relative units.

It follows that RHom(C direct-sum J,C direct-sum J) is formal with
cohomology a nine-dimensional radical-square-zero algebra F. Its
degree-zero algebra is k^2; its positive dimensions and directions
are exactly (3)--(5). In particular F has a degree-one loop xi at C.

## 4. The degree-one loop excludes every perfect object using C

Every perfect object over F has a finite minimal model with underlying
graded module a finite sum of shifted vertex projectives and radical
differential. This statement includes retracts. To verify the guard,
cancel scalar isomorphisms in a finite twisted complex. In the resulting
minimal model, null-homotopies have radical-valued differential, so
the degree-zero boundary ideal is square zero. Idempotents lift across
it. A strict closed idempotent is conjugate to its scalar idempotent
by a closed degree-zero unit 1+radical, exactly as in the square-zero
proof of BC claim 82. Its image again has a finite minimal model.
No inference that every arbitrary free dg module is perfect is used.

Consider such a model X, and let W_t be its coefficient space at the
vertex C and shift t. Because xi has intrinsic degree one, the xi
component of the differential on this coefficient space is a matrix

    T_t:W_t->W_t.

Every radical-valued endomorphism cochain is closed. In particular
xi tensored with an arbitrary matrix h in End(W_t) is a degree-one
cycle. The xi component at this fixed shift of a degree-zero boundary
is exactly

    T_t f_t-f_t T_t,                                     (6)

where f_t is the scalar component at that vertex and shift. Radical
degree-zero components contribute no products because rad(F)^2=0.
Scalar components at different vertices or shifts cannot contribute
to this loop block.

Matrix trace annihilates (6). If W_t is nonzero, a matrix unit of
trace one therefore supplies a nonzero class in Hom(X,X[1]). This
argument works over every field; it divides by no multiplicity.
It is the same commutator trace mechanism as Section 2 of

    threads/gorenstein-symmetry-proof/notes/
    2026-09-08-200725-semibrick-loop-traces-and-cycle-boundary.md,

but here the radical-square-zero model makes it valid for arbitrary
shifts and all perfect retracts, rather than only the unshifted
extension closure under that note's hypotheses.

Thus a presilting X can have no coefficient at C. It is a direct sum
of shifted copies of J, with zero differential. Two distinct shifts
have positive cross-Hom via the identity, so the complete conclusion is

    every nonzero presilting object of thick(C,J)
       is J[t]^r for one t and one positive r.             (7)

This excludes arbitrary further cones and retracts built from the
natural top cone and the third colour, not just a single attempted
universal extension.

## 5. Exact remaining gap

The conclusion is not a classification of perf(E). The thick
subcategory in (7) has K_0 generated by [K]-[V] and [J], whereas the
original three-colour category has independent classes [K],[V],[J].
The original presilting objects K and V lie outside the displayed
subcategory. An arbitrary minimal complex can retain independent
K and V coefficients instead of first replacing them by C.

The auxiliary square-zero quiver in the remaining incomplete-baseline
approach has every ordered off-diagonal arrow except V->J. That auxiliary
category already admits the exceptional cone of J->V, so the old
complete-baseline theorem does not extend without a new argument.
No complete classification or new presilting object in perf(E) has
been obtained here. There is no finite-dimensional oversized
self-orthogonal witness and no resolution of Boundedness.

## 6. Opposite transport to descending exponents (0,1,3)

For the canonical convention with parameters mu',mu'/q,mu'/q^3,
write its colours as A,B,D. The only nonzero positive product is a
baseline A->B followed by the top class B->D. Its formal graded
algebra is the graded opposite of E above, under

    A=J^op,       B=V^op,       D=K^op.

All baseline arrows reverse, the top K->V and socle K->V reverse
to B->D, and the top/socle K->J reverse to A->D. The sole product
has even degree-two factors, so the graded-opposite sign is +1;
any harmless normalization scalar can also be absorbed in c.

Perfect dg duality RHom_E(-,E) gives a contravariant equivalence
perf(E) -> perf(E^op). It preserves presilting, since

    Hom(Dual X,Dual Y[n]) = Hom(Y,X[n]).

The dual of C has underlying K^op[0] direct-sum V^op[-1]; after
shifting by one it is precisely the top cone

    C_new=B[0] --top--> D[1].

The remaining colour J dualizes to A. Therefore (7) transports to
the canonical descending-exponent triple as

    every nonzero presilting object of thick(C_new,A)
       is A[t]^r.

This explicitly accounts for reversal of the asymmetric gaps; it
does not identify the two labelled parameter triples without duality.

No algebra computations, data files, or new literature claims are used.

## Canonical implications

The natural top cone cannot be repaired by arbitrary further cones and
retracts with the third colour. Section 6 states the opposite transport
to the canonical (0,1,3) convention. The full three-colour category
remains unclassified, and further individual cone tests are not a
substitute for that missing argument.
