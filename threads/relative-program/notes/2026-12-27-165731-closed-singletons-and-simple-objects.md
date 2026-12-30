# Closed singletons and simple objects

Date: 2026-12-27T16:57:31+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

## The size-one coefficient

Let E be an essentially small idempotent-complete extriangulated category,
linear and Hom-finite as an additive category over a commutative Artinian
ring. In particular it is Krull–Schmidt and the radical of each endomorphism
ring is nilpotent. Neither finite type nor AR duality is needed.

Write S₀ for the objects X admitting an inflation X → 0 and Q₀ for the
objects Y admitting a deflation 0 → Y. These are the smallest inflation-
and deflation-closed subcategories, respectively, by composition. The
[partial suspension](../../extriangulated-triangulated-embedding/notes/2026-09-16-034231-internal-shifts-and-triangulated-core.md#1-the-partial-suspension)
identifies them. Indeed for conflations X → 0 → ΣX the two Hom sequences
give E(X,X′) ≅ 𝔼(ΣX,X′) ≅ E(ΣX,ΣX′), with E denoting morphisms and 𝔼
extensions. Every object of Q₀ occurs as a ΣX.

If S₀ is nonzero, the only possible inflation-closed singleton is S₀ itself,
and it works precisely when it has one indecomposable class. The dual holds
for Q₀. Thus the two size-one counts agree. In this case no object is simple
in the sense of forbidding a conflation with that middle and two nonzero
ends. Add a split conflation M → M → 0 to any nontrivial X → 0 → ΣX.
For example, in [add(k ⊕ k[1]) inside Dᵇ(k)](2026-12-15-234006-equidistribution-in-finite-extriangulated-categories.md#5-what-can-happen-at-size-zero)
the unique closed singletons are add k for inflations and add k[1] for
deflations.

Suppose now S₀ = Q₀ = 0. For M indecomposable the following are equivalent.

1. add M is inflation-closed.
2. add M is deflation-closed.
3. Every conflation A → Mⁿ → B splits for every n ≥ 1.

Here Mⁿ denotes a direct sum of n copies. To see (1) implies (3), write
the inflation as i : Mᵃ → Mⁿ by closure. If it has no left inverse, its
matrix modulo J = rad End(M) has a nonzero right kernel over the residue
division ring. Indeed a left inverse modulo J lifts to a left inverse
since matrices over J form a nilpotent ideal. Lift a nonzero kernel vector
to a split column M → Mᵃ, using a unit entry. Its composite with i is an
inflation f : M → Mⁿ with every entry in J.

Iterate f on every summand. After d steps all entries belong to Jᵈ, so
for large d this gives a zero inflation M → M^(nᵈ). Cancellation gives
M → 0 an inflation, a contradiction. Here we use the idempotent-complete
[cancellation argument](2026-12-15-234006-equidistribution-in-finite-extriangulated-categories.md#2-cancellation-and-projectives).
Thus i splits. Duality gives (2) implies (3), and a split conflation
has both ends in the additive closure of its middle. The zero middle
is covered by hypothesis.

In particular the size-one bijection is the identity in this case.
The two cases also settle size zero, since the zero subcategory is
closed on both sides or on neither.

## Ordinary simplicity in an exact category

Call M simple if it is nonzero and in every conflation A → M → B one
end vanishes. Condition 3 implies simplicity. In a length exact category
under the hypotheses above, condition 3 is equivalent to M being simple
and every composition series of every Mⁿ having only M as factors.

Indeed condition 3 splits off the first factor of any such series,
leaving M^(n−1), and induction applies. Conversely, refine any conflation
with middle Mⁿ using composition series of both ends, pulling back the
series of the quotient. Each factor is M. The first inclusion M → Mⁿ
splits by the radical argument above, which applies to any such inflation
regardless of closure. The quotient is M^(n−1), so induction splits the
whole flag, including the original inclusion. Thus Jordan–Hölder in the
exact category suffices for the proposed equivalence.

## The first failure can occur at any power

Fix r ≥ 2. Over any field k use representations of r parallel arrows
1 → 2, and the two vertex projectives

    X = (0,k),       M = (k,kʳ),      arrow i sends 1 to eᵢ in M.

Define Y by the short exact sequence

    0 → X → Mʳ → Y → 0,

where the components at vertex 2 of the first map are the r basis
vectors, one per copy. Put E = add(X,M,Y). Then E is extension-closed,
has exactly three indecomposables and M is simple. Every conflation
with middle Mⁿ for n < r splits. The displayed sequence breaks both
closure conditions at n = r.

Here are details. For a representation Z with arrow maps aᵢ the sequence
gives

    0 → Hom(Y,Z) → Z₁ʳ → Z₂ → Ext¹(Y,Z) → 0,
                           (zᵢ) ↦ Σ aᵢ zᵢ.

The middle map is an isomorphism for Z = M. For Z = Y it is the quotient
of a space of dimension r² by the displayed line, up to permuting
coordinates. Thus End(Y) = k, Hom(Y,M) = 0, and the only nonzero Ext¹
between the three objects is Ext¹(Y,X) = k. The displayed sequence
generates it. The objects are pairwise nonisomorphic by dimensions.

For arbitrary sums at the ends the extension class is therefore a
scalar matrix between the Y and X multiplicity spaces. Row and column
operations decompose every sequence into copies of the displayed
sequence and split sequences. This proves extension closure and the
assertion about powers by Krull–Schmidt. In particular r = 2 already
gives a simple projective-injective brick M with the two different
factorizations M + M and X + Y for the middle object M².

## Canonical implications

This gives the size-one count independently of the finite-type theorem
and describes the distinction between closure and ordinary exact
simplicity. It leaves the higher finite sizes of the AR question open.
