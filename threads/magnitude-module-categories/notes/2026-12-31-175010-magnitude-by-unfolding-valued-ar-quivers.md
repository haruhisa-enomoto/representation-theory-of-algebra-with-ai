# Magnitude over arbitrary fields by unfolding the valued AR quiver

Date: 2026-12-31T17:50:10+09:00
Agent: Codex /root/magnitude (constructing agent)
Status: proved/agent, without independent audit or owner check

## Statement

Claim 24 holds, including its equality criterion, with no separability
assumption. In fact let R be a commutative Artinian ring and A a
representation-finite Artin R-algebra. Use finitely generated right
modules. On one representative of each indecomposable put

    H(X,Y) = length_R Hom_A(X,Y),
    d_X = length_R (End_A(X) / rad End_A(X)),
    χ = 1ᵀ H⁻¹ 1.

Then

    χ ≥ Σ_{S simple} 1/d_S,

with equality if and only if every almost split sequence has at most two
nonprojective indecomposable middle summands, counted with multiplicity.
The empty case is immediate. Taking R equal to the ground field gives
exactly the magnitude in [the conjecture](2026-09-04-113000-magnitude-over-arbitrary-fields.md).

The key step realizes an ordinary AR quiver with L/d_X vertices above X,
where L is any common multiple of the d_X. This is a construction on
valued translation quivers. It requires no scalar extension or functor
between the two module categories.

## The counts to be preserved

Write m(X,Y) for the multiplicity of X in the sink of Y and m'(X,Y) for
the multiplicity of Y in the source of X. Include the projective and
injective boundaries. The two dimensions of the irreducible bimodule give

    d_X m(X,Y) = length_R Irr(X,Y) = d_Y m'(X,Y).

Indeed each simple factor as a vector space over the residue division
ring has R-length d_X or d_Y on the corresponding side. Also d_{τY}=d_Y
for nonprojective Y by stable–costable equivalence, since the ideals
factoring through the respective boundary objects are proper in the
local endomorphism rings. The projective cover of S has d_{P_S}=d_S.

Let θY = Σ_X m(X,Y)X, put τY=0 on projectives, and write Φ=1−θ+τ on the
free group on indecomposables. Applying Hom from each indecomposable to
the almost split sequences and radical inclusions of projectives yields
HΦ=diag(d_X), since the cokernel on the right is the simple functor at Y.
Thus H is invertible over the rationals and

    χ = Σ_Y (1 + [Y nonprojective] − Σ_X m(X,Y))/d_Y.            (1)

This is the length version of Claim 21. It does not use a no-loop theorem.

## Constructing the ordinary quiver

Set n_X=L/d_X. Replace X by vertices (X,i) indexed by i modulo n_X,
with the same projective and injective marks, and lift translation by
τ(Y,j)=(τY,j). For each ordered pair X,Y let g=gcd(n_X,n_Y).
The identity n_Y m(X,Y)=n_X m'(X,Y) shows that

    b = m(X,Y)/(n_X/g) = m'(X,Y)/(n_Y/g)

is a nonnegative integer. Place b arrows from (X,i) to (Y,j) if
i≡j modulo g, and none otherwise. Each lift of Y receives m(X,Y) arrows
from the fiber over X. Each lift of X sends m'(X,Y) arrows into the fiber
over Y.

For nonprojective Y the relation m(X,Y)=m'(τY,X), together with
n_{τY}=n_Y, identifies the arrow counts for (X,i)→(Y,j) and
(τY,j)→(X,i), including their congruence condition. Hence we have a finite
translation quiver with equal valuations on each arrow and the required
nonempty sinks at nonprojectives. Denote its operators by tildes.

## Realizing the quiver over an algebraically closed field

Choose an algebraically closed field K. Use the split mesh category on
the new quiver, with K at every vertex, arrow spaces with the displayed
arrow bases and the standard perfect pairings of translated arrow spaces.
The translation isomorphisms of vertex fields are identities. This gives
a τ-species, so its complete additive mesh category is a τ-category with
the prescribed quiver, by Iyama's Example 1.3.2(3) cited below.

Artinianness needs proof. On the positive monoid let

    θ₀=1,   θ₁=θ,   θᵣ(v)=(θ θᵣ₋₁(v)−τ θᵣ₋₂(v))₊    (r≥2),

where the positive part is coordinatewise. Define a homomorphism by

    J(X) = d_X Σ_i (X,i).

Then θ̃ J=J θ, because at (X,i) the coefficient in θ̃ J(Y) is
d_Y m'(X,Y)=d_X m(X,Y). Similarly τ̃ J=J τ. Moreover taking positive
parts commutes with J. Consequently θ̃ᵣ J=J θᵣ for every r.

The maps θ̃ᵣ are **additive on the positive monoid** by the τ-category
radical-layer theorem, Iyama §1.3.3. This matters because the recursion
itself contains a positive part. The original module category is artinian,
so some θᵣ vanishes by Proposition 4.2. For this r,

    0 = θ̃ᵣ J(X) = d_X Σ_i θ̃ᵣ(X,i).

Every summand is nonnegative, hence θ̃ᵣ vanishes on every vertex.
Proposition 4.2 now gives artinianness of the split mesh category.
Its additive generator has finite-dimensional endomorphism algebra over
K, since that algebra is Artinian with semisimple quotient a finite
product of copies of K.

The function (X,i)↦length_A X is positive and additive on both sides.
The incoming and outgoing counts just proved lift the corresponding
length equations downstairs, including defect one at every projective
and injective, from the simple tops and socles. Thus Iyama's Theorem
3.3, (5)⇒(6),(3), applies to this very category, identified with the
projectives of its additive generator's endomorphism algebra using the
appropriate side. It is abelian and equivalent to a finite module
category. In particular, its marked projectives have direct sum P a
projective generator. Evaluation at P realizes it over K as the right
modules of B=End(P) with ordinary composition. This is a basic
finite-dimensional representation-finite K-algebra, with AR quiver as
constructed. Using the split mesh explicitly secures the ground field.

## Conclusion

Each lift of Y has exactly the original numbers of incoming arrows,
both in total and from nonprojectives. Formula (1) therefore gives

    χ(mod B) = Lχ,       rank B = Σ_{P projective} n_P = L Σ_{S simple} 1/d_S.

The maximum number of nonprojective middle summands is unchanged.
[Claim 1 and the one-sided biseriality criterion](../SIMPLIFIED-PROOF.md)
(§§1 and 12) give the inequality and exactly this equality criterion
for B. Division by L proves the assertion.

## Inputs

- O. Iyama, *The relationship between homological properties and
  representation theoretic realization of artin algebras*,
  [arXiv:math/0307392v1](https://arxiv.org/abs/math/0307392v1),
  `references/items/arxiv/math0307392v1/source/TAU4new.tex` lines
  403–419 (additivity, mesh categories and the monoid property),
  677–696 (Theorem 3.3), 817–840 (valuations and Proposition 4.2).
  Compare the application to constant-height lifts in
  [the Artin equidistribution proof](../../op-invariance/notes/2026-12-15-222135-quotient-submodule-equidistribution-artin-algebras.md),
  §§2–3. Here the fibers have unequal cardinalities.
- The algebraically closed field theorem retains its recorded evidence
  status. The criterion used in its proof is the one-sided right-module
  version with multiplicities, as specified in the source discussion
  [under SW](../SIMPLIFIED-PROOF.md).

## Canonical implications

Replace the open status of Claim 24 by proved/agent and include the
R-length statement. Claim 21 retains its independent Euler formula.
The argument uses the existing algebraically closed theorem and does
not give a cover-free proof of that theorem.
