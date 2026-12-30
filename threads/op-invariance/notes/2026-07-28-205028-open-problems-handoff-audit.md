Date: 2026-07-28T20:50:28+09:00
Agent: Codex
Type: correction
Thread: op-invariance

# Audit of the TQ-OP three-problem handoff

## Scope

This note audits `OPEN-PROBLEMS.md` at commit `51ca25a` against:

- claims 31--38 in `CLAIMS.md`;
- `notes/2026-07-28-192516-core-reduction-theorem.md`;
- `notes/2026-07-28-202409-four-lemma-route.md`;
- `notes/2026-07-28-115042-tube-delta2-alive-law-transfer-theorem.md`;
- the scalar ladder oracle and the core/all-fail/route engines cited by the
  handoff; and
- the recorded machine-readable outputs for the core, route, and tube
  censuses.

The audit concerns the correctness and evidence level of the handoff, not a
proof or refutation of TQ-OP.  `OPEN-PROBLEMS.md` was not modified.

## Verdict

The three-way structural partition is sound:

1. single chains reduce formally to chain flip-invariance;
2. single cycles reduce formally to door reflection; and
3. after decoupling, the remaining multi-block cases are precisely the
   b-choices containing an inter-block orbit.

The recurrence displayed in the handoff, its specialization to chains, the
index-preserving reverse-model convention, the decoupling proof, and the
chain-reflection proof all agree with the cited code and notes.

However, the document is **not presently a certified unconditional
equivalence handoff**.  There is one concrete defect in the statements (the
fixed cutoff 600), and several claims are promoted beyond their recorded
evidence.  Problems A, B, and C remain useful targets after replacing capped
semantics by the exact recurrence and restoring the qualifications below.

## 1. The fixed cutoff 600 is not an exact universal definition

`OPEN-PROBLEMS.md` declares a capped run to have `e_j=0` at 600 steps and then
states the resulting Problems A--C for arbitrarily large core shapes.  A fixed
cutoff cannot represent exact grounding uniformly in the size.

Here is an explicit instance inside Problem A.  Take

```text
L = 1301,       B = {1},
D = {0,2,4,...,1300},       j = 1300.
```

On `D`, the down-arrows `p -> p-1` have no two endpoints in `D`, while the
up-arrows `p -> p+2` do.  No tau-subtraction guard fires, since `p` and `p+1`
cannot both lie in `D`.  Therefore an immediate induction gives

```text
V_r = e_(1300-2r),       0 <= r <= 650.
```

Thus `j` is grounded exactly at step 650.  In fact every nonprojective member
of this `D` is grounded, so `D` is deletable for the exact recurrence.  The
600-cutoff version declares the top sources ungrounded.

This does not contradict the reported “no cap-boundary effect” checks: those
checks concern the recorded small-core strata.  It does refute use of 600 as
part of the unrestricted mathematical statements.  The reference cutoff
`6n+12` is also an implementation convention unless a termination bound is
proved; it should not replace the existential definition of grounding.

**Required repair.**  Define `V_r` for every `r >= 0`, call a source grounded
when some layer meets a projective, and call a genuinely nonterminating run
ungrounded.  State computational cutoffs only in verification scopes.  With
that repair, the cap-consistency residue recorded in claims 36 and 37 must
either be discharged mathematically or retained explicitly as a dependency.

## 2. Evidence levels are overstated

### 2.1 Core reduction and door collapse

The heading “proved reduction (claims 36, 37, 38)” and the unconditional
“if and only if”/“equivalent” wording exceed the catalog:

- claim 36 is `proved-modulo/agent`, with cap consistency explicitly left as a
  residual formality;
- claim 37 is `proved-modulo/agent`, with the same residual;
- claim 38 proves the decoupling and chain-reflection lemmas inside the
  claims-36/37 frame.  It does not erase their unresolved dependency.

Moreover, `proved-modulo/agent` is not one of the repository's literal
evidence statuses.  The package should be split into its `proved/agent`,
`verified-computationally`, and `open` parts.  Until that reconciliation, the
unrestricted equivalence of TQ-OP with A+B+C is conditional on the exact
core/door reduction.

The converse direction of the intended cap-free reduction is otherwise
plausible and correctly framed: a failing door cell can be realized by a
projective-injective region vertex of the indicated pattern, while irrelevant
region multiplicities and free projectives supply common binomial weights.
The cited validation functions are regressions, not themselves a proof of the
unrestricted converse.

### 2.2 The claimed all-`m` tube theorem

Problem B says that `Delta={2,m-1}` is “PROVED ... ALL m,” but claim 32 is
`proved-modulo/agent`.  Its evidence note still records:

- incomplete two-wall/injection/wrapped formalities for the alive law; and
- a transpose-duality certificate only modulo `10007` at two specializations,
  with the characteristic-zero upgrade pending.

Consequently the all-`m` identity is not currently `proved/agent` or
`proved/literature`.  It is a conditional theorem supported by substantial
derivation and finite-field computational certificates.

Likewise, the 20- and 28-dimensional interval intertwiners in claims 34 and 35
are exact finite-field computational certificates at the stated
specialization, not unrestricted characteristic-zero theorems.  Their correct
status is `verified-computationally` with exact scope.

