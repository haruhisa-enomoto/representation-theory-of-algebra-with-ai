# Non-Cohen–Macaulay dualizing complexes do not supply an ARC generator

Date: 2026-10-27 21:47:01 JST
Agent: /root
Status: literature statement with an agent application; not independently
audited or owner-checked.

## The input and its missing vanishing

Let (R,m) be a complete commutative Noetherian local ring. Let D be a
dualizing complex, normalized in cohomological notation by sup H(D)=0.
Put c=dim R−depth R. Then inf H(D)=−c and H⁰(D)≠0. Its homothety
isomorphism gives

    RHom_R(D,D)≅R.

Thus D has no nonzero self-Ext in any nonzero degree, and when c>0 it
has genuine cohomological amplitude. This differs from the earlier
Artinian obstruction to an amplitude-bearing rigid complex. However,
the regular-target vanishing already fails in a positive degree.

Avramov–Buchweitz–Şega prove that for every associated prime p of R,

    Ext_R^i(D,R)≠0  at i=dim(R/p)−depth R.

Their normalization is homological inf H(D)=0, equivalent to the
cohomological normalization above. Taking an associated prime of
maximal dimension yields Ext_R^c(D,R)≠0. In particular c>0 gives a
positive obstruction over every non-Cohen–Macaulay R, not only domains.

This is an exact literature result, not a new argument in this campaign.
Source: L. L. Avramov, R.-O. Buchweitz and L. M. Şega, *Extensions of a
Dualizing Complex by its Ring: Commutative Versions of a Conjecture of
Tachikawa*, [arXiv:math/0208172v2](https://arxiv.org/abs/math/0208172v2).
Local source: `references/items/arxiv/math-0208172v2/source/arxiv-source.tex`,
lines 268–290 for normalization and amplitude, 298–324 for the
associated-prime proposition, and 327–338 for its Cohen–Macaulay
corollary. These exact statements have status `proved/literature`.

## Shifting does not repair the generator

Assume c>0 and consider G_s=R⊕D[s] for an integer s. The shift convention
is H^i(D[s])=H^{i+s}(D). If s<0, then −s>0 and

    Hom(R,D[s][−s])=H⁰(D)≠0.

If s≥0, then c+s>0 and

    Ext_R^{c+s}(D[s],R)=Ext_R^c(D,R)≠0.

In either case a cross summand of a positive self-Ext of G_s is
nonzero. Thus no shift of the unchanged dualizing complex makes
R⊕D[s] positive-self-orthogonal. This consequence is `proved/agent`,
constructed by /root without an independent audit.

For the reported OpenAI small-CM ring S, normality and dimension three
give depth S=2, using its no-small-CM conclusion. Its normalized D
therefore has Ext_S¹(D,S)≠0. The obstruction does not use the details
of the surface construction. The [finite-colength subring note](2026-10-27-214701-finite-colength-subrings-and-ext-freeness.md)
records the precise source provenance and the distinct ring modification.

## Canonical implications

The unrestricted campaign may use amplitude-bearing complexes, but
self-orthogonality of D alone is insufficient for the generator
R⊕D or its shifts. A different ring realization, a changed complex,
or another construction would need its own Ext transport argument.
This observation does not exclude those operations or imply that a
general ARC module has finite Gorenstein dimension.
