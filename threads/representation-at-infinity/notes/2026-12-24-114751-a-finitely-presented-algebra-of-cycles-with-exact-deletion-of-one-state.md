# A finitely presented algebra of cycles with exact deletion of a state

Date: 2026-12-24T11:47:51+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Here is a source of counterexamples to the finitistic dimension
conjecture using a single operation on a very simple category of
finite-dimensional modules. The distinction between finite and
arbitrary modules is essential for the construction.

## 1. The theorem

Over every field k there is a finitely presented unital algebra
Λ with idempotents e and f=1−e, a central idempotent r≤e and
an isomorphism of unital algebras

    σ: Λ → fΛf,          rΛ=k r,           Λ f Λ=(1−r)Λ.                 (1)

On left modules put T V=fV with action through σ. There is an
equivalence on **all** left modules

    Λ-Mod → k-Vect × Λ-Mod,            V ↦ (rV,T V).                    (2)

The finite-dimensional modules are exactly finite sums of
absolutely simple projective injectives C_n of dimension n+1,
one for every n≥0, and

    T C₀=0,                     T C_{n+1}≃C_n.

All structure formulas use integer coefficients and inverses
specified by the finite presentation. In particular every
finite module terminates under T. The regular module does not.
One can read (1) as a Morita equivalence of Λ with k×Λ, with
a specified change in dimensions.

## 2. Two ways of reading a cycle

