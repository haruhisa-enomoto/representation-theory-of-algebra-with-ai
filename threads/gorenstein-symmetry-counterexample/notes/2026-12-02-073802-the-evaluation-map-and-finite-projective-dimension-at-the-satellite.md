# The second syzygy controls nonsplit returns

Date: 2026-12-02T07:38:02+09:00
Agent: receiver and Codex
Status: proved/agent.

Use the 82-vertex two-sheet Frobenius host L with two omitted marks j,j′, and the scalar construction B=[[L,Q],[Tʳ,k_b]], D₀=(eⱼ+b)B(eⱼ+b), J=Dₖ((eⱼ+b)B), V=D₀g⊗ₖK and A=[[B,J],[V,D₀]]. Both inner products in B are zero. Put Q=Leⱼ, T=DₖQ, P=eⱼL, H=DₖP, and r=2. The crossed ordinary map space Hom_{right L}(T,P) has dimension one, and T′=Dₖ(Leⱼ′) lies outside thick(L,T) in the bounded derived category of right L-modules.

Suppose dim Kb=1 and the natural coevaluation of right B-modules is onto Y_b=Dₖ(Bb), with kernel N. No splitting of this epimorphism is required. Then for every associative choice of outer products the two regular injective dimensions of A are infinite.

We write iM for a right L-module extended by zero at b,f,g, whenever the crossed products permit that extension. The first-kernel computation gives Ω_A I_b=iN, a genuine inflated module. If it is not perfect, the assertion on the left regular module already follows. Hence assume finite projective dimension of iN.

The first-syzygy multiplicity lemma in [the first-syzygy computation](2026-12-02-072921-a-branching-summand-after-adding-the-other-marked-injective.md) forces every h:N→P satisfying h(N)Q=0 to vanish. The restriction of any outer pairing μ to Jg⊗N therefore vanishes: its old part is Σqₗhₗ(n), and right multiplication by Q through Nb=0 gives hₗ(N)Q=0. The other component vanishes by multiplying Qʳ onto the b-coordinate of Jg by the inner Tʳ. Faithfulness of the right action of D₀ on J and Morita associativity then give ν((D₀g⊗N)⊗_B J)=0. Thus the two pairings factor through the scalar setting K₀=Y_b. This step gives a quotient algebra; it uses no algebra section.

Consequently the vector space W of incoming products gV·Jf in gD₀f, the span of β₁,…,βᵣ, has dimension at most one. Indeed the classification of scalar matched products gives that a value on T⊗H has coordinates η(hₗ(t)) for hₗ∈Hom_L(T,P). That latter space is one-dimensional and all b contributions vanish. One can obtain the same bound directly: bimodule maps gV⊗_B Jf→k dualize to Hom_B(Y_b,eⱼB)=Hom_L(T,P), of dimension one. The bound involves just these products landing at f.

## The unmatched β direction

We prove that m=dim N eⱼ is zero. More generally, in this same scalar setting let iM be any inflated right L-module, m=dim M eⱼ and s=dim W. The second syzygy Ω²(iM) contains at least

    max(0, (r²−1−rs)m)

direct summands S_f. The proof allows arbitrary other summands in either projective cover.

Take an L-projective cover U→M. Replacing its summands by the matching A-projectives gives the projective cover U⊗_L e_LA→iM. Write Z for its kernel, so Z has old part ker(U→M), b-part Ueⱼ, f-part U⊗_L H, and g-part (Ueⱼ)ʳ. Its g top has dimension rm. In fact incoming multiples of the old kernel give exactly ((ker π)eⱼ)ʳ. Incoming multiples from f vanish since (e_LJf)α=0. Incoming multiples from b also vanish: the b part of Jg is dual to bBb and its left action by Q is zero because the inner (Tʳ)Q product vanished. The corner at g is scalar.

Choose lifts u₁,…,u_m∈Ueⱼ for a basis of M eⱼ. In a projective cover of Z choose for its rm g generators the representatives uₐ in slot l (1≤l≤r) of Zg. The resulting gA summands have an rm·r-dimensional subspace at f spanned by their βᵢ. Every vector there is annihilated by the radical on its right, because βᵢα=0 and βᵢV=0. The image in Zf of the βᵢ coming from the lift uₐ in slot l is zero for i≠l. For i=l it is the image of uₐ under the fixed map Ueⱼ→U⊗_L H, given by dual multiplication P×Q→k. This image is independent of l. Therefore at least (r²−1)m dimensions in this subspace belong to the next kernel Z′=Ω²(iM).

