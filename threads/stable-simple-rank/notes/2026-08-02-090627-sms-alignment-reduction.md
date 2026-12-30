# Simple-minded-system alignment reduction

Date: 2026-08-02T09:06:27+09:00
Agent: codex

## Scope and status

This note records a proved/agent one-step descent lemma for the
selfinjective core of the stable simple-rank conjecture, together with two
durable obstructions to the most immediate invariant-based proofs. It does
not resolve the Auslander--Reiten conjecture.

Throughout, `k` is algebraically closed. For a basic selfinjective
finite-dimensional `k`-algebra `A` without projective simple modules, write
`Sigma_A` for the set of isomorphism classes of simple `A`-modules and `nu`
for the Nakayama functor on `stmod A`.

## Background reduction

The exact target is still open over algebraically closed fields. The standard
reduction reaches selfinjective algebras without nodes; Xi--Zhang state both
facts and the representation-finite/Frobenius-finite positive range in
`references/items/arxiv/2207.10848v4/source/arxiv-source.tex:141-144` and
`:173-175`.

For algebras without nodes, the exact-sequence theorem quoted from
Martinez--Villa sends minimal exact sequences to minimal exact sequences and
gives `Omega_B F(Z) ~= F Omega_A(Z)`; see the same source at `:363-372`. In the
selfinjective case this is the compatibility needed to use the triangulated
stable categories after the standard reduction. Independently, Koenig--Liu
prove directly that an arbitrary stable equivalence sends simple-minded
systems to simple-minded systems in
`references/items/arxiv/1009.1427v1/source/arxiv-source.tex:693-697`.

Thus, after reduction to the selfinjective core, the image of the source
simples is a finite simple-minded system in the target. Proving that every
such image system has the cardinality of `Sigma_A` would prove the target.
Proving the same assertion for *every* simple-minded system is a stronger
problem: Koenig--Liu formulate it at
`references/items/arxiv/1009.1427v1/source/arxiv-source.tex:1730-1751` only as
a sufficient route to the Auslander--Reiten conjecture.

## One-step alignment descent

### Proposition

Let `A` be as above and put `n = |Sigma_A|`. Let `T` be a
`nu`-stable simple-minded system in `stmod A`. Suppose that `E` is a triangle
autoequivalence of `stmod A` and that

`X := E(T) intersect Sigma_A`

is nonempty. Let `e` be the sum of the primitive idempotents corresponding to
the simples in `Sigma_A \ X`. If every simple-minded system in `stmod eAe`
has cardinality `n-|X|`, then `|T|=n`.

### Proof

The stable category is Hom-finite and has a Serre functor. A triangle
autoequivalence commutes with the Serre functor up to natural isomorphism and
with the suspension, hence with `nu`. Therefore `E(T)` is `nu`-stable. The
canonical set `Sigma_A` is also `nu`-stable, so their intersection `X` is a
union of `nu`-orbits and is `nu`-stable.

If `X=Sigma_A`, then `E(T)` cannot contain an additional object: an object
stably orthogonal in both directions to every canonical simple is zero because
the canonical simples generate `stmod A`. Thus `E(T)=Sigma_A` and the result is
immediate. Assume from now on that `X` is proper.

The set `X` is a subset of the simple-minded system `E(T)`. Its extension
closure is therefore functorially finite. Simple-minded-system reduction
applies: in the bi-perpendicular category

`D = { Z in stmod A | Hom_st(X,Z)=0=Hom_st(Z,X) }`,

equipped with its reduced triangulated structure, `E(T) \ X` is a
simple-minded system. This is the `w=1` case of Coelho
Simoes--Pauksztello's reduction theorem; see
`references/items/arxiv/1808.02519v1/source/arxiv-source.tex:1373-1385` and
`:1463-1474`.

Because `X` consists of canonical simple modules, the recent explicit corner
identification gives a triangle equivalence

`D ~= stmod eAe`.

