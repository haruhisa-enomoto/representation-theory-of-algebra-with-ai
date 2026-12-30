# Campaign: Cartan determinant counterexample

Status: active
Started: 2026-07-23T01:24:14+09:00
History: resumed 2026-07-23T06:04:24+09:00, paused 2026-07-26, and resumed
2026-08-09 by owner direction; paused 2026-08-24; resumed 2026-10-24 for
construction and computational engineering

## Current scope, 2026-12-29

Owner direction (2026-12-29, extending the base): “You can assume over any comm artinian base ring case if it is suitable”

Interpretation (agent): the [shared mandate](../cartan-determinant-proof/CAMPAIGN.md)
now includes ordinary algebras finite over a commutative Artinian ring,
including mixed characteristic.

## December 12 scope

Owner direction (2026-12-12, allowing either outcome): “Settle Cartan determinant conjecture. You can assume any field assumption like proof for k=F_2 or counterexample for k=C(t) etc.”

Interpretation (agent): the counterexample mandate below is one route to
the [shared target](../cartan-determinant-proof/CAMPAIGN.md).
The October restriction against pursuing a proof no longer applies.

## Construction mandate, 2026-10-24

Owner direction (pivoting from the proof campaign): “Okay then I want you to pursue counterexample route. Let's do lots of engineering like OpenAI ARC or FDC refutations so that we can construct counterexample in nice way. Set goal by yourself and then proceed in the opposite direction!”

Interpretation (agent): construct and certify an explicit finite-dimensional
algebra of finite global dimension and Cartan determinant `-1`. No field,
rank, dimension, or presentation is fixed. Use structural constructions and
exact computational engineering, including lessons from ARC/FDC mechanisms
when their hypotheses actually transfer. Keep actual finite global dimension
as a separate certification obligation. The older allocations below supply
methods and resource discipline; they do not require returning to a binary
rank-two sweep or to a proof-first program. Independent mathematical audits
remain deferred under standing research conventions; required computational certificates
remain part of the target.

### Theoretical construction chains, clarified later on 2026-10-24

Owner direction (after the first relation and module-repair pilots):
“Just advice or my feelings: by looking at OpenAI refutation, it is important to do a kind of "take this algebra, do this operation, take this module, then End, then take dg, take bimodule, construct trinagular algebra, take this module, etc" lots of piles of engeneering constructions seem to be reasonable, rather than "construct this candidate algebra by this construction, then check it is counterexample or not". The former strategy is strategical and mathematical and conceptual, and since dimension is not concern, we are very happy to find counterexample at 10^10^10^10^10 dim algebras. So instead of continuing smaller rank smaller dimension searching, I want you to do for these theoretical constructions.”

Owner direction (subsequent explanation of the size preference):
“Just remark: I am saying this because the original ARC counterexample has very huge dimension like 10^35, and our smallest algebra we can find is even 5k / 7k / 10k dim with 8 or so simples, so we should expect that easy counterexample will not be found for small rank small dim hunting.”

Interpretation (agent): theoretical chains of constructions are the main
attack. The construction may pass through modules, dg categories, bimodules,
triangular algebras, and endomorphism algebras, adding as many stages and
objects as needed. Carry exact input/output hypotheses, Cartan or Euler data,
and homological control at every stage. Neither dimension nor number of
simples is an optimization objective. Do not continue small candidate-and-check
families as the default strategy. Computations remain useful for a specific
step in an articulated construction; preserve completed experiments without
expanding their searches. This refines the method, not the counterexample
target or its certification standard.

### Freedom of mathematical method

Owner direction (2026-10-24, clarifying method freedom within the CDC counterexample campaign):
“DG is just one example of tool, e.g. you are free like using dg, a_infinity, derived, singular, infinity-cat, etc, any method. Do not stick to dg only because I included the word "dg". You can freely choose you any methods in any math area.”

Interpretation (agent): no mathematical framework or area is preferred or required. Choose and change methods according to their concrete value toward the CDC counterexample. The listed tools are examples, not an exhaustive menu. The target and its certification standard remain unchanged.

## Exact target

Exhibit an algebra `A` finite over a commutative Artinian ring such that

```text
gldim(A) < infinity  and  det C(A) != 1,
```

where the columns of the Cartan matrix `C(A)` record the composition
multiplicities of the indecomposable projective left `A`-modules.  Such an
algebra is a counterexample to the Cartan determinant conjecture.

The ordering of the simple modules is used simultaneously for rows and
projective columns, so the determinant is independent of that ordering.

## Scope and authority

The owner resumed the search on 2026-07-23.  Structural proofs that materially
prune broad live regions are in scope and useful in their own right, while the
primary objective remains an explicit counterexample.  Do not replace the
counterexample search by an attempt at the full conjecture or by arbitrarily
narrow positive-class projects.

- Any field, dimension, number of simple modules, or finite presentation is in
  scope.  A split basic algebra is preferred for a transparent certificate but
  is not required.
