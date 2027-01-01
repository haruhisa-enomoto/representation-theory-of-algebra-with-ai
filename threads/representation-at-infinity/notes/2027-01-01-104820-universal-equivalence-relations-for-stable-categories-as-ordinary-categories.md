# Universal equivalence relations for stable categories as ordinary categories

Date: 2027-01-01T10:48:20+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

## 1. Result

Over any field k and for any computably enumerable
equivalence relation E on ℕ, a computable list Σ_i of
connected split basic symmetric algebras realizes E
simultaneously by all of the following tests on i,j.

* The stable categories of finite modules are equivalent
  as **ordinary categories**.
* There is a k-linear stable triangle equivalence.
* There is a stable equivalence of Morita type.
* The algebras are derived equivalent over k.

All Σ_i are trivial extensions with one fixed number
of simple modules and a common bound on Loewy length.
The prime-field and effectivity conventions are those of
[the symmetric derived equivalence realization](2027-01-01-095601-the-universal-equivalence-relation-for-symmetric-algebras-and-betti-growth.md),
whose list we use with a larger **constant** number
of loops. This includes one universal list for all E
via computable subsequences. In particular an infinite
family can be pairwise stably inequivalent even as
ordinary categories and agree on every computable
derived invariant with decidable equality. See
[the inseparable classes](2027-01-01-093435-inequivalent-algebras-agreeing-on-every-computable-derived-invariant.md).

We strengthen [recognition in the stable category](2027-01-01-100204-additive-stable-equivalence-to-a-fixed-symmetric-algebra-is-undecidable.md),
hereafter the recognition note. The issue in varying
both inputs is that some projective dimensions as
vector spaces have no common bound. Instead of total
dimension we measure what is left at f after derived
tensor induction from the fixed corner. We also
explain the absence of any linearity hypothesis.

## 2. What the category detects

An ordinary equivalence of additive categories preserves
addition automatically. In a Hom-finite Krull–Schmidt
k-category with Serre functor, the Serre image of each
indecomposable X is determined up to isomorphism even
without specifying k. Indeed the representable with
that target is an injective hull of the simple top of
Hom(−,X) in the category of contravariant additive
functors to abelian groups.

To see this, all such functors carry a natural k-vector
space structure by scalar endomorphisms of each object.
The functor D Hom(X,−) represents dual evaluation at X,
so is injective. Its subfunctor dual to the simple
quotient by the radical is simple and supported on X
among indecomposables. This is the indicated simple:
the dual of the finite-dimensional endomorphism
division ring is simple on the appropriate side.
Every nonzero subfunctor has nonzero evaluation at X
by pulling back along a map on which a given functional
does not vanish. There it meets the dual of the simple
quotient, since that is the socle of the dual regular
module over the local endomorphism ring. This proves
the hull assertion.

Thus Ω on objects of a symmetric stable category is
preserved, by stable Serre duality. So are minimal
almost split maps, the radical and its square, and
bases of maps to or from a simple with split endomorphism
ring when its image is also such a simple. For the
last assertion one uses the abstract isomorphism on the
endomorphism fields of the two simples. These properties
suffice for §§2 and 4 of the recognition note. In
particular the removal of simple top or socle layers
there uses only the **object** of a cone, determined
by a minimal weak cokernel and the shift of a summand.

## 3. A uniform estimate on projectives

Use the same right module conventions as in the
recognition note. Write A=Σ_M for the algebra with
even r loop directions at t, f the vertex of M,
e the sum of the regular R vertices, and put

    S=eAe=T(R)ᵒᵖ,        N=fAe,        eAf≅DN.

Here N is the induced module M̂ viewed on the right.
There is no crossing from e to t or in reverse. The
following numbers have one common finite bound as the
input M varies.

1. dim fAf/fAeAf.
2. dim End̲_S(N) and all dim Extⁿ_S(N,N) for n>0.

For the first, fAf is the trivial extension of
End_R(M). All the dual part lies in fAeAf, since
the pairings obtained by precomposing maps with
R→M separate all elements of End_R(M). More
explicitly the dual of End_R(M) is spanned by
functionals g↦λ(gv) for v:R→M, λ∈D Hom_R(R,M).
The ordinary part modulo composites through e is
the stable endomorphism ring of M. For this ring
and the second assertion use [the counter calculation,
§§2 and 4](2027-01-01-092504-every-reversible-counter-runs-on-gorenstein-projectives.md) and
[the Tate induction formula, §1](2027-01-01-095117-undecidable-periodicity-and-auslander-reiten-components-over-a-fixed-symmetric-algebra.md).
The chosen orbits are nonperiodic, so the graded
self-map calculation involves just the diagonal, with
a fixed bounded self-map space for the initial
configuration objects.

Choose a real ρ>dim S+2. For a right A-module Z set

    L(Z) = cone(Ze ⊗^L_S eAf → Zf),
    u(Z) = sup_j ρ^{−|j|} dim H^j L(Z).

The arrow is multiplication. For instance use the
ordinary bar resolution over S and the augmentation,
so that taking these cones sends short exact sequences
to triangles. This resolution also shows finiteness of
the supremum by its geometric bound in the bar degree.
The quantity for the middle object of any such triangle
is bounded by the sum for the two ends, by cohomology
exactness. A shift by one in either direction costs a
factor of at most ρ. Degree zero gives the quotient
Zf/ZeAf, so u(Z) bounds the multiplicity of S_f in
top Z.

