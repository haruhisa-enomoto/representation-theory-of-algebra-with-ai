# Nonsplit extensions by a projective right ideal

Date: 2026-12-04T14:38:44+09:00
Agent: Codex
Status: proved/agent. Independent audit deferred. Owner check pending.

Let A be a finite-dimensional algebra over any field, I a nilpotent two-sided ideal projective as a right A-module, B=A/I, and V=I/I². No algebra section is assumed. Write D for field duality. Suppose B is Iwanaga–Gorenstein, so its two regular injective dimensions are finite.

1. The right regular injective dimension of A is finite precisely when V has finite projective dimension on the left over B. In that case both regular dimensions of A are finite.
2. If I²=0, finite left regular injective dimension of A also implies that V has finite projective dimension on the left over B. Thus Gorenstein symmetry holds for every such square-zero extension, including nonsplit ones.

3. If A→B admits an algebra section, symmetry holds for arbitrary nilpotence index. Such a section exists for every symmetric quotient B in these hypotheses. Over a field on which A is split basic, symmetry also holds for arbitrary nilpotence index if the ordinary Cartan matrix of the Gorenstein quotient has rational rank at most two.

The [degree-zero descent theorem](2026-12-04-141607-gorenstein-asymmetry-descends-to-the-degree-zero-quotient.md) treats a different hypothesis under which a grading is available.

## Perfection over the quotient

This calculation does not need B to be Gorenstein. For q≥1 multiplication identifies I^{⊗_A q} with I^q, which is right A-projective. Indeed the tensor of bimodules that are right projective is right projective, and I⊗_A− preserves each injection I^{q−1}→A. Reduction gives a right B-projective module V. Its ordinary and derived B-tensor powers agree, and

    V^{⊗_B q} ≅ I^q/I^{q+1}.

For the induction step, tensor I→I/I² on the left by the right flat I^{q−1}. The quotient is I^q/I^{q+1}, and the left action on I/I² factors through B. A sufficiently high tensor power of V is zero.

The right A-projective resolution 0→I→A→B→0 gives a canonical bimodule truncation triangle for T=B⊗ᴸ_A B,

    V[1] → T → B → V[2].

It can have a nonzero connecting morphism over the enveloping algebra. It splits on forgetting either action, since B is projective over itself. In particular B as a left A-module is perfect precisely when V as a left B-module is perfect. Indeed B⊗_A− preserves minimality and detects nonzero terms of a minimal left projective A-resolution, since I lies in rad A. Thus perfection of T on the left detects perfection before reduction.

For every bounded complex M of finite right B-modules, M is B-perfect precisely when its inflation is A-perfect. Inflation preserves perfection since B_A has projective dimension at most one. Conversely, P=M⊗ᴸ_A B is perfect over B if M is A-perfect. Put M_q=M⊗ᴸ_B V^{⊗q}. Tensor the bimodule triangle on the left with M and on the right with V^{⊗q} to obtain

    M_{q+1}[1] → P⊗ᴸ_B V^{⊗q} → M_q → M_{q+1}[2].

The middle terms are perfect because V^{⊗q} is right B-projective. For large q the outside terms are zero. Descending induction gives perfection of M. Furthermore B_A generates all right perfect A-complexes. The filtration of A by powers of I has layers in add(B_A).

## The two regular dimensions

Suppose B is Iwanaga–Gorenstein. If V is left B-perfect, all its tensor powers are left B-perfect as well, by tensoring finite projective resolutions. They are right B-projective. Over B, every finite module of finite injective dimension is perfect, since the finite injectives are summands of sums of DB and are perfect. Thus the duals of all layers of A, including B, are perfect on both sides over B. Both inflations of B are A-perfect by the preceding section. The dual filtration gives perfection of DA on both sides over A.

Conversely suppose id(A_A)<∞. In 0→I→A→B→0 the first two right modules are projective, hence of finite right injective dimension over A. Thus B_A has finite injective dimension and its dual is left A-perfect. Since B is Gorenstein, the left regular B-module belongs to thick(DB) in the bounded derived category of B. Inflation gives that B is left A-perfect. The triangle for T now gives perfection of V on the left over B. This proves the first assertion for every nilpotence index.

