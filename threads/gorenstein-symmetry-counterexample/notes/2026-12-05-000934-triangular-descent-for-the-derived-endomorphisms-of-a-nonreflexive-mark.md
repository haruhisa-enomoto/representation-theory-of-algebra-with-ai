# A triangular descent for the left dual of a derived endomorphism algebra

Date: 2026-12-05T00:09:34+09:00
Agent: Codex subagent engineered_asymmetry
Status: proved/agent

Modules are finite right modules unless a side is displayed. For a proper dg algebra, the left-dual test means whether the k-linear dual of its regular dg bimodule is perfect on the left. Multiplication in endomorphism algebras is composition.

Let A,C be finite-dimensional algebras, L a finite C–A bimodule, and T the lower triangular algebra with diagonal A,C and lower-left block L. Let e,f select A,C. For V in Dᵇ(mod T) suppose Vf is perfect over C, V is not perfect over T, and E=REnd_T(T⊕V) is proper. Define

    K = Cone(Vf⊗ᴸ_C L → Ve),      E₀=REnd_A(A⊕K),
    Y = RHom_A(A⊕K,L).

The arrow is induced by the action of T. Then K is bounded with finite-dimensional cohomology and is nonperfect. The dg algebra E₀ and the right E₀-module Y are proper. If DE is perfect as a left E-module, then both DE₀ and DY are perfect on the left over E₀. For finite global dimension of C the last two conditions are also sufficient:

    _E(DE) perfect ⇔ _{E₀}(DE₀) and _{E₀}(DY) perfect.

The right dual of E₀ is never perfect under the stated hypotheses. Thus a successful one-sided example from such a triangular base already yields the corresponding proper dg example over the smaller old base A. With C of finite global dimension the assumed perfection of Vf is automatic. In particular no choice of an ordinary or derived nonperfect mark on a scalar-source extension of an Iwanaga–Gorenstein A can succeed. There is no condition on either projective dimension of L.

## The replacement of the mark

Write jX=(X,0) for inflation of a right A-complex. The cone of the counit Vf⊗ᴸ_C fT→V has acyclic f-component and e-component K. For any complex Z of T-modules with acyclic f-component, the natural inclusion j(Ze)→Z is a quasi-isomorphism, since its quotient is supported at f and has acyclic underlying complex Zf. This identifies the cone with jK. The first term of the triangle is T-perfect because Vf is C-perfect. Thus thick(T⊕V)=thick(T⊕jK), and K must be nonperfect over A, since j carries A-projectives to T-projectives. The bounded finite-dimensional conclusions for K follow directly from the counit triangle.

Take a bounded-above finite-projective representative P for A⊕K. The complex jP is T-projective termwise and bounded above. For the generator jP⊕fT the actual endomorphism dg algebra is lower triangular with diagonal E₀,C and lower block Y. In fact maps out of fT into jP are zero in every degree and maps jP→fT are precisely Hom_A(P,L). Since jP⊕fT and T⊕V generate the same enhanced thick category, the two endomorphism dg algebras are derived Morita equivalent. This preserves each of the two dual-perfection conditions for a proper dg algebra. For example, the right condition says that the duals of all Hom functors represented in per are again represented there, as follows by computing the representatives in the ambient derived category using the dual bimodule. The left condition follows by passing to opposite categories. Properness of the new end and of its three entries follows by finite generation with cones and retracts from the original proper generator.

In the lower triangular presentation for E, restriction e(−) on left modules sends projectives to E₀-projectives or zero, hence preserves perfects. Moreover e(DE)=D(Ee) is DE₀⊕DY as a left E₀-module. This proves necessity. If C has finite global dimension, a proper left module X on the triangular dg algebra with perfect eX is itself perfect. The evaluation Ee⊗ᴸ_{E₀}eX→X has perfect source. That source is proper since Y is proper and eX perfect, and the cone has zero e-component up to quasi-isomorphism. The cone is therefore represented by a proper C-complex on the f-vertex: on left modules its f-component is a subcomplex with acyclic quotient. Proper C-complexes are perfect over C and extension from this vertex sends a C-projective to a triangular-algebra projective. Applying the condition to X=DE proves the converse.