- Literature search, exact theoretical constructions, and finite searches in
  explicit strata are authorized.
- Algebra, module, and resolution computations use the repository's selected
  source-faithful QPA engine through its Python binding by default. Original
  GAP/QPA is the reference oracle or fallback under the current session
  contract.
- Scratch work may explore candidates, but a bounded computation has only its
  stated field and finite scope.
- The campaign does not authorize paper editing or publication claims.
- The resumed construction search is not restricted to rank two.  Rank,
  field, number of auxiliary categorical objects, and the form of the
  pathological input are selected for their value toward the exact target.
- Prefer theoretical compilers which prove finite global dimension and the
  Cartan determinant from categorical structure.  Computation may discover,
  solve, or independently verify finite data, but the interrupted binary
  rank-two dimension sweep is not the default foreground route.

## Earlier strategy and reusable search discipline

Owner update, 2026-07-23: use a counterexample-first hybrid strategy rather
than requiring arbitrary-field closure of every cell before advancing.

Owner update, 2026-07-24: make bounded global dimension a primary discovery
axis.  Begin with `gldim <= 3`, the first universally open bound, and search
successive finite boxes rather than requiring a proof of infinite global
dimension for every discarded algebra.

Owner update, 2026-07-26: let the autonomous runner own routine progression
through finite boxes.  Foreground agent work should concentrate on
all-dimensional or all-class structure that the runner cannot establish:
minimal-counterexample theory, automatic exclusions, broad rank/global-
dimension impossibility, and constructive constraints.  Computation remains
useful for falsification and pattern discovery; manual dimension/profile
progression is no longer the default foreground task.

Owner update, 2026-08-09: resume the full campaign through a theoretical
construction attack inspired by pathology--realization compilers, without a
rank-two restriction.  Seek a pathology visible to the integral Euler lattice
and an ordinary finite-global-dimension realization.  Phantom, folding,
geometric, dg, `A_infinity`, tilting-heart, and noncommutative-resolution
methods are all permitted, but a singular or periodic realization with
infinite global dimension is not the target.

- The earlier finite-field lane starts with `GF(2)`, where subspace and orbit
  enumeration are cheapest; a certified witness over any finite field
  completes the campaign. It is a supporting option under the current
  construction mandate, not a fixed field or compulsory foreground lane.
- For a fixed field, algebra stratum, and bound `G`, use the existing
  layer/profile/orbit compression and resolve all simples only far enough to
  decide `gldim <= G`.  If every simple terminates by degree `G`, verify the
  resulting counterexample.  If some minimal `(G+1)`-st syzygy is nonzero,
  record only `gldim > G` and defer that algebra to a later bound; no
  infinite-projective-dimension proof is required to advance.
- Maintain the finite search frontier in both algebra size and global-dimension
  bound.  Reuse stored presentations and resolution prefixes when increasing
  `G`, and choose between the next dimension and the next bound by a measured
  pilot rather than exhausting either axis first.
- Treat a negative `GF(2)` census literally. It does not exclude `GF(3)`,
  extension fields, other characteristics, or characteristic zero.  A bounded
  result also has only its stated `G`: `gldim > G` does not mean infinite
  global dimension.
- Pursue an arbitrary-field proof when a short uniform mechanism is already
  visible, when it removes a broad family across fields, or when the proof is
  close to completion.  Likewise retain cheap gradings, syzygy recurrences,
  and other permanent exclusions.  Do not spend substantial time proving an
  entire residual class has infinite global dimension merely to advance a
  bounded discovery box.
- After an exact `GF(2)` census of a current low-dimensional target finds no
  witness within the current bound, compare the next algebra-size pilot with
  increasing `G`; continue targeted tests over `GF(3)` and, where pencil
  factorization requires it, `GF(4)`.
- Use finite computations to discover candidates and recurrent modules;
  preserve the distinction between a terminating finite-global-dimension
  certificate, a certified lower bound on projective dimension, an
  infinite-projective-dimension certificate, and unresolved growth.

## Completion standard

The campaign is complete only when one explicit algebra satisfies both
conditions in the exact target and the evidence is checkable.  A computational
witness must have all three canonical counterexample artifacts required by
`docs/COMPUTATIONS.md`:

1. a concise mathematical note stating the algebra and the refutation;
2. a machine-readable certificate under `data/cartan-determinant-counterexample/`;
3. a small verification program under
   `experiments/cartan-determinant-counterexample/` or `lib/`.

The verifier must independently check the presentation, the Cartan matrix and
its determinant, and finite global dimension (for example by certified finite
projective resolutions of all simple modules).  A candidate, a finite negative
search, a narrower theorem, or an equivalent reformulation is progress rather
than completion.

## Return conditions

Return unresolved only with the strongest reliable boundary, the exact
remaining obstruction, and the next credible attack.  Return earlier for owner
direction if a proposed step would require a material expansion beyond this
finite-dimensional-algebra target or authority not already granted.  Otherwise
continue while an in-scope route has worthwhile expected value.
