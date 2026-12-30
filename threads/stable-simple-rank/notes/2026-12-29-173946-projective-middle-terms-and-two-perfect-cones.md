# Projective middle terms and two perfect cones

Date: 2026-12-29T17:39:46+09:00
Agent: Codex /root/dg and Codex /root
Status: proved/agent. No independent audit or owner check.

The construction of the rows, the finite algebra and the two smooth
resolutions is due to Codex /root/dg. This is a direct construction.
No identification with the product quotient of [Claim 99](../CLAIMS.md)
is needed or asserted. The embedding into the category of triples is
due to Codex /root. Both agents obtained the extension quotient.

Let A,B be split basic symmetric algebras without projective simples. Let F:B→A and G:A→B be exact inverse stable Morita functors, biadjoint and reduced, inducing on the stable categories mutually inverse equivalences. Use left modules and finite products. Write Γ for the stable equivalence Ω_A F and identify projective-free labels across the two sides by Γ, writing X_A and X_B for corresponding representatives. Thus the functors here play the role of Σ times the label identification and its inverse shift, respectively. We use notation R_i^A=rad P_i and L_i^A=P_i/soc P_i, with analogous B-labels. Each is also a label on the opposite side. Stable Hom spaces use the identification Γ. Let h_A(X,Y),p_A(X,Y) denote ordinary and projective-factor Hom dimensions and use similar notation on B.

## Diagrams and the duality between their descriptions

Consider the category of diagrams

    0 → X_A → P_X → F X_B → 0

with P_X projective and exact rows. First permit arbitrary modules. A morphism consists of a:X_A→Y_A, b:X_B→Y_B and p:P_X→P_Y completing a commuting diagram with outer arrows a,Fb. The exact structure uses exact sequences on all components. Choose an adjunction F⊣G with unit η. Pulling back the G-image of the row along η gives

    0 → G X_A → Q_X → X_B → 0.

The middle is projective: the connecting map of the first row is a stable isomorphism and remains so after applying G and composing with the unit. The correspondence is a fully faithful functor to these second diagrams, with the morphisms using G a and b on the ends. Indeed extension classes are identified by the derived adjunction, natural in both ends. For fixed a,b the existence conditions agree. The torsors of choices for the middle arrow have underlying spaces Hom_A(FX_B,Y_A) and Hom_B(X_B,G Y_A), identified by the adjunction via this pullback. These facts also give essential surjectivity on the second diagrams.

Each projective-free label X determines one such row up to isomorphism. Choose its stable boundary Ω_A F X_B→X_A to be the fixed identification. The projective-middle condition says exactly that this boundary is invertible in the stable category. Any stable automorphism of a projective-free module lifts to an ordinary one, since projective-factor maps lie in the radical. This proves the assertion, including that any two such rows have morphisms for every compatible pair of maps a,b, where compatibility is equality of stable classes. For arbitrary modules there are also the endpoint diagrams

    E_i=(P_i,P_i,0),            L_j=(0,F P'_j,P'_j)

in the order (X_A,P_X,X_B). These split off, since the relevant projective ends are also injective.

For a projective-free label, P_X has multiplicity vector h_B(X,R^A_i) and Q_X has multiplicity vector h_A(L^B_j,X). Indeed P_X→F X_B is a projective cover, since the embedded X_A is projective-free and therefore contained in the radical. Dually G X_A→Q_X is an injective envelope. Thus

    Hom_A(P_X,S_i^A) ≅ Hom_A(F X_B,S_i^A) ≅ Hom_B(X_B,G S_i^A),
    Hom_B(S_j^B,Q_X) ≅ Hom_B(S_j^B,G X_A) ≅ Hom_A(F S_j^B,X_A).

These are natural on diagrams. By the normalization of the label identification and reducedness, G S_i^A is the B-representative of R_i^A and F S_j^B the A-representative of L_j^B, proving the claims. All indecomposable projectives occur among the P_X and Q_X on taking the respective simple labels.

