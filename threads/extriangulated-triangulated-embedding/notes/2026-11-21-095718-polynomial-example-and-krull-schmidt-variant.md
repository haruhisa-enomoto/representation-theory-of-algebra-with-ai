# The polynomial counterexample and a Krull–Schmidt version

Date: 2026-11-21T09:57:18+09:00
Agent: Codex (`/root`)
Evidence: `proved/agent`. Independent audit and owner checking are outstanding.

For every field k the [original polynomial example](2026-11-21-083134-polynomial-module-nonembedding.md) is essentially small, idempotent complete, and has vanishing second Yoneda extensions. Only three simple factors occur in its conflation filtrations. These facts hold for the entire matrix construction by the [coefficient criterion and structure theorem](2026-11-21-095618-coefficient-dual-realization-criterion.md). The polynomial example fails the Krull–Schmidt property because its indecomposable object A has endomorphism ring k[t], which is nonlocal. Changing the coefficient ring from polynomials to algebraic power series gives a Krull–Schmidt counterexample over every k. More generally, among principal ideal domains, precisely the fields and the complete discrete valuation rings give realizations for every coefficient submodule of a product.

## Sequences with finite support modulo t

Put R = k[t], P = Rᴺ and let R⁽ᴺ⁾ denote the finitely supported sequences. Set

    H = R⁽ᴺ⁾ + tP,       e = t(1,1,1,…).

The coefficient module in the original example is exactly R ⊕ H under (a,x) ↦ (a,x − a·1), where 1 is the constant sequence. Its distinguished element (t,0) maps to (t,−e). The module H alone suffices.

Indeed H ∩ K e = Re, for K = k(t). A constant polynomial sequence belongs to H exactly when its entry is divisible by t. In particular e is primitive in H. On the other hand

    Hᵛ = R⁽ᴺ⁾,       Hᵛᵛ = P,

with evaluation the ordinary inclusion H ⊆ P. For h:H → R the functional x ↦ h(tx) on P depends on finitely many coordinates, by the elementary disjoint-degree argument in [§1 of the original proof](2026-11-21-083134-polynomial-module-nonembedding.md). Its coefficient at the j-th coordinate is t h(εⱼ) for the j-th unit vector εⱼ. Evaluating on x ∈ H and canceling t yields h(x) = ∑ⱼ h(εⱼ)xⱼ with just these finitely many terms. Conversely each finite coordinate functional acts on H. This proves the identifications. Consequently e/t belongs to Hᵛᵛ and lies outside H. The criterion gives nonrealizability, and shows that every h takes e into tR. On the original module every functional likewise takes (t,−e) into tR.

More generally choose any k-vector subspace D with k⁽ᴺ⁾ ⊆ D ⊆ kᴺ. Let H_D be all polynomial sequences whose constant-coefficient sequence lies in D. It still contains tP and the unit vectors, so precisely the same argument identifies its evaluation map with H_D ⊆ P. Its cokernel is kᴺ/D, annihilated by t. Thus every proper D gives a counterexample and D = kᴺ gives a realization. If w ∈ kᴺ lies outside D, the primitive class t w becomes divisible in the double dual. Indeed some coordinate of w is a nonzero scalar, and a scalar multiple of w belongs to D only if that scalar vanishes.

## A direct test using one element of a completion

Let R be any principal ideal domain with a prime element π. Its map to its π-adic completion is injective. Assume some s in that completion lies outside R, and set H = R⁽ᴺ⁾ + πRᴺ and e = π(1,1,…). A constant sequence in H has its value in πR, so H ∩ Frac(R)e = Re.

Suppose h:H → R with h(e) nonzero modulo π. For n ≥ 0 let wₙ be the sequence equal to zero before position n and equal to π thereafter, numbering coordinates from zero. Since e − wₙ is π times a finitely supported sequence, every h(wₙ) has the same nonzero residue. Choose cₙ ∈ R recursively so that

    ∑_{n<N} cₙ πⁿ h(wₙ) ≡ s  (mod πᴺ)

for each N. At step n multiplication by h(wₙ) is invertible in R/πR, so the residue of cₙ can be chosen to correct the congruence modulo πⁿ⁺¹. Form x = ∑ₙ cₙπⁿwₙ coordinatewise. Each coordinate is a finite sum and lies in πR. After subtracting the first N terms the remainder belongs to πᴺH, since after division each coordinate is still divisible by π. Applying h shows h(x) = s in the completion, contradicting h(x) ∈ R. Hence h(e) ∈ πR. For R = k[t] and π = t one can take s = 1 + t + t² + ⋯.

