# A local Frobenius complement whose return is in the socle

Date: 2026-12-04T22:03:35+09:00
Agent: Codex subagent cubic_rows
Status: proved/agent

Let B be a split basic finite-dimensional algebra of left regular injective dimension two, with top regular Ext V=Ext²_(right B)(DB,B). Suppose its vertex support quotient C is the seven-dimensional algebra with left arrows x,y:s→q, z:q→t and relation zy=0. Let e=e_s+e_q+e_t and f=1−e be a single primitive. Put D=fBf, X=fBe and Y=eBf. If D is local Frobenius and XY⊆soc D, then id(B_B)=2.

In particular no complement k[ε]/(ε²) can give equality in the terminal socle test. Nonzero products through this complement are allowed in both directions, including nonzero actions of ε on the two crossing modules. The result also applies to D=k[ε]/(ε^h) with XY contained in kε^(h−1), for every h≥2.

## Cohomology of the restriction to the support

Suppose to the contrary that B fails. We use the following consequences of the terminal-leaf calculation. Write E for the thin module with x=z=1, y=0. One has V=E^m with dim Hom_B(S_t,B)=m, the complex F=[C e_q→C e_s] of right multiplication by y has zero left derived regular dual over B, and the left Kronecker generic G on the two core vertices satisfies DB⊗ᴸ_B G=0. For any left module A the last regular projective differential gives D Ext²_B(A,B)=Hom_B(V,A). These facts use the ordinary B-module structure on the support quotient. [Terminal-leaf test](2026-12-04-211725-the-socle-test-for-a-two-arrow-support-with-a-terminal-leaf.md) · [Yoneda cone](2026-12-04-212615-the-terminal-socle-map-and-products-through-deleted-vertices.md)

Put I=BfB, L=Hom_B(C,B)={b∈B:Ib=0} and L₁=Ext¹_B(C,B) with their left C-actions. Since Hom_C(E,C)=0, the regular top comparison gives Ext²_B(C,B)=0. Indeed Hom_C(E,C) is the kernel of y on the s-fibre of the left regular C, where that map is injective. Thus only L,L₁ can occur in RHom_B(C,B). The vanishing on F makes y an isomorphism on the s,q fibres of both cohomology modules. Consequently z=0 on both.

The one-relation formula reads Ext²_C(A,T)=Hom_k(ker y_A,coker z_T) and gl.dim C=2. In particular pd_C L₁≤1, so RHom_B(C,B) splits as L⊕L₁[−1] in the derived category of left C-modules: the connecting class belongs to Ext²_C(L₁,L). For every left C-module A, adjunction and the top comparison therefore give

    m dim ker y_A = dim Ext²_B(A,B) = dim Ext²_C(A,L)+dim Ext¹_C(A,L₁).

The first summand already equals the left hand side since dim e_t L=m and z_L=0. Hence L₁ is injective. The same adjunction gives Ext²_C(A,L₁)=Ext³_B(A,B)=0, so e_t L₁=0 by taking A=S_s. The indecomposable injectives of C supported on s,q have dimensions (1,0) and (2,1). No nonzero sum has y an isomorphism. Thus L₁=0. In particular, for every finite C-module A and right label j the regular Euler characteristic χ_B(A,B e_j) is χ_C(A,L e_j). [One-relation formula](2026-12-04-211308-quadratic-relations-at-a-source-of-the-top-ext-support.md)

Let J be the image of L in C. The map y:J_s→J_q is surjective as a quotient of L_s→L_q, and injective by its inclusion in the left regular C. A nonzero J_s would contain e_s, producing the two independent elements x,y in J_q. Hence J_s=J_q=0. Right multiplication by idempotents in the diagram now shows that y is an isomorphism on the s,q fibres of the bimodule I∩L in every column.

The label t survives in C/J. Indeed if e_t belongs to J, lift it in e_t L e_t as e_t+n' with n'∈e_t(YX)e_t. Multiplication on the left by X_t=fB e_t yields X_t⊆(XY)X_t⊆rad(D)X_t. Hence X_t=0. This makes Be_t=C e_t=S_t left projective. Put A=(1−e_t)B(1−e_t) and write i for inflation. Each old right projective e_j A stays B-projective, I_t=D(Be_t) is the simple right injective at t, and the other right injectives fit into

    0→i D(Ae_j)→I_j→I_t^(dim e_t B e_j)→0.

It follows that pd_A DA≤2. The long exact sequence with target iA makes Ext²_A(D(Ae_j),A) a quotient of Ext²_B(I_j,iA)=A⊗_B V e_j, supported on s,q. The support algebra of any such top over A is hereditary. Thus A is two-sided Gorenstein, by dimension-one symmetry or the hereditary support theorem. On the other hand every I_j and I_t has zero derived tensor over B with the inflated G. The same sequences and old projective resolutions give DA⊗ᴸ_A G=0, impossible in the two-sided Gorenstein case. This proves the claim. [Hereditary support theorem](2026-12-04-205914-the-support-algebra-of-the-top-regular-ext-at-dimension-two.md)

Write M' for the ordinary Cartan matrix of C/J, with left projective dimension vectors in its columns and order s,q,t. It has determinant one. Its first two rows are (1,0,0),(2,1,0). Its third row is (b,d,1), where (b,d) is (1,1), (0,1) or (0,0): J may kill zx or z, and killing z also kills zx.

## The contribution of the socle product to the Cartan matrix

