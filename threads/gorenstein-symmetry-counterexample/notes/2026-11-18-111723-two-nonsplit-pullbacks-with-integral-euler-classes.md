# Two nonsplit one-point pullbacks with integral regular Euler classes

Date: 2026-11-18T11:17:23+09:00
Agent: Codex /root
Status: proved/agent, without independent audit or owner check.

Use the notation of the [one-point pullback theorem](2026-11-18-111723-the-right-regular-alternative-for-one-point-pullbacks.md), over
ℚ. In both constructions the map β is nonzero, and the bimodule
extension remains nonsplit on the old right columns. Both ideal-graded
Cartan determinants are identically one. In the first construction an
ordinary tensor kills the defining kernel at the new projective in
one step. Its derived tensors still give infinite injective dimension
there. In the second construction the two field complexes controlling
that obstruction really vanish. All reflected right modules then have
finite projective dimensions with no finite upper bound.

## Two-dimensional modules

Let T_c have one copy of k at old vertices 4 and 3. Take h and z to
be the identity, s to be multiplication by c, and e and f to be
zero. Here e,f,h,z are the exterior arrows for sl₂⊕kt. Writing E
and H for the raising and weight operators of sl₂, distinguish the
exterior arrow e from the idempotent of the old corner. The long
relations of Γ act trivially because T_c has no component two
vertices below its top.

A map from N(V_m with t=d) to T_c is given by a top functional ℓ
satisfying ℓ(H+d)=cℓ. On exterior degree one its values on the
h- and z-coordinates are forced by the identity arrows, and on the
e- and f-coordinates they are zero. More generally, applying the old
projective resolution computes RHom(N(V_m,d),T_c) by the two-term
complex with differential ℓ↦cℓ−ℓ(H+d). In particular L=L₀ maps
onto T₂ and is Ext-orthogonal to T₄ in every degree. By old Serre
duality this also gives D L⊗^L T₄=0. Write θ:L₁→T₄ for the quotient
using the functional on the highest-weight line of V₁.

Ordinary J⊗_Γ T_c=0 for every c. In row 4 of the [right-projective
presentation of J](../../openai-homological-counterexample-audit/notes/2026-10-19-111823-gamma336-elementary-proof-audit.md),
the e- and f-relations kill both b-generators since the images of
D_e and D_f span the coefficient space. The z-relation then kills
the w-generators, since z acts as the identity. In row 3 only the
b-generators occur, and the relations from ze and zf kill them:
their δ-components on T_c have images of D_e and D_f up to sign.
Every lower row of the presentation tensors to zero.

Define W as an extension of T₄ by T₂. It has two copies of k in
both occupied rows, with h=z=I, s=diag(2,4), the e-arrow equal to
the matrix with a single 1 in position (1,2), and the f-arrow zero.
The map θ does not lift to W. A lift with top functionals (a,ℓ)
would require a(I+H)=−ℓE, by compatibility with s. On the vector of
weight −1 the left side is zero and the right side is nonzero.

For comparison, let E_c be the self-extension of T_c in which
h=z=I, e=f=0, and s has a two-by-two Jordan block with eigenvalue c
and upper off-diagonal entry 1. A chosen functional ℓ on a
weight eigenspace giving a quotient N(V_m,d)→T_c cannot be lifted
to E_c. The required equation a(H+d−c)=ℓ fails on that eigenspace.

## A 933-dimensional example

Take N=N(V₁ with t=1), choose a line S₀ in its socle at vertex
zero, and put Δ=N/S₀. Then dim Δ=31. The selector for J on N has
eigenvalues −2 and 2, so J⊗^L N=0 and ordinary J⊗Δ=0. Both L and
L₁ are Ext-orthogonal to N by their central characters. The old
resolution gives RHom(L,S₀) and RHom(L₁,S₀) concentrated in degree
four. Thus RHom(L,Δ) and RHom(L₁,Δ) are concentrated in degree three.
In particular Hom(L₁,Δ)=0 and RHom(Δ,L) is concentrated in degree
one by Serre duality.

Use the highest-weight functional to obtain q:Δ→T₂. The quotient
from N factors through Δ because it kills the old vertex zero.
Pull back E₂→T₂ along q, obtaining an extension of Δ by T₂ with
middle term U₀. This is nonsplit, since a lift of q would induce a
lift from N, which the Jordan-block calculation excludes. Form V₀
by taking the direct sum U₀⊕W and identifying their copies of T₂
through the quotient by the pairs (x,−x). Then U₀ embeds in V₀,
V₀/U₀=T₄ and V₀/T₂=Δ⊕T₄. Take β to be the quotient L→T₂ followed
by inclusion into U₀.

