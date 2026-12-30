# The regular dual of the terminal support and a dual-number complement

Date: 2026-12-04T21:57:36+09:00
Agent: Codex subagent cubic_rows
Status: proved/agent

Let B be a split basic finite-dimensional algebra with left regular injective dimension two. Let f be a single deleted primitive, e=1−f, and C=B/BfB the support quotient of V=Ext²_(right B)(DB,B). Suppose C has left arrows x,y:s→q and z:q→t, with relation zy=0, and D=fBf=k[ε]/(ε²). Write X=fBe, Y=eBf, N=YX and I=BfB. Suppose XY=kε. Every product here stands for the linear span of the indicated products.

If εX=0 or Yε=0 then id(B_B)=2. In an unresolved failure both X and Y must have genuine free D-summands, and X must also have a nonfree summand. For each old label i define the integers

    X_i=fB e_i,        Y_i=e_i Bf,
    c_i=dim X_i,       a_i=dim εX_i,       n_i=dim e_t N e_i,
    r_i=rank(X_i×Y_i→kε),                   ρ=r_q−r_s.

Then a failure requires ρ∈{−1,1} and the three column vectors n,a,c in old-label order s,q,t form a unimodular integer matrix. Failure of either integral condition forces strict socle inequality, including when both actions are nonzero.

## Regular Ext of the entire support quotient

Suppose that B fails. Then V=E^m, where E has fibres of dimension one and x=z=1,y=0. The canonical multiplicity module W=Hom_B(E,V) on the right is Hom_B(S_t,B). The complex F=[C e_q→C e_s] with right multiplication by y has zero derived regular dual over B. The generic Kronecker module G at s,q likewise has DB⊗ᴸ_B G=0. [Terminal-leaf calculation](2026-12-04-211725-the-socle-test-for-a-two-arrow-support-with-a-terminal-leaf.md) · [Yoneda cone](2026-12-04-212615-the-terminal-socle-map-and-products-through-deleted-vertices.md)

Put L_i=Ext^i_B(C,B) as left C-modules, and L=L₀={b∈B:Ib=0}. The functorial terminal projective row gives D Ext²_B(C,B)=Hom_B(V,C)=0: Hom_C(E,C) is the kernel of y on the s-fibre of the left regular C-module, where it is injective. There is no higher Ext by the regular-dimension bound. Since F has zero derived regular dual, y:(L_i)_s→(L_i)_q is an isomorphism for i=0,1. The relation now gives z=0 on each. The one-relation formula

    Ext²_C(A,T)=Hom_k(ker y_A,coker z_T)

also shows that pd_C L₁≤1, since y is injective there and gl.dim C≤2. Thus the two-cohomology object RHom_B(C,B) splits into L and L₁[−1] in the derived category of left C-modules. The truncation obstruction lies in Ext²_C(L₁,L)=0. Adjunction and the terminal row give for every finite left C-module A

    m·dim ker y_A = dim Ext²_B(A,B)
                 = dim Ext²_C(A,L) + dim Ext¹_C(A,L₁).

The first summand on the last line equals m·dim ker y_A by z_L=0 and L_t=W. Hence L₁ is injective over C. Moreover 0=Ext³_B(A,B)=Ext²_C(A,L₁) forces (L₁)_t=0 by taking A=S_s. An injective supported at s,q is a sum of the injectives at those two vertices, of dimensions (1,0) and (2,1). The isomorphism on its y-fibres therefore forces L₁=0. We have proved

    Ext_B^i(C,B)=0 for all i>0,     RHom_B(A,B)=RHom_C(A,L)

as complexes of vector spaces, and in each ordinary primitive target column. The degree-zero isomorphism is canonical as a bimodule, so the second identity may also be taken by the usual derived adjunction with the bimodule L. This part applies with any deleted complement. [One-relation Ext formula](2026-12-04-211308-quadratic-relations-at-a-source-of-the-top-ext-support.md)

Write J for the image of the two-sided ideal L in C. The map y:J_s→J_q is surjective as a quotient of its isomorphism on L. It is injective by inclusion in the left regular C. In fact J_s=J_q=0: a nonzero J_s would contain e_s; both x and y would then belong to J_q and could not be spanned by y J_s. It follows in particular that y is an isomorphism on the s,q fibres of L∩I, column by column.

The vertex t survives in C/J. If it did not, some e_t+n' with n'∈e_t N e_t would belong to L, after projection onto its t,t component. Multiplying it by X_t on the left gives X_t⊆(XY)X_t=εX_t, so X_t=0. Hence Be_t=C e_t=S_t is left projective and t is an actual sink of B on the left. Put A=(1−e_t)B(1−e_t), writing i for inflation. Old right projectives e_jA=e_jB stay projective after inflation. The right injective I_t is the simple at t, and every other right injective fits into

    0→iD(Ae_j)→I_j→I_t^(dim e_t B e_j)→0.

Restriction to the old right submodule gives this sequence because the old right projectives have zero t fibre. The long Ext sequence and pd_B DB=2 imply pd_A DA≤2, computing old Ext using the projectives just described. Furthermore Ext²_A(D(Ae_j),A) is a quotient of Ext²_B(I_j,iA)=A⊗_B V e_j as a left A-module. This comes from the long sequence with target iA and the last projective presentation. Thus its canonical top Ext in degree two is supported on s,q; their vertex quotient in A, or any subset of it, is hereditary. If the old dimension is two, hereditary-support symmetry makes A two-sided Gorenstein. If its dimension is at most one, dimension-one symmetry does the same. On the other hand, evaluation on the original generic G kills both I_t and I_j in the derived tensor and therefore also kills iD(Ae_j). By the old projective resolutions it kills DA over A. This contradicts the two-sided Gorenstein conclusion, proving the claim about t. In particular the Cartan matrix M' of C/J has its three diagonal ones and is triangular, so its determinant is one.

