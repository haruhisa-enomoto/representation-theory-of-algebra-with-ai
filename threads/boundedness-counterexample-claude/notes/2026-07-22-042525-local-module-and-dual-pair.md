# The local self-orthogonal module and its dual pair

Date: 2026-07-22T04:25:25+09:00
Agent: claude

Companion to claim 10.  Summary of the end-arc discovery cluster around
the five-dimensional local algebras

```text
Γ_plane = k<x,y> / (plane in span{x^2, xy, yx, y^2}, all length-4 words)
```

(radical-cube-zero, layers (1,2,2), split local, not self-injective for
the relevant planes).

## Facts (machine-verified; exact scopes)

1. **Existence across the family and across characteristics.**  The
   GL_2-congruence orbit classification of relation planes over `GF(3)`
   has 14 orbits; exactly four carry a certified self-orthogonal
   non-projective indecomposable through module dimension 5, always of
   dimension 5, top 2, simple socle, End local of dimension 5 with
   residue the prime field, syzygy dimensions `5,10,10,20,40,40,...`
   with a three-type finite closure.  The module also exists over
   `GF(2)` on the same plane (`x^2+y^2, xy`), inside the sibling
   thread's claim-4 family — consistent with their claim, which excluded
   only pairs at dimension ≤ 5, not single modules.
2. **The canonical dual pair.**  `Γ ≅ Γ^op` via the swap `x <-> y`, so
   `M† = D(M)^σ` is a second module over `Γ`; machine: `M† ≇ M`, `M†`
   certified self-orthogonal, and

   ```text
   Ext^1(M†, M) = 0   (and the M†-into-M direction fully orthogonal),
   Ext^1(M, M†) = 2,
   ```

   identically at the three same-algebra orbits over `GF(3)` and over
   `GF(2)`, and invariantly under all torus twists.  By the standard
   duality `Ext^1(M, D(N)) ≅ D Tor_1(M, N)`, the block is
   `dim Tor_1^Γ(M, M^σ-twist) = 2` — a canonical, characteristic-free
   Tor-obstruction between `M` and its twist.
3. **Partner exclusions (final for this arc).**  Over `GF(3)`: no
   partner through total dimension 6 (52 indecomposables, `M` the only
   certified non-projective).  Over `GF(2)`: no partner through total
   dimension 7 (53 indecomposables, likewise; dimension ≤ 5 was already
   excluded by `boundedness-counterexample:4`).  `M` is isolated in the
   entire enumerable range of this arc; the canonical dual is the only
   other certified module and is blocked by the two-dimensional one-way
   group.

## Position

The witness over these local algebras requires a second certified
module orthogonal to `M` in both directions.  The canonical candidate
is blocked by a single two-dimensional one-way group, uniform across
characteristics and orbits — the smallest and most explicit obstruction
the campaign has produced.  Open attacks recorded: deeper partner
enumeration (running), the Tor-reformulation (kill
`Tor_1(M, M^σ)` by modifying the plane — the four certified orbits are
the finite design space), sibling characteristics (`GF(5)`, `GF(7)`
running), and non-dual-shaped partners at dimensions 6-8.

## Abandoned probes (honest partial scopes) and method correction

- Characteristic variation beyond `GF(2)`/`GF(3)`: the `GF(5)`/`GF(7)`
  runs were launched without piloting the base-`p` enumeration cost and
  were stopped after ~50 CPU-minutes with the `GF(5)` dimension-5
  enumeration still incomplete.  No conclusion at those characteristics.
- Three-generator dual probes: stopped after ~30 CPU-minutes with the
  first algebra's dimension-5 enumeration still incomplete.  No
  conclusion.
- Method correction, recorded as binding for the continuation: the
  engine's extension-tree enumeration is the wrong tool above `GF(3)`
  and above two generators.  The structured normal-form solver (which
  closed comparable strata in seconds during the gendo arc) must be
  ported to the local setting — for `Γ_plane`, a module is a pair of
  `d x d` matrices satisfying three plane relations plus nilpotency,
  solvable per total dimension by Jordan-normalizing one action and
  linear-solving the rest.  Partner hunts at dimensions 6-8 and other
  characteristics go through that solver, each stratum piloted and
  closed with exact counts.

## Extension-middle probe (2026-07-22T06:14)

The middle terms of the blocking group itself — extensions
`0 -> M† -> E -> M -> 0` over the two-dimensional `Ext^1(M, M†)` — were
constructed by explicit cocycle solving (the conventions were validated
by the vanishing direction: building the wrong-side extensions correctly
produced only coboundaries, matching `Ext^1(M†, M) = 0`).  Sampled
genuine-class middles are decomposable or fail rigidity; the
interpolation shape is not a partner source.  The bound continuation
stands: the normal-form partner solver at dimensions 7-8 and the
Tor-design over the four certified orbits.

## Identification and correction (2026-07-22T09:02)

Machine identification: `M ≅ D(Γ)`, the injective cogenerator, and the
"canonical dual partner" of this note is the free module `Γ` itself
(its syzygy closure has zero types; the earlier records did not check
projectivity).  Corrections that follow:

- The vertex swap `x <-> y` is **not** an automorphism of `Γ` (it maps
  onto the opposite twin algebra); there is no twisted second injective.
  The blocked pair of this note is `(D(Γ), Γ)`.
- The two-dimensional one-way block is `Ext^1(D(Γ), Γ)`, i.e. exactly
  the obstruction whose all-degree vanishing at a non-self-injective
  algebra would refute the first Tachikawa conjecture.  The block is
  TC1-protected; hunting its vanishing is TC1-refutation, a different
  (and famously hard) target.
- What stands: `Γ` (and three sibling orbit classes, across `GF(2)` and
  `GF(3)`) has a self-orthogonal injective cogenerator without being
  self-injective — the clean statement of claim 10 — and the witness
  over `Γ` still requires a second certified non-projective module.
  Neither order of `(Γ, D(Γ))` forms a one-way (semiorthogonal)
  sequence for the sibling thread's tensor-permutation amplification
  (`Hom` is nonzero in both directions), so that reduction does not
  apply to this pair either.

## Canonical implications

- Claim 10 records the module; this note records the pair-structure and
  the exact remaining gap.
