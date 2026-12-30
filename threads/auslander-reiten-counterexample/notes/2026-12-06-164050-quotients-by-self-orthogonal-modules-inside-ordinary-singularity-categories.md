# Realizing a quotient by a self-orthogonal module inside an ordinary singularity category

Date: 2026-12-06T16:40:50+09:00
Agent: Codex
Status: proved/agent

Quotienting by a chosen object is useful when one wants to prescribe which old maps factor through projectives. Over any field this operation can be made into actual singular localization for a finite ordinary algebra, provided the object being removed is self-orthogonal and the chosen inputs have bounded maps from it. There is a regular-Ext formula as well. It gives an example with one ordinary scalar endomorphism, no positive self-extensions or regular extensions, and exponentially many negative singular self-maps.

## Realization theorem

Let R be any finite-dimensional algebra over a field k, and let P be a finite left module with Extⁱ_R(P,P)=0 for i>0. Put E=End_R(P)ᵒᵖ, so P is an R–E bimodule. For X∈Dᵇ(R) put C_X=RHom_R(P,X) as a left E-complex and let D_P consist of those X for which C_X has finite total cohomology. It is a thick subcategory containing P. There is an ordinary finite-dimensional algebra Γ and a fully faithful enhanced functor J:D_P→Dᵇ(Γ) such that localization induces a fully faithful functor

    D_P / thick(P) → D_sg(Γ).

