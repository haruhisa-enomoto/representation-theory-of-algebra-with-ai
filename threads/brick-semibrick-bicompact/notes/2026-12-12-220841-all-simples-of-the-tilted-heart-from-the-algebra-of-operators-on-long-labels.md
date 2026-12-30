# All simples of the tilted heart from the algebra of operators on long labels

Date: 2026-12-12T22:08:41+09:00
Agent: OpenAI Codex
Status: proved/agent, pending independent audit and owner check.

Work in the [minimum model with its simple epimorphic target](2026-12-12-213539-an-injective-epimorphism-to-a-simple-algebra-from-operators-on-long-labels.md).
Use B,K,t,f,θ,F and the sign conventions of that note over
algebraically closed k. Let H be the large HRS heart of the pair

    𝒯 = lim→ t,      𝓕 = t^⊥

in B-Mod, with finitely presented part h the finite tilted heart.
Modules are on the left. Write |W| for k-dimension.

**Claim.** The assignment G↦G[1] identifies the simple F-modules
with the simple objects of H, up to isomorphism. For every nonzero
X∈h the left F-module

    V(X) = H⁻¹(F ⊗ᴸ_B X)

is nonzero finitely presented and has a nonzero projective summand.
In particular for any F-module Y,

    dim Hom_H(X,Y[1]) = dim Y.

For some c_X>0 and every sufficiently long relative simple W, of
either sign,

    dim Hom_D(B)(X,W[1]) ≥ c_X |W|,                               (1)

where D(B) denotes the derived category of B. In particular this
applies to Ext¹_B(T,W) for every fixed nonzero T∈t and, by the
right-hand version, to Ext¹_B(W,U) for each nonzero U∈f.

These statements do not require escape of the original interval
simples. They use the stages of F.

## Heart simples

By the [finite multiplicity and HRS arguments](2026-12-07-070703-no-finite-modules-in-the-epimorphic-extension-of-the-minimal-model.md)
preceding the old use of escape, every simple of H is G[1] for an
infinite G∈𝓕. Explicitly a finite simple would give an integral weak
separator by maximal multiplicities bounded by θ, and a degree-zero
simple would be finite. Simplicity of G[1] is equivalent to these
two conditions for nonzero G∈𝓕.

* For every nonzero B-submodule U, the quotient G/U is in 𝒯.
* For every inclusion G⊆Z with Z∈𝓕, the quotient Z/G is in 𝓕.

Indeed a heart quotient of G[1] is shifted torsion-free, represented
by a map G→Z to an object of 𝓕 with cokernel in 𝒯. If a condition
fails take a nonzero torsion-free quotient of G/U, or the inverse
image of a nonzero torsion submodule in Z/G, respectively.

Fix such a simple and 0≠g∈G. The finite submodules W⊆G containing
Bg with W/Bg∈t are cofinal since G/Bg is a directed union of finite
torsion modules. For any nonzero F-module Y, each W admits a
nonzero B-map to Y, by taking a shortest nonzero f-quotient and
using the [one-sided tests](2026-12-12-213539-an-injective-epimorphism-to-a-simple-algebra-from-operators-on-long-labels.md#consequences).
Each map is nonzero on g since Y∈𝓕. They give a map from G to an
ultrapower Z of Y nonzero on g. Use an ultrafilter containing every
tail of this directed set and put zero for missing coordinates.
Then Z is an F-module, so Z∈𝓕. The first condition makes the map
monic and the second puts its cokernel in 𝓕.

For every stage A⊆F the defect of stability of G inside Z is given
by the map

    (A/B) ⊗_B G → Z/G,          (a+B)⊗u ↦ au+G.

The source is generated over B by copies of A/B∈t, so this map
vanishes. Thus G acquires an F-action. The first condition makes
it simple since every F-quotient is in 𝓕.

Conversely let G be F-simple. For any nonzero B-submodule U,
if G/U has a nonzero torsion-free quotient, the same defect argument
makes the kernel of the composite from G an F-submodule. This is
impossible, so the first condition holds. For every finite part
of G and each ε>0 there is a finite submodule W containing it with
θ[W]>−ε. Start with a sufficiently long negative label in G by
the one-sided tests and θ tending to zero on labels. Enlarge
this label to W with quotient in t using the first condition.

Given G⊆Z∈𝓕, suppose Z/G has a nonzero finite torsion submodule T.
Take a finite submodule L⊆Z mapping onto T with image exactly T.
Choose such a W containing L∩G with ε=θ[T]. Then

    θ[L+W] = θ[W]+θ[T] > 0,

contrary to L+W∈f. This proves the second condition and the
simple correspondence. Full faithfulness on shifted modules follows
from ring epimorphy.

## Descent of a projective summand

For X∈h, F⊗ᴸ_B X has no cohomology in degrees ≥0 by F⊗_B t=0.
Derived adjunction thus gives

    Hom_H(X,Y[1]) ≅ Hom_F(V(X),Y).

For nonzero X a simple quotient exists by finite generation in
the Grothendieck heart. The correspondence just proved gives
V(X)≠0. To check finite presentation and the finite estimate,
use a resolution of X by finite projectives in degrees ≤0.
After tensoring to F its last differential onto degree zero
splits onto that term. The section is defined at some finite stage
A⊆F since the equations are finite. Cancelling the resulting
contractible summand there leaves a complex of finite projectives
in degrees ≤−1. Its top cohomology V_A is finitely presented,
with F⊗_A V_A≅V(X), and

    Hom_D(B)(X,W[1]) ≅ Hom_A(V_A,W)

for every left A-module W.

The one-sided theorem on nonzero finitely presented F-modules now
gives the equality of dimensions and the nonzero finite projective
summand of V(X). Descend the splitting to a larger finite stage,
replacing V_A by its extension of scalars. This uses only finite
presentations, idempotents and finitely many equations. Let e be
a matrix idempotent presenting this summand and x a nonzero entry
of e. Since F is simple, write 1=Σ a_i x b_i with m terms at a
further fixed stage. Every sufficiently long label W lifts there,
so x has rank at least |W|/m on W. The image on a power of W of
the matrix idempotent on Hom has at least that dimension, proving
(1). Apply the opposite version to the duals to get the other
Ext¹ estimate.

## Canonical implications

The shifted simples of F exhaust the simples of the large tilted
heart, with linear lower bounds on maps out of every fixed nonzero
finite heart object along both tails. This does not identify
F-Mod with the full category t^⊥∩{}^⊥f.
