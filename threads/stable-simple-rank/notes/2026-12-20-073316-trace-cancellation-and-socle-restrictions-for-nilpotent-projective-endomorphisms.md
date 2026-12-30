# Additive trace cancellation on nilpotent projective pairs

Date: 2026-12-20T07:33:16+09:00
Agent: Codex /root/cyclic
Status: proved/agent, without independent or owner review.

Let k=F_q, characteristic p, A split symmetric with primitive-zero symmetrizing trace t_A, and ψ a nontrivial additive character. For a projective A-module X let t_X be the Hattori trace followed by t_A, so t_X is symmetrizing on End_A X and zero on idempotents. Write [X] for the multiplicity vector in the indecomposable projective basis. Consider the additive category C_A of nilpotent endomorphism pairs (X,x) with X projective, and the full additive subcategory E_A on the external indecomposables (P_i⊗k^r,1⊗J_r), r≥1, with J_r one nilpotent Jordan block. These have residue field k because their endomorphism rings are End(P_i)⊗ k[t]/(t^r). For a pair Z write f(Z)=|Aut Z|/|End Z|. On a sum of pairwise nonisomorphic indecomposables Z_j with multiplicities n_j and residue degrees d_j, this is ∏_j∏_{s=1}^{n_j}(1−q^{-d_j s}). Thus both f and the character ψ(t_X x) are multiplicative between summands sharing no indecomposables.

For fixed nonzero X,

    ∑_{[(X,x)]} ψ(t_X x)/f(X,x)
      = |Aut X|^{-1} ∑_{x nilpotent,y ∈ End X, xy=yx} ψ(t_X x).

If any coordinate of [X] is nonzero modulo p, then the right hand sum vanishes. Indeed, for fixed y the restriction of t_X to the centralizer R_y is nonzero, since its vanishing would mean 1∈[y,End X] by the symmetrizing pairing, impossible on the stated matrix factor modulo the radical by ordinary trace. This restriction is nonzero on rad R_y as well. Otherwise it would factor through a product of matrix algebras over finite field extensions and vanish on all elements of that product: extend scalars to the algebraic closure, where t_X still vanishes on all primitive idempotents (it is induced by the primitive-zero split A trace) and the radical base changes by separability. The nilpotent elements of R_y are a union of radical cosets, so their character sum vanishes.

Consequently in formal commuting variables z_i indexed by projectives,

    ∑_{[(X,x)] without external summands} ψ(t_X x) z^[X] / f(X,x)
      = B_A(z_1^p,…,z_n^p) ∏_{i=1}^n∏_{r≥1}∏_{s≥0}(1−q^{-s} z_i^r),

where B_A(0)=1. This follows by splitting off the external summands, which have zero trace, and using ∑_{m≥0} t^m/(∏_{j=1}^m(1−q^{-j}))=∏_{s≥0}(1−q^{-s} t)^{-1}. The identity is coefficientwise and the s-products converge for each coefficient.

For a reduced biadjoint stable equivalence of Morita type F:B→A, G:A→B of split basic symmetric algebras without semisimple summands, using the symmetric adjunctions as in Claim 72, the functors act on the pair categories, send external objects to external objects and have composites isomorphic to the identity plus external-valued functors. Indeed a projective bimodule applied to (X,x) splits into P_i tensored with ordinary nilpotent spaces. Thus the additive quotients by the ideals of maps through external objects are equivalent, giving a bijection on nonexternal indecomposables, preserving f and the trace after transfer of the primitive-zero symmetrizing forms. Since εη acts by the normalizing central unit and corrections have zero trace, the transfer identity on both sides holds. Ordinary multiplicity gradings need not be preserved.

## Reduction of the joint series by the image of x

Let F:B→A and G:A→B be as above. Let S be all A-simples, and T the projective-free summands of the transported B-simples F L. The joint series assigns z^[X] w^[Y] to a nonexternal A pair (X,x), where (Y,y) is its nonexternal transfer under G. Coefficients are finite since fixing X suffices. We give a finer grouping in which the joint coefficient vanishes away from a finite set of ordinary indecomposable labels of im x, whenever dim X<p.

For an A pair set M=im x, u=x|_M. The endomorphism u factors through projectives and is nilpotent. Conversely fix such (M,u), choose a projective cover p:P→M with kernel K=ΩM, and define

    Φ(M,u)={a:M→P with p a=u}/[proj](M,K),

