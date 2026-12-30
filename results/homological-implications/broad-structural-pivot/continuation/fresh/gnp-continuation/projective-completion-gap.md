# Projective-completion route: the required comparison is missing

Author: `/root/fresh_candidates`, bounded constructing pass. No conjecture
resolution, enlargement theorem, or independent proof audit is claimed.

The supplied input is the other constructing agent's dimension-shifting
argument under enough projective objects and the normalization in GNP5.40.
This pass concerns only the attempted reduction to that setting.

## What would suffice

For C of positive global dimension n, one would need an extriangulated
embedding i:C→D with all of the following properties:

1. D has the projective or injective objects needed by the supplied
   dimension-shifting argument.
2. D has positive global dimension at most n.
3. Restriction identifies its canonical nonnegative extension functors
   with those of C, including the connecting maps.
4. The restriction of the normalized terminal extension of D maps
   **surjectively** to the terminal extension of C in the negative degrees
   in question, or there is a separately constructed injective comparison
   in the opposite direction.

Conditions 1–3 would make the restriction E_D|C a full delta-extension of
the prescribed positive part of C. Terminality then gives only

    E_D|C → E_C.

Vanishing of its source does not imply vanishing of its target without
condition 4. An elementwise version would suffice: for the proposed
nonzero class x∈E_C⁻ᵐ(X,Y), it is enough to prove that x lies in the image
of this comparison for an enlargement tailored to x. No such lifting
theorem has been established here.

## Universal dominant extensions use products

Suppose temporarily that an enlargement has products of the original
objects and realizes compatible products and pullbacks of conflations.
For a fixed C₀∈C, choose one extension

    δ_j∈E¹(C₀,A_j)

for each element and target needed to generate E¹(C₀,−). To form a
dominant extension from all these data, the desired kernel object is

    A=∏_j A_j,

and one needs a class δ∈E¹(C₀,A) whose projection to each A_j is δ_j.
Projections then supply the maps out of A that recover the individual
classes. A coproduct does not supply an arbitrary simultaneous family in
E¹(C₀,⊕_j A_j); it therefore does not give this universal extension by
formal additivity alone.

Even if the product construction works for all *old* targets, it only
produces a deflation projective against those targets. Dominance against
the new product objects and all subsequent extension objects still needs
a proof. Iterating the construction has no established bound or
positive-extension preservation statement in this pass.

The exact old-category criterion is already in the GNP source:
`LemProjDefl`, lines 1473–1488, identifies existence of a projective
deflation onto C₀ with finite generation of E¹(C₀,−). Thus a finite family
of extension classes gives a genuinely dominant extension only when it
generates that entire functor. A finite list of targets by itself is not
sufficient.

## Ind/Pro extension of the delta-functor also needs proof

Extending a bifunctor by an Ind or Pro construction introduces an inverse
limit in one variable. Inverse limits are not exact even over a field.
For example, the compatible short exact sequences

    0 → tⁿk[t] → k[t] → k[t]/(tⁿ) → 0

have inverse transitions given by inclusions, identities, and quotient
maps. Their inverse limits are

    0 → 0 → k[t] → k[[t]],

and the final map is not surjective. Thus taking such limits of long exact
delta-sequences is not a proof of delta-exactness. A derived-limit repair
would require controlling the extra cohomology and cannot simply be
assumed to preserve the positive global-dimension bound n.

This example does not refute an Ind-completion theorem for a special
extriangulated category; special finiteness or splitting properties could
repair the problem. It identifies the exact step missing from the formal
completion proposal. No specific enlarged extriangulated category with
the four required properties was constructed.

## Outcome

The completion route remains open at two substantive requirements:
preserving positive dimension, and lifting the given negative class across
the terminal comparison. An ambient stable hull supplies neither
requirement by its embedding property alone. Enough projective morphisms
against a finite collection of old objects is also insufficient.

This pass stops at those gaps. It neither rechecks the supplied
dimension-shifting theorem nor repeats the tensor-convolution route. No
computation, data output, canonical edit, commit, or manuscript edit was
made.