## Dimensions of the maps to the deleted vertex

Let P be the full ordinary Cartan matrix of B, with k-dimensions of e_i B e_j as its entries. For an old i, define the pairing map Y_i→D_k X_i by writing u v=φ_v(u)ε; its image Q_i has dimension r_i, its kernel is L_i^f=e_i L f, and ε kills Q_i. This last assertion follows because every product X_iY_i lies in kε. Here the superscript f indicates a corner of L and is unrelated to the previous cohomological indexing.

There is a right B-module map

    e_i I=Y_i fB → Hom_D(X_i,fB),        b ↦ (u ↦ ub).

Its kernel is e_i(I∩L). Its image is precisely Q_i⊗_k ε fB, since a summand v w of b maps u to φ_v(u)εw, and v,w may be chosen independently. The isomorphism of y on L∩I consequently gives

    p_q−p_s=dᵗ + ρ·dimvec(ε fB),    d_s=d_q=1, d_t=d_f=0.           (1)

Here p_i is row i of P. In particular a failure forces ρ≠0 by the ordinary Cartan row-space obstruction for d. More precisely, modulo the rational row space one has 2dᵗ=ρ·dimvec(ker(ε:fB→fB)/ε fB). This quotient module is supported on the old labels. Both the kernel and cokernel of y:Y_s→Y_q are killed by ε: Yε⊂Lf and y is an isomorphism on Lf. They are respectively the kernel and cokernel of the induced map Q_s→Q_q, so their dimension difference in cokernel-minus-kernel order is ρ. These identifications use the genuine cone at y.

Write h_j=dim e_s L e_j=dim e_q L e_j and w_j=dim e_t L e_j for every right label j. For old i put y_i=dim Y_i, so y_i=r_i+dim e_i Lf. Put ν_j=χ_B(S_f,B e_j); this is the alternating sum of finite ordinary Ext dimensions and is an integer since id(_B B)=2. For any left C-module A the Euler formula from the one relation gives

    χ_C(A,L e_j)=(dim A_q−dim A_s)(h_j−w_j)+(dim A_t)w_j.            (2)

The quotient of I e_i by its composition factors at the deleted vertex has the same Grothendieck class as N e_i. More explicitly, in the Grothendieck group

    [Be_i]=[Ce_i]+[N e_i]_dim+c_i[S_f],

where [N e_i]_dim denotes the class supported on the three old simples with the displayed dimensions. This notation only asserts a dimension-vector identity: N need not itself be a C-module. Euler characteristics are additive on these classes, and the old simple contributions are computed over C by the regular Ext result above. The subscript j of (1) gives the s,q row difference of N as ρa_j. Since χ_B(Ce_i,B e_j)=dim e_i L e_j, we obtain for any old i and j

    M'_{ij}+r_i a_j = n_i w_j + ρ a_i(h_j−w_j) + c_iν_j.             (3)

Indeed B_{ij}−L_{ij}=M'_{ij}+r_i a_j follows from the kernel and image of e_i I→Hom_D(X_i,fB). The same computation at the f column gives

    r_i = n_i w_f + ρ a_i(h_f−w_f) + c_i ν_f.                        (4)

The integer ν_f may also be obtained directly from the left projective Bf:

    2=χ_B(Bf,Bf)=ρ(h_f−w_f)+y_t w_f+2ν_f.                           (5)

Substituting (4) in (3) writes M' as a product with first matrix [n,a,c], middle diagonal diag(1,ρ,1), and integral final matrix with the three rows

    (w_j−w_f a_j)_j,    (h_j−w_j−(h_f−w_f)a_j)_j,    (ν_j−ν_f a_j)_j.

Since det M'=1, both integer matrices are unimodular and ρ=±1. This proves in particular that a≠0 and a,c are independent. Thus εX=0 is excluded. Freeness of all X_i is likewise excluded since it would give c=2a.

Suppose now Yε=0. For each i and every D-linear functional θ:X_i→kε, the induced B-map Bf⊗_D X_i→Bf, given by b⊗u↦bθ(u), descends through I e_i. Indeed the kernel of Bf⊗_D X_i→I e_i lies in its old component Y⊗_D X_i, and the displayed map kills that component by Yε=0. The vanishing Ext¹_B(Ce_i,Bf)=0 extends the map I e_i→Bf across Be_i. Such an extension is multiplication by a member of Y_i and induces φ_v(u)ε at f. Conversely each φ_v is of this type. Thus r_i=dim Hom_D(X_i,kε)=c_i−a_i. The independence of the columns n,a,c and (4) now force

    w_f=0,        ρ h_f=−1,        ν_f=1.

Equation (5) would give 2=1. This proves the asserted strictness for Yε=0 and completes the two exclusions.

For orientation, a tentative construction with both actions zero can have a nonzero bilinear pairing X⊗Y→kε, hence a nonzero return to the deleted vertex. Equations (3)–(5) show why such a pairing alone does not meet the regular test. In the remaining case both εX and Yε must be nonzero. The unimodular data are necessary; an associative example satisfying the full regular conditions or a contradiction in all such cases is still open here.
