Date: 2026-07-16T06:32:38+09:00
Agent: claude
Type: counterexample
Campaign: universal-op-algebraically-closed
Strand: auslander-coordinates
Related strands: annihilator-reflexivity, boundary-signed-cancellation

# Graded intertwiner refutation and the cover-profile failure map

## Outcome

The linear intertwiner target proposed in
`2026-07-15-06300-chatgpt-independent_new6.md` (section 8) is **refuted as
stated**, already by hereditary inward `A3`.  The proposal asked for an
invertible operator `U` on the free vector space over all subsets of
`ind A`, commuting with the cardinality grading, with `U C_Q = C_S U`,
where `C_Q e_E = e_(cl_Q E)` and `C_S e_E = e_(cl_S E)`.  Such a `U` forces
equality of the rank invariants `rank(pi_j C pi_i)` for all layer pairs, and
these ranks are exactly computable from the closure lattices.  They differ on
seven of the nineteen battery controls, including inward `A3`, hereditary
`D4`/`D5`, lollipop, loop-with-two-exits, the string 2-cycle, and star-tail —
all cases where graded OP itself is verified.  The refutation is a counting
certificate, independent of the coefficient field of the linear
representation.

The same computation verifies the two exact `D4` claims of
`2026-07-15-06300-chatgpt-independent_new2.md` and extends its failure map:
the unsigned violation-distribution identity `D_Q(u,v)=D_S(u,v)` also fails
on loop-with-two-exits, the string 2-cycle, and star-tail, while the `v=0`
boundary rows (the two faithful boundary enumerators) agree on every tested
control.

Empirical law on this battery: every tested refinement (lower-cover
profile, upper-cover profile, violation distribution) agrees **exactly on the
self-opposite controls** and fails on every control with `A` not isomorphic
to `A^op`.  Where `A ~= A^op` the agreement is forced by
`L_S(A)=L_Q(A^op)`; everywhere else the refined statistics detect the
chirality.  So no rigid (statistic-preserving) correspondence mechanism can
prove OP; whatever cancels must change these local statistics, exactly as the
signed parity-toggle formulations require.

## 1. Rank-invariant lemma

Let `cl` be a closure operator on a finite ground set `X` whose closed sets
form a graded convex geometry `L` (every closed `C` satisfies
`cl(ex C)=C`, where `ex C = {x in C : C-x closed}` is the extreme-point
set).  Let `C_cl` be the 0-1 operator `e_E -> e_(cl E)` on the free vector
space over `2^X` and `pi_i` the projection onto the span of the `e_E` with
`|E|=i`.

**Lemma.** `rank(pi_j C_cl pi_i) = #{C in L : |C|=j, ex(C) <= i <= j}`.

*Proof.* Every column of `pi_j C_cl pi_i` is either zero or a standard basis
vector `e_C` with `C=cl(E)`, `|E|=i`, `|C|=j`; the rank is the number of
distinct such `C`.  If `cl(E)=C` then every extreme point of `C` lies in
`E`: for `x in ex(C)`, if `x notin E` then `E subset C-x`, a closed set, so
`cl(E) != C`.  Conversely, for `ex(C) <= i <= |C|`, take `E = ex(C)` plus
any `i-|ex C|` further elements of `C`; monotonicity gives
`C = cl(ex C) subset cl(E) subset cl(C)=C`.  So `C` is realizable from
layer `i` exactly when `ex(C) <= i <= |C|`. QED

Hence equality of all layer-pair ranks between `C_Q` and `C_S` is equivalent
to equality of the bivariate profiles

    B_down(u,v) = sum over closed C of u^|C| v^(ex C),

and an invertible grading-commuting intertwiner forces it.  Both `L_Q` and
`L_S` are convex geometries; the experiment certifies `cl(ex C)=C` for every
closed set of every control (`convex_geometry_q/s` fields).

## 2. Computed failure map

