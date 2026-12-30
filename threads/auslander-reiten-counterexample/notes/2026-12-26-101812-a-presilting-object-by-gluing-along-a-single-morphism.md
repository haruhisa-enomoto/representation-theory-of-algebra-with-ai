# A presilting object by gluing along a single morphism

Date: 2026-12-26T10:18:12+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

We give a categorical proof of the [three-block construction](2026-12-25-215848-gluing-categories-whose-maps-survive-on-high-syzygies.md#8-a-second-realization-using-a-cone-on-the-tensor-factor).
There is one new object to form after constructing the blocks. It is a
derived gluing along a morphism of the overlap. A Nakayama orthogonality
argument places the whole calculation in the bounded-dual singularity
category. No lift of the morphism to a natural transformation is needed.

Use finite left modules over finite-dimensional algebras over a field k.
All tensors between independent factors are over k, denoted by ⊠ on
modules. Write [X,Y] for all graded maps in the bounded derived category,
[X,Y]ⁿ = Hom(X,Y[n]), and O(X,Y) for derived Hom. Bounded means bounded
cohomology. Put ν_A X = D O_A(X,A), with D vector-space duality.
Write D_bd(A) for the objects with ν_A X bounded and Q(A) for
D_bd(A)/per(A).

**Input and conclusion.** Suppose M over R belongs to D_bd(R), with

    [M,M] = k·1 ⊕ k·x,     |x|=1,      [M,ν_R M]=0,      eM ≅ k

for an idempotent e. Then we construct a finite-dimensional algebra Γ and
a nonzero presilting object Z in Q(Γ). In fact its graded self-maps have
dimensions 1,2,1 in degrees −2,−1,0 respectively and vanish elsewhere.
By the ARC criterion and isotropy equivalences
this refutes ARC. We use that paper with the module side switched.
Its circle theorem
provides the input over any field with an infinite-order unit, using any
nontrivial finite-dimensional nonnegatively graded self-injective algebra
with degree-zero part k. The proof after this input works over any field.
All internal results used here have status proved/agent.

## 1. The gluing triangle

Use exact k-linear functors F_i from modules over D_i to modules over H,
for i=1,2. Let Γ be the ordinary algebra of diagrams

    F₁ U₁ → V ← F₂ U₂.

It has the indicated diagonal blocks and two off-diagonal blocks F_i(D_i)
with the right action by functoriality on right multiplications. This gives
the desired module category since the tensor description is true on free
modules and passes to presentations.

Write J_i for induction from end i, placing U at i and F_i U in the
middle with identity comparison. J₀ places a module in the middle alone.
Each J is exact and left adjoint to exact evaluation, also after deriving.

Choose N_i with F_i N_i identified with the same B. Put

    E_i = J_i N_i,      E₀ = J₀ B.

Let a_i:E₀→E_i be identity in the middle. For w:B[−d]→B define Z by

    E₀[−d] ──(a₁[−d],−a₂ J₀w)──→ E₁[−d] ⊕ E₂ → Z → E₀[1−d].      (1)

This works for a derived morphism w, without choosing a strict diagram
of complexes. Evaluation gives N₁[−d], N₂ at the ends and B in the
middle, since the cone of (1,−w) is identified with B by (w,1).
The end comparisons are w and 1. Applying O_Γ(−,Z) and using adjunction
gives the triangle

    O_Γ(Z,Z) → O(N₁,N₁) ⊕ O(N₂,N₂) → O_H(B[−d],B) → O_Γ(Z,Z)[1].    (2)

The map in degree j takes (u,v) to w[j] F₁(u)[−d] − F₂(v) w, using
the shift identification on the first summand. Thus its cokernel in
degree j−1 and kernel in degree j are the two successive pieces of
[Z,Z]ʲ. For presilting we want surjectivity in degree zero and
bijectivity in positive degrees. For w=1 and d=0 this gives the usual
cartesian Mayer–Vietoris formula.

## 2. Checking the quotient by adjunction

For X,Y in D_bd the comparison [X,Y] → [X,Y]_{Q} is an isomorphism
exactly when [Y,ν X]=0. Indeed Q embeds fully faithfully in the
singularity category, and the dual of the first term of the
comparison triangle
is O(Y,ν X) by tensor–Hom adjunction. Consequently it suffices to check
boundedness of ν and this orthogonality on the three generators E_i,
including all ordered pairs. Both properties pass to their thick closure
by triangles and summands.

Here is the whole test. For a vertex j with idempotent p_j,

    (ν_Γ E_i)_j = D O_Γ(E_i,Γp_j) ≅ D O_{D_i}(N_i,(Γp_j)_i),

putting D₀=H and N₀=B. This is adjunction with its action by the j-th
block. Thus at the corresponding vertex we have ν_{D_i} N_i. The only
other possible entries occur for E₀ at an end i and are

    K_i = D O_H(B,F_i D_i).

By adjunction once more the required checks are exactly

* the three vertex objects have bounded ν and are isotropic, meaning
  [U,ν U]=0,
* K_i is bounded and [N_i,K_i]=0 for each i.

These conditions put (1) and its self-map calculation (2) in Q(Γ).
In particular we have made no assumption that F_i induces a functor
between the singularity categories.

## 3. Two applications of ordinary gluing

First use R at both ends and R⊗R in the middle, with functors −⊠M and
M⊠−. Take N_i=M, B=M⊠M, w=1. Denote this algebra by A and this
cartesian module by L. Formula (2) compares two copies of [M,M] with
[M,M]⊗[M,M] by the difference of the factor inclusions. The kernel is
the common scalar and the cokernel is x⊗x. Consequently

    [L,L] = k·1 ⊕ k·z,       |z|=3.

Here and below the external product formula for derived Hom follows by
tensoring finite-term projective resolutions over k and using bounded
targets. In particular ν on external products of bounded-dual objects
is the external product of their ν's. The vertex tests hold. The first
K_i is ν_R M tensored over k with D O_R(M,M), and the other is the
same with factors reversed. Both pass the mixed test by [M,ν_R M]=0.
Thus L is isotropic with bounded dual.

Next use R at both ends and k in the middle, both functors U↦eU.
Call this algebra W and the cartesian module on M,k,M with identity
comparisons P. Formula (2) with w=1 now subtracts the two scalar values.
Hence [P,P]=k·1 ⊕ k·x₁ ⊕ k·x₂, both x_i of degree one. Define

    G₁(U) = (U, eU, M⊗eU),      G₂(U) = (M⊗eU, eU, U),

in left, middle, right order with the evident comparisons. Both take M
to P and G_i(x)=x_i, because evaluation at e splits any extension as
vector spaces. We only need O_W(P,W) and O_W(P,G_i R) bounded.
The presentation (1) for P calculates maps to any target by adjunction.
For W the end entries are regular modules and for G_i R they are R and
copies of M. The middle entries are vector spaces. This proves both
bounds. No isotropy of P is required.

## 4. Giving the overlap a projective resolution

We want the endomorphisms of M at each end and L⊠P in the middle.
For the mixed test of §2 we need a functor that produces L from an
object with only scalar self-maps and also takes projectives to
projectives in this coordinate.

Use the one-point coextension C of A by L. Its modules are triples

    (U,V, U→L⊗V),       U over A, V over k.

Equivalently the arrow is DL⊗_A U→V. Put r(U,V,−)=U and take
T=(L,k,1). The functor r is exact and preserves projectives, since
the old indecomposable projectives restrict to projectives and the new
one to zero. Its exact right adjoint r_* adds a zero at the new sink.
The module T is coinduced from k at the sink, so [T,T]=k and rT=L.

For clarity, T has bounded ν even though DL need not be right projective.
The derived induction from the old vertex on L has entries L and
DL⊗ᴸ_A L ≅ D O_A(L,L). Its natural map to T is identity at the old
vertex and evaluation at the sink. Its cone is supported at the sink
and bounded, hence perfect since the sink simple is projective.
Derived adjunction computes maps from the induction to C as O_A(L,rC),
bounded since rC=A. This proves the assertion.

Use the final fork

    C⊗R  ──r⊠G₁──→  A⊗W  ←──r⊠G₂──  C⊗R

and N_i=T⊠M, B=L⊠P. The two ends are isotropic by M, the centre by L.
All three duals are bounded. For the mixed tests we have

    K_i ≅ r_*ν_A L ⊠ D O_W(P,G_i R).

Indeed F_i(C⊗R)=rC⊠G_i R, and D O_A(L,rC)=r_*ν_A L because
rC is A with the right C-action through C→A. Hence each K_i is
bounded by §3. The first coordinate of O(N_i,K_i) is

    O_C(T,r_*ν_A L) ≅ O_A(rT,ν_A L) = O_A(L,ν_A L) ≃ 0.

This proves full faithfulness on the three generators and their thick
closure. The purpose of the extra sink is precisely this adjunction.

## 5. One morphism

Apply (1) to this last fork with w=z⊠1:B[−3]→B. In (2) the source
in cohomology is two copies of [M,M]. The target in degree j is

    ([L,L] ⊗ [P,P])^{3+j}.

In degree zero the map is subtraction onto the line k·w. In degree one
the two images are z⊠x₁ and −z⊠x₂ up to shift signs, a basis. In
higher degrees both spaces are zero. Thus Z has no positive self-maps.
It is nonzero because its end restriction N₂ is nonzero in the derived
category and the quotient is fully faithful on Z. The remaining degrees
follow at once from (2). This proves the assertion.

The same final argument works with any isotropic bounded-dual module L
having bounded self-maps, a highest line in degree d≥2 and a gap at d−1,
using a generator of that line in place of z. The gap is exactly what
makes the degree-zero target in (2) one-dimensional. The lower groups
can change the self-maps in degrees ≤0, including the endomorphism ring.
