# The pairing invariant: Prepend Lemma unconditional, stall refuted

Date: 2026-07-28T05:13:11+09:00
Agent: claude
Thread: op-invariance
Depends on:
`notes/2026-07-28-043018-prepend-lemma-fiber-bridge-all-heights.md`,
`notes/2026-07-28-034115-collision-persistence-closes-conjugated-collisions.md`
(Section 1: dominance criterion, B1/B2/B3).
Scratch: `probe_master_claim.py`, unfiltered `verify_prepend.py` runs.

Residue items 1 and 2 of the Prepend note (non-squarefree towers; the
`u = t` stall) are CLOSED, for every simply-laced graph, every height.
The tree/squarefree bookkeeping was never needed: one invariant does
all the exception work, and one root-system fact does all the
smallness work.

## 1. The pairing invariant

Notation as in the Prepend note: climb word `f_1 ... f_m` over `t`,
values `gamma_0 = alpha_t`, `gamma_i = gamma_{i-1} + alpha_{f_i}` all
small; datum chains `sigma^{(i)} = (f_{i+1} ... f_{j-1}).alpha_{f_j}`
(climb datum `j`) and `sigma_u^{(i)} = (f_{i+1} ... f_m).alpha_u`
(flat datum).  Since `gamma_{i-1} = f_i . gamma_i` and both chains
step by the same reflections, PAIRINGS WITH THE VALUE ARE CONSTANT:

```text
(gamma_i, sigma^{(i)})   = (gamma_{j-1}, alpha_{f_j}) = -1   for all i,
(gamma_i, sigma_u^{(i)}) = (T, alpha_u)               =  0   for all i.
```

Also `(alpha_{f_i}, gamma_i) = +1` for every climb letter.
Consequences, replacing every coefficient/tree argument:

- **Down-chain exceptions dead.**  `sigma^{(i)} = alpha_{f_i}` needs
  pairing `-1` with `gamma_i`, but `(gamma_i, alpha_{f_i}) = +1`
  (flat chain: `0 != +1`).  Hence no sign changes either: a negative
  `sigma^{(i-1)} = f_i.sigma^{(i)}` would need `sigma^{(i)} =
  alpha_{f_i}`.  All chain roots stay positive.
- **Up-chain stage roots are value shifts.**  `r_{gamma_i}(sigma^{(i)})
  = sigma^{(i)} + gamma_i` (climb) and `= sigma_u^{(i)}` (flat).  The
  climb chain ends at `gamma_j in P_{j-1}` and the flat chain at
  `alpha_u in P_m` exactly as before.  Exceptions `= alpha_{f_i}` are
  dead: the stage roots pair `+1` (climb) or `0` (flat) with the
  value, `alpha_{f_i}` pairs `-1`.
- **The `u = t` stall NEVER occurs.**  The stall was
  `sigma_u^{(i-1)} = gamma_i`; but `(gamma_{i-1}, sigma_u^{(i-1)}) = 0`
  while `(gamma_{i-1}, gamma_i) = 1`.

## 2. Lemma A: no two small roots are parallel

Call distinct norm-2 roots PARALLEL when their pairing is `2`
(difference is null and nonzero).  By the dominance criterion
(collision-persistence note, Section 1: distinct positive roots with
`(beta, gamma) >= 2` dominate), a parallel pair of positive roots
contains a dominating, hence non-small, member.  **Two distinct small
roots always pair `<= 1`.**  Probe: 25 graphs (census, claws, cycles,
`D/E` trees, affine `D~4/D~5/E~6`, `K_23`, `K_33`, a 6-vertex prism):
zero parallel pairs inside `Sigma`.

## 3. No burial steps: the master claim

Step `i` of a datum chain has pairing `(alpha_{f_i}, sigma^{(i)}) =
-(lambda_i, lambda_j)`, where `lambda_k = (f_1 ... f_{k-1}).alpha_{f_k}`
are the inversion roots of the climb word (telescoping
`(f_i...f_1)(f_1...f_{j-1}) = f_{i+1}...f_{j-1}`; flat datum: same
with `lambda_u = (f_1...f_m).alpha_u`).  **Claim: every step pairing
lies in `{0, +-1}`** — equivalently, the inversion roots of a climb
word with small values are pairwise non-parallel.  Proof:

