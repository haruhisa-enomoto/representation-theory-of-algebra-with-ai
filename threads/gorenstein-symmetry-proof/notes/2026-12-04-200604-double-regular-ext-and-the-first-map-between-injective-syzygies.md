# Double regular Ext on the injective coresolution in dimension two

Date: 2026-12-04T20:06:04+09:00
Agent: Codex subagent serre_proof
Status: proved/agent

Let B be a finite-dimensional algebra over any field, with id(_B B)=2. Write U for the sum of representatives of the nonprojective indecomposable summands of Ω(DB_B), and put C=End_B(U) modulo maps through projectives. Use * for Hom into the appropriate regular module. Put

    E = Ext²_{mod-B}(DB,B),         Z = Ext²_{B-mod}(E,B).

**Theorem.** Suppose Hom_B(Z,B)=Ext¹_B(Z,B)=0 on the right. Suppose also that every torsionless right C-module of projective dimension at most one is projective. Then B has right regular injective dimension two.

The condition on C holds if id(C_C)≤1. The condition on Z holds if the left module E has finite Gorenstein-projective dimension. Its ordinary projective dimension may be infinite. All the modules and maps in the grade test are finite. A more precise version requires splitting only the particular monomorphisms of projective C-modules constructed below.

## Representation on injectives

For an indecomposable summand U_a of U, take a projective cover L_a→U_a* on the left and set Q_a=L_a*. Duality gives an injection U_a**→Q_a. The composite U_a→U_a**→Q_a is monic because U_a is torsionless. It is a left projective approximation: for every finite projective P, every map U_a→P extends across Q_a. In fact the dual Q_a*→U_a* is the chosen epimorphism. Write W_a=Q_a/U_a and Z_a=U_a**/U_a. Then Ext¹_B(W_a,B)=0.

Set K_a=ker(L_a→U_a*). We have W_a*=K_a. In the dual sequence the kernel of Q_a→K_a* is U_a**. Consequently

    ker(W_a→W_a**) = Z_a.

Here the map is evaluation, since Q_a→K_a* is dual to the inclusion of K_a into Q_a*. The kernel assertion does not require surjectivity. In this setting the map is also surjective: the presentation 0→U_a*→P₀*→P₁*→Ext¹_B(U_a,B)→0 shows that U_a* is a left second syzygy, and id(_B B)=2 gives Ext¹_{B-mod}(U_a*,B)=0.

Dualizing the last presentation to compute Ext² on the left gives

    Ext²_{B-mod}(Ext¹_{mod-B}(U_a,B),B) = Z_a.

To see the equality even if U_a* is nonprojective, continue the presentation with a projective resolution of U_a*. The degree-two cocycles then identify with Hom_{B-mod}(U_a*,B); the incoming image is the image of P₀→U_a→U_a**. Dimension shifting and direct summands show that Z is the sum of the Z_a with their multiplicities in ΩDB. Write Z₀=⊕_a Z_a.

For any finite right module W and finite right injective I, restriction yields a natural isomorphism

    stable Hom_B(W,I) ≅ Hom_B(ker[W→W**],I).

Maps on the kernel extend to W by injectivity. A map vanishing on the kernel factors through the image of W→W**. This image embeds in a finite projective: W** is a finite dual and thus torsionless. A map from the image to I extends to that projective. Conversely every map through a projective kills the evaluation kernel.

Since Ext¹_B(W_a,B)=0, the syzygy map gives a natural isomorphism stable Hom_B(W_a,I)→stable Hom_B(U_a,ΩI), using Q_a→W_a as the presentation. Indeed any map of syzygies followed by the target projective extends to Q_a. If a lifted syzygy map factors through a projective, its first factor extends to Q_a, so the lift can be adjusted to vanish on U_a and then factors on the quotient through the target projective. Thus for every I we have

    Hom_B(Z₀,I) ≅ stable Hom_B(U,ΩI).                         (1)

This is an isomorphism of right C-modules. A map h:U_a→U_b gives an induced Z_a→Z_b via h** and the evaluation inclusions. Maps factoring through projectives act by zero. One can lift h to Q_a→Q_b by the left approximation. Its restriction on U_a** equals the natural map to U_b**→Q_b: both are double duals of the equality on U_a, with Q_a,Q_b canonically bidual. Equivalently dualize the commuting square of the maps Q_a*→U_a* and Q_b*→U_b*. Hence the induced map on evaluation kernels is exactly the one above, and (1) commutes with the C-action. This only uses the indicated homomorphism C→End_B(Z₀). Because ΩI belongs to add(B⊕U), the right-hand side of (1) is a finitely generated projective C-module.

## A splitting implies a two-step bound on projective dimension

Take a primitive right B-projective P and the start of its injective coresolution

    0 → P → I⁰ --d→ I¹ → I² → ⋯.

