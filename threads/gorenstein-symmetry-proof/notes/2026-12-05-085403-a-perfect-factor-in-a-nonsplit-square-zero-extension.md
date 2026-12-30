# Nonsplit exterior coefficients with scalar return

Date: 2026-12-05T08:54:03+09:00
Agent: Codex subagent return_class
Status: proved/agent

Let 0→I→A→B→0 be a finite-dimensional square-zero extension with I=DU⊗ₖT and U,T nonzero finite right B-modules. No algebra section is assumed. All statements below work over any field.

## The scalar return persists

If RHom_B(T,U)=k[−d] for d≥0, then

    dim Ext_A^n(T,U) = 1 for n=d+j(d+1), j≥0, and 0 otherwise.         (1)

For F=T⊗ᴸ_A B, H⁰F=T and H⁻ʲF=D Ext_A^(j−1)(T,U)⊗T for j≥1 by tensoring I→A→B; the multiplication map in degree zero vanishes for inflated T. The hyper-Ext spectral sequence E₂^(p,q)=Ext_B^p(H⁻ᑫF,U) converges to Ext_A^(p+q)(T,U) and is supported on the single column p=d. Thus its dimensions e_n satisfy e_n=δ_(n,d)+e_(n−d−1) with negative subscripts set to zero. The extension class cannot cancel the scalar return in either orientation.

## A perfect factor suffices for finite finitistic dimensions

If B is Iwanaga–Gorenstein and either U or T is perfect over B, both little finitistic dimensions of A are finite. In particular A satisfies Gorenstein symmetry. This assertion allows arbitrary return Ext and arbitrary extension class.

Construct the ordinary matrix algebra

    Γ = [ A   DU ],       e=1_A,    f=1_k.
        [ T    k ]

The off-diagonal modules use A→B. The first pairing is DU⊗T=I→A and the reverse pairing T⊗_A DU→k is zero. The Morita context identities hold since I annihilates both off-diagonal modules. The multiplication Γf⊗ₖ fΓ→ΓfΓ is an isomorphism: on its four blocks it is the prescribed inclusion onto I and the three scalar unit identifications. Thus Γ/ΓfΓ=B and B has projective dimension at most one on either side over Γ. Write S for the simple at f, so Γ/ΓeΓ=k.

First, findim_r Γ ≤ findim_r B+2 whenever findim_r B<∞. If N is a finite right Γ-module of finite projective dimension, Z=N⊗ᴸ_Γ B is B-perfect and can have homology only in degrees 0 and −1. Over B its bounded minimal projective complex can start no lower than −1−findim_r B: the cokernel of the differential into degree −1 has finite projective dimension and truncates the exact tail (with the degree-0 module used if the complex has no term in degree −1). Inflating therefore represents Z by Γ-projectives in degrees [−2−findim_r B,0]. The triangle

    Nf⊗fΓ → N → infl Z →

comes from ΓfΓ→Γ→B and has projective first term. Thus pd_Γ N≤findim_r B+2. The opposite bound holds as well.

We give the corner estimate that transfers this bound. For a finite right A-module M of finite projective dimension p, extend its minimal projective resolution by −⊗_A eΓ to a bounded minimal complex P of right Γ-projectives, still of length p. Minimality holds since e rad(Γ)e=rad(A). The complex RHom_Γ(P,S) vanishes termwise. Its negative cohomology modules are all finite sums of S since restriction to e recovers the resolution of M. If S has finite injective dimension or finite projective dimension over Γ, let m=max{j:Ext_Γ^j(S,S)≠0}, which is a finite nonnegative number. Let H⁻ᑫP be the bottom nonzero cohomology. If P has negative cohomology, q>0. The hyper-Ext term

    E₂^(m,q)=Ext_Γ^m(H⁻ᑫP,S)

is nonzero. It has no incoming differential. Every possible outgoing target in another positive q-row is zero because its first index exceeds m and that row is a sum of copies of S. The only remaining possible exit is to Ext_Γ^(m+q+1)(H⁰P,S). The abutment vanishes, so this latter group must be nonzero. If id_Γ S is finite it follows q≤id_Γ S−m−1. If instead pd_Γ S is finite, the negative cohomology of P is all perfect, hence H⁰P is perfect and pd_Γ H⁰P≤findim_r Γ. It follows q≤findim_r Γ−m−1 in this case. If all negative cohomology vanishes use q=0. Truncating the exact projective tail below −q now gives p≤q+findim_r Γ, uniformly in M. This proves finite right finitistic dimension of A.

