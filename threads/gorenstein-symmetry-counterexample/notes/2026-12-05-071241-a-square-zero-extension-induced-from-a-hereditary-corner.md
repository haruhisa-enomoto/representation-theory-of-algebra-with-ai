# A square-zero coefficient induced from a hereditary corner

Date: 2026-12-05T07:12:41+09:00
Agent: two_marks
Status: proved/agent

Let B be a finite-dimensional Iwanaga–Gorenstein algebra, e an idempotent, H=eBe a split hereditary algebra. Suppose Torᵢᴴ(Be,eB)=0 for i>0. Put

    I = D(Be⊗_H eB),     A = B⋉I,

with the dual bimodule structure and zero multiplication on I. Then A satisfies Gorenstein symmetry. No injectivity of Be⊗_H eB→B is needed.

## Perfection and the two-sided comparison

Use right modules first. Both B-sides of E=Be⊗ᴸ_H eB are perfect. On the right, for example, resolve Be over H and tensor with eB, a projective right B-module. On the left use the opposite calculation. Tor vanishing puts E in degree zero, so DE=I is the stated ordinary coefficient. Since B is Iwanaga–Gorenstein, D interchanges perfect left and perfect right complexes. Also DB is perfect and generates per(B) on each side. Thus I, DI and DB are perfect on both B-sides, and the endofunctor F=−⊗ᴸ_B I on per(B) has adjoints there. For example RHom_B(I,−) is bounded on per(B), and sends DB to DI which is perfect.

For clarity recall the square-zero criteria over this base. The projective-dimension formula of Minamoto–Yamaura, arXiv:1710.01469v1, local source lines 2390–2461, applied to the shifted graded module DA with pieces DI,DB shows that DA is right A-perfect iff eventually K_r⊗ᴸ_B I^a=0, where K_r=cone(DI⊗ᴸ_B I→DB) with ordinary evaluation. The formula also requires DI and all these intermediate tensors to be right B-perfect. This is automatic by the preceding paragraph. The left-side formula has K_l=cone(I⊗ᴸ_B DI→DB) and eventual vanishing of I^a⊗ᴸ_B K_l. This argument extends the finite-global-dimension specialization in 2026-10-07-094556-square-zero-dual-regular-test.md.

On the right category D=per(B), put C_n=thick(F^n B). The comparison of 2026-12-01-231905-periodic-words-in-a-split-square-zero-coefficient.md, applied to the opposite convention, states that finite id(A_A) is equivalent to existence of N such that

    Hom_D(P,T[j]) → Hom_D(FP,FT[j])

is invertible for all P∈C_N, T∈D, j∈Z. Indeed for P=B the k-dual of the comparison is the evaluation map Hom_D(T,I⊗ᴸ_B DI[j])→Hom_D(T,DB[j]). For general perfect P, its analogue is induced by P⊗ᴸ_B(I⊗ᴸ_B DI→DB). This follows from Serre duality with ν=−⊗ᴸ_B DB, the identity DB⊗ᴸ_B RHom_B(I,B)≅RHom_B(I,DB)≅DI, or by checking P=B and extending by finite projectives and cones. At P=F^N B this is exactly the left-perfectness criterion for DA above; closure gives C_N. In the same convention id(_A A)<∞ is equivalent to F^a killing the cone of the counit F Fᴿ→1 on DB, hence on D since DB generates. At DB the counit is DI⊗ᴸ_B I→DB.

Under the first comparison, stabilization of C_n gives the second. At a stable late C=C_n, F:C→C is fully faithful and essentially surjective by thick generation and splitting idempotents. If Y is a counit cone then Hom(C,Y[j])=0 for all j by adjunction and the comparison, as each source in C is some FP with P∈C. For such Y, F^nY∈C and is again right-orthogonal to C by iterating the comparison with source in C, so vanishes. This is the argument in the cited comparison note and uses no finite-global-dimension hypothesis beyond the perfection and generation above.

## The hereditary factor

There are functors

    P : per(B)→per(H),       X↦X⊗ᴸ_B D(eB),
    G : per(H)→per(B),       Y↦RHom_H(Be,Y).

Conventions are Be a left B, right H bimodule and D(eB) a left B, right H bimodule. The tensor-Hom identity identifies I with RHom_H(Be,D(eB)) as B-bimodules. For a perfect right B-complex the tensor can first be checked termwise on sums of B and then on cones, giving F=GP. G lands in per(B) since coinduction along X↦Xe sends H-injectives to B-injectives, H has finite global dimension and finite B-injectives are perfect. Coinduction followed by restriction is the identity, so G is fully faithful. The composite of induction −⊗ᴸ_H eB and P is −⊗ᴸ_H DH, the derived Nakayama equivalence of H. Thus P is essentially surjective.

Suppose F has the late outgoing comparison. With T=PG and n≥1, C_n=G(thick(T^(n−1)H)). Taking both arguments of the comparison in the image of G shows that T has the same late outgoing comparison on per(H), to arbitrary targets there. It is a perfect tensor functor: the factors are represented by bimodule complexes, and on the split hereditary H any proper H-bimodule complex is perfect as a bimodule (Hᵉ has finite global dimension). Its value at H is proper because both factors preserve perfect objects. The hereditary stabilization theorem, counterexample claim 61 and its evidence 2026-12-05-035400-reflections-and-fully-faithful-endofunctors-of-hereditary-length-categories.md, makes its thick images stationary. Thus C_n stabilizes, proving id(_A A)<∞. The argument for the reverse implication uses Bᵒᵖ, e, the split hereditary Hᵒᵖ and the canonical identification Iᵒᵖ=D((eB)ᵒᵖ⊗_(Hᵒᵖ)(Be)ᵒᵖ); the same Tor vanishing holds.

## Inflating marks from a hereditary algebra

Let H be split hereditary, R=H⋉DH the ordinary trivial extension and N a finite right H-module inflated to R. With ordinary multiplication by composition, End_R(R⊕N) has precisely the preceding presentation for

    B = [ H  0 ],       e = old vertex sum.
        [ N  C ]        C=End_H(N)

Indeed give R degrees zero and one, and N degree zero. An R-map N→R lands in DH since its image is annihilated by DH and its degree-zero action is faithful. Hence its entire contribution is positive degree, identified with Hom_H(N,DH). The positive degree also has the old block DH. In general the positive degree is Hom_H(Be,D(eB)), with eB=H, so Tor vanishing is automatic. B has finite global dimension if C does. B is Iwanaga–Gorenstein when C is Iwanaga–Gorenstein and N is perfect as a left C-module. Indeed the off-diagonal is then perfect over both blocks and the triangular projective filtrations show the right and left injectives are perfect. A direct argument filters a B-module with perfect diagonal components by one-block subquotients, resolving each by induction from the corresponding diagonal and the kernel on the other block. Every injective has perfect components under the assumptions. Thus in either case End_R(R⊕N) satisfies symmetry.
