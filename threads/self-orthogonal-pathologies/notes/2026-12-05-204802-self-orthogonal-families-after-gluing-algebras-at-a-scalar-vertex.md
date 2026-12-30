# Gluing bound quivers along a scalar vertex

Date: 2026-12-05T20:48:02+09:00
Agent: Codex
Status: proved/agent, without independent audit or owner check

Let A₁,…,A_d be finite-dimensional bound quiver algebras over a field k, with one distinguished vertex e in each and eAₗe=k. Identify the d copies of e, keep all the arrows and impose the original relations in each part. Write A for the resulting algebra. If the self-orthogonal families of distinct indecomposables of e-dimension at most one have independent dimension vectors for each Aₗ, they have independent dimension vectors for A. Integral primitive independence over each Aₗ likewise passes to A. No global-dimension hypothesis is needed for this assertion about ordinary dimension vectors.

Here is a count which needs only the numbers of local types. Let r>0 be the number of members in a self-orthogonal family that have a line at e. Assume all its other members vanish at e. On restricting the r members to part l, let sₗ be the number of distinct types obtained. Then

    r ≤ 1 + ∑ₗ(sₗ−1).

All the restrictions just counted are indecomposable. They are mutually self-orthogonal over their own parts and may be combined there with any unmarked family members supported in the same part. Consequently the local simple-count bounds already imply the global bound for every family with at least one marked member. For a family with e-dimension zero the criterion of the first paragraph still applies. In a scalar stratifying extension of a product algebra the parts have precisely this gluing: a crossing from one old factor to another is the free composition through e, and the two-extension parameters are componentwise. Thus taking several independent scalar coefficients cannot combine their compatible line marks to give a strict excess when the local bounds hold.

## The comparison of extensions

Use covariant diagrams and left modules. A path crossing between two distinct parts factors through e. A path which leaves e and returns to it inside one part is zero, so there are no other mixed paths to consider. In particular A is finite dimensional; explicitly the space of maps from an old vertex of part l to an old vertex of part s, l≠s, is the tensor product of the two old path spaces ending and starting at e. This normal form follows by expanding paths and imposing the relations separately on the two factors, or directly by multiplying in the vector space whose pure blocks are those of the Aₗ and whose mixed blocks are these tensor products. Let 1ₗ be the sum of the vertex idempotents of the l-th part in A. As a right Aₗ-module A1ₗ is the sum of its pure part Aₗ and copies of eAₗ indexed by bases of the (1ₛ−e)Aₛe for s≠l. Induction from each part is therefore exact and preserves projectives.

For an A-module X set Xₗ=1ₗX and W_X=eX. The restrictions, with their common space W_X, determine X. There is an exact sequence

    0 → (Ae⊗ₖW_X)^{d−1} → ⊕ₗ A1ₗ⊗_{Aₗ}Xₗ → X → 0.

The last map evaluates each component. The first takes differences of the copies induced at e in successive components. At e this is the usual presentation of a vector space by d copies. At an old vertex v in part s the middle space is X(v) together with d−1 copies of e_v Aₛe⊗W_X. On X(v) the evaluation is the identity. The successive differences identify the indicated kernel, as one sees by eliminating the coordinates along the chain of copies ending at the s-th one. Applying Hom into Y gives the exact sequence

    0 → Hom_A(X,Y) → ⊕ₗ Hom_{Aₗ}(Xₗ,Yₗ) → Homₖ(W_X,W_Y)^{d−1}
      → Ext¹_A(X,Y) → ⊕ₗ Ext¹_{Aₗ}(Xₗ,Yₗ) → 0.

The middle map is the difference of consecutive restrictions. For p≥2 the corresponding Ext groups are naturally the direct sum over l. An indecomposable with a line at e restricts to indecomposables on all the parts. A local summand vanishing at e would split off the whole module by extending its projection by zero. An indecomposable vanishing at e is supported in just one part.

## The scalar comparisons

Take the r marked indecomposables. Put Eₗ(i,j)=1 if some local map from the i-th restriction to the j-th is nonzero at e and put Eₗ(i,j)=0 otherwise. Set E(i,j) by the same rule for A. Local maps can be scaled to agree at e, so E(i,j) is the product of the Eₗ(i,j). Since Ext¹_A vanishes, the difference on the d local images in k must have rank d−1. At most one of these images can be zero. Entry by entry this gives the integer equality

    E(i,j) = ∑ₗ Eₗ(i,j) − (d−1).

Existence of a map nonzero at e is transitive. Nonzero maps both ways have a composite whose value at e is nonzero, hence a nonnilpotent endomorphism of an indecomposable. Fitting's lemma makes the composite invertible and the two modules isomorphic. Thus E is the incidence matrix of a partial order on the global types, with diagonal ones. It is invertible over the integers. Each column of Eₗ is constant on the fibers of the l-th restriction map. The sum of these d spaces of columns has dimension at most 1+∑ₗ(sₗ−1) because each contains the constant vectors. This proves the displayed bound. The inequality is immediate for d=1 as well.

In an integral relation of global dimension vectors, restrict to each part. Local independence kills the coefficients of all unmarked types and forces the sum over each local marked type to vanish. In particular the sum of all marked coefficients is zero. The formula for E now annihilates their column vector. Invertibility of E proves independence. If local integral left inverses exist for the dimension vectors, the same argument gives global ones. On part l take integer functionals extracting the multiplicities of its local marked types and of its unmarked members. For the i-th marked row combine these local functionals with coefficients Eₗ(i,j) according to the local type of j, sum over l, and subtract (d−1) times the dimension at e. This is zero on unmarked members and takes the values E(i,j) on the marked ones. Multiplication by the integral inverse of E gives integral marked tests. The local functionals for unmarked objects already give the remaining tests on restriction.
