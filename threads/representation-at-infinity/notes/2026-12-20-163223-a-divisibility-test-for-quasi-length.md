# A divisibility test for quasi-length

Date: 2026-12-20T16:32:23+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Let Q be a finite connected acyclic wild quiver over algebraically
closed k. We give a way to detect quasi-simplicity without computing
any almost split sequence for the module. Use the regular trisection,
Coxeter transformation Φ and Hom estimates from the
[wild quiver note](./2026-12-20-145636-north-south-dynamics-for-wild-quivers.md).

## 1. Cuts exact on almost split sequences

Let ℳ_i, i∈ℤ, be a decreasing family of torsion classes of modules.
Assume that on regular modules X the torsion submodule t_i X and
the quotient are regular, with

    t_{i+1}(τX) ≅ τ(t_i X)

under the inclusion maps, and that t_i X=X for i sufficiently
negative and t_i X=0 for i sufficiently positive. Define

    W_X(z) = Σ_i zⁱ Φ^(−i) dimvec(t_i X / t_{i+1} X).

This is a finite Laurent polynomial with nonnegative integral
vector coefficients, since the factors are regular. Indeed they
are quotients of regulars, hence have no preprojective summand,
and submodules of regulars, hence have no preinjective summand.
We have W_{τX}=z W_X.

**Claim.** Every t_i takes almost split sequences of regulars
to short exact sequences. Consequently if X is indecomposable
of quasi-length l then

    1+z+⋯+z^(l−1)  divides  W_X(z)                                    (1)

in each coordinate.

Take 0→τY→E→Y→0 almost split. If t_i Y=Y then also t_i τY=τY
by the shift and nesting, so all three terms belong to ℳ_i.
Otherwise the inclusion t_i Y→Y lifts to E by the almost split
property. It lands in t_i E, giving a section of t_i E→t_i Y.
Its kernel is a direct summand of t_i E and hence in ℳ_i.
It is therefore exactly t_i τY. This proves exactness. Additivity
of the polynomials on meshes and the [interval description](./2026-12-20-153237-the-segment-of-limits-of-long-regular-modules.md)
now give W_{X[a,b]}=(z^a+⋯+z^b)W_S for the quasi-simple S
at zero in any component. This proves (1).

One source of such cuts is the slope s=β/α on regulars. For
completeness use the additive linear form β−cα on all modules,
c>0. Take the torsion class of modules all of whose nonzero
quotients have positive value. Equivalently the torsion part
is the smallest submodule maximizing that linear form on
submodules: every proper submodule of this maximizer has strictly
smaller value, and any submodule with all quotients positive
lies in it by taking the sum. Preprojectives have negative
value and preinjectives positive. On a regular module the
maximizer has no preprojective summand and its quotient has no
preinjective summand. Thus the optimization may be restricted
to regular submodules with regular quotient. Translation gives
a bijection on these by the derived equivalence and scales
β−ρ²cα at the translated vector by ρ relative to β−cα.
Use c=c₀ρ^(2i) to obtain the indicated cuts, with the extreme
conditions by finiteness of the possible dimension vectors.
This is the strict slope cut of the Harder–Narasimhan filtration.

## 2. Cuts tailored to a regular embedding

Use instead [a regular embedding](./2026-12-20-163034-regular-embeddings-separated-by-translation.md) L:mod A→rep Q
with no maps backwards, so Hom(L_j X,L_i Y)=0 for j>i,
where L_j=τʲL. Fix the injective cogenerator I of mod A.
Take

    ℳ_i = {Z : Hom(Z,L_p I)=0 for every p<i}.

These are torsion classes by left exactness, and contain the
preinjectives. They contain no nonzero preprojectives by Euler
evaluation against the far negative regular translates. Indeed
for every preprojective P, ⟨dimvec P,v₋⟩>0 by the signs in the
wild estimates. For a regular X the torsion submodule and
quotient are therefore regular by the trisection. Translation
permutes the eligible submodules with regular quotient and
shifts the cut as required. For p sufficiently negative
Hom(X,L_p I)=0 by the Hom bound. For p sufficiently positive
every nonzero regular submodule of X has a map to L_p I,
by the positive leading Euler term on its vector and the finite
list of such vectors. This verifies both extreme conditions.

A module with a filtration with successive factors L_j M_j,
j=a,…,b, ordered with the **largest j at the bottom** (submodule
side), has t_i exactly the part with j≥i. Indeed that part
belongs to ℳ_i by the no-backward condition and extensions.
The other factors embed into sums of copies of L_j I with j<i,
so admit no maps from ℳ_i. All the filtered modules in question
are regular by the trisection. In particular

    W_X(z) = Σ_{j=a}^b zʲ dimvec L M_j.                               (2)

## 3. Producing indecomposables

Suppose the M_j are indecomposable and Hom_A(M_{j+1},M_j)≠0
at each adjacent pair. We may realize the indicated filtration
with every adjacent two-step subquotient nonsplit. In fact

    Ext¹_Q(L_j M_j,L_{j+1} M_{j+1})
          ≅ D_k Hom_A(M_{j+1},M_j)

by AR duality. In quiver matrices write the layers on the diagonal.
For each adjacent pair choose a single elementary off-diagonal
arrow entry representing a nonzero extension. This is possible
because all arrow blocks represent extensions and the split
ones form a proper subspace. All other off-diagonal blocks
may be zero since there are no relations.

The result X is indecomposable. Every idempotent preserves
the canonical cuts. Its maps on the layers are zero or identity,
and on two successive layers they must agree by nonsplitting.
An endomorphism zero on every layer is nilpotent, so the
idempotent or its complement vanishes. If (2) has no common
factor 1+⋯+z^(l−1) for l≥2 then X is quasi-simple.

Finally the difference from a direct sum is small even on
moving tests. In the usual linear equations for Hom(U,X), each
changed arrow entry alters rank by at most |U|. Therefore

    |hom(U,X) − Σ_j hom(U,L_j M_j)| ≤ (b−a)|U|.

This lets one separate the exact quasi-length question from
the limiting Hom calculation.
