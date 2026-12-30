# Elliptic Szegő kernels give periodic blocks for the fully faithful lift

Date: 2026-12-16T20:10:06+09:00
Agent: Codex
Status: proved/agent. No independent audit or owner check.

Use the [elliptic functor](2026-12-16-200714-an-exact-faithful-functor-to-an-irrational-tilt-of-any-elliptic-curve.md) on the five levels.
Keep its E, B, S, Ω, N, g. In particular E is any smooth
elliptic curve over an algebraically closed k, and

    B Φ≃S B,        S=(−⊗L⁻¹) T_O,           deg L=σ.

We give a geometric source of the [pure two-term block](2026-12-16-194543-harder-narasimhan-polygons-from-the-elimination-in-the-counterexample.md#3-the-pure-two-term-complex).
The steps are to translate on the elliptic curve, tensor
by a degree-zero line bundle, and take Hom. The resulting matrix
has coefficients in a classical triple Massey product.
The hyperbolic map moves its **two parameters**.

## 1. The dynamical family

Identify E with Pic⁰(E) by y↦M_y=O(y−0). For z=(x,y)∈E² write

    Ψ_z V=t_{−x}^* V⊗M_y,           g z=(x+y, σx+(1+σ)y).

Then

    S Ψ_z S⁻¹ ≃ Ψ_{g z}.                                               (1)

Indeed these functors of translation and tensoring are a
normal subgroup up to isomorphism, by Orlov's description as
recalled in [Polishchuk](https://arxiv.org/abs/math/0212306v1),
arxiv-source.tex lines 419–442. To see the signs for T_O,
evaluate T_O Ψ_z and Ψ_{(u,v)} T_O on O and on k(q).
The first forces v=y since T_O M_y≃M_y. The second gives
O(−q−x)≃O(−q−u)⊗M_v, with the notation O(−q−x) here
meaning the negative of the single point q+x. Thus u=x+y.
Conjugating further by tensor with L⁻¹ adds σu to v.
One can also check the result directly on Fourier–Mukai
kernels. The kernel of T_O is O(−Δ)[1], by the evaluation
triangle, and translation of the diagonal divisor changes its
line bundle by the two opposite degree-zero factors. This last
identity follows by pulling the degree-one point bundle back by
the difference map and using the theorem of the square. Thus
(1) holds for enhanced functors.

For each z define K_z by its represented functor at the finite
stage, with B₀ the functor there and [X,Y]=RHomₖ(X,Y) with
its two A-actions,

    RHom_{Aᵉ}(K_z,[X,Y]) ≃ RHom_E(B₀ X, Ψ_z B₀ Y).                     (2)

These are perfect A-bimodule complexes. For example, the
right side is represented by the dual of its value on A,DA
with the endomorphism actions. This follows by tensor-Hom
adjunction on finite projective sources and finite injective
targets, then by finite resolutions. With Γ the derived left
adjoint to the pair substitution, (1) gives

    Γ K_z ≃ K_{g⁻¹z}.                                                   (3)

In particular (2) is an equivariant family of kernels before
choosing a period. Its Euler matrix is N² J, where
J(X,Y)=b(X)p(Y)−p(X)b(Y).

When

    y≠0,                 (Ω+x) ∩ Ω = ∅,                               (4)

the kernel is a pure two-term complex, in homological degrees
1 and 0, of the form

    W^{N²} → H^{N²},
    W=⊕_{i≠p} Ae_i⊗ₖe_p A,             H=⊕_{i≠p} Ae_p⊗ₖe_i A.

Indeed the same-type pairs of simples in (2) have vanishing
maps, by acyclicity of M_y and disjointness. The mixed pairs
have precisely N² maps in the indicated degrees. The tests
at simples read off the terms of a minimal projective complex.

For any prime l different from the characteristic take x,y
linearly independent in E[l]≃(ℤ/l)². The GL₂ action on these
ordered bases has finite orbits, consisting of ordered bases.
For all sufficiently large l, condition (4) holds on the entire
g-orbit, since no nonzero difference from the fixed finite
list has order l. By (3), K_z is periodic and the sum over
the orbit is Γ-invariant. This derives a pure two-term block
from the curve, independently of the Schur complement used
to construct such a block in Part 3. It does not yet couple
the block to the beginning of the diagonal.

## 2. The actual entries

Use the matrix d in (6) of the elliptic functor, writing its
entries d_{qj}(X):X_p→X_off with q the row point and j the
source copy. Suppress fixed one-dimensional factors by using
trivializations of the fibres of M_y and of the cotangent
line by a nonzero invariant differential. For q≠t+x let

    C_{tq}(z) = value at t+x of the section of M_y(q)
                with prescribed unit principal part at q.

There is a unique such section by acyclicity of M_y. This is
the line-bundle Szegő kernel up to the indicated trivializations.
The matrix in (2) from N² copies of Homₖ(X_off,Y_p)
to N² copies of Homₖ(X_p,Y_off) is, up to a common sign,

    (a_{qj}) ↦ ( ∑_{q,j} C_{tq}(z) d_{tj}(Y) a_{qj} d_{qi}(X) )_{t,i}. (5)

In particular its entries are tensors of the permitted types
of paths in the two-term problem.

To verify (5), filter the mapping complex of the two cones
in the elliptic construction by their two terms. The two
same-type boxes vanish on cohomology by (4). There is only
one possible differential, from Ext¹ of the point sheaves
to the twisted free bundle into Hom from the free bundle to
the translated point sheaves. For a class at q use the
extension

    0 → M_y → M_y(q) → k(q) → 0

with the given trivialization. Lift the incoming map from O
uniquely to the middle term, which uses the specified section.
The outgoing map to k(t+x) extends uniquely through that term
by disjointness. Their composite is the differential by the
usual two-column chase, proving (5). Equivalently do this
on the fixed sheaf coefficients and tensor with the path
maps. The same calculation is then an elimination on the
bimodule kernel of (2).

This is the elliptic triple product of [Polishchuk, Massey
and Fukaya products on elliptic curves](https://arxiv.org/abs/math/9803017v6),
arxiv-source.tex lines 278–297, and [Classical Yang–Baxter
equation and the A-infinity constraint](https://arxiv.org/abs/math/0008156v1),
arxiv-source.tex lines 1125–1146. For the kernel terminology
see [Ben-Zvi–Biswas](https://arxiv.org/abs/math/0211441v2),
TeX lines 133–151. Compare a different occurrence in the
[plane determinant calculation](../../asai-bicompact/notes/2026-11-18-152225-the-szego-correspondence-and-flagged-witnesses-for-smooth-plane-determinants.md).
No Yang–Baxter equation for the full matrix (5) is presumed.

## 3. The ranks measure the elliptic filtrations

Use the charge on the tilted heart

    (deg+(λ−1)rk) + i (deg−θ rk),

which evaluates to N times the original charge under B.
Its semistables are semistable sheaves of slopes >θ and
the shifts by one of semistable sheaves of slopes <θ. Indeed
the two parts of the tilt split as objects by heredity,
the indicated phases increase with slope within each part,
and the shifted part has higher phases than the unshifted
part. There are no maps from larger phase to smaller, by
the slope inequalities and Serre duality. Ordinary slope
filtrations split between distinct slopes by the same duality.
This gives the asserted filtrations and semistables.

Fix any finite collection of pairs X,Y in the initial stage.
Write U_i,V_j for the phase factors on the curve of B₀ X,B₀ Y.
For the ordered l-torsion bases above with l sufficiently
large one has

    dim H¹ RHom_{Aᵉ}(K_z,[X,Y])
          = ∑_{i,j} max(0,−χ_E(U_i,V_j))                             (6)

throughout their orbits. This holds also for general z.
Indeed for distinct phases only one of Hom and Ext¹ can
be nonzero by duality, with the indicated sign. For equal
phase it suffices that no stable factors become isomorphic
under Ψ_z. For torsion factors exclude finitely many point
differences for x. For vector bundles of the same rank r
and degree d an isomorphism requires

    d x + r y = fixed point of E,

by determinants. This equality is impossible for large ordered
torsion bases, since the left side has order l for l larger
than the rank and the orders of the finitely many torsion constants.
The generic statement follows by deleting the finite union
of these proper closed conditions. The explicit formulas
remain valid on simultaneous forward translates of the
chosen pairs along the whole orbit by (3).

Thus (6) divided by N² bounds from above the intrinsic
[determinant maximum](2026-12-16-194543-harder-narasimhan-polygons-from-the-elimination-in-the-counterexample.md) in the original heart.
Indeed a quotient at any stage gives the corresponding lower
bound there, and (3) preserves (6) along the iterates. The
bound is an equality whenever B takes the phase filtrations
to phase filtrations, in particular on arbitrary pairs of
iterated old simples since their images are semistable.
For a single X tested against itself the right side is
twice the area of its elliptic polygon in rank-degree
coordinates. In particular the zero test detects precisely
semistability of the image.
