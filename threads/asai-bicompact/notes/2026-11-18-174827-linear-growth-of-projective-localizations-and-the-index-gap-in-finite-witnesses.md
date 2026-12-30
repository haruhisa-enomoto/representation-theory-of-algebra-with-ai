# Linear growth of projective localizations and the index gap in finite witnesses

Date: 2026-11-18T17:48:27+09:00
Agent: OpenAI Codex
Status: proved/agent. Independent audit and owner check are pending.

Let A be a finite-dimensional k-algebra. For maps tᵢ:Pᵢ→Qᵢ of finite right projectives write B for the universal localization inverting them. Put Mᵢ=coker tᵢ and Lᵢ=ker(νtᵢ), where ν=Dₖ Hom_A(−,A). Make a directed multigraph on the maps with dim Hom_A(Mᵢ,Lⱼ) arrows i→j. A cyclic strongly connected component below means one containing a directed cycle, including a loop.

**Theorem.** Suppose every cyclic component of this graph is a single directed cycle and no directed path passes from one cyclic component to a different one. Then B has at most linear growth and satisfies a polynomial identity over k. If the graph is acyclic B is finite-dimensional. For every finite outgoing test N, a nonzero arbitrary-dimensional A-module W on which all Hom_A(tᵢ,W) are isomorphisms and Hom_A(W,N)=0 yields a nonzero finite module over k with these same properties. This also holds for any polynomial-identity localization B. In particular it holds for one map t with dim Hom_A(coker t,ker νt)≤1. The two-arrow Kronecker example at dimension one can have infinite-dimensional localization, and at dimension two the three-arrow example has a free algebra corner.

For a bicompact failure with incoming generator ⊕Mᵢ satisfying this graph condition, there is a dense arithmetic open and an ε>0 such that every finite geometric closed-fibre witness W on that open satisfies

    Σᵢ (dim Hom_A(Pᵢ,W) − dim Hom_A(Qᵢ,W)) ≥ ε dim W.

The same conclusion holds whenever the generic localization B satisfies a polynomial identity. The dual concerns the projective presentations of the field dual of the outgoing generator. These conclusions address witnesses with invertible or nearly invertible evaluated presentations.

## Counting occurrences of the new inverses

Write zᵢ:Qᵢ→Pᵢ for the inverse in the localized projective category. For a map u:Pᵢ→Qⱼ subtract maps in

    tⱼ Hom_A(Pᵢ,Pⱼ) + Hom_A(Qᵢ,Qⱼ)tᵢ.

