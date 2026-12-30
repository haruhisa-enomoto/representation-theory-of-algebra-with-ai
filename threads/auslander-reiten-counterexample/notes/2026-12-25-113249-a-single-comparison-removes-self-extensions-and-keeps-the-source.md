# A single comparison removes self-extensions and the source survives ordinary realization

Date: 2026-12-25T11:32:49+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

We shorten the construction from a one-sided sequence to an injective
simple violating Auslander–Reiten. Three calculations suffice once the
finite adjunction and a way to read a line are available. The first
uses a single short exact sequence, the second one pullback and one
span, and the third keeps the very same source throughout the passage
to an ordinary algebra.

Use left modules over a field k, cochain grading, derived operations
and D for k-duality. Proper means finite total k-cohomology and
connective means no positive cohomology. Write [X,Y] for the whole
graded Hom in the derived category. Infinite grade means [X,R]=0
over the algebra R in use. All constructions can be reflected for
right modules.

## 1. The regular dual by dimension shifting

Let B be a proper connective dg algebra. Let F be tensor with a
connective proper bimodule N and let G be its left adjoint. Suppose

    G X = 0,          G F Y → Y is invertible for Y = Fⁱ X, i ≥ 0.       (1)

Use X proper and assume the iterates are bounded above by a common
constant, automatic by connectivity. Put Q=B⋉N with square-zero N
and write I for inflation. Then IX has infinite grade over Q.

Indeed the ideal sequence gives, for every Y, the triangle

    I F Y → Q ⊗_B Y → I Y → .

For an orbit term Y write c_Y for the map

    RHom_Q(IY,Q) → RHom_B(Y,N)

obtained as follows. Restrict to B, then project Q to N. On each
orbit term c_Y is an isomorphism in every degree. To see it, apply
RHom_Q(−,Q) to the triangle. The middle term is

    RHom_B(Y,B) ⊕ RHom_B(Y,N).

Its map to RHom_Q(IFY,Q), followed by c_{FY}, is (F,0) since the
ideal squares to zero. On the first summand F is an isomorphism
to RHom_B(FY,N) by (1) and N=FB. It follows immediately that c_{FY} is surjective in all degrees.
Also c_X has zero target by GX=0.

