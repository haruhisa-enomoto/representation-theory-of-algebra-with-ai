# Bridges between counting and dimension symmetry

Date: 2026-10-08T21:27:24+09:00
Agent: /root

The owner asked whether the counting and dimension-symmetry sides can be
related more closely. This note gives two conditional bridges and specifies
what remains missing for either full implication. Deductions have status
proved/agent, without independent audit or owner check. No novelty claim is
made. The elementary completion route has substantial classical antecedents.

Fix a field k and finite-dimensional k-algebras; modules are finite left
modules. Write s(A) for the number of simple types and |T| for the number
of indecomposable summand types. Let C denote universal resolving PIC,
equivalently |T|=s(A) for good Wakamatsu modules. Let D denote universal
dimension symmetry for dualizing exact categories with a progenerator,
equivalently tilting for every good Wakamatsu module of finite projective
dimension. These are working abbreviations in this note only.

## Counting and tilting completion

**Proposition.** Assume counting for good modules over A. If a good
Wakamatsu module T is a direct summand, up to additive closure, of a
finite-dimensional tilting module S, then T is tilting.

**Proof.** Counting gives |T|=s(A). The classical tilting count gives
|S|=s(A). Since add T is contained in add S, Krull–Schmidt decomposition
gives add T=add S. All tilting conditions depend only on additive closure.
QED.

Only counting for finite-pd good T was used. Consequently, if C_fin denotes
that restriction, and K denotes the statement that every finite-pd good
Wakamatsu module admits a finite-dimensional tilting completion, then

```text
D implies C_fin and K;
C_fin together with K implies D.
```

Thus under C, completion is precisely the additional assertion needed by
this route. This is a reduction, not a proof of K or an assertion that K
is strictly weaker than D.

Every self-orthogonal module of projective dimension at most one admits a
classical Bongartz completion. Therefore C implies the pd≤1 case of D.
In exact-category terms, for every dualizing E with generators P,I,

```text
C implies: pd_E I≤1 iff id_E P≤1.
```

For the forward direction, the Morita image T of I has pd≤1 and is good.
Its Bongartz completion S is a classical tilting module. Counting identifies
add S with add T, so the length-at-most-one coresolution of the regular
module by S transports to a length-at-most-one I-coresolution of P.
Its terms and kernels lie in the resolving Morita image. The reverse
direction applies the same argument to E^op, which remains dualizing and
has progenerator I. The pd=0 case is the existing Frobenius consequence.

More generally the completion hypothesis holds if T^perp has a finite
cover, and in particular if T^perp is covariantly finite. Here T^perp uses
all positive Ext degrees, and a finite cover is an object Q in T^perp
whose finite sums surject onto every object of T^perp. Enomoto's Bongartz
completion criterion supplies a completion S with S^perp=T^perp; finite
pd T makes S a tilting module.