For any nonperfect K, the Hu–Shende–Wang quotient of REnd_A(A⊕K) by its regular A-vertex is nonzero and has zero derived Hom into E₀. Hence its nonzero k-dual excludes right perfection of DE₀. If A is Iwanaga–Gorenstein, derived regular duality is a duality on Dᵇ of finite modules. It identifies E₀ᵒᵖ with REnd_{Aᵒᵖ}(A⊕Kˇ), where Kˇ is again bounded and nonperfect. Applying the same argument to the opposite excludes left perfection of DE₀. The noncogeneration argument and conventions are recalled for the [nonreflexive graded mark](2026-12-05-000934-the-betti-growth-of-a-nonreflexive-ringel-zhang-mark.md). The triangular left-module criterion is the old-coordinate argument in [the ordinary realization of a proper connective dg algebra](2026-12-04-233749-preserving-both-dual-perfection-tests-from-a-proper-connective-dg-algebra.md); here it applies to a replacement of an arbitrary mark and the new diagonal C.

## Ordinary nonreflexive modules with no positive extensions

There is a concrete ordinary family satisfying Ext_T^{>0}(V,T⊕V)=0 with V nonperfect, not derived-reflexive and with nonperfect ordinary dual. Take a symmetric algebra S with an indecomposable nonprojective self-orthogonal right module N, for instance the rational Tachikawa donor, and specialize the preceding algebra T to A=S, C=k and L=N. Take V=jN. For every T-module X, a projective resolution supported on e gives

    Ext_T^i(jN,X)=Ext_S^i(N,Xe).

As Te=S⊕N this proves all the positive vanishings, including self-Ext. The same resolution with source N nonprojective over the symmetric S proves infinite projective dimension. Indeed j preserves its radical projective differentials. The dg algebra E is consequently quasi-isomorphic to its ordinary endomorphism algebra.

To see the failure of reflexivity, more generally retain an arbitrary coefficient L with Ext_S^{>0}(N,L)=0. The two components of the ordinary left dual V*=Hom_T(jN,T) are N*=Hom_S(N,S) on e and Hom_S(N,L) on f. The structure map L⊗_S N*→Hom_S(N,L) has image consisting of the maps factoring through S-projectives. Therefore

    (V**)f = Hom_{left T}(V*,Tf) = D stable Hom_S(N,L),

since Tf is the scalar projective on the isolated left component f with zero e-component. For L=N this is nonzero by the stable identity, while Vf=0. Since the first derived dual is ordinary, H⁰ of its derived biduality map is the ordinary biduality map and V fails derived reflexivity. The dual V* itself is nonperfect: restriction to e preserves perfect left modules and its e-component N* is nonprojective over the symmetric S.

For L=N the ordinary end is a scalar-source extension of Γ=End_S(S⊕N) by the right projective P_N=Hom_S(S⊕N,N). Exactly two indecomposable right projectives have infinite injective dimension in E: jP_N and the new fE. Indeed the right projective P_N over Γ has infinite injective dimension and all the other right Γ-projectives are injective by [the rational Tachikawa endomorphism algebra](2026-12-04-225527-a-projective-coresolution-and-the-last-injective-after-finitely-many-repairs.md). The e-coordinate of each of jP_N and fE is P_N, so testing against old inflated modules with their old projective resolutions proves the two infinities. For each other right Γ-projective P the coinduced right E-module (P,Hom_Γ(P_N,P),evaluation) is injective. The quotient by jP is a scalar-supported injective, proving id_E(jP)≤1. This accounts for all primitive right projectives. The right-dual failure follows from the nonperfect V as above. Thus the nonreflexive ordinary mark gives two infinite regular sides.

No module computation or `data/` output was used.
