# Simple-free higher syzygies

Date: 2026-07-29T01:36:40+09:00

Agent: codex

Status: proved/agent; exact `GF(2)` presentation-cover leverage verified
computationally

> Correction (2026-07-29): the simple-free higher-syzygy theorem and its
> consequences for genuinely minimal relation blocks remain valid. The
> recorded P25 and D20/P20 higher-degree filtered-family pruning counts do
> not: their inputs used the false terminal-flat minimality transfer and are
> withdrawn. See
> [`2026-07-29-172959-filtered-minimality-correction.md`](2026-07-29-172959-filtered-minimality-correction.md).

## Theorem

Let `A` be a nonsemisimple finite-dimensional split-basic algebra with
exactly two simple modules and finite global dimension `g`. Work on either
module side and take syzygies using minimal projective covers. For every
finitely generated module `N` and every `n>=2`, a nonzero `Omega^n(N)` has no
simple direct summand.

No determinant, looplessness, or coefficient-field hypothesis is needed.

## Proof

Claim 44 gives, on each module side, that the projective dimensions of the two
simple modules are exactly `{g,g-1}`. In particular, every simple has
projective dimension at least `g-1`.

Put `d=pd N<=g`. If `Omega^n(N)` is nonzero in a minimal resolution, then

```text
pd Omega^n(N)=d-n<=g-2.
```

If a simple `S` were a direct summand, monotonicity of projective dimension
under direct summands would give

```text
pd S<=pd Omega^n(N)<=g-2,
```

contradicting Claim 44. The cases `Omega^n(N)=0` and `g=1` are vacuous. For
`g=2`, a nonzero second syzygy may be projective, but neither simple is
projective because their projective dimensions are `{2,1}`. The argument for
the opposite module side is identical.

The result is sharp in degree: the argument does not exclude a simple of
projective dimension `g-1` from `Omega(N)`.

## Numerical and presentation consequences

For `K_s=Omega^2(S_s)`, none of the four possible summands `S_j | K_s`
can occur. Consequently every Claim-43 absence inequality is unconditional:

```text
beta_(s,j) <= kappa(s,j),

beta_(s,j)+a_j beta_(s,1-j)
  <= a_j dim(K_s e_(1-j))
```

for all `s,j in {0,1}`, on both module sides. The former cross selector is
obsolete.

More generally, if `M=Omega^n(N)` with `n>=2`, if
`t_j=[top M:S_j]`, and if `D_j=dim M e_j`, then simple-freeness gives the
radical-landing inequalities

```text
t_j+a_j t_(1-j)<=a_j D_(1-j)
```

at both vertices.

A positive block in Claim 43's relation-valuation certificate proves that
some `S_j` is a direct summand of some `Omega^2(S_s)`. One positive block
therefore contradicts finite global dimension; a loop or same-side directed
cycle is no longer required. The same conclusion applies to Claim 42's exact
minimal-relation socle certificate. Right and left certificates remain
separate valid calculations, but no edges need to be combined. Existing
cycle flags remain useful diagnostics only.

The conclusion retains the hypotheses of the underlying block certificate:
the relation section must be minimal and filtration-adapted, a partial flag
uses its exact known counts and zero lower bounds later, and the terminal-flat
criterion retains its profile-mismatch-or-infinite-global-dimension
disjunction.

## Exact D20/P20 leverage

The exact source was

```text
data/cartan-determinant-counterexample/
  rank-two-dimension20-p20-gf2-homogeneous.json
```

It is the complete 680-orbit binary homogeneous cover for the direct
`(3,2)` profile with radical layers

```text
(3,2); (2,3); (2,2); (1,2); (0,1).
```

The machine-readable any-edge census is

```text
data/cartan-determinant-counterexample/
  cartan-d20-p20-any-relation-edge-census.json
```

It is regenerated from every stored homogeneous signature by
[`presentation_census.py`](../../../experiments/cartan-determinant-counterexample/rank-two-simple-free-screens/presentation_census.py):

```bash
PYTHONPATH=. uv run python \
  experiments/cartan-determinant-counterexample/\
rank-two-simple-free-screens/presentation_census.py \
  --source data/cartan-determinant-counterexample/\
rank-two-dimension20-p20-gf2-homogeneous.json \
  --output data/cartan-determinant-counterexample/\
cartan-d20-p20-any-relation-edge-census.json
```

The former cycle rule closes no extendable parent and no terminal orbit. The
simple-free theorem closes 59 of 589 extendable penultimate parents, avoiding
177 representative child extensions and 49,329 raw extensions. Those parents
have exactly 150 terminal descendants; at the terminal stage the theorem
closes those 150 of 680 orbits before tail enumeration, covering 246,784 raw
tail assignments. Every new certificate has right edge `(1,0)` and left edge
`(0,1)`, with no cycle on either side.

The complete maintained pipeline was run with

```bash
tools/benchmark_cartan_hunt.sh optimized \
  --fixture d20-p20-complete --workers 1 \
  --output data/cartan-determinant-counterexample/\
cartan-hunt-d20-p20-simple-free-production.json
```

It remains complete and closed. The new relation-valuation stage handles the
150 orbits and 246,784 raw tails; universal `HH_0` then handles 520 orbits and
846,848 raw tails. The same 832 flat tails, 832 ideal classes, and 27 filtered
isomorphism classes remain. They close as 15 positive gradings, eight
quadratic top-socle certificates, three exact minimal-relation simple-summand
certificates, and one reduced-basis Saorín certificate, with no final QPA
residual. The internal pipeline took 6.507 seconds and exact serialized-source
validation brought the total to 17.857 seconds. This is an achievement count,
not a stable speed claim.

The computation used Python 3.12.11, `GF(2)`, right modules, left-to-right path
multiplication, Cartan rows as targets and columns as projective sources, and
the QPA Python binding to the qpa-rust port at
`d4ffd709c8bbe9e82be2413cd05c5d20c85aaf99`. The `qpa` preflight smoke
computation passed. Presentation artifacts use schema
`cartan-campaign-presentation-qpa-v12`.

On the complete P25 cover the stronger decision is count-identical to the old
one: 901 of 1,387 terminal orbits and seven of 493 extendable prefixes close.
Thus P25 is a regression control rather than a gain.

## Canonical implications

- Strengthen Claim 44 by simple-freeness of every nonzero minimal syzygy in
  degree at least two.
- Strengthen Claim 43 so all four Betti-capacity and radical-landing bounds
  are unconditional and any positive relation-valuation block closes.
- Strengthen Claim 42's rank-two finite-global-dimension specialization so
  any forced simple-summand edge closes.
- Route 1 removes the cross selectors, and presentation artifacts use schema
  v12 with simple-summand closure labels.
- The D20/P20 downstream fixture is now a completed short achievement and
  should be advanced naturally before the next Presentation/QPA timing study.
