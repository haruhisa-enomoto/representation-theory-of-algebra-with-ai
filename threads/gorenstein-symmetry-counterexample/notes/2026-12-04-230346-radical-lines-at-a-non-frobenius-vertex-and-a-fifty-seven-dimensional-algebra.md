# The two radical directions at a non-Frobenius deleted vertex

Date: 2026-12-04T23:03:46+09:00
Agent: Codex subagent cubic_rows
Status: proved/agent

Let the split basic algebra B have four labels s,q,t,f. Set e=1−f, I=BfB, X=fBe, Y=eBf and D=fBf. Suppose C=B/I has arrows x,y:s→q and z:q→t, with sole relation zy=0, and

    D=k[σ,η]/(σ,η)²,                  XY=kσ.

Write L={b∈B:Ib=0}, H=Lf and J=im(L→C). These are actual ideals or modules of B. The old part of a B-module means its largest submodule killed by I. Arrows of C acting on crossing spaces which do not factor through C denote fixed lifts. The arrows x,y always give an ordinary Kronecker representation on the two core fibres. Maps on C-subquotients are independent of the lifts used there.

Assume first that id(_B B)=2, that C is the vertex support quotient of V=Ext²_(right B)(DB,B), and that B fails symmetry. The [regular dual calculation](../../gorenstein-symmetry-proof/notes/2026-12-04-215736-the-regular-dual-of-the-terminal-support-and-a-dual-number-complement.md) and [the signed calculation](../../gorenstein-symmetry-proof/notes/2026-12-04-222115-the-one-dimensional-return-at-a-non-frobenius-vertex.md) give V=E⊗W, where E is thin with x=z=1 and y=0, and W=Hom_B(S_t,B) is its right coefficient. Write m=dim W>0. One has Ext_B^i(C,B)=0 for i>0 and RHom_B(A,B)=RHom_C(A,L) for left C-modules A. The map y:L_s→L_q is an isomorphism, zL_q=0, and L_t=W. For any finite left module M, dim Ext²_B(M,B)=m dim Hom_B(E,M). In particular Ext²_B(S_f,B)=0.

## The radical lines other than the return line

For every line kα in rad D different from kσ, the representation on the s,q fibres of Yα has no nonzero subrepresentation on which y is bijective. Over an algebraic closure, x−λy is injective there for every λ, and y itself is injective. In the usual Kronecker classification this says that the representation is preprojective. The same assertions hold for the core of Y/soc_D Y. Moreover

    (e_s H+e_q H) rad D=0.

Thus both loop actions on the core factor through the return pairing Y_i/e_iH ⊂ Hom_k(X_i,k). If either radical action is nonzero on the core, this quotient representation at s,q has a preprojective indecomposable summand. If r_q−r_s=−1, it then also has at least two preinjective summands. Here r_i=dim(Y_i/e_iH). The classification is used only to name the summands and count their defects.

In fact let d≥1 and T be any subspace of (rad D)^d with T∩(kσ)^d=0. Put P=(Bf)^d, U=BT and A=YT⊂Y^d, using coordinatewise multiplication on the left. Then U_f=T, U/A is a sum of dim T copies of S_f, and A⊂H^d because XY lies in kσ. The old part of P/U is precisely H^d/A. Indeed its old fibres have representatives in Y^d. All products on the left by X take values in (kσ)^d, so landing in T forces them to vanish. It follows from the isomorphism y:H_s→H_q and the injectivity of y on A that

    dim Hom_B(E,P/U)=dim ker(y:(H^d/A)_s→(H^d/A)_q)
                     =δ,    δ=dim A_q−dim A_s.

Projectivity of P now gives dim Ext¹_B(U,B)=mδ. The sequence with quotient U/A and Ext²_B(S_f,B)=0 give a surjection onto Ext¹_B(A,B)=Ext¹_C(A,L).

Write A_K,L_K for the restrictions to the two-arrow core. Since z vanishes on A and L, both split as a core module plus copies of the C-projective S_t. The extension group has the decomposition

    Ext¹_C(A,L) ≅ Ext¹_K(A_K,L_K) ⊕ Hom_k(A_q/yA_s,W).

Indeed extensions between core-supported modules have zero terminal fibre. In an extension of A_K by S_t⊗W the only new arrow is a linear map A_q→W killing yA_s, and every such map gives one extension class. The terminal summand in the display has dimension mδ. The surjection therefore forces Ext¹_K(A_K,L_K)=0.

