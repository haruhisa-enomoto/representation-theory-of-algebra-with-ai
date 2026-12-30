# Two-sided orthogonality at a split quotient and an ordinary kernel killed in one step

Date: 2026-12-01T12:48:16+09:00
Agent: Codex
Status: proved/agent. The indicated finite calculations over ℚ are verified-computationally. No independent audit or owner check.

Consider the [triangular retraction with a split semisimple new algebra](2026-12-01-121133-a-nonsplit-section-with-nilpotent-euler-action-and-a-killed-object.md). Its blocks correspond to epimorphisms qᵢ:Zᵢ→Kᵢ of ordinary left B-modules with nonzero kernels Hᵢ. Write ν for the old Serre functor and G for the right adjoint of the transfer. The left regular dimension is finite precisely when Gᵃ kills all Zᵢ for some a. In that case Gᵃ also kills all Kᵢ and Hᵢ.

## A split quotient forces two-sided orthogonality

If the left dimension is finite, there is a block of the form qⱼ:L⊕Hⱼ→L with L exceptional, Hⱼ≠0 and

    RHom(L,Hⱼ)=0,       RHom(Hⱼ,L)=0.

Moreover RHom(L,Zᵢ)=0 for all i≠j with Kᵢ≠0. To see this, consider a last nonzero object before a power of G kills a nonzero coefficient. The adjoint formula expresses any object killed in one step as a sum of shifts of νKᵢ. Choose an indecomposable summand νL up to shift. At νL the coevaluation is an isomorphism from L to the direct sum of the Kᵢ tensored with D RHom(L,Zᵢ). Indecomposability forces a single nonzero term, Kⱼ≅L and a single scalar in degree zero. Its isomorphism comes from a map L→Zⱼ followed by qⱼ. This splits qⱼ and implies the first orthogonality, exceptionality and the vanishing for the other blocks.

The zero component Hⱼ→L of the split epimorphism now makes

    X ↦ L⊗ₖ RHom(Hⱼ,X)[−1]

a functorial direct summand of G. If RHom(Hⱼ,L)≠0, a shift of L occurs in GL and hence in every iterate on L up to shift. More generally, finite left dimension requires RHom(Hⱼ,GⁿL)=0 for every n≥0. Otherwise L reappears in Gⁿ⁺¹L, and repetition contradicts termination on L. This proves the second orthogonality. The argument also gives a test for repeated epimorphisms: two identical nonzero q:Z→K yield a direct summand K⊗RHom(Z,−)[−1] of G by subtracting coordinates. Its successive powers on K are nonzero since q gives Hom(Z,K)≠0.

In the 842-dimensional construction the term with Hⱼ=E² already returns L, since Ext²(E,L)≠0. Nor can one compensate for an orthogonal Hⱼ over the 25-dimensional base by taking all other Zᵢ in add(E,F) and all other Kᵢ supported on the first two vertices, when the coefficient classes span the old Grothendieck group. In a finite example no Kᵢ could have a summand S₁ by the hereditary corner test. Since a₃ acts by zero on E,F, their quotient vector (b,c,0) therefore satisfies b≤3c: a common kernel of the three active maps out of vertex one would split off S₁. Consequently χ(E,Kᵢ)=3b−10c≤0 and χ(F,Kᵢ)=b−3c≤0. The terminal block for L equal to the last Liu–Shen module contributes χ(L⊕Hⱼ,L)=1. The trace of the transfer is 53−Σᵢχ(Zᵢ,Kᵢ), which would be at least 52, contradicting the required nilpotence.

## Putting a killed ordinary object into a nonsplit coefficient

Suppose L is exceptional, νL=P[2] for an ordinary module P and H is a nonzero ordinary module orthogonal to L in both directions. Include q₀:L⊕H→L. Take an ordinary K with RHom(L,K) concentrated in degree one, of dimension r>0. Serre duality identifies Ext¹(K,P) with D Ext¹(L,K). Take a basis of that dual space and use its r classes for the coordinates of an ordinary extension

    0 → Pʳ → Z → K → 0.

