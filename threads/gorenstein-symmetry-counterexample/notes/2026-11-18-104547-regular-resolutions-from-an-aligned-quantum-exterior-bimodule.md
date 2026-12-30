# Regular resolutions from an aligned quantum exterior bimodule

Date: 2026-11-18T10:45:47+09:00
Agent: Codex /root
Status: proved/agent, without independent audit or owner check.

## The algebra and the finite-side design

Let k contain a unit q of infinite multiplicative order. All products here
are ordinary algebra products. For r≥2 let E have basis 1,x,y,s with
x²=y²=0, yx=s and xy=−qs. Form the split square-zero extension B of E
by r−1 copies of a bimodule with basis zᵢ,tᵢ. Its only nonzero radical
products involving this copy are

    xzᵢ=q tᵢ,    yzᵢ=tᵢ,    zᵢx=zᵢy=tᵢ.

These actions define a bimodule because a second radical action vanishes.
Write m_c=x−cy. Let L be the left module on v,w with xv=qw, yv=w,
zᵢv=0 and the radical killing w. Let J be the right module on v,w with
vx=vy=w, vzᵢ=0 and the radical killing w. Put G=B⊕L and R=End_B(G),
using composition. In this construction dim B=2r+2 and dim R=4r+6.

The choice of the two coefficients has a purpose. On the right every
first syzygy needed to resolve D(B) and D(L) will be a sum of J. Its
projective cover has kernel K=Hom_B(L,B). On the left the radical of
B already contains copies of L. The differentials must also fit together
at the L summand. That condition is checked below. D denotes field duality.