The endpoint E_i and L_j are projective-injective for this exact structure. In the first description Hom(E_i,X)=Hom_A(P_i,X_A), Hom(X,E_i)=Hom_A(P_X,P_i). In the second description Hom(X,L_j)=Hom_B(X_B,P'_j), Hom(L_j,X)=Hom_B(P'_j,Q_X). All are exact on conflations. One has Hom(E_i,L_j)=0 and Hom(L_j,E_i)=Hom_A(F P'_j,P_i).

## The two ideals

Fix a finite list W as in [Claim 99](../CLAIMS.md), with both ordinary endomorphism algebras D_A,D_B of finite global dimension and including both sets of simple, radical and socle-quotient labels. Use the full category on the projective-free diagrams on the list and its algebra R, in path order e_X R e_Y=Hom(X,Y). Here D_A and D_B are the path-order algebras of the corresponding projective-free representatives. The list exists by the enlargement argument in Claim 99, which uses only the biadjunction and the stable equivalence, applied to the shifted Morita pair inducing Γ and its inverse. The algebra R surjects onto D_A and D_B by the endpoint maps. Write I for the kernel of the B-endpoint map and J for that of the A-endpoint map. Since a morphism in I has p landing in Y_A while a morphism in J kills the first term of its source, I J=0. More concretely

    I(X,Y)=Hom_A(P_X,Y_A),       J(X,Y)=Hom_B(X_B,Q_Y).

For the second formula use the pullback description, where a morphism with G a=0 factors through X_B. Thus I is a faithful projective-injective right D_A-module on precisely the e_{L^A_i}D_A labels. Indeed every map P_i→Y_A kills the socle, and all the L_i^A together generate every module represented on the list. Dually J is a faithful projective-injective left D_B-module on precisely the D_B e_{R^B_j} labels. The injectivity assertions follow by ordinary projective duality. Both ideals are nilpotent: powers of I evaluated on P_X have images further and further inside the ordinary radical of the A-target. The analogous argument is by socles on the other side. Hence R has one vertex per label, with

    ann_left J=I,              ann_right I=J,
    R/(I+J)=h=End_st(W)^op.

The last assertion follows by endpoint compatibility. In particular the corner of the endomorphism algebra of the full list of diagrams including E_i and L_j has I and J as the ideals through the two endpoint families.

In fact

    I²(X,Y)=Hom_A(P_X,rad Y_A),        J²(X,Y)=Hom_B(X_B/soc X_B,Q_Y).

For I² the inclusion follows because the injection of a projective-free module into a projective has radical image. A map P_X→rad Y_A lifts through the radical of a projective cover of Y_A, which is a sum of R_i^A on the list. Its embedding into that cover extends along its embedding into the corresponding P_{R_i^A} by injectivity. This gives the required factorization in I². The dual argument gives J².

For B_X=D_B e_X as a left R-module and A_X=e_XD_A as a right R-module this proves

    Ω_R B_X ∈ add D_B    iff X is A-simple,   Ω_R B_{S_i^A}=B_{R_i^A};
    Ω_{R^op} A_X ∈ add D_A iff X is B-simple, Ω_{R^op} A_{S_j^B}=A_{L_j^B}.

Indeed Ω_R B_X=I e_X, annihilated by I precisely if X is semisimple. At a simple label the displayed natural identifications of Hom spaces prove the syzygy formulas. The annihilator argument gives Ω Tr B_X=A_X and Ω Tr A_X=B_X directly, since dualizing R e_X→B_X gives e_X J⊂ e_X R and the quotient is A_X. The two smooth endomorphism algebras and the tilting equivalence are described below.

## A smooth pair of endomorphism algebras

The algebra Q=End_R(R⊕D_B)^op has finite global dimension. In fact its ideal through D_B has injective multiplication because maps from the R-generator into D_B are the ordinary D_B and the other side is J. Both factors of this multiplication are projective on the D_B side. The quotient is R/J=D_A. More explicitly, the ideal is perfect over Q^e by inflating a finite bimodule resolution of D_B along the two off-diagonal projective factors. It is also projective on each side over Q, so D_A is perfect over Q on each side. Inflating a finite bimodule resolution of D_A then proves perfection over Q^e of the quotient, hence of the diagonal of Q. Dually Q'=End_{R^op}(R⊕D_A) is smooth.

There is a tilting equivalence between Q and Q' retaining the R-projective labels and replacing each B_X by Z_X=[R e_X→B_X] in degrees 0,1. The stalks R e_X together with these complexes generate; positive shifts vanish since maps to B_X out of an R-projective lift along its cover and negative shifts vanish since the cover is epic. Endomorphisms of the Z-labels are given by ordinary projective maps R e_X→R e_Y modulo maps factoring via the source quotient B_X→R e_Y: the map on B is uniquely forced and always exists since every projective map preserves I. Thus this block gives D_A, as the homotopies give J. The Hom blocks from R to Z and from Z to R are I and D_A respectively, with the ordinary compositions inherited from R. These are exactly the blocks on the right-module side, taking the stated opposite conventions. The equivalence follows from the tilting criterion. Thus the presence of two smooth resolutions by itself does not identify the two sets of labels on which first syzygy remains on the list.

## Exact sequences inside the lists

For X in the list, suppose that an ordinary A-submodule N⊆X also lies in add W, with X/N semisimple of vector d. Then there is a short exact sequence

    0→R e_N ⊕ B_{R^A(d)} → R e_X ⊕ B_N → B_X →0.

Here e_N and similar notations include sums with multiplicities; R^A(d) is the sum of A-radical labels with multiplicities d. To verify it, choose a projective map P_A(d)→X covering the specified quotient. It factors through L^A(d) since X is projective-free, giving a map g:L^A(d)→X. Its restriction to R^A(d) lands in N and gives c:R^A(d)→N. With f:N→X the inclusion and r:R^A(d)→L^A(d) the diagonal boundary map, one has c f=r g in path order. Lift f,c,g to R and write j=c f−r g, using for r in I the following canonical generator. The row for R_i^A has P_i embedding its radical as the minimal injective hull inside P_(R_i^A), and r is projection onto this summand followed by the quotient, with B component zero. Thus j∈J.

Write p_Z:R e_Z→B_Z for the canonical projection. Take the second arrow to be p_X plus the map B_N→B_X given by f. On R e_N the first arrow is given by f and −p_N. On B_{R^A(d)} it is given by −j and c; the j component is well-defined to R e_X because I J=0 there. The compositions vanish. To prove exactness, the kernel of the second arrow surjects onto B_N with kernel I e_X. The first arrow surjects after projection to B_N, and the kernel of that projection on the leftmost term is parametrized by I e_N and lifts along p_N of the image under c. On I e_N the map to I e_X is the injective map induced by f in the one-sided formula. On B_{R^A(d)} the resulting map to its cokernel is induced by r g, which gives the identity on the d specified top coordinates. More explicitly, right multiplication by the map X→X/N identifies I e_X / I e_N with I e_{X/N} by the right D_A projectivity and the exactness of the functors Hom_A(L^A_i,−) on these modules. The composite g followed by this quotient is the head map. The resulting r times the head map gives the simple syzygy isomorphism B_{R^A(d)}→I e_{X/N} from the preceding section. This proves exactness by the two kernel comparisons.

In the exact category add(R⊕D_B) with the inherited short exact sequences, if W is closed under taking the indecomposable summands of all ordinary radical layers, the classes B_X freely generate the exact Grothendieck group and

    [R e_X]−[B_X]=Σ_i [X:S^A_i] [B_{R^A_i}].

Indeed the sequence with N=rad X proves the formula by iteration. Independence follows by ordinary R-composition vectors since the Cartan matrix of D_B is unimodular. The dual statement holds for right modules when the B-side list is closed under the required successive socle quotients. These closure requirements are separate; I do not assert that one can make a finite list satisfy both simultaneously.

Without any such closure, an indecomposable R e_X splits as the middle term of a nonsplit exact sequence with both ends in add D_B exactly when X is an A-simple. Necessity follows since both ends are annihilated by I, hence I² e_X=0, and sufficiency follows by taking the simple syzygy sequences. The dual description marks the B-simples on the right.

## A fully faithful embedding on all diagrams

This part is the lead's argument. Use the normalized symmetric adjunction so both compositions of units and counits over the same vertex are identities. Let GF=1⊕P, the first component given by the unit. Assume the monomorphism c:F→FP of stable-simple-rank Claim 106, e.g. the disjoint normalized situation of that claim. Write ε_A:FG→1 for the counit of F⊣G and η_A:1→FG for the unit of G⊣F.

Send the row to the pullback inclusion Q_X→G P_X. Its adjoint F Q_X→P_X is epic. Indeed its composite to F X_B is the canonical projection along the pullback, by the triangle identity. Its restriction to F G X_A surjects onto X_A by the counit, proving the assertion. Both maps split by projectivity and injectivity.

For a map p:P_X→P_Y preserving these pullbacks, let l:X_A→F Y_B be its restriction followed by the quotient. Then G l takes values in η(Y_B). This implies c_{Y_B} l=0 since c is the composite η_A F followed by projection to F P. Thus l=0. The induced map f:F X_B→F Y_B has G f carrying η(X_B) into η(Y_B), by surjectivity of Q_X→X_B. Hence G f·η(X_B)=η(Y_B)·b for a unique b:X_B→Y_B. Adjunction now gives f=F b. The A component is also uniquely determined since it is the restriction to the kernel. This proves full faithfulness.

## The two extension groups

Both /root and /root/dg obtained the following quotient for the split heart. Let U be a row 0→X→P→FY→0 and U′ a second row with primes. Let P_B denote the external complement of GF and Q_A that of FG. Denote the ambient split heart of triples by ℋ, with exact sequences split on projective components. Its monic-arrow, epic-adjoint subcategory is extension-closed. Write 𝒵 for the exact category of the rows.

One has

    Ext¹_ℋ(U,U′) ≅ Hom_A(X,F P_B Y′) / c_{Y′} PHom_A(X,FY′),
    Ext¹_𝒵(U,U′) ≅ Hom_st,A(X,FY′).

In the first quotient the second group embeds as the part induced by c_{Y′}:FY′→F P_B Y′. In particular their cokernel is PHom_A(X,(coker c)Y′).

Indeed the standard off-diagonal entry of an extension in ℋ is a map Q→G P′ modulo the images of Hom_A(P,P′) and Hom_B(Q,Q′). Project first to G P′/Q′=P_B Y′; this kills exactly the second image because Q′ embeds as that kernel. Restrict next to G X⊆Q, which is surjective on Hom spaces by injectivity of P_B Y′. The kernel consists of maps Y→P_B Y′. Any such map lifts to G P′ since P_B Y′ is projective. The adjoint FY→P′ composed with P→FY produces the desired lift of that entry from Hom_A(P,P′), since the map Q→G F Y is η(Y) on the quotient Y. Finally restricting p:P→P′ to X and projecting onto FY′ realizes exactly the projective factors X→FY′: each such factor lifts through the epimorphism P′→FY′ and extends to P because P′ is injective. Under adjunction the contribution of p after the two reductions is precisely c_{Y′} times that factor, by the definition c=Fπ·η_A F with π:GF→P_B. This proves the first formula.

For the second formula the endpoint projections 𝒵→A-mod and 𝒵→B-mod are exact and induce a common stable category equivalence. Here are details. They are full on morphisms by the boundary description. Their kernels consist of maps through the projective-injective endpoint rows L and E respectively by the diagram formulas, and a map whose A component factors through a projective itself factors through a sum of endpoints by subtracting a lift through an E. There are enough projective-injectives: take a sum of E's mapping onto the X component, and of L's mapping onto Q via the second description; the resulting map onto U is epic on both ends, hence also on P. The kernel is a row with projective middle since the P-epimorphism splits. For enough injectives take the dual construction or embed P into projectives using maps to E and embed Y using maps to L. This proves the assertion on stable categories by the exact Frobenius construction. Thus the second formula is the usual stable description of Ext¹_A(X,X′), with FY′ the suspension of X′ up to a projective.

To see the comparison explicitly, split the projective middle terms and the pullback projectives in a conflation of 𝒵. The component of the off-diagonal entry on GX maps into G P′. On composing with G P′→G F Y′ it equals, up to sign, G of the connecting map X→FY′, since the latter is the composite of the inclusion of X into its extension data and the projection along the chosen P-splitting. More explicitly, if X″ is the extension of X by X′, its inclusion in P′⊕P has first component u:X″→P′ extending X′→P′. Thus P′→FY′ after u descends to f:X→FY′. In the pulled-back rows the image of GX″→Q′⊕Q has second component GX″→GX→Q. The relation with GP′⊕GP says that the first component of this latter map equals G u minus a map into Q′. Passing to P_B Y′ kills that last map, so restriction gives π G f as claimed. Adjunction identifies this with c_{Y′} f. The cokernel assertion now follows by applying Hom_A(X,−) to 0→FY′→F P_B Y′→(coker c)Y′→0, whose middle is projective.

These endpoint functors are also detected by admissible morphisms in the split heart. The residual maps G P/Q and ker(F Q→P) are P_B Y and Q_A X. The first formula is immediate, and the second follows from the dual row or the adjunction squares. Both residual functors preserve conflations by the kernel-cokernel sequence. Hence when P_B,Q_A are faithful, an admissible monomorphism or epimorphism in ℋ between images induces the corresponding monomorphism or epimorphism on X,Y. Its cokernel or kernel is then again a row.

## A criterion for the image

This section and the rest of the note are due to /root. Use the normalization
and the monic $c$ above. Write $\eta_A,\varepsilon_B$ for the unit and
counit of $G\dashv F$ and $\eta_B,\varepsilon_A$ for $F\dashv G$.
Use $\pi_A:FG\to Q_A$, $\pi_B:GF\to P_B$ for the complementary
projections along the units, and $\iota_A,\iota_B$ for their sections
with image the kernel of the corresponding counit.

Let $Z=(P,Q,i)$ be a triple with $P,Q$ projective, $i:Q\to GP$ monic
and $\sigma=\varepsilon_A F i:FQ\to P$ epic, with the subscripts
on natural transformations suppressed when determined by the argument.
Put $u=\operatorname{coker}i$, $v=\ker\sigma$. These are projective.
Use the test triples
$$
 V(D)=(Q_A D,GD,\operatorname{adj}(\pi_{A,D})),\qquad
 W(E)=(FE,P_B E,\iota_{B,E})
$$
for $D,E$ projective. The adjoint arrow of $V(D)$ uses $F\dashv G$.
One can also use these triples in the ambient category of arrows, without
constraints on their arrows. There are canonical isomorphisms
$$
 \operatorname{Hom}(V(D),Z)=\operatorname{Hom}_A(D,v),\qquad
 \operatorname{Hom}(Z,W(E))=\operatorname{Hom}_B(u,E).
$$
Indeed for $q:GD\to Q$ the condition is that $\sigma Fq$ vanish on
$\eta_{A,D}$, and then the first component is forced. Dually for
$p:P\to FE$ the condition is that $\varepsilon_{B,E}\,Gp$ vanish on
$i$, and the second component is forced.

**Criterion.** The triple belongs to the image of the rows exactly when
every composite $V(D)\to Z\to W(E)$ vanishes.

Let $s:GP\to u$ be the quotient, $k=Fs\,\eta_{A,P}:P\to Fu$ its
adjoint, and $X=\ker k$. Because $s=\varepsilon_{B,u}Gk$, we have
$GX\subseteq Q$. Take the two universal test maps for $D=v,E=u$
corresponding to the identities. If $q:Gv\to Q$ is the second component
of the first map, the second component of the composite vanishes iff
$Gk\, i q=0$. This also forces the first component to vanish, since
$\pi_{A,v}$ is epic and $k\sigma Fq=0$ by adjunction. Taking the
adjoint of $Gk\,i q$ under $G\dashv F$, the condition becomes
$$
 (F i)(v)\subseteq FG X.
$$
It tests all composites by naturality. Since $\sigma$ restricts on
$FGX$ to the counit onto $X$, the inclusion is equivalent to the
induced map $F(Q/GX)\to P/X$ being an isomorphism. This gives the
desired row with $Y=Q/GX$. Indeed for the resulting map $h:P\to FY$
the composite $Gh\,i$ is the quotient to $Y$ followed by $\eta_{B,Y}$,
by the adjunction. Thus the pullback recovers $Q$. Conversely on a
row $s=\pi_{B,Y}Gh$ and $k=c_Y h$, so $\ker k$ is the original $X$
by monicity of $c$, and the displayed condition holds.


## Two perfect cones on the endomorphism algebra with endpoints

Adjoin all endpoint rows to the finite list and let $\mathcal R$ be its
algebra in path order. Write $a(D),b(E)$ for the endpoints
$(D,D,0),(0,FE,E)$ and $a,b$ for the corresponding idempotents summed
over indecomposable projectives. Use coordinates $X_Z,Y_Z$ for the two
ends of a row $Z$, and $P_Z,Q_Z$ for its projective middles.
Assume the algebras $E_A=\mathcal R/[b]$, $E_B=\mathcal R/[a]$ of the
respective lists of ends have finite global dimension. Lists with this
property can be taken as in Claim 99, including the projectives at each end.
Use the following bimodules in path order, with composition of kernels
given by derived tensor product over $\mathcal R$ in the written order.
$$
\begin{aligned}
 U(Z,Z')&=\operatorname{Hom}_A(P_Z,P_{Z'}),\\
 V(Z,Z')&=\operatorname{Hom}_B(Q_Z,Q_{Z'}),\\
 T(Z,Z')&=\operatorname{Hom}_B(Q_Z,GP_{Z'}),\\
 M(Z,Z')&=\operatorname{Ext}^1_{\mathcal H}(Z,Z').
