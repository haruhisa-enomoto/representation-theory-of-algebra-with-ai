# Two five-simple algebras changing every positive reflected step

Date: 2026-11-18T11:33:08+09:00
Agent: Codex /root
Status: proved/agent, without independent audit or owner check.

The two ordinary square-zero extensions below have dimensions 2640
and 2544 over ℚ. Both retain pd(_R M_m)=4+2m for all m≥0, change the
derived right tensor at every positive reflected weight, and have
ideal-graded Cartan determinant one. In the second algebra the new
tensor also preserves the endpoint for at least one step. Each algebra
has infinite right regular injective dimension.

## An indecomposable module tested by every positive character

Use the [five-vertex Γ and its modules N(W)](2026-11-18-111036-a-central-character-separates-the-two-unbounded-resolution-families.md).
The vertices in dimension vectors are ordered 0 through 4. Write
M_m=N(V_m,−m), L_m=N(V_m,m+2), and H_m=D L_m, where the second
argument gives the scalar action of the central t. Let A have one
dimension at each of vertices 4 and 3, with h=z=1, s=2 and e=f=0.
The [two-term calculation](2026-11-18-111723-two-nonsplit-pullbacks-with-integral-euler-classes.md)
gives ordinary J⊗A=0. It computes RHom(N(V_m,b),A) by the operator
2−b−H on the dual coefficient space. For M_m this is invertible, and
for L_m it has one-dimensional kernel and cokernel at the weight −m.

Take N=N(V₁,1), with highest and lowest vectors v₀,v₁. Let I⊂N
have its three nonzero parts in exterior degrees two, three and four.
Write g₀=sl₂ and denote wedge products by juxtaposition. Set

    I² = span(eh⊗v₀, ef⊗v₀, fh⊗v₁),
    I³ = z I² ⊕ Λ³(g₀*)⊗V₁,
    I⁴ = z Λ³(g₀*)⊗V₁.

Exterior multiplication preserves I. The sl₂ part of d_N sends I²
into the full third sl₂ exterior degree and the central part sends
it into z I². The next degree maps into the full top degree. Hence I
is a Γ-submodule, also stable under contraction with t. Put T₀=N/I,
with dimension vector (0,3,9,8,2). The selector on N has eigenvalues
−2 and 2, giving J⊗^L N=0 and ordinary J⊗T₀=0. For b=−m or b=m+2
the cochain complex computing RHom(N(V_m,b),T₀) has contraction
with t as a homotopy for the scalar 1−b. Indeed it is the quotient
of the old Chevalley–Eilenberg cochain complex by I⊗D V_m and
contraction descends to this quotient. Thus both sets of groups vanish.

The functional ℓ on V₁ with ℓ(v₀)=1, ℓ(v₁)=0 gives a quotient
q:T₀→A. It satisfies ℓ(H+1)=2ℓ and vanishes on the lower rows. Take
the self-extension Â of A with h=z the two-by-two identity, e=f=0
and s the upper Jordan block of eigenvalue two. Pull back Â→A
along q, giving 0→A→T→T₀→0. A section would lift N→T₀→A to Â.
Its second top functional is ℓ and its first would satisfy
a(H+1−2)=ℓ, impossible at v₀.

The top generates T₀. An endomorphism of T₀ acts on the unrestricted
first exterior row by the identity on forms tensored with its action
on V₁. Commuting with s on the top forces that action to commute with
sl₂, so End(T₀)=k. Also Hom(A,T₀)=0 since the e-arrow on the top of
T₀ is injective. Every endomorphism of T preserves A and induces
scalars on A and T₀. The scalars agree because the extension is
nonsplit. The remaining ideal of endomorphisms factors through
T→T₀→A→T and has square zero. Hence T is indecomposable. Its dimension
vector t=(0,3,9,9,3) has sum 24. Ordinary J⊗T=0 and

    RHom(M_m,T)=0,      dim Extⁱ(L_m,T)=1 for i=0,1 and 0 otherwise.

These follow from the short exact sequence, including ordinary tensor
vanishing by right exactness.

## The ordinary bimodule extension of J

For any T with J⊗T=0 let K=Tor₁^Γ(J,T) and let P be the derived fiber
of the representation map Γ→T⊗D T. The right projective dimension
of J is at most one, so J⊗^L T=K[1]. The bimodule X=J⊗^L P is
concentrated in degree zero and fits into

    0 → K⊗D T → X → J → 0.

Under the tensor–Hom adjunction
Ext¹_{Γᵉ}(J,K⊗D T)=Hom_Γ(K,K), its class is the identity, up to the
triangle sign. Indeed the map J→(J⊗^L T)⊗D T is the coevaluation
adjoint to the identity of J⊗^L T. The extension is nonsplit as soon
as K≠0. For any right input W, its tensor QW is the derived fiber of

    W⊗^L J → (W⊗^L J⊗^L T)⊗D T.

Let G and J_c denote the matrices of the old corner dimensions, with
left idempotent on rows. Explicitly G_{ij}=binom(5,j−i) for i≤j,
and J_c is the transpose of the single-return matrix in the
[336-dimensional calculation](2026-11-18-103149-regular-dimensions-of-the-336-dimensional-algebra-and-its-corners.md).
Euler characteristics in the right-projective presentation give
dim K=−J_c G⁻¹t=6v, where v=(1,4,6,4,1)ᵀ. Thus dim K=96 as a vector
space and dim(Γ⋉X)=336+96·24=2640.

