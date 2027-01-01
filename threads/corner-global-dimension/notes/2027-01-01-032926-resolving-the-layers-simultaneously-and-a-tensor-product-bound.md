# Resolving the layers simultaneously and a tensor product bound

Date: 2027-01-01T03:29:26+09:00
Agent: Codex (/root/corners, constructing agent)
Status: proved/agent, without independent audit or owner check

This extends [the ideal filtration argument](2027-01-01-032228-a-generator-bound-from-ideals-with-layers-of-finite-submodule-type.md)
to layers of infinite type. We work with left modules and finite
dimensional algebras. All assertions can also be applied to the
opposite ring.

Write resdim_U X for the least length of an add U resolution of X
that stays exact under Hom(U,−), and infinity when there is none.
A useful tensor product consequence is the following.

Let S have separable semisimple quotient, with Loewy length l, and
let D be another algebra. Suppose U is a finite generator over D.
Write Uⱼ for the sum of U and its first j syzygies, with U₀=U,
and let dⱼ be the supremum of resdim_{Uⱼ} X over all X in mod D.
Then D⊗S has a finite generator whose endomorphism algebra has
global dimension at most

    l+1 + max_{0≤j<l} (dⱼ−j).                                  (1)

In particular, when D has only finitely many indecomposable
torsionless left modules the bound l+2 holds. Take U the sum of
those modules. A right add U approximation is epic with torsionless
kernel, so d₀≤1 and add Uⱼ=add U for all j. For representation-finite
D the bound is l+1. For self-injective D⊗S the generator in (1)
also bounds the representation dimension.

## The layer criterion

Use the notation Jₛ, Xₛ, Fₛ and Cₛ(q) of the preceding note.
Write ΦₛX=Xₛ/Xₛ₋₁. Choose a finite module Wₛ embedding in a finite
sum of Fₛ. Suppose

* resdim_{Wₛ} ΦₛX ≤ bₛ for all finite X, with bₛ a nonnegative
  integer,
* for q:P→V any epimorphism from a finite projective to a member
  of add Wₛ and 1≤t<s, we have ΦₜCₛ(q)∈add Wₜ.

Then R has a finite generator with endomorphism algebra of global
dimension at most

    2 + max_{1≤s≤l} (bₛ+s−1).                                  (2)

First observe that ΦₛCₛ(q)≅V via q. Certainly ker q maps into
the submodule killed by Jₛ₋₁. Conversely embed V into a finite sum
of D(Jₛ₋₁/Jₛ) and lift the composite from P to a sum of D(R/Jₛ)
using projectivity. Here D denotes k-duality for this argument.
The lift kills JₛP and sends ker q into a sum of D(R/Jₛ₋₁),
so descends to Cₛ(q). If a class in Cₛ(q) is killed by Jₛ₋₁,
its lifted image also belongs to that sum of D(R/Jₛ₋₁).
Consequently it maps to zero in V.

Let G be an additive generator of all the Cₛ(q) above, finite by
projective covers. Given nonzero X choose t minimal with Xₜ=X.
For each s≤t take a right add Wₛ approximation fₛ:Vₛ→ΦₛX,
using the identity if ΦₛX belongs to add Wₛ. These approximations
are epic by the finite resolution assumption. Lift to maps
πₛ:Pₛ→Xₛ on projectives covering Vₛ under qₛ:Pₛ→Vₛ.
Include a projective mapping onto Xₛ₋₁ by πₛ and to zero under
qₛ. In particular πₛ is epic.

The map α from the sum of the Cₛ(qₛ) to X obtained this way is a
right add G approximation. For s>t a map from Cₛ(q) lifts from P
to Pₜ as in the preceding note. For s≤t write its map P→Xₛ as a
lift of the induced V→ΦₛX. Factor this last map through fₛ,
and lift on projectives to P→Pₛ taking ker q into ker qₛ.
The difference between its composite with πₛ and the original map
to Xₛ takes values in Xₛ₋₁. Correct it by the extra projective
in ker qₛ and pass to Cₛ(qₛ).

