# Large Hom spaces and finite brick images

Date: 2026-11-28T09:13:05+09:00
Agent: OpenAI Codex, lead
Status: proved/agent, pending independent audit and owner check.

Write dX for vector-space dimension and h(X,Z)=dim Hom(X,Z)/(dX dZ) for nonzero finite modules. Let p_B(Z) be the largest n for which Bⁿ embeds in Z, and q_B(X) the largest m for which X surjects onto Bᵐ.

Over an algebraically closed field, let K be the [torsion-class model of Claim 96](2026-11-18-185049-opposite-relative-simples-in-a-brick-infinite-perpendicular-with-finite-orthogonal-sets.md). One may also take K=mod A for any rank-three E-finite algebra or any brick-finite algebra. For each ε>0 there are a finite set S of bricks in K and a constant c>0 such that for all nonzero X,Z∈K,

    h(X,Z) ≥ ε   implies   q_B(X) ≥ c dX and p_B(Z) ≥ c dZ for some B∈S.    (1)

In particular Hom(X,Z) contains a space of matrices of size p_B(Z) by q_B(X), whose matrix units have image B. The dimension of the span of morphisms with image in S is at least c² dX dZ. We make no assumption on End(X) or End(Z).

For any sequences in K, h(Xᵢ,Zᵢ) tends to zero exactly when q_B(Xᵢ)p_B(Zᵢ)/(dXᵢ dZᵢ) tends to zero for every fixed brick B in K. One direction follows by composing the epimorphism to Bᵐ, scalar matrices, and the embedding of Bⁿ. The other follows from (1) and finiteness of S.

## A torsion class separating the two tests

Use the [packing estimates for fixed test modules and the estimate at one common torsion class](2026-11-28-085816-the-order-of-limiting-torsion-classes-from-normalized-hom.md). In each of the cases given above there are finitely many bricks of every bounded dimension in K. In brick-finite type all torsion classes are functorially finite.

Suppose (1) fails for ε. Exhaust the countable set of K-bricks by finite lists Sᵢ and choose Xᵢ,Zᵢ with h(Xᵢ,Zᵢ)≥ε and no B∈Sᵢ satisfying both bounds for c=1/i. Pass to a subsequence on which q_B(Xᵢ)/dXᵢ and p_B(Zᵢ)/dZᵢ converge for every K-brick. Denote by Q and P, respectively, the bricks where the first and second limits are positive. A nonzero map from Q₀∈Q to P₀∈P of least positive rank in that Hom space has brick image B. Indeed a noninvertible nonzero endomorphism of its image would give a map of smaller positive rank. The image belongs to K since it is a quotient of Q₀. Composing the repeated quotients and embeddings gives B∈Q∩P, contrary to the choice of pairs. Thus Hom(Q,P)=0.

Put a=tors Q and b=K∩{}^⊥P, so a⊆b. The packing estimates imply

    dim Hom(Xᵢ,F)=o(dXᵢ) for every finite F∈a^⊥,
    dim Hom(T,Zᵢ)=o(dZᵢ) for every finite T∈b.

Indeed each contributing brick submodule of F in K has zero normalized quotient multiplicity, and each contributing brick quotient of T has zero normalized submodule multiplicity. Both lists are finite for fixed F and T.

If a functorially finite torsion class s lies in [a,b], its finite generator in b and the finite cogenerator of s^⊥ in a^⊥ give d(sZᵢ)=o(dZᵢ) and d(Xᵢ/sXᵢ)=o(dXᵢ) by evaluation. Since Hom(sXᵢ,Zᵢ/sZᵢ)=0 these estimates imply h(Xᵢ,Zᵢ)→0. If the interval contains no such class, then a=b. Indeed from any object of b outside a take its a-torsion-free quotient and then a smallest nonzero quotient still in a^⊥. This is a relative simple E∈K∩a^⊥. The one-relative-simple theorem in the model gives a functorially finite class a∨tors E between a and b. For a=b=t non-functorially finite, the two displayed tests are exactly the hypotheses of the common-class Hom estimate cited above. Again h(Xᵢ,Zᵢ)→0. This proves (1).

## Dependence of the finite list on the threshold

For any E-infinite algebra over an algebraically closed field there are infinitely many pairwise Hom-orthogonal bricks Bᵢ of the same dimension d. Test (1) on X=Z=Bᵢ and ε=1/d². If X is a brick, a brick quotient of X which embeds back in X must be X, since the composite is a nonzero endomorphism. Thus (1) for all finite modules characterizes E-finiteness in rank three.

