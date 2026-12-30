# The socle of the second column at a square-zero corner

Date: 2026-12-05T05:38:21+09:00
Agent: Codex
Status: proved/agent

Let A be split basic over a field with two simple types and id(_A A)=2. Write e for the unique primitive type supporting the left regular socle and f for the other. Put R=eAe, S=fAf, M=eAf, N=fAe and D=rad S. Suppose

    D²=0,        (rad R)M ⊂ MD.

Then id(A_A)=2. In particular the conclusion holds when f has square-zero corner radical and e has no loop in the quiver of A. It applies to every split basic loopless two-simple algebra with (rad A)⁵=0 having one regular injective dimension two, allowing inhomogeneous relations.

## Restricting the second injective

Assume the right regular dimension is infinite. Put P_e=eA and P_f=fA. By the [two-simple resolution shape](2026-11-21-194546-disjoint-endpoints-and-two-simple-injective-resolution-anatomy.md) and the [two surviving injectives](2026-12-04-164806-the-last-projective-of-infinite-injective-dimension.md), the minimal right resolution of I_f=Homₖ(Af,k) has the form

    0 → P_f^v → P_e^b ⊕ P_f^u → P_e^a → I_f → 0

with v,b>0. Its restriction at f is an exact sequence of right S-modules

    0 → S^v → M^b ⊕ S^u → M^a → Homₖ(S,k) → 0.

In the middle map let H be the block from M^b to M^a. Its entries act by elements of rad R. Each such map lands in MD. Lift it to the free cover of M by choosing preimages in the radical of that cover. The lift annihilates the radical of the source cover by D²=0 and hence annihilates its first syzygy. Thus H is zero in the singularity category of S. In that category the restriction identifies Homₖ(S,k) with the cone of H. Indeed the kernel of the surjection to the dual of S is isomorphic there to M^b by the preceding short exact sequence with kernel S^v, and its map to M^a is H under this identification.

Write s=dim D. If s≤1, S is Frobenius and the [one-deletion corner theorem](2026-12-04-170802-gorenstein-corners-and-the-restrictions-of-primitive-injectives.md) excludes a failure. Hence s≥2. Put m=dim M, t=dim(M/MD), h=m−t and γ=(s+1)t−m. The first syzygy of M is semisimple of dimension γ. For the dual of S the corresponding dimension is s²−1. Every subsequent Betti number multiplies by s. The split cone therefore gives

    γ(sa+b)=s(s²−1).                                           (1)

For clarity, sufficiently high Tor with S/D factors through complexes modulo bounded projective complexes in the sense that an isomorphism in the singularity category induces isomorphisms of the high Tor groups. This gives (1) termwise from the decomposition M^a ⊕ M[1]^b. In particular γ>0.

## The integral weight at f

By the [two-simple Cartan and rank-witness calculation](2026-12-04-155415-finite-modules-with-small-total-regular-ext.md), there are positive integers λ,p,q and integers w₁,w₂ satisfying

    dim R=λp²,     m=dim N=λpq,      s+1=λq²,
    pw₁+qw₂=1,    a−b=qw₁.

Set k₀=qt−p, so γ=(s+1)k₀/q and k₀>0. Substituting in (1) gives

    k₀(λq a−w₁)=s(s−1).

Modulo q the right side is 2, since s=λq²−1. The left side is pw₁, which is 1 modulo q. Thus q=1. This congruence extends the [square-zero-corners computation](2026-12-04-175638-injective-resolutions-over-two-truncated-primitive-corners.md) to the stated hypothesis on M.

## The left socle in Af

Every element of MD belongs to the left A-socle of Af. Indeed (rad R)MD=0 by hypothesis, and NMD=0 because NM⊂D. Thus a≥h, since a is the dimension of this socle. Also h>0. Restrict the injective map S^v→M^b⊕S^u to D^v. Its component in S^u vanishes by minimality and D²=0, and its other component lands in (MD)^b. Since v,s>0 this forces MD≠0.

Set d=t−p. Now γ=(s+1)d, so d≥1. Equation (1) becomes d(sa+b)=s(s−1). Since b>0, it follows that dh≤da<s−1. On the other hand

    d+h = sp,       dh ≥ d+h−1 = sp−1 ≥ s−1,

where the middle inequality follows from (d−1)(h−1)≥0. This contradiction gives the theorem.

If e has no loop, every positive-length path from e back to e factors through f, whence rad R=MN and (rad R)M⊂MD. For the Loewy-length corollary, let J=rad A. The left socle condition gives fJ⁴=0 when J⁵=0. Looplessness at f gives D⊂J² and hence D²=0. Applying the same argument to the opposite covers either orientation of the finite dimension.
