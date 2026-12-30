# A pair with injective dimensions three and infinity at one idempotent

Date: 2026-11-18T10:58:58+09:00
Agent: Codex /root
Status: proved/agent, without independent audit or owner check.

Let k be a field with a unit q of infinite multiplicative order. In the
[aligned algebra](2026-11-18-104547-regular-resolutions-from-an-aligned-quantum-exterior-bimodule.md)
take r=3, so V=rad(B/rad²B) has dimension four. Write H₀=B/rad²B,
and write H(Y) for the module presented by a four-arrow representation
Y=(K,U;f₀,f₁,f₂,f₃). In the basis v₀=y, v₁=−(x−qy), v₂=−z₁, v₃=−z₂
of V its relations in H₀⊗U are Σvᵢ⊗fᵢ(a), for a∈K.
Set D₀=k[ε]/(ε²), D₁=k[η]/(η²). Use the following three coefficients.

* P has source k, target U=k⁴ with basis u₀,…,u₃, and fᵢ(1)=uᵢ.
* Z has source D₀ and target U, with fᵢ(1)=uᵢ and fᵢ(ε)=Auᵢ.
  Put Au₀=u₁ and Au₁=Au₂=Au₃=0.
* X has source and target D₁, with arrows (1,0,1,η).
  Here 1 denotes the identity and η denotes multiplication by η.

Let G=B⊕L⊕H₀⊕H(P)⊕H(Z)⊕H(X), and R=End_B(G) with composition as
multiplication. For each summand Y write Q_Y=Hom_B(G,Y)=e_Y R and
F_Y=D Hom_B(Y,G)=D(R e_Y), where D is field duality. The two
projectives at e=e_{H₀} have dimensions

    id((eR)_R)=∞,                  id(_R Re)=3.

The whole left regular module has infinite injective dimension at
e_{H(P)}. The construction and all arguments below work, for example,
with k=ℚ and q=2.

## The infinite resolution survives

Let Z₋ have source k, target ku₁ and arrows (u₁,0,0,0) on 1. The
quotient Z→Z₋ has source the top of D₀ and target A. A map X→Z₋
vanishes because the third arrow on X is the identity and the third
arrow on Z₋ is zero. Maps from the projective P lift along the
quotient. Thus H(Z)→H(Z₋) is still a right approximation. The
degree-one maps to H(Z₋) lift because the socle maps onto its socle.
For M=Hom_B(G,H(Z₋)) the exact sequence and nonextending projection
in the [rank-defect argument](2026-11-18-105033-a-rank-defect-forces-both-regular-dimensions-to-be-infinite.md)
give Extⁱ_R(M,Q_{H₀})≠0 for every i≥1.

## A finite resolution on the other side at the same idempotent

Write J=L³⊂rad B for the kernel of rad B→k, where the quotient sums
the x- and y-coefficients of a degree-one element. Use δ=u₁* on U
and λ(p+tη)=t on D₁. Each lifts to a module map to rad B by the
[calculation of Hom(H(Y),B)](2026-11-18-104734-kronecker-summands-preserving-the-regular-resolutions.md).
Together with J⊂rad B the two lifts give a right add(G)-approximation

    J ⊕ H(Z) ⊕ H(X) → rad B.

Indeed End(Z)=D₀ and End(X)=D₁. The former acts on U by 1,A, giving
δ and δA=u₀*. A coefficient map Z→X sends 1 to any c∈D₁ and ε to
zero. Its target sends (u₀,u₁,u₂,u₃) to (c,0,c,ηc). Conversely the
second arrow forces the image of u₁ to be zero and the first arrow
then forces the image of ε to be zero. Composing with λ adds the
two functionals u₀*+u₂* and u₃* at Z. At X the composites with λ
fill its dual. At P use P→Z with target the identity. At B and H₀ a
scalar value lifts through H(Z), and all maps from L land in J.
After the top value has been matched, the difference lands in J.