For every m the kernel K⊗D T has zero derived tensor with M_m. The
known lowering identities and the original induction give exactly
pd(_R M_m)=4+2m. For j≥1 the complex H_j⊗^L J has H_{j−1} in
degrees −1 and 0, and splits as the sum of these two shifts by
Ext²(H_{j−1},H_{j−1})=0. By
[old Serre duality](2026-11-18-111036-nonsplit-point-coefficients-and-the-reflected-resolution-chain.md),
H_{j−1}⊗^L T≅RHom(L_{j−1},T)[4], with one-dimensional cohomology in
degrees −4 and −3. The fiber formula gives H⁻⁴(QH_j)=D T and
H⁰(QH_j)=H_{j−1}. Since QH₀=0, the
[regular comparison](2026-11-18-113308-ordinary-quotients-of-long-tensor-powers-and-the-right-regular-resolution.md) forces id(R_R)=∞.
In fact the same endpoint rules out finite right regular dimension
for every T with J⊗T=0 in this construction, regardless of its support.

Put C₀(y)=G+yJ_c. Its determinant is one and C₀(y)⁻¹v=w with
w=(1,−1,1,−1,1)ᵀ. The new matrix is C₀(y)+6y v tᵀ. Since tᵀw=0,
its determinant is also one. Its inverse and the two regular Euler
matrices are Laurent integral.

## A quotient in which the reflected endpoint survives

Inside K there is a copy of K_A=Tor₁(J,A), by the long exact sequence
for A⊂T and pd(J_Γ)≤1. In the [right-projective bimodule presentation](../../openai-homological-counterexample-audit/notes/2026-10-19-111823-gamma336-elementary-proof-audit.md)
the term F_i⊗A is zero for i≤2. Thus K_A contains the full copies
of E_{5−i}⊗k² in those rows, with left degree-one action given by
negative multiplication, which can be removed by alternating row signs.
Here E has exterior generators e,f,h,z and an additional s with
sx+xs=d₀x, as in the old presentation.

Fix a nonzero coefficient vector in k². At row two take
a=ef(s−2z) times this vector and let S be its generated submodule.
The generators e,f kill a, while h a,z a are linearly independent
and z h a spans its last row. This follows directly from the normal
forms α+βs in E. Since d₀(ef)=0 and d₀h=−ef, the s-action on S
is 2z throughout. Thus S is the shifted exterior algebra on h,z
with dimension vector s₀=(1,2,1,0,0)ᵀ.

Put U=K/S. Push out the extension of J along K→U, obtaining
0→U⊗D T→X′→J→0 with extension class the nonzero quotient K→U.
The algebra Γ⋉X′ has dimension 336+92·24=2544, the same five
simples, and the same left projective dimensions. For the graded
determinant, direct multiplication by C₀(y) gives

    (tᵀ/3) C₀(y)⁻¹ = (−2y, 2y+1, −2y−2, 2y+3, −2y−4).

This row kills s₀, and tᵀC₀(y)⁻¹v=0. The new Cartan matrix
C₀(y)+y(6v−s₀)tᵀ therefore still has determinant one.

Write Q′ for right derived tensor with X′. For a left module N(V_j,b)
the complex RHom(N(V_j,b),S) is the exterior two-generator cochain
complex on h,z with operators −H and 2−b. It starts in degree two,
since the top of S lies at vertex two. It vanishes if b≠2, by
contraction with the z-coordinate. For L₀ it has zero differentials
and dimensions 1,2,1 in degrees 2,3,4. Thus H_j⊗^L S=0 for all
j>0. Since ker(X→X′)=S⊗D T, Q′H_j≅QH_j for all positive j.

On the other hand H₀⊗^L K=0 by J⊗^L T=K[1] and H₀⊗^L J=0.
Therefore H₀⊗^L U≅(H₀⊗^L S)[1]. Its degree −1 cohomology is a
line. The entire Q′H₀ is a sum of shifts of D T, one in degree −1,
two in degree −2 and one in degree −3.

Take N=N(V₁,1) as above. Both J⊗^L N and DN⊗^L J are zero. The
second identity follows by the old reflection, which on dual
coefficients sends central character b to 2−b. The calculation for
S also gives DN⊗^L S=0, hence DN⊗^L U=0 and Q′(DN)=0. Meanwhile
N→A→T is a nonzero map. For every n≥1 the top cohomology of
(Q′)ⁿH_n is H₀, by induction on ordinary tensors at positive indices.
Together with Tor₁(H₀,U)≠0 these facts meet the
[second-module test](2026-11-18-113308-ordinary-quotients-of-long-tensor-powers-and-the-right-regular-resolution.md). They prove infinite right
regular injective dimension for the quotient algebra as well.

## Canonical implications

The indecomposable T changes infinitely many reflected steps while
preserving all the prescribed left dimensions on the original five
vertices. Removing four dimensions in its left coefficient preserves
the graded determinant and changes the derived tensor of H₀ from
zero to nonzero. A different annihilated right module DN still
detects nontermination of the full regular resolution.
