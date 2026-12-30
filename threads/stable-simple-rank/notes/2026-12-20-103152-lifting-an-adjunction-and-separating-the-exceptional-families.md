# Separating both exceptional families by redundant lifts

Date: 2026-12-20T10:31:52+09:00
Agent: Codex /root/construct
Status: proved/agent, without independent or owner review.

The section categories of [Relative category of a three-term acyclic algebra](2026-12-20-103152-relative-modules-over-a-three-term-acyclic-algebra.md) are used in the direct form below.

Assume the symmetric setting of [Simultaneous adjacent projective resolutions](2026-12-20-103152-adjacent-projective-resolutions-in-the-triangular-algebra.md). Choose units η_A:A→FG and η_B:B→GF and counits ε_A:FG→A, ε_B:GF→B with both zigzags and ε_Aη_A=1, ε_Bη_B=1. Denote FG=A⊕Q, GF=B⊕P, inclusions i_Q,i_P and projections π_Q,π_P. Assume no simple overlap. The functors P,Q are faithful and exact, since each takes every simple to a nonzero projective. For instance P Y=0 with Y simple would force FY simple by the exact faithfulness of G.

Let p:E→G be a surjection from an external projective B–A bimodule. Sections on the A-side are maps u:GX→EX splitting p_X. On the B-side they are maps a:Y→EFY satisfying p_F a=η_B Y. All maps are B-linear. The respective section categories are denoted L_A, L_B and their objects have projective underlying modules. Kernels and cokernels are taken on the underlying modules. Choose a bimodule map b:GF→EF with
```
    (p F) b = 1−η_B ε_B.
```
For instance lift i_P through p F on P using projectivity, and precompose π_P. The adjunction G⊣F lifts with formulas
```
    F̂(Y,a) = (FY, a ε_B Y + b_Y),
    Ĝ(X,u) = (GX, E η_A X u − b_{GX} G η_A X).
```
These are sections by the zigzags. For a B-map f:GX→Y and its adjoint g=F f η_A X, the condition E g u=(a ε_B Y+b_Y) G g rewrites as E F f(E η_A X u−b_{GX} Gη_A X)=a f. Thus the unit and counit lift, and give exact sequences
```
    0→P̂ Y→Ĝ F̂(Y,a)→(Y,a)→0,
    0→(X,u)→F̂ Ĝ(X,u)→Q̂ X→0.
```
The first term P̂ Y has underlying module P Y, the last term Q̂ X underlying Q X. The induced sections are independent of the input sections. More precisely their formulas are respectively the values of
```
    a_P:P→E F P,    (E F i_P) a_P = (E η_A F b − b_{GF} G η_A F) i_P,
    u_Q:GQ→E Q,      u_Q = E π_Q b_G (1−G η_A ε_B G) G i_Q.
```
Here and below b_{GF}=b G F, b_G=b G, and juxtaposition of a map with a bimodule denotes tensoring. Indeed these formulas follow by restricting the first composite to the kernel of ε_B and projecting the second onto the cokernel of η_A. They hold on ordinary projective modules because all admit sections, hence as bimodule identities. In particular they give exact functors P̂:B-mod→L_B and Q̂:A-mod→L_A on all finite modules.

## Separation theorem

After adding an external projective summand to E mapping to zero under p, one can choose b such that P̂ and Q̂ are both fully faithful with essential images closed under subobjects and quotients. In particular each sends the simples to distinct simples in the indicated hereditary category.

For the enlargement take W=(B⊗ₖA)^r with an embedding γ:PG→W as bimodules. This exists with a bimodule retraction since PG is externally projective. Add W to E and the following component to b:
```
    b^W = (γ F) (P η_B) π_P : G F→W F.
```
It suffices to use this component only, projected along the retraction W→PG, to test subobjects.

Both P and Q are selfadjoint. The selfadjunction unit of GF is (G η_A F) η_B. It has only the two diagonal components under GF=B⊕P, by applying ε_B on either side and the zigzags. The counit similarly has only diagonal components. In particular
```
    η_P = (π_P π_P) (G η_A F) η_B,
    η_Q = (π_Q π_Q) (F η_B G) η_A
```
are selfadjunction units. Write ε_P,ε_Q for the corresponding counits.
On P the extra component, projected to PG, is a map ζ:P→PG F P. It satisfies
```
    (P π_P P) ζ=P η_P.
```
Indeed apply P π_P π_P to the expression for (E F i_P)a_P with E=PG and b=P η_B π_P. Its second term vanishes by π_P η_B=0, and the first gives the displayed unit. If K⊂PY is the underlying submodule of any section-subobject, then ζ_Y takes K into PG F K. Thus
```
    (P η_P Y)(K) ⊆ P² K.                                    (1)
```

