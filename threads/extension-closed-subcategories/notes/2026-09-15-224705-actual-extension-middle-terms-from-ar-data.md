# Actual extension middle terms from AR data

Date: 2026-09-15T22:47:05+09:00
Agent: /root
Status: proved/agent for the algorithm and field obstruction below;
general fixed-field reconstruction remains open here.

We ask for all isomorphism classes E in `0→U→E→V→0`, for prescribed
indecomposable U,V, from the marked AR translation quiver. This retains the
order of the end terms and is stronger than computing their additive
extension closure. It does not ask to list extension classes with chosen
end identifications, which can form an infinite parameter space.

## A finite algorithm under the mesh-category hypothesis

Fix k finite, or algebraically closed of specified characteristic. Assume
A is representation-finite and split over k, and mod A is equivalent,
respecting vertex labels, to the additive hull of the ordinary split mesh
category k(Γ) of its marked AR quiver. This is a hypothesis, not a
consequence of being a finite τ-category.

Put `h_X(T)=dim_k Hom(T,X)` and let H have columns h_X. Radical-layer
ladders compute H. The mesh identities give `HB=I`, where the X-column
of B is `e_X−[θX]+[τX]`, including projective columns with τX=0.
Thus H is invertible and a module's Hom vector determines its multiplicities.

Enumerate E=⊕X X^m_X with `h_E(P)=h_U(P)+h_V(P)` at every projective
vertex P. This is finite: `λ_X=Σ_P h_X(P)>0`, and
`Σ_X λ_X m_X=λ_U+λ_V`. These are composition-factor bounds.

For each E compute a basis b₁,…,b_s of k(Γ)(E,V), and write
`f(x)=Σ_j x_j b_j`. Path concatenation modulo mesh relations computes the
matrix L_T(x) of postcomposition `Hom(T,E)→Hom(T,V)` for each indecomposable
T. Its entries are linear forms in x. Retain E exactly when

```text
rank L_T(x) = h_E(T)−h_U(T)       for every indecomposable T           (1)
```

has a solution over k. An out-of-range rank rejects the candidate. Over
finite k enumerate x. Over algebraically closed k use vanishing of the
(r+1)-minors and nonvanishing of some r-minor for rank r. Rank zero
requires only vanishing. This gives a finite disjunction of polynomial
ideal feasibility tests, with coefficients in the prime field. All mesh
path spaces are finite-dimensional under the hypothesis, so the procedure
terminates.

**Proof.** Every required exact sequence satisfies (1) by left exactness
of Hom(T,−). Conversely, a solution is surjective on Hom(P,−) at all
projectives by the candidate equalities, hence f is an epimorphism.
Its kernel K has `h_K=h_U` by (1). Invertibility of H implies K≅U.

The input is Γ and k under the stated mesh-category hypothesis. No
presentation of A or module matrices are input. This is a finite algorithm
through mesh composition and ranks, not a new integer-only ladder recursion
or an algorithm for solving separating-weight inequalities.

## The field cannot be omitted: D₄

Consider representations of `1→0←2, 3→0`. Let U=S₀, the simple
projective at 0. Let V have k at every vertex with all arrows the identity;
it is the indecomposable injective at 0. Let E have k² at 0 and k at each
leaf, with arrow images `k(1,0), k(0,1), k(1,1)`.

An endomorphism of E preserves those three lines, so is scalar on k²,
with the same scalar at all leaves. Thus End(E)=k. A subrepresentation
isomorphic to U is a line L⊂k². Its quotient is V exactly when L differs
from the three displayed lines. Therefore

```text
0→U→E→V→0 exists over k  ⇔  P¹(k) has more than three points.
```

Over F_q there are exactly q−2 such submodules. The sequence fails over
F₂ and exists over F₄, in the same characteristic. Reversing the end terms
does not help: a map V→E sends its central space into all three lines,
whose intersection is zero, and consequently Hom(V,E)=0.

The split Dynkin D₄ AR translation graph, identified by positive-root
dimension vectors and including projective/injective marks, is independent
of these fields by the split Dynkin classification. Hence that graph without
the field does not determine actual middle terms. This is not a
counterexample over one fixed algebraically closed field.

This is the q=2 specialization of Bongartz's finite-field warning after
Theorem 4.5 in *On degenerations and extensions of finite dimensional
modules*, Advances in Mathematics 121 (1996), 245–287, p. 263,
DOI `10.1006/aima.1996.0053`. Local derivative:
`references/derived/text/bongartz-degenerations-extensions.txt`, lines
939–947. The proof above supplies the explicit specialization; no novelty
is claimed. The general star in the warning need not be Dynkin, but this
specialization is.

In the preserved D₄/F₂ fixture U,V,E have indices 1,5,8 and dimension
vectors `[0,1,0,0]`, `[1,1,1,1]`, `[1,2,1,1]`. E passes the previous
Hom-hammock test but is not an extension of the pair in either orientation.
Claim 4 asserts valid closure implications, so it is unaffected. This
obstruction is proved deductively and does not depend on a new computation.

## TAU4 and the remaining gap

Checked source: Iyama, *The relationship between homological properties and
representation theoretic realization of artin algebras*,
[arXiv math/0307392v1](https://arxiv.org/abs/math/0307392v1), Transactions
of the AMS 357 (2005), 709–734. Local source:
`references/items/arxiv/math0307392v1/source/TAU4new.tex`.

The relevant checked statements are §1.3 on weak kernels and τ-sequences
(lines 382–401), §1.3.2(3) on mesh categories of τ-species and completely
graded categories (line 412), §1.3.3 on radical ladders (lines 415–422),
§1.4 on Nakayama pairs (lines 424–445), and §5.3 on rejection recursions
(lines 1300–1329). A τ-species is a modulated translation quiver; its
mesh-category statement is not an equivalence for every category with a
given unmodulated AR graph. None of these checked results supplies all
simultaneous ranks (1) from that graph alone.

The previous layered-mesh proof for minimal approximation weak kernels
does not close this gap. Its Hom isomorphism sums over distinct copies of
a source vertex. A general map into a fixed target can have components
starting at different layers. The proof handles the approximation constructed
upstairs, but does not show that every map E→V is isomorphic to the image
of an upstairs map with source folding to E rather than to additional
copies of its summands. A further lifting or rank-realization argument is
needed for arbitrary-map enumeration.

## Canonical implications

The closure claims are unchanged. Their pair tables cannot be called exact
extension tables in full Artin scope. We have a finite mesh-composition
algorithm under a fixed-field standardness hypothesis and an obstruction to
omitting the field. Exact middle-term reconstruction for general finite
categories over a fixed algebraically closed field remains unresolved here.
