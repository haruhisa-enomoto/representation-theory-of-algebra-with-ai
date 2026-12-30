# A reflection of the doubled Kronecker quiver gives the missing predecessor

Date: 2026-12-25T00:13:33+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

In characteristic zero the construction starts with the deformed
preprojective relations on two vertices and one variable parameter.
The reflection replaces a split quotient by its kernel. It advances
the parameter by one. At zero there is a representation on one
vertex, and the entire category on that vertex disappears on
inverting the parameter. We give a weighted version too.

The result over every field with an element of infinite multiplicative
order is a finite-dimensional ordinary algebra with an injective simple
of dimension one and infinite grade. Its construction uses the
[ordinary criterion](2026-12-25-001249-ordinary-localizations-and-morita-equivalence-suffice-for-arc.md), in particular the
finite lifting theorem and the two-arm construction in 140. We need
neither a prior counterexample nor a calculation of self-extensions,
mixed extensions or variations of the reflection formulas. The eight
vertices below count only the initial finite directed algebra.

Use the elementary reflection by complementary summands, as in the
[earlier double Kronecker calculation](2026-12-08-033648-a-rectangular-morita-shift-of-growing-absolute-simples.md)
(proved/agent, see its first three paragraphs). With constant parameters
there the equivalence was biinfinite. Varying the parameter and
reflecting **between two open sets** allows a different starting point.

## 1. The input

Take s=1 in characteristic zero. More generally take s∈k* with

    1+s²+⋯+s^{2(n−1)} ≠ 0            for n≥1.                         (1)

An element of infinite multiplicative order works. Set u=1+s t.
Use a central variable t, two spaces P,Q and arrows a_i:P→Q and
b_i:Q→P for i=1,2. Write w₁=s, w₂=s⁻¹. Impose

    b₁a₁+b₂a₂=t·1_P,              w₁a₁b₁+w₂a₂b₂=u·1_Q.               (2)

This defines the ordinary k-algebra R. Centrality means the arrows
intertwine the two t operators. They need not be semisimple.

The two open conditions on R-modules are invertibility of u and
invertibility of t, respectively. They give central localizations,
hence flat epimorphisms. The seed has P=k, Q=0 and t=0. Indeed
**every** module with Q=0 has t=0 by (2), and localization at t
annihilates every such module.

## 2. The equivalence in ordinary linear algebra

On the first open set write

    A=(w₁ a₁,w₂ a₂):P²→Q,          B=(b₁,b₂)ᵗ:Q→P².

Since AB=u, write K=ker A, i:K→P² for inclusion and
p:P²→K for the retraction with ip=1−Bu⁻¹A. All maps commute
with t. Take

    P′=K,        Q′=P,            t′=s u.

If I_j,π_j are inclusions and projections of the two copies of P,
use j=3−i₀ to reverse indices and put

    a′_{i₀}=π_j i,                b′_{i₀}=s u p I_j.

The first sum in (2) is s u on K. For the second use w_j w_{3−j}=1.
It gives on P

    s u (s+s⁻¹) − s ∑_j b_j a_j
      = s u (s+s⁻¹) − s t = 1+s t′.

Thus the new module lies on the second open set.

Conversely given a primed module there, recover P=Q′ and
u=t′/s, t=(u−1)/s on the primed spaces. The two reversed lists
of arrows a′ and b′/t′ give i and p with pi=1. Set Q=ker p in
P², take B its inclusion, and take A=u(1−ip) with codomain Q.
The second equation of (2) holds by AB=u and the first follows
by reading the preceding calculation backwards using the primed
second equation. These operations undo one another, using B to
identify the original Q with the complementary summand, and i
for the original P′ in the reverse composite. The identifications
are natural for every intertwiner and work on arbitrary spaces.
Thus this is a k-linear Morita equivalence.

Starting at the seed the dimensions become (n+1,n) since the next
pair is (2 dim P−dim Q, dim P). The scalar parameter satisfies

    t₀=0,        t_{n+1}=s+s² t_n,
    u_n = 1+s²+⋯+s^{2n}.

Condition (1) says exactly that this sequence continues forever.
In characteristic zero with s=1 the parameters are 0,1,2,… .
Over an algebraic extension of a finite field this choice of
construction always stops. If s²=1 take n equal to the characteristic
in (1), otherwise take the order of s².

## 3. Checking the presentation

Regard t as one loop at each vertex. Move t to the right past
arrows and eliminate b₁a₁ and a₂b₂ by (2). Take degree-lex order
with t ahead of the arrows and b₁>b₂, a₂>a₁. All reductions decrease
it. The two quadratic leading arrow words have no overlaps. The
only ambiguities move t past one of them, and are resolved by
centrality of the coefficients. Disjoint reductions commute,
so induction gives unique normal forms. The longest strings whose
adjacent pairs are forbidden have length three, namely t followed
by a forbidden arrow pair. The [ordinary criterion](2026-12-25-001249-ordinary-localizations-and-morita-equivalence-suffice-for-arc.md)
therefore applies with four layers, on eight vertices.

## 4. Why cutting a list of regular simples would fail

For comparison take the ordinary Kronecker quiver with point
module C_x=(1,x) on k,k. Suppose we tried to use C₁,C_q,C_{q²},…
for q of infinite order directly in the criterion of 140. Let
𝒟 be any common right orthogonal of perfect tests containing C₁.
For each individual test U the cochain complex from U to C_x is
a finite complex with polynomial entries. Exactness at 1 forces
exactness over k(x), by the ranks of the differentials. Consequently
the generic representation C_x over k(x), viewed over k, belongs
to 𝒟 even for infinitely many tests.

Any second localization whose local objects include all C_{qⁿ},
n>0, and are specified by perfect tests contains this same generic
object, by the identical argument starting at q. Extension to that
localization cannot kill 𝒟. In fact the same obstruction applies
to any two fibres of a family of finite representations on vector
bundles over an integral base, using the generic fibre and the
ranks of finite complexes locally. This concerns the input of 140.
It does not exclude modified constructions using a different ambient
diagram. In (2) the changing dimension and the relation on the
one-vertex support give precisely the separation that was missing.