Any lift of θ to V₀ has zero projection to Δ, so would land in W.
Thus θ does not lift. The bimodule extension defining X stays
nonsplit even after restriction to its old right idempotent e.
Indeed a section on these columns is exactly a lift of the evaluation
map iJ→iT₄⊗D L to V⊗D L. Ordinary tensor–Hom adjunction identifies
such a lift with a Γ-map J⊗_Γ L=L₁→V₀ lifting θ. The same test
applies to the second example below.

Ordinary X⊗_B iV₀=0. The filtration of V₀ has factors Δ, T₂ and
T₄, each killed by ordinary tensor with J. Also Hom(V₀,L)=0. For
the thin factors this follows from the support of the socle of L,
and for Δ it follows from RHom(Δ,L) above. Right exactness and the
defining sequence for X prove the asserted vanishing.

The corresponding derived obstruction survives. In the recurrence of
the [pullback theorem](2026-11-18-111723-the-right-regular-alternative-for-one-point-pullbacks.md) one has A=D L⊗^L T₄=0. Let
U'=(T₂,k,L→T₂). The triangle iL→iT₂⊕P→U' gives
Ext²_B(U',P)=Ext¹_Γ(L,L)=k. Here Ext¹_Γ(T₂,L)=Ext²_Γ(T₂,L)=0
by Serre duality and the two-term resolution calculation. Since
U/U'=iΔ and Ext²_B(iΔ,P)=Ext³_B(iΔ,P)=0, it follows that
Ext²_B(U,P)=k. Therefore H=DP⊗_B^L U has nonzero degree −2.
The initial h(iV₀) has nonzero degree −4 because of β. Its
successive values are H^{⊗n}⊗ₖ h(iV₀), all nonzero. In particular
id((fR)_R)=∞. The left modules retain pd 4+2m.

Here dim B=97, dim J'=258 and dim U=34. Hence dim R=97+258+34·17=933.

## A 661-dimensional example

Let S₀ be the one-dimensional old socle of L and let K=L/S₀.
Take U₀=K⊕T₄, V₀=K⊕E₄, and let U₀→V₀ be the direct sum of the
identity and the inclusion T₄→E₄. Use the quotient to K as β and
the same θ:L₁→T₄ as before. Projection to E₄ of any lift of θ
would lift the highest-weight functional through its Jordan block.
This proves nonsplitting on the old columns.

Again A=0. Now U=(P/iS₀)⊕iT₄. The restriction map
Hom_B(P,P)→Hom_B(iS₀,P) is an isomorphism, because S₀ is the
socle of L with multiplicity one. The module iS₀ is projective.
Thus RHom_B(P/iS₀,P)=0. Also RHom_B(iT₄,P)=RHom_Γ(T₄,L)=0.
It follows that H=0. The pullback theorem yields finite right
projective dimensions for every rH_l, with pd_R(rH_l)≥l−1 for
l≥1. Both full regular injective dimensions are infinite.

In this case dim U=18 and dim R=97+258+18·17=661.

## The Cartan determinant in the ideal grading

Let v=(1,4,6,4,1)ᵀ, w=(1,−1,1,−1,1)ᵀ, and let u and t be the old
dimension vectors of U₀ and T. Write Q(z) for the old Cartan matrix
of Γ+zJ, with rows the left idempotents. It has determinant one,
Q(z)w=v and wᵀQ(z)=vᵀ, as in the [882-dimensional example](2026-11-18-111353-a-nonsplit-882-dimensional-algebra-with-one-finite-right-projective.md).
The matrix for R in the grading with B in degree zero and X in
degree one is

    C(z) = [[ Q(z)+z u vᵀ,    v+z(u+t) ],
            [ z vᵀ,            1+z      ]].

With a=wᵀu and b=wᵀt, the upper-left block has determinant 1+za,
and vᵀ times its adjugate is wᵀ. Expanding the full determinant
and using wᵀv=0 gives

    det C(z) = 1+(1+a)z−b z².

In both examples a=−1 and b=0. The thin modules have alternating
dimension zero, and removing one old socle line from N or L
contributes −1. Thus C(z) has an integral polynomial inverse.
In particular both regular Euler matrices are integral Laurent
matrices.

## Canonical implications

The two possible outcomes of the field-complex recurrence occur even
with nonzero added-arrow action, nonsplitting on the old columns and
Cartan determinant one. The 933-dimensional case also kills the new
regular kernel by an ordinary tensor. The 661-dimensional case
achieves the two derived vanishings and recovers the unbounded right
family.