Script `experiments/op-invariance/extreme_point_bivariate_profile.py`;
certificate `data/op-invariance/extreme_point_bivariate_profile.json`;
summary `results/op-invariance/extreme_point_bivariate_profile.md`.  Scope:
the nineteen listed fixed algebras over `GF(2)`; right modules; kept-set
grading; closure tested on direct sums (trace/joint-kernel criteria).

| control | self-opposite | down | up | violation-dist | boundary rows |
|---|---|---|---|---|---|
| A2, A3 linear, A4 linear | yes | pass | pass | pass | pass |
| Nakayama `rad^2` A4, cyclic C3 `rad^2`, C3 `rad^3`, `k[x]/x^2` | yes | pass | pass | pass | pass |
| bowtie, `res7_k2`, Auslander of `k[x]/x^3` | yes | pass | pass | pass (large case untested) | pass |
| commutative square | yes | pass | pass | pass | pass |
| crossing | yes | pass | pass | pass | pass |
| inward A3 (zigzag) | no | FAIL | FAIL | pass | pass |
| lollipop `r3` | no | FAIL | FAIL | pass | pass |
| loop two exits | no | FAIL | FAIL | FAIL | pass |
| string 2-cycle `beta delta` | no | FAIL | FAIL | FAIL | pass |
| hereditary D4 (source) | no | FAIL | FAIL | FAIL | pass |
| star tail | no | FAIL | FAIL | FAIL | pass |
| hereditary D5 | no | FAIL | FAIL | untested (Omega 15) | untested |

Sample exact difference (inward `A3`):

    B_down_Q - B_down_S
      = v(1-v) [ u^3 - u^4(1-2v) - u^5 v(1-v) ].

The factor `(1-v)` reflects OP at `v=1`; the residual polynomial is the
exact chirality the signed mechanism must cancel.

`D4` verification: the common boundary enumerator equals the claimed
`1+7u+18u^2+25u^3+23u^4+16u^5+9u^6+4u^7+u^8` and

    D_Q - D_S = u v (u+1)(u+v)(v-1)(3u^2+2uv+2u+v),

both exactly as in `_new2.md` (3.3), (3.4).

## 3. Consequences for the route registry

1. The graded similarity form of the intertwiner target (new6 section 8) is
   dead.  Any surviving linear formulation must either give up commutation
   with the grading, give up invertibility, or act on a richer space than
   the plain Boolean cube (e.g. the marked complexes of new2 section 6 or
   the two-row objects of new5 section 7, where extra summands can absorb
   the rank defect).
2. The signed formulations survive unchanged: the Boolean Koszul complexes
   of new2 section 6 have homology concentrated in degree zero with ranks
   the boundary counts, so a grading-preserving homotopy equivalence there
   is exactly Boundary OP, not stronger; the profile refutation does not
   touch it.
3. The violation-distribution failures localize the necessary
   parity-changing cancellation: on this battery they occur exactly on
   non-self-opposite controls with a branch or loop vertex, and always in
   middle ranks with the boundary rows intact.
4. For the counterexample route the profiles are a cheap chirality witness:
   any control where a *boundary* row were to fail would refute the faithful
   identity; none does here.

## Reproduction

- Script: `experiments/op-invariance/extreme_point_bivariate_profile.py`
- Command:
  `uv run python experiments/op-invariance/extreme_point_bivariate_profile.py`
- Certificate: `data/op-invariance/extreme_point_bivariate_profile.json`
- Summary: `results/op-invariance/extreme_point_bivariate_profile.md`

## Proposed ledger changes

1. Record under the campaign's dead ends: a grading-commuting invertible
   intertwiner between the two closure operators on the Boolean cube is
   refuted by the lower-cover rank invariants, already on hereditary inward
   `A3`; certificate as above (`verified-computationally` for the stated
   nineteen-control GF(2) scope, with the rank-invariant lemma
   `proved/agent`).
2. Record the extended violation-distribution failure map (fails on
   loop-two-exits, string 2-cycle, D4, star-tail; holds on all tested
   self-opposite controls) refining the D4-only counterexample of the
   absorbed note `_new2.md`.
3. Keep the signed cancellation, marked mono-epi normal form, and
   faithful-endpoint routes active; they are not touched by this
   refutation.
