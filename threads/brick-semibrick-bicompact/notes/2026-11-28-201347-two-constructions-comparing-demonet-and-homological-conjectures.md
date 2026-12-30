# Comparing Démonet with Gorenstein symmetry and the Cartan determinant conjecture

Date: 2026-11-28T20:13:47+09:00
Agent: Codex
Status: proved/agent, pending independent audit and owner check.

Work over k = ℂ. Take A nonzero, finite-dimensional and basic, with n simple modules. Modules are finite-dimensional left modules unless stated otherwise. Write D(A) for the implication from E-finiteness to brick-finiteness. We compare it with two assertions about A. Gorenstein symmetry asks whether the two regular injective dimensions are finite simultaneously. The Cartan determinant conjecture asks whether finite global dimension implies det C(A) = 1, where column i records the composition factors of the i-th indecomposable projective. Both comparisons below preserve connectedness. [Gorenstein symmetry over Artin algebras](../../gorenstein-symmetry-counterexample/LEDGER.md) and [the Cartan determinant conjecture](../../cartan-determinant-proof/LEDGER.md).

## All two-term fans occur with finitistic dimension zero

Put S = A/rad A = kⁿ, take V = Sʳ with r ≥ 2 and give V its A-bimodule structure by multiplication through S on both sides. Form the split square-zero extension

```text
B = A ⋉ V,      (a,v)(b,w) = (ab, aw + vb).
```

Every element of V is central and annihilates rad B. In quiver terms we have added r loops at each vertex and set every product of a new loop with a radical element to zero. The dimension is dim A + rn. Connectedness is preserved because a central idempotent maps to one in A and the kernel is nilpotent.

