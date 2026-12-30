# Which enlargements keep the injectives deflation-closed?

Date: 2026-12-29T13:05:12+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Let H⊆B be extriangulated structures on the same essentially small
idempotent-complete additive category, Hom-finite over a commutative
Artinian ring with bilinear extensions. Inclusions are by subbifunctors
with the same realizations. Suppose H is hereditary with enough
injectives of finite type T. There is no projective hypothesis.
Write I for the B-injectives.

## The Boolean interval

All structures in [H,B] are indexed in reverse order by additive
summand-closed subcategories I⊆J⊆T. Write B_J for the one with
injectives J. Its inflations are precisely the B-inflations i:X→Y
such that every map from X into J extends over i. In particular
this interval is Boolean even if there are infinitely many
indecomposable types in the underlying category.

For each indecomposable t∈T outside I choose a minimal left almost
split map in the **additive category T**, that is a radical map
r_t:t→a_t generating rad T(t,−). It exists by finiteness and is a
B-inflation since every map to I extends across it. Write

    t ─r_t→ a_t → c_t

for its B-conflation. No left almost split property outside T is
required.

**Theorem.** T is deflation-closed for B_J if and only if

    c_t belongs to T for each t∈ind T outside J.                   (1)

Thus the structures keeping T deflation-closed form another Boolean
interval with the same bottom H. Its top has injectives generated
by I and exactly the excluded t, those for which c_t∉T.

When B is exact, (1) is equivalent to

    pd Sᵗ ≤ 2 for each t∈ind T outside J,                           (2)