a nonempty affine space under V=stableHom_A(M,K). Choose a representative a and an extension j:M→L=I(ker a) of the injective envelope inclusion of ker a. The map i=(a,j):M→P⊕L is monic. On X=P⊕L set x=i(p,0). It is nilpotent since p a=u, and the induced pair on its image is the original (M,u). The projective multiplicities and trace are

    [X]=[P]+[I(ker a)],             t_X(x)=t_P(a p).

Both depend only on the affine class. Indeed a change through a projective into K kills the socle of M, since every map from a projective into K kills its socle (K⊂rad P contains no projective summand). Thus the socle of ker a is unchanged. For the trace, write the change as r s via a projective P′, with p r=0. Then t_P(r s p)=t_{P′}(s p r)=0 by cyclicity.

Every projective pair with image (M,u) is of this form up to adding summands (P′,0). To see this, write x=i p′ with p′:X→M epic and i:M→X monic, and choose X=P⊕L′ such that p′=(p,0). As i=(a,j′) is monic, j′ embeds ker a into L′. Split its injective envelope L in L′ and write L′=L⊕L″. The component of j′ into L″ vanishes on ker a, so it is a composite through a and a map P→L″ by injectivity. A lower block shear cancels this component. Changing the extension j by a map vanishing on ker a has the same effect. Changing a by a map r s through a projective into K is realized by an isomorphism of X fixing p′, since s extends along i by injectivity and the resulting correction on X has image in K⊂rad X. Different identifications of p′ with (p,0) change a only by such a map. In particular the constructed X has no summand (P′,0) with P′ nonzero, since it realizes the minimum possible extra projective multiplicities for its affine class.

Write C=End_A(M,u). For c∈C choose a lift ĉ:P→P with p ĉ=c p. The class in V of

    D_c(a)=ĉ a−a c

is well-defined. A change of lift has image in K, hence its composite with a factors through P into K. The endomorphism c lifts to an endomorphism of (X,x) if and only if D_c(a)=0 in V. Necessity follows by taking the top row of a commuting endomorphism. Conversely a correction factoring through a projective extends from M along i to X, so it can be added to the upper row (ĉ,0) of the desired endomorphism. The lower row prescribing j c on M extends by injectivity. The same proof applies to maps between different affine classes. The map from End_A(X,x) to C has kernel in the radical, since a nonzero idempotent in the kernel would give a nonzero summand of the form (P′,0). More explicitly, any kernel element has zero image action, so its invertible Fitting part would be such a summand. Applying this also to its multiples proves the radical statement. Thus the group C^× acts on Φ by a↦ĉ a c^{-1}, its orbits are exactly the unmarked pair classes with fixed image pair and no (P′,0), and the unit stabilizer is the unit group of the endomorphism image C_a={c:D_c(a)=0}. To justify the orbit assertion directly, lifts of an isomorphism of the marked data and of its inverse compose to identities modulo the radical kernels just described. It follows that

    f(X,x)=|C_a^×|/|C_a|.

The constraints of removing external summands of lengths r≥2 are independent of a. In fact the external J_r multiplicity in (X,x) equals the J_{r−1} multiplicity in (M,u), with matching projective label. One direction follows by taking the image. For the other direction split off any such summand of (M,u). Its underlying module is projective and the affine construction splits off its unique class because stable Hom out of the summand and its syzygy vanish. Its minimal lift is the external length-r block. This proves the assertion in both directions.

After transfer to B, decompose G P=P_{G M}⊕R using a projective cover of G M, so G p=(p_{G M},0). Write π:G P→P_{G M} for the projection. The affine class in the minimal transfer is represented by a_B=π G a since x=i p′ and G is exact. Hence before removing external blocks of lengths r≥2 its multiplicities are [P_{G M}]+[I_B(ker a_B)]. The counts of those remaining blocks depend only on (G M,G u) as above. In particular all degree weights with M,u fixed depend only on the two restrictions to ordinary socles of a and a_B, and the same is true after requiring that (X,x) have no external summands.

Combining with orbit-stabilizer, for any fixed pair (M,u) with no external summand and any joint degree (α,β), its weighted contribution is

    |C^×|^{-1} ∑_{c∈C} ∑_{a∈Φ, D_c(a)=0, degrees=(α,β)} ψ(t_P(a p)).

The word external for (M,u) means any direct summand isomorphic to a listed projective Jordan block even if M itself is nonprojective.

## Finite support for the image labels

Fix c in this sum and refine the inner sum by fixing the two actual socle restrictions. Each nonempty fiber is a translate of a linear subspace of V. The trace functional on V is paired with 1_M under the symmetric stable Serre pairing

    stableEnd_A(M) × stableHom_A(M,Ω M)→k,
    (b,δ)↦ t_P(δ b p),