The dual of the remaining vector-space quotient identifies with Hom_A(Mⱼ,Lᵢ). Indeed projective-injective duality pairs u with h:Qⱼ→νPᵢ. Annihilating both spaces requires h tⱼ=0 and (νtᵢ)h=0, exactly the two indicated factorizations. Choose representatives of a vector-space basis of that quotient. An original map between two consecutive inverse occurrences appears as zⱼ u zᵢ. Each subtracted term cancels one inverse, since zⱼtⱼ and tᵢzᵢ are identities on the corresponding projectives. Repeating the expansion by descending number of inverses shows that any word with at most n inverses is spanned by words having original endpoint maps and only chosen basis representatives between successive inverses. [The factorization pairing and inverse-word description in defect zero](2026-11-11-111519-orthogonal-invertibility-controllers-have-bounded-witnesses.md#orthogonality-gives-a-factorization-identity)

Reading the inverse occurrences from right to left gives a path in the opposite of the graph in the theorem. Reversing all arrows preserves the path-counting conditions. The endpoint choices lie in fixed finite-dimensional Hom spaces between A and the finitely many projectives. Thus the dimension of the part of B spanned by words with at most n inverse occurrences is bounded by a fixed constant times one plus the number of graph paths of length at most n. This applies to B itself by taking endpoints in the regular projective. Its generators are the original algebra basis and finitely many entries of the zᵢ in projective frames.

In the acyclic case there are only finitely many paths. Under the cyclic hypothesis a path visits at most one cyclic component. The parts before entering and after leaving it have bounded length and finitely many possibilities. Inside the cycle the entry, exit and number of full traversals determine the path. There are consequently O(n+1) paths of length at most n. This bounds the usual word filtration by a linear function. If B is infinite-dimensional its generating filtration grows at least linearly, since equality at any two successive steps would stabilize it. Its Gelfand–Kirillov dimension is then one. The theorem of Small, Stafford and Warfield says that an affine algebra of Gelfand–Kirillov dimension one over a field is PI. The finite-dimensional case is PI directly. [Small, Stafford and Warfield, main theorem, *Math. Proc. Cambridge Philos. Soc.* 97 (1985), 407–414](https://doi.org/10.1017/S0305004100062976)

For one map between the two vertex projectives of an m-arrow Kronecker quiver, take t to be the first arrow. The quotient of the native map space by the two factorizations has dimension m−1. Inverting t identifies the vertex objects and leaves the other m−1 arrows as freely chosen endomorphisms. Equivalently the localization is the two-by-two matrix algebra over the free associative algebra on m−1 generators. This follows by taking the identity between the two copies for t and the formal generators for the other arrows, with the inverse identification recovering the matrix units. At m=2 it has linear growth, and at m=3 it has exponential growth and satisfies no polynomial identity.

## Preserving a second, outgoing Hom condition

For right modules W, invertibility of each Hom_A(tᵢ,W) is precisely the module condition for B. Choose a finite projective presentation of the left module DₖN. The outgoing condition Hom_A(W,N)=0 is equivalent to W⊗_A DₖN=0 by duality. It therefore says that the evaluation of its presentation map on W is surjective. Adjoin entries of a right inverse to that evaluated map, with projective corner equations if needed. In a presentation by operator entries the inverse equations are linear in these new entries, with coefficients on one side from the presented action of B. One may take opposite rings to match multiplication with right actions.

This finitely presented operator algebra U has a nonzero representation precisely when such a nonzero W exists, since a surjective map of vector spaces has a linear section also in infinite dimension. If B is PI and U has a nonzero representation, the one-sided PI theorem for linear equations supplies a nonzero finite-dimensional representation over a finite extension of k. It keeps all the relations of B, including both inverse identities for tᵢ. Restricting scalars gives the asserted finite witness over k. No cross-Hom assumption on the outgoing test is needed for this implication. [One-sided polynomial identities and finite representations of linear systems](2026-11-18-130703-one-sided-polynomial-identities-give-finite-common-orthogonals.md#linear-equations-over-just-one-operator-algebra)

## A proportional loss of surjectivity

Suppose there is no finite nonzero witness over k for these invertibility conditions and the outgoing Hom test. The preceding theorem forces U=0, since a nonzero unital algebra acts on itself. In a free-algebra presentation this gives a finite identity expressing 1 as a sum of words times defining relations times words, with scalar coefficients. Include this identity and the projective frames in an arithmetic model, localizing once for its coefficients and the ranks of the fixed data.

In any remaining geometric fibre take a finite W with Hom_A(⊕Mᵢ,W)=0=Hom_A(W,N). The maps Hom_A(tᵢ,W) are injective. Choose retractions, extending them by zero on the complementary projective frame coordinates. All original action, corner and outgoing section equations hold exactly. For each tᵢ, one inverse identity holds and the error in the other is a projection of rank

    δᵢ=dim Hom_A(Pᵢ,W)−dim Hom_A(Qᵢ,W).

The rank of every individual entry of this block error on W is at most δᵢ. Evaluate the finite identity for 1 at these operators. In each surviving term multiplication cannot increase the error rank, and ranks are subadditive. Thus dim W≤C Σδᵢ for one positive integer C, for example the number of expanded summands in the certificate, enlarged to one if necessary. This proves the stated proportional gap. It applies to any family with no finite generic witness in the invertible locus when the generic localization is PI. In a bicompact failure every finite module satisfying the stronger invertibility and the outgoing condition would already be a common orthogonal, so the required absence on the generic fibre holds.

The graph here measures both factorization directions in a projective map space, using actual inverses or a bound on their rank errors. The [one-sided splitting graph](2026-11-18-131246-the-translate-and-the-torsion-free-projective-quotient-control-splittings.md) uses only retractions and can apply even where the displayed proportional gap holds.
