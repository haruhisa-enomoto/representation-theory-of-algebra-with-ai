# Gluing local lattices and a total distance bound on the generic line

Date: 2026-12-22T17:45:19+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Let k be algebraically closed. Keep t,f and the classified
negative labels in the [generic case](2026-12-22-173644-rationality-and-the-finite-list-of-bundles-for-large-negative-labels.md),
with C=ℙ¹, K=k(z)=End_A G. We describe the full additive
category on the large negative labels in terms of finitely
many local choices. Recall the [divisor calculation](2026-12-22-174105-the-generic-line-and-the-torsion-objects-over-its-points.md).
All semibricks in f have size at most n, by the
[tilted simple argument](2026-12-22-172329-semibricks-on-the-free-side-and-countable-simples-at-a-maximal-class.md#the-free-side).

At a point p let O=𝒪_{C,p}, a discrete valuation ring with
uniformizer π. Form 𝓛ₚ from the stalks of the finitely many
lattices 𝒱ᵢ by allowing all powers of π. This is precisely
the list of local lattices of sufficiently large negative
labels in G, allowing translation by K×. There are finitely
many classes modulo powers of π. Call p exceptional if there
is more than one. Only finitely many p are exceptional.

## Local quotients and independent choices

For L⊆M in 𝓛ₚ, the quotient M/L belongs to t. Indeed,
take the corresponding two bundles with a rational scalar
on the first one realizing the given inclusion at p. Allow
the target bundle a twist by a sufficiently large effective
divisor away from p to get an inclusion everywhere. After
a common high twist, taking global sections is exact on
this sequence, with negative endpoints for the inclusion.
The quotient of sections is in t, so its summand at p is
in t.

Conversely, starting with L⊆M as above, every intermediate
A-submodule of M/L belonging to t gives an intermediate
lattice in 𝓛ₚ. To see the more general gluing assertion,
start with any one bundle 𝒱 from the list. Make prescribed
local changes at finitely many points. Up to scalar powers
take each new lattice Mₚ between π^{aₚ}𝒱ₚ and 𝒱ₚ with
aₚ≥0. In the quotient by the lower lattice the desired
submodule belongs to t by the preceding paragraph.
More generally one may use any submodule belonging to t.
Take the direct sum, and lift it to the sections of
𝒱(m) for m large. The kernel of restriction is a large
negative, so its extension by this t-module is negative.
The resulting lattice has the prescribed stalks, by full
sections and generation as in the divisor calculation.
This proves the gluing assertion. For the general interval
L⊆M the same argument applies using a bundle for M and
taking the preimage of the submodule modulo a sufficiently
deep scalar multiple of M. The extra lower term is in t.

Consequently the global classes up to scalar and twist
are **exactly the product** of the local classes. Indeed
local homotheties at all points differ from one global
homothety by an integral divisor. On C its degree accounts
for the twist. For two representatives the maps on large
negative labels are the rational functions satisfying
the local inclusion inequalities, with composition by
multiplication.

## A distance bound

Define

    dₚ(L,M) = min{j∈ℤ : πʲ L⊆M} + min{j∈ℤ : πʲ M⊆L},
    wₚ = max_{L,M∈𝓛ₚ} dₚ(L,M).

This is independent of the representatives modulo powers
of π. It is the spread of the elementary divisors over O.
In particular wₚ=0 away from the exceptional points. Then

    Σₚ wₚ ≤ 3.                                                (1)

To prove this suppose there are finitely many points with
chosen 1≤sₚ≤wₚ summing to four. At each choose L,M
realizing the maximum, scaled to have M⊆L with M not
contained in πL. By gluing we may take all L as the
stalks of one bundle 𝒱 up to those scalars. Set s=sₚ,
Rₚ=O/(πˢ) and

    Sₚ=(M+πˢ L)/πˢ L ⊆ L/πˢ L.

This is in t by the local quotient calculation applied
to M with a sufficiently deep scalar multiple of L, then
passing to the image. In elementary divisor coordinates Sₚ
contains a whole free coordinate over Rₚ and is zero on
another, since one exponent is zero and another is ≥s.
We use these coordinates as O-module coordinates only.

Take a k-space V and, at the chosen points, a free direct
summand Hₚ of Rₚ⊗V. In the sections of 𝒱(m)⊗V for one
fixed large m, take the inverse image X_H of

    ⊕ₚ (Sₚ⊗_{Rₚ} Hₚ)

under restriction to the chosen divisor, trivializing the
twist locally. This is an A-module in f as a submodule
of a sum of negatives. The indicated direct sum belongs
to t because each Hₚ is free. We claim that maps X_H→X_H′
are precisely the k-linear maps g:V→V′ for which the
Rₚ-extensions carry Hₚ into Hₚ′.

In fact the kernel of restriction before taking the inverse
image is a sum of copies of one sufficiently large negative.
Hence every map into a sum of copies of G is a matrix of
rational multipliers on this kernel. It is the same matrix
on the whole inverse image by Hom(t,G)=0. The generated
lattices of the inverse images are the indicated modifications
of 𝒱(m)⊗V. Indeed the lower bundle is generated by sections,
and the prescribed module of restrictions is attained.
At unchosen points the matrix can have no poles. At a
chosen p use the coordinate on which Sₚ is zero. In source
and target the corresponding component is just πˢ times
the original lattice on that coordinate, so again the matrix
cannot have a pole. Thus it is a constant matrix. The free
coordinate in Sₚ now shows that it must preserve the Hₚ.
Conversely such a matrix preserves all the conditions.

The algebra R=∏ₚ Rₚ has dimension four and has a generator
a with 1,a,a²,a³ independent. Take distinct scalar residues
and add a local parameter in each factor. In V=k² take
the lines over the factors generated by

    (1,b_λ),             b_λ=a+λa³.

For general λ the elements 1,b_λ,b_λ² are independent.
The endomorphisms preserving the lines are scalar. For
general λ,μ the four elements 1,b_λ,b_μ,b_λ b_μ are
independent, since at λ=0 the coefficient of μ in the
determinant is nonzero. Thus all maps between different
systems vanish in both directions on this open set of pairs,
by writing the two by two matrix condition. Choose infinitely
many parameters with all distinct pairs in the open set.
One may discard first the finitely many parameters at which
the determinant as a polynomial in the other variable vanishes
identically, then avoid finitely many exceptions at each
step. The X_H give an infinite semibrick in f. This proves
(1).

## The case of distance one

If wₚ=1, for any L∈𝓛ₚ the interval from πL to L is a chain.
Indeed two incomparable members have both exponents in the
distance formula positive. Each homothety class occurs once
in this interval, identifying the two endpoints. Conversely
if some distance is ≥2 there is a nonchain interval of this
form. Normalize M⊆L as in the proof above and put H=M+πL,
which belongs to 𝓛ₚ by the local quotient argument. Then
πL and M+πH are incomparable between πH and H. Use the
coordinate of exponent zero and another of exponent at least
two to see both strict failures of inclusion.