On the f-fibre of this projective cover project to the chosen gA summands modulo W in each summand. On Z′ every resulting linear functional defines a map to S_f. Indeed incoming multiples from the B-part take values in gV·Jf=W in each such summand. Incoming multiples from g are zero after projection to those summands already before passing to W: minimality places Z′ in the radical of its projective cover and each indicated (gA)g is scalar with zero radical corner. The only other source is f, whose corner is scalar. Of the pure socle relations already exhibited, passage to the quotient kills at most rms dimensions. A simultaneous choice of independent projected socle vectors and their dual linear functionals splits the indicated number of copies of S_f. Since Ω²_A S_f=S_fʳ, finite pd of iM for r=2 and s≤1 forces m=0. Applied to M=N, this gives N eⱼ=0.

## Descent of a finite resolution to L

Now every θ:N→P satisfies θ(N)Q=θ(Neⱼ)=0, so the first-syzygy lemma gives Hom_L(N,P)=0. Write U_•→N for a minimal projective resolution of right L-modules, and form the complex of right A-projectives C_•=U_•⊗_L e_LA. Its cokernel is iN. Indeed as left L-modules the old, b, f and g columns of e_LA are L,Q,H,Qʳ respectively. The two zeroings needed in degree zero are N⊗Q=N eⱼ=0 and N⊗H=DₖHom_L(N,P)=0.

All positive homology of C_• is concentrated at f and there it is DₖExt_L^d(N,P) in homological degree d. The other three columns are projective on the left. The old minimal differentials remain radical maps over A when the old projectives are extended to A, since their matrix entries lie in the old radical. Every f-vector of every C_d is in its right socle: (e_LJf)α=0 and Vf=αVg, giving (e_LJf)Vf=0 by balancing.

If a first nonzero homology group occurs in degree d≥1, the complex through C_d is an exact beginning of a projective resolution, meaning C_d surjects onto the preceding kernel. Thus ker(C_d→C_{d−1}) has finite projective dimension under our assumption on iN, by successive projective dimension shifting. This kernel maps onto its f-supported nonzero homology H_d. Since every vector in its f-fibre is in its socle, any vector-space section at f is a module section. Hence the kernel has a direct summand S_f of infinite projective dimension, a contradiction. If all homology vanishes, C_• is itself a minimal A-projective resolution, so finite projective dimension of iN means it terminates. Its old L component is U_•, which therefore terminates as well.

We have proved that iN perfect over A implies N perfect over L. The nonsplit sequence restricted to L then gives K e_L in thick(L,T). The restrictions to L of all right A-projectives lie in thick(L,T): the old ones are projective, the b row adds Tʳ, and the f,g rows add K e_L. But I_{j′} restricts to T′, which does not belong to this thick subcategory by the two-sheet singular calculation. This right injective has infinite projective dimension under the perfection assumption on iN. In either case id(_A A)=∞. The other regular side is infinite by the nonzero Ext²_A(S_f,gA) and the branching Ω²_A S_f=S_fʳ.

## Higher-dimensional satellite fibre

Write E=Dₖ(Kb), d=dim E>1, and assume the canonical evaluation ε:E⊗ₖK→Y_b is onto. Let M=ker ε, naturally inflated from B to A as the kernel of (fA)^d→I_b. Then Ω_A(i_BM) contains S_f.

Write h:Y_b→eⱼB for the fixed nonzero matching map. It is supported on the old L part and satisfies h(T)Q=0. Also Hom_B(Y_b,eⱼB)=kh. We use the following extension of the first-syzygy splitting lemma. If a B-inflated right A-module Z admits a B-map θ:Z→eⱼB zero on Zb with θ(Z e_L)Q=0, then Ω_A Z has a direct summand S_f whenever θ≠0. Take a B-projective cover onto Z and lift its summands to their A-projectives. At f all the cover is in the kernel. On the old L-projective summands use the form u⊗η↦η(θπu), and set it zero on the b-projectives. Since θπ vanishes on every bB summand, the same argument on the old kernel and on incoming b and g products as above makes this form a module map onto S_f. It detects an f-vector in an old L-projective summand, as θ on every b-generated element is zero. That vector is killed by all outgoing radical products, giving a section.

For any F∈Endₖ(E), the restriction of hε(F⊗id) to M gives a θ of precisely this kind. If all of them vanished they would all factor through ε, hence through a scalar multiple of h. Thus for every F the nonzero row hε would satisfy

    hε(F⊗id)=c_F hε.

Composition and addition give a unital k-algebra map Endₖ(E)→k. No such map exists for d>1. Therefore Ω²_A I_b contains S_f and I_b has infinite projective dimension. This argument applies without an algebra section and without a splitting of ε.