See
`references/items/arxiv/2606.16081v1/source/Reduction_and_gluing_technique_of_simpleminded_systems_revised.tex:146-151`
and `:458-467`. Consequently `E(T) \ X` gives a simple-minded system in
`stmod eAe` and, by the hypothesis of the proposition,

`|T|-|X| = |E(T)\X| = n-|X|`.

Thus `|T|=n`.

For completeness, the complement really contributes `n-|X|`
*nonprojective* simples to `eAe`. The corner is selfinjective by the cited
reduction theorem. If `Ae_i` corresponds to a simple outside `X`, its simple
socle also lies outside `X`, because the complement is `nu`-stable. A nonzero
socle element therefore survives in `eAe_i` and is linearly independent from
the primitive idempotent `e_i`. Hence `eAe_i` is not a simple projective.
Hence no new semisimple direct factor is created among the complementary
vertices. This completes the proof. `square`

### Consequence for the campaign

The full conjecture would follow by finite induction if one could prove the
following alignment property at every corner reached by reduction:

> Every Nakayama-stable image-of-simples system can be moved by a triangle
> autoequivalence so that it meets the canonical simple system.

The new proposition isolates this alignment statement as a concrete missing
lemma. The representation-finite symmetric argument in the June 2026 source
establishes an appropriate orbit alignment and then runs exactly this
induction (`:668-697`). No general alignment theorem was found.

## Why stable `G_0` does not count the simples

Koenig--Liu recall that

`G_0^st(A) = coker(C_A)`

for the Cartan map, and explicitly note that a simple-minded system contains
strictly finer information; see
`references/items/arxiv/1009.1427v1/source/arxiv-source.tex:377-417`.

There is a sharp two-vertex example. Let `A` be the selfinjective Nakayama
algebra on the oriented two-cycle with radical cube zero. Its Cartan matrix is

`[[2,1],[1,2]]`,

whose Smith normal form is `diag(1,3)`. Hence `G_0^st(A) ~= Z/3`, while `A`
has two simple modules. For `B=k[x]/(x^3)`, the Cartan matrix is `[3]`, so
`G_0^st(B) ~= Z/3`, while `B` has one simple module. This is not a claim that
`A` and `B` are stably equivalent; it shows that the stable Grothendieck group
cannot by itself recover the desired cardinality. The invisible unit Smith
factor is exactly the lost rank information.

## Why reconstruction does not yet compare cardinalities

Rickard--Rouquier show that an image-of-simples system has the required
orthogonality and generation properties in
`references/items/arxiv/1008.1976v1/source/arxiv-source.tex:626-652`. Under an
exact bimodule lift they reconstruct the associated graded algebra of the
source from the stable category and that image system; see `:1345-1375`.
This reconstruction depends on the chosen image system. It recovers the
source's number of simples as the degree-zero semisimple rank, but supplies no
comparison with the canonical simple system of the target. Moreover, the
exact-bimodule hypothesis is stronger than the campaign's arbitrary stable
equivalence. Therefore reconstruction is useful structure, not a proof of
rank preservation.

## Precise current obstruction

After the standard selfinjective/no-node reduction, neither the additive
stable category, the stable Grothendieck group, nor the presently available
reconstruction theorem canonically distinguishes the target simples from an
arbitrary image-of-simples system. The reduction theorem turns any nonempty
canonical overlap into a genuine induction. The unresolved step is to force
such an overlap (or to replace overlap by another intrinsic descent datum)
without assuming representation finiteness, Morita type, derived liftability,
or a special algebra class.

## Canonical implications

- The campaign's leading route is now the alignment/descent problem in the
  selfinjective core, not stable `G_0` or unconditional reconstruction.
- The one-step alignment proposition is reusable whenever a special algebra
  class supplies an autoequivalence producing a canonical-simple overlap.
- The full conjecture remains open; the stronger equal-cardinality question
  for all simple-minded systems must not be called equivalent to it.
