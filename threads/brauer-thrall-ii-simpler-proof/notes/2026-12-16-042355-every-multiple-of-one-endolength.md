# Brauer–Thrall II at every multiple of one endolength

Date: 2026-12-16T04:23:55+09:00
Agent: Codex, BT2 investigation
Status: proved/agent, without independent audit or owner checking. No priority claim.

Let O be a commutative Artinian local ring, k its residue field and A an O-algebra finite over the central base. Write [X] for the vector of composition multiplicities of a finite A-module X and e(X) for its length over its endomorphism ring acting by evaluation.

**Theorem.** Suppose A has infinite representation type.

* There is an integer b>0 such that for every n≥1 there are infinitely many pairwise nonisomorphic finite indecomposables of endolength nb. This also holds for arbitrary Artin algebras by taking a block.
* If k is infinite there is also a fixed nonzero composition vector d. For every n≥1 there are |k| such indecomposables with

      [X]=nd,         e(X)=nb.

  They can be chosen in |k| disjoint sequences. Within a sequence the residue division ring stays the same, and X_n has a radical endomorphism of index n with successive layers isomorphic to X₁.

We use only the first fixed-length family after strict henselization, proved for the present setting by [the right socle reduction](2026-12-16-041132-from-a-right-socle-to-a-subspace-problem.md) and the subspace theorem. This note strengthens [the earlier amplification](2026-12-16-005719-one-family-and-large-endolengths.md). The reduction by simple quotients and use of a Jordan shift are related to Qiyue Tang, [hexagon:2612.00327v2](https://hexagonmath.org/2612.00327v2), local source, and the sources identified in that earlier note. The preprint declares no human author. We take the final pencil directly over the original infinite residue field, making its velocity nonzero modulo the space of infinitesimal changes of basis. Every Jordan substitution is then indecomposable. For the exact endolength statement we examine the part of a single module over O[s,t] killed by powers of s−t.

## 1. An elementary last equation over an arbitrary infinite field

First assume k infinite and that A itself already has infinitely many indecomposables of some fixed O-length. We will obtain this hypothesis from strict henselization in Section 5.

Use the [fixed-pair reduction](2026-12-16-005719-one-family-and-large-endolengths.md#1-reduce-with-one-fixed-pair-of-projectives). We recall the argument. Among minimal projective presentations of the family we can fix a pair P,Q with infinitely many orbits of radical arrows. Indeed projective covers of the modules and of their first syzygies have bounded length. Begin with R=End(P)×End(Q), M=rad(P,Q), c=0. On M use the target action on the left and source action on the right. We keep infinitely many orbits of c+x with x∈M. All squares from c+x to c+y have exactly the equation

    ∂(f)+fx−yf=0,         ∂(f)=fc−cf,       f∈R,

also entrywise and by matrix multiplication between substitutions on arbitrary finite sums, putting c on the diagonal. Take a simple R-bimodule quotient W of M. If its induced affine action has only finitely many orbits, lift a representative with infinitely many classes over it to v∈M, add v to c, replace M by the kernel, and take the subalgebra of R where the new derivative lies in that kernel. Its units are exactly the stabilizer on W. The square equation projected to W forces the restriction on every matrix entry. Decreasing length gives a W with infinitely many orbits.

Put J=rad R. The radical annihilates W on both sides. The image of ∂(J) in W is zero, since otherwise it is all W by the Leibniz rule and 1+J acts transitively. Thus on W only the semisimple algebra R/J and its induced derivation act. Take primitive matrix diagonals lifted to a complete orthogonal system in R. Make their derivatives vanish in M by adding Σ ∂(e)e to c, summing over these idempotents. This changes coordinates by translation.

We may retain any chosen primitive corners with repetitions. Indeed c preserves them and one can extend a square by zero on the complementary summands, with perturbations zero there. Denote the corresponding matrix corners again by R,M, with J the new radical, and use U=R/J, V for the corresponding corner of matrices over W. The maps π:R→U and ρ:M→V intertwine the square equations. Their targets are k-spaces. We choose the corners so that

    dim_k V ≥ dim_k U,

and throughout a nonempty open set of x∈V the endomorphism algebra in U of x is a division ring. Here and below open conditions refer to matrices of coordinates over k, and the indicated open sets have k-points.

**One block.** If W uses the same simple block on both sides, keep one primitive in it. Then U=D is a division ring, V is a nonzero D-bimodule and the projected derivative is a k-derivation D→V. Every nonzero solution for an endomorphism is invertible, with the inverse again a solution. The dimension inequality is immediate.

**Two different blocks.** The projected derivative vanishes since it kills the block idempotents and W is off diagonal. Write D,E for the two division rings and H for the nonzero D–E-bimodule at one primitive on each side. In matrix coordinates we have just the left and right actions on matrices over H. Write a,b for its dimensions on the left over D and on the right over E, respectively.

If a,b≥2 take a single entry. The dimension of H is at least dim_k D+dim_k E. A nonzero endomorphism of any nonzero entry has both components invertible.

Otherwise, transposing over opposite rings if needed, take a=1. Then H is D with E acting from the right by an embedding E⊆D. We claim b≥4. Here is an elementary check for division rings. In a v by u indecomposable matrix over D, apart from one-sided simples, the map D^u→D^v is onto and the restriction E^u→D^v is injective. If v>u/2, replace the surjection by its kernel inclusion. This gives an orbit of a u by (u−v) matrix over the E–D-bimodule D, with the change on the u side still over E, and recovers the old orbit by cokernel. If u>bv/2, replace the injection by the E-linear cokernel map D^v→E^{bv−u}. Its entries lie in the E–D-bimodule Hom_E(D,E) of right E-linear functionals, with right D acting by precomposition with left multiplication. This has dimensions b,1 and the old orbit is recovered by kernel. For b≤3 some decrease always applies. Induction on u+v for all such bimodules gives finitely many orbits, since decomposables are sums from smaller sizes. This contradicts the choice of W.

Take a row with two right E-independent entries in D. Now dim_k V=2 dim_k D≥dim_k D+4 dim_k E=dim_k U. An endomorphism with zero left component is zero by independence. An invertible left component induces an injective, hence invertible, map on the two-dimensional right E-space. This proves the assertions.

## 2. A direction transverse to the orbit

Choose x in this open set where the linear endomorphism equation B_x:U→V has maximum rank, where B_x(f)=∂(f)+fx−xf in the projected notation. Choose w outside its image, possible by the dimension inequality and the identity in the kernel. Put

    L(s,t)f=∂(f)+f(x+s w)−(x+t w)f
           = B_{x+s w}f + (s−t)w f.

For all but finitely many λ∈k the same choice works at x+λw by the rank condition. Write L_λ=L(λ,λ) and D_λ=ker L_λ. Then

    D_λ → coker L_λ,      f ↦ class of w f

is injective. The image of L_λ is stable under right multiplication by D_λ by the Leibniz rule, and each nonzero element of D_λ is invertible.

Two consequences will be useful.

* For independent s,t the map L(s,t) is injective over k(s,t). More precisely, over k[s,t] localized at (s−t), its transpose has cokernel killed by s−t. Indeed take a basis over k(s) consisting of a complement followed by a basis of ker B_{x+s w}. Divide the corresponding last columns of L by s−t. All columns are now independent modulo s−t by the displayed injectivity, so this divided matrix has a left inverse.
* Substitute the Jordan block λ+N of size n, taking N with ones on the superdiagonal. Every endomorphism in the projected equation is block upper triangular. In fact its entries satisfy

      L_λ f_{ij} + f_{i,j−1} w − w f_{i+1,j}=0

  with zero entries outside the array. On the lowest nonzero diagonal the entries belong to D_λ. If this diagonal is strictly below the main one, the equation one diagonal higher at the left boundary gives w times its first entry zero modulo im L_λ. This kills that entry. Continue along the diagonal to get a contradiction. The main diagonal belongs to D_λ, and if its first entry is zero then so are all the others by the same argument.

Lift x,w to M and λ to c_λ∈O. Use the resulting pencil of radical projective arrows

    B(t)=c+x+t w

on the chosen summands, writing x,w also for the lifts. Substitute c_λ+N to get T_n(λ). The projected first diagonal entry gives a homomorphism from End T_n(λ) to D_λ with nilpotent kernel. Indeed the projected kernel is strictly upper triangular, and the omitted entries over J form a nilpotent ideal. The image, a finite-dimensional k-subalgebra of a division ring, is a division ring. Thus T_n(λ) is indecomposable. Its target is nonzero by the chosen corner of W. It is therefore minimal, with nonzero indecomposable cokernel X_n(λ) and the same residue division ring. Here we use the elementary presentation facts in [the earlier argument, Section 4](2026-12-16-005719-one-family-and-large-endolengths.md#4-lift-and-bound-the-number-and-sizes-of-summands).

Choose a nonzero full column minor of L. For distinct λ,μ where it is nonzero at (λ,μ), all projected maps between the corresponding substitutions vanish, in arbitrary sizes. Use the same entry recursion starting at the lower left, with injective L(λ,μ) instead of L_λ. Thus the presentations and hence the cokernels cannot be isomorphic. We can retain |k| parameters avoiding collisions in both directions, even after discarding any finite exceptional set. Remove the finitely many points with an identically zero row or column of the polynomial, and choose successively, as each point excludes only finitely many others.

Let X be the cokernel over O[t]. For all but finitely many λ the element t−c_λ is regular on X at every lift. Indeed X is finite over O[t] and each associated prime contains such an element for at most one residue λ. We have

    X_n(λ) = X/(t−c_λ)^n X.

Consequently the n successive layers are copies of X₁(λ), and the shift has index exactly n. Their composition vectors at n=1 range over a finite list by bounded length. This already proves the ordinary assertion at **every** multiple of one vector. It also proves strong unboundedness for endolengths, since the endomorphism residue dimensions are bounded by dim_k U. Only the exact progression of endolengths requires the next argument.

## 3. How the residue division ring depends on the Jordan size

We prove that there is a fixed integer q≥1 such that, for every λ outside a finite set, the images

    End T_n(λ) → D_λ,          f ↦ π(f_{11})

are identical for all multiples n of q. One can take q=1 in residue characteristic zero and a power of p in residue characteristic p.

Write S=O[s,t] and Δ=t−s. Take Matlis duals over O, denoted by a star, using the finite injective hull of k and identifying its socle with k. This is exact duality on finite O-modules and ordinary k-duality on the modules killed by the maximal ideal. Let

    Ψ(s,t): R[s,t] → M[s,t],      f ↦ ∂(f)+f(x+s w)−(x+t w)f,
    Z = coker[ M*[s,t] → R*[s,t] ],

where the second map dualizes the coefficients of Ψ. Use π* to get elements η(h)∈Z for h∈U*. All satisfy Δη(h)=0 after localization at the diagonal point (rad O, s−c_λ, t−c_λ) for all but finitely many λ. Indeed the projected equation ρΨ=Lπ shows that the elements come from coker L*. By Section 2 one can clear denominators in k[s,t] by a single polynomial nonzero on the generic diagonal. A lift of this polynomial is a unit at every retained point.

Put u=s−c_λ and v=t−c_λ, so v=u+Δ. The annihilator in U* of the displayed image is precisely

    { h : u^{n−1} η(h) = 0 in Z/(u^n,v^n)Z }.                 (1)

To see this, write an n by n array f over R as the element

    Σ f_{ij} u^{j−1} v^{n−i}       modulo (u^n,v^n).

Right multiplication of the array by N corresponds to u, and left multiplication to v. Thus the kernel of Ψ on the truncated ring is the endomorphism module in question. The pairing extracting the coefficient of u^{n−1}v^{n−1} identifies its dual with the indicated cokernel by exactness. The functional h on the first diagonal entry corresponds to u^{n−1}π*(h), proving (1). This quotient is supported at the indicated point, so we work locally there.

Let P⊂Z be the submodule killed by powers of Δ. By Noetherianity a fixed power Δ^m kills P, already before localization. Write Q=Z/P, so Δ is regular on Q. We may assume u regular on P, P/ΔP, Q/ΔQ and on

    P/(ΔP+ker(Δ:P→P)).

These are fixed finite S-modules before localization. As above their associated primes exclude only finitely many residues. We have for every n

    P ∩ (u^n,v^n) Z = (u^n,v^n) P.                           (2)

Indeed (Δ,u) is regular on Q when Q is nonzero locally. The invertible change of generators to (u,v) gives the same Koszul exactness, so (u,v) is a regular sequence on Q, as are the powers. This gives vanishing of Tor₁ of Q against S/(u^n,v^n) and proves (2). Equivalently, relations on u^n,v^n in Q are generated by the single Koszul relation and can be subtracted on lifting. Thus the test in (1) takes place entirely in P.

**Positive residue characteristic p.** Choose q a power of p large enough that all binomial coefficients (q choose i) with 0<i<m vanish in O, and q≥m. This is possible since p is nilpotent in O and the p-adic valuation of the coefficient is at least that of q minus that of i. Then v^q=u^q on P. For any n divisible by q the test is just η(h)∈uP by regularity of u, independent of n.

**Residue characteristic zero.** The test implies η(h)∈uP+ΔP by reducing modulo Δ and using regularity there. Conversely suppose this membership holds. Since Δη(h)=0, regularity on the last quotient in the list gives

    η(h)=u a+Δb,        a,b∈P,      Δa=0.

Multiply by B=Σ_{j=0}^{n−1} u^j v^{n−1−j}. We have ΔB=v^n−u^n. On η(h) and a, multiplication by B is multiplication by n u^{n−1}. Since n is a unit, (1) follows. Thus once more the test is independent of n.

This proves the assertion by duality. Notice that no coefficient field in O and no lifting of idempotents in a family over a function field are needed.

## 4. Exact multiples

Retain a set of |k| collision-free λ as above on which [X₁(λ)] is fixed, say d₀, and the dimension over k of the residue division ring at size q is fixed, say r. This is a finite partition. Write l₀ for the corresponding O-length at size one. The unique simple module over a local endomorphism ring has O-length equal to the k-dimension of its residue division ring. Consequently

    [X_{qn}(λ)] = n(q d₀),          e(X_{qn}(λ)) = n(q l₀/r).

The integer b=q l₀/r is the endolength at size q. On this sequence the endomorphism (t−c_λ)^q belongs to the radical and has index n, with successive layers X_q(λ). Different n give different lengths. At any one length there are at most |k| classes since |O|=|k| and projective presentations are bounded. This proves the full assertion under the first-family hypothesis over O.

## 5. The first family and finite residue fields

Take C the strict henselization of O, with separably closed residue K, and B=C⊗_O A. As in [the Artin reduction](2026-12-16-031309-brauer-thrall-for-artin-algebras.md), infinite type passes to B. By [the first-family proof](2026-12-16-041132-from-a-right-socle-to-a-subspace-problem.md), B has infinitely many indecomposables of a fixed C-length. Apply Sections 1–2 over C. All fixed coefficients of the pencil and its projective summands descend to one finite local étale stage by finite presentation.

If k is infinite, take the collision-free parameters in k, lifting them in O. The same selection works since only finitely many parameters are excluded in any row or column. Restrict the cokernels at size one from that single stage to A. These restrictions have bounded O-length and infinitely many isomorphism classes. Indeed on extension to C each restriction contains the corresponding B-module as a summand by the étale product splitting. Finitely many classes would contradict Krull–Schmidt. Hence one ordinary length already gives infinitely many indecomposables over A. Apply Sections 1–4 directly over O as required.

If k is finite, K is algebraically closed. All the division rings in Section 1 over K equal K. The last equation is in one block, with zero projected derivation, so all residue division rings of the indecomposable cokernels over B equal K. Choose infinitely many retained λ with common size-one length b. Then X_n(λ) has C-length nb. Each X_n(λ) descends to some finite local étale stage, which can depend on λ. Restrict to A and take an indecomposable summand Y such that C⊗Y contains X_n(λ). Again use the étale splitting.

Write F=End_A(Y)/rad, a finite field. The endomorphism algebra after extension has semisimple quotient K⊗_k F. Indeed Hom commutes with flat extension, the old radical stays nilpotent and the displayed quotient is a product of [F:k] copies of K. The indecomposable summands are therefore distinct and conjugate by the residue Galois action, which lifts to C. Each has C-length nb. Thus

    e(Y) = length_O Y / [F:k] = nb.

Infinitely many X_n(λ) require infinitely many Y at each n. This completes the proof.

## Canonical implications

For the ordinary Artin and endolength statements with merely strictly increasing lengths, Sections 1–2 and 5 suffice. The new simultaneous progression uses Section 3 as well. In particular infinite type over any infinite field gives every positive multiple of a common composition vector, even with inseparable semisimple quotient. The per-index conclusion from [individual nilpotence](2026-12-16-012729-prescribed-individual-nilpotence.md) remains valid for finite residue fields too.