The two short exact sequences over Γ

    0 → infl T → fΓ → S → 0,           0 → S → D(Γf) → infl U → 0

show pd_Γ S finite when T has finite B-projective dimension, and id_Γ S finite when U has finite B-injective dimension. Indeed inflation of B-projectives increases projective dimension by at most one, and its dual statement holds for injectives. When B is Iwanaga–Gorenstein either U or T perfect gives a sufficient condition on both sides, since the opposite coefficients are DT,DU and finite injective dimension agrees with perfection over B. This proves the assertion. To pass from two finite finitistic dimensions to Gorenstein symmetry, use the usual cosyzygy argument: if id(_A A)<∞, the right injectives have bounded finite pd, all right regular cosyzygies have finite pd, and if right id were infinite their projective dimensions would grow without bound, contradicting findim_r A<∞. The other implication is its opposite.

## Frobenius bases

Suppose B is Frobenius and the return is as in (1). If id(_A A)<∞ then ν_B T≅U as ordinary B-modules. The same necessary condition follows from finite right regular dimension by duality. In particular, if B is symmetric then a genuine nonsplit extension of this kind has both regular dimensions infinite.

To see this, for every primitive injective P_i=D(Be_i) let J_i=D(Ae_i) and V_i=D(Te_i). The exact sequence

    0 → P_i → J_i → V_i⊗U → 0

identifies Ext_A^(n+1)(P_i,U) with (Te_i)⊗Ext_A^(n+2)(U,U) for all sufficiently large n since J_i is perfect. Frobenius implies P_i is B-projective. Choose a projective A-lift with quotient P_i. Its kernel is (P_i⊗_B DU)⊗T. Its Hom sequence gives

    Ext_A^(n+1)(P_i,U) = Hom_B(P_i,U)⊗Ext_A^n(T,U),      n≥1.

Both identities are natural in maps between P_i. For the first, lift the corresponding maps of B-injectives to maps between the A-injectives using representatives in A of the coefficient matrices. For the second, use projectivity to lift maps between quotient projectives to their lifts; the actions on the ideal-kernels are precisely the induced maps tensored with I. At the sum P=DB these identifications thus intertwine the right B-actions and give

    T⊗Ext_A^(n+2)(U,U) ≅ ν_B⁻¹U⊗Ext_A^n(T,U)

as ordinary B-modules. Choose arbitrarily large n≡d mod d+1 and use (1). It follows ν_B⁻¹U≅T^a for some positive a. Applying Ext_B^d(T,−) to U≅(ν_B T)^a yields 1=a·dim Ext_B^d(T,ν_B T), so a=1. The equivalent condition on the opposite algebra follows from ν_op D=Dν⁻¹. If ν_B T≅T, the return is then the ordinary self-Ext of T. Nonzero End(T) forces d=0, and Ext²_B(U,T)=0. The extension class must vanish and the algebra extension splits. This applies to all symmetric B. More generally if ν_B²T≅T then Ext²_B(U,T)≅Ext²_B(T,U) rules out a nonsplit algebra of finite one-sided regular dimension unless d=2.

## Return degrees at least the homological width of the coefficient

Let B be Iwanaga–Gorenstein and V=ν_B⁻¹U∈Dᵇ(B). If HʲV is supported in [a,b] with b−a<d+1, finite left regular dimension of A forces ν_B T≅U[h] for some h≥0. In particular this holds for every d at least the Gorenstein dimension of B.

Put L=d+1 and Z=RHom_A(B,U), with its right B-action by precomposition. Its cohomology is U in every degree mL, m≥0, and zero elsewhere. Indeed redo the proof of (1) with source B: the q=0 row of the hyper-Ext sequence is U at p=0 only; all q>0 rows have the sole entry Ext_A^(q−1)(B,U)⊗Ext_B^d(T,U) at p=d. Thus there are no nonzero differentials or coincident total degrees, and one gets the claimed recurrence as B-modules by naturality in left multiplications on B. For P=DB the hyper-Ext sequence from Ext_B^j(P,H^qZ) to Ext_A^(j+q)(P,U) has rows at q=mL, with j in [a,b]. No differential between rows can occur (it would increase j by at least L+1), and each total degree occurs at most once. Thus Ext_A^(mL+j)(P,U)≅HʲV as right B-modules for j∈[a,b]. With all right A-injectives perfect, the first sequence in the Frobenius argument gives

    HʲV ≅ T⊗Ext_A^(mL+j+1)(U,U)