The case XY=0 is already excluded by the earlier terminal-cone argument. Otherwise XY=kσ is the socle of the split local Frobenius D, of dimension h=dim_k D≥2. The radical of D annihilates σ on both sides. For old i put X_i=fB e_i, Y_i=e_i Bf and define column vectors indexed by s,q,t by

    c_i=dim X_i,       a_i=dim σ X_i,       n_i=dim e_t(YX)e_i,
    r_i=rank(X_i×Y_i→kσ),                  ρ=r_q−r_s.

The pairing sends (u,v) to φ_v(u)σ. Its image Q_i in D_k X_i has dimension r_i. For each i, left multiplication on e_i I=Y_i fB gives a right B-map to Hom_D(X_i,fB). Its kernel is e_i(I∩L) and its image is Q_i⊗_k σfB: the product v w with v∈Y_i and w∈fB sends u to φ_v(u)σw, and v,w vary independently. Write P_ij=dim e_i B e_j and p_i for the rows of P. The balance of I∩L on s,q and the right projective dimensions of C therefore give

    p_q−p_s=d₀ᵗ+ρu,        d₀=(1,1,0,0)ᵗ,        u=dimvec(σ fB).       (1)

The difference in the dimensions of Y_q and Y_s is also ρ, by the f-coordinate of (1). There is no algebra section in this argument. The kernel and cokernel on Y of any lift of y are killed by σ, since Yσ⊆Lf and y is an isomorphism on Lf.

The vector d₀ does not belong to the rational row space of P. In fact, if G₀ collects the signed right projective multiplicities of the primitive right injective resolutions, exactness gives PᵗG₀=P. Evaluation on the generic gives d₀ᵗG₀=0. The equality of the two images im P=im Pᵗ follows by their equal ranks. For a row-space vector d killed by G₀ on the left, and any v, choose w with Pᵗv=Pw=PᵗG₀w. Then d annihilates ker Pᵗ and dᵗv=dᵗG₀w=0. This proves the assertion since d₀ is nonzero.

## The integral Euler identities

Write l_j=dim e_s L e_j=dim e_q L e_j, w_j=dim e_t L e_j and ν_j=χ_B(S_f,B e_j). All these quantities are integers; the regular dimension bound makes the Euler sums finite. For a left C-module U the one-relation projective resolution gives

    χ_C(U,L e_j)=(dim U_q−dim U_s)(l_j−w_j)+(dim U_t)w_j.             (2)

Let y_t=dim Y_t. For i,j old, kernel and image of the multiplication map above give

    P_ij−dim e_i L e_j=M'_{ij}+r_i a_j.

On the other hand, in the Grothendieck group of finite left B-modules the class of Be_i is the class of Ce_i, plus the old simple multiplicities of (YX)e_i, plus c_i copies of S_f. This is an equality of dimension vectors, and does not assume (YX)e_i is itself a C-module. The s,q difference of those old multiplicities is ρa_i by (1). Apply χ_B(−,B e_j), using (2) on the old simples and the regular dual L on Ce_i. The old and f target columns give, respectively,

    M'_{ij}+r_i a_j = n_i w_j+ρa_i(l_j−w_j)+c_i ν_j,
    r_i              = n_i w_f+ρa_i(l_f−w_f)+c_i ν_f.                 (3)

The Grothendieck class of the left projective Bf, with old dimensions dim Y_i and deleted multiplicity h, gives the remaining projective row:

    c_j=ρ(l_j−w_j)+y_t w_j+hν_j      (j old),
    h  =ρ(l_f−w_f)+y_t w_f+hν_f.                                    (4)

For the old j define the three rows

    W_j=w_j−w_f a_j,      H_j=l_j−w_j−(l_f−w_f)a_j,
    U_j=ν_j−ν_f a_j.

With column matrix T=[n,ρa,c] and row matrix R with rows W,H,U, the two equations (3) say M'=TR. They are integer matrices, so det M'=1 gives ρ=±1 and T,R are unimodular. Equations (4) now give

    vᵗ=y_t W+ρH+hU,         v=c−h a.

Multiply on the right by M'⁻¹T=R⁻¹. One obtains the three identities

    vᵗM'⁻¹n=y_t,         vᵗM'⁻¹a=1,         vᵗM'⁻¹c=h.                (5)

In particular vᵗM'⁻¹v=0.

The entries of v are nonnegative. To see this without any classification of D-modules, take a vector x∈X_i with σx≠0. The map D→X_i taking 1 to x is injective: a nonzero kernel is a nonzero left ideal, hence contains the unique simple socle. The copy of D splits off by self-injectivity. Multiplication by σ has rank one on that summand. Repeating gives exactly a_i free D-summands plus a complement killed by σ, of dimension c_i−ha_i. This also shows what is measured by v for a complement that is not uniserial.

For any nonnegative vector v put Δ=v_q−v_s. In the three possible cases for M', the form vᵗM'⁻¹v equals, respectively,

    Δ²−Δv_t+v_t²,       Δ²−Δv_t+v_t²+v_s v_t,       Δ²+v_t².

Each vanishes only for v_t=0 and v_s=v_q. The middle identity of (5) then reads v_s(a_q−a_s)=1, since the first two rows of M'⁻¹ sum to (−1,1,0). Hence v=(1,1,0)ᵗ.

Finally p_f=h u+d₀ᵗ: on old columns this is c_i=ha_i+v_i, and at f the entries are h and h·1. Equation (1) gives

    p_q−p_s−(ρ/h)p_f=(1−ρ/h)d₀ᵗ.

The coefficient is nonzero by h≥2 and ρ=±1. This puts d₀ in the rational Cartan row space, the contradiction. No finite-id host with the stated complement can attain equality in the terminal socle criterion.