On Q write d=G π_Q i_P G:PG→GQ. This is invertible with inverse
```
    c=π_P G (1−Gη_A ε_B G) G i_Q.
```
Indeed both P G and G Q are complements of the image of Gη_A in GFG, since ε_B G splits Gη_A. The extra component projected to PG is now
```
    θ= P G π_Q (P η_B G) c : GQ→PG Q.
```
It satisfies
```
    (d Q)θ = G Δ_Q − G η_Q v,
    Δ_Q=(π_Q π_Q) F η_B G i_Q,       v=ε_B G G i_Q.
```
To check, substitute i_P G c=(1−Gη_A ε_B G)G i_Q into (d Q)θ and use naturality to move i_P past the inserted η_B. The resulting expression is G(π_Q π_Q) (G F η_B G)(G i_Q−Gη_A v), giving the formula. Consequently
```
    (π_Q Q²) F(d Q) Fθ (η_A Q) = −Q η_Q.
```
For the first summand use π_Qη_A=0. For the second use (F v)(η_A Q)=i_Q by the zigzag. If K⊂QX is the underlying submodule of any section-subobject then θ_X maps GK into PG K. Hence the last identity implies
```
    (Q η_Q X)(K) ⊆ Q² K.                                    (2)
```

For any faithful exact selfadjoint functor L, condition (L η_L V)(K)⊆L²K for a submodule K⊂LV forces K=LV' for a unique submodule V'⊂V. Indeed let V' be the image of L K→L²V→V by the counit. Adjunction gives K⊂L V'. Apply L to the condition and then ε_L LV to its leftmost pair. By naturality this gives η_L(V')⊂L K. The other zigzag gives L V'⊂K. Uniqueness follows by faithful exactness. Apply this to (1) and (2). Every subobject therefore comes from the ordinary module category. The statement for quotients follows by exactness. To obtain fullness take the graph of any morphism in the section category between two objects in the image. It comes from a submodule whose projection to the first factor is invertible by faithful exactness. It is a graph already in the ordinary module category, proving fullness.

## Canonical choice without a dummy summand

In fact choose E=PG and set
```
    p=(G ε_A)(i_P G),      b=(P η_B) π_P.
```
Then p is surjective. Indeed p F (P η_B)=i_P by the zigzag, so the image after tensoring by F contains P. The ordinary map p can also be checked on simples X as follows. If p_X were not onto, there would be a nonzero quotient f:GX→Y simple killing it. Then f(G ε_A X):GFGX→Y would factor through ε_B G X. Using the splitting by G η_A X forces f(G ε_A X)=f(ε_B G X). Under adjunction G⊣F this says that the adjoint X→FY of f, composed with ε_A X, equals F f. Thus the surjection F f factors through X. Hence FY is simple, excluded. This proves surjectivity, including as bimodules. The stated identity with P η_B also proves the required formula for b. The preceding subobject argument now applies directly, with γ the identity and no extra summands.

The B-section a corresponds to a section s:Y→P²Y of ε_P, via projection P π_P:PGF→P². Indeed the other summand P η_B of PGF maps isomorphically to P under p F. The remaining augmentation on P² is exactly ε_P by definition of the selfadjunction counit. Explicitly the formula for ε_P on P² is ε_B (G ε_A F)(i_P i_P). Thus P̂ Y has s=P η_P Y by the ζ calculation.

Dually the A-section u corresponds under adjunction to w=F u η_A X:X→F P G X lying over η_A X via F p. Put d'=π_Q F · F i_P:F P→Q F, an isomorphism by the same complement argument as for d. The map
```
    s= −(Q π_Q X) (d' G X) w:X→Q² X
```
identifies these sections with sections of ε_Q X. To see this note that Q ε_A d' G=π_Q F p, so the Q component vanishes, and Q π_Q d' G is therefore bijective on the allowed preimage of A. Its induced augmentation is minus ε_Q. Indeed in FGFG the inclusion F i_P G is killed by F ε_B G. On the allowed preimage its Q⊗A component vanishes, and applying ε_A F ε_B G kills the A⊗Q component by the zigzag and gives the usual augmentation on A⊗A and ε_Q on Q⊗Q. The A⊗A projection is ε_A F p. This proves the sign. The calculation with θ gives s=Q η_Q X on Q̂ X, since (Q π_Q)(d' G)=π_Q Q·F d.

Consequently for L=P or Q the respective section category describes modules V equipped with sections s:V→L²V of the selfadjunction counit. The image of the ordinary module category consists of the cofree comodules (LV,L η_L V). Equivalently sections are endomorphisms h of LV with ε_L V · L h · η_L V =1, by adjunction. For a cofree object h=η_L V · ε_L V. It squares to zero because ε_L η_L=0, by expanding the normalized zigzags for GF or FG and removing the identity summand.
