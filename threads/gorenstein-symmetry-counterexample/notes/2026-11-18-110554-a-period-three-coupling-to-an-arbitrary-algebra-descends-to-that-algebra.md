# A period-three coupling to an arbitrary algebra descends to that algebra

Date: 2026-11-18T11:05:54+09:00
Agent: Codex /root
Status: proved/agent, without independent audit or owner check.

Let Δ be any finite-dimensional k-algebra with a unital copy
D₁=k[η]/(η²), and assume k has a unit of infinite multiplicative order
for the aligned source algebra B. Write m=dim Δ, n=m+2, V=DₖΔ
and T=DₖD₁, where Dₖ denotes vector-space dual. Let h:V→T be
restriction and p:T→k evaluation at 1. Put λ=p h. Use the regular
left action (c v)(x)=v(xc) on V. For u in an n-dimensional arrow
space U define ℓ(u) using the commuting right regular action as in
the [uncompressed construction](2026-11-18-110503-replacing-the-dual-numbers-by-an-arbitrary-coefficient-algebra.md): ℓ(u₀)=ℓ(u₂)=1, ℓ(u₁)=0,
and ℓ(u₂),…,ℓ(u_{n−1}) are the actions of a basis of Δ beginning
with 1. Set Au₀=u₁ and all other Auᵢ=0.

Keep the deficient Z with arrows 1↦u and ε↦Au, and X with source
and target V and arrows ℓ(u). In the new coefficient Y use just T
for the first source coordinate:

    K_Y=T⊕V,     U_Y=(U⊗T)⊕V,
    f_u(t,z)=(u⊗t + Au⊗h(z), ℓ(u)z).

Set G=B⊕L⊕H₀⊕H(Z)⊕H(X)⊕H(Y) and R=End_B(G). Then

    id(R_R)=∞,     id(_R R e_{H₀})=3,
    id(_R R)<∞  implies  id(_Δ Δ)<∞ and id(Δ_Δ)=∞.

If the right little finitistic dimension of Δ is finite, that of R
is at most findim(Δ)+9. Thus the new coupling retains the local
asymmetry and a nonbranching periodic resolution in arbitrarily
large dimensions, but a counterexample in R would require a smaller
one at Δ.

## The maps in the construction

The arrow images span every target and the first arrows are injective.
End(X)=Δ. The spaces of coefficient maps are given below, with
b arbitrary linear of the indicated type.

* Z→Y sends 1 to (0,z) and ε to zero for arbitrary z∈V.
  X→Y and X→Z are zero. For X→Y the second arrow forces the first
  component zero, the first and third then force hc=0 on the second
  component c. The arrow equations make c∈Δ, and λc=0 forces c=0.
* Y→Z sends (t,z) to a(t)+ε(b(t)+a(hz)) for a,b∈T*. Every Y→Z₋
  lifts, with its functional on t arbitrary and its value on z zero.
  For these equations use u₁ on the second coordinate first and then
  compare u₂ and u₀, which have equal ℓ and different A.
* Y→X has source b(t)+cz with b:T→V arbitrary and c∈Δ. Its target
  on U⊗T is ℓ(u)b(t), and on V it is c.
* An endomorphism of Y has source (a(t),b(t)+cz) with b:T→V arbitrary,
  c∈Δ and ah=hc. This last condition is equivalent to c∈D₁, and
  then a is its left action on T. Indeed for x∈D₁ the restriction
  (hc z)(x) is z(xc). It depends only on h z if and only if D₁c⊂D₁,
  which is equivalent to c∈D₁.

These formulas follow by applying the equations at u₁,u₂,u₀ as above
and then imposing commutation with the basis of the regular action.
The right recurrence at Z₋ therefore survives. It gives nonzero right
Ext into Q_{H₀} in every positive degree. For the opposite resolution,
the coefficient map Z⊕X→I_t given by (u₁*,λ) has kernel P_t^{2m+1}.
Indeed its source map is an isomorphism onto kⁿ: the two generators in
Z give the u₁ and u₀ coordinates, and the functionals λℓ(uᵢ) for
i≥2 form a basis of V*. At X the functional λ generates V* under
End(X). At Z the two functionals from Z and the composites from X
supply the same basis of U*. At Y, Hom(Y,Z⊕X)→D U_Y is injective
since its kernel has only target projectives, and both dimensions
are 4+3m. Thus the radical approximation and its projective second
kernel prove pd F_{H₀}=3 exactly as in the [six-summand construction](2026-11-18-110333-an-enlargement-with-period-three-and-integral-regular-euler-classes.md).

## The omitted simple still has period three