Projecting away J identifies the kernel with the kernel of
(δ,λ):H(Z)⊕H(X)→k. Put U'=ker(δ,λ) on the six-dimensional
generator space. Under the quotient by V⊗U' the relations induce
the following map to V, in the displayed basis:

    (a+bε,p+tη) ↦ (b+t,a,t,p).

It is invertible. Thus V⊗U' maps bijectively onto the radical of
H(Z)⊕H(X), and the five generators of U' satisfy no relations
inside the kernel. The kernel is H₀⁵. For the right simple S_B at
B we obtain a minimal projective resolution

    0 → Q_{H₀}⁵ → Q_L³ ⊕ Q_{H(Z)} ⊕ Q_{H(X)} → Q_B → S_B → 0.

Indeed all adjacent projectives have distinct indecomposable types.
The [regular resolutions](2026-11-18-104734-kronecker-summands-preserving-the-regular-resolutions.md)
give pd F_B≤1. The quotient B→H₀ gives
0→S_B→F_B→F_{H₀}→0, since all other summands are annihilated by
rad²B. Dimension shifting from pd S_B=2 gives pd F_{H₀}=3.

## The remaining infinite left summand

Let S_L be the right simple at L. Use the quotient H₀→L and the
degree-zero maps H(Z)²⊕H(P)→L given on tops by u₂*, u₃*, u₁*,
respectively. They annihilate the first-arrow images as required.
The resulting map H₀⊕H(Z)²⊕H(P)→L covers rad Q_L after Hom_B(G,−).
At Z the top functionals vanishing on its first-arrow image are
u₂*,u₃*. At P those are u₁*,u₂*,u₃*, the last two supplied through
P→Z. At X its first arrow is onto, so all maps land in the socle of
L. The same lifts through H₀ cover degree-one maps at each
coefficient, the radical endomorphism of L, and the maps at B.

For the kernel, write L=H(I'), with I' having source k³, target k,
and arrows (0,pr₁,pr₂,pr₃). The displayed maps give a coefficient
surjection to I' at both vertices. Its kernel has target of dimension
12, identified with U²⊕U by eliminating the H₀ top coordinate. The
source map sends the units of the two copies of Z and of P to three
distinct coordinate vectors, and both copies of ε to zero. The two
residual generators ε have arrow images (u₁,0,0,0) in independent
target copies. Complement those two lines in the target. The coefficient
kernel splits as Z₋² ⊕ (0,k)¹⁰. The presentation by relations remains
exact, since the given maps are onto at both vertices and the relations
of I' are independent. Hence the module kernel is H(Z₋)²⊕H₀¹⁰.
Consequently pd S_L=∞.

For any B-module Y put F_Y=D Hom_B(Y,G), including Y=k. Restricting
maps L→G to soc L gives, after duality, the sequences

    0 → J' → F_L → F_k → 0,       0 → S_L → J' → S_B³ → 0.

Indeed the restriction images at B and L are respectively soc B and
soc L, of dimensions three and one. All maps L→H(Y) land in the socle
and have zero restriction. Maps B→L kill soc B, so the one-dimensional
component at L is a right submodule of J'. The quotient is annihilated
by the radical. Since pd F_L≤2 and pd S_B=2, these sequences give
pd F_k=∞.

The single relation of H(P) has coefficients forming a basis of V.
Every map k→G extends across the inclusion k→H₀⁴ given by that
relation. At L and at each H(Y) this follows from soc=rad. At B the
y-action on rad B fills soc B. Each component of the inclusion can
be assigned independently. Duality gives

    0 → F_k → F_{H₀}⁴ → F_{H(P)} → 0.

It follows that pd F_{H(P)}=∞. Thus both regular dimensions of R are
infinite, with the failure on the left now visible away from H₀.

## Canonical implications

A simultaneous addition can preserve the positive regular Ext groups
and turn the opposite projective at the same idempotent from infinite
injective dimension to exactly three. The other projective types still
matter. The [coefficient comparison](2026-11-18-105858-regular-finiteness-and-descent-to-the-kronecker-coefficient-algebra.md) identifies the obstruction
for arbitrary lists containing both coefficient projectives.