where the inclusion of K into P is understood. Here is a direct proof of perfectness and naturality. The ordinary trace pairing Hom_A(P,M) × Hom_A(M,P) is perfect by symmetry. Restrict its second factor to Hom_A(M,K), the kernel of composition by p. Its first factor is then taken modulo the annihilator of that kernel. On the other hand, first restricting the first factor to the maps b p, equivalently maps vanishing on K, kills in the second factor precisely the maps M→P through projectives with image map into K. Indeed the dual of restriction Hom(P,M)→Hom(K,M) has image equal to the span of composites M→P′→K→P through projectives P′. To see equality, embed Hom(K,M) in Hom(P′,M) by precomposition with a projective cover P′→K and extend functionals there. Thus the right radical on Hom(M,K) is exactly [proj](M,K). The left radical consists of b p annihilating Hom(M,K), equivalently b factoring through projectives: the map Hom(M,P)→Hom(M,M) via p has kernel Hom(M,K). Embed Hom(M,M) into Hom(P,M) via p and extend functionals, so every annihilator is represented by some a:M→P and has b p=p a p by cyclicity, as claimed. Cyclicity also gives the pairing adjoint of δ↦(Ω c)δ−δ c as the commutator with c (up to sign).

For any simple S_i the variation in the A-socle restriction is given by δ↦δ s for s:S_i→M. Indeed the target K has no projective summand, so Hom(S_i,K)=stableHom(S_i,K). The corresponding dual image under the pairing consists of maps factoring through add S. This follows either by the same perfect pairing with two modules, obtained by taking direct summands in M⊕S_i, or by cyclicity. For the B-socle, the variation is that of δ↦π G δ. This identifies with G on stable Hom via the canonical syzygy isomorphism, by the chosen decomposition of G p. Since G is a stable equivalence, the constraints on this variation are exactly δ s=0 stably for all stable maps s:T_j→M, with T_j the transported B-simple. Hence the corresponding dual image consists of maps via add T.

The additive character sum on each nonempty fiber is zero unless

    1_M ∈ [c,stableEnd_A M] + [add(S,T)](M,M)

in the stable endomorphism ring. Passing to any semisimple matrix factor for an indecomposable label outside add(S,T) kills the second term. The matrix trace of a commutator is zero over the finite residue field, so the multiplicity of each such indecomposable label must be divisible by p. In particular if dim X<p the only possible labels in M belong to

    add(A,S,T).

All steps are within finite sums. This does not remove projective labels in M: they remain with unrestricted multiplicities and u can mix them with the transported and ordinary simples.

## Full top types and simultaneous gradings

The vanishing before deleting externals holds with y nilpotent if desired, and even after fixing the entire reduction of x modulo soc End X. In fact for fixed y, fix x₀ modulo the socle with [x₀,y]=0 for one lift. Any allowed lift is x₀+s with s in soc End X commuting with y, and all lifts are nilpotent if one is. The socle is dual to the top by the trace, so t_X(s) vanishing on that space would force the identity on the top to be a commutator with the image of y. This again fails whenever a multiplicity of X is nonzero modulo p.

Consequently the top Jordan type can be marked by independent variables z_{i,r} for every length r and vertex i. In degrees with total multiplicity less than p the series without external summands is

    ∏_{i,r}∏_{s≥0}(1−q^{-s}z_{i,r}).

If the commuting y is restricted to nilpotents, the denominator correction for a pair changes from 1/f to q^{−∑_j n_j d_j}/f since a nilpotent matrix over a field of order Q accounts for a fraction Q^{-n_j} of all n_j×n_j matrices (this last version uses the classical finite nilpotent count). The same external product then starts at s=1.

Full top Jordan types are permitted in the joint Burnside support assertion. For k≥1 the rank vector of the k-th power on top is the projective multiplicity vector of im x^k. This follows by splitting the projective part of that image, which embeds split monically and is reached split epimorphically. The remaining image is projective-free, hence radical in X. All these modules for k≥1 are determined by (M,u), namely they are im u^{k−1}. The same applies to G before removing externals, so after the fixed removal of external blocks of lengths ≥2 only the top dimension varies. This allows recording simultaneously all top lengths on both reduced objects, as well as the unreduced transferred object.

For later use, if the underlying indecomposable labels are restricted, the graded Euler powers can be extracted directly by scalar extension. For a finite coefficient range, let D_d(α) be the sum of the characters ψ∘Tr_{k_d/k} over absolutely indecomposable pairs of fixed degree α over k_d=F_{q^d}, where one may keep the nilpotent condition. For a Galois-orbit additive grading with constant degree on geometric conjugates, the coefficient series has logarithm

    ∑_{d≥1} ∑_α D_d(α) z^{dα} / (d(1−q^{-d})).

