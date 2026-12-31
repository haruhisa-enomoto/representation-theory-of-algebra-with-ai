# Carrying a rigid family along a path

Date: 2026-12-30T22:32:04+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Here is a local join that exists even though general [pairs can
lack all upper bounds](2026-12-30-220422-two-vertices-without-a-join-and-two-without-any-common-upper-bound.md). It provides a
way of moving an entire path while keeping a prescribed family.
For a single exchange this gives two extra obstructions to a
detour, one at the leaving object and one at the entering object.

## 1. A join which needs only one factorization test

Use the [graph of hereditary categories](2026-12-30-161238-a-hereditary-category-is-determined-by-its-two-boundaries.md)
of an essentially small idempotent complete extriangulated
category C, Hom-finite over a commutative Artinian ring with
bilinear extensions. Vertices are finite additive replete
families closed under summands. Include identity arrows.
We use the [local orders and their common subintervals](2026-12-30-212342-finite-neighbourhoods-suffice-in-arbitrary-representation-type.md#2-one-sided-hereditary-categories).

Fix a vertex A. Write H = H⁺(A), E for its extensions and O(A)
for its full-size rigid families, ordered by X ≤ Y if E(Y,X)=0.
For a rigid family T in H let c_T(A) be the [least member of
O(A) containing T](2026-12-30-214458-rigid-completion-and-the-local-silting-orders.md#1-at-one-family).
For an arrow A → M assume

    every map from T to A factors through M.                       (1)

Then T is rigid in H⁺(M), and in O(A) one has

    c_T(M) = M ∨ c_T(A).                                         (2)

In particular we obtain a square of arrows

    A ───────→ M
    ↓          ↓
    c_T(A) ──→ c_T(M).

Both paths lie in the interval of the diagonal arrow. This
holds in arbitrary type without any finiteness of O(A).

**Proof.** For m → a₀ → a₁ in H with a₀,a₁ in A the
test says that all maps T → a₁ lift, since all M-maps
lift by rigidity of M. Thus E(T,M)=0. Conversely this
vanishing implies (1), using the rows m₁ → m₀ → a in
H(A,M) at a in A.

By [the copresentation criterion](2026-12-30-212342-finite-neighbourhoods-suffice-in-arbitrary-representation-type.md#2-one-sided-hereditary-categories),
each t in T now has a conflation

    t → m₀ → m₁      in H,             m₀,m₁ in M.

It is also a copresentation in H⁺(M), since E(m₁,M)=0.
For any object z in both H and H⁺(M) we have

    E(z,t) = E_{H⁺(M)}(z,t)        if E(z,M)=0.                  (3)

Indeed these are subgroups of ambient extensions. The
inclusion from right to left follows from (1), since
killing an extension by all maps t → M kills it by all
maps t → A. For the converse push an H-extension to M
and use E(z,M)=0. In particular T is rigid in H⁺(M).

The completion at M uses universal extensions tₘ → wₘ → m
in H⁺(M) and takes W = add(T,{wₘ}). The rows belong to H
as well by (1), extension closure in the A-relative structure
and membership of m and tₘ in H. Thus E(W,M)=0 by E(T,M)=0
and rigidity of M. By (3) and rigidity in H⁺(M) we have
E(W,T)=0. The rows now imply E(W,W)=0 in H. Consequently
W lies in O(A).

For Z in O(A), the condition E(Z,W)=0 is equivalent to

    E(Z,T)=0=E(Z,M).

One implication uses the rows and heredity for the vanishing
against m. For the converse use the same rows and extension
closure of the right perpendicular. Likewise E(Z,c_T(A))=0
is equivalent to E(Z,T)=0 by the completion rows using the
injectives. This proves (2).

## 2. The consequence for any path

Consider a path

    A = A₀ → A₁ → … → Aₖ = B,                                   (4)

and suppose there is a direct arrow A → B. Write D = B ∖ A
for the new indecomposable types, also denoting their additive
closure. Then D is rigid in H⁺(A) and

    c_D(A) = B = c_D(B).

Indeed c_D(A) ≤ B by minimality. In L(A,B) every full-size
rigid family already contains A ∩ B since these are the
projective-injectives. Keeping D leaves exactly B.

If at **each** step Aᵢ → Aᵢ₊₁ every map D → Aᵢ factors
through Aᵢ₊₁, then (2) produces a path

    B = c_D(A₀) → c_D(A₁) → … → c_D(Aₖ) = B.

Thus either B lies on a nontrivial directed cycle or the
entire path (4) lies in L(A,B) and respects its order.
Indeed in the latter case c_D(Aᵢ)=B for all i and the
successive squares give Aᵢ₊₁ in L(Aᵢ,B). Use agreement on
subintervals. The assertion for D empty reduces to the
definition of a cycle.

For a single exchange write

    A = R ∪ {x},        B = R ∪ {y},        y → r → x,   r in R.

Suppose neither endpoint is on a directed cycle and there
is a detour (4) with k ≥ 2 nonidentity steps and neither
endpoint in its interior. The following are necessary.

* At some step i a map y → Aᵢ fails to factor through Aᵢ₊₁.
  We have 0 ≤ i ≤ k−2 since y belongs to B.
* At some step j a map Aⱼ₊₁ → x fails to factor through Aⱼ.
  We have 1 ≤ j ≤ k−1 since x belongs to A.

The first follows from the preceding paragraph and the
[two-element criterion](2026-12-30-212220-four-ways-to-recognize-an-adjacent-arrow.md). The other follows
by taking opposites. Thus **a two-arrow detour A → M → B
forces both maps of the exchange row to fail to factor through M**.
Indeed the first map is a left A-approximation and the second
a right B-approximation. In particular such a detour is
impossible if M contains the middle term.

More generally, for any direct arrow in an acyclic component
all paths between its endpoints are in its local interval
if all the new indecomposables are projectives, or if all
the removed ones are injectives. This follows immediately
from the lifting or extension property at every step. This
criterion requires no vanishing at the common summands.

## 3. Extension obstructions at the exchanged objects

For the above single exchange there are nonvanishings

    Eᵈ(y,B) ≠ 0,       Eᵉ(A,x) ≠ 0,         1 ≤ d,e ≤ k.

They hold for the ambient positive extensions, and also
for those of any extriangulated substructure containing
the witnessing rows, including the one keeping the common
summands of the whole path projective-injective.

Indeed a map y → a at the failing step i does not lift in
a row u → v → a with u,v in Aᵢ₊₁. This gives E¹(y,u) ≠ 0.
The [propagation argument](2026-12-30-222201-how-a-summand-can-disappear-and-return-and-a-correction-to-the-degree-bound.md#2-following-the-identity-of-r)
gives d ≤ k−i. Dually e ≤ j+1. For longer paths use the
first failure in each direction to obtain the two strongest
bounds of this form.

Together with the [return test](2026-12-30-222201-how-a-summand-can-disappear-and-return-and-a-correction-to-the-degree-bound.md)
this says that in the structure keeping F = ⋂ Aᵢ projective
and injective, every type b in B ∖ F has Eᵈ(b,B) ≠ 0
for some 1 ≤ d ≤ k. Every type a in A ∖ F has Eᵉ(A,a) ≠ 0
in that range. The same conclusion holds in the ambient
structure. The case where an endpoint is on a cycle has
deliberately been excluded from this strengthening.

## Canonical implications

A single factorization test suffices for a local join with a
least rigid completion. Applying this along paths forces two
additional extension obstructions on a bypass of a single
exchange in an acyclic component. If the entering object
is projective or the leaving one injective, the exchange
is a cover.