Finally take I²=0 and suppose id(_A A)<∞. The right B-module DB is B-perfect, hence A-perfect by inflation. The right A-module DA is perfect by hypothesis. The dual of 0→I→A→B→0 now gives that DI is right A-perfect. Since I²=0, DI is inflated from B. Perfection detection above makes it right B-perfect. Thus I has finite left injective dimension over B and is left B-perfect. The general sufficiency implication applies.

## Split extensions without a grading

Temporarily suppose only that A→B has a unital algebra section, retaining the projective right ideal and nilpotence hypotheses. Regard A and I as ordinary B-bimodules. Their filtrations by powers of I have right B-projective layers V^{⊗q}, so the filtrations split as right modules. In particular A_B and I_B are projective.

The B-tensor powers I^{⊗_B n} vanish for all large n. Filter each product by the layers of its factors in turn. Every tensor of earlier factors or layers is right B-projective, so tensoring the filtration of the next left factor is exact. When filtering an earlier right factor, each layer is right B-projective, so tensor with any remaining factor also preserves these short exact sequences. This gives a finite filtration with quotients V^{⊗s}, where s≥n. These quotients vanish once n reaches the nilpotence index.

If id(_A A) is finite, restriction to B preserves finite left injective dimension because its left adjoint A⊗_B− is exact. Thus B and I have finite left injective dimension over B, since the section splits the quotient as a B-module. When B is Iwanaga–Gorenstein, I is then left B-perfect. Use the reduced relative bar resolution of the right A-module B. Its n-th term is I^{⊗_B n}⊗_B A, which is right A-projective. Exactness follows from the split augmentation: the ordinary bar contraction inserts the unit, and normalization removes precisely the factors in the section of B. After tensoring with B it is a bounded complex of left B-perfect terms I^{⊗_B n}. Hence T is left B-perfect and so is V by its triangle. The preceding theorem gives finite regular dimensions on both sides of A.

There is also an oriented descent statement over an arbitrary B. Finite left dimension descends by restriction. If A has finite right dimension then B_A has finite right injective dimension by 0→I→A→B→0. For inflated M,N the map Ext_B^i(M,N)→Ext_A^i(M,N) is split injective, since restriction along the section is inverse on the inflated Yoneda extensions. Taking right modules and N=B shows that finite right regular dimension also descends. Together with the Iwanaga–Gorenstein case, a split quotient under these ideal hypotheses preserves the orientation of any failure of symmetry from A down to B, with no grading on A required.

## Splitting over a symmetric quotient

Let B be symmetric. We show that HH^i(B,W)=0 in every degree i≥0 for every tensor-nilpotent B-bimodule W that is projective on the right. The proof uses induction on the number of simple types. Choose f to be a sum of one primitive idempotent for each type in W_B. The zero module is immediate. If W_B contained all projectives up to finite sums and summands, then W⊗_B− would be an exact faithful functor on left modules, contradicting tensor nilpotence of a nonzero W. Hence the corner Γ=fBf has fewer simple types.

Set N=Wf. It is right Γ-projective and W=N⊗_Γ fB by evaluation on add(fB). The restricted symmetrizing functional on Γ is nondegenerate. Multiplication identifies fB with Hom_{Γᵒᵖ}(Bf,Γ): composition with the symmetrizing functional on Γ identifies this map with the perfect scalar pairing of fB and Bf. Since N is right Γ-projective and Γ is symmetric,

    W ≅ Hom_{Γᵒᵖ}(Bf,N) ≅ RHom_{Γᵒᵖ}(Bf,N)

as B-bimodule objects. Derived tensor–Hom adjunction twice gives

    RHom_{Bᵉ}(B,W) ≅ RHom_{B⊗Γᵒᵖ}(Bf,N)
                    ≅ RHom_{Γᵉ}(Γ,fWf).

The first step uses B⊗ᴸ_B Bf=Bf. In the second, Bf⊗ᴸ_Γ Γ=Bf and Hom_B(Bf,−)=f(−) is exact. The bimodule fWf is right Γ-projective as a summand of Wf. Its n-th tensor power over Γ is f W^{⊗_B n} f, by repeatedly using W=Wf⊗_Γ fB. It is therefore tensor-nilpotent. Induction over the symmetric corner gives the claimed vanishing.

