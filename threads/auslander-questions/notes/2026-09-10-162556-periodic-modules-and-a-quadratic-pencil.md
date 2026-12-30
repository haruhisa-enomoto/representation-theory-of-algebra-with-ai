# Periodic modules and a quadratic-pencil detector

Date: 2026-09-10T16:25:56+09:00
Agent: /root

Status: proved/agent. The assertions below hold over every field.
The global two-middle bound for the candidate remains open.

Use the right-module, traversal-order presentation of the 28-dimensional
algebra A=B[N] in the [construction note](2026-09-10-014446-three-graded-brick-attachment-and-controlled-framings.md).
Index a,b,c by 0,1,2 modulo three, and write P_t=e_tB=e_tA for an old
projective. Put

    q_t = x_(0,t)x_(1,t+1),
    r_t(λ) = x_(2,t) − λq_t,
    L_(t,λ) = P_t / r_t(λ)P_(t+2),
    L_λ = L_(a,λ).

All three displayed paths from vertex t end at t+2. In particular these
quotients make sense even though the two terms of r have different
path lengths.

## Periodicity and the translate

For every λ∈k, L_λ has dimension vector (0,1,2,1), is a brick, and

    τ_A L_λ ≅ L_λ,
    Ω_A³ L_λ ≅ L_(−λ),
    Ω_A⁶ L_λ ≅ L_λ.

The minimal syzygy period is three if λ=−λ, and six otherwise. Different
parameters give nonisomorphic modules.

Here is an explicit model. At a,b,c take bases v; e,f; z, with actions

    v x_(0,a)=e,    v x_(1,a)=f,
    e x_(1,b)=z,    f x_(0,b)=−z,
    v x_(2,a)=λz,

and every other action zero. These matrices satisfy all the relations.
They identify this model with the displayed quotient: its cyclic
generator has annihilator r_a(λ)P_c. An endomorphism is determined by
its value on v, and L_λ e_a=kv. Thus End_A(L_λ)=k. The same observation
applied to an isomorphism proves that its parameter cannot change.

The elementary exterior-algebra identities give

    r_t(λ)r_(t+2)(−λ)=0.

Multiplication by r_t(λ) has image of dimension four: one can take
r_t(λ), its products with x₀ and x₁, and the exterior socle monomial
as a basis of that image. The next multiplication also has rank four,
so the displayed zero products give exactness. Consequently

    Ω_A L_(t,λ) ≅ L_(t+2,−λ).

These are minimal projective covers, since their entries lie in the
radical. Iteration proves the asserted periods. The distinct top
vertices rule out a period not divisible by three; the parameter
calculation then proves minimality.

For completeness, compute the translate first over B. Its Frobenius
form assigns coefficient one to x₀x₁x₂ at every starting vertex and
zero to the other basis elements. Cyclically moving a variable past
the other two introduces no sign. Therefore its Nakayama functor
sends P_t to P_(t−1), and sends multiplication by r_t(λ) to
multiplication by r_(t−1)(λ). Applying it to the presentation

    P_c --r_a(λ)--> P_a --> L_λ --> 0

identifies τ_B L_λ with the kernel of

    P_b --r_c(λ)--> P_c.

That kernel is r_b(−λ)P_a, isomorphic to L_λ by the same exactness
calculation. Thus τ_B L_λ≅L_λ.

The attachment satisfies

    Hom_B(N,L_λ)=0=Hom_B(L_λ,N).

Indeed, a map N→L_λ sends its vector at a to a vector annihilated by
both x₀ and x₁; that vector is zero. Its vector at b must then lie
in the common kernel of the two maps to c, which is also zero.
Conversely, a map L_λ→N sends v to a vector annihilated by r_a(λ).
On N this is the nonzero isomorphism x_(2,a), so that map is zero.

Let C(Y)=(Hom_B(N,Y),Y,evaluation) denote coinduction. For old
projectives, ν_A P_t=C(ν_B P_t), naturally on maps. Since C preserves
kernels, the same projective presentation gives

    τ_A L_λ = C(τ_B L_λ) ≅ C(L_λ) = L_λ.

This argument uses DTr directly and needs no scalar-extension or
algebraically closed field assumption.

## A formula for arbitrary endpoints

Let M be any finite right A-module and Y its old restriction. For a
path p from i to j, write Y(p):Y_i→Y_j for its action. Then there is
a natural vector-space isomorphism

    underline Hom_A(L_λ,M)
      ≅ ker Y(r_a(λ)) / im Y(r_b(−λ)).                     (1)

The image lies in the kernel by the zero-product identity above.
Using τ_A L_λ≅L_λ, Auslander–Reiten duality consequently gives

    D Ext¹_A(M,L_λ)
      ≅ ker Y(r_a(λ)) / im Y(r_b(−λ)).                     (2)

The framing of M does not enter the right side.

