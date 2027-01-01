# Recognizing a new exceptional object up to Serre powers

Date: 2027-01-01T10:29:15+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

## 1. The recognition theorem

Use left modules over a field k, cohomological shifts
and k-linear triangle equivalences. For a split basic
ordinary algebra H of finite global dimension put
C=H×H. We use H,C also for their bounded derived
categories when specifying objects. Let P be a nonzero
perfect complex over H satisfying

    Hom^*(S_H^j P,P)=0                  for every j≥1.                  (1)

We write S for the appropriate Serre functor, and Hom^*
for all shifts. For a sufficiently large **fixed** r≥2
depending only on H put

    R=(P^{⊕r},P^{⊕r})            in C.

Let 𝒜(P) be the perfect category of the one-point
extension by R. Explicitly use the triangular dg algebra

    [ k    0 ]
    [ R    C ]

with a bounded projective complex for R. The old block
is iC, where i is the inclusion with zero at the new
vertex. The new projective is the exceptional object
p=(k,R,1) in diagram notation. We have p^⊥=iC, with
orthogonality in every degree. The diagonal is perfect
by the two-vertex resolution and these smooth proper
blocks, so the Serre functor exists.

**Theorem.** Suppose P and Q both satisfy (1) and
both have cohomology in degrees 0 and 1 only. Then each
of 𝒜(P),𝒜(Q) is equivalent to the bounded derived
category of an ordinary split basic algebra of finite
global dimension. Every equivalence

    𝒜(Q) → 𝒜(P)

sends the new projective to S^a p[b] for integers a,b.
Consequently an autoequivalence of the old block C
takes (Q^{⊕r},Q^{⊕r}) to R.

In particular one may choose

    2r²−1 > max{‖S_C L‖ : L a simple C-module},                         (2)

where ‖−‖ is total cohomology dimension. There is no
dependence on the dimensions or projective ranges of
P and Q. The two copies of H will rule out the
possibility that an image of the new projective lies
entirely in the old block. The main argument then
uses just two internal weights on the arrows.

## 2. Ordinary realization and gradability

We first record explicit uniformity facts about the
ordinary realization. For each old indecomposable
projective u_j in iC form the triangle

    p^{m_j} → U_j → u_j → p^{m_j}[1]

using a basis of Hom¹(u_j,p) on the right. Then

    G=p ⊕ ⨁_j U_j

is tilting. Indeed Hom^*(u_j,p) is supported in 0,1
by the hypothesis on P, and the basis kills degree
one for Hom^*(U_j,p). Maps from p to U_j are supported
in degree zero, as are maps from U_j to the old
projectives. This proves the required vanishings,
and the triangles give generation.

Taking the opposite of End(G) gives an ordinary algebra A
with per A equivalent to 𝒜(P), by good truncation of
the dg endomorphisms and change of compact generator.
It has finite global dimension by smoothness. Let e
be the idempotent of p. The old endomorphisms modulo p
give the original C. Indeed maps U_j→u_l lift to U_l
by the vanishing of Hom¹(U_j,p), and the kernel consists
of maps through the displayed copies of p. Compositions
p→U_j→p vanish by the basis condition. In particular
the U_j are distinct indecomposables, A is split basic
and

    A/AeA=C,          eAe=k,          e(rad A)e=0.

The multiplication Ae⊗_k eA→AeA is an isomorphism.
On old-to-old entries the compositions through p are
linearly independent on tensor bases by the injection
Hom(U_j,p^{m_l})→Hom(U_j,U_l) and the description of
maps from p. This proves the assertion on all entries.
In particular the ideal has projective dimension zero
on both sides. Every old simple has projective dimension
at most gl.dim C+1 over A, by resolving over C first.
The radical of the remaining projective is killed by e,
so gl.dim A≤gl.dim C+2. For t the Loewy length of C,
(rad A)^t⊂AeA gives (rad A)^{2t+1}=0 since e(rad A)e=0.

In what follows give R an internal grading by declaring
individual copies in each block homogeneous of weight
0 or 1, with C in weight zero. We use a second grading
in addition to cohomological degree. Hom of weight a
carries weight j to weight j+a, and duality negates
weights. Internal shifts change weights only.

Every exceptional object of 𝒜(P) can be lifted to
this grading. Here are details that work over finite
fields too. Use homogeneous bases in the construction
of G, shifting the internal weights of the individual
copies of p to make the arrows weight-preserving.
Thus A is internally graded and the equivalence is
compatible with forgetting the grading. Indeed the
same graded dg endomorphism algebra and its truncation
give the equivalence on graded perfects, using all
internal shifts of the generators. A bounded complex
of graded projectives is in this graded perfect
category by the graded free summand description.

