# A character formula in every characteristic

Date: 2026-12-27T15:55:41+09:00
Agent: Codex /root, using the powered closing lemma of /root/hom and the partial traces of /root/winding.
Status: proved/agent. The new argument here has no independent audit or owner check.

For resolving PIC the [intrinsic argument](2026-12-27-122644-exact-category-counting-from-the-character-formula.md)
works in all characteristics once we have the following trace
comparison. One can use the same spaces of ordinary module characters
throughout. In positive characteristic, changing the identification
of the residue field by a power of Frobenius replaces the rotation
by its inverse. This avoids specialization to a finite field. There
is also no need to compute the transfers on the radical.

## Statement

Let A be a split finite-dimensional algebra over a field k, and M
a finite A-bimodule projective separately on the two sides. Write
products over A. Let ε:M→A be a bimodule map whose contractions

    a=ε M,          b=M ε        from M² to M

are invertible modulo maps through projective bimodules. Write V
for the integer action of M⊗_A− on composition classes and U for its
action on projective classes. We prove tr V=tr U.

Use the spaces C(X) of the [ordinary character proof](2026-12-27-122412-trace-symmetry-by-ordinary-module-characters.md#characters-with-coefficients).
For a finite bimodule X these are spanned by

    x ↦ tr_L(v ↦ u(x⊗v)),        u:XL→L left A-linear

for finite left A-modules L. Write ρ_j for cyclic rotation of the
arguments on C(Mʲ), moving the first factor to the end. In
characteristic zero set n=1 and t₁=tr. In characteristic p>0
set n=pʳ and use the lifted power trace tₙ defined below. Then

    tₙ(V) = dim C(M) + dim C(Mⁿ) − tₙ(ρ_{n+1}).               (1)

On the left we take the matrix in k, so the value is tr(Vⁿ) in
the coefficient ring by choosing the integral matrix as a lift.
The corresponding formula for U replaces the rotation by its inverse.
For n=1 this is exactly the swap formula of the character proof.

## The only extra coefficient calculation

In positive characteristic use a commutative ring O of characteristic
p^{r+1} with reduction π:O→k inducing O/pO≅k. Set

    tₙ^π(B)=tr(B̂ⁿ) in O

for an arbitrary lift of the matrix of B. No multiplication table or
module action has to lift. For existence one can start with the
polynomial ring over ℤ/p^{r+1} on a transcendence basis and invert
all elements nonzero modulo p, obtaining the rational function field
on reduction. Adjoin the remaining algebraic elements in a well-order,
using monic lifts of their successive minimal polynomials and taking
unions at limit stages. The monic extensions are free and preserve
the coefficient ring. The initial localization also preserves its
characteristic since no element nonzero modulo p kills pʳ.

We use [cyclic replacement and projective closing](2026-12-27-113845-powered-traces-by-cyclic-repetition.md#cyclic-replacement-of-matrices)
through the stable invariance of the powered difference. Those
matrix arguments work verbatim for O above. The replacement uses
only that two lifts differ by a multiple of p, that p^{r+1}=0
and that cyclic orbits of length d divide n. The closing calculation
uses only this rule and the dual basis identity. For the shorter
repetitions of length pˢ use O/p^{s+1}O. Thus tₙ is well defined,
is additive on invariant subspaces and quotients, is unchanged by
transpose, and satisfies tₙ(BC)=tₙ(CB) for rectangular factors.
The finite field in the previous proof was needed to compare the
last rotation with its inverse using a *fixed* reduction. We do this
differently below.

## Restricting the powered comparison to characters

Write H(X) for the space of all linear forms on X with
φ(ax)=φ(xa). Thus C(X)⊆H(X). For f:XM→MY use the right-projective
coordinate transfer T(f):H(Y)→H(X) from the
[character calculation](2026-12-27-122412-trace-symmetry-by-ordinary-module-characters.md#two-operations).
In coordinates m=Σ m_i g_i(m), if f(x⊗m_i)=Σ y′⊗y″ it sends φ to

    x ↦ Σ_i Σ φ(g_i(y′) y″).

Also use Rₙ(f):H(YMⁿ)→H(XMⁿ), precomposition by applying f to
the initial XM and rotating the output M to the end. These are the
duals of the operators in the powered calculation over the opposite
algebra, reversing tensor order. Both preserve character spaces.
For T use the action on ML induced by f and M u. For Rₙ use
precomposition and cyclicity of characters. These properties and the
identification of left and right character spaces by transposition
in the ordinary proof use no characteristic assumption.

For X=Y the difference

    tₙ(T(f)) − tₙ(Rₙ(f))                                      (2)

on H is unchanged by adding a map through a projective bimodule,
by powered closing and its stable invariance, or ordinary closing
at n=1. Here is why the same holds on C. On the quotients H/C the
two operators separately vanish on maps through projective bimodules.

* For Rₙ, the intermediate bimodule for such a map is projective,
  since it has the form P M^{n−1} with P a projective bimodule
  and M right projective. On a projective bimodule H=C. For a
  free generator A⊗ₖA every cyclic form is r⊗s↦ℓ(sr), realized
  on L=A with u((r⊗s)⊗v)=r ℓ(sv). Pass to sums and summands.
* For T it suffices by linearity of T itself to take
  XM→A⊗ₖA→MX with second map given by 1⊗1↦m⊗x₀. Write the
  first map at x⊗w as Σ r_j⊗h_j(w), where h_j:M→A are right
  linear for fixed x. For any φ∈H(X) put ℓ(t)=φ(x₀ t).
  The coordinate formula gives Σ_j ℓ(h_j(r_j m)) at x.
  This is the trace on M of w↦Σ_j r_j m ℓ(h_j(w)), whose
  defining action XM→M is left linear by the factorization.
  Hence the transferred form belongs to C(X).

The difference on H/C is therefore unchanged even before taking
the individual traces. Subtract its value from (2) by additivity.
This proves stable invariance on C without assuming tₙ linear in f.

## Computing the two ends

Let λₙ(X,f) denote (2) on character spaces. The contractions
agree modulo maps through projectives by the
[cancellation argument](2026-12-27-122412-trace-symmetry-by-ordinary-module-characters.md#one-contraction-and-all-powers).
With Δ:M→M² representing their common inverse there, we have

    λₙ(A,1_M) = λₙ(A,bΔ) = λₙ(M,Δa) = λₙ(M,1_{M²}).

For the middle equality the factors T(Δ) and precomposition by ε
occur in the reverse order at the two ends. For Rₙ the same holds
with precomposition by ε Mⁿ. Use rectangular cyclicity. The outer
equalities use stable invariance.

The simple characters form a basis of C(A) even in characteristic
p, as evaluation at a primitive idempotent per type shows. Therefore
T(1_M) has matrix V. The transfer T(1_{M²}) on C(M) is the identity
by the dual basis identity. The remaining two operators are ρ_n
and ρ_{n+1}. The former has tₙ equal to dim C(Mⁿ), since it is the
identity for n=1 and unipotent for n=pʳ in characteristic p. Use
a triangular lift with diagonal ones. This proves (1).

The opposite algebra has the same character spaces with reverse
tensor order. Its composition matrix is Uᵗ by the pairing between
right simples and left projectives. This gives the claimed second
formula with inverse rotation.

## Inversion by changing the reduction

In characteristic zero the swap equals its own inverse. This proves
integer equality in that case. In positive characteristic one can
assume k algebraically closed. Indeed base extension preserves the
two integer matrices for a split algebra, as well as the projectivity
and stable inverses.

At each n=pʳ compute the V formula using π. Compute the U formula
over the very same ring O using instead

    π′(z)=π(z)ⁿ.

This is another reduction to k since Frobenius is an automorphism.
The ordinary integer matrices still lift their reductions under
either map. In an eigenbasis for ρ_{n+1},
which exists since p does not divide n+1, every eigenvalue ζ
satisfies ζⁿ=ζ⁻¹. A diagonal lift of ρ_{n+1} for π is therefore
already a diagonal lift of its inverse for π′. Thus

    tₙ^π(ρ_{n+1}) = tₙ^{π′}(ρ_{n+1}^{−1}).

No automorphism of O is required. Comparing (1) with its opposite
gives tr(Vⁿ)−tr(Uⁿ) divisible by p^{r+1}. The integer difference
equals tr V−tr U for every n≥1. Indeed Mⁿ is stably isomorphic to M
by the contractions. Stable isomorphism amounts to isomorphism after
adding projective summands by Krull–Schmidt, and a projective
bimodule Ae⊗ₖe′A contributes dim e′Ae to both traces for primitive
e,e′. Taking r arbitrarily large finishes the proof, also for p=2.

## Application

The [exact-category calculation](2026-12-27-122644-exact-category-counting-from-the-character-formula.md#take-traces)
uses just the two-contraction trace equality. It consequently
works in all characteristics with this character proof. The
extra step in positive characteristic is the powered closing
calculation. Neither nilpotent cyclic words nor a comparison of
higher homology groups is necessary for this route.
