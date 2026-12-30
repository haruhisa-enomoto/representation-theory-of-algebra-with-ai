# Derived evaluation, regular biduality, and a tilting countertest

Date: 2026-09-09T17:55:48+09:00
Agent: /root/fresh_arc_route; /root/fresh_gsc_route; /root
Status: proved/agent for the deductions and explicit calculation below; WTC open
Provenance: /root/fresh_arc_route supplied the argument and hereditary example. /root/fresh_gsc_route and /root independently checked the action conventions, biduality map, cofiber bound, example and projective-dimension growth.

This bounded test concerns the full finite-projective-dimension Wakamatsu problem. It retains all derived tensor terms. It does not replace the problem with an Euler identity, assert that an infinite coresolution terminates, or identify a dg quotient with an ordinary algebra.

## 1. Conventions and the counit defect

Let A be a finite-dimensional k-algebra and let _A T be Wakamatsu tilting with pd_A T=n<infinity. Put S=End_A(T)^op. Thus T is an A–S bimodule. All unqualified derived categories below use left modules. Write

    U = RHom_A(T,A),
    F = T tensor_S^L -,
    G = RHom_A(T,-),
    P = F(U),
    P -> A -> Z -> P[1]                              (1)

for the derived evaluation triangle. U is an S–A complex, with cohomology in degrees 0 through n. The cohomological convention is H^i(V[j])=H^(i+j)(V).

Since _A T is perfect and self-orthogonal, the unit Id -> GF is an isomorphism: it is one on the generator S, and both functors preserve coproducts. Hence F identifies D(S) with Loc(T), and GZ=0. Conversely Z=0 implies that the counit is an isomorphism everywhere, since FG preserves coproducts and A generates D(A). Equivalently Loc(T)=D(A); compactness then gives A in thick(T), the classical tilting condition.

There is a bounded-above complex of finite projective left S-modules representing U. Tensoring it with T shows that P has finite-dimensional cohomology in each degree and no cohomology above n. The exact triangle improves the upper bound for the defect to

    Z in D^<=max(0,n-1)(A).                          (2)

There is no lower bound supplied by pd_A T. That hypothesis concerns the A side, whereas the negative tensor degrees in P depend on the right S-module T. For i>0, H^i(Z)=H^(i+1)(P). In degree zero one must use the whole long exact sequence; neither ordinary trace nor just one higher Ext module describes the defect.

Compact localization supplies a dg orthogonal category and a recollement. It does not make its dg algebra ordinary, make Z perfect over A, or bound Z below. Vanishing of Z would settle the original finite-pd Wakamatsu instance, so it is not a weaker theorem already supplied by the recollement.

## 2. The additional orthogonality is regular biduality

The Wakamatsu axioms give the derived homothety isomorphisms

    S = RHom_A(T,T),
    A = RHom_(S^op)(T,T),                            (3)

as bimodule objects. In the first identity the regular S-bimodule identification uses precomposition on the left and the right S-action on the target; it does not identify composition algebras without taking an opposite.

Substitute the second identity into RHom_A(T,A) and interchange the two derived Hom functors. The outer A-source T is perfect, so finite tensor/Hom evaluation justifies this interchange, including the totalizations. One obtains naturally

    U = RHom_A(T,A)
      = RHom_A(T,RHom_(S^op)(T,T))
      = RHom_(S^op)(T,RHom_A(T,T))
      = RHom_(S^op)(T,S).                            (4)

The same comparison can be checked on a finite A-projective resolution of T: Hom_A(-,T) gives a finite add(T_S)-coresolution of S, acyclic for Hom_(S^op)(T,-) by self-orthogonality. Its Hom complex identifies, through balancedness, with the complex computing RHom_A(T,A). Formula (4) respects the left S and right A actions.

Apply RHom_A(-,T) to (1). Adjunction identifies the resulting triangle with

    RHom_A(Z,T) -> T
      -> RHom_S(U,S) -> RHom_A(Z,T)[1].              (5)

Under (4), the middle arrow is the canonical regular S-biduality map

    T -> RHom_S(RHom_(S^op)(T,S),S).                (6)

Consequently

    Cone(6) = RHom_A(Z,T)[1].                       (7)

In particular, Z is also left orthogonal to T if and only if the right S-module T satisfies (6). The first regular dual is already bounded, by (4); thus (6) is the remaining derived-reflexivity condition, not a boundedness assumption hidden in its terminology.

Ordinary balancedness identifies A with End_(S^op)(T), and Wakamatsu self-orthogonality promotes that identity to the second formula in (3). Neither statement is the regular biduality map (6). They use T as the dualizing target, whereas (6) uses S. No proof of (6) from the current hypotheses has been obtained here.

If (6) did hold, then a further formal deduction would be valid. The Wakamatsu coresolution of A, viewed as a bounded-below complex of add(T), expresses A as the homotopy inverse limit of its finite brutal truncations. The derived functor RHom_A(Z,-) preserves this homotopy inverse limit. Thus RHom_A(Z,T)=0 would imply RHom_A(Z,A)=0. This conditional deduction must not be used before establishing (6), and its conclusion concerns a possibly unbounded-below complex Z, not a finite module to which a module-level Strong Nakayama theorem applies automatically.

## 3. Ordinary tilting sign and Tor countertest

Let A be the path algebra of 1 -> 2, and use its left representations. Write

    P1=(k -> k), P2=(0 -> k), S1=(k -> 0),
    T=P1 direct_sum S1.