If a nonzero submodule U' of A_K had y bijective, its embedding into H_K^d⊂L_K^d gives Hom_K(U',L_K)≠0. Its dimension vector is balanced, and L_K is balanced, so the two-arrow Euler pairing vanishes. This gives Ext¹_K(U',L_K)≠0, contradicting the surjection from Ext¹_K(A_K,L_K) by heredity. The conclusion persists under field extension by base change of this finite extension group. A kernel vector of x−λy would span such a subrepresentation together with its y-image. Also, every map from a Kronecker representation with y bijective to A_K is zero. Its image would have y surjective, hence bijective by injectivity in A_K.

Take d=1 and α=η,η+σ. The two right multiplication maps jointly embed the core of Y/soc_D Y into the direct sum of their images, and each kills H_K by the preceding paragraph. The two maps span the radical, proving the stated factorizations. Each map with preprojective image factors through the pairing quotient. A nonzero map onto a preprojective has a preprojective summand in its source by the Kronecker decomposition, or by dualizing the usual order of its three components. The preprojective and preinjective summands of this quotient contribute +1 and −1 respectively to r_q−r_s. The matrix version includes the image of the pencil ηI+σT₀ for every ordinary square matrix T₀, by taking the graph of T₀ in the two radical coordinates.

## The distinguished radical line

Either every return pairing X_i×Y_i→kσ factors through σ:X_i→σX_i in the first variable, or

    y:Y_sσ → Y_qσ

is an isomorphism. Indeed take u∈ker(σ:X_i→X_i) and v∈Y_i with uv=σ. For a∈Y_q the element au∈e_q I e_i lies in L, since X_q a u⊂kσu=0. As J_s=J_q=0 and y is an isomorphism on L, write au=yℓ with ℓ∈e_s(I∩L)e_i⊂Y_s X_i. Then aσ=(au)v=y(ℓv)∈y(Y_sσ). Injectivity follows from Yσ⊂H. Thus an undetected direction in the σ map which is visible to the return forces the entire exceptional image to have bijective y. If the exceptional image also occurs as Yα for a line distinct from kσ, it must be zero on the core by the preceding theorem.

There is a numerical consequence for the two smallest signed branches. The ordinary Euler identities from the linked proof give

    r=n w_f+ρa(l_f−w_f)+cν_f,      3=ρ(l_f−w_f)+(dim Y_t)w_f+3ν_f.

Combining these with vᵗM'⁻¹(n,a,c)=(dim Y_t,1,3) yields vᵗM'⁻¹r=3. For v=(1,0,−1) the row is (−1,1,−1), which would give ρ−r_t=3 and so excludes that branch. For v=(−1,0,1) it gives r_t=3+ρ. If ρ=1 this requires a_t≥2 since r_t≤dim(X_t/σX_t)=2a_t+1. If a_t<3+ρ in this branch, the return pairing at t cannot factor through σX_t, so the exceptional core Yσ must have y bijective. More generally, for the signed variables in the linked proof, put d=u−b. The same identity becomes λb(br_t−d r_s)=3+ρλ(d²+b²), and hence b is coprime to 3.

One further test requires only XY=kσ. If β∈rad D is independent of σ and Yβ=0, then id(_B B)=∞. In fact

    rad(Bf) = kβ ⊕ (Y+kσ)

as left modules. The projection onto the first summand with image in Bf cannot extend over Bf. An endomorphism is right multiplication by d∈D, and βd=β forces σd=σ, whereas the projection kills σ. This gives Ext¹_B(S_f,Bf)≠0. Since the left S_f is a summand of its own first syzygy, Extⁿ_B(S_f,Bf)≠0 for all n≥1. Dually βX=0 forces Extⁿ_(right B)(S_f^r,fB)≠0 for all n≥1. This decides one regular side even if the other crossing module has faithful D-action.

## An ordinary algebra with both regular dimensions infinite

Here is a 57-dimensional example over every field. It satisfies J=kzx, the signed primitive vector, the unimodular crossing test, and the full ordinary isomorphism y:L_s→L_q with zL_q=0. Both loops act independently on Y even at the two core vertices. Its image Yη on the core is a regular simple. The regular dimensions can be decided directly.

Put A=k[σ]/σ². Give X the left D-action through A. Its right C-module has the following commuting actions:

    X_s=Ap,    X_q=Au⊕kv,    X_t=Aw⊕kv₁⊕kv₂.
    Right x sends v to σp and u to zero.
    Right y sends u to p and v to zero.
    Right z sends w to v and v₁,v₂ to zero.

Extend the maps A-linearly. This gives zy=0 and zx sends w to σp. Let R be the left Kronecker regular simple with y=1 and x=0, extended by zero at t. As a left C, right D bimodule set

    Y=(R⊗_k D) ⊕ (S_q⊗_k k) ⊕ (S_t⊗_k D).

Let b be the q-generator of the middle summand and g the t-generator of the last summand. Define the balanced product φ:X⊗_C Y→D by

    ξ b = u*(ξ)σ,               ξ(gd)=w*(ξ) d̄ σ

on matching idempotents and zero on the R summand. The functionals u*,w* pick out the indicated top generator and vanish on every other listed basis vector. The bar denotes reduction D→k. Balance at z holds because the right map X_t z lands in kv, which u* kills, and z kills b. Balance at x,y follows from the vanishing on R and from Y_s belonging to R⊗D. The formula is D-bilinear.

Start with the algebra in blocks (C⊕N₀,Y;X,D) where N₀=Y⊗_D X. Use the given C and D actions, the product xy=φ(x,y), and yx=y⊗x. Products involving N₀ are determined by

    x(y⊗x')=φ(x,y)x',      (y⊗x)y'=yφ(x,y'),
    (y⊗x)(y'⊗x')=yφ(x,y')⊗x'.

Associativity follows from the displayed balanced products, including for triples with two crossing factors. Quotient N₀ by the direct sum of the following subspaces.

1. In b⊗_D X kill the kernel of the map b⊗ξ↦σξ. This kernel is a right C-submodule, its left old label q is simple, and it acts trivially on Y and X by bσ=0 and σξ=0.
2. In g⊗_D X kill g⊗T with T_s=kσp, T_q=kσu, T_t=0. This is a right C-submodule, since (σu)y=σp and (σu)x=0. Its left label t is a sink. Its action on X vanishes by σT=0, and its action on Y vanishes since the two pairing functionals kill T.

Both are two-sided ideals in the block algebra by the product formulas. Denote the resulting old ideal by N and the whole algebra by B. Its quotient by BfB is C, fBf=D and XY=kσ. The old trace N has N³=0, so C⊕N has the three prescribed split primitive simples. Together with the split local D they give the four simples of B: the off-diagonal products lie in N and rad D, respectively. In old rows s,q,t the dimensions of N are 9,12,7. Indeed these rows as right C-modules are X, X⊕σX and X/T, respectively. Consequently

    dim B=dim C+dim N+dim X+dim Y+dim D=7+28+9+10+3=57.

The return ranks are r=(0,1,1). The old corrections that may be added to a product X_i→X_j by multiplying on the right by N_ij are precisely Q_i⊗σX_j, where Q_s=0, Q_q=ku* and Q_t=kw*. In fact they come from y⊗ξ acting by φ(−,y)ξ, and both subspaces killed above act trivially. It follows that each idempotent survives in C/J. The map x:v↦σp and y:u↦p are independent modulo ku*⊗σX_s. The map z:w↦v survives since v∉σX_q. The map zx:w↦σp is cancelled by g⊗p. Thus J=kzx, and ω=zx−g⊗p is an actual t-socle element of Be_s lifting zx.

In the f column of L one has H_s=R_s⊗D and H_q=R_q⊗D, with y acting identically. In every old column L_s is the entire N_s, and L_q is the copy of X in N_q=X⊕σX. Indeed the other summand maps injectively to Hom_D(X_q,X) via u*⊗σX, while there is no old J at q. Thus y:L_s→L_q is an isomorphism on every column, and z kills this image. Meanwhile Yη on the core equals R⊗kη, on which y remains an isomorphism. This violates the radical-line theorem under its finite-dimensional regular and support hypotheses.

The numerical tests have

    a=dim σX=(1,1,1),       c=dim X=(2,3,4),       n=dim e_t N e_i=(1,2,4),
    v=c−3a=(−1,0,1),       ρ=1,                    det[n,a,c]=1.

For M'=Cartan(C/kzx) one has vᵗM'⁻¹=(1,−1,1), giving

    vᵗM'⁻¹v=0,             vᵗM'⁻¹(n,a,c)=(3,1,3)=(dim Y_t,1,dim D).

This is the primitive branch u=b=1, λ=1 in the signed parametrization. Some further Euler equalities that use finite regular dimension do fail. For example l_f=dim H_s=3 and w_f=dim H_t=2, so 3=ρ(l_f−w_f)+(dim Y_t)w_f+3ν_f would require 3=7+3ν_f.

Finally ηX=0, so the right regular injective dimension is infinite by the preceding simple syzygy argument. For the left side put F=R⊕S_t, so Y=F⊗D⊕kb. The projective cover of U=Bη is right multiplication by η on Bf. Its kernel and a decomposition as left B-modules are

    ker(Bf→U)=(kη⊕Fη) ⊕ (kσ⊕Fσ⊕kb),             U=kη⊕Fη.

Indeed the old C-action preserves all displayed layers. Multiplication of Y into σ or η gives Fσ or Fη respectively. Multiplication of X on Fσ and Fη vanishes, and Xb⊂kσ. This verifies the submodules under all algebra generators. Projection from the kernel onto U, followed by inclusion into Bf, sends η to η and σ to zero. It cannot extend over Bf. Hence Ext¹_B(U,Bf)≠0 and U splits off its own syzygy, yielding Extⁿ_B(U,Bf)≠0 for every n≥1. Both regular dimensions are therefore infinite.

For the remaining one-sided construction, ηX=0 still permits immediate certification of right infinitude, whereas the Y-action must avoid the ordinary recurrent syzygy above and satisfy the preprojective condition for every transverse radical subspace. No finite left regular side has been obtained.