\end{aligned}
$$
In this notation $V$ is a bimodule independent of the test-triple
notation. The arrow calculation gives the exact sequence
$$
 0\to\mathcal R\longrightarrow U\oplus V
 \xrightarrow{(p,q)\mapsto i' q-Gp\,i} T\longrightarrow M\to 0.
$$
The two maps from $\mathcal R$ into $U,V$ are individually injective,
by fullness and faithfulness on diagrams and the monic and epic
conditions on their arrows. Indeed $p$ determines $q$ by $i'$ and $q$
determines $p$ by $\sigma$.

The canonical multiplications give $U^2=U$, $V^2=V$, $VU=T$. To see
this, $U(-,Z')$ is represented by $a(P_{Z'})$ and $V(Z,-)$ is
corepresented by $b(Q_Z)$. Hence the first two products are evaluations,
and the last is $\operatorname{Hom}(b(Q_Z),a(P_{Z'}))$, as asserted.
Under these identifications the two maps into $T$ come from the units,
up to sign.

Set $K=[\mathcal R\to U]$, $L=[\mathcal R\to V]$ in degrees $0,1$.
Then $K,L$ are perfect **as bimodules**, and
$$
 K^2\simeq K,\qquad L^2\simeq L,\qquad LK\simeq M[-2].
$$
The identities follow from multiplication and the displayed exact
sequence by tensoring the two complexes. In this order the nontrivial
tensor $VU$ has no higher homology. In particular $M$ is perfect too.


For perfection, the quotient $E_A$ is perfect as a left $\mathcal R$-module
because $[b](-,Z')=\operatorname{Hom}_B(Y_{-},Q_{Z'})$ is represented by
$b(Q_{Z'})$. Dually $E_B$ is perfect on the right since
$[a](Z,-)=\operatorname{Hom}_A(P_Z,X_{-})$ is corepresented by $a(P_Z)$.
A left module $N$ is perfect whenever $bN$ is projective over
$b\mathcal R b$. In fact the evaluation
$\mathcal R b\otimes_{b\mathcal R b} bN\to N$ is an isomorphism at $b$,
so its kernel and cokernel are $E_A$-modules and thus perfect. Dually
one can test a right module at $a$.

The cokernel of $\mathcal R\to U$ has the formula
$$
 \operatorname{Hom}_A(P_Z,FY_{Z'})/
        \{Ff\,h_Z\mid f:Y_Z\to Y_{Z'}\}.
$$
Here $h_Z:P_Z\to FY_Z$ is the quotient. The formula follows by projecting
onto $FY_{Z'}$ and using the definition of morphisms of rows. This
bimodule factors through $E_B$ on the right. On the left its evaluation
on $b(E)$ is $\operatorname{Hom}_B(E,P_B Y_{Z'})$ by adjunction, hence
projective over the corner. It is therefore left perfect. Dually the
cokernel of $\mathcal R\to V$ is
$$
 \operatorname{Hom}_B(GX_Z,Q_{Z'})/
        \{j_{Z'}Gf\mid f:X_Z\to X_{Z'}\},
$$
where $j$ is the inclusion into the second row. It factors through $E_A$
on the left and its evaluation on $a(D)$ on the right is
$\operatorname{Hom}_A(Q_A X_Z,D)$, hence it is right perfect.
Finally for any left perfect bimodule factoring on the right through
$E_B$, tensor it over $E_B$ with a finite projective bimodule resolution
of $E_B$. Each term of the result is perfect over $\mathcal R^e$ since
$E_B$ is right perfect over $\mathcal R$ and the base is split. This
proves perfection of $K$, and the dual argument proves it for $L$.
