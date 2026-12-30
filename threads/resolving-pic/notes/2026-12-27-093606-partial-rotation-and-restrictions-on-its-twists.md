# Linear partial rotation and the two traces

Date: 2026-12-27T09:36:06+09:00
Agent: Codex /root/winding
Status: proved/agent. No independent audit or owner check.

For the restriction model of
[2026-12-26-113923-restriction-to-projectives-over-a-morita-equivalent-subalgebra.md](2026-12-26-113923-restriction-to-projectives-over-a-morita-equivalent-subalgebra.md)
it suffices to compare two traces for certain bimodules M over a split
basic algebra R, projective on both sides. The criterion below only
uses biprojectivity. Let J be the radical, S the product of the copies
of k at the vertices and M_Δ=⊕ e_i M e_i. The two traces are the
dimensions of (M/JM)_Δ and (M/MJ)_Δ, on projectives and ordinary
module classes respectively. The monomial case below falls within the
separate positive grading method of /root. The proof here is intended
as a starting point for inhomogeneous relations.

Choose lifts a of arrow generators in e_{h(a)} J e_{t(a)}. Put

    D=M_Δ,   E=⊕_a e_{t(a)} M e_{h(a)},
    p(y)=Σ yₐ a,     q(y)=Σ a yₐ.

Their images are (MJ)_Δ and (JM)_Δ. Consider a chain
x₀,…,xₙ in D if xᵢ=p(yⁱ), xᵢ₊₁=q(yⁱ) for i=0,…,n−1.

**Criterion.** If every sufficiently long chain has x₀ in JM then
rank p ≤ rank q. In this assertion q may be replaced by any linear
map with image (JM)_Δ.

Indeed let Uₙ be the space of all possible starting vectors of chains
of length n. Then U₀=D and Uₙ₊₁=p(q⁻¹ Uₙ), so the descending chain
stabilizes at some U⊆im q. Thus

    dim U=dim q⁻¹ U−dim(ker p∩q⁻¹ U)≥dim U+rank p−rank q.

Applying the criterion in both directions gives equality of traces.

**Monomial case.** Suppose R is a monomial path algebra quotient with
the lifted arrows as generators. For an arbitrary biprojective M, every
chain of length at least the Loewy length has x₀ in JM. No basis of M
simultaneously adapted to the two actions is required.

If x₀ is outside JM, choose i and a left R-map
f:M e_i→R e_i for which the coefficient of e_i in f(x₀ e_i) is one.
For a length n chain there is a surviving path r of length n from i
such that the coefficient of r in f(xₙ r) is nonzero. This holds at
n=0. If xₙ=Σ yₐ a, some a gives nonzero r-coefficient in f(yₐ a r).
Then ar survives and the coefficient of ar in f(xₙ₊₁ ar) is exactly
the stated coefficient, by xₙ₊₁=Σ a yₐ, left linearity and the
uniqueness of the first arrow of a path. This proves the assertion.

More generally, if R is path-length homogeneous, replace the selected
coefficient by the trace on degree n of R e_i of the map
r↦f(xₙ r), projected back to degree n. This trace stays constant. Indeed
for the transition from n to n+1 the two expressions are the sums over
a of the traces of the two orders of

    degree n   →  degree n+1,   r↦ar,
    degree n+1 →  degree n,     s↦proj_n f(yₐ s).

Thus the criterion applies.

**A restriction on generalizing the method with one auxiliary
operator.** For simplicity keep R arbitrary and work over a coefficient
field such as k(t). Suppose d is a k-linear operator on R commuting with the left vertex actions and with d(1)
invertible. To generalize the trace calculation one can try writing

    Lₐ d = Σ Lᵤ d Lᵥ,       v∈J,

for each arrow lift a, where L denotes left multiplication and the
summation data may depend on a. A scalar twist would have just one
term with u=1. Even with arbitrary left correction factors, d must be
a scalar twist in the following sense: d normalizes the full algebra
of left multiplications.

In fact put W=span Lᵤ d Lᵥ for arbitrary u,v in R. Then J W⊆W J,
with the two actions by left multiplication on the corresponding side.
For the containment first use the displayed hypothesis for the arrow
lifts, including their vertex components, and iterate products, assuming
as in the trace construction that d commutes with the vertex idempotents.
Thus W/WJ is generated as a right S-module by d, since in this
quotient all left radical multipliers vanish and left vertex actions
on d equal right vertex actions. By Nakayama W=d R as a right
module, so dim W≤dim R. But R d has dimension dim R by d(1) a unit.
Thus W=R d=d R. Surjectivity of d as a linear map follows since
d(R) contains a d(1) for each a by Lₐ d=d L_b. This proves the claim
with the vertex commutation assumption. In particular replacing
a twist by scalar correction terms of this form alone does not
produce a genuinely larger deformation family.
