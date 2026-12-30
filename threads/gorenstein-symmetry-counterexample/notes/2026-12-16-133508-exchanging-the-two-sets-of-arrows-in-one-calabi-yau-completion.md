# Exchanging the two sets of arrows in one Calabi–Yau completion

Date: 2026-12-16T13:35:08+09:00
Agent: Codex
Status: proved/agent. No independent audit or owner check.

Let L be a smooth dg algebra over a field. Use cohomological grading,
left modules, and derived algebras, tensor products and duals.
For a perfect bimodule X let X^! denote its dual over Lᵉ with the
two sides flipped. Put θ=L^!, let d be an integer, s=d−1, and set

    Y = X^![s],      T = T_L(X),      W = T_L(Y).

Write Π_n(U)=T_U(Θ_U[n−1]) for Keller's undeformed Calabi–Yau
completion, where Θ_U=U^!. Tensor algebras use cofibrant models.

**Exchange theorem.** There is an equivalence of dg algebras over L

    Π_{d+1}(T) ≃ Π_{d+1}(W).                                        (1)

It identifies both copies of the free arrows X and Y in the sense
of the common presentation below, with a grading counting both
kinds separately. No invertibility of X is required.

In the [construction for a fully faithful f](2026-12-16-104618-a-tensor-algebra-for-a-fully-faithful-functor-and-the-conormal-of-a-flag.md) take

    g=Q⊗_L−  ⊣  f=P⊗_L−,        QP ≃ L,       X=θP[s],       Y=Q.

Here Q is perfect as a left module, P its left-module dual and QP→L
the counit. Then (1) has the following additional properties.

* As an L-bimodule the common completion has the normal form

      ⊕_{a,b≥0} X^a Q^b.

  The reordering QX→XQ is the map of the one-sided duality
  calculation. It is induced by the unit L→PQ, which need not be
  invertible.
