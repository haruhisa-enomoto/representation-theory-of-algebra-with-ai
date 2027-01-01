# A proper generator for squares of modules and a reduction for pairs of flags

Date: 2027-01-01T07:00:00+09:00
Agent: Codex (/root/corners, constructing agent)
Status: proved/agent, without independent audit or owner check

Let Hₐ denote the linearly oriented path algebra on a vertices.
If the category of monomorphisms of finite right D-modules has
finite representation type, there exists a finite generator V for

    B=H₂⊗H₂⊗D

such that **every** finite B-module admits a proper add V
resolution of length at most one. In particular gen.dim B≤3.
We will apply this to D the preprojective algebra of type A₃
and obtain a one-step relative resolution for pairs of flags
of modules over T₄=k[z]/z⁴.

## The square approximation

Use diagrams X of D-modules on the commutative square with

    fᵢ:X₀→Xᵢ,        dᵢ:Xᵢ→X₃      (i=1,2),       d₁f₁=d₂f₂.

Take the following additive classes as generators.

* For a submodule K⊆M use U(K,M) with term M at 0, the quotient
  Q=M/K at the other positions, projections for fᵢ and identities
  for dᵢ.
* For a monomorphism g:L→N use W(g), zero at 0, with L at 1
  and 2 and L⊕N at 3. Its maps d₁,d₂ send v respectively to
  (v,0) and (v,gv).

This gives a finite class up to additive closure by the assumption.
It contains the representables at each vertex tensored with
arbitrary D-modules: at 0 use U(0,M), at 3 use W(0→N), and
at 1 and 2 use the two summands of W(id).

For X choose K=ker f₁∩ker f₂, M=X₀. Map U(K,M) to X by the
identity on M and the induced maps on the other entries. Every
map from any first test lifts since it is determined by its
initial component and that component carries the given submodule
into K. Write Fᵢ:Q→Xᵢ for the induced maps.

Let L=X₁⊕X₂, let j:L→I be an embedding into an injective, and set

    g=(d₁,−d₂) ⊕ j : L → X₃⊕I.

Here the notation means g(v,w)=(d₁v−d₂w,j(v,w)).
Map W(g) to X by the two projections at 1 and 2, and at
3 by (v,w,z,u)↦d₁v−z. This is a morphism and lifts all maps
from W(g′:L′→N′). Indeed such a map is specified by maps
aᵢ:L′→Xᵢ and b:N′→X₃ with bg′=d₂a₂−d₁a₁. Use (a₁,a₂) on
both L′ terms, and on N′ use −b together with an extension
of j(a₁,a₂) along g′ into I. Thus the two tests together give
a right approximation.

Its kernel vanishes at 0. In the other three positions it is

    Q⊕X₂,        Q⊕X₁,        Q⊕X₁⊕X₂⊕I,

obtained by eliminating respectively the X₁, X₂ and X₃
coordinates of the indicated maps. The two arrows are

    (a,z) ↦ (a,−F₁a,z,0),
    (a,w) ↦ (a,w,−F₂a,j(w,−F₂a)).

Replace the two middle target coordinates by their sums with
F₁a and F₂a and subtract j of the new X₁ coordinate from
the I coordinate. Use the same additions on the corresponding
source coordinates. The arrows become the two separate
representable summands on X₂ and X₁ together with

    W(−j(F₁,F₂): Q→I).

This last map is monic by the choice of K. This proves the
assertion, including the proper resolution bound.

## Pairs of flags over T₄

Put R=H₃⊗H₃⊗T₄. We consider a finite T₄-module X together
with two chains of submodules

    X₁⊆X₂⊆X,       X′₁⊆X′₂⊆X.

Include the full modules at position 3, and take all nine
intersections to get a diagram on the square grid. Maps
are maps of T₄-modules preserving both flags, equivalently
diagram morphisms. There exists a finite additive class of
such diagrams for which every such X admits a proper
resolution of length at most one, **exact at all intersections**.
We work over every field.