Induct on the degree j, simultaneously at all orbit terms, to
show injectivity of c_Y. Start in sufficiently negative degrees,
where all sources vanish by the uniform upper bound on Y and the
lower bound on Q. If c_{FY} is injective in degree j−1, the map
from the middle term to RHom_Q(IFY,Q) is onto in degree j−1 by
the preceding computation. Thus in degree j the group [IY,Q]ʲ
injects into the middle term. Its image has first component zero
since (F,0) kills it and F is invertible there. The second
component is precisely c_Y. This proves the induction and the
claim. This is a dimension-shifting
version of the [two triangles](2026-12-08-201352-two-triangles-from-a-successor-to-an-ordinary-auslander-reiten-witness.md)
and the [bar cancellation](../../representation-at-infinity/notes/2026-12-24-103701-losing-the-first-representation-produces-ordinary-counterexamples.md#4-the-regular-dual).

## 2. One comparison for all self-maps

Suppose R is proper connective, M a proper left module of infinite
grade and L a proper right module such that

    L ⊗_R M ≃ k.                                                        (2)

We give the shorter replacement for [the two spans](2026-12-24-102903-a-derived-tensor-product-of-dimension-one-removes-all-self-extensions.md).
Put VY=L⊗_R Y, I=DL. There is a natural map

    u_Y : Y → I ⊗ₖ VY

adjoint to the identity of VY. Put j=u_M with the given identification
VM=k. Thus [M,I]=k j. Write E=[M,M] with augmentation ε induced by V.
Use the homotopy pullback in R-modules

    P(Y) = Y ×_{I ⊗ VY} (M ⊗ VY)                                      (3)

along u_Y and j⊗1. It is a tensor functor, by forming this fibre of
bimodules at R. Both arrows at M are j. As a result

    [M,P(M)] = E ×ₖ E.

Indeed the difference of the maps out of the two copies of E to k
is onto. Let d:M→P(M) be the diagonal lift. For a,b in E we have

    d a = (a,a),                 P(b) d = (b,ε(b)1).

Consequently the difference from E⊕E onto [M,P(M)] is surjective
with kernel the common scalars. This works in all degrees, regardless
of the size of E.

Here is how to use this calculation without introducing maps to the
regular module. Let J be the algebra of diagrams U→Y with U an
R-module, the second vertex scalar, and structure map
(DI)[c]⊗_R U→Y, for c large enough for connectivity. Equivalently
use a lower triangular matrix with diagonal R,k and lower entry
(DI)[c]. Let ρ be restriction to R and K=D(e_* J)[c] for the new
vertex *. Then

    ρJ=R,                  ρK≃I,                  [K,K]=k.

The last formula is duality of evaluation at *. Consider three blocks

    A₁=R,           A₂=R⊗ₖ J,            A₀=R⊗ₖ R,

with two functors pointing to A₀ and the following chosen modules,

    F₁(Y)=Y ⊠ M,             Z₁=M,
    F₂=P ⊠ ρ,                Z₂=M ⊠ K.

The symbol ⊠ denotes external tensor product. Thus F₁Z₁=M⊠M and
F₂Z₂=P(M)⊠I. Use f=d⊠j from the former to the latter. Both end
rings [Z_i,Z_i] are E. The comparison by f into [F₁Z₁,F₂Z₂] is
exactly the preceding difference, tensored with j. Also

    [Z_i,A_i]=0,      [F₁Z₁,A₀]=[F₁Z₁,F₁A₁]=[F₁Z₁,F₂A₂]=0.

Indeed the three targets on the right are R⊠R, R⊠M and P(R)⊠R.
Use the copy of R in each. The [external Hom formula](2026-12-24-102903-a-derived-tensor-product-of-dimension-one-removes-all-self-extensions.md#1-two-observations-about-proper-modules)
applies to these proper modules. Briefly, finite free-cell
approximations with residual top degree tending to −∞ compute maps
in each fixed degree to a bounded target. The same is true after
external product by adding upper bounds. Thus one reduces to finite
cells.

Use the lower triangular algebra Γ with these diagonal blocks and
entries (F_i A_i)[h] from i to 0, with h large for connectivity.
Take C with modules Z₁, Z₂, (F₂Z₂)[h] and arrows f[h], id.
It is proper. Writing I_i for induction, it is the cone in

    I₀((F₁Z₁)[h]) → I₁ Z₁ ⊕ I₂ Z₂ → C → .

This follows by restriction to the three vertices. The first map
uses the tautological inclusion and minus f[h]. Mapping to Γ gives
zero by the displayed vanishings. Mapping to C gives the difference
calculation. Thus

    [C,Γ]=0,                         [C,C]=k.

This uses only a single span. In particular if H⁰R is split with n
simple labels, take both c and h large enough to make all added
entries strictly negative. H⁰Γ has 2n²+2n labels, from the three
blocks. The older two spans use 4n²+3n at this stage.

## 3. Keep the source

Put Δ equal to the lower triangular dg algebra with diagonal k, Γ
and lower entry C[r] for r large. Its source s has e_s Δ=k e_s.
The simple S on s has infinite grade. Indeed the triangle from
the induced C[r] into Δe_s with cone S gives zero maps to all old
projectives, and mapping to Δe_s tests the isomorphism k→RHom(C,C).

We use [ordinary realization on the left](2026-12-24-125944-keeping-the-whole-category-of-infinite-grade-in-an-ordinary-realization.md#1-ordinary-realization)
and record an additional observation. If a source has e_s Δ≃k as a
complex, the new algebra after one step still has a source with
that property and S goes to its one-dimensional simple. Indeed
write Q=Δ and adopt the notation of that proof. To remove the
lowest degree −d<0, form T with lower entry DQ and diagonal Q,k.
For right projectives u=eT, v=fT at these blocks, put w=v[d−1].
The generator is W⊕w, with

    w^m → W → u → w^m[1]

using a basis of Hom(u,w[1]). The summand u_s=e_s T has no maps
to w[1], since H^{−d}(e_s Q)=0. Choose the triangle split on u_s.
Then W=u_s⊕W' and

    RHom(W⊕w,u_s) ≃ RHom(u,u_s) ≃ e_s Q ≃ k,

since RHom(w,u_s)=0. This is precisely the row of the new algebra
at that summand. The functor on the left sends S to the simple there,
by tensoring the generator with (S,0). This reasoning only requires
the row condition on cohomology, so it repeats. In particular
injectivity survives at the ordinary end, since the right projective
at s has dimension one and its dual is the given simple.

For clarity, the step preserves infinite grade because DQ⊗_Q S=0
by duality, so (S,0) is induced from Q and maps trivially to both
projectives. The change of generator preserves maps to perfects.
The [amplitude calculation](../../gorenstein-symmetry-counterexample/notes/2026-12-04-233749-preserving-both-dual-perfection-tests-from-a-proper-connective-dg-algebra.md#shortening-the-amplitude)
uses that precomposition into w kills degree one by the chosen basis,
and postcomposition out of W kills degree −d by the dual basis
evaluated at 1. Thus at most −inf H*(Δ) such steps are needed. At
depth zero take H⁰ by good truncation. No additional source is
required. The single simple S has zero regular dual, has no positive
self-extensions by injectivity, and is nonprojective because it has
no maps to the regular module.