Use the [rigid cycle labels](2026-12-24-105922-rigid-labels-and-arbitrary-matrices-in-every-characteristic.md#2-a-different-label-for-every-positive-dimension),
now with just **two** extra invertibility conditions.
On a module V=E⊕B with e the first projection use invertible

    W=(r,b;c,d) on E⊕B,           J on B⊕B.

A bar denotes blocks of the inverse, so J̄ is the inverse of
the whole two-by-two matrix. In E⊕B₁⊕B₂ let W_i act on the
root E and the indicated copy of B. Require

    j R = D j,         j=1_E ⊕ J,              D=W₂ W₁,
    R(a,s,t)=(r a+b t, c a+d t, s),                                  (3)

and invert

    1−J₁₂,                 1−J̄₂₁                                     (4)

on B. These are ordinary finite algebra relations, with letters
at the indicated idempotents and both inverse equations. We use
the same letters for the universal elements.

On C_n take E=k and let W be the cycle advancing from the
root through the n states in B and then back to the root.
The two cycles in (3) go through the lists alternately and
consecutively respectively. Use for j the unique relabelling
fixing the root. Position i of the second list (1≤i≤n) goes
to position 2i of the consecutive list. Thus J₁₂ strictly
increases the index when nonzero. Likewise J̄₂₁ takes even
positions of the first list to half the index. Both are
nilpotent, proving (4).

## 3. The part of length zero splits off

The root block of (3) gives r²=r. Using the inverse of (3)
and comparing its column at the root gives

    r̄²=r̄,                     J₁₂ c̄=c̄ r̄.

The root row of R j⁻¹=j⁻¹D gives

    b J̄₂₁=r b.

Consequently c̄ r̄=0 and r b=0 by (4), multiplying the
respective equalities on the right by r̄ and on the left
by r. The column identity means W⁻¹ fixes (r̄ a,0),
so W does too. Thus r r̄=r̄. The row identity means
(r,0)W=(r,0), so r r̄=r. Hence r=r̄, and W fixes
the summand rE with no crossing in either direction.
All the other generating blocks on states have zero
product with r in both orders. This proves centrality and
the direct splitting

    V ≃ C₀ ⊗ₖ rV  ⊕  (1−r)V.

On the remaining part b c̄=1_E by W W⁻¹=1. In particular
e−r=b c̄ in the full algebra. This proves the ideal assertion
of (1). The root-only representation C₀ proves r≠0 and
rΛ=k r.

## 4. Insertion and deletion on the whole category

The insertion from the labels note takes B to B'=B⊕E,
leaving E fixed. Set

    W′(a,s,u)=(u,c a+d s,r a+b s).

On the two expanded lists write the old states first, the
two extra entries last. Use the change of coordinates

    L(a,s,t,u,v)=(a,s,c u+d t,r u+b t,v),
    j′=L⁻¹(j ⊕ 1_E ⊕ 1_E).                                          (5)

The new root block is zero. For H=R or D write
H(a,s,t)=(a₀,s₀,t₀) and put

    H⁺(a,s,t,u,v)=(v,s₀,t₀,a₀,u).

Then R′=R⁺ and L D′ L⁻¹=D⁺ by multiplication. This proves
(3) after insertion. The off-diagonal blocks needed in (4)
are

    J′₁₂ = ( J₁₂      0 ),        (J′⁻¹)₂₁ = ( J̄₂₁     J̄₂₂ c ).
           ( b̄ J₂₂   0 )                     ( 0         0  )

In particular (4) is equivalent before and after insertion.
This is why these particular tests were chosen.

Conversely take any representation with r′=0, hence r̄′=0.
Split its state space as

    B'=ker b′ ⊕ im c̄′ ≃ B ⊕ E.

Indeed b′ c̄′=1_E. It follows from W′(0,c̄′u)=(u,0)
that W′ has exactly the displayed form for a unique invertible
old W. To recover j, the operator L j′ intertwines R⁺ and D⁺
and fixes the root inclusion and projection. For both operations
the first two inverse iterates of the root inclusion are the
v and u inclusions respectively. The root row after one and two
forward steps gives the v and u projections. Thus L j′ is the
identity on these two summands with no crossing. The remaining
block is precisely an old comparison j satisfying (3).
The displayed triangular matrices show (4) for the recovered
object.

Everything was done on arbitrary vector spaces and is natural
on intertwiners. In particular insertion is an equivalence onto
the part r′=0. The underlying space of its inverse there is
canonically B', since one can use c̄′ for the recovered E and
the identity for ker b′. On adjoining the length-zero part
this space is exactly fV. This proves (2) with a functor on
the second factor whose underlying vector space is fV.

To see the algebra statement, the natural endomorphisms of
the underlying vector space functor on all Λ-modules are Λ
acting on the left, by evaluation on 1 in the regular module.
Those of V↦fV are fΛf by evaluation on f in Λ f. Under (2)
the latter functor is the underlying vector space of the
second factor, so the action gives the asserted isomorphism
σ. Explicitly one may read its values by the inverse formulas
on the regular representation, with projection 1−r, the
splitting by c̄ b and 1−c̄ b on states, and (5). The inverses
in (4) for the recovered matrices are the top-left blocks of
the corresponding triangular inverses. Thus these are finite
expressions in the generators. The operation T is tensor by
the right projective fΛ with left action through σ.

## 5. Why no other finite representation is left over

Under deletion the total dimension drops by dim E. If E=0,
W=d is invertible and the comparison is a similarity between

    ( 0  d )              and              ( d  0 ).
    ( 1  0 )                               ( 0  d )

On a nonzero finite-dimensional B the minimal polynomial
degree on the right is that of d. On the left it is twice
that degree, because the square is diag(d,d), and the even
and odd parts of an annihilating polynomial must vanish
separately by the matrix positions. This is impossible,
including in characteristic two.

Thus deletion strictly decreases dimension whenever the
finite module is nonzero. Iterating (2) gives exactly the
claimed decomposition into cycles. Indeed (5) takes C_n
to C_{n+1}. Each one is a separate vector-space factor after
finitely many iterations of (2), so it is projective and
injective also in the large category. In particular all
higher extensions vanish on this finite category. Finally
T^j Λ cannot be zero for any j since the finite quotients
include C_j.

## 6. A direct application to projective resolutions

Apply the [finite projective tensor realization](2026-12-24-082531-every-finite-projective-tensor-operation-and-its-terminating-resolutions.md)
with different actions, d=3 and multiplicity one. Its input is
now (1), with no further admissibility tests. It gives over
every field a split basic finite-dimensional algebra with
43 simples and radical fourth power zero, admitting a sequence
of finite left modules

    M₀≠0 projective,       Ω M_{j+1}≃M_j,        |M_j|=Θ(j+1).

In particular pd M_j=j. The upper bound follows from the
actual predecessor construction applied to C_j, with the fixed
number of intermediate syzygies estimated by projective covers.
For the lower bound, the minimum dimension at projective
dimension j is already bounded below by a positive constant
times j+1. Indeed in the proof of the realization, §2 (3),
a late nonzero projective term requires a nonzero V_n within
a fixed distance, by the cover estimate there. That V_n
is T^a of a module in a fixed initial strip, a≥j/3−O(1).
The initial strip has dimension O(|M|) on an input M by
the fixed number of covers and reductions. A finite module
surviving a deletions has dimension at least a+1 by §5.
This proves the lower bound.

The finite-pd syzygy radius in that theorem is one, since
sup |T^a V|/|V|=1 for every a by taking arbitrarily long
cycles. With the [extra vertex](2026-12-24-045732-one-vertex-preserving-all-long-left-resolutions-and-killing-the-quotient.md)
the algebra is connected with 44 simples, right little and
big finitistic dimensions zero and zero quotient by projectives
and injectives. These are applications of the realization at
proved/agent status. No module with an infinite homological
vanishing condition is used as an input.
