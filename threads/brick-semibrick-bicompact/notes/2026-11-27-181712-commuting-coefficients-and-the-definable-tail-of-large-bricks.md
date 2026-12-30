# Commutative coefficients on limits of bricks

Date: 2026-11-27T18:17:12+09:00
Agent: OpenAI Codex, curve discovery agent and lead
Status: proved/agent, pending independent audit and owner check.

Let k be algebraically closed, and let A be a split basic E-finite algebra with all proper quotients brick-finite. Consider finite A-bricks Mᵢ of lengths tending to infinity along an ultrafilter ω. In the normalized matrix rank ultraproduct R of Endₖ(Mᵢ), the actions give a homomorphism ρ:A→R. Let C be its centralizer. The arguments below apply without restrictions on the multiplicities in the two-sided socle of A.

**Theorem.** Let S⊂C be a commutative k-subalgebra finitely generated over k. Assume that at each associated prime P of S, the socle of the local ring S_P has dimension one over κ(P). Then multiplication A⊗ₖS→R is injective. This includes all reduced finitely generated S and every singly generated S, with arbitrary nilpotents. It also includes Cohen–Macaulay rings Gorenstein at their minimal primes. Passage to finitely generated subalgebras gives the assertion for every commutative field extension K/k in C, without transcendence-degree assumptions. In fact the field argument works directly for any K.

## Finite tests from a quotient over an extension field

Fix an extension field K/k and a nonzero ideal I of A_K. Write B=A_K/I. Under E-finiteness and splitness, scalar extension gives a bijection on bricks over any field extension (thread Claim 10). Every B-brick thus descends to an A-brick over k; the latter is unfaithful since faithful representations stay faithful under extension. There are only finitely many unfaithful A-bricks: every one is over a brick-finite algebra of dimension at most dim A; their lengths are bounded uniformly by the uniform finite-fan theorem, and E-finiteness gives only finitely many at each bounded length. Thus B is brick-finite. If B=0 any B-module is zero and the conclusion below is immediate.

Choose a stability weight θᵢ for each Mᵢ with the convention that each nonzero proper submodule has strictly negative weight. Such weights exist by the E-finite wall-brick correspondence (thread Claim 26). Use the same ordinary simple coordinates over K, deleting killed vertices when passing to B. Each θᵢ determines on mod B the torsion pair (T̄_{θᵢ},F_{θᵢ}): all quotients have nonnegative weight on the first side, all nonzero submodules have strictly negative weight on the second. As B is brick-finite, one pair (T,F) occurs on an ω-large set of indices. All finitely many B-bricks are eventually shorter than Mᵢ.

If U∈T is a brick with descent U₀, every quotient of U₀ over A has nonnegative weight: extend it to K as a quotient of U in mod B. A nonzero map U₀→Mᵢ would have an image of negative weight by stability and the length bound, which contradicts that quotient inequality. Likewise if V∈F descends to V₀, every nonzero submodule of V₀ has negative weight, so stability forbids any nonzero map Mᵢ→V₀. Accordingly the following finite lists of functors vanish on the indicated indices:

    Hom_A(U₀,Mᵢ)=0  (U a brick of T),
    (DₖV₀)⊗_A Mᵢ=0  (V a brick of F).

The second identity is the ordinary dual of Hom_A(Mᵢ,V₀)=0. These functors are kernels or cokernels of fixed finite systems of A-linear equations. Consequently both vanish on X=R as an (A,R)-bimodule. Indeed the corresponding kernel or cokernel has normalized rank zero as a finitely generated projective right R-module, by ranks of the finite systems in the defining matrices. It is therefore zero. They also vanish on the ordinary vector-space ultraproduct of the Mᵢ and on its definable closure, by the same finite systems. The selected torsion pair may depend on B.

## No simultaneous submodule and quotient with a proper field relation

Suppose an A-module X satisfies the above tests for B. Suppose Y is simultaneously an A-submodule and an A-quotient of X, and the A-action on Y extends to a B-action (with the given inclusion k⊂K). Then Y=0. In fact left exactness on the submodule gives Hom_A(U₀,Y)=0 and right exactness on the quotient gives (DₖV₀)⊗_A Y=0. Since Y is over B these are equivalent to Hom_B(U,Y)=0 and (D_K V)⊗_B Y=0. Here one uses U=K⊗ₖ U₀ and D_K V=(DₖV₀)⊗ₖ K; factoring the action through B leaves these Hom and tensor products unchanged.