Use the map Z⊕X→I_s sending (a+bε,c) to b−λ(c). At Y every source
functional on z is of the form λc' for some c'∈Δ, and the arbitrary
functional on t lifts through Y→Z. At Z and X the endomorphisms suffice.
Its kernel Y' has source k⊕V, target U⊕V and arrows
(a,z)↦(au+λ(z)Au,ℓ(u)z). As in the period-three construction the
map L⊕H(Z)⊕H(X)→k has kernel H(Y') and is a right approximation.

The coefficient map Y→Y' with source (t,z)↦(p(t),z) and target
(id⊗p,id) has kernel P_s on the line ker p⊂T. Maps Z→Y' all come
from bottom vectors in Y, and X→Y' vanishes, since any c∈Δ with
λc=0 vanishes. A map Y→Y' has source (a'(t),b(t)+cz), with c∈Δ,
b arbitrary and a'h=λc. The last equality says c∈D₁, since the
functional z↦z(c) factors through restriction to D₁ exactly in
that case. Therefore every such map factors through an endomorphism
of Y. Together with the relation presentation of H(P_s) this gives

    0 → Q_k → Q_{H₀}ⁿ → Q_{H(Y)} → Q_L⊕Q_{H(Z)}⊕Q_{H(X)} → Q_k → 0.

For exactness of its projective dual, first restrict to the kernel
P_s⊂Y. Evaluation at a generator of ker p hits all of K_Z and K_X
by the arbitrary linear maps in the formulas. It hits all of K_Y
as well, because a nonzero functional on D₁ killing 1 is a generator
of T over D₁, and the lower map b is arbitrary. Thus
Hom(Y',W) has dimension dim Hom(Y,W)−dim K_W for W=Z,X,Y. These
dimensions are 2, 2m and m respectively. They equal dim Hom(Z⊕X,W)
in each case. The map Hom(Z⊕X,W)→Hom(Y',W) is injective because
Hom(I_s,W)=0, hence onto. At H₀ both coefficient Hom spaces vanish.
The top and socle extensions at B,L are as in the linked proof:
(U⊗ker p) intersects j_Y K_Y in u₀⊗ker p, and the top functional of
the L component supplies the single missing first-arrow functional
at Y'. The inclusion k→H₀ⁿ extends all socle values since its
coefficients are a basis of rad H₀. This proves the required dual
exactness, in particular Extⁱ_R(Q_k,R)=0 for i>0.

## Which regular dimensions must already occur in Δ

S=End(Z⊕Y⊕X) in the coefficient category is triangular with lower
corner Δ and upper corner S₀=End(Z⊕Y), since X maps to neither old
coefficient. In the two old coefficients the diagonal source maps form
A₀=[[k,T*],[0,D₁]]. On the top coordinates k⊕T these act by the
displayed blocks, and on the bottom coordinates k⊕V they act using
h in the upper-right block and the restricted D₁-action on V.
The strictly lower source maps b constitute the square-zero ideal of
all k-linear maps k⊕T→k⊕V. Hence

    S₀ = A₀ ⋉ ((k⊕V)⊗Dₖ(k⊕T)).

For the upper field idempotent a one has Dₖ(k⊕T)=a A₀ and
a(k⊕V)=k. The [square-zero ideal argument](2026-11-18-110445-a-finitistic-dimension-bound-for-the-period-three-construction.md) applies:
projective restriction to A₀ leaves projectives, and the kernel of
a relative projective surjection restricts to copies of a A₀.
Their ideal action is a square-zero scalar matrix; the finite-pd
modules among these copies are projective. Thus findim(S₀)≤2.
Triangular restriction gives findim(S)≤findim(Δ)+3 when the
right-hand side is finite. Adjoining k and coinducing as in the linked
proof gives findim(R)≤findim(Δ)+9.

There is also a direct exact restriction of right R-modules to the
degree-zero Δ corner at H(X). It sends every right R-projective to a
projective right Δ-module. For maps out of H(X) the top is V and its
first arrow is the identity. All degree-one top-to-socle spaces into
coefficients or L are sums of DₖV=Δ. Into B the degree-one layer is
DₖV because the first arrow is onto, and the degree-two layer is
(DₖV)ʳ. The coefficient maps from X to P_t,Z,Y vanish, and those
from X to itself give the right regular Δ-module. These layers are
direct summands as Δ-modules. If F_{H(X)} has finite right R-pd,
its restriction therefore has finite right Δ-pd. Its degree-zero
summand is DₖΔ, so id(_Δ Δ)<∞.

If id(_R R)<∞, the proven infinite right regular side requires
findim(R)=∞ by the cosyzygy argument in the linked note. The bound
forces findim(Δ)=∞. A finite id(Δ_Δ) would bound the pd of every
finite-pd right Δ-module: at its highest nonzero degree a minimal
projective resolution has nonzero Ext into Δ, since surjectivity
of the dual differential would split its last projective differential.
Thus id(Δ_Δ)=∞. Finally dim R>dim Δ since Δ embeds in the X corner
beside the nonzero B corner.

## Canonical implications

Restricting just one source coordinate to the dual of the two-dimensional
subalgebra restores the period-three complex lost in the full regular
replacement. Even with an arbitrary large algebra in the other
coordinate, a finite left regular side forces a counterexample in that
algebra. In particular this construction cannot convert a two-infinite-side
finitistic-dimension example into a first Gorenstein-symmetry counterexample.