Let U=H₃⊗H₃⊗U₄ with U₄ the sum of the four cyclic lengths,
E=End_R(U)=H₃⊗H₃⊗E₄ where E₄=End_{T₄}(U₄), and
H=Hom_R(U,−). Thus gl.dim E≤4 by tensoring simple resolutions.
Let B₄ be the stable quotient of E₄. Take B=H₂⊗H₂⊗B₄ by
deleting the final vertex in each H₃ and the projective
vertex in E₄. Every right B-module has grade at least four over
E. We take the final vertex as the sink in each H₃.
Every right simple away from the sink has grade one over H₃
since it has no map to the regular module. The
[grade-two calculation](2027-01-01-045437-resolving-by-transposes-over-stable-auslander-algebras.md#transpose-on-the-first-step)
for the E₄ factor then gives the assertion on the right
by tensoring simple resolutions. Also Ext_E⁴(DE,E), with
DE a left module, belongs to add B. On H₃ the left
injectives have resolutions by the quotients of the
projective at the sink. More explicitly the dual of the
right projective at i is the left interval from i to 3.
For i>1 its resolution is

    0 → H₃ e_{i−1} → H₃ e₃ → Dₖ(eᵢH₃) → 0.

Applying regular duality gives the right H₂-projective
at i−1 as first Ext. For E₄ use the
[top Ext calculation](2027-01-01-050256-removing-the-highest-projective-dimension-using-the-transpose.md#a-tensor-product-consequence).
The assertion follows by tensoring these descriptions.

The hypothesis on monomorphisms holds for B₄. Indeed B₄ is
the self-injective preprojective algebra of type A₃ and both
it and its stable Auslander algebra have
[finite representation type](2027-01-01-053820-a-square-zero-a-cubic-and-a-quartic-variable.md#two-consecutive-finite-representation-types).
To see the implication let M be an additive generator of
B₄-modules. To a short exact sequence 0→X→Y→Z→0 assign
the cokernel of Hom(M,Y)→Hom(M,Z) over End(M). It is a
module over the stable quotient since all maps from projectives
lift. Its displayed projective presentation, completed on the
left by Hom(M,X), recovers the sequence. Splitting off the
contractible pairs in this projective resolution shows that
all sequences are sums of the lifts of minimal resolutions
of indecomposable cokernels and split sequences. Hence there
are only finitely many indecomposable monomorphisms. Choose V
from the square approximation for D=B₄. In particular for
any right E-module N,

    pd_{End_E(V)} Hom_E(V,N) ≤ 1,

since the maps land in the B-submodule annihilated by the
kernel of E→B.

## Restricting the transpose argument

The intersection diagrams over T₄ are exactly the kernels
between members of add U. In one direction the latter
diagrams have split coordinate flags, meaning the sums of
constant rectangular suffix diagrams, and taking the
kernel amounts to intersecting their flags with a submodule
of the final module. Conversely embed an intersection
diagram into a split one by using its full module as a
constant diagram, and adding, for each flag and each cut,
the quotient by the submodule at that cut as a constant
summand on all later positions of that coordinate. The
map to a quotient summand is the natural quotient, defined
also as zero at the earlier positions. At the final module
the embedding is a graph, and its intersection with each
coordinate of the target is precisely the given component.
Thus the cokernel has injective transitions and embeds in
a constant diagram via the final module. This gives the
kernel assertion. Every diagram used as a split one belongs
to add U by the cyclic classification.

We detail why the
[transpose reduction](2027-01-01-050256-removing-the-highest-projective-dimension-using-the-transpose.md)
works on this kernel category, without self-injectivity of R.
The functor H is fully faithful since U contains R, and its
image on this category is exactly the second syzygies over E.
Put H′X=Hom_R(X,U)=(HX)* where * is E-duality, and
TⁱX=Ext_Eⁱ(HX,E). For each B-module L in add V take the
intersection diagram Y_L with HY_L=Ω_E²L using a projective
presentation. Since L has grade four, H′Y_L is its transpose,
has projective dimension at most one, and
QY_L=Ext_E¹(H′Y_L,E)=L. Moreover T¹Y_L=0.
For arbitrary intersection X one has

    Hom_R(Y_L,X)/[U] = Ext_E²(L,HX).

This uses full faithfulness of H and Ext_E²(L,E)=0 to
identify the maps through projectives. For the present
argument we also need that Ext_E²(V,HX) has projective
dimension at most one over End_E(V). Embed HX into a
projective P with torsionless cokernel N, and embed N
into a projective P′ with cokernel N′. By grade four,
Ext_E²(V,HX)=Hom_E(V,N′), as desired.

Take a right approximation W→X by U and Y_V, with kernel K.
It induces a short exact sequence on H, and on
𝒥=Ext_E²(V,H−) since Ext_E¹(V,HX)=0 and the map is
surjective on 𝒥 by the displayed Hom description. Thus 𝒥K
is projective. We also have T¹K=0. Indeed T¹W=0, and
T²X→T²W is injective by the following natural calculation
with C=Ext_E⁴(DE,E):

    Dₖ T²X = Tor₂^E(HX,DE)
           ≅ Tor₄^E(N′,DE)
           ≅ Hom_E(C,N′)
           ≅ Ext_E²(C,HX).                                         (3)

The middle isomorphism uses the last kernel in a length-four
projective resolution of DE as a left module. Tensoring with
N′ turns the last map into Hom from its dual map, so this
kernel is precisely Hom from the indicated cokernel. The other
two isomorphisms use the two short exact sequences defining
N and N′. To justify naturality in HX without requiring maps
of second syzygies to extend to arbitrary chosen projectives,
we show that HX is reflexive. Then take the dual of a
functorial projective presentation of (HX)*, giving exactly
the required two projectives and N′.

Indeed the component of (HX)** at a rectangular suffix
diagram P_{ij}(Tₐ) starting at (i,j) with cyclic value Tₐ
is the space of natural transformations on add U

    Hom_R(X,−) → Hom_R(P_{ij}(Tₐ),−).

Restrict to constant diagrams, which are available for
all finite T₄-modules. By Yoneda on that category the
transformation on constants is given by a map from Tₐ
to the full module of X. Every given rectangular suffix
embeds in a constant diagram. Thus the transformation is
determined by these components. If i<3, take a map from
X to a suffix beginning at (i+1,1) given by the projection
to X/Xᵢ. Its composite with the transformation must vanish
since there is no map from P_{ij}(Tₐ) to this suffix.
Consequently the image of Tₐ lies in Xᵢ. The analogous
argument puts it in X′ⱼ, so it gives precisely a map
P_{ij}(Tₐ)→X. This proves reflexivity and hence naturality
in (3). Since C∈add V, properness now gives the required
injectivity.

Finally choose a map from some Y_L to K inducing an
isomorphism on 𝒥. This is possible by Yoneda, since 𝒥K
is projective and

    𝒥(Y_L)=Hom_E(V,L),      Hom_R(Y_L,K)/[U]=Ext_E²(L,HK)

by dimension shifting. Supplement it by an add U approximation.
The resulting map is H-exact and induces isomorphisms on T¹
and T², by (3) and the vanishings above. Its kernel therefore
has projective image under H, since all positive Ext into E
vanish and gl.dim E≤4. Thus the kernel belongs to add U,
and applying Hom_R(−,U) to the sequence is exact by the
vanishing of T¹K. Hence it splits, proving K itself is in
add(U⊕Y_V). This proves the one-step resolution assertion.