The boundary Ext¹(L,K)→Ext²(L,Pʳ) is precisely the resulting perfect pairing, since Ext²(L,P)=k and the Serre trace is composition. All other Ext groups for L against K and P vanish. Thus RHom(L,Z)=0. Any finite list of these epimorphisms preserves G(νL)=0, so **G kills the nonzero kernel of every added nonsplit block in a single step**. After applying G, testing each such Z for termination is equivalent to testing its quotient K.

When pd L=2 the same P cannot be a quotient of an ordinary module Z left invisible to L, meaning RHom(L,Z)=0: the map Ext²(L,Z)→Ext²(L,P)=k associated to any epimorphism is surjective. The nonsplit extension puts the killed object at the other end of the sequence.

## A connected rational example

Start with the 25-dimensional algebra B₀ of Liu and Shen and their last exceptional module L, of dimension (1,2,4). Adjoin a source h and two arrows u,v:h→2, with the one extra relation b₁u+b₃v=0 in left-column order. The resulting old algebra B has dimension 37. Its projectives at the three original vertices are unchanged. The radical M of P_h has the old projective resolution

    0 → P₃ → P₂² → M → 0

with arrow pair (b₁,b₃). Both the old and new simples have projective dimension at most two. Take H=S_h. Then RHom(L,H)=0 by the old projective resolution of L. Also RHom(H,L)=0 since RHom(M,L)=0 and Hom(P_h,L)=0. In the calculation for M the map L₂²→L₃ has columns the matrices of b₁ and b₃. These span the four-dimensional L₃.

In vertex order 1,2,3,h the exact shifted Serre module P=νL[−2] has vector (6,3,1,5). For the old part this is the [rational Serre calculation](../../../results/gorenstein-symmetry-counterexample/liu-shen-higher-serre.md). At h it follows by applying Hom(−,M) to the resolution P₃→P₂²→P₁ of L. Its second differential uses (−b₄,3b₁−b₂), by subtracting relations ρ₄ and ρ₅. On M the corresponding four vectors remain independent after quotient by b₁u+b₃v. Thus only Ext² occurs, of dimension 9−4=5.

Use K=(1,1,0,0), with a₂ the identity and all other arrows zero. The first map on applying Hom(−,K) to L's resolution uses (a₂,a₄), and has rank one. Hence Ext¹(L,K)=k and the other groups vanish. Along with q₀ take the nonsplit Z→K above. The new diagonal has dimension 1+15²=226, the off-diagonal bimodule has dimension 7+15·2=37, and the final square-zero algebra A has dimension 600 over ℚ.