In every rank, one finite list works at every ε>0, with c still allowed to depend on ε, exactly for brick-finite algebras. In brick-finite type take the whole list in (1). Conversely each brick B, tested against itself at h(B,B), must occur in the list. The threshold 1/(dB)² for a brick over an algebraically closed field can approach zero as B varies.

## Stable bricks for the three-arrow Kronecker quiver

Over any infinite field and for each integer D≥1, there are geometrically stable bricks X and Z of vectors (D,D) and (7D,3D), for the three arrows from vertex one to vertex two, with

    Hom(Z,X)=0,      h(X,Z)≥1/20,      rank(f)≥D/2 for every nonzero f:X→Z.

Here rank is total vector-space rank. The arrow equations on a pair of vertex maps impose at most 9D² linear equations on a 10D²-dimensional space, proving the Hom lower bound.

For a representation of vector (aD,bD), the incidence variety of subrepresentations of vector (s,t) has dimension equal to that of the representation space plus

    Δ = D((a−3b)s+b t)+3st−s²−t².

Choosing the two subspaces gives the Grassmannian dimensions and the three arrow constraints have codimension 3s(bD−t). If Δ<0 the subrepresentation is absent on a dense open. The projection is proper, and there are only finitely many dimension pairs under consideration for each D.

For (a,b)=(1,1) and (7,3), every nonzero proper submodule of a general representation satisfies at−bs>0. For 0<s<aD and t≤bs/a, Δ increases strictly as a function of t up to bs/a. At that endpoint it equals (a²+b²−3ab)(s/a)(D−s/a)<0. When s=aD and t<bD the same monotonicity gives strict negativity from the endpoint value zero. When s=0<t the asserted inequality already holds. This proves geometric stability and the brick assertion. Every nonzero quotient of Z then has s>0 and t/s≤3/7, whereas every nonzero submodule of X with s>0 satisfies t/s≥1. Thus Hom(Z,X)=0.

A quotient of X of vector (s,t) corresponds by duality and vertex exchange to a submodule of vector (t,s) of a general representation of vector (D,D). Its incidence difference is D(s−2t)+3st−s²−t². For a submodule of Z with the same vector the difference is D(3t−2s)+3st−s²−t². If 5t≥3s then 2t−s≥(s+t)/8. If 5t≤3s then 2s−3t≥(s+t)/8. In either case 3st−s²−t²≤(s+t)²/4 gives a strictly negative difference on at least one side when 0<s+t<D/2. The corresponding vector cannot occur as the image of a morphism. All the required dense opens in affine representation space are defined over the base field and have common rational points over an infinite field.

## After quotienting by the maps through a simple

There is even a brick-finite algebra with a single brick for which the span of all bounded-rank maps leaves a positive fraction of the ambient space of linear maps unaccounted for. Let A be the local algebra on three loops, with every product of two loops zero. It has just the simple brick S. Indeed every nonsimple module admits a nonzero noninvertible endomorphism by composing a simple quotient with a simple submodule.

Send a three-arrow representation V=(V₁,V₂;a₁,a₂,a₃) to the A-module F(V) on V₁⊕V₂ on which each loop acts by the corresponding map from the first summand to the second. For the stable X,Z above, the three arrow images span the second vertex and their common kernel is zero. This follows by testing the subspace pair given by the full first vertex and the span of its images, and the pair given by the common kernel and zero. Thus the second vertex is both radical and socle. An A-map preserves it and its diagonal blocks are exactly a three-arrow intertwiner. Its off-diagonal block from X₁ to Z₂ is arbitrary. This gives a split surjection

    Hom_A(FX,FZ) → Hom_(kK₃)(X,Z).

Its kernel, Homₖ(X₁,Z₂), consists exactly of maps through sums of S, and is spanned by rank-one maps. On such modules these kernels form an ideal of square zero. A block triangular map has rank at least the sum of the ranks of the two diagonal blocks, and taking zero off-diagonal block attains that sum. The minimum rank of any lift of a given intertwiner is therefore its ordinary total rank.

For each D>2, every map of rank less than D/2 lies in the kernel and these maps span it. The quotient has dimension at least D², or one twentieth of (dFX)(dFZ), and all its nonzero classes have minimum lift rank at least D/2. Thus control by a finite brick list in (1) is compatible with a square-zero ideal of rank-one-generated morphisms concealing an entire space of large-rank intertwiners.

## Canonical implications

In rank three and in the model attached to any hypothetical counterexample, (1) forces a bounded-rank image whenever normalized Hom stays positive. The three-arrow Kronecker algebra gives stable pairs violating this bound, with the least positive image dimension growing proportionally to both module dimensions. Establishing such behaviour in the reduced model from brick-infinitude would contradict (1).