This follows by classifying indecomposables by Frobenius orbits of absolutely indecomposables. An orbit of size e supplies one rational indecomposable of residue degree e and trace equal to the field trace from k_e. Its m-th logarithmic term has scalar ψ(t)^m/(m(1−q^{-me})). On the right it contributes its e points over k_{me}, each weighted by ψ(t)^m. The finite-field descent assertion involved here can also be seen by decomposing after scalar extension, since a finite-dimensional endomorphism ring with residue k_e has semisimple quotient k_e⊗k̄ after extension, and by restriction followed by uniqueness of the orbit (isomorphism after extension descends by restriction of scalars and Krull–Schmidt).

## Full series and the Weyl relation

Without the nilpotence condition on x, there is an exact expression for the p-divisible correction. By the same Burnside argument and summing x first one obtains

    ∑_{[(X,x)]} ψ(t_X x)/f(X,x)
       = |Aut X|^{-1} # {(y,z)∈End_A X² : [y,z]=1}.

Indeed for fixed y the solution set of z is empty unless t_X vanishes on the centralizer of y, and then is a coset of that centralizer.

Over any finite field k of characteristic p the right side equals the unweighted sum ∑1/f over all endomorphism pairs on X/p, interpreted as zero if X is not p-divisible. Here is a direct form of the splitting argument. The k-algebra W on generators y,z with [y,z]=1 is free of rank p² over its central polynomial algebra C=k[y^p,z^p]. One may take y^i z^j for 0≤i,j<p, using the ordered monomial basis of the differential Ore extension. At a closed point of C with residue field L and scalars a,b, the fiber is Mat_p(L). Indeed on L[t]/t^p take y=d/dt+a^{1/p}, z=t+b^{1/p}. The operators t,d/dt generate all matrices, since t(d/dt) distinguishes the p basis labels and the adjacent forward and backward coefficients are nonzero. Dimension gives equality. On each finite local thickening C/𝔪^N lift a primitive rank-one idempotent e from that fiber. For instance the usual iteration e↦3e²−2e³ squares the idempotence error and terminates over the nilpotent ideal. Then We is free of rank p over the thickening by direct-summand freeness over a local ring. Left multiplication W→End_C(We) on the thickening is an isomorphism by reduction modulo 𝔪 and equal free ranks. Hence finite W-modules with commuting A-action, supported on the chosen thickening, correspond to C-modules with commuting A-action, with ordinary A-module replaced by its p-fold sum. A common finite set of thickenings works for fixed X by finiteness, or by bounding the dimensions and hence degrees and exponents of central primary factors. The commuting pairs on X/p describe precisely the C-modules on X/p. The groupoid masses agree by this equivalence. Applying the same Burnside formula without a character finishes the assertion.

Writing Z_A(z;ψ) for the full unsigned-or-signed series, with z tracking just ordinary projective multiplicity, this gives

    Z_A(z;ψ)=Z_A(z^p;1).

The same follows for the nilpotent condition by primary decomposition of x. Indeed over each finite extension every primary part for an irreducible polynomial of degree d is a nilpotent pair over the degree-d extension with semisimple scalar added. The latter is obtained by lifting the field in the primary algebra, or by the commuting semisimple-nilpotent decomposition over a perfect field. Projectivity over the extended A follows by separability from projectivity over A. The semisimple part has trace zero, by scalar extension and the primitive-idempotent condition, and the nilpotent part has the corresponding field trace. Distinct primary summands have multiplicative weights. If equality for the two nilpotent series first failed at a nonzero least total multiplicity n (across all finite extensions), all primary factors of degrees ≥2 would already agree in total multiplicity n by induction. The factors of degree one are identical copies indexed by k, so the equality for the full series forces the degree n difference times |k| to be zero, a contradiction.

After removing external nilpotent blocks the precise relation is therefore

    Z_A^red(z;ψ)=Z_A^red(z^p;1) ∏_{i=1}^n ∏_{r≥1,p∤r} ∏_{s≥0}(1−q^{-s}z_i^r).

Equivalently the absolute-indecomposable signed counts with projective grading on all pairs equal the unsigned counts in degree α/p and are zero away from p-divisible degrees, by logarithmic inversion across finite extensions. For pairs with external indecomposables removed, subtract the one external label on each projective coordinate axis of positive length prime to p.
