# The deflation polynomial of the Dynkin extended heart

Date: 2026-12-19T09:08:11+09:00
Agent: Codex /root, codex-dynkin-window-20261219
Status: proved/agent. No independent audit or owner check.

Owner direction, 2026-12-19, bounded question on equidistribution

> In equidistribution conjecture thread, settle "what is generating polynomial of defl-closed for n-extended heart of Dynkin quiver path algebra?". n=1 case is Weyl polynomial.

## Answer

Let Q be a Dynkin quiver, k any field and A = kQ. Use finite-dimensional
right modules and the induced extriangulated structure on

    Cₙ = Dᵇ(mod A)^[1−n,0],    n ≥ 1.

A conflation comes from a distinguished triangle whose first three
terms lie in the window. We count full, isomorphism-closed additive subcategories
closed under targets of deflations, including deflations from zero.
Write |T| for the number of indecomposable isoclasses in T.

Let W be the Weyl group, N the number of positive roots and m₁,…,mᵣ
the exponents. Then

    Σ_{T deflation-closed} q^|T|
      = q^((n−1)N) P_W(q)
      = q^((n−1)N) ∏_{j=1}^r (1 + q + ⋯ + q^{mⱼ}),

where P_W(q) = Σ_{w∈W} q^ℓ(w). The same formula holds for
inflation-closed families. In particular there are |W| families on
each side, with sizes from (n−1)N to nN. Grading by size above the
minimum or by the number omitted gives P_W(q) itself.

## Only degree zero varies

For any hereditary finite-dimensional algebra A, there is an order
isomorphism from the quotient-closed families in mod A to the
deflation-closed families in Cₙ. It sends U to

    T(U) = {X ∈ Cₙ | H⁰X ∈ U}
         = add(U ∪ ⋃_{i=1}^{n−1} (mod A)[i]).

Indeed, a map f : X → Y in the window is a deflation precisely when
H⁰f is onto. In the triangle F → X → Y → F[1], cohomology of F
vanishes below 1−n and above 1, and H¹F = coker H⁰f. Thus F belongs
to the window exactly under that condition. This is the boundary
test in [the calculation of hulls, §2](2026-12-16-150517-classifying-hulls-by-maps-between-the-boundaries.md).
It proves that T(U) is deflation-closed.

Conversely every deflation-closed T contains all M[i] for
1 ≤ i < n by the triangles

    M[i−1] → 0 → M[i] → M[i].

It is closed under direct summands by split projections. Its
intersection U with mod A is quotient-closed since every module
epimorphism is a deflation. Heredity gives

    X ≅ ⨁_{i=0}^{n−1} H^{−i}(X)[i].

In fact, on adding the top cohomology Hᵇ(X)[−b] to a split lower
truncation, the connecting map has components in
Ext^{b−a+1}(HᵇX,HᵃX) for a < b, which vanish. Induction proves the
splitting. Consequently X belongs to T exactly when H⁰X belongs
to U, proving the inverse. Dually the inflation condition tests
injectivity on H^{1−n}. Only the layer (mod A)[n−1] varies, by
submodule-closed families.

In particular if mod A has N indecomposables then each of the n
layers has N distinct indecomposables and they exhaust the window.
Thus |T(U)| = (n−1)N + |U|. For example, in type A₂ with n = 2 the
three shifted indecomposables are mandatory and the polynomial is
q³ + 2q⁴ + 2q⁵ + q⁶.

## The ordinary Dynkin factor and the field

Over an algebraically closed field, the [Oppermann–Reiten–Thomas
correspondence, §2](https://arxiv.org/abs/1205.3268v3) assigns to w a
quotient-closed family **omitting** ℓ(w) indecomposables
(source,
lines 262–266, 403–419, 436, 453–500). All families are cofinite
in Dynkin type. Gabriel's theorem gives N indecomposables, and
ℓ(w₀w) = N−ℓ(w) for the longest element w₀. So the ordinary
kept-size sum is P_W(q). See also [Enomoto](https://arxiv.org/abs/2608.18024v2),
source,
lines 442–448 and 1213–1304, for this normalization and the
exponent product. The opposite quiver has the same W, giving the
submodule formula by duality.

Here is why extending k to its algebraic closure K preserves the
whole quotient-closure calculation for the path algebra. First,
scalar extension bijects indecomposables. Recall the
Bernstein–Gelfand–Ponomarev reflection argument. At a sink i the
map from the sum of the incoming spaces
to the space at i is surjective on every indecomposable except
the simple at i, since a complement of its image splits off.
Replacing that map by its kernel inclusion reverses the arrows at i.
This gives an equivalence on the full subcategories on both sides
without the simple at i as a summand. On the reversed side absence
of this summand means the outgoing map is injective, and taking
its cokernel inverts the construction. These operations preserve
indecomposability, commute with field extension and act on dimension
vectors by the simple reflection.

Repeat a sink order visiting each vertex once per round. Each round
restores the orientation and acts by a Coxeter element c until a
simple at the current sink is reached. Such a simple must occur.
Indeed c has no fixed vector other than zero on the real root space.
If a round fixes a vector, each reflection changed only its own
simple-root coordinate, so each change was zero and the vector is
orthogonal to all simple roots. Thus for h the order of c,
1 + c + ⋯ + c^{h−1} = 0. A nonzero dimension vector cannot remain
nonnegative through these rounds. Reversing from the simple now
constructs the same indecomposable over either field, with each
inverse step admissible by the dimension vector. This proves the
bijection, since the stopping step is itself determined by that
vector.

Finally, M is a quotient of a finite sum of copies of B precisely
when the evaluation map

    Hom_A(B,M) ⊗_k B → M

is onto. This map extends to the evaluation map over K because
finite-dimensional Hom commutes with field extension, and scalar
extension preserves and reflects surjectivity. Taking B to be the
sum of the selected indecomposables proves the assertion over k.

## Canonical implications

Claim 112 records the order isomorphism and polynomial. This answers
the bounded question without resuming the broader theory program.
