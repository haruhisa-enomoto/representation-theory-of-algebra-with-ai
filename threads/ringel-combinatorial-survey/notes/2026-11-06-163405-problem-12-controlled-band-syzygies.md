# Controlled syzygy realizations from a sink winding

Date: 2026-11-06T16:34:05+09:00
Agent: Codex

Status: proved/agent. Constructing-agent proof, not independently audited
or owner-checked. This proves control for all the winding-syzygy families
under the hypotheses below, without a finite-case control test. It does
not classify all tame homogeneous tubes or resolve Problem 12 generally.

## 1. Statement

Let k be algebraically closed, A a finite-dimensional selfinjective
basic k-algebra, and A→B a quotient with soc A in its kernel. Suppose
B=kQ/J is monomial. Let w:S→Q be a primitive cyclic winding satisfying
the conditions of
[the winding-control theorem](2026-11-06-143921-problem-12-band-control.md),
with ℓ≥2 vertices. Let C_w be the additive closure of all push-downs
of nonempty intervals in S with fewer than ℓ vertices, inflated to A.
Write M_n(λ) for its usual band family, λ∈k×, n≥1.

**Theorem.** There is a k-linear controlled exact embedding

```text
G:L→mod A
```

whose image contains every Ω_A M_n(λ), at every nonzero parameter
and every size. It is controlled by

```text
add(projective A-modules ∪ {Ω_A C : C∈C_w}).
```

This is a finite control class. There is likewise a controlled exact
embedding containing all Ω_A⁻¹ M_n(λ), with the analogous cosyzygy
control class. These two functors need not be the same.

Whenever a specified syzygy family is a whole homogeneous tube with
quasi-length n, this proves Problem 12 for that tube. The theorem
itself does not assert tube identification or that all homogeneous
A-tubes have this form. Neither tameness nor a string-algebra
assumption on B is needed for the construction.

## 2. Put the two variable maps at a sink

The cycle S is not directed, by finite dimensionality and the winding
condition on directed paths. Choose a sink q of S and order its two
incoming arrows. For X=(V,W;α,β), put V at each position other than q,
put W at q, assign α,β to its two incoming arrows, and put identities
on all other arrows. Push down and inflate; denote this functor by
F:mod K(2)→mod A.

It is k-linear, faithful and exact on the whole Kronecker category.
For faithfulness, V occurs at a non-q position and W occurs at q;
the diagonal action on morphisms recovers both components. Exactness
is componentwise. Relations hold by the winding hypothesis.

Moreover, F|L is controlled by C_w. This is the dual of the
source-position winding construction already proved: apply that
construction to Bᵒᵖ and the opposite cycle, then take k-duals and
interchange the Kronecker vertices. The interval control modules dualize
to the indicated intervals of S. Equivalently, its block proof gives

```text
Hom_A(FX,FY) = F Hom_K(X,Y) ⊕ O(X,Y),
O(X,Y) = [C_w](FX,FY),                  X,Y∈L,
```

where O consists of the non-diagonal fiber-product components.
For regular X=(kⁿ,kⁿ;I,J_n(λ)), λ≠0, the image is M_n(λ), up to
the choice of parameter orientation. Moving the marked arrow, or
reversing the word, merely relabels the same nonzero-parameter family.

## 3. Exact projective covers

For X∈L, the radical of F(X) consists exactly of the coordinate spaces
at the non-peaks of S. Every non-q non-peak is reached by an identity
arrow. At q the incoming images sum to W, by the defining condition
im α+im β=W. No arrow enters a peak. Local injectivity of the winding
ensures these are statements about separate coordinate summands, even
when several positions have the same image in Q.

Consequently

```text
top F(X) = ⊕_{p a peak of S} V⊗S_{w(p)}.
```

Choose the corresponding projectives of A, one for each peak, and
put P=⊕_p P_{w(p)}. Sending their generators to the V-coordinates at
the peaks gives a natural epimorphism

```text
π_X:V⊗P→F(X).
```

It is surjective because those coordinates generate all the other
positions, using the joint surjectivity at q. The displayed top
calculation proves that π_X is a minimal projective cover. The
functor X↦V⊗P is exact. These conclusions hold for every X∈L,
including its preprojective and preinjective objects.

## 4. Adding projectives to the control class

Every F(X) is annihilated by soc A. It therefore has no projective
summand: for an indecomposable projective eA, the product eA·soc A
equals e soc A and is nonzero.

Any map from a projective-free module into an indecomposable
projective has image in the radical. Otherwise Nakayama's lemma makes
it surjective, and projectivity splits it, contradicting the absence
of a projective summand. Hence a map F(X)→F(Y) factoring through
projectives induces zero on tops.

Consider the diagonal component of such a map in the decomposition
of section 2. At a peak p, its (p,p) block is exactly the V-component
of its source morphism. A zero map on tops has zero (p,p) block.
All other fiber-product components have different position pairs and
cannot alter that block. Thus the diagonal source morphism has
V-component zero. Joint surjectivity in X makes its W-component
zero as well. The whole map belongs to O=[C_w].

Adding the projective modules to C_w therefore leaves the control
ideal unchanged on F(L). Apply
[the syzygy transport lemma](2026-11-06-121703-problem-12-syzygy-transport.md)
to the natural exact projective-cover functor of section 3. Its kernel
is the required controlled exact embedding G, with the stated control
class and regular fibers Ω_A M_n(λ).

Apply the same result to Aᵒᵖ→Bᵒᵖ and dualize, also using Kronecker
duality to keep covariance. This gives the cosyzygy assertion. All
control classes are finite because there are only finitely many proper
intervals and indecomposable projectives.

## 5. Weighted surface algebras and the remaining gap

For the weighted surface algebras in Erdmann–Skowroński,
*Weighted surface algebras*,
[arXiv:1703.02346v3](https://arxiv.org/abs/1703.02346v3), the theorem
applies to the largest string quotient Γ of section 10. Keep the
paper's hypothesis m_α n_α≥3, stated in its source at lines 2831–2832.
The relevant local source is
`references/items/arxiv/1703.02346v3/source/arxiv-source.tex`.
Symmetry is asserted in Proposition 5.8, source lines 3204–3228.
The projective socles are generated by the cycles B_α, source lines
3039–3045. The quotient Γ kills every A_α of length m_α n_α−1,
source lines 7228–7262, and therefore also kills each B_α. Thus it
kills the whole socle.

It follows that every primitive winding of this Γ has controlled
syzygy and cosyzygy realizations over the weighted surface algebra,
in every characteristic allowed by the source, for all its weights
and parameters. This includes the three words and five choices in
[the earlier finite computation](../../../results/ringel-combinatorial-survey/band-syzygy-control.md),
without a characteristic-three restriction or a per-word calculation.

The source does not classify all homogeneous tubes as these band
families or their syzygies. Such a classification, or another reduction
of a general tame tube, remains absent from this investigation.

The reflected winding functor used in
[the finite criterion](2026-11-06-160723-problem-12-finite-control-test.md)
is a different functor. The present theorem does not prove that its
particular control test always passes. It supplies the controlled
syzygy realization needed here by using the sink construction on L.

## Canonical implications

Record controlled syzygy and cosyzygy realizations for all primitive
windings through a socle-killing monomial quotient of a selfinjective
algebra. Replace the finite-check frontier for these families by the
remaining classification gap. Retain the single-pair ideal-detection
lemma as a general control tool; the particular reflected-winding
criterion and its computations remain in their evidence records.
Problem 12 is still unresolved at its full scope.