for m large. Each nonzero HʲV is a sum of copies of T. Negative self-Hom vanishing of V forces a single cohomology degree h by mapping the highest nonzero cohomology to the lowest through their common summand. This h is nonnegative since HʰV=Ext_B^h(DB,U). Write HʰV=T^t. Then U=U₀^t with νT=U₀[h], and 1=dim Ext_B^d(T,U) forces t=1.

## The coefficients in the singularity category

Let B be Iwanaga–Gorenstein. Without any restriction on return Ext, finite id(_A A) implies U∈thick(T) in D_sg(B). In the scalar-return case, if νT=U[h] as above, the two ordinary self-Ext spaces Ext*_B(T,T) and Ext*_B(U,U) are then finite-dimensional in total.

For the first assertion inflation identifies D_sg(B) with D_sg(Γ). Indeed Γ→B is a homological epimorphism by its displayed projective ideal resolution; on the singularity category the inflation-reduction counit/unit are isomorphisms by the triangle with projective first term used in the finitistic dimension bound. Both functors preserve bounded and perfect complexes since B has two-sided finite Γ-projective dimension. In D_sg(Γ) we have S≅infl T[1] by the sequence defining S. For each retained primitive e_i, the natural map

    D(Ae_i)⊗ᴸ_A eΓ → D(Γe_i)

has perfect source by finite left regular dimension of A. Its cone is bounded and has cohomology supported at f since restriction to e is an isomorphism. Thus D(Γe_i) belongs to thick(S) in D_sg(Γ). Dualizing the scalar ideal sequence at e_i gives

    0 → infl D(Be_i) → D(Γe_i) → D(Te_i)⊗D(Γf) → 0.

The first term is perfect. Choose Te_i≠0 to conclude D(Γf)∈thick(S). The quotient of the socle copy of S in D(Γf) is infl U, proving the assertion.

For aligned scalar return, the finite-support term of the complete-resolution triangle for Hom_B(T,T) is dual to RHom_B(T,νT)=k[h−d], so it is bounded. In particular Hom_sg(T,T[n])=0 for all sufficiently negative n. The same vanishing holds with target any object of thick(T), including the Serre image ST=U[h−1]. By Serre duality Hom_sg(T,T[n]) also vanishes for sufficiently positive n. The same triangle now shows bounded ordinary self-Ext, and ν identifies the ordinary self-Ext of T and U.

In fact for arbitrary bounded return Ext_B^*(T,U), finite left regular dimension forces Ext_B^n(U,U)=0 for n≫0, with no alignment hypothesis. High ordinary Ext agrees with singular Hom over an Iwanaga–Gorenstein algebra, and the class of sources X with Hom_sg(X,U[n])=0 for n≫0 is thick and contains T. The opposite implication from finite right dimension gives bounded self-Ext of T. Therefore Gorenstein symmetry for A follows whenever B has the property that eventual self-Ext vanishing implies perfection.

If either T or U is shift-periodic in the singularity category, bounded return already gives Hom_sg(T,U[n])=0 for every n by periodicity. The same conclusion holds if either coefficient is zero in that category. Finite left dimension now makes U zero there since U∈thick(T); finite right dimension makes T zero there by the opposite algebra. The perfect-factor theorem gives symmetry and then perfection of both coefficients whenever either regular dimension of A is finite. In particular this applies to every Iwanaga–Gorenstein B of finite Cohen–Macaulay type: the shift permutes a finite set of indecomposable stable Gorenstein-projective modules, so every object of its singularity category is periodic.


Under the bounded-return hypothesis, if B is split of radical cube zero over a field algebraic over a finite field, eventual self-Ext vanishing of the coefficient forced by either finite side implies its perfection by [the two-layer syzygy theorem](2026-12-05-084823-eventual-self-extension-vanishing-bounds-the-two-layer-syzygies.md). Thus every such nonsplit extension of an Iwanaga–Gorenstein B satisfies symmetry.
