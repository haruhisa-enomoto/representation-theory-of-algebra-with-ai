# A simple object on the space of presentations

Date: 2027-01-01T02:59:06+09:00
Agent: OpenAI Codex /root/schur with /root
Status: proved/agent. No independent audit or owner check.

This strengthens the [cyclic shift argument](2026-12-31-193031-one-cyclic-shift-for-ranks-and-splitting.md) to one open set for all multiplicities, using [localization](2026-12-29-143329-splitting-all-powers-by-localization-at-the-generic-point.md) on the original arrays.

Let A be finite dimensional over an infinite field k. Allow cokernels of maps between sums of finite left projectives inverted by tensor with a fixed finite right module H, including arbitrary sums as terms. Suppose E = R ⊗ − for a finite right module R detects isomorphisms among these modules. This passes to scalar extension by restriction of scalars. Fix finite left projectives P,Q. Suppose the family d:Pᵐ → Qᵐ has a nonempty open where H inverts d and E(coker d) has dimension m.

For every finite q, on a nonempty open of the full q-fold product, every surjection from a finite mixed sum of these cokernels onto an allowed module splits.

**The symmetry.** Write the q maps as tuples of m by m arrays in a basis of Hom(P,Q). Put s equal to the trace of the first array. This is a free coordinate even when the characteristic divides m. If Hom(P,Q)=0, introduce an independent variable s instead and a dummy m by m array. Work with s nonzero. Conjugate every array by the cyclic permutation B of the m copies with factor s on wrapping around. This automorphism has order m since Bᵐ=s and the diagonal entries cycle. Denote transport of sections by σ, so functions are pulled back by the inverse. The corresponding transport T on the generic modules Nᵢ=coker dᵢ over the function field K is σ-semilinear, with Tᵐ=s.

Each E(Nᵢ) is simple in the abelian category of K-spaces with such an operator. Indeed any T-invariant b-plane in the fixed ambient (R ⊗ Q)ᵐ gives a determinant line. Represent it by a polynomial vector with coprime entries over k(s) in the remaining free coordinates. Transport preserves coprimality since conjugation acts by an affine automorphism over k(s) and B is invertible over k(s). Thus T acts on that vector by a factor c in k(s)*. Now cᵐ=sᵇ, so m divides b. Subtracting dimensions of inverse images proves divisibility in every invariant subquotient. The same argument gives divisibility by m of the generic rank in the family of maps Pᵐ → Qᵐ.

**Use the same symmetry on the bad points.** Work on a stable affine open where the action on points is free, all displayed ranks are constant and each Nᵢ has regular bases. Use a finite intersection of translates to arrange this. If bad points are dense (still dense after adjoining dummy variables), at one point x per bad orbit choose a nonsplit quotient from a power Nₓⁿˣ, where N denotes the sum. Extension by zero handles mixed sums. Remove a maximal summand killed by this map and put it back by the identity onto an additional target summand. The kernel now contains no nonzero source summand. Finite summands are allowed since their minimal presentations are summands of a presentation of the sum, by projective covers. Transport the kernels around each orbit, consistently since Tᵐ is scalar.

Take products over bad x and localize from the coordinate domain to K using evaluation at x. This exact operation gives an equivariant surjection

     N ⊗ D → M,       D = K ⊗ ∏ₓ kⁿˣ,

with nonzero kernel (choose a nonzero vector at each point and use density). M remains allowed by doing the same to its presentations. There are only finitely many projective types and H is finite. The operator on D just permutes factors semilinearly, hence D has a fixed basis. Indeed for any v and t with distinct translates, the invariant sums Σⱼ σʲ(tⁱv), 0≤i<m, span v by Vandermonde.

After E the source is a direct sum of simples using this basis. A maximal independent set of nonzero coordinate images spans the target. The corresponding coordinate subsum thus maps isomorphically before E as well. Some coordinate Nᵢ was omitted since the kernel is nonzero. Subtracting its map to the selected subsum with the same image gives h:Nᵢ→ker having identity at that coordinate.

This is impossible already at the points. The map h is a tuple of maps up to a common denominator, by the finitely many linear equations for maps from a fixed finite basis. The needed multiplicity functional on D can also be represented by tuples of linear forms up to denominators on the finite span of the multiplicity vectors in h. Such forms separate vectors by choosing nonzero evaluations pointwise, hence span the dual on that finite subspace. The composite being identity is a finite list of equalities. Clearing denominators gives a nonzero split summand in the kernel at a bad point, a contradiction.