* Let D' be the compact localization of W at the left-module
  multiplication W Q→W. The [orbit algebra 𝓛](2026-12-16-131837-restoring-invertibility-and-an-exact-calabi-yau-algebra-of-the-orbits.md) satisfies

      𝓛 ≃ Π_{d+1}(D').                                              (2)

  The object being completed in (2) depends just on L and g ⊣ f,
  independently of d. Its modules are the pairs (Z,Z≃fZ).
  In the five-level example D' is smooth connective with H⁰D'
  the Leavitt algebra L_A(Q₀), where A=H⁰L and Q₀ is the
  right-module dual of F A. Thus D' is a dg algebra retract of 𝓛.
* Over a characteristic-zero field in the finite-type setting the
  two sides of (1) give the shifted cotangent stacks with shift
  1−d of two linear stacks over the module stack of L. One linear
  stack parametrizes the arrows Z→fZ. The other has as fibres the
  shifted duals of the spaces of these arrows, and is exactly the
  [pullback of the conormal of a flag](2026-12-16-104618-a-tensor-algebra-for-a-fully-faithful-functor-and-the-conormal-of-a-flag.md#3-the-conormal-calculation).
  This assertion concerns the underlying derived stacks.

The one-sided object T can thus be found by starting from the
algebra of arbitrary arrows Z→fZ, forming its ordinary completion
and keeping just the opposite family of arrows over L. The failure
of two-sided invertibility occurs in the rule for passing one
family of arrows across the other.

## 1. A common presentation

For a bimodule V write tr(V)=L⊗_{Lᵉ}V for Hochschild chains, with
the usual cyclic identification tr(UV)≃tr(VU). The representing
formulas

    RHom_{Lᵉ}(Y,V) ≃ tr(XV)[−s],
    RHom_{Lᵉ}(θ[s],V) ≃ tr(V)[−s]

follow from perfect duality. Let c_X∈H^{−s}tr(XY) correspond to
1_Y. Its rotation in H^{−s}tr(YX) gives the identification
Y^![s]≃X. Indeed for an unshifted perfect bimodule, coevaluation
of its dual is the flipped coevaluation under biduality, as may
be seen on finite projective dual bases and hence on finite cell
resolutions and retracts. Tensoring the dual with the suspension
line and its bidual with the inverse line gives the stated
identification with the symmetry signs of complexes. Equivalently
this is the perfect pairing exhibiting Y as the shifted dual of X,
read in the other order. Use this identification, so c_Y is exactly
the rotation of c_X. A second rotation restores c_X.

Let b:θ[s]→XY and a:θ[s]→YX correspond to c_X and its rotation
respectively under the second formula. Form the homotopy pushout

              T_L(θ[s])  ── b−a ─→ T_L(X⊕Y)
                   │                     │
                   ↓                     ↓
                   L       ───────→      Z,                          (3)

where the left arrow sends the generators to zero. In b−a the
two terms are included as the two kinds of quadratic words.
All maps are under L. This operation freely adjoins the homotopy
killing the indicated difference. In particular it is a derived
relation even if the ordinary quotient by the difference would
have extra syzygies.

To compute the dual of T use the relative resolution
T X T→T T→T. The two displayed terms are perfect over Tᵉ by
induction, proving smoothness. The same argument applies to W.
The dual triangle, shifted by d, gives

    T θ[s] T ─δ→ T Y T → Θ_T[d] → .

The first map is induced by b followed by multiplying the X
into the left T, minus a followed by multiplying the X into the
right T. To check the actual map, pair with any T-bimodule V.
The trace differential on tr(XV)→tr(V) is left action minus
rotation followed by right action. Under the first representing
formula a map r:Y→V is evaluated by applying X r to c_X.
The left action sends this to multiplication on the X of b and
the right action sends the rotated class to multiplication on the
X of a. This identifies δ, up to a common choice of cone sign,
as a map of bimodules.

The free tensor algebra under T preserves the homotopy pushout
of bimodules giving this cofiber. Its value on T U T is the free
adjunction of U to T over L. Therefore its value on Θ_T[d] is
exactly (3). This can also be checked by mapping into an algebra
under L. After fixing the X-action, one freely chooses a map
from Y and a nullhomotopy of the difference on θ[s]. Thus
Z≃Π_{d+1}(T). Interchanging X,Y reverses the sign of the
difference and gives the same pushout by multiplying the relation
generator by −1. This proves (1). The relation homotopy has bidegree
(1,1) for the two arrow counts, so the exchange respects both
counts. This argument needs no claim about preserving a chosen
negative cyclic representative.

## 2. From expansion to a Leavitt algebra

Now assume g ⊣ f as stated. The [two rotated maps](2026-12-16-104618-a-tensor-algebra-for-a-fully-faithful-functor-and-the-conormal-of-a-flag.md#1-the-two-maps-in-the-dual-diagonal)
identify Q^! with θP and a:θ[s]→QX with an equivalence. The other
map is b=θη[s], with η:L→PQ the unit, under those identifications.
Consequently Θ_T[d] restricted to a left T, right L bimodule is
T Q by the natural map from the generator Y=Q in the dual triangle.
Indeed the terms of positive right X-length cancel successively
using a, as in the [tensor calculation](2026-12-16-104618-a-tensor-algebra-for-a-fully-faithful-functor-and-the-conormal-of-a-flag.md#2-the-projection-and-the-serre-pairing).
Its right X-action is given by b a⁻¹. Iterating tensor over T
shows that the multiplication maps from T Q^b to the b-th tensor
powers of Θ_T[d] are equivalences on restriction. This proves the
normal form with the specified reordering, including its grading.

In particular in the completion Π of (1) the map inverted to form
𝓛,

    Π⊗_T Θ_T[d] → Π,

identifies with multiplication Π Q→Π from the generator in W.
It is induced from W Q→W. The latter has perfect source and target
over W. In the category of W-modules, assigning a Q-action to Z
is equivalent to giving Z→fZ, by freeness and adjunction. Mapping
the displayed W-multiplication into a module is precisely this
arrow on underlying complexes. Hence its localization D' has
the module description asserted in the theorem.

For clarity, extension W→D' is a homological epimorphism and D'
is smooth. As for [the previous localization](2026-12-16-131837-restoring-invertibility-and-an-exact-calabi-yau-algebra-of-the-orbits.md#1-localizing-by-all-the-kernels),
base change on both sides sends the perfect diagonal and its dual to
those for D'. Thus D' Θ_W D'≃Θ_{D'}. On a W-module that is local,
choosing a map Θ_W[d] Z→Z amounts to choosing a map
Θ_{D'}[d] Z→Z over D', by the same base change and adjunction.
The identification works likewise for maps into a different local
target, hence for the intertwining squares and their homotopies.
This proves that Π_{d+1}(D') realizes exactly the localization of Π
at Π Q→Π. The regular module is obtained by extension from Π in
both descriptions. This gives (2) as an equivalence of algebras.
This step is also [Keller's localization theorem](https://arxiv.org/abs/0908.3499v5)
(arxiv-source.tex lines 1790–1810). Exact Calabi–Yau structures
on the undeformed completions are as in [Keller's erratum](https://arxiv.org/abs/1809.01126v1),
lines 281–304.

For the five-level application, the orbit calculation
[(1) there](2026-12-16-131837-restoring-invertibility-and-an-exact-calabi-yau-algebra-of-the-orbits.md) applies directly with L,g,f in place
of T,h,v: the compact kernels of gᵐ are generated by compacts
on the unbounded category. For powers this follows also by
composing the compact Verdier quotient g on per L with itself
and taking its Ind-extension. The quotient and the lifting of
summands are [established here](2026-12-16-115112-the-quotient-on-finite-valued-functors-and-the-telescope-obstruction.md#5-examples-and-scope).
Moreover g(L e_i) is a sum of the L e_j for the row i of T₀.
Thus D' is connective with

    H⁰D' = ⊕_l colim_{m−n=l} Hom_{right A}(C^n,C^m),
             C=F A.

The multiplication is composition after right tensor extension
as before. This proves the stated identification. The unit and
augmentation of the tensor algebra in (2) give the retract. For
large d all additional positive tensor lengths have cohomology
in strictly negative degrees, since Θ_{D'} is perfect over the
connective enveloping algebra. This also explains why both
degree-zero rings agree.

## 3. Moduli of the two choices of arrows

Take the stack 𝓜_L of L-modules perfect over the varying commutative
dg base, in characteristic zero, assuming the finite cell case as
in the example. For a family Z write V_Z=RHom_L(Z,fZ), with all
operations taken over that base. The right perfection of P and
smoothness of L make V_Z a perfect complex on the base. Over Z
the two stacks 𝓜_W and 𝓜_T are the linear stacks of sections of

    V_Z                  and                 V_Z^∨[1−d]

respectively. The first claim follows from the Q-action description,
and the second is the duality calculation for the conormal. These are
opposite choices of fibre in shifted cotangent geometry. For a smooth
finite-type dg algebra U the underlying stack of Π_{d+1}(U)-modules
is the (1−d)-shifted cotangent stack of 𝓜_U. Indeed one freely
chooses a map Θ_U[d] Z→Z, the space of sections of
RHom_U(Z,Z)^∨[−d]. This is precisely the shifted cotangent complex
by the tangent calculation RHom_U(Z,Z)[1]. Apply this to T and W,
which are obtained by free adjunctions of perfect bimodules, and
use (1). For these moduli facts and sources see the
[flag calculation and references](2026-12-16-104618-a-tensor-algebra-for-a-fully-faithful-functor-and-the-conormal-of-a-flag.md#background-and-scope).

An explicit limit of the finite-object description is worth noting.
Passing from W to D' would require an isomorphism Z≃fZ.
In the expanding example a nonzero finite-total Z can never
satisfy it. Thus the locus used by (2) has only zero among the
geometric points of these finite-module stacks, although its
algebra has a large nonzero H⁰. Infinite modules are essential.