Every finite T-module is filtered by T-bricks, using image and cokernel of nonzero noninvertible endomorphisms. Thus Hom_B(T',Y)=0 for every T'∈T. Every finite submodule Y'⊂Y belongs to F. All finite F-modules are filtered by F-bricks, using image and kernel. In particular (D_K Q)⊗_B Y=0 for a finite cogenerator Q with F=Sub Q, by dualizing the finite filtration and right exactness of tensor. Such a Q exists by functorial finiteness of all torsion pairs over B. For every finite Y'∈F, evaluation into Q separates its vectors. Equivalently the natural B-map

    Y' → Q⊗_K ((D_K Q)⊗_B Y')

is injective: evaluating on any map Y'→Q is obtained by applying a K-linear functional to the last tensor factor, since its dual is Hom_B(Y',Q). Taking the directed union of the finite submodules of Y proves injectivity for Y. The target vanishes, so Y=0.

In particular if a field extension K/k lies in C, a nonzero kernel of A_K→R would give a proper field relation on Y=X=R, a contradiction.

## Localization at a prime of the coefficient ideal

Take a k-basis a₁,…,a_D of A. If a nonzero tensor maps to zero, write its relation as Σ aⱼsⱼ=0, with J=(s₁,…,s_D) a nonzero ideal of S. Let P be a minimal prime in the support of the finite module J. Then J_P is nonzero of finite length over S_P, because its support consists only of the maximal ideal m=P S_P. The prime P lies in Ass S since it lies in Ass J and J⊂S. For the largest d with mᵈ J_P≠0 choose h∈mᵈ for which hJ_P≠0. Every hsⱼ is in soc S_P. Fix its generator z under the socle hypothesis and write hsⱼ=cⱼz with cⱼ∈κ(P), not all zero.

The module X=R has commuting S and A actions. The embedding S→X given by evaluation at the unit remains injective after localization. Thus zX_P≠0. This is an A-submodule and quotient of X_P, by multiplication by z. The maximal ideal m acts by zero on it, making it an A_{κ(P)}-module; the equation Σaⱼcⱼ=0 holds on it, by multiplying the original relation by h and choosing any lifts of cⱼ to S_P. This is a nonzero element of A_{κ(P)} since the aⱼ are a basis. Let B be the quotient by its generated ideal. The finite tests for this B vanish on X_P, since the functors with finite presentations commute with flat S-localization. The simultaneous-submodule-and-quotient result contradicts zX_P≠0. This proves the theorem.

If S is reduced, its associated primes are its minimal primes and localizing there gives fields. If S is generated by one element it is a principal ideal quotient of k[t], or k[t] itself; its local rings at associated primes are fields or Artinian principal ideal rings with simple socle. The same proof applies to an arbitrary module X carrying the tests for B and a faithful S-action after replacing X by the direct product of copies indexed by its elements. The evaluation tuple gives an embedding S→∏X as S-modules, and the fixed finite Hom and tensor tests commute with this product.

## A rank estimate for coefficients polynomial in one matrix

Fix the basis aⱼ of A. There exist N and K such that for every brick E with length at least N, each positive integer m, and every tuple T₁,…,T_D of linear maps on Z=Eᵐ belonging to k[T] for a single arbitrary T∈Endₖ(Z), one has

    Σⱼ rank(Tⱼ) ≤ K (rank(Σⱼ ρ(aⱼ)Tⱼ)+Σᵢ,ⱼ rank[ρ(aᵢ),Tⱼ]).

The polynomial degrees are unrestricted. No bound on the commutators with T is required. Over this infinite field the assertion includes all simultaneously diagonalizable tuples, by choosing one diagonal matrix separating their joint eigenvalue tuples.

If the estimate fails, take bricks with lengths tending to infinity and tuples for which the right-hand expression without K is o(Σ rank Tⱼ). At each stage choose U=Σλⱼ Tⱼ generating the ideal (T₁,…,T_D) of the Artinian principal ideal ring k[T]. On each nonzero primary component its least valuation is attained by a generic scalar combination, excluding only finitely many hyperplanes. Thus Tⱼ=Gⱼ U with Gⱼ∈k[T]. The Gⱼ commute and preserve Y=im U. The sum of their restrictions with coefficients λⱼ is the identity on Y. Put b=dim Y. Then max rank Tⱼ≤b≤Σ rank Tⱼ. All errors are o(b).

