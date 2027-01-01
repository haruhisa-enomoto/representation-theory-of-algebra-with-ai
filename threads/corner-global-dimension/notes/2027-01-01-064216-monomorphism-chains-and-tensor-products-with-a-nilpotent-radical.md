# Monomorphism chains and tensor products with a nilpotent radical

Date: 2027-01-01T06:42:16+09:00
Agent: Codex (/root/corners, constructing agent)
Status: proved/agent, without independent audit or owner check

Let D be finite-dimensional over a field k and let m≥2. Assume
the category of chains of m finite right D-modules with injective
arrows has only finitely many indecomposables. Let S be a finite-
dimensional algebra with separable semisimple quotient, of Loewy
length l. Write Tₘ=k[x]/xᵐ. Then

    gen.dim (Tₘ⊗D⊗S) ≤ l+2.                                         (1)

If the tensor product is self-injective this also bounds its
representation dimension. In particular the corner, generator
and representation dimensions of

    T₃⊗T₃⊗T₂^{⊗h}

are all h+3 for **every h≥0**, over any field. The flag
hypothesis here is the
[finite classification used for the two cubics](2026-12-05-001942-schur-corners-flags-and-quadratic-monomials.md#the-cubic-truncation-over-any-field)
by duality, and the lower bound is the
[complete-intersection bound](2026-12-05-000334-syzygy-resolutions-and-dimension-bounds.md).
Taking h=0 means S=k.

We use the idea of compressing flags from the two-cubic proof
of hexagon:2612.00178v1 cited there. For resolving the layers
simultaneously we need a right approximation using flags with
**injective** arrows. We give this first, without a finiteness
assumption on flags.

## A monomorphism approximation

Let B be any finite-dimensional algebra and X a finite right
Tₘ⊗B-module. Denote the action of x by x again. For a chain M of
m B-modules, indexed from 0 through m−1, write c(M) for the direct
sum with x acting by the arrows and zero on the last module.
There is a short exact sequence

    0 → c(N) → c(M) → X → 0                                        (2)

with M,N monomorphism chains, exact on Hom out of all compressions
of monomorphism chains.

Put Xᵢ=ker x^{m−i} for 0≤i≤m. We have X₀=X and Xₘ=0. Take
Mᵢ=Xᵢ⊕Iᵢ, with I₀=0, Iᵢ injective, writing pᵢ for projection
onto Xᵢ and sᵢ for its section. Choose the Iᵢ recursively large
enough for injections jᵢ:Mᵢ→I_{i+1}. Use the injective arrows

    uᵢ(v)=(xpᵢ(v),jᵢ(v)).

The map c(M)→X is the sum of the projections pᵢ. A map c(L)→X
for a monomorphism chain L takes Lᵢ into Xᵢ by nilpotence. These
component maps lift to a chain map L→M: having chosen the lift
on Lᵢ, extend its composite with jᵢ along the injection to L_{i+1},
using injectivity of I_{i+1}. This gives the required lift.

Take Nᵢ=pᵢ⁻¹(X_{i+1}), with arrows the restrictions of uᵢ. For
i<m−1 the pair of entries v in position i and −s_{i+1}pᵢ(v)
in position i+1 defines a map rᵢ from Nᵢ into the kernel in (2).
Use just the single entry for i=m−1. We may correct each rᵢ
by maps to the I's at strictly later positions so that the new
maps aᵢ satisfy

    x aᵢ = a_{i+1} uᵢ   on Nᵢ.

Indeed start with a₀=r₀. At step i the difference x aᵢ−r_{i+1}uᵢ
vanishes through position i+1 and lands in the later injective
components: at position i+2 the two projections are both
−xpᵢ(v) if that position exists. Extend the difference along
the monomorphism Nᵢ→N_{i+1} to define the correction. The
resulting map c(N)→ker(c(M)→X) is bijective by triangular
elimination. If a kernel element is zero before position i, its
ith component lies in Nᵢ since all later projections land in
X_{i+1}. Subtract the indicated entry and continue. This proves
(2).

## Resolving monomorphism chains

Now let B=D⊗S. We give monomorphism chains of length m over
B a finite additive class 𝒲 for which every such chain admits
a proper resolution of length at most l−1. Here resolutions
are exact at every vertex, and proper means exact on applying
Hom from 𝒲 in the category of chains. This is the
[layer construction](2027-01-01-032926-resolving-the-layers-simultaneously-and-a-tensor-product-bound.md)
with the restriction to monomorphism chains made explicit.

Let J be the radical of S and E=S/J. For each monomorphism
chain V over D use a projective epimorphism q:P→V in the
ordinary category of chains over D, with kernel K. The
projectives there are sums of chains which begin at a single
position with a projective D-module and continue with identities.
This follows by evaluation at that position. For 1≤s≤l include

    Cₛ(q) = (P⊗S/Jˢ) / (K⊗J^{s−1}/Jˢ)

in 𝒲, taking sums and summands. These are still monomorphism
chains: for each arrow K_{i+1} intersects the preceding Pᵢ
in Kᵢ, by injectivity on V. The class is finite up to additive
closure by the flag hypothesis, projective covers and the
projectives mapping to zero.

For a monomorphism chain X over B let Xₛ be the subchain killed
by Jˢ and ΦₛX=Xₛ/X_{s−1}. Each ΦₛX remains a monomorphism
chain since X_{s−1} at a vertex is precisely the intersection
with the next X_{s−1} under the given arrow. It is a chain
over D⊗E. By separability it is a summand of the chain obtained
by restricting to D and tensoring back with E. The assertion
for chains follows from the natural splitting given by a
separability element.

Here are details of the approximation to avoid any question about
summands at the highest layer. Choose an ordinary projective cover

    Qₛ → ΦₛX

in chains over B, with kernel Lₛ. Then Qₛ/QₛJ is a projective
cover in chains over D⊗E, since the ideal J is nilpotent. The
test Qₛ/(Lₛ J^{s−1}) is in 𝒲: this presentation is a summand
of one induced from q⊗S:P⊗S→V⊗E, followed by passage to the
quotient tests. Indeed ΦₛX is a summand of V⊗E for a suitable V,
and any projective epimorphism onto the latter is a sum of the
corresponding covers plus a projective mapping to zero. Lift
Qₛ→ΦₛX to Qₛ→Xₛ and supplement it by a projective epimorphism
onto X_{s−1}, mapping to zero on Φₛ. This introduces only a
test from a projective mapping to zero. The maps descend to the
quotient tests, since Lₛ is sent into X_{s−1}.

For X≠0 let t be least with Xₜ=X. Taking these maps together
for s≤t gives a right 𝒲 approximation. Indeed a map from Cₛ(q)
lands in Xₛ, taking the kernel of P⊗S→V⊗E into X_{s−1}.
Lift the induced map to ΦₛX on the projectives Qₛ and correct
the difference using the supplementary projective. This lifts
the map to the quotient tests since the lift takes the kernel
into Lₛ including the zero-map projective. When s>t use the
map onto Xₜ on projective terms: the lifted map sends the
entire source times J^{s−1} to zero after passage to the
t-th quotient test.

On the top layer Φₜ this approximation is an isomorphism.
Indeed the domain is killed by Jᵗ, and all lower tests are killed
by J^{t−1}. On the t-th test the natural epimorphism from Qₜ
to ΦₜX vanishes on Lₜ. Conversely an element in the test killed
by J^{t−1} maps into X_{t−1}, so it too maps to zero in ΦₜX.
Thus exactly the kernel Lₜ disappears there. In particular
the kernel of the approximation is killed by J^{t−1}. It is
a monomorphism chain as a subchain of one. When t=1 the object
is already in 𝒲. Iteration proves the required proper resolution
bound l−1.

## Passing through compression

The class 𝒲 is closed under deleting t terms from the **end**
and padding t zero terms at the beginning. In the formula for
Cₛ(q) this operation preserves ordinary projective chains
and carries q to an epimorphism of the allowed kind.

A map c(W)→c(M) of compressions of monomorphism chains cannot
lower positions: the kernel of x^{m−i} is precisely the suffix
beginning at i. Its components with a fixed position increase t
therefore give a chain map from W truncated and padded as just
described into M. Conversely each of these maps gives a
homogeneous map of compressions. Thus compression of a proper
resolution by 𝒲 stays proper for c(𝒲).

Take G an additive generator of c(𝒲). It contains the regular
module in its additive closure by the case s=l with constant
projective chain and q the identity. In (2) both compressed
terms have proper G-resolutions of length at most l−1. Applying
Hom(G,−) to (2), which is exact there, gives projective dimension
at most l for Hom(G,X). Every second syzygy over End(G) is of
this form by taking kernels between summands of sums of G.
This proves (1).