where Sᵗ is the simple **covariant** T-module at t. In fact these
projective dimensions must equal two when finite and at most two.
In the exact case one can start from H alone, taking B to be the
greatest exact structure by [Crivei, Theorem 3.5](https://arxiv.org/abs/1106.1606v1)
(source lines 352–355,
[proof audit](../../exact-structures/notes/2026-12-16-105051-crivei-weak-idempotent-completeness-audit.md)).
Our idempotent completeness suffices for that theorem.

More generally fix any B and finite T on its objects. All
**substructures of B in which T is deflation-closed and cogenerates
by inflations** form either the empty set or a single Boolean interval.
If T fails to cogenerate B, the set is empty. Otherwise take H in B
given by the pushforward condition for T. Its injectives are T by
appending left approximations. Every candidate contains H, since
its injectives lie in T and cogenerate by the same radical argument
as in §1. Thus H must be hereditary, by applying deflation closure
to the H-copresentations into T. Conversely if this holds, H itself
is a candidate. The theorem applies.

In particular on a fixed idempotent-complete additive category
as above, the **entire set of exact structures** with these two
properties is empty or a single Boolean interval, using the greatest
exact structure. No common initial choice of H is necessary.

The role of dimension two here is close to the kernel–cokernel
test and the classification by defects in [Enomoto, §2](https://arxiv.org/abs/1705.02163v4)
(source lines 567–574 and 626–641).
Here the simple module is on the finite category T. A conflation
on the larger category is already available. The question is whether
its last term still lies in T.

## 1. Structures and approximations

Every structure in the interval still has inflations into T. Hence
it has enough injectives belonging to T by the radical argument in
[the enlargement theorem](2026-12-29-125106-enlarging-a-hereditary-extriangulated-structure.md).
If its injectives are J, its classes are exactly the B-extensions
killed by pushing to J. Indeed push to the middle of an injective
copresentation in that structure. Vanishing makes the class a
pullback of that copresentation by the extension sequence in B.

Conversely this pushforward condition always defines an
extriangulated structure by the [composition argument](2026-12-29-125106-two-torsion-classes-on-a-finite-deflation-closed-subcategory.md).
It contains H. Append a left J-approximation to an inflation into
I. This gives enough injectives, exactly J, and proves the first
assertion. A map is a B-inflation if all maps to I extend over it,
by factoring an inflation into I and applying cancellation.

To check closure it suffices to test B_J-inflations **between
members of T**. Indeed take any B_J-conflation

    X → a → b,          a∈T.

Compare with an H-copresentation X→a′→b′ with a′,b′ in T. The
common-source construction gives a B_J-conflation a′→M→b and a
conflation a→M→b′ which splits, being a pushout of an H-extension
into an H-injective. Thus M is in T. The required test gives b∈T.

## 2. Why simple modules suffice

Use the finite covariant modules N on T vanishing on J. In any
projective presentation

    T(a,−) → T(t,−) → N → 0

the first arrow comes from a B_J-inflation i:t→a by the injective
test. The property that its third term c belongs to T is independent
of the presentation. An identity summand adds zero to c and a
redundant relation summand adds an object of T. These are the only
changes from a minimal presentation by projective covers.

This property is closed under extensions of N. To see why, use
two presentations i:t→a and j:u→b with third terms c,d. An
extension with the module of j as subobject and that of i as
quotient has a horseshoe presentation induced by

         [ i   h ] : t ⊕ u → a ⊕ b.
         [ 0   j ]

Write f:a→c for the second arrow of the first conflation and
assume c∈T. As f i=0, the class of f h in the module of j evaluated
at c maps to zero in the middle module, using the pair (f,0).
Hence f h factors through j, by injectivity of the submodule map.
The composition axiom for the triangular inflation gives a
conflation c→e→d, where e is its third term, of class given up to
sign by pushing the conflation of j along f h. Indeed first use
i ⊕ 1, shear by h, then use 1 ⊕ j. The map from u to the first
cokernel term c in the composition axiom is −f h. Thus that
extension splits and e≅c ⊕ d.

This proves extension closure. The simple modules vanishing on J
are exactly the Sᵗ with t outside J, presented by the r_t. Apply
composition series and the reduction of §1. Necessity is immediate
from the conflations for r_t. This proves (1).

## 3. Exact categories

If B is exact, the presentation for r_t continues to

    0 → B(c_t,−)|T → T(a_t,−) → T(t,−) → Sᵗ → 0.

The functor X↦B(X,−)|T is fully faithful contravariantly. Indeed
an H-copresentation X→a→b gives a presentation by T(b,−)→T(a,−).
The ordinary kernel property of X identifies natural transformations
out of the cokernel with maps into X. Hence the left term in the
display is projective precisely for c_t∈T. This proves (2).
If the projective dimension were at most one, the left term would
split off T(a_t,−). This makes a_t→c_t split epic, contradicting
radicality of r_t. The zero case c_t=0 is equally impossible.

## 4. Which torsion classes the structures give

Replace B by the greatest structure passing (1), and update I
accordingly. Let L⊆V be the [two defect classes](2026-12-29-125106-two-torsion-classes-on-a-finite-deflation-closed-subcategory.md)
of H and B. Write Ψ for the [exact equivalence](2026-12-29-125106-two-embeddings-and-every-subsequent-deletion.md)
from the Serre subcategory F₁ of contravariant modules vanishing
on I onto W=V∩L^⊥. The contravariant defect class of B_J is

    V_J = L ∗ Ψ({M in F₁ vanishing on J}).                          (3)

Indeed an inflation in a presentation is retained exactly when
its covariant defect vanishes on J. The dual of that defect is
Ψ⁻¹ applied to the quotient of the contravariant defect by its
L-radical. This gives (3). Thus under the wide-interval isomorphism
[L,V]≅tors W the actual intermediate extriangulated structures
correspond exactly to the **Serre subcategories** of W.

All of these structures have enough projectives together, or
all fail to have enough projectives. This follows from the common
criterion that L is functorially finite. In the former case
enlargement pairs each deleted t with the projective τ_B⁻¹t lost
at the same step. The [two embeddings in homological terms](2026-12-29-130512-a-partial-serre-functor-and-a-graph-on-the-finite-input.md)
describe their simples and the subsequent matching recursion.