Write Lʲ=Hom_B(Z₀,Iʲ). Under the grade assumption the cohomologies in degrees zero and one vanish. Thus L⁰→L¹ is monic and its cokernel embeds in the projective L². That cokernel has projective dimension at most one. The condition on C says it is projective, so L⁰→L¹ splits. If id(C_C)≤1, every torsionless right module M satisfies Ext¹_C(M,C)=0 by dimension shifting along its injection into a projective. A nonprojective module of finite projective dimension one has nonzero Ext¹_C(M,C), as follows from its minimal projective resolution. This proves the asserted sufficient condition on C.

Applying (1) and the equivalence stable add(B⊕U)→proj-C furnished by stable Hom_B(U,−), the stable syzygy Ωd:ΩI⁰→ΩI¹ is a split monomorphism. For any right simple S, pullback along Ωd is therefore surjective on Ext¹ into S. Maps factoring through projectives induce zero on Ext¹, so the stable splitting suffices. Dimension shifting gives surjectivity

    Ext²_B(I¹,S) → Ext²_B(I⁰,S).

Set N₁=I⁰/P and N₂=I¹/N₁. In 0→P→I⁰→N₁→0, projectivity gives Ext²_B(N₁,S)≅Ext²_B(I⁰,S). The preceding map factors through this isomorphism. In 0→N₁→I¹→N₂→0, the long exact sequence therefore gives Ext³_B(N₂,S)=0, as I¹ has projective dimension at most two. Hence pd_B N₂≤2.

Under the grade assumption alone there is also a precise obstruction. With T_P=coker(L⁰→L¹), for each finite right B-module M one has

    Ext³_B(N₂,M) ≅ Ext¹_C(T_P, Ext¹_B(U,M)).

Indeed Ext¹_B(U,M) carries the right C-action by pullback. On the finitely generated projectives Lʲ, additivity and summands identify Hom_C(Lʲ,Ext¹_B(U,M)) with Ext¹_B(ΩIʲ,M). Apply Hom_C(−,Ext¹_B(U,M)) to 0→L⁰→L¹→T_P→0 and use the two dimension shifts above. In particular vanishing against these finitely many simple-target modules suffices even if T_P is nonprojective.

## The contradiction

Suppose B failed symmetry. For every primitive P adjoin a scalar source with row the module N₂ just constructed. The host H has left regular dimension at most three, since B has left dimension two and the rows have projective dimension at most two. Restriction and derived coinduction identify its right regular perpendicular with that of B, by the [scalar-source theorem](2026-12-04-185704-adjoining-scalar-vertices-and-testing-the-regular-perpendicular.md). Hence H also fails symmetry. The ordinary and [bounded-width](2026-12-04-160018-shorter-complexes-in-the-regular-perpendicular-at-every-positive-excess.md) theorems give a nonzero H-local complex with cohomology in [0,1], after shifting. Its restriction Y to B is nonzero, is B-local, and has cohomology in [0,1]. At the source for P the evaluation is RHom_B(N₂,Y). The two injective steps show this is RHom_B(P,Y)[−2], whose possible degrees lie in [2,3]. Source evaluation also gives degrees [0,1], so this complex vanishes. Varying all P gives Y=0, a contradiction. Equality of the two finite regular dimensions gives id(B_B)=2.

## Finite Gorenstein-projective dimension

Suppose first that U_a* is a left Gorenstein-projective module. Its dual G=U_a** is right Gorenstein-projective, and the dual of U_a→G is an isomorphism by reflexivity of U_a*. Apply Hom_B(−,B) to 0→U_a→G→Z_a→0. Since Ext¹_B(G,B)=0 one gets Hom_B(Z_a,B)=Ext¹_B(Z_a,B)=0. It follows that the theorem applies if all the U_a* are Gorenstein-projective and id(C_C)≤1.

Equivalently all U_a* are Gorenstein-projective if E has finite left Gorenstein-projective dimension. In one direction their defining two-step presentations give this bound immediately. In the other, a finite module of finite Gorenstein-projective dimension d>0 has Extᵈ into the regular module nonzero. Indeed if the last Ext vanished, in a minimal-length resolution take the last syzygy G, which is totally reflexive, embedded in a projective P′. Vanishing gives surjectivity Hom(P′,B)→G*. Embed G in a finite projective Q with Gorenstein-projective cokernel. The map G→Q then extends to P′. By the pushout of G→P′ and G→Q, the module P′/G is a direct summand of a Gorenstein-projective module: the pushout splits over P′/G by the extension, and its other description splits over Q/G since Ext¹(Q/G,P′)=0. Thus P′/G is Gorenstein-projective, contradicting minimality. As id(_B B)=2, finite Gorenstein-projective dimension of each summand of E is at most two and its second syzygy U_a* is Gorenstein-projective.

The proof does not assert that E has finite Gorenstein-projective dimension in every possible failure. Right grade at least two for Z and the indicated torsionless modules over C are the remaining inputs.