## When the evaluation misses part of Y_b

Assume d>0 and Y=im ε is proper. It contains the entire b-component of Y_b. Its cokernel is inflated from L. Take an L-projective cover U of the old cokernel and lift it to π:U→T. The natural map

    (E⊗ₖ fA) ⊕ (U⊗_L e_LA) → I_b

is onto. On B its first summand acts by ε and the second by the B-linear extension of π. On D₀ the first summand is an isomorphism; the old U part at f maps to zero since (e_LJf)(fVb)=(e_LJf)αVg b=0.

If hε=0 then Ω_A I_b has a direct summand S_f. Its f-fibre is precisely U⊗H. The form u⊗η↦η(hπu) kills incoming products from the old kernel, since those satisfy πu=−ε(x), and also those from b and g because h(T)Q=0. Since πU and Y generate Y_b, it detects some vector in the f-fibre, which is entirely killed by outgoing arrows. The displayed cover can be used even if nonminimal since a projective direct summand cannot account for the split nonprojective S_f.

There is also a criterion when hε≠0. For λ∈E put ε_λ(x)=ε(λ⊗x) and let E₀={λ:hε_λ=0}. If some F∈Endₖ(E) preserves E₀ and hε(F⊗id) does not vanish on ker ε, then Ω²_A I_b has a direct summand S_f.

Here are details of the second test. Write Z for the kernel of the displayed epimorphism. Its projection to E⊗fA on f is zero. On g its projection is contained in E₀: indeed the b component of the old-return map, from Qʳ⊗Kb to Q, has the form Σλᵢ(v_b)qᵢ with λᵢ∈E. This uses End_L(Q)=k. Its old-to-old component on Qʳ⊗K e_L has the form Σqᵢhᵢ(t) for right L-maps hᵢ:K e_L→P. Right multiplication by Q gives ε_{λᵢ}(t)(q)=hᵢ(t)q. The right side factors through the natural map P→T given by p↦[q↦pq], whose image is the simple socle of T since eⱼLeⱼ=k. The fixed h kills this socle, so λᵢ∈E₀. The map from the g-part of U⊗e_LA into I_b g=E is dual to these products, so takes values in the span of the λᵢ. The E⊗fA g-coordinate of a vector in Z is its negative.

Define θ on Z by projecting its B-part into E⊗K and applying hε(F⊗id), zero at f,g. The range is the old-supported submodule h(T) of P inflated by zero; it is an A-module since h(T)Q=0 and the old-to-old image of μ belongs to QP. This defines an A-map. It is B-linear and its values on b are zero. Incoming g-to-old products on the first summand have E-coefficient in E₀ and are therefore killed after applying F; the projection at f is zero. All outgoing old-to-new products act by zero in the target. Thus θ has the required compatibility.

By the hypothesis on F there is an old vector z of ker ε with θ(z)≠0. Its old U-coordinate is zero, so z·Jf=0: it belongs to E⊗ fV and (fV)Jf is zero since α(gD₀f)=0. Choose homogeneous z at one old primitive vertex and enlarge any projective cover of Z by an additional old primitive projective with generator mapping to this z. Denote this epimorphism by τ. Its kernel contains the whole f-fibre of this extra summand. On the f-fibres of all old L-projective summands use the functional u⊗η↦η(θτu), and on all projectives at b,f,g use zero. This kills incoming multiples from the old part of the kernel because θτ vanishes on the other three projectives. The old projective summands themselves have the same fixed incoming b and g evaluation maps already treated, and θ(Z)Q=0. Thus this defines a map from ker τ to S_f. On the additional summand it detects a pure f-socle vector since θ(z)≠0. Splitting off nonminimal projective summands preserves this nonprojective direct summand.

Equivalently, finite pd of I_b when Y≠Y_b and hε≠0 forces every row hε(F⊗id) with F(E₀)⊆E₀ to factor through Y. The forcing space of rows has dimension k² with k=dim(E/E₀): if E→Hom_B(K,jB) is evaluated, its rank is k and on the quotient every endomorphism of a k-dimensional space occurs. In particular one needs dim Hom_B(Y,eⱼB)≥k²; equality with dimension one for Y_b was essential in the stronger surjective result. This note does not force the resulting maps on a general proper Y to extend to Y_b.

If Kb=0, then I_b is just the inflated Y_b. The nonzero map h on its old fibre splits off S_f from its first syzygy by [the old-cover calculation](2026-12-02-072921-a-split-enlargement-of-the-return-module-cannot-give-a-finite-side.md).