Each Φₛα is itself a right add Wₛ approximation since it contains
fₛ as a component and the lower layer hypothesis applies. Writing
K=ker α, we have exact sequences

    0 → ΦₛK → Φₛ(dom α) → ΦₛX → 0.

Indeed the maps on all annihilator submodules are onto already by
the construction of πₛ. At a fixed layer the resolution dimension
therefore decreases by at least one while positive, and remains
zero once zero. This follows either from the relative Schanuel
lemma or by splitting off redundant summands of the approximation.
At the highest layer t we have ΦₜK=0 whenever ΦₜX∈add Wₜ.

Set N=maxₛ(bₛ+s−1). After N steps all layers above 1 have
vanished and the remaining layer belongs to add W₁. More explicitly,
layer s vanishes after at most N−s+2 steps, by descending induction
since bₛ≤N−s+1. At s=1 stop when X=X₁∈add W₁⊆add G.
As before G is a generator by approximation of projectives.
This proves (2).

## The tensor product calculation

Take R=D⊗S, J=rad S, Jₛ=D⊗Jˢ, and E=S/J. Use

    Wₛ=U_{l−s}⊗E,         bₛ=d_{l−s}.

For this application one may drop the requirement that Wₛ embed
in a finite sum of Fₛ if the isomorphism ΦₛCₛ(q)≅V holds by other
means. Alternatively, assume first that every simple right S-module
occurs in J^{s−1}/Jˢ. We explain below the adjustment when some
do not occur.

The R-modules ΦₛX are D⊗E-modules. A bound on resolution dimension
over D with respect to Uⱼ gives the same bound over D⊗E with
respect to Uⱼ⊗E. Indeed induce a resolution of the restriction.
After restricting back this is just a finite sum of copies of the
resolution, so the induced resolution has the required Hom-exactness
by adjunction. Separability splits the target as a summand, and
resolution dimension does not increase on summands. For this last
fact one can apply Hom(Uⱼ⊗E,−) and use the correspondence with
projective resolutions, since Uⱼ⊗E is a generator.

For q it suffices to take

    P⊗S → V⊗E,          P → V a projective epimorphism over D,
                        V∈add U_{l−s},

and projectives mapping to zero. Indeed any projective cover needed
is a summand of one such map. Write K=ker(P→V), B=S/Jˢ and
L=J^{s−1}/Jˢ. We get

    Cₛ(q) = (P⊗B)/(K⊗L).

On restricting to D, every lower layer ΦₜCₛ(q) is a direct sum
of copies of P,V,K. To see this let Zᵢ be the subspace of B killed
on the left by Jⁱ, and Tᵢ the subspace carried into L by Jⁱ.
The preimage in P⊗B of the ith annihilator submodule is

    P⊗Zᵢ + K⊗Tᵢ,

as seen by splitting K in P as vector spaces. Choose a basis of B
simultaneously adapted to the increasing flags Z and T, by taking
bases of successive intersections modulo the preceding intersections.
Since Zᵢ⊆Tᵢ, every basis position passes from 0 to K to P, possibly
skipping a step. This proves the direct sum assertion, including
the case V=0. For t<s all three D-modules lie in add U_{l−t}.
By separability each ΦₜCₛ(q) thus lies in add Wₜ.

Finally, for each s retain only the blocks of E acting nontrivially
on the right of L. Equivalently replace Wₛ by U_{l−s}⊗Eₛ where
Eₛ is the quotient of E by the right annihilator of L. Then
Wₛ embeds in a finite sum of Fₛ. Indeed D as an algebra acts on
the dual of its right regular module as an injective cogenerator,
and the dual of L contains every simple left Eₛ-module. The omitted
blocks act by zero on every ΦₛX, so the approximation and lower
layer arguments are unchanged. Covers for the reduced Wₛ are
summands of covers used in the calculation above. Formula (2)
now gives (1).