Apply the vanishing to W=V^{⊗q} for every positive q. Starting with B=A/I, lift a section B→A/I^q to B→A/I^{q+1} by pulling back the latter square-zero extension. Its B-bimodule kernel is I^q/I^{q+1}=V^{⊗q}, irrespective of the previous choice of section. The failure of multiplicativity of a unital vector-space lift is a normalized Hochschild two-cocycle. Since HH²(B,V^{⊗q})=0, a linear correction yields a multiplicative lift. Nilpotence ends the induction at A. Thus every extension in this note with symmetric quotient has a section and satisfies symmetry. [Hochschild classification of square-zero extensions, §9.3](https://math.mit.edu/~hrm/palestine/weibel/09-hochschild_and_cyclic_homology.pdf)

## The Cartan rank bounds the number of ideal layers

Suppose A is split basic, identify the primitive labels of A and B, and give each Cartan matrix C its right-projective dimension rows. Define N_{ij} as the multiplicity of e_jA in the projective e_i I. Thus e_iV has the same projective multiplicities over B. In particular V^{⊗q} has multiplicity matrix N^q, and the nilpotence index m (the least q≥1 with I^q=0) is also the least q with N^q=0. Indeed if I^q/I^{q+1}=0 then nilpotence gives I^q=0. The projective presentation of each e_iB gives C_B=(1−N)C_A.

In any split basic algebra with either regular dimension finite, the rational row space of C and of Cᵀ coincide: projective resolutions of all injectives on the finite-projective-dimension side give one inclusion, and the ranks agree. If both A and B each have at least one finite regular dimension, write U for the common row space of C_B and C_Bᵀ. The equation just proved gives row(C_A)=U, and transposition now gives U(1−Nᵀ)=U. In particular U is invariant under Nᵀ. The sum u of the rows of C_B is strictly positive in every coordinate. Since N is nonnegative, u(Nᵀ)^{m−1} is nonzero. The m vectors u,uNᵀ,…,u(Nᵀ)^{m−1} are linearly independent: a dependence, multiplied by the largest power preserving its first nonzero term, would kill the last vector. All lie in U. Thus m≤rank C_B. For an Iwanaga–Gorenstein quotient of rank at most two, any finite side forces I²=0 and the square-zero theorem applies.

## A twelve-dimensional nonsplit example over every field

Take C to be the radical-square-zero algebra of the directed two-cycle u→t→u with arrows a,b in that order, composing paths in traversal order. The functional on C equal to one on both arrows and zero on the vertices is Frobenius, by pairing the vertex and arrow bases. Put E=k[ε]/(ε²), B=C⊗E, and W=S_u⊗ₖ e_tC with simple left C-action on S_u. The vector w=1⊗b has both supports at u and is annihilated by each radical action. Hence there is a C-bimodule map ι:C→W taking 1 to w. Put I=W⊗E with the exterior E-actions.

Take A=B⊕I as a vector space. Give I square zero with the prescribed bimodule actions, and modify multiplication on B by the normalized cocycle

    α(x⊗ε,y⊗ε)=ι(xy)⊗1,       α(x⊗1,y⊗ε)=α(x⊗ε,y⊗1)=α(x⊗1,y⊗1)=0.

This is a Hochschild cocycle because ι is a bimodule map and the E-cocycle with value 1 on (ε,ε) is realized by k[ε]/(ε⁴) as an extension of E by the ideal (ε²). The resulting algebra has dimension 8+4=12. The lifted idempotent e_t has e_tI=0 and e_tA=e_tB as right A-modules. The right ideal I is isomorphic to e_tB on inflation, hence is A-projective.

The element e_u⊗ε of B has square zero. Every lift has square w⊗1 modulo W⊗εE, since the cross terms with I belong to W⊗εE. Thus no algebra section exists over any field. The quotient B is Frobenius. On restriction to C the left module I is a nonzero sum of S_u, which has infinite projective dimension over the self-injective C. Restriction takes B-projectives to C-projectives. Hence I has infinite left B-projective dimension, and both regular injective dimensions of A are infinite by the theorem.
