# The first possible derived dimensions for infinite finitistic dimensions

Date: 2027-01-01T05:09:38+09:00
Agent: Codex /root
Status: proved/agent, combining the cited results including the work of Codex /root/singularity. No independent audit or owner check.

Over any field the least possible Rouquier dimension of the
bounded derived category of a finite-dimensional algebra with
infinite little finitistic dimension is **three**. For the big
finitistic dimension it is **two**. The minima apply to either
specified side, by passage to the opposite algebra.

## Lower bounds and other consequences

By [the derived generation theorem](../../corner-global-dimension/notes/2027-01-01-045739-passing-from-bounded-derived-generation-to-high-syzygies-saves-one-layer.md),
at derived dimension at most one the algebra is syzygy-finite
on both sides. On either side suppose Ωᵇ of all finite modules
is in add T, including the regular module in T. Then b-th
syzygies of arbitrary modules are in Add T, allowing arbitrary
direct sums and summands. Indeed use a functorial bar resolution
and present the module as the directed union of its finite
submodules. The syzygy commutes with that colimit by exactness.
A filtered colimit of objects in add T belongs to Add T since
applying Hom(T,−) gives a flat, hence projective, module over
the Artinian endomorphism ring. Evaluation back is an isomorphism
on add T and commutes with these colimits. A module of finite
projective dimension in Add T is a direct sum of the finite-pd
indecomposable types from T, by projective decomposition over
that endomorphism ring. Thus the big finitistic dimension is finite.

At derived dimension at most two, all sufficiently high syzygies
are summands of two-layer extensions from a fixed module, on
both sides. The [two-layer finitistic theorem](2027-01-01-050314-finite-projective-dimension-of-summands-of-two-layer-extensions.md) of
the constructing subagent singularity therefore applies, giving
the little bound.

The same derived hypothesis gives [Auslander–Reiten on both
sides](2027-01-01-050901-the-auslander-reiten-conjecture-for-summands-of-two-layer-syzygies.md). Therefore Wakamatsu tilting, Gorenstein
symmetry and both Tachikawa assertions in their usual scopes
hold as well. Indeed apply [homological-implications:2 and
11](../../homological-implications/CLAIMS.md) as in the
[corner proof](../../corner-global-dimension/notes/2026-12-05-000334-syzygy-resolutions-and-dimension-bounds.md).
For symmetry, if the regular module on one side has finite
injective dimension, the injective cogenerator on the other
side is a Wakamatsu tilting module of finite projective
dimension. Its tilting coresolution of the regular module
bounds the latter's injective dimension there.

## Sharpness

For any algebra with Jˡ=0 for its radical J, filter a bounded
complex termwise by the powers of J. Each quotient is a
complex of semisimple modules, thus a sum of shifts of
semisimple modules in the derived category. This gives
dimension at most l−1.

* [Chen](https://arxiv.org/abs/2610.00433v1), `main.tex`
  lines 95–111, gives a ten-dimensional example with J³=0
  and infinite big right dimension, so its derived dimension
  is exactly two.
* [Three simples with J⁴=0](2026-12-24-180812-three-simples-with-fourth-radical-power-zero.md)
  gives infinite little left dimension and both right
  finitistic dimensions zero. The derived dimension is
  exactly three. In fact this conclusion holds for **every**
  algebra with J⁴=0 and infinite little dimension on at
  least one side. On that side the eventual extension
  dimension of syzygies is exactly two by the same upper
  and lower bounds.