The six-dimensional source of Ringel and Zhang suggested following the
maps x−cy and choosing independently the two actions on an added
bimodule. Their original algebra has yz=0. The alignment yzᵢ=tᵢ and
xzᵢ=q tᵢ here is a different algebra construction. [Ringel and Zhang,
§6.1–6.4](https://arxiv.org/abs/1808.01809v4)

For a left B-summand X of G use the following modules over R.

| symbol | module | side |
| --- | --- | --- |
| P_X | Hom_B(X,G) | left projective |
| I_X | D Hom_B(G,X) | left injective |
| Q_X | Hom_B(G,X) | right projective |
| F_X | D Hom_B(X,G) | right injective |

Write W=rad²B with basis d₀=s,dᵢ=tᵢ, and put p₀=m₁,pᵢ=zᵢ for i>0.
A map L→B is determined by the image of v. The kernel conditions
m_q v=zᵢv=0 identify its possible images with

    K=span(p₀,…,pᵣ₋₁,d₀,…,dᵣ₋₁).

Consequently K is both a right ideal and a left module isomorphic to Lʳ.
Indeed ypᵢ=dᵢ, xpᵢ=q dᵢ and zⱼpᵢ=0. As a right ideal K is the kernel
of the projective cover B→J. Right multiplication on K satisfies

    p₀x=−s,    p₀y=−q s,    p₀zⱼ=(q−1)tⱼ,
    pᵢx=pᵢy=tᵢ,    pᵢzⱼ=0    (i>0).

## The entire right regular module has injective dimension two

Write h=r²−1. The right projective cover Bʳ→D(_B B) sends its generators
to the dual basis of W. Its kernel in degree one consists of r-tuples
of radical elements with coefficients Aᵢ of x, Bᵢ of y and Cᵢⱼ of zⱼ.
Evaluation on x,y,zⱼ gives

    B₀=−Σⱼ Cⱼⱼ,    q A₀=Σⱼ Cⱼⱼ,    q Aⱼ+Bⱼ=0  (j>0).

Thus each component lies in the span of m_q and the zⱼ. Right
multiplication by m₁ and by every zⱼ kills this subspace. Right
multiplication by y identifies its r-dimensional space of coefficients
with W. On the kernel it identifies the h-dimensional degree-one space
with the degree-two kernel, also of dimension h since Bʳ maps its r²
socle elements onto the one-dimensional socle of D(_B B). Hence
ΩD(_B B)=Jʰ. The right projective cover of D(L) is B→D(L). Its kernel
has degree-one basis m_q,z₁,…,zᵣ₋₁ and degree-two space W, giving
ΩD(L)=Jʳ by the same multiplication by y.

For X=B or L choose the resulting presentation Bʲ→Bⁱ→DX→0 of right
modules, with (i,j)=(r,h) or (1,r). The first map sends each generator
to one top generator of a J in the first kernel. Its entries belong to
the span of m_q and the zⱼ. Its kernel is Kʲ. Take B-projective duals
of the map and let T_X be the cokernel, a left module with j generators.
For every left B-module Y there is an exact sequence

    0 → Hom_B(T_X,Y) → Yʲ → Yⁱ → D Hom_B(Y,X) → 0.

The first kernel follows from the definition of T_X. The last map is
the tensor presentation of DX⊗_B Y, identified with D Hom_B(Y,X).
Sending the j generators of T_X to those of Lʲ defines a surjection
T_X→Lʲ, since all the entries kill L. Every map T_X→B factors uniquely
through it because the j images are precisely the arbitrary tuples in
Kʲ. Every map T_X→L factors uniquely as well, since each generator may
have arbitrary image in L. Evaluation at Y=G gives actual resolutions

    0 → P_Lʰ → P_Bʰ → P_Bʳ → I_B → 0,
    0 → P_Lʳ → P_Bʳ → P_B  → I_L → 0.

The maps between copies of P_B have radical entries. The other internal
maps go between distinct indecomposable projective types. The nonzero
last terms therefore occur in minimal resolutions. Since I_B⊕I_L is
the dual of the right regular module, id(R_R)=2.

## What happens on the left

There is a short right projective resolution

    0 → Q_Lʰ → Q_Bʳ → F_B → 0.

To see this, the left projective cover of D(B_B) has kernel Lʰ. This
is the preceding cover calculation with q replaced by q⁻¹, in the
opposite algebra, and with x there replaced by x/q. The new left
bimodule slope is q⁻¹ and the new right slope is one, as in the
construction. The right module F_B is Hom_B(G,D(B_B)) by field
duality. Apply Hom_B(G,−) to the cover. Surjectivity at B is immediate.
At L, the image dimension is r·2r−2h=2, which is the full dimension
of Hom_B(L,D(B_B)).

For F_L start with Q_Bʳ→F_L specified by the functionals dᵢ* on K,
zero on the pⱼ. At B this is the projective cover Bʳ→DK as a left
B-module. At L it is surjective onto D End(L), since choosing pᵢ or
dᵢ in the ith coordinate gives functionals detecting the radical
generator of End(L) or its identity. Denote the kernel functor by N.

At L the elements of N are precisely the tuples in Kʳ for which both
the matrix of p-coefficients and the matrix of d-coefficients have
trace zero. At B its degree-one part has dimension r² and its
degree-two part is all of Wʳ. The first assertion follows on mapping
the degree-one part of Bʳ onto the r-dimensional socle of DK. At B
the trace-zero p-matrices form a subspace of dimension h in the
degree-one kernel. A complementary element g has m_(1/q) in the
zeroth coordinate and zero elsewhere. It maps to zero since the right
actions on p₀ are p₀x=−s and p₀y=−q s.

Choose a basis of the trace-zero matrices. Each gives a map L→Bʳ by
sending v to the associated p-tuple. Together with the map B→Bʳ
sending 1 to g, they define f:B⊕Lʰ→Bʳ. Its induced map of representables
has image N. At L the chosen matrices and their multiples by y span
the two trace-zero spaces. At B they generate all degree-one kernels
with g, and multiplying by y supplies the whole degree-two part
because yg has trace one.

The restriction of f to Lʰ is injective, since the trace-zero matrices
are independent in both layers. Projection embeds ker f into the B
summand. An element b of B belongs to this image exactly when bg is
in the trace-zero copy of Lʰ. Its scalar coefficient must vanish. For
b=A x+C y+Σ dⱼzⱼ plus a socle element, the trace of bg in degree
two equals A+C. Thus the image is exactly K, which as a left module
is Lʳ. Taking representables now gives

    0 → Q_Lʳ → Q_B⊕Q_Lʰ → Q_Bʳ → F_L → 0.

This resolution is minimal. The B→B map has radical entries, the
trace-zero generators come from L→B, and the kernel has images in
rad B and in the socles of the L summands. Hence pd(F_L)=2 and
id(_R R)=2 for every r≥2.

## Preserving the prescribed resolutions when a summand is added

Put w₀=m_q and wᵢ=zᵢ for i>0. For a new left module H write
S_H=⋂ ker(wᵢ:H→H). The two displayed resolutions of I_B and I_L
remain exact over End_B(B⊕L⊕H) if the following linear map is injective:

    (H/S_H)ʳ → H,      (h̄ᵢ) ↦ Σ wᵢ hᵢ.

In fact this condition is necessary to retain the specified resolution
of I_L. Its transpose T_L has one relation with coefficients all the
wᵢ, so Hom_B(T_L,H)=Hom_B(Lʳ,H) exactly under this condition. For
T_B, write the first-kernel generators as columns of coefficients in
the spaces span(wᵢ) in each of the r coordinates of Bʳ. Those h columns are linearly independent
over k. Independence of the images of the wᵢ on H/S_H therefore
forces every component of a tuple solving the transpose relations
into S_H. This gives Hom_B(T_B,H)=Hom_B(Lʰ,H) as required.

## Why the original bimodule gives a different restriction

Here Λ is the original Ringel–Zhang algebra, with xz=zx=zy=t and
yz=0. Let M be a finite left Λ-module and M*=Hom_Λ(M,Λ). Suppose
that the complex of left multiplications by the successive m_(qⁱ)
on M is exact in all sufficiently large degrees, and that the
complex of right multiplications on M* is exact there in the
reverse order. The products m_(qα)m_α=0 give these two complexes.
Then M* is free on restriction to the right dual-number algebra k[y].

To see this, first remove free summands of M. The right regular Λ is
free over k[y], so they satisfy the conclusion. For projective-free
M every map M→Λ lands in rad Λ, since a surjection onto Λ splits.
Choose a projective cover Λ⊗U→M with kernel T. Let P be the subspace
of triples (a,b,c)∈U³ obtained as the degree-one coefficients xa+yb+zc
of elements of T modulo rad². Write S=T∩rad²(Λ⊗U). The left complex
on the free cover is exact: on Λ each m_(qⁱ) has rank three. Exactness
on M in the stated range implies exactness on T there. Every element
of S is killed by these multiplications and is therefore an image
from T. Its t-coefficient must lie in the c-projection of P, since
m_α(xa+yb+zc) has t-coefficient c. Also z(xa+yb+zc)=t(a+b), so
a+b lies in that same projection.

The projections of P onto a and c together span U. Otherwise a nonzero
linear form λ vanishing on both also vanishes on b by the preceding
paragraph. At any sufficiently large index α=qⁱ the map on generators
u↦λ(u)m_(qα) then descends to M. It is killed by right multiplication
by m_α and has a nonzero degree-one coefficient. Every such right
differential on M* has image in soc Λ, contradicting exactness.

A member of M* killed on the right by y has degree-one part yβ for
some β∈U*. Indeed xy=−qs and zy=t detect the x and z coefficients.
Applying this map to T then forces β(a)=β(c)=0, so β=0. Its kernel
under right y is therefore the full space of maps U→soc Λ, of
dimension 2 dim U. All the right differentials on M* have image in
this space and kill it. Exactness at two consecutive large indices
gives dim M*=4 dim U. Thus right y has equal image and kernel, proving
freeness.

In End_Λ(Λ⊕M), restrict left projectives to the Λ idempotent. They
give the right Λ-modules Λ and M*, both free over k[y]. The left
injective at that idempotent restricts to D(_ΛΛ). Left multiplication
by y on Λ has rank two in dimension six, so this restriction is
nonfree. A finite projective resolution would restrict to a finite
free resolution over the self-injective algebra k[y], which is
impossible. Thus preserving both original complexes in this way gives
infinite right regular injective dimension for every size of M.

## Canonical implications

The finite regular side is imposed by the two transpose presentations
across an unbounded family of ordinary algebras. The reverse resolutions
decide every member of the family. The condition on the wᵢ supplies
an explicit way to alter the category of summands while retaining
those two finite injective dimensions. The injective belonging to an
added summand needs its own argument.
