# Exact special approximations with one inseparable generator per center

Date: 2026-12-30T14:19:58+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

Let k be a field of characteristic p>0. For a finite-dimensional
k-algebra R, let F run through the centers of the division algebras
of its simple modules. Assume

    [F : k Fᵖ] ≤ p   for every such F.                              (1)

This holds if [k : kᵖ] ≤ p, since [F : Fᵖ] = [k : kᵖ] in that case.
It allows an arbitrary finite number of centers, with possibly
different inseparable generators and exponents.

**Theorem.** For a contravariantly finite resolving subcategory C
of finite left R-modules, put V = C^{⊥>0}. There is a subfield
k₀ ⊆ k with k/k₀ finite purely inseparable, and a natural short
exact sequence of exact k₀-linear functors

    0 → G → H → Id → 0,        H(X) ∈ C,    G(X) ∈ V.

The sequences on simples can be taken minimal. The dual assertion
holds for special V-preenvelopes, with a common k₀ for the two
constructions.

The field in the theorem matters. In particular a k₀-linear lift
need not give a k-linear splitting of the endomorphisms of the
simples. We prove the result by a simultaneous choice of scalars
and an equivariant comparison of radical sequences.

## Choosing a common subfield

Call a set a p-basis of a field K if the finite monomials with each
exponent less than p form a basis of K over Kᵖ. Such a set exists
by taking a maximal set with those monomials independent. Adjoining
one more generator outside the resulting field would have degree p.
For a p-basis the corresponding monomials with exponents less than
pⁿ form a basis over K^{pⁿ} by iterating Frobenius.

If all the degrees in (1) are one, every F/k is separable. Indeed
F = k Fᵖ then implies F = k F^{pⁿ} for all n, and sufficiently high
p-powers of a finite list of field generators are separable over k.
Here the [separable lifting theorem](2026-12-27-215740-lifting-exact-approximations-over-separable-quotients.md)
already applies. We treat the remaining case.

There is a set B ⊆ k and, for each F, an element t_F ∈ F such that
B together with t_F is a p-basis of F. We can require the same
for k by including it in the finite list. In the statement about
p-bases each of the added elements is outside B.

To see this, start with a p-basis of k. Take a finite subset D
large enough that for each F

    [Fᵖ(D) : kᵖ(D)] = [k Fᵖ : k].

This equality holds eventually since a finite basis of Fᵖ over kᵖ
spans after adjoining any subset of the p-basis, and the relations
giving the final rank use only finitely many elements. Consequently
the remaining basis elements stay p-independent over Fᵖ(D), meaning
their p-monomials stay linearly independent. This follows by comparing
degrees on adjoining any finite subset of them to both fields.
If d=|D|, we also have

    [Fᵖ(D) : Fᵖ] = pᵈ / [F : k Fᵖ],

by [Fᵖ : kᵖ] = [F : k]. In particular d≥1. Choose d−1 linear
combinations of D with coefficients in kᵖ which are p-independent
in every F. For each F a choice among D itself is possible by
adjoining independent generators successively. A nonzero maximal
minor of the monomials of the combinations in an Fᵖ-basis of Fᵖ(D)
is a polynomial condition on the coefficients. The finitely many
nonvanishings hold simultaneously for some choice over kᵖ since k
is infinite. For example, place the finitely many extensions in an
algebraic closure and take the product of the nonzero polynomials.

Use these combinations and all remaining members of the original
basis outside D as B. Over Fᵖ(B) the field k Fᵖ has degree
p/[F : k Fᵖ], hence [F : Fᵖ(B)] = p. This gives t_F as asserted.
Put

    k(n) = k^{pⁿ}(B)     for n≥0.

These fields decrease, k(0)=k and [k : k(n)]=pⁿ.

## Sections after reducing the scalars

Let Δ be one of the division algebras, with center F. For any
surjective unital k(n)-algebra map E → Δ with nilpotent kernel I,
there is a unital algebra section linear over k(m) for some m≥n.
The structure on Δ here is the original one restricted to k(n).
No finiteness of E is needed.

It suffices to handle I²=0. For a general nilpotent kernel, lift
through successive powers of I, pulling each square-zero extension
back along the preceding section over the current smaller field.

The field F is finite over k(n). For a sufficiently large a the field
L = k(n) F^{pᵃ} is separable over k(n). Lift L to E by the nilpotent
kernel splitting argument for separable algebras in the
[separable lifting theorem](2026-12-27-215740-lifting-exact-approximations-over-separable-quotients.md).
The centralizer of the lift maps onto Δ by averaging over L. Choose
u in that centralizer lifting t = t_F. In E the two elements u^{pᵃ}
and the chosen lift of t^{pᵃ} commute and differ by an element of I.
Their pᵇ-th powers agree once I^{pᵇ}=0. Choose m≥max(n,a+b).

The field F^{pᵐ}(B) is contained in L and contains k(m). By the
p-basis calculation, F is generated over F^{pᵐ}(B) by t with the
single defining relation given by its pᵐ-th power. Thus u extends
the chosen lift of F^{pᵐ}(B) to a lift of F. This need not preserve
the chosen lift of all of L. The calculation holds for every choice
of u in the indicated centralizer.

We must still arrange that the centralizer of the lifted F maps
onto Δ. Write E' for the centralizer of L and I'=E'∩I. Since
(I')²=0, I' is a Δ-bimodule. On

    N = I' / [u,I']