- **`+2` steps.**  `sigma^{(i)} = alpha_{f_i}` is dead by the
  invariant; `sigma^{(i)}` parallel to `alpha_{f_i}` is dead by
  Lemma A (both small: `sigma` by induction down the chain,
  `alpha_{f_i}` simple).
- **`-2` steps, flat chain.**  At the first failure `k` the
  configuration itself contains a parallel small pair:
  `(gamma_{k-1}, sigma_u^{(k)}) = 0 - (-2) = 2`, both small
  (`gamma_{k-1}` is a value; `sigma_u^{(k)}` by first-failure),
  distinct (their `f_k`-pairings differ).  Lemma A.
- **`-2` steps, climb chain.**  Companion chain `mu_i := gamma_i +
  sigma^{(i)}` (a root: pairing `-1`; `mu_{j-1} = gamma_j` small;
  transforms by the same letters).  Its step pairings are
  `1 + (sigma-step)`, so before the first `sigma`-failure they lie in
  `{0, 1, 2}`; `+2` would make `mu_i` parallel to `alpha_{f_i}`
  (equality dead by height), killed by Lemma A; so `mu` descends
  through B3/trivial steps and stays SMALL.  At the first
  `sigma`-failure `k`: `xi := sigma^{(k)} + alpha_{f_k}` is null with
  `(gamma_k, xi) = -1 + 1 = 0`, and `mu_{k-1} = mu_k + alpha_{f_k} =
  gamma_k + xi` is small (B1, pairing `-1`) and PARALLEL to the small
  value `gamma_k`.  Lemma A.  QED.

With no `+-2` steps, B1/B3 keep every chain root small, so every
transported datum `delta_j = lambda_j` and `delta_u = lambda_u` lands
in `X` as required.  Corollary: `(lambda_i, lambda_j) in {-1, 0, 1}`
for all `i < j` — no burial exists anywhere in the fiber apparatus.

## 4. The Prepend Lemma, unconditional

**Lemma.**  Any simply-laced graph, any climb tower (any coefficients,
any height), any kind-(ii) flat `u` of `T` INCLUDING `u = t`: if a
state `X` with `alpha_t in X` admits the strip chain
`(f_1, ..., f_m, u)`, then every chain `P_0 in preim[t][X]`,
`P_j in preim[f_j][P_{j-1}]` satisfies all climb obligations
`alpha_{f_{j+1}} in P_j` and the flat obligation `alpha_u in P_m`.

Proof = the Prepend proof with Section 1 replacing the negative-root
and coefficient arguments and Section 3 replacing the tree smallness
argument; the kill chain (`gamma_i notin P_i`) is the value-absence
invariant and needs nothing new.  **The palindromic fiber bridge
therefore closes ALL fiber-collision excursions (crossing-anchored,
standard sides) over EVERY tower at EVERY height.**

## 5. Why only one smallness ever mattered

Element view: a state-level strip chain lifts to a compatible element
chain (realize the deepest state, advance down).  Along compatible
realizations all transports are plain inversion-set bookkeeping
(`N(su) = {alpha_s} u s.N(u)`) — no smallness.  Smallness is needed
exactly once, at the crossing `X <-> P_0` where the excursion's
realization hands the datum to the bridge's realization, and states
transfer precisely their small parts.  This is the general shape of
the dictionary mechanism for the conjugation-bridge program: element
identities everywhere, one Sigma-crossing per handoff.

## 6. Machine checks

- `probe_master_claim.py`: 24 graphs, 17,684 climb words (13,408 over
  non-squarefree towers), heights to 9: zero parallel pairs, zero
  `-2` pairs, zero non-small inversion roots, flats included.
- `Sigma`-parallelism probe: 25 graphs, zero parallel small pairs.
- `verify_prepend.py` with the `gamma[t] = 1` filter REMOVED, heights
  to 5, on claw, `K_14`, chair, claw+C4, paw, C4, bull: 556 towers,
  5,396 `(X, tower)` instances, every preimage chain: zero obligation
  failures.

## 7. Status

Closed by this note: Prepend residue 1 (non-squarefree) and 2 (stall).
Lemma 9 residue is now: (i) mid-excursion anchoring and mixed-side
runs, (ii) letter-changing exits at height >= 4, (iii) the general
link-graph connectivity assembly.  The invariant and Lemma A are
expected to power the conjugation-bridge dictionary in the same way.