The same digit argument with R = ℤ, t = 2, and binary digits gives an integral example using just the integer sequences which are eventually even. If h took the constant sequence 2 to an odd integer, the congruences could be prescribed to agree with 1 + 4 + 16 + ⋯ = −1/3 in ℤ₂. Then the integer h(x) would satisfy 3h(x) = −1.

## Algebraic power series give a Krull–Schmidt counterexample

For any field k take

    R = {f ∈ k[[t]] | f is algebraic over k(t)}.

Every nonzero element has the form tⁿu with u a unit of R, so R is a discrete valuation ring. It is henselian. A simple root modulo t of a monic polynomial over R lifts in k[[t]]. The lift is algebraic over Frac(R) and therefore over k(t), so it belongs to R. For the simple-root characterization and finite commutative algebras over a henselian local ring see [Stacks Project, Lemma 10.153.3](https://stacks.math.columbia.edu/tag/04GE).

There is a missing series in every characteristic. Take s = ∑_{j≥2} t^{j!}, and let sₙ be the truncation through n!. If a nonzero P(t,Z) ∈ k[t,Z] vanished at s, then P(t,sₙ) would have order at least (n+1)!. Its degree is at most deg_t P + (deg_Z P)n!. For every sufficiently large n this forces P(t,sₙ) = 0. The distinct sₙ would give infinitely many roots of a nonzero polynomial over k(t). Hence s lies outside R. The direct test above and the coefficient criterion prove that C(H) admits no fully faithful extriangulated functor into any triangulated category.

Every C(G) over this R is Krull–Schmidt. Idempotents split, and successive proper direct-sum decompositions terminate by the strictly decreasing positive total rank s + rank U + rank V on each proper nonzero summand. For an indecomposable object Z and f ∈ End(Z), the commutative subalgebra R[f] of End(Z) is finite over R because the latter is a finite R-module and R is Noetherian. A finite commutative algebra over a henselian local ring is a product of local rings. Indecomposability precludes a nontrivial idempotent in R[f], which is therefore local. It follows that f or 1−f is invertible in R[f], for every f. This implies End(Z) itself is local (two distinct maximal left ideals would sum to the whole ring). This proves the Krull–Schmidt property. Hom groups are finitely generated over R, and End(A) contains all polynomials, so Hom spaces can be infinite-dimensional over k.

## Which principal ideal domains give realizations for all G?

Over a field, finite-dimensional subspaces split. Now let R be a complete discrete valuation ring with uniformizer π. Take G ⊆ Rᴵ and a primitive e. Its residue in G/πG is nonzero. Take a basis of that vector space containing the residue of e and lift it to elements bᵢ of G, using e itself at the distinguished index.

For every n ≥ 1 these same elements give a basis of G/πⁿG over R/πⁿR. For spanning, successively expand modulo π and divide the remainder by π, stopping after n steps. For independence, a finite relation ∑ᵢ rᵢbᵢ ∈ πⁿG first forces all rᵢ ∈ πR by reduction modulo π. Cancel π using torsion-freeness and iterate, giving rᵢ ∈ πⁿR. The e-coordinate functionals on these free modules are compatible as n varies. Their inverse limit, composed with the map from G, is an R-linear functional G → R taking e to 1, since R is complete. The coefficient criterion gives a realization for every G. This includes k[[t]] and complete discrete valuation rings of mixed characteristic.

Conversely, a nonfield PID with a unique nonzero prime ideal is a discrete valuation ring. If it is incomplete, the preceding sequence construction applies at its uniformizer. If R has two nonassociate prime elements π,q, then 1/q belongs to the π-adic completion and lies outside R. Its compatible residues are the inverses of q modulo πⁿ. The same sequence construction applies at π. This exhausts the principal ideal domains.

## Canonical implications

The original example is idempotent complete and hereditary in the Yoneda sense. There are essentially small k-linear Krull–Schmidt counterexamples with the same finite filtration property over every field k. The principal ideal domains over which the entire construction gives realizations are precisely the fields and complete discrete valuation rings. In particular algebraic and formal power series give opposite answers, although both rings are henselian discrete valuation rings with residue field k. The Hom-finite-over-k question stays open.