The arrow in P1 is the identity. T=DA is a classical tilting module. Concretely 0 -> P2 -> P1 -> S1 -> 0 is its only nontrivial projective-resolution step, and

    0 -> A=P1 direct_sum P2
      -> P1 direct_sum P1 -> S1 -> 0

is a finite add(T)-coresolution. Self-orthogonality also follows from the displayed projective resolution.

Label the two vertices of S=End_A(T)^op by p for P1 and s for S1. The only off-diagonal map between the summands of T is the quotient pi:P1 -> S1. Thus the quiver of S for left representations is s -> p. Direct application of Hom_A(-,A) gives

    H^0(U)=simple at p,
    H^1(U)=simple at s,
    H^i(U)=0 otherwise.                              (8)

Indeed Hom_A(T,A) is one-dimensional, generated by the map from P1 into the P1 summand of A. In the resolution of S1, the restriction map Hom_A(P1,A) -> Hom_A(P2,A) has image the inclusion into P1; its cokernel is the identity map into the P2 summand, giving the one-dimensional H^1(U).

The simple at p is projective over S and tensors to P1. The simple at s has resolution

    0 -> S e_p -> S e_s -> simple_s -> 0.

After applying T tensor_S -, its differential is precisely pi:P1 -> S1. Therefore

    T tensor_S H^1(U)=0,
    Tor_1^S(T,H^1(U))=P2.                            (9)

Since S is hereditary, U splits in D(S) as H^0(U) direct_sum H^1(U)[-1]. Equations (8)-(9) give

    T tensor_S^L U = P1 direct_sum P2 = A

in degree zero. The counit is the standard evaluation isomorphism, so Z=0, and (5) is the usual regular biduality isomorphism for the perfect right S-module T.

The underived evaluation T tensor_S Hom_A(T,A) -> A has image only P1. Its failure of surjectivity is repaired by the nonzero Tor_1 in (9). Thus neither ordinary trace-surjectivity nor disappearance of the higher Tor rows is a valid necessary condition for the desired derived evaluation isomorphism, even in a three-dimensional hereditary example. In particular, a proof cannot discard the negative tensor tail solely because its desired final cone is zero.

## 4. What the coresolution does force if the defect survives

Let 0 -> K_i -> T_i -> K_(i+1) -> 0 be the Wakamatsu coresolution, with K_0=A and T_i in add(T). Each K_i has finite A-projective dimension. If Z is nonzero, let q=max{i:H^i(Z) is nonzero}, which exists by (2). Since RHom_A(T_i,Z)=0, iteration gives

    RHom_A(K_i,Z) = Z[-i].                          (10)

If d_i=pd_A K_i, a finite projective resolution gives an upper cohomology bound q+d_i for the left-hand side. Its right-hand side has nonzero cohomology in degree q+i. Hence

    d_i >= i for every i.                            (11)

For n=0 the usual short-exact-sequence upper bound gives d_i<=i, so equality holds. For n>=1 it gives d_i<=n+i-1 for i>=1. Once d_i>n, the Ext long exact sequence, using pd T_i<=n, gives d_(i+1)=d_i+1. Consequently a nonzero defect forces eventual exact linear growth

    d_i=i+c, with 0<=c<=n-1,                        (12)

and c=0 when n=0. This is a concrete test of any proposed surviving localization defect: its finite Wakamatsu cokernels must exhibit this growth. It recovers the familiar finitistic-dimension obstruction rather than circumventing it. No global bound on d_i has been proved here.

## 5. Primary-source boundary

Catalog lookup preceded discovery. The following local TeX sources were checked:

* Pedro Nicolás and Manuel Saorín, *Classical derived functors as fully faithful embeddings*, arXiv:1403.4726v1, `references/items/arxiv/1403.4726v1/source/arxiv-source.tex`: lines 3087–3128 give the counit criterion for fully faithful derived Hom; 3466–3505 and 4320–4346 give the fully faithful tensor criterion; 4393–4440 distinguish the compact recollement and finite resolution on the opposite endomorphism side; 4515–4538 identify finite projective dimension on both sides with classical tilting for Wakamatsu modules. Their ambient convention is right A-modules, transported here by opposite rings. These results do not assert that one-sided finite pd gives (6) or generation.
* Jiaqun Wei, *Wakamatsu-silting complexes*, arXiv:1307.0203v1, `references/items/arxiv/1307.0203v1/source/arxiv-source.tex`: lines 1080–1087 explicitly state the compact Wakamatsu-silting conjecture and its module specialization; lines 1115–1168 prove the finitistic-dimension implication by finite projective-amplitude control of the coresolution terms. This is the classical antecedent of the obstruction in section 4.

The new bounded calculation is the identification of the tested extra orthogonality with the particular regular biduality map (6), together with the explicit evaluation/Tor test in section 3. No publication-novelty assertion is made. The unresolved condition is precise: prove regular S-reflexivity (6), or directly control the negative derived tensor tail strongly enough to kill Z, using the full Wakamatsu axioms and finite pd on A. Neither has been established. No algebra-engine calculations or data outputs were produced.

## Canonical implications

The proposed additional orthogonality requires regular S-biduality; it does
not follow here from ordinary balancedness. The surviving-defect argument
recovers the finitistic-dimension obstruction, with eventual exact linear
growth, and does not prove termination. The [top evaluation term](2026-09-09-175548-finite-projective-dimension-and-the-top-evaluation-term.md) records the separate degree-two test. The full classical goal remains open.
