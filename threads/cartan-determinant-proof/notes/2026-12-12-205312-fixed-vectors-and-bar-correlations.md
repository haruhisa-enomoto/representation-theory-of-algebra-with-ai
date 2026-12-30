# A fixed vector two degrees away in the bar complex

Date: 2026-12-12T20:53:12+09:00
Agent: Codex
Status: proved/agent. No independent audit or owner check.

Continue with the notation and tensor product metrics of
[the local contraction](2026-12-12-201556-local-contractions-and-cyclic-rotation.md).
Work over ℂ, complexifying the data in the real case. Thus Vₛ is the
s-fold tensor power of the radical J over the vertex algebra, m is
multiplication on J and d is the open bar differential starting with +m.

## A finite necessary inequality

Let A be split basic of finite global dimension. Take any prefix
contraction h constructed in the linked note. In particular h acts on
r letters, has output length r+1 and satisfies h²=0 under extension
to the right. Put

    z = h (1⊗h) : V_{r+1} → V_{r+3},

where each map acts on the leftmost letters and leaves any remaining
letters alone. For N≥1 set

    z[N] = (1/N) ∑_{j=0}^{N−1} 1^{⊗j} ⊗ z ⊗ 1^{⊗(N−1−j)}.

Suppose the smallest eigenvalue of the bar Laplacian Δₙ is o(n)
along some sequence n→∞. Then for every N,

    ||m||² ||z[N]|| ≥ √2.                                      (1)

In particular a split real algebra satisfying the strict opposite
inequality for a single choice of h, metrics and N has Cartan
determinant one, by the [real sign test](2026-12-12-193748-the-cartan-sign-from-the-two-ends-of-the-bar-resolution.md).
The local operator z changes length by two. In fact a counterexample
would imply a nonzero vector fixed by signed translation in degree
−2 in the Hilbert space constructed below, although the fixed space
in every odd degree vanishes.

## Local operators

A local operator of degree k is a vertex-bimodule map Vₐ→V_{a+k} for
some a, extended by identity on any extra letters on the right. Identify
maps agreeing after such extension. Allow finite sums over degrees.
Composition after extension defines a graded algebra L with adjoints.
Let σ be extension by one identity on the **left**, and V the signed
translation, V f=(−1)^k σ f on homogeneous f. Both are unital
endomorphisms respecting adjoints.

Define a graded derivation ∂ of degree −1 by

    ∂ f = d f − (−1)^k f d.

This is local, since merges past the outputs of f cancel the corresponding
terms before f. More explicitly in length a+1 use
d_{a+k+1}(f⊗1)−(−1)^k f d_{a+1}. The formula is compatible with all
extensions and ∂²=0 since d²=0. Set

    D f = ∂ f + m V f,

where m acts on the first pair. We will use

    ∂ m = m²,              m V m = −m² V,
    ∂ V − V ∂ = m V(1−V),          D(1−V)=(1−V)∂.                 (2)

In operator identities like m V m the factors m denote left multiplication
on L. The first two follow from associativity, using m(1⊗m)=m(m⊗1).
For the third, expand d=m−1⊗d and use (σ f)m=m(σ² f). The last
identity follows from the third. They also give D²=0. Left multiplication
by h contracts both ∂ and D. For ∂ this is ∂ h=1, and for D the extra
terms cancel by h m=m(σ h), which is left linearity on the first letter.

## The stationary Hilbert space

Take the state φ obtained from low-energy vectors in the linked note,
using zero for its value on every nonzero degree. It is positive on L
since the degree-zero part of f* f is the sum of fₖ* fₖ over the degrees.
It is invariant under V. The state identity (5) of that note is

    φ(D f)=0                                                     (3)

for every f. In addition

    φ(Δₙ)=φ(m m*)≤||m||²     for every n≥1.                       (4)

Indeed the Laplacian on n letters is a sum of n single-letter terms
m m* and n−1 translates of a fixed two-letter term, as computed in the
sign test. For the limiting state the expectations of a single-letter
term and a two-letter term sum to zero by the sublinear energy assumption.

Use the Hilbert completion of L modulo the null vectors for
⟨f,g⟩=φ(f* g), and let Ω be the vector of 1. Different degrees are
orthogonal. Left multiplication by a homogeneous finite operator
has norm bounded by its original operator norm, by applying the bound
to each homogeneous component after extension. Denote this action by
the same letter. The signed translation is an isometry on the Hilbert
space, still denoted V, with VΩ=Ω. Let E be the orthogonal projection
onto its fixed subspace.

There is no fixed vector in odd degree. For any local f of odd degree,

    || ∑_{j=0}^{N−1} (−1)^j σʲ f || = O(√N)