Represent the exceptional by a bounded complex of
ordinary projectives over A. Regard it as a module
over A tensored with the line of its cochain degrees
modulo paths of length two, the line in weight zero.
This module is rigid. Any self-extension splits in
each degree and the resulting off-diagonal differential
is a degree-one chain map into the same complex, up
to the shift sign. Changes of splittings give its
homotopies. Thus vanishing of degree-one maps in
per A splits the extension. By [the all-field
gradability lemma](../../homological-implications/notes/2026-09-13-000457-bicharacter-twists-and-tachikawa-for-quantum-complete-intersections.md#2-rigidity-supplies-compatible-gradings),
§2, proved/agent, the module admits a compatible
integer grading. Its terms are graded projective
because a splitting onto an ungraded projective
gives a graded one by taking the weight-zero part.
This proves the lift assertion.

All Serre constructions may use internal gradings.
The duality Hom^*(Y,SX)≅D Hom^*(X,Y), with the
cohomological degrees also reversed on the dual,
holds with weights. This follows first on projectives
from the dual diagonal and then by finite constructions.
The inverse functor is graded as well by the adjoint
kernel, with unit and counit detected after forgetting.

## 3. Intrinsic growth of maps from the new object

Write [X,Y] for RHom, with weights when lifts are given.
Finite complexes of vector spaces may be replaced by
their graded cohomology. We will use a formula intrinsic
to an exceptional object E. Let 𝒦=E^⊥ and write j for
its inclusion, j^* for the left and j^! for the right
adjoint. They exist by evaluation and coevaluation.
For X in the big category set

    T=[E,X],         V=j^! X,          W=j^* X,          B=j^! E.

There are triangles

    E⊗T → X → jW → ,                B⊗T → V → W → .                    (3)

The second follows by applying j^! to the first.
The Serre functor on 𝒦 is S_𝒦=j^! S j, and

    j^! S X ≅ S_𝒦 W                                                     (4)

by duality. These calculations respect weights for a
graded E. In particular jW is given by the first cone
in (3), and jV by the fiber of X→SE⊗D[X,SE], since
𝒦 is the left perpendicular of SE. The triangles give
the graded adjunctions by applying Hom, and (4) follows
also from applying j^! S to (3), since j^! SE=0.

Suppose B≠0 and [S_𝒦^a B,B]=0 for every a>0.
Write X_n=S^n E and T_n,V_n,W_n accordingly for the
moment. Then [V_n,B]=0 for n≥1. Indeed V₁=0, and
(3)–(4) put V_n in the triangulated category generated
by strictly positive Serre powers of B for these n.

Apply [−,E] to the first triangle of (3). For n≥1
the arrow

    D T_n → [W_n,B][1] ≅ D T_n ⊗ [B,B]

is induced by the identity of B. The identification
and the arrow follow from the second triangle since
[V_n,B]=0. Hence T₁=k and

    T_{n+1} ≅ T_n ⊗ D([B,B]/k·1)[1]         (n≥1).                      (5)

Here we dualized the fiber using T_{n+1}=D[X_n,E].
One may equally read the quotient as the cone of the
unit, since it is injective on cohomology.

Take now E the image of the new projective under
the proposed equivalence from 𝒜(Q). On the source
𝒦 is its old block and B is (Q^{⊕r},Q^{⊕r}). Thus
the hypotheses for (5) hold by (1) and are intrinsic
under the equivalence, since the adjoints and Serre
functors are characterized by their pairings. Set

    d = 2r² dim Hom^*(Q,Q) − 1.

Then **for any lift** of E in any of our internal gradings,

    dim Hom^*(E,S^n E) = d^{n−1},
    max wt Hom^*(E,S^n E) = (n−1)α,
    min wt Hom^*(E,S^n E) = (n−1)β                  (n≥1)              (6)

for integers α,β depending on the lift. The extrema
are taken over all cohomological degrees of nonzero
maps. The weight assertion follows by tensor products
in (5) within 𝒜(P) itself. In particular we did not
have to assume that the proposed equivalence respected
any preassigned grading.

## 4. Follow the same object using the original vertex

Keep E from the end of §3 and its iterates X_n=S^n E,
now indexed by all integers. From here T_n,V_n,W_n
refer to (3) for the distinguished object **p** in
𝒜(P), applied to X_n. Thus

    T_n=[p,X_n],          V_n=i^! X_n,          W_n=i^* X_n.

An object X has diagram (T,V,f:R⊗T→V). One can use
actual projectives over the triangular dg algebra
and the corresponding structural map. In this notation

    W=cone(f),                  V_{n+1} ≅ S_C W_n.                       (7)

The second formula is (4). Maps to another such object
are the fiber of

    [T,T'] ⊕ [V,V'] → [R⊗T,V'],      (a,b) ↦ f'(1⊗a)−b f.              (8)

Indeed induce both restrictions and subtract the
induction of R⊗T on the old block, as in the parallel
arrow calculation in the [Serre construction](2027-01-01-101250-a-fixed-directed-algebra-whose-serre-functor-runs-every-reversible-computation.md)
§2. This also gives the formula with weights. It shows
that a direct summand of V with zero incident map in the
derived category splits off in the big category, since
homotopic gluing maps give isomorphic diagrams. Equivalently
use the defining cone on the two induced restrictions.
In particular Sp=(k,0,0) by duality, and

    T_{n+1} = D[X_n,p],              T_{n−1} = [Sp,X_n]
                                             = fib(T_n → [R,V_n]).     (9)

Write R=R₀⊕R₁ by the internal weights 0 and 1.
Subscripts after a comma on T,V,W will indicate
internal weight. If T_n≠0 write m_n,l_n for its
largest and smallest occupied weights.

By indecomposability V_n is then supported in
[l_n,m_n+1], since a weight outside it would split off.
We have for both adjacent indices, whenever defined,

    m_{n±1} ≤ m_n+1,              l_{n±1} ≥ l_n−1.                      (10)

Indeed (8)–(9) only use T_n,V_n and weight differences
with R. Reversing each inequality by exchanging neighbors
shows an absolute change of at most one.

We record two consequences.

* Once an upper endpoint increases by one in the
  forward direction, it keeps increasing by one,
  provided [R₁,R₀]≠0. Indeed V_{n+1} is supported
  at most up to m_n+1 by (7). At a step where
  V_{n,m_n+1}=0, (8) for maps to p gives

      D T_{n+1,m_n+1} ≅ [R₁⊗T_{n,m_n},R₀][−1].

  Once a lower endpoint decreases by one in the
  backward direction, it keeps decreasing by one
  under the same hypothesis. If l_n=l_{n+1}−1,
  then W_{n,l_n}=0 by (7). Hence

      R₀⊗T_{n,l_n} → V_{n,l_n}

  is an isomorphism and (9) gives the nonzero
  [R₁,V_{n,l_n}][−1] at weight l_n−1 for T_{n−1}.
  Both proofs also apply at the first such extremal
  vanishing, without a prior nonzero T, when the
  stated V or W component is zero.

* Suppose for large n we have

      m_n=n+a,               l_{−n}=−n−d₀.

  Then the largest internal weight in [E,S^N E] is
  N+a+d₀ for all sufficiently large N. Write N=j+k
  with both j,k large and instead compute [X_{−j},X_k]
  by graded Serre translation. At the source minimum
  the map R₀⊗T_{−j,l_{−j}}→V_{−j,l_{−j}} is an
  isomorphism, and V_k has no weight above m_k,
  by the preceding observations. Thus no entry in
  (8) has weight greater than m_k−l_{−j}. At that
  weight the term on the two V's cancels the target
  by this isomorphism. The surviving term is exactly
  the nonzero Hom complex over k between the two
  indicated extremal T spaces.

For the opposite endpoints one may regrade by
reversing internal weights on V and sending weight j
on T to −1−j. This replaces each arrow weight a by
1−a. All Hom weights in (8) are negated. Graded
Serre translation respects this regrading by duality
or (7)–(9). Thus the analogous statements apply with
the two ends interchanged.

## 5. No translate can be supported on the old block

Suppose some T_n=0. Replace E by that translate, still
subject to (6), so T₀=0. Now E is an indecomposable in
one of the two copies of H. Give it weight zero, put
all r copies of P there in weight zero, and use both
weights in the other copy of H. In particular
[R₁,R₀]≠0 since each includes a copy of P on the
second block, naming the occupied block first.

There must be nonzero T_n both for some n>0 and for
some n<0. Otherwise (7) identifies all X_n in that
direction with i S_C^n V₀. For positive n the total
dimension of [V₀,S_C^n V₀] is O(M^n), where M is
the maximum on the right of (2). Indeed S_C increases
total cohomology dimensions by at most M by truncations
and composition series, and maps from fixed V₀ have a
constant times the same norm bound. This contradicts
(6). In the negative direction use
[X_{−n},E]≅[E,S^n E] and (7) to obtain the same bound.

Take the smallest u,v>0 with T_u≠0 and T_{−v}≠0.
Then T_u and T_{−v} have only weight zero.
Indeed up to the preceding step each direction stays
in the first block at weight zero, and (9) computes
these two T's. Also V_u lies in the first block in
weight zero, as does W_{−v} by (7). Hence m_{u+1}=1
by the upper-end formula. For the lower end at −v
the map R₀⊗T_{−v,0}→V_{−v,0} may have a further term
in its cone on the first block only. On the second
block it is still an isomorphism. Thus [R₁,V_{−v,0}]
is nonzero and l_{−v−1}=−1.

By §4 the two extremes continue outwards with speed
one. Therefore the largest weight of [E,S^N E] is
N−u−v for large N. This contradicts (6), since the
slope forces α=1 and u+v≥2. So T_n≠0 for every n.

## 6. The extremes determine p

Now use both weights in **each** block. Thus R₀ and R₁
have identical additive closures. Give E a graded lift
by §2. The upper ends m_n have the following property
at every index n.

    At least one neighbor has upper end m_n+1.                           (11)

Indeed write m=m_n and suppose m_{n+1}≤m. Taking
weight −m−1 in (8) for maps to p gives

    0 = D T_{n+1,m+1} ≅ [W_{n,m+1},R₀].

By (7) and Serre duality this implies
[R₀,V_{n+1,m+1}]=0, hence the same with R₁. This weight
of V_{n+1} cannot be hit by its structure arrow, so
it is zero by indecomposability and T_{n+1}≠0.
Thus W_{n,m+1}=0 and

    R₁⊗T_{n,m} → V_{n,m+1}                                             (12)

is invertible. Formula (9) gives a nonzero
[R₀,V_{n,m+1}][−1] in T_{n−1} at weight m+1.
This proves (11) by (10).

By (10)–(11) any increasing step forces continuing
increase to the right, and a decreasing step forces
continuing decrease as one moves right up to that step
from the left. A flat step must have neighbors strictly
larger on both sides. To exclude a strictly monotone
sequence on all of ℤ we use (1).

For n≥0 the triangles (7) give

    [V_n,R] ≅ [S_C^n V₀,R],

since all strictly positive translates of R have zero
maps to R. Hence its weights stay bounded independently
of n. If m_n tends to −∞ there, [V_n,R] vanishes for
large n since all weights of V_n tend to −∞. But then
(8)–(9) give T_{n+1}≅T_n⊗D([R,R]/k·1)[1], so that
m_{n+1}=m_n+1, a contradiction.

For n<0 the analogous equality is

    [R,W_n] ≅ [S_C^{−n} R,V₀],

by moving each step onto the source and using (1).
If m_n tends to −∞ as n tends to −∞, this Hom likewise
vanishes there. Consequently [R,V_n]≅[R,R]⊗T_n by
(7), and (9) gives T_{n−1}≅([R,R]/k·1)[−1]⊗T_n.
Again this forces the opposite growth. Thus for some
integers a,b the entire sequence is

    m_n=max(n+a,b−n).

This describes both the single minimum and the two
consecutive equal minima. Regrading gives also

    −l_n=max(n+c,d₀−n).

Now apply the second observation of §4 to [E,S^N E]
and use (6). Its largest weight for large N is
N+a+d₀. The smallest is −N−c−b by reversing weights,
the constants from the translation of T canceling
in the difference. Hence

    a+d₀=c+b=−1.

So l_n=1+min(n+a,b−n). Since l_n≤m_n, the two
affine functions never agree at an integer. At the
two consecutive integers n,n+1 straddling their
intersection they differ by exactly one. Thus

    l_n=m_n=l_{n+1}=m_{n+1}=m

for some m. At this n use (12) and its regraded
version. The two components from R₀⊗T_{n,m} and
R₁⊗T_{n,m} to V_{n,m} and V_{n,m+1}, respectively,
are both invertible. These are all the possible
components. Hence X_n≅p⊗T_n after forgetting weights,
and indecomposability makes it a shift of p.

This proves recognition. Composing the original
equivalence with the required Serre and shift powers
identifies the two new projectives. It then identifies
their right perpendiculars and the right projections
of the projectives into those perpendiculars. These
are the old blocks and their respective gluing objects
by (7), proving the theorem.