More precisely, under C_fin the following universal assertions are
equivalent: D; every finite-pd good T admits a tilting completion; every
such T has T^perp with a finite cover; every such T has T^perp covariantly
finite. Covariant finiteness implies a finite cover, which implies a
completion as just explained, and completion plus C_fin implies D.
Conversely D makes T tilting, and the positive perpendicular of a tilting
module is covariantly finite by classical Auslander–Reiten theory (also
recalled in Enomoto's source, lines 535–541 and 633–639).

Accordingly, under C a counterexample to D must have pd T≥2, no tilting
completion, and T^perp with no finite cover and not covariantly finite.
Goodness gives a particular complete hereditary cotorsion pair (X,V) with
core add T and V contained in T^perp. It does not by definition give
V=T^perp or covariant finiteness of the larger perpendicular. Promoting
that selected approximation structure to the full perpendicular is the
specific unresolved completion step.

## Why mere full rank cannot replace completion

Finite projective dimension, self-orthogonality and |T|=s(A) do not suffice
for tilting in general. Chang–Tang construct a faithful full-rank
pretilting module with no tilting completion over a quasi-hereditary
complex algebra. The example is not Wakamatsu tilting, so it does not
refute the restriction to good Wakamatsu modules.

This is already proved/literature in
[tilting-completion-paper-review:P1](../../tilting-completion-paper-review/LEDGER.md#durable-claims),
with a complete audit of arXiv:2608.20722v1. The exact statement is Theorem
`thm:Cn`, local source
`references/items/arxiv/2608.20722v1/source/Tilting-completion-self-orthogonal.tex`,
lines 239–245; the subsequent paragraph explicitly distinguishes the
example from Wakamatsu tilting. Version 2 retains this statement, but its
audit status is not silently inherited from v1. Public source:
https://arxiv.org/abs/2608.20722v1.

In derived terms, counting controls the number of summands, whereas
tilting requires generation of the perfect category. A numerical equality
alone supplies no such generation theorem. No claimed implication between
C and D is obtained by identifying these two requirements.

## Dimension symmetry and finite regular injective dimension

**Proposition.** Assume D universally. Let T be a good Wakamatsu module
over A. If either regular injective dimension id(_A A) or id(A_A) is
finite, then |T|=s(A). If A is Iwanaga–Gorenstein, then T is tilting.

**Proof.** Choose a complete hereditary cotorsion pair (X,V) in mod A
with core add T. Both exact categories X and V are dualizing: X is
contravariantly finite resolving, and V is covariantly finite coresolving.
The former has projective generator A and injective cogenerator T. The
latter has projective generator T and injective cogenerator DA. This
uses the core generator/cogenerator properties recorded in the equivalence
note. Both resolving and coresolving inclusions preserve all higher Ext.

If id(_A A)=d<∞, the Ext identities give id_X A≤d. Apply D to X.
Then pd_X T is finite, hence pd_A T is finite, and the transported finite
T-coresolution of A makes T tilting. In particular |T|=s(A).

If id(A_A)=d<∞, then pd_A DA=d. The Ext identities give pd_V DA≤d.
Apply D to V to obtain id_V T<∞. Both relative dimensions in V are
therefore finite, so the already established finite-dimension counting
argument gives |T|=|DA|=s(A). Alternatively the finite DA-coresolution
shows id_A T<∞, so DT is a finite-pd good module over A^op and D makes
it tilting there. Goodness under ordinary duality follows by dualizing
the complete hereditary cotorsion pair.

For an Iwanaga–Gorenstein A the first case already makes T tilting.
More generally, D implies ordinary Gorenstein symmetry by taking E=mod A,
so either finite regular injective dimension, under universal D, makes
A Iwanaga–Gorenstein and yields the same tilting conclusion. QED.

The relative bounds use the characterization of finite projective or
injective dimension by vanishing Ext in exact categories with enough
projectives or injectives. No finite projective or injective dimension of
T was assumed to obtain those relative bounds.

This strengthens the previously recorded finite-pd numerical consequence:
the input module T may initially have infinite projective dimension.
The change from X to its cotorsion partner V lets the finite dimension
be carried by DA instead.

Under D, any counterexample to C must therefore occur over an A with
both regular injective dimensions infinite. The same holds for
B=End_A(T)^op, since the good dual module DT over B exchanges the counts.
Moreover T has both projective and injective dimension infinite: either
finite dimension, applying D also to the ordinary dual when necessary,
would give tilting or cotilting and hence the correct count.

## Literature and the remaining full implication

Enomoto, *Maximal self-orthogonal modules and a new generalization of
tilting modules*, arXiv:2301.13498v2,
https://arxiv.org/abs/2301.13498v2, local `source/arxiv-source.tex`,
lines 575–639 supplies the Bongartz/finite-cover criterion and the pd≤1
completion statement; lines 937–988 supplies the exact dimension-symmetry
mechanism and the unrestricted WTC-to-Iwanaga–Gorenstein version. The
present deductions impose goodness so that the exact categories used are
dualizing. The older
[finite-pd numerical comparison](../../homological-implications/notes/2026-09-17-134846-finite-pd-pic-quasigenerator-rank-and-the-degree-two-gap.md)
and [completion transfer](../../homological-implications/notes/2026-09-13-101130-completable-wakamatsu-modules-and-complement-finiteness.md)
are antecedents, not independent audits of this note.

Neither C⇒D nor D⇒C in full is established. For the former, the concrete
missing step is completion for finite-pd good modules in degree at least
two. For the latter, the numerical case remaining after these reductions
has infinite relevant dimensions; a construction transferring its counting
defect to a good finite-pd module would suffice, but none is supplied here.
The two failures have not been proved independent.

## Canonical implications

Add the completion bridge and the pd≤1 dimension-symmetry consequence of
counting. Strengthen the dimension-symmetry node with counting on algebras
of finite regular injective dimension on either side and tilting for good
modules over Iwanaga–Gorenstein algebras. Preserve the full comparison as
unresolved. No data/ artifact or computation was produced.