Inflation identifies the bricks of A and B with their dimension vectors and Hom spaces. Indeed a central nilpotent acts as a nilpotent endomorphism of a brick, hence as zero. Moreover the two algebras have exactly the same two-term silting fan in the common basis of projectives. This is the central radical reduction of Eisele–Janssens–Raedschelders: reduction modulo V preserves the g-vector of each indecomposable two-term presilting complex and gives the bijection on direct sums. In particular D(B) and D(A) are equivalent. [Eisele–Janssens–Raedschelders, principal reduction theorem](https://arxiv.org/abs/1603.04293v1) and [the earlier brick reduction](2026-08-11-123330-central-radical-reduction.md).

**The homological properties of B.** Every finite nonprojective module M satisfies, for q ≥ 2,

```text
dim Ext_B^q(M,B) ≥ (r² − 1) r^(q−2) dim top(Ω_B M).
```

To see this, first take a nonzero module N annihilated by V. If its top has multiplicities mᵢ, its B-projective cover has mᵢ copies of Beᵢ for each i and maps onto N through the A-projective cover. Its kernel has the following decomposition as a B-module.

```text
Ω_B N = Ω_A N ⊕ ⨁_i (Ve_i)^{m_i}.
```

Indeed Ω_A N lies in the radical of the A-projective cover and hence is killed by V. Each Veᵢ consists of r copies of the i-th simple. On each displayed copy of Veᵢ we may choose an arbitrary k-linear map Veᵢ → Veᵢ ⊂ B and extend it by zero on the other summands. This gives r²Σmᵢ independent maps Ω_B N → B. The restriction of a map Beᵢ → B to Veᵢ is scalar multiplication, because it is right multiplication and the radical annihilates V. The restrictions of all maps out of the projective cover therefore meet the displayed space in dimension at most Σmᵢ. The cokernel computes Ext¹_B(N,B), giving the bound (r² − 1) dim top N.

For any M, its first syzygy lies in the radical of a projective, so V kills it. If M is nonprojective, this syzygy is nonzero. The displayed decomposition shows that taking another syzygy multiplies the top dimension by at least r for every such inflated module. Dimension shifting proves the bound. The same proof works on the right. Degree two is sharp: for a simple Sᵢ take the map Sᵢ → Bᵗ whose entries form a basis of Hom_B(Sᵢ,B). The map is injective because Sᵢ occurs in Veᵢ. Its cokernel has Ext¹(−,B) zero by construction. It is nonprojective, since a splitting would make Sᵢ projective, whereas Beᵢ has nonzero radical.

Both regular injective dimensions are infinite. Both big and little finitistic dimensions are zero. For the big assertion, arbitrary modules over an Artin algebra have projective covers. The last differential in a minimal finite resolution of positive length would embed a nonzero projective into the radical of a projective. On any indecomposable summand Beᵢ of its domain it kills the nonzero Veᵢ, since V annihilates the target radical. Applying the same argument to the opposite algebra gives the other side. The underlying Kasch criterion is classical. Also, every simple embeds in the regular module on both sides, so all indecomposable injectives already occur in its injective envelope. In particular B satisfies the Auslander–Reiten conjecture by the stronger single test Ext²_B(M,B) = 0 ⇒ M projective, and satisfies generalized Nakayama in degree zero. [The big finitistic-dimension criterion and its literature provenance](../../homological-implications/notes/2026-09-18-221345-dominant-dimension-two-hosts-with-fixed-left-finitistic-dimension.md#3-right-kasch-gives-big-left-finitistic-dimension-zero).

There is also a unital algebra retraction onto the dual numbers. Project A onto any vertex character and project V onto one loop at that vertex. The section sends 1 to 1 and ε to that loop. Thus HH_q(k[ε]/ε²) is a direct summand of HH_q(B). For q ≥ 1 its dimension is one over ℂ, by the periodic bimodule resolution whose differentials become 0 and multiplication by 2ε on tensoring over the enveloping algebra. Thus B has nonzero Hochschild homology in every positive degree.

**Ordinary representation type.** For r = 3, use the quotient R = k[x,y,z]/(x,y,z)² at one vertex. For a module U over F = k⟨X,Y⟩ take U ⊕ U, with x,y,z mapping the first copy to the second by 1,X,Y respectively and killing the second copy. This functor comes from an R–F bimodule free of right rank two. Its maps between two images have diagonal blocks p,p, upper right block zero and arbitrary lower left block h, where p intertwines X and Y. The maps with p = 0 form a square-zero ideal and are precisely the maps factoring through sums of the vertex simple. Thus the functor reflects isomorphisms and preserves indecomposability, even with control by one simple. Rank two is minimal in Han’s definition of wild rank: a rank-one bimodule would give an algebra map into F, whose only finite-dimensional k-subalgebra containing 1 is k, because powers of a nonconstant free polynomial have strictly increasing degree. Such a bimodule cannot distinguish the one-dimensional F-modules. [Han, *Is tame open?*, section 2](https://arxiv.org/abs/math/0403087v1) and [Gregory–Prest on controlled representation embeddings](https://arxiv.org/abs/1411.3221v2).

Every nonzero image in this wild embedding has a nonzero nilpotent endomorphism given by x. Already the one-dimensional F-modules with X = λ and Y = μ give pairwise nonisomorphic modules of dimension vector 2eᵢ. In this vector every module has two identical simple factors. A nonsplit module has a unique simple submodule. In a basis adapted to it, all radical elements are scalar multiples of a fixed rank-one nilpotent matrix, and at least one multiple is nonzero. Its orbit therefore has dimension 4 − 2 = 2. The split module has orbit dimension zero. Infinitely many orbits of maximal dimension in this vector rule out the dense orbit property, since a variety has only finitely many irreducible components and smaller-dimensional orbits in the boundary of a dense orbit.

In particular the unrestricted Démonet conjecture over ℂ is equivalent to its restriction to **connected Schur-tame algebras of ordinary wild rank two with both big finitistic dimensions zero and with the single degree-two projectivity test on both sides**. These algebras can moreover be required to fail the dense orbit property in total dimension two. To prove the reverse direction, a failure has a connected basic block that fails. Its B has the same bricks, still finitely many in each vector, and hence is Schur-tame. This B satisfies all the other restrictions simultaneously.

## A three-arrow source preserves the classical invariants

Choose any primitive eᵢ of A. Put P = (Aeᵢ)³ and form the one-point extension

```text
T = [ A  P ]
    [ 0  k ].
```

This adds a source with three arrows to i. Killing rad A and all the other old vertices gives the three-arrow Kronecker algebra as a quotient. The dimension-(1,1) modules with arrows (1,λ,μ) are pairwise nonisomorphic bricks. In fact the functor U ↦ (U,U;1,X,Y) is fully faithful and exact, so T is strictly wild of rank two and E-infinite. If A is connected, T is connected.

Write iM for a left A-module supported on the old vertices. Its projective resolution over A is also a projective resolution over T. Restriction to the old vertices is exact and takes T-projectives to A-projectives, using projectivity of P. More generally, a left T-module is a triple (M,W,f) with f from P ⊗ W to M. There is an exact sequence

```text
0 → i(P ⊗ W) → iM ⊕ (P ⊗ W,W,1) → (M,W,f) → 0.
```

The first map is (−f,1) on the old vertices. Its source and the second summand of the middle term are projective. It follows that

```text
pd_A M ≤ pd_T(M,W,f) ≤ max(1,pd_A M),      pd_T(iM) = pd_A M.
```

The new simple has projective dimension exactly one. Consequently gldim T = max(1,gldim A) and left findim T = max(1,left findim A). The Cartan matrix has old diagonal block C(A) and new diagonal block [1], so det C(T) = det C(A).

For left self-injective dimension, the old projective resolutions give Ext_T^q(iM,T) = Ext_A^q(M,A ⊕ P). This detects the old dimension since P is projective and A is a summand. The only other simple has projective dimension one, and its nonsplit projective presentation has kernel iP in add T. Thus the left self-injective dimension of T is max(1,id(_A A)). For the right side, it is pd_T(DT) on the left, where here D means k-dual. Restricting DT to the old vertices gives D(A), since T multiplied on the right by the sum of the old idempotents is the right regular A-module. The projective-dimension bounds give equality with max(1,id(A_A)) if the old dimension is positive or infinite. If it is zero, T cannot be right self-injective: a finite-dimensional self-injective algebra on one side is self-injective on both, and admits no module of projective dimension one. This proves the formula in all cases.

Positive Hochschild homology is also preserved. Use the normalized relative Hochschild chain complex over the separable span of the vertex idempotents. In positive degree, each summand is indexed by a closed sequence of vertex labels with radical factors and one closing algebra factor. No such sequence can visit the new source: there is no reverse path and the source has scalar corner. Thus the positive-degree chains and their differentials are those of A, with only a new copy of k in degree zero. Also, any Auslander–Reiten counterexample module M over A inflates to one over T. Its self-Ext groups and projective dimension are preserved, and its positive Ext to T is Ext_A^{>0}(M,A ⊕ P).

## Consequences for implications

Let H(A) stand for Gorenstein symmetry, the Cartan determinant conjecture, finite little finitistic dimension, or Han’s implication from eventual Hochschild homology vanishing to finite global dimension. For each of these choices, separately, the two constructions prove

```text
(∀ A, H(A) ⇒ D(A))    ⇔    (∀ A, D(A)),
(∀ A, D(A) ⇒ H(A))    ⇔    (∀ A, H(A)).
```

For the first line take B: it satisfies H and has exactly the original fan and bricks. In the Cartan case B has infinite global dimension, so the finite-global-dimension hypothesis is essential to interpreting this comparison. For the second take T: it has the explicit brick family and H(T) is equivalent to H(A) by the formulas above. In particular the full Cartan determinant and Gorenstein symmetry conjectures over ℂ can each be tested just on connected strictly wild algebras of ordinary wild rank two. Any failure has a connected basic block that fails.

There are concrete failures of the fixed-algebra direction from D to finite little finitistic dimension and to Han’s implication. Apply T to the respective complex counterexamples. In the first case findim remains infinite. In the second all positive Hochschild homology still vanishes and global dimension is infinite. Both resulting algebras have the displayed two-parameter family of bricks. [OpenAI, *An algebra of infinite little finitistic dimension*](https://github.com/openai/math/tree/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/An-algebra-of-infinite-little-finitistic-dimension-September-23-2026) and [Kong–Liu–Shen, *A counterexample to Han’s conjecture*](https://arxiv.org/abs/2608.00177v1).

The finitistic-dimension example already exhibits the separation before adjoining a source. In the OpenAI construction the final algebra is D ⋉ X with D = B₀ × (B₀ ⊗ C). Its quotient B₀ is the three-vertex algebra encoding a presentation with d generators of the selection algebra. There are d + 1 arrows from vertex 0 to 1, and all defining relations go from 0 to 2. Deleting vertex 2 therefore gives the (d + 1)-arrow Kronecker algebra. The given group presentation has at least two generators, and these may be retained when making the relations quadratic. In particular the counterexample built from this presentation is strictly wild. [OpenAI, the three-vertex algebra](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/An-algebra-of-infinite-little-finitistic-dimension-September-23-2026/build/sections/03-localization-and-lifting.tex), [the product D](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/An-algebra-of-infinite-little-finitistic-dimension-September-23-2026/build/sections/05-ordinary-simulation.tex), and [the final algebra](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/An-algebra-of-infinite-little-finitistic-dimension-September-23-2026/build/sections/06-square-zero-and-conclusion.tex).

There is a smaller explicit illustration in the repository. The 336-dimensional characteristic-zero example has five arrows from i+1 to i and only quadratic relations. Keeping one adjacent pair of vertices and these five arrows gives the five-arrow Kronecker quotient. Its bricks include a projective four-space in a single dimension vector, and it has modules of projective dimension 4 + 2m for every m ≥ 0. [The audited presentation and projective dimensions](../../openai-homological-counterexample-audit/notes/2026-10-19-111823-gamma336-elementary-proof-audit.md#conventions-and-exact-conclusion).

These equivalences concern an implication tested on the same algebra. A reduction between the universal conjectures could also use other algebras constructed from an input.