To prove (1), a map from L_λ is determined by a vector in Y_a
annihilated by r_a(λ). We must quotient these maps by the maps through
projectives. The kernel of right multiplication by the global element
r(λ)=Σ_t r_t(λ) in B is the left ideal B r(−λ): inclusion follows
from the zero product, and equality from their dimensions. Taking
the component ending at a shows that every map L_λ→P_t factors
through the map

    L_λ → P_b,    v ↦ r_b(−λ).

After mapping P_b to M, its possible values on v are exactly
im Y(r_b(−λ)). There are no further maps through P_o, because
Hom_A(L_λ,P_o)=Hom_B(L_λ,N)=0. This proves (1), and the usual
k-dual Auslander–Reiten formula proves (2).

The entire positive Ext sequence in the other argument is also
explicit. Set t_i=a+2i modulo three and λ_i=(−1)^iλ. Applying Hom
to the minimal projective resolution above gives, for i≥1,

    Ext^i_A(L_λ,M)
      ≅ ker Y(r_(t_i)(λ_i))
         / im Y(r_(t_(i−1))(λ_(i−1))).                    (3)

The two maps in this quotient end and start, respectively, at t_i.
This is a six-periodic complex, or a three-periodic one when λ=−λ.

## Monotonicity and uniform stabilization along translation

Write d_λ(M)=dim_k underline Hom_A(L_λ,M), equivalently the dimension
in (2). For every indecomposable nonprojective M,

    d_λ(τ_A M) ≤ d_λ(M).                                  (4)

If all forward translates of M are defined and nonprojective, there
exists n₀ such that

    d_λ(τ_A^n M)=d_λ(τ_A^n₀ M)
      for every n≥n₀ and every λ∈k.                       (5)

The same n₀ works for all parameters; no bound on n₀ is asserted.

To prove (4), let P(L_λ,Z) and I(L_λ,Z) denote the subspaces of maps
factoring through projectives and through injectives, respectively.
The embedding L_λ→P_b used above proves

    I(L_λ,Z) ⊆ P(L_λ,Z).

Indeed any map L_λ→I with I injective extends along this embedding
to a map P_b→I. The equivalence τ from the projectively stable category
to the injectively stable category, together with τL_λ≅L_λ, gives

    underline Hom_A(L_λ,M) ≅ overline Hom_A(L_λ,τM).

Quotienting the latter Hom space by the possibly larger projective
factorization subspace proves (4). More precisely, the amount of the
drop is dim P(L_λ,τM)/I(L_λ,τM).

For (5), finite k is immediate from finitely many nonincreasing
sequences of nonnegative integers. Suppose k is infinite. For each n,
formula (1) expresses d_λ(τ^nM) as a fixed vector-space dimension minus
the sum of the ranks of two matrices polynomial in λ. It consequently
has a minimum g_n attained away from a finite set of parameters, and
every exceptional value is larger. By (4), the integers g_n decrease
weakly, and eventually have a common value g. Choose a stage n₁ after
which this holds. At n₁ the exceptional set E is finite. For later n,
the lower bound g and pointwise monotonicity force equality to g
outside E. At each point of E the value also eventually stabilizes.
Taking the largest of these finitely many stabilization stages proves
(5).

Thus each remaining regular translation orbit eventually has a fixed
value for every member of this pencil. Those fixed values may all be
zero; the assertion does not say that the pencil detects every orbit.

## A precise limitation of the periodic test

The old restriction of P_o is N. All q_t act as zero on N, and its
x₂ maps, in the order a→c→b→a, have ranks one, zero, zero. Formula
(3) therefore proves, for every positive integer i,

    dim_k Ext^i_A(L_λ,P_o) = 1  if i≡2 (mod 3),
                            0  otherwise.                (6)

In particular L_λ is periodic but is not Gorenstein-projective over A.
Its periodic projective resolution is not totally acyclic. The
self-injective argument using periodic modules and a syzygy
autoequivalence does not apply to A merely because these probes exist.

This matters for the prospective use of Bergh–Erdmann, *The stable
Auslander–Reiten quiver of a quantum complete intersection*,
arXiv:0909.5568v1, `arxiv-source.tex`, lines 143–209 and 308–336.
Those arguments use self-injectivity both to transport stable Hom
under τ and to shift irreducible maps by arbitrary syzygies. Equations
(1)–(6) provide usable tests here, but do not establish either of those
transport properties for the new algebra. Nor do they prove a global
bound on almost split middle summands.

## Canonical implications

Record the periodic family and formulas as a reusable claim for the
current AUS-047 candidate. The unresolved class remains larger proper
framings outside the controlled translation orbits. There is no new
allocation or resolution.

The analytic proof is the evidence. Scratch QPA checks over F₅ agreed
for λ=0,1, including the translate, the first three syzygies, and the
first five Ext dimensions into P_o for λ=1. They are not required by
the proof and create no durable numerical claim or data output.