### 2.3 The Tzeng pipeline

The span-equivalence argument is a certification procedure for a **fixed**
difference shape after exact finite presentations of the relevant interval and
wrapped/correction sectors are supplied.  In the cited note it is formulated
for `Delta={2,3}` modulo `10007` at `x=3`, and then offered as a template for
other fixed shapes whose ranks stabilize.  It does not reduce all of Problem B
merely to finding one arbitrary correction machine, nor does it by itself give
a uniform proof over all `Delta`.

## 3. Scope and terminology corrections

### 3.1 “No bijective mechanism” is too strong

The computations in Problems A and C rule out bijections induced by specified
vertex relabelings (and, in the tube census, affine relabelings).  They do not
rule out every configuration-dependent or non-geometric bijection.  The safe
conclusion is:

```text
no vertex-relabeling mechanism exists in the recorded cells;
the known balance is aggregate at the W-profile level.
```

This distinction is especially important because claim 10 already says that a
universal rigid permutation mechanism fails, while leaving signed,
configuration-dependent, or other aggregate mechanisms open.

### 3.2 Allowed cycle difference classes

In Problem B, `Delta` must be a union of the **allowed** psi-orbits
`{d,1-d}` modulo `m`, excluding the loop/diagonal class containing `0` or
`1`.  The census code implements this by taking `d=2,...,m-1` and discarding
any class meeting `{0,1}`.  Without this qualification the stated data include
invalid translation quivers.

For comparison with Problem A, the chain gap `d in B` corresponds to the tube
difference `d+1`; this shift should be stated when importing the 8-, 20-, and
28-dimensional interval results.

### 3.3 Relevant versus invisible b-orbits

The model indexes the relevant CW orbits containing a core-to-core pair.
Some CW-contained arrow orbits are ladder-invisible and are omitted by
`build_model`; for a single chain the example is the orbit
`c_(L-1) -> c_0`.  Saying simply that all orbits in `CW x CW` are the
b-orbits is therefore broader than the implementation.  The omission is
mathematically harmless only after the invisibility lemma is included.

### 3.4 Grading convention

The handoff defines `LP_k` by deleted-set size, while the scalar profile code
and project-wide OP convention use kept size `|V|-|D|`.  Reversal invariance is
equivalent under this reindexing, so no identity is changed, but a standalone
handoff should state the conversion.

## 4. Items confirmed by the audit

The following parts checked out.

- The background recurrence agrees with
  `ladder_profile_translation_quivers.py::ladder_good`: mass propagates along
  arrows `u -> v` from the `v` coordinate to `u`, and the guarded subtraction
  sends the old mass at `w` to `tau(w)`.
- The chain formula has the correct steps and guard.  The reflection is
  `rho(j)=L-j` on the nonprojective positions.
- `rev_model` uses the required index-preserving identification
  `z_i <-> w_i=tau(z_i)`.
- The proof of decoupling in the four-lemma note is valid: without
  inter-block orbits, the all-fail trajectories and their door predicates
  factor blockwise, and occupancy counts convolve.
- The proof that chain flip composed with reversal preserves every gap
  staircase and sends `r_T` to `r_(L-T)` is valid.
- Problems A, B, and C exhaust the block decomposition after the trivial
  one-core/small cases already established.
- The recorded finite computations match their artifacts:
  - all-fail versus model tables: 709,484 cells, 0 mismatches;
  - padded real-quiver validation: 76,800 checks, 0 mismatches;
  - all 20 core-four shapes: 5,722 b-choices in total, 0 failing cells;
  - route checks: 78 staircase orbits, 14 full models, 62 chain count
    cells, and 12 decoupling cells, all with 0 failures;
  - tube census for `m=6,...,12`: 19,694 configurations, 13,218 chiral,
    0 mismatches.

The last tube count does not itself include `m<6`; those cases are trivial by
achirality/core size rather than part of the 19,694-configuration census.

## 5. Audited status of the three targets

- **Problem A:** the exact uncapped flip identity is `open`; verified
  computationally for all `L<=10` and all gap sets.  Its displayed recurrence
  is correct after removing the fixed cap.
- **Problem B:** the exact uncapped door-reflection identity is `open`;
  verified computationally on the recorded `m<=12` scope (with small cases
  trivial), and supported by conditional/finite-field infinite-family
  packages.  No unrestricted all-`m` family theorem is yet certified.
- **Problem C:** the exact uncapped coupled-block identity is `open`;
  verified computationally through core size four.  The exchange-ideal
  decomposition is conjectural, and only rigid relabeling mechanisms have
  been excluded.

Thus the right research map is still “three residues,” but the load-bearing
sentence should currently read:

```text
Conditional on the exact cap-free core/door reduction, TQ-OP is equivalent
to the uncapped versions of Problems A, B, and C.
```

## Canonical implications

`OPEN-PROBLEMS.md` should not be treated as a context-free exact handoff until
the fixed-cap definition and the evidence/status overstatements are corrected.
Claims 32, 34--37 and claim 38's dependency wording should be reconciled with
the repository's literal evidence vocabulary.  No canonical file was edited
in this audit because the owner requested an audit note without modifying the
handoff markdown.
