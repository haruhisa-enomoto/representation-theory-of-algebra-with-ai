Date: 2026-07-17T07:53:45+09:00
Agent: codex
Type: handoff
Campaign: representation-directed-zero-flux
Strand: bounded-harmonic-zero-flux
Related strands: simple-injective-hammocks, mesh-reciprocity, weak-OP

# Representation-directed OP by bounded-harmonic zero flux: campaign mandate

## Owner authorization and independence

The owner authorized a sustained independent attempt to prove OP, or at least
weak OP, for representation-directed algebras, following codex's proposed
bounded-harmonic zero-flux mechanism.  Another agent is simultaneously pursuing
a different route; codex may read that work but does not coordinate the two
proof attempts or duplicate its target.  This campaign uses its own WIP marker,
notes, scratch space, and permanent artifact names.  Canonical synchronization
is deferred while the other route is live unless a correction requires it.

## Exact target

Let `A` be a basic representation-directed finite-dimensional algebra over an
algebraically closed field.  Prove

```text
R_Q(A;q)=R_S(A;q),
```

where the two polynomials count quotient-closed and submodule-closed additive
subcategories by the number of selected indecomposable modules.  A certified
counterexample also resolves the target.  If the graded zero-flux mechanism is
proved impossible after the prescribed adversarial tests, an unconditional
proof of weak OP `R_Q(A;1)=R_S(A;1)` is an owner-accepted fallback resolution;
bounded verification or an equivalent-strength restatement is not.

By claim 93, with `H_(X,Y)=dim Hom_A(X,Y)` and `K=H^(-1)`, the target is exactly
the inverse-positive complementary-basis reciprocity for the actual AR mesh
matrix `K` versus `K^T`.  The campaign does not re-prove the closure criterion.

## Stance and principal approach

Stance: **PROVE**, with counterexample checks used only to kill false
strengthenings.

The primary mechanism is the bounded-harmonic partition function of claim 109.
For a nonprojective `y`, `x=tau y`, and fixed middle data, its local transfer
matrices satisfy

```text
T_y^Q-(T_x^S)^T = z_y r_x^T-r_y z_x^T.
```

The right side is a rank-two boundary divergence.  The intended new theorem is
an adjointness-up-to-boundary (discrete Green) identity on complete AR radical
layers or complete simple-injective composition hammocks.  Its defect current
must telescope globally, with projective/injective end flux killed by the
Nakayama evaluation pairing.  The proof architecture is:

```text
local rank-two mesh divergence
  -> complete-hammock zero-flux theorem
  -> induction on the number of simple modules.
```

If graded current conservation fails for a structural `q`-dependent reason,
the same construction is specialized at `q=1` and pursued as the weak-OP
fallback.  No fallback is declared merely because the graded proof is hard.

## First discriminator and completion requirements

The first kill-or-continue control is the hereditary subspace `D4` packet.  A
successful `D4` construction must:

1. use the exact bounded-harmonic gate tensors, not a closure-state matching;
2. retain all three arms, every occurrence of the branching middle, and both
   projective/injective end walls in one aggregate contraction;
3. define the cut state spaces, pairing, current, and boundary terms
   canonically, without a chosen basis or finite matching;
4. preserve total selected cardinality, but not the already-refuted literal
   support or old-versus-hammock bidegree;
5. prove the scalar partition-function equality by an explicit telescoping or
   gauge identity, not by inserting the known equal profile; and
6. state which identities survive for a general complete composition hammock.

Failure on `D4` closes only the proposed zero-flux realization; the campaign
then pivots to a materially different route or to the justified weak
specialization.  Success on `D4` is not completion.  Campaign completion
requires the full hammock theorem, induction, and adversarial audit in the
stated representation-directed scope, or a certified counterexample.

## First-contact battery

The mechanism is tested against hereditary inward `A3`, hereditary subspace
`D4`, equioriented `A4`, the commutative square, crossing, lollipop and its
opposite, `loop_x2`, `A3` zigzag, and the nonpalindromic bowtie controls.  These
are mechanism tests, not a new positive census.  The exact `D4` test precedes
any general-theorem work.

## Binding exclusions and dead ends

- No indecomposable-count sieve, corank-five revival, or enlarged positive
  census.
- No pointwise Q/S bijection, support permutation, matching, or
  inclusion-preserving correspondence; claim 77 refutes such refinements.
- No automatic repair of the claims-114--115 filtered-bar route.  This campaign
  does not seek chain-level closure projectors, a reverse bar equivalence, or
  their partial-inverse composites.
- No unframed endpoint peeling: deletion recurrences retain the boundary
  column and cross-identity.
- No proof at the stronger abstract valid-translation-quiver scope unless the
  argument itself forces it.  Actual AR realizability, standardness, hammock
  evaluation, and simple-vertex deletion are intended hypotheses.
- No standard Ringel-duality or rejective-chain correspondence.  The canonical
  tilting-cotilting/characteristic-tilting coincidence is restricted to the
  already-covered Nakayama case, and chain statistics are chiral.
- A new transfer matrix is admissible only if its state, entries, contraction,
  and composition law are explicitly derived from the bounded-harmonic gates;
  renaming the missing cross-identity is not progress.

## Conventions

`A` is a basic finite-dimensional representation-finite `k`-algebra and all
modules are right modules; `n=|ind A|`. A subset `C` is quotient-closed when
`ind Fac(add C)=C`, using quotients of direct sums, not merely of individual
members; submodule closure is dual. Write
`R_Q(A;q)=sum_(C in L_Q)q^|C|`; duality gives
`R_S(A)=R_Q(A^op)`. Both lattices are convex geometries. ORT grades by the
missing set, `|C_w|=N-ell(w)`, whereas profiles grade by kept-set size.
`[k]_q`, `[k]!_q`, and `Gauss(a,b)` have their usual q-analogue meanings.
Memo numbers are multiply forked: cite filenames only. Dates in older campaign
filenames are opaque identifiers, not assertions about wall-clock order.

## Proposed ledger changes

- At the next safe synchronization, record the owner-authorized independent
  zero-flux campaign and its exact target, first discriminator, and exclusions.
- Do not change a mathematical claim until a proved identity, certified
  obstruction, counterexample, or full resolution is obtained.