On indecomposable projectives we have

    u(P)=0 on e,       u(tA)=1,        u(fA)≤C                         (1)

for an absolute constant C for this construction,
independent of M,r. The first two assertions follow
by multiplication and the single crossing at t.
For fA degree zero was handled above. Degree −1 is
the kernel of N⊗_S DN→fAf. Its dual is the cokernel
of the action map fAf→End_S(N), using the symmetrizing
trace. This image contains every map factoring through
a projective. Indeed multiplication identifies eAf
with Hom_S(N,S) by the perfect pairing into k via
the trace of S. Thus products through e realize all
such factorizations. In lower degrees we get
Torⁿ_S(N,DN)≅D Extⁿ_S(N,N) for n>0. This proves (1).
The same bounds apply in the opposite algebra by
duality, enlarging C if necessary.

## 4. Recognition with the uniform loop count

Choose the even r so large that

    r≥8,       r>dim S,          r−2ρ−2C>3,

and larger than the bound in §3(1) on the quotient
of fAf. The loop counts away from t are strictly
smaller than r. At e they are bounded by dim S,
and at f the composites through e vanish modulo the
radical squared, giving the quotient bound.

Given an ordinary stable equivalence between two
members of the list, let X be the image of the
source S_t and Z_i=Ω^i X for i∈ℤ, on projective-free
representatives in the target A. If one Z_i is
simple it must be S_t. Indeed the almost split
middle term for Ω⁻¹Z_i contains r copies of Z_i
and one different indecomposable by the calculation
of the heart at t in §2 of the recognition note.
For a simple Z_i the copies imply at least r loop
directions. This uses dimensions over the abstract
simple endomorphism ring, or just the multiplicity
in the top of the heart.

Suppose all Z_i are nonsimple. Write a_i,v_i for
the multiplicities of S_t,S_f in top Z_i. Their
multiplicities in the socle are a_{i−1},v_{i−1}
by symmetry and minimality of the projective cover
of Z_{i−1}. By §2 above, the required radical-square
vanishing and almost split multiplicities are
preserved. Thus (4) and (5) of §3 of the recognition
note apply without any size assumption, giving

    a_{i−1}+a_{i+1} = r a_i+v_i,                                    (2)
    r a_i a_{i−1} ≤ a_i²+a_{i−1}²−1       if a_i a_{i−1}>0.          (3)

The almost split sequence from Z_{i+1} to Z_{i−1}
and the two syzygy sequences at Z_i give

    r u(Z_i) ≤ u(Z_{i−1})+u(Z_{i+1})
             ≤ 2ρ u(Z_i)+a_i+a_{i−1}+C(v_i+v_{i−1}).

For the first inequality use that the middle term
has at least r copies of Z_i, so the same multiplicity
works separately in each cohomology degree before
taking the supremum. For the second rotate the two
triangles so the projective contribution is unshifted
and use (1). The identical argument on the dual
sequences uses the opposite estimate in (1) and
bounds the corresponding quantity for DZ_i.
Since the two quantities dominate v_i and v_{i−1}
respectively, we have

    (r−2ρ−2C) max(v_i,v_{i−1}) ≤ a_i+a_{i−1}.                         (4)

If a_i=0, then a_{i−1}≤v_i by (2), forcing both
neighbors and v_i to vanish by (4) and (2). Thus
all a_j,v_j vanish. The covers and envelopes then
lie on e. Their total dimension at e is at most
(dim S) dim Z_i e, since top and socle are disjoint
layers and supported on e. It is at least
(r+2) dim Z_i e by the almost split sequence and
the two syzygy sequences. This is impossible since
Z_i has nonzero top on e.

Otherwise minimize a=a_i>0, and write b=a_{i−1},
c=a_{i+1}. Then b,c≥a and (3) at i and i+1 forces
b,c≥(r−1)a. Hence (2) gives

    v_i ≥ b−a ≥ ((r−2)/r)(a+b),

contrary to (4). This proves recognition up to
syzygy.

## 5. Betti numbers without k-linearity

Compose with a syzygy to match S_t. Its heart now
matches S_f by cancellation. Hence §4 of the recognition
note, using §2 here, gives an ordinary stable equivalence
on S carrying one induced module N to the other N′.
For a simple U over S the stable maps from ΩⁿN to U,
n>0, have dimension over End(U)=k equal to its
multiplicity in the top of ΩⁿN. The simples here
are nonprojective. Under the equivalence these maps
become stable maps from ΩⁿN′ to a fixed object Y.
Their length over the abstract stable endomorphism
ring of Y is unchanged, and is at most their dimension
over k since every submodule is a k-subspace.
The latter is at most (dim Y) dim ΩⁿN′.

Summing over U and using projective covers gives
β_n(N)=O(β_n(N′)), with the reverse estimate by
symmetry. Hence the inputs are E-related by §3 of
the symmetric derived equivalence realization.
This argument also removes k-linearity and exactness
from its stable autoequivalence test on the fixed
algebra.

Conversely E-related inputs are connected by the
same explicit derived tilting moves for any common
choice of r. These give stable equivalences of Morita
type as explained in §5 of the recognition note.
Thus all four tests give exactly E.