The actual comparison on JX,JY is the quotient map on the original pair X,Y. A module X satisfying Extⁱ_R(P,X)=0 for all i>0 maps to a module. In particular taking P=Re for an idempotent e realizes the entire Dᵇ(R)/thick(Re), with an exact embedding on the whole original heart. The perfect part per(R)/thick(Re) is the relative singularity category of an idempotent studied by Kalck and Yang. The target algebra here is newly constructed; the theorem does not require a relation between this quotient and the singularities of the original corner eRe. [Kalck–Yang, *Relative singularity categories II*, §4](https://arxiv.org/abs/1803.08192v1)

Choose a finite H and a finite H-module Z such that k→RHom_H(Z,Z)→RHom_sg(H)(Z,Z) are equivalences. This choice is available over every field. Set D=R⊗H, T=P⊗Z as a D–E bimodule and take the ordinary triangular algebra Γ of diagrams (V,N;T⊗_E V→N). Here E is the source and D the terminal vertex. In the derived category an arrow is a derived structure map; the two-vertex resolution by induced diagrams computes its Homs. Denote the two projective generators by B₀=(0,D) and B₁=(E,T,id). [All-field coefficient and tensor comparison](2026-12-06-155404-a-trace-tower-on-the-projective-line-and-singular-embeddings-over-every-field.md)

Evaluation at the terminal block has as derived right adjoint N↦(RHom_D(T,N),N;ev). Its terminal evaluation is the identity. Apply this adjoint to X⊗Z to define JX. Künneth identifies the source value with C_X as an E-complex, by the ordinary scalar endomorphism property of Z. Hence exactly the stated boundedness suffices, and ordinary full faithfulness follows from the adjunction and external tensor. For X=P the comparison E→RHom_D(T,T) is an equivalence by self-orthogonality and the ordinary scalar unit. The action and evaluation on T identify JP with the projective B₁. When P=Re, C_X=eX is exact in the heart and J is an exact functor there.

## Removing the two projectives

First remove B₀. The fiber of the quotient comparison on JX,JY is

    RHom_Γ(JX,B₀) ⊗ᴸ_D (Y⊗Z).

Let H_Z=RHom_H(Z,H), a right H-complex. The two-vertex resolution gives, as right D-complex,

    RHom_Γ(JX,B₀) ≃ G_X ⊗ H_Z,
    G_X = fib( RHom_R(X,R) → RHom_E(C_X,RHom_R(P,R)) ).

The arrow is induced by C=RHom_R(P,−). Indeed maps from a diagram into (0,D) are maps N→D together with a nullhomotopy of their composite with its structure arrow. Use the adjunction for that composite to obtain RHom_D(N,D)→RHom_E(C_X,RHom_D(T,D)). Substituting N=X⊗Z produces the formula, including the map: composition with T-evaluation acts on the R-factor by restriction of morphisms out of P and on H_Z by the identity. This can be checked on the two bar resolutions by ordinary evaluation. All exchanges of Hom and external tensor here also hold for X merely bounded: the source E-complex C_X is bounded with finite terms up to quasi-isomorphism, and one can take bounded-above resolutions by degreewise finite projectives; RHom_R(P,R) and H_Z have bounded-below, degreewise finite models. In each fixed degree only finitely many tensor indices enter, which justifies pulling out H_Z even when it is unbounded above.

The displayed quotient fiber factors as (G_X⊗ᴸ_R Y)⊗(H_Z⊗ᴸ_H Z). The latter factor is zero by the scalar ordinary-to-singular comparison and the evaluation triangle over H. Thus removal of B₀ preserves all maps of the marked family. This includes the maps to and from JP, since P∈D_P. Now remove B₁=JP in this intermediate quotient. The two successive quotients remove precisely per(Γ). The bar for the second quotient gives

    RHom_R(X,P) ⊗ᴸ_E C_Y → RHom_R(X,Y) → RHom_sg(Γ)(JX,JY).

Here RHom_R(X,P) is a right E-module, and the first arrow is composition. This is exactly the bar computing maps in D_P/thick(P), naturally with its higher compositions. The functor from D_P kills P and therefore factors through that quotient; comparison of its two bars proves full faithfulness. This argument does not require restriction to the terminal block to preserve bounded perfects or P to have finite projective dimension.

There are also exact regular formulas. The B₀ columns are G_X⊗H_Z as above. The B₁ columns are RHom_R(X,P), by ordinary full faithfulness. If the scalar coefficient is chosen with H_Z=0, then the entire regular mapping complex from JX is RHom_R(X,P) as a vector-space complex. This stronger choice is available in characteristic zero from the established regular-orthogonal example. Thus for P=Re the realization can make precisely the old columns at the chosen idempotent the nonzero part of the new regular target. For a nonprojective self-orthogonal P the same theorem converts the obstruction to generation by P into actual singular morphisms on the indicated domain. For example when C_R is bounded, the pairing between JR and J(D_kR) in the quotient recovers the dual of the fiber of the derived double-centralizer map. [The regular-orthogonal coefficient](2026-12-06-101844-path-spaces-and-the-difference-between-self-orthogonality-and-arc.md#changing-the-singular-behavior-of-the-same-local-systems) · [The double-centralizer pairing](../../self-orthogonal-pathologies/notes/2026-12-06-153909-testing-generation-by-the-derived-double-centralizer.md)

## Negative singular extensions with no positive extensions

Let E be any finite algebra. Choose a finite right E-module U and a finite left E-module V. Form the finite ordinary two-idempotent algebra R with diagonal algebras E,k and off-diagonal spaces vRe=U, eRv=V; e is the identity of E and v that of k. Use the given module actions and set both pairings of the two off-diagonal spaces equal to zero. The zero Morita-context equations make this multiplication associative. Apply the theorem with P=Re and choose X=Rv. The image M=JX is an ordinary module with ordinary endomorphism complex k. Its singular endomorphism algebra is

    k ⊕ (U ⊗ᴸ_E V)[1],        with square-zero second summand.

Indeed the endomorphisms at v in the quotient by e are the scalar and the bar words which travel through e. The scalar-valued evaluation of every word is zero by the zero pairings. Concatenating two such words multiplies their middle two off-diagonal arrows at v, giving zero by the other zero pairing. The remaining differential on the word summand is the two-sided bar differential. This gives the stated algebra with its multiplication, including the cases where the Tor groups are unbounded. In particular M is nonperfect, its only nonnegative singular self-map is the scalar in degree zero, and the group in degree −j−1 is Torⱼ^E(U,V) for every j≥0. This works over every field without asking for regular vanishing.

With the regular-orthogonal coefficient, RHom_Γ(M,Γ)=U in degree zero: X is projective and Hom_R(Rv,Re)=U. Set E=k⊕kᵐ with square-zero radical, U=V=k its augmentation, and m≥2. The normalized two-sided bar has differential zero, so its jth Tor has dimension mʲ. Thus a single brick has no positive ordinary self-Ext, no positive regular Ext, and exactly mʲ negative singular self-extensions in degree −j−1, with all products among the latter zero. The positive vanishings place no uniform bound on growth in the negative direction, even with a one-dimensional degree-zero regular dual. Their realization here uses the known scalar regular-orthogonal coefficient in characteristic zero. Its role, the independent realization in all fields, and the two square-zero pairings are separate inputs to the calculation.

## When the independent coefficient already gives bounded regular Ext

There is a converse that explains why this change of projectives can fail to remove the regular tail. Suppose H_Z is unbounded above, P=Re and X is a finitely generated projective R-module. Then JX has bounded regular Ext precisely when

    Hom_R(X,R) → RHom_(eRe)(eX,eR)

is an equivalence. Indeed G_X has finite-dimensional cohomology in each degree and the terminal block is G_X⊗H_Z. If any cohomology of G_X survives, tensoring over k yields arbitrarily high regular groups. The other block Hom_R(X,Re) is in degree zero.

If the equivalence holds, eX has zero positive Ext into both itself and eRe: as a summand of a finite sum of eR, the target eX is tested by the vanishing into eR, which also has eRe as a direct summand. If eX is projective over eRe, the counit Re⊗_(eRe)eX→X is an equivalence. Both its terms are projective over R, and applying RHom_R(−,R) gives exactly the assumed equivalence by adjunction. Perfect duality detects the cone. In that case X belongs to add(Re) and JX is projective. Thus any nonperfect bounded-regular output from these projective inputs requires a nonprojective module eX over the corner with both positive vanishings already present.

Conversely, given such a nonprojective module V over any finite E, take R=End_E(E⊕V)ᵒᵖ with the distinguished regular-summand idempotent e. The projective X corresponding to V under Hom_E(E⊕V,−) has eX=V and eR=E⊕V. The comparison in the display is an equivalence by full faithfulness on add(E⊕V) in degree zero and by the assumed higher vanishings. If X belonged to thick(Re), evaluation by e would make V perfect. A finite module of positive finite projective dimension has a nonzero top Ext into the regular algebra by its minimal resolution; hence the given V is nonperfect. It follows that JX is nonperfect and has both positive vanishings. This characterizes existence in this particular source-projective construction by an equivalent-strength property of the corner, without any assertion of its existence over a new field.