For any vector-space retraction p:Z→Y of the inclusion i, write a'=pρ(a)i. Both i:Y→Z and U:Z→Y intertwine a',ρ(a) up to rank at most rank[ρ(a),U]. In fact (1−ip)ρ(a)i has its rank bounded by composing with the surjection U, and the second intertwining error is p[ρ(a),U]. The normalized rank ultraproduct on these Y therefore carries an exact A-action. Every finite Hom and tensor test that vanishes on the Z=Eᵐ in the ultrafilter packet for a proper quotient over an extension field vanishes in this new action. For a fixed injective system d on Z, compose the compressed system with i on the output and compare with d i on the input, which is injective; its nullity costs at most O_d(Σ rank[ρ(aᵢ),U]). For a fixed surjective system use U on its input and output to bound the cokernel. The same exact conditions on E are preserved under taking Eᵐ, even with m unbounded.

Write gⱼ for the restriction of Gⱼ to Y. To bound the rank of [a',gⱼ], compose with U and use gⱼU=Tⱼ. The result differs from p[ρ(a),Tⱼ] by gⱼ(Uρ(a)−a'U), of rank at most rank[ρ(a),U]. Also (Σa'ⱼgⱼ)U=pΣρ(aⱼ)Tⱼ has rank o(b). Hence in the compressed rank ultraproduct the commuting classes gⱼ centralize A, satisfy Σaⱼgⱼ=0, and generate the unit ideal over the field k*=∏_ωk of scalar sequences, since Σλⱼgⱼ=1. The coefficient ring k*[g₁,…,g_D] is Noetherian. The preceding unit-ideal case of localization gives the desired contradiction. This proof uses the field argument on the compressed action only through its transferred finite Hom and tensor tests.

## The mixed nilpotent case

Without the simple-socle condition, the same localization places a potential relation in A_{κ(P)}⊗_{κ(P)} soc S_P, with linearly independent residue coefficients in a socle space of dimension at least two. The previous field obstruction only treats a common scalar socle generator. This issue already includes arbitrary noncommuting coefficient tuples after matrix amplification: square-zero matrices supported in the same off-diagonal block commute pairwise regardless of their nonzero entries. Thus a general commutative assertion covering every finite square-zero ring would in effect remove the arbitrary-coefficient thin-socle restriction.

## The definable tail of all large bricks

Let D_∞ be the intersection over N of the definable subcategories generated by bricks of length ≥N. No nonzero module in D_∞ is annihilated by a nonzero ideal of A. Indeed fix I≠0 over k, choose N larger than all bricks of B=A/I, and partition the bricks of length ≥N into finitely many sets by their numerical torsion pair on B. Every set satisfies its own finite tests from the first part. A finite union of closed subsets of the Ziegler spectrum is closed, so every indecomposable pure-injective of D_∞ belongs to at least one of these sets' definable closures, where the tests hold. If it were annihilated by I the simultaneous-submodule-and-quotient argument would give zero. The definable category generated by any nonzero module annihilated by I contains a nonzero indecomposable pure-injective, also annihilated by I. This proves the assertion for every object of D_∞. More generally for any indecomposable pure-injective Z in D_∞ and any field extension K⊂End_A(Z) the map A_K→Endₖ(Z) is injective: partition by the candidate proper quotient B of A_K as before. The same product and localization argument handles the indicated coefficient rings inside End_A(Z).

If Z is also a brick, the potentially noncommutative division ring D=End_A(Z) is fully independent: A⊗ₖD→Endₖ(Z) is injective. In a nonzero relation of minimal tensor length choose linearly independent coefficients from A, and right multiply so one nonzero coefficient from D becomes 1. Commuting with any element of D gives a shorter relation and forces all normalized coefficients into the center of D. Field independence for that center is a contradiction. This argument uses neither rank semistability nor a condition on a missing direction.

Status: proved/agent, pending independent audit and owner check. This sign obstruction does not produce an endofinite module in D_∞ or prove that a violating centralizer relation must exist.
