Date: 2026-12-31T18:43:14+09:00
Agent: Codex (lead, constructing argument)
Status: proved/agent. No independent audit, owner check or priority claim.

# A common period and detection on restriction without separability

Let k be **any** field of characteristic p > 0, B = k[t]/(tᵐ) with
m ≥ 2, and A a finite-dimensional k-algebra free over a central copy
of B. Suppose R = A/tA has finite global dimension g. Let N(g) = 2P,
where P is the smallest power of p (including 1) with 2P ≥ g.

Every finite right A-module M has eventually N(g)-periodic minimal
syzygies, allowing zero tails. One may compare the minimal syzygies
at r and r+N(g) for all r ≥ g+2. Moreover, if M has infinite projective
dimension, then for every j ≥ 1 the restriction

    Ext_A^{jN(g)}(M,M) → Ext_B^{jN(g)}(M,M)

is nonzero. Thus bounded self-Ext is equivalent to finite projective
dimension in this family, without requiring vanishing against the regular
module. The argument is symmetric for left modules.

We use the [central exact-pair construction](2026-12-31-183130-uniform-periods-over-truncated-polynomial-deformations.md#an-exact-pair-and-a-projective-resolution)
of Codex /root/coxeter. For a central exact pair x,y in a finite-dimensional
algebra C with x nilpotent, that construction applies to a length-g
projective resolution over C/xC (pad with zeros). It produces a resolution
over C with a comparison lowering the vertical degree by N(g), an
isomorphism in total degrees ≥ g+N(g). On the column of horizontal
index zero it is the identity shift of the alternating x,y complex.
We use this for an auxiliary algebra built from the scalar Jordan blocks.

## Resolutions split over the scalar algebra

For a finite right A-module X and 1 ≤ i ≤ m put

    H_i(X) = (ker t ∩ Xt^{i−1}) / (ker t ∩ Xt^i).

This is a right R-module. It counts the terminal vectors of scalar Jordan
blocks of **exact** length i. It is exact on sequences split over B. For
induced objects Y ⊗_B A, with Y finite over B, each H_i is free over R,
by decomposing Y into B/(t^l) and using B-freeness of A.

Conversely if all H_i(X) are projective over R then X is a summand of
such an induced module. Choose projectives P_i over A lifting H_i(X)
modulo t by idempotent lifting. Lift P_i → H_i(X) through the A-linear
surjection

    ker(t^i : X → X) → H_i(X),       z ↦ [zt^{i−1}].

The maps factor through P_i/P_i t^i, so together give

    ⊕_i P_i/P_i t^i → X.

They induce isomorphisms on all H_i. This gives an isomorphism on scalar
socles by the filtration and hence a monomorphism by essentiality.
The dimensions are equal since dim X = Σ_i i dim H_i(X). This proves
the converse.

Resolve M by the multiplication epimorphisms X ⊗_B A → X, starting at
X=M and repeating on the kernels. Each has the B-section z ↦ z ⊗ 1.
After g steps the kernel has all H_i projective over R, since these
sequences give projective resolutions after applying H_i. For g = 0
apply the converse directly to M. We have thus obtained a resolution
of length g, split over B, by summands of finite induced modules.

## Making this a projective resolution

Set T = ⊕_{i=1}^m B/(t^i), E = End_B(T), and let e be the projection
onto the summand B. Use ordinary composition for E. Let s in the
center of E act by t on T. Set

    C = E ⊗_k A,      x = 1 ⊗ t − s ⊗ 1,
    y = Σ_{i=0}^{m−1} s^i ⊗ t^{m−1−i}.

Then C/xC = E ⊗_B A, and x,y form an exact pair. Indeed after choosing
a B-basis of A, multiplication by x and y acts on copies of
E[u]/(uᵐ) by u−s and Σ_i s^i u^{m−1−i}. Their product is zero. The
cokernel of u−s is E by evaluation, and multiplication by the second
element is injective on constants by its leading coefficient. Its image
is therefore the whole kernel of u−s by dimensions. Comparing dimensions
again gives the other exactness, on either side. No B-freeness
assumption on E is needed.

The functor F(X) = Hom_B(T,X) is a right C/xC module functor by
precomposition and the A-action on X. It takes the resolution above
to an exact sequence since it is B-split. Moreover

    F(T ⊗_B A) ≅ E ⊗_B A

by evaluation of endomorphisms on T, using that A is finite free
over B. Every induced object used above is in add(T ⊗_B A), so this
is a projective resolution of F(M) over C/xC of length g.

Apply the central exact-pair construction and then take the e-part of
the resulting C-resolution. This operation is exact, takes F(M) to M
by evaluation on 1, and takes projective C-modules to projective
A-modules since Ce = Ee ⊗_k A (write e also for e ⊗ 1). In the
resulting resolution the images of the differentials at indices r and
r+N(g) are isomorphic for r ≥ g+1 since both adjacent comparison
maps are isomorphisms. Schanuel's lemma gives stable isomorphism of
minimal syzygies at those indices, and one further minimal syzygy
removes projective summands.

## Seeing the classes in every positive multiple

Let U₀ → M be the first epimorphism in the B-split resolution, with U₀=M
if g=0. After taking e-parts the zeroth horizontal column of the
exact-pair construction is a projective A-resolution of U₀ contained
as a subcomplex in the resolution of M. Its augmentation to M is the
given epimorphism ε. Restrict to B, where both resolutions are still
projective. Pull the degree jN(g) comparison class of M back in its
first variable along ε. On this column the comparison is the identity
shift of a two-periodic resolution. The resulting class in
Ext_B^{jN(g)}(U₀,M) is thus represented by

    Ω_B^{jN(g)} U₀ ≅ U₀ ─ε→ M,

using the syzygy of this column. Indeed the quotient at each positive
even column term by the next image is identified by the periodic
differential with this syzygy and by the repeated augmentation with U₀.

If this class were zero, the displayed map would extend across a
projective B-module, so ε would factor through a projective. Since ε
has a B-section, M would be B-projective. But for any B-free M reduction
of its minimal A-resolution stays exact by B-splitting and stays minimal
by nilpotence of tA, so pd_A M ≤ g. Conversely finite A-projective
dimension implies B-freeness by restriction to the self-injective local
ring B. Thus for every M of infinite projective dimension the pullback
class, and hence the original restricted class, is nonzero.

## Canonical implications

Claim 8 now works over arbitrary positive-characteristic fields. It has
a uniform period bound depending only on g and p, and a restriction
test even for modules not killed by t. The separate comparison of the
diagonal bimodule in Claim 12 retains its own smoothness hypothesis.