The primitive kernel P is killed, and H produces no return on L in the first step. Nevertheless the full resolution is infinite. In the indicated simple basis, the determinant of the columns L,H,K,P is −13, so the coefficients span the four-dimensional rational Grothendieck group. The numerical transfer has characteristic polynomial t⁴−85t³+750t²−252t. Its nonzero trace precludes termination on all the coefficients. The right dimension is infinite by the noninvertible twist criterion. The [exact QPA and integer calculation](../../../results/gorenstein-symmetry-counterexample/orthogonal-triangular-seed.md) constructs the ordinary extension by a pushout and checks RHom(L,Z)=0 directly. [Liu and Shen](https://arxiv.org/abs/2609.27191v1).

On this same old base, any further quotient K supported only on vertices two and three with dimension ratio different from 2:9 precludes finite left dimension. Indeed H=S_h is injective, so ν⁻¹H=P_h. Hence M belongs to the inverse Serre closure by the triangle M→P_h→H. Under finite left dimension [claim 27](2026-12-01-114321-one-omitted-simple-in-a-triangular-retraction.md#a-nonzero-thick-subcategory-whose-classes-all-vanish) gives a nonzero indecomposable W of class zero left orthogonal to that closure. Its minimal complex uses only old projectives since it is left orthogonal to S_h. For a module V supported on vertices two and three, applying Hom(−,V) to this minimal complex gives disjoint two-term vector-space complexes: the only possible nonzero differential comes from projective maps P₃→P₂. Thus vanishing for V=M requires 2p₂,ₙ=9p₃,ₙ₋₁ in every degree, where pᵢ,ₙ counts Pᵢ in degree n. Vanishing also for V=K imposes the same equality with its two dimensions instead of 2 and 9. The distinct ratios force both multiplicities to vanish. W would be a shift of P₁, contrary to its zero class. In particular a new K with this support and with RHom(L,K) concentrated in degree one of positive dimension has dim K₃<2 dim K₂ and always fails this test.

## Arbitrarily many universal extensions on this base still give two infinite sides

Keep B,L,H,P as in the 600-dimensional example, but allow any finite list of the universal extensions above, with any ordinary Kᵢ over all four vertices and rᵢ=dim Ext¹(L,Kᵢ)>0. The same conclusion holds with the empty list. Every algebra so obtained has infinite left and right regular injective dimension.

Write h,l,p,kᵢ,zᵢ for simple dimension columns, S for the numerical Serre functor and T_* for the numerical transfer. Here p=Sl and zᵢ=kᵢ+rᵢp. The common Euler orthogonal of l on both sides is the plane W with basis h and v=(10,17,24,0)ᵗ. Indeed the two defining rows are (1,−2,1,0) and (21,−18,4,0). The Euler matrix on this ordered basis and the class of the Serre translate of H are

    E = ((1,−10),(0,−75)),            Sh=(5,3,1,6)ᵗ.

Suppose the left side is finite. All T_*ⁿh belong to W. One equality follows from RHom(H,GⁿL)=0. For the other, GνL=0 implies RHom(TⁿH,νL)=0 for n≥1, and Serre duality gives RHom(L,TⁿH)=0. The case n=0 follows from the choice of H. These classes eventually vanish: the large transfers of H lie in the two-sided Serre closure of the coefficients and in the left orthogonal of their backward closure, where [claim 27](2026-12-01-114321-one-omitted-simple-in-a-triangular-retraction.md#a-nonzero-thick-subcategory-whose-classes-all-vanish) gives class zero.

In fact T_*h≠0 for every list. Set sᵢ=χ(h,kᵢ). The transfer formula is T_*h=Sh−Σᵢsᵢzᵢ since χ(h,l)=0. Pairing on the left with h gives χ(h,T_*h)=1−Σᵢsᵢ², since χ(h,p)=χ(l,h)=0. If T_*h vanished, there would be just one nonzero sᵢ=±1. The equality Sh=±zᵢ forces the positive sign. Yet the first entry of Sh is five, whereas that of zᵢ=kᵢ+rᵢp is at least six. Thus h and T_*h must be independent under the supposed finiteness: a nonzero scalar multiple of h could never have a zero iterate. They span W, so T_* preserves W and is nilpotent there.

For x,y∈W, χ(x,p)=χ(l,x)=0 and χ(y,l)=0. Therefore the transfer formula gives

    χ(x,T_*y) = χ(y,x) − Σᵢ χ(x,kᵢ)χ(y,kᵢ).

In the ordered basis h,v this is E·(T_*|W)=Eᵗ−D, where D is the Gram matrix of the real columns (χ(h,kᵢ),χ(v,kᵢ))ᵗ. Nilpotence would give det(E)=det(E−Eᵗ+D). The left side is −75. The right side is 100+det D≥100 by expanding the two-by-two determinant. This contradiction is independent of all multiplicities and quotient dimension vectors. The argument uses only the classes zᵢ=kᵢ+rᵢp, the terminal block and finiteness of the orbits; it covers all ordinary realizations with these properties.

## Canonical implications

Every finite candidate with split semisimple new algebra needs a terminal split quotient and a nonzero two-sided orthogonal kernel. Universal extensions by a shifted Serre module put truly terminating kernels into the same construction. On the displayed connected base, completing the construction would require a different kind of coefficient.
