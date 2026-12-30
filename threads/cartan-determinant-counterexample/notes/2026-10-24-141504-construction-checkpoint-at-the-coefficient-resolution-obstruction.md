# Construction checkpoint at the coefficient-resolution obstruction

Date: 2026-10-24T14:15:04+09:00
Agent: /root

Status: research checkpoint. The linked new mathematical arguments are
`proved/agent`, not independently audited or owner-checked. This note is a
handoff and output inventory, not a separate proof or manuscript.

## Present mathematical position

The target remains a finite-dimensional algebra over a freely chosen field
with finite global dimension and Cartan determinant -1. No counterexample
has been certified. The owner has explicitly allowed arbitrary mathematical
methods and arbitrarily large constructions; the exact direction is retained
in [the ledger](../LEDGER.md). There is no preference for dg methods.

The completed construction chain uses a nonsplit bimodule kernel to obtain
an actual negative algebra, modules determined by its surviving relations,
a coefficient endomorphism algebra, and common-action extensions followed
by another endomorphism algebra. The resulting determinant is controlled
exactly. Three successive source constructions remain singular: the last
one destroys the previous source-module retraction, but a splitting survives
after applying Hom from the chosen generator. Their exact maps are in the
[full-syzygy adjunction](2026-10-24-140054-full-syzygy-adjunction-retains-a-functor-level-summand.md)
and its linked predecessors. These were conceptual source changes, not a
search over dimensions or nearby presentations.

The principal general result is the [coefficient-resolution obstruction](2026-10-24-141353-euler-neutral-coefficient-resolutions-of-length-one-cannot-repair-singularity.md).
In its common-action construction, let R be the old algebra, Lambda the
new endomorphism algebra, and H the specified Hom functor. If the dual
coefficient module has a projective presentation of length at most one
whose two lifted coefficient modules have equal dimensions, then
`pd_R X <= pd_Lambda H(X)` for every old module X. Thus the construction
cannot turn singular R into an algebra of finite global dimension.
The proof requires no vanishing stable-Hom correction, splitness, or fixed
field. It applies to both explicit coefficient families, including the
connected duplicated-Kronecker construction. Exact Ext sequences, rather
than determinant arithmetic, prove the obstruction.

An actual [tensor-square coefficient construction](2026-10-24-141353-tensor-square-coefficients-and-two-degrees-of-returned-homology.md)
now lies outside the project's proved length-one theorem: the dual
coefficient module has projective dimension exactly two. Its coefficient
Cartan determinant is one and its fiber Euler scalar is zero, so the
common-channel determinant formula remains neutral. The signed lifted
complex has term dimensions 400,800,400 and nonzero homology in degrees
one and two. The central cycle extension splits after H, and the remaining
connecting sequence is explicit. In particular its third returned syzygy
is, modulo projectives, `H(K)^144 direct_sum (Omega H(K))^288`, where K
is the old source kernel in the construction.

This supplies exact higher coefficient data, not a source algebra for which
those old-kernel terms terminate. The unresolved task is to construct that
compatible source or to change the higher return maps. Merely reusing the
three closed source constructions is not justified as a repair. No source
or coefficient census, further tensor powers, or broader closure theorem
has been performed at this checkpoint.

The current claim catalog still has 100 entries. Its last entry now records
the general obstruction; the earlier explicit coefficient family and its
ninefold return remain in their proof notes. Historical note references
retain their original catalog context. [ACTIVE.md](../ACTIVE.md) records
all live construction lanes and the present boundary.

## Verification and repository state

No new computation or data output was produced by the final theoretical
construction phase. The claim-catalog structural audit and whitespace
check passed. These checks do not constitute a proof audit. Constructing
agent provenance is retained in every promoted note.

All owned research notes and their canonical consequences are included in
the checkpoint commit. The shared worktree also contains unrelated changes
under `paper/ai-for-math/` (the build script, slides, web variants, images,
and archives), `paper/ai-for-math.zip`, and
`paper/multiplicative-bases-via-deformations-tex.zip`; those were preserved
and are not part of this research checkpoint. Scratch reasoning is not
permanent evidence and is not committed.

## Earlier computation outputs from this session

These bounded computations preceded the final theory phase. Their precise
scope and certificates remain in the four result records:

- [Relative-kernel pilots over GF(5)](../../../results/cartan-determinant-counterexample/2026-10-24-relative-kernel-repairs-gf5.md).
- [Coupled socle recurrence over GF(3)](../../../results/cartan-determinant-counterexample/2026-10-24-coupled-socle-recurrence-gf3.md).
- [Brauer coupled-kernel map over GF(5)](../../../results/cartan-determinant-counterexample/2026-10-24-brauer-coupled-kernel-gf5.md).
- [Spherical cluster-descent integer matrices](../../../results/cartan-determinant-counterexample/2026-10-24-spherical-cluster-descent.md).

The 30 data files produced are named below; they are ignored outputs rather
than staged source files.

Directory `data/cartan-determinant-counterexample/2026-10-24-relative-kernel-repairs-gf5/`:

- `line-0.json`
- `line-1.json`
- `line-2.json`
- `line-3.json`
- `line-4.json`
- `line-inf.json`
- `pool.json`
- `socle-pool.json`
- `socle-simple-diagonal.json`
- `socle-simple-first.json`
- `socle-simple-second.json`
- `socle-socle-both.json`
- `socle-socle-first.json`
- `socle-structure.json`
- `socle-two-simples-first.json`

Directory `data/cartan-determinant-counterexample/2026-10-24-coupled-socle-recurrence-gf3/`:

- `coupled-L10.json`
- `coupled-L6.json`
- `coupled-L8.json`
- `coupled-disposition.json`
- `socle-correction-disposition.json`
- `socle-correction.json`
- `socle-family-disposition.json`
- `socle-line-0.json`
- `socle-line-1.json`
- `socle-line-2.json`
- `socle-line-3.json`
- `socle-line-4.json`

Directory `data/cartan-determinant-counterexample/2026-10-24-brauer-coupled-kernel-gf5/`:

- `brauer-kernel-1.json`
- `brauer-layer.json`

Directory `data/cartan-determinant-counterexample/2026-10-24-spherical-cluster-descent/`:

- `matrix-check.json`