the F-actions agree. Indeed the commutator on I' is multiplication
by t on the left minus multiplication by t on the right, hence is
a bimodule map, and L already acts centrally. Together L and t
generate F. The map sending d in Δ to the class of [u,d'] for any
lift d' in E' is a well-defined derivation Δ→N. It vanishes on L
and t, so is F-linear. It is inner since Δ is central simple over F.
Explicitly, for a separability element Σ xᵢ ⊗ yᵢ over F and derivation
δ, let v=Σ xᵢ δ(yᵢ). Then δ(d)=dv−vd by the derivation rule.
Replace u by u plus a lift of v to I'. The derivation is now zero
and [u,I'] has not changed. Thus each d' can be corrected in I'
to commute with u, hence with the lifted F. Split the resulting
surjection of F-algebras onto Δ by separability of Δ over F.
This proves the assertion about sections.

## A comparison compatible with division algebras

Let q be a full exact k-linear functor between k-linear exact
categories, inducing bijections on Ext¹. Its kernel ideal has the
following lifting property. If Y → Z is a deflation and a map X → Z
is killed by q, it lifts to a map X → Y killed by q. In fact the
pullback of the deflation splits by injectivity on Ext¹. The image
of any lift under q factors through the image of the kernel, so
fullness lets us subtract a map through that kernel.

We show that the identity functor on mod R, or more generally an
exact k-linear functor Ψ from mod R to the target of q, lifts along
q to an exact k(n)-linear functor for some n under the following
condition. At each simple S we are given a lift with its
identification under q and an action of End(S) over some k(n)
lifting the Ψ-action. These actions can be retained. For a
Hom-finite idempotent complete source of q, existence of object
lifts alone suffices after discarding summands sent to zero.
Indeed the kernel of the endomorphism surjection on such a reduced
lift lies in the radical by the Fitting argument in the separable
lifting theorem. Pull back along the action on ΨS and use the
sections just constructed. For ΨS=0 take the zero lift.
Since there are finitely many representatives, a single n suffices.

Use finite left modules. The semisimple case follows by matrices
with the prescribed actions. Otherwise let J=rad R, let I be its
last nonzero power, and write H for the lift on modules over R/I
given by induction. For each projective representative P with top
S choose an action of Δ=End(S) on P by splitting End(P)→Δ using
the sections above. Increase n to accommodate these choices and H.
Write P₀=P/IP. As in the
[radical construction](2026-12-27-122537-lifting-by-the-radicals-of-projectives.md)
choose the diagram of conflations lifting the corresponding diagram
under Ψ, with the right arrow the identity.

    H(JP)     ↪ LP     ↠ H(S)
      ↓         ↓ π        ‖
    H(JP/IP)  ↪ H(P₀)  ↠ H(S)

In detail, lift the upper class by surjectivity on Ext¹ and identify
its pushout with the lower class by injectivity. Correct π over q
by a map from H(S) to H(JP/IP) using fullness.

Consider the k(n)-algebra of pairs (d,f) with d in Δ and f in
End(LP) acting on the ends by d, inducing Ψ(d acting on P) under
q and intertwining π with the action of d on H(P₀). Its projection
to Δ has square-zero kernel since every map in the kernel factors
through the upper deflation and inflation. It is onto. First choose
a middle map inducing the required ends, by comparing pushout and
pullback classes under q and using injectivity on Ext¹. Adjust its
image under q by fullness, again using a map through the two ends
of the row. Its discrepancy on π now factors by a map H(S)→H(JP/IP)
killed by q. Lift the latter through H(JP)→H(JP/IP) by the kernel
ideal property, and correct the middle map without changing its
image under q. This proves surjectivity, including the compatibility
with π. We can therefore choose a section after increasing n, without
any averaging on the comparison π.

For a radical map P→Q use the composite

    LP → H(P₀) → H(JQ) → LQ.

The middle map exists since the radical map kills IP. Composition
of two such maps works by the left square, and mixed composites
with the division algebra actions work by the chosen compatibility.
Every endomorphism of P is the sum of a chosen coefficient and
a radical map. We thus get a k(n)-linear lift on the projectives
with both the radical inclusions and π natural.

From this point the [pushout proof](2026-12-28-085656-lifting-by-pushouts-of-radical-sequences.md#radical-sequences-throughout-the-lifting-theorem)
applies. For a projective cover P→M push the upper row out along
H(JP)→H(JM). Morphisms are induced by lifting to covers and the
radical formula kills the ambiguity. On modules killed by I the
comparison π recovers H. Every radical sequence is taken to a
conflation, hence the resulting lift is exact by the criterion in
that proof. Only finitely many changes of n were made. This proves
the assertion about exact lifts.

## Application and limits

Take the category of special precovers with the projection to their
targets. Its fullness and Ext¹ comparison are proved in the
[approximation criterion](2026-12-27-215740-lifting-exact-approximations-over-separable-quotients.md#special-approximations).
Minimal special precovers on simples have no summands over zero.
The preceding construction therefore applies and proves the theorem.
Dualizing both module categories gives the assertion for preenvelopes.
The same result holds for the intrinsic category of
[presentations](2026-12-27-115259-projective-presentations-of-left-exact-functors.md)
in the Hom-finite idempotent complete setting, with (1) imposed on
the algebra of the source module category.

## Canonical implications

The exact special approximation step now applies after a finite
purely inseparable restriction of scalars under (1), in particular
over every field with a one-element p-basis. This does not establish
the trace comparison. For example a division field F inseparable
over k stays inseparable over any of the smaller fields k(n). Even
the identity bimodule of F is then projective on each side without
being projective over F ⊗_{k(n)} F. Thus the projective-bimodule
factorizations used in the split counting argument require further
work.