in the local operator norm on sufficiently long words. In the sum of
the products of this operator and its adjoint in the two orders,
disjoint terms cancel whenever both indices and their partners lie
in the summation range. Indeed commuting the two disjoint operations
shifts the position of the later one by the odd length change.
Overlapping pairs and unpaired indices within a bounded distance of
the endpoints give only O(N) terms. Positivity of both products proves
the estimate. Thus the averages of Vʲ fΩ tend to zero for odd f, as
required by density. We use the elementary mean ergodic formula that
averages of an isometry tend strongly to E. It follows by telescoping
on the range of 1−V, whose orthogonal complement is the fixed subspace.
The same holds for the Abel averages (1−s)(1−sV)⁻¹ as s↑1.

## The closed differentials

On local vectors define Q fΩ=(∂ f)Ω. This is well-defined and
closable. Indeed for homogeneous g,

    φ(g* ∂ f) = (−1)^{deg g} (−φ(m V(g* f)) − φ((∂ g*) f)).

The right side is bounded in absolute value by a constant depending
on g times ||fΩ||, by bounded left multiplication and isometry of V.
This proves the claim by testing against the dense set of local vectors.
Use Q for the closure and D=Q+m V on the same domain. Both are
square-zero on this domain, by approximation in the graph norm and
closedness. The relations in (2), with Q in place of ∂ as a differential
on vectors, extend from the core. For instance [Q,V]=m V(1−V)
is bounded, so V preserves the domain. Similarly Qm+mQ=m² and
Qh+hQ=Dh+hD=1 hold there. Equation (3) gives Ω perpendicular to
the range of D.

For 0<s<1 write Rₛ=(1−sV)⁻¹. On the domain,

    Q Rₛ = Rₛ Q + s Rₛ m V(1−V) Rₛ.                             (5)

The series for Rₛ converges in graph norm on each domain vector,
since the commutator with Vʲ grows at most linearly in j.

## A nonzero vector of degree −2

The partial sums ∑_{i=0}^{n−1} Vⁱ mΩ are bounded by ||m||, since
they are d_{n+1}Ω and d_{n+1}*d_{n+1}≤Δ_{n+1}. Hence

    (1−V)ξ=mΩ,                Eξ=0

has a solution in degree −1. For example the vectors ξₛ=Rₛ mΩ
are bounded by the same estimate via summation by parts. A weak
limit along s↑1 gives a solution, and after subtracting the fixed
part the Abel formula gives ξₛ→ξ in norm. The partial sums are then
ξ−Vⁿξ. Averaging their squared norms gives 2||ξ||², so

    ||ξ||≤||m||/√2.                                             (6)

Define χ=Qξ. To verify the domain assertion and identify χ, use (5),
QmΩ=m²Ω and m V mΩ=−m²Ω. Since
(1−V)ξₛ=mΩ−(1−s)Vξₛ, this gives

    Qξₛ=(1−s)Rₛ (m²Ω−s m V²ξₛ).

The right side converges to E(m²Ω−m V²ξ). Closedness proves the
assertion. Thus χ is fixed by V, of degree −2. Also m V²ξ=m ξ by
(1−V)ξ=mΩ and m V mΩ=−m²Ω. Consequently

    χ=−E m V ξ,               ||χ||≤||m||²/√2.                 (7)

To see the nonvanishing, apply D(1−V)=(1−V)Q to hξ and use Qhξ=ξ−hχ.
This gives

    D(Ω−(1−V)hξ)=(1−V)hχ.

The right hand side is D-closed. Subtract h(1−V)hχ from the vector
in parentheses. The result is D-closed and therefore D-exact, by the
contraction. Pairing with Ω yields

    1 = ⟨Ω,h(1−V)hχ⟩ = ⟨Ω,z χ⟩,                                 (8)

where h²=0 and Vhχ=−(σ h)χ. This proves χ≠0. Both Ω and χ are
fixed, so the last pairing is unchanged by replacing z by z[N].
Together with (7) this proves (1).

The same argument gives nondecaying correlations. For instance the
averages of ⟨z*Ω,Vʲ z*Ω⟩ tend to ||E z*Ω||², at least 2/||m||⁴ by
(7)–(8). Here m≠0 follows already from (8).

## Scope

The state identity does not permit shifting just one factor of a product.
In particular (3) for f and σ f of degree one does not imply
φ(m σ f)=φ(m σ² f). The argument above uses simultaneous translation
of the whole operator. No vanishing of the degree −2 fixed space is
proved in general.

## Canonical implications

The finite inequality (1) adds a necessary test for a split real
counterexample and a restriction on sublinear bar energy also over ℂ.
