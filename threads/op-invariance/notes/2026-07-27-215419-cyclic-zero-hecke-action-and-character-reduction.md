# Cyclic 0-Hecke action of the signed exterior transfer, and the character reduction of the reversal problem

Date: 2026-07-27
Agent: claude (universal OP covering campaign, resumed by owner goal 2026-07-27)
Status of the contents:

- Lemmas 1--2, Theorem A, Corollary B: proved/agent (complete proofs below).
- The automaton library and all stated identities: verified-computationally
  in the exact scopes of Section 7.
- Section 8 (the cycle-type refinement): computational observation with an
  exact finite scope, not a theorem.

This note closes the first open half of the restart target recorded in claim
18 ("the general positive-degree relations ... are open"): the label-separated
signed exterior transfer operators carry a 0-Hecke action in every positive
exterior degree, over every finite-rank Coxeter system, with no simply-laced
restriction.  Consequently the all-horizon periodic mask counts are values of
one virtual character `chi` of the 0-Hecke algebra, and the remaining cyclic
reversal problem (opportunity O2) is exactly the anti-involution invariance

```text
chi(pi_w) = chi(pi_(w^-1))    for every straight element w.        (*)
```

This note does not prove (*).

## 1. Setting and conventions

`(W,S)` is a Coxeter system of finite rank; `m_(st) in {2,3,...,infinity}` is
arbitrary (the covering application needs only the simply-laced values 2 and
3).  `Red(W,S)` is the language of reduced words over the alphabet `S`; it is
closed under taking factors, in particular prefix-closed.

An **admissible automaton** `A` is a deterministic partial automaton over
`S`: finitely or infinitely many states, every state reachable from the
initial state, every state accepting, transitions partial, recognizing
exactly `Red(W,S)` from the initial state.  Because every state is accepting
and the automaton is deterministic, the language accepted from a state `c`
equals `L_c = {v : xv in Red}` for every word `x` reaching `c`; call `L_c`
the residual of `c`.  Two standing instances:

- the group itself: states `W`, transition `x -> xs` defined iff
  `ell(xs) > ell(x)` (the right Cayley automaton);
- the canonical Brink--Howlett automaton: states are the small inversion
  sets `N(x^-1) cap Sigma`, `Sigma` the finite set of dominance-minimal
  (small) roots; this instance is finite.  Recursion: appending `s` is
  defined iff `alpha_s` is not in the state, and sends `N` to
  `(s N cap Sigma) cup {alpha_s}`.

Per-letter operators on the free `Z[q]`-module on states:

```text
U_s c = c.s   if the s-transition is defined at c, else 0   (select),
E_s c = c     if the s-transition is defined at c, else 0   (omit).
```

Note `E_s` and `U_s` have the same domain: the s-transition is defined at
`c` iff `s in L_c`.  Set `B_s = E_s + q U_s`.

**Composition convention.**  A decorated word `((sigma_1,eps_1),...,
(sigma_n,eps_n))` with `eps_i in {E,U}` acts by applying position 1 first;
as an operator product this is `X_n ... X_1` with `X_i in
{E_(sigma_i), U_(sigma_i)}`.  We write `X^eps` for this composite partial
map.  Its domain is the set of states `c` such that every prefix condition
holds, and all conditions are residual conditions:

```text
c in dom X^eps   iff   y_i in L_c for every i,                     (1.1)
```

where `y_i` is the word (selected letters before position `i`, in order)
followed by `sigma_i`; when defined, `X^eps(c) = c . (selected word)`.
Both sides of (1.1) use only `L_c`, hence only the state.

## 2. Exterior calculus of partial maps

A partial map is identified with its 0/1 matrix.  For `k >= 1`,
`Lambda^k X` acts on `k`-element subsets of states: a subset on which `X`
is defined and injective maps to its image with the sign of the induced
permutation of the chosen orderings; a subset meeting the undefined locus,
or on which `X` collides, maps to 0.  This is the matrix `Lambda^k` of the
0/1 matrix, so Cauchy--Binet gives functoriality for arbitrary composites:

```text
Lambda^k(X Y) = Lambda^k(X) Lambda^k(Y).                          (2.1)
```

`Lambda^k` is not additive; the **label-separated** operators

```text
B_s^(k) = Lambda^k E_s + q Lambda^k U_s        (k >= 1)
```

avoid additivity: expanding a product of `B^(k)`'s and using (2.1),

```text
B_(sigma_n)^(k) ... B_(sigma_1)^(k)
  = sum_eps q^|eps| Lambda^k(X^eps),                              (2.2)
```

a sum over decorations, `|eps|` the number of `U`'s.  Consequently, if two
decorated words have, in every `q`-degree, the same multiset of *nonzero*
composite partial maps `X^eps`, then the corresponding products of
`B^(k)`'s are equal for every `k >= 1`.  We call this **termwise
matching**.  (Degree `k = 0` is genuinely excluded: `Lambda^0` of every
partial map, including the zero map, is the scalar 1, so (2.2) fails to
respect vanishing terms; the degree-0 product is the scalar `(1+q)^n`.)

## 3. Lemma 1: parabolic coset transport

**Lemma 1.**  Let `J = {s,t}`, `W_J` the dihedral standard parabolic, and
let `x = x_0 w` with `x_0` the minimal representative of `x W_J` and
`w in W_J`.  Then for every `v in W_J`:
`ell(x v) = ell(x_0) + ell_J(w v)`.  In particular, for every word over
`J`, the stagewise ascent predicates for appending it to `x` in `W` agree
with those for appending it to `w` in `W_J`.

Proof.  The standard parabolic coset fact: `x_0` is the unique minimal
element of `x W_J` and `ell(x_0 y) = ell(x_0) + ell_J(y)` for all
`y in W_J` (Björner--Brenti, Prop. 2.4.4).  Apply it to `y = w v`.  QED

So every composite `X^eps` of a decorated word over `{s,t}` acts within
each coset `x_0 W_J`, and on each coset its domain and its action are read
off from the corresponding composite in the right-regular representation
of the dihedral group `W_J`.

## 4. Lemma 2: dihedral termwise matching

Fix `m = m_(st) < infinity`.  Let `A_m = (sigma_1,...,sigma_m)` be the
alternating word starting with `s` and `B_m` the one starting with `t`;
thus the letter of `B_m` at `i` is `sigma_(i+1)` (indices continued by
alternation).  Decorations are identified with their `U`-position sets
`D subset [m]`.

**Lemma 2.**  In the right-regular representation of `W_J = I_2(m)`:

1. (Idempotent, termwise.)  For the word `(s,s)`:
   `E_s E_s = E_s`, `U_s E_s = U_s`, and `E_s U_s = U_s U_s = 0`.
   So in each `q`-degree the nonzero composites of `B_s B_s` and of `B_s`
   coincide.
2. (Braid, termwise.)  For `0 < d < m`, the only `U`-sets of size `d` with
   nonzero composite are the two contiguous blocks `[m-d, m-1]` and
   `[m-d+1, m]`, on both words.  The matching
   ```text
   A_m-side [m-d+1, m]   =   B_m-side [m-d, m-1],
   A_m-side [m-d, m-1]   =   B_m-side [m-d+1, m],
   ```
   holds as an equality of partial maps.  In degree 0 both composites are
   the projection to the common-ascent locus; in degree `m` both are
   `x -> x w_J` on the full-ascent locus, `w_J` the longest element.
   Hence every `q`-degree of the braid relation matches termwise.

Proof.

(1)  `E_s E_s = E_s` is clear.  `U_s E_s` (apply `E_s` first) is `U_s`.
`E_s U_s` applies `U_s`, landing at `xs` which has an `s`-descent, so the
second factor is undefined: 0.  Likewise `U_s U_s = 0`.

(2)  First, degrees 0 and `m`.  With `m >= 2`, an element ascending the
alternating test letters of either word in the first two positions ascends
both `s` and `t`; conversely the identity coset element passes all tests.
For degree `m`, both sides append the two reduced words of `w_J`
stagewise; stagewise ascent is equivalent to `ell(x w_J) = ell(x) + m`,
the same condition, and the images agree since the two words represent the
same element.

Now let `0 < d < m` and let `D` be a `U`-set of size `d` with nonzero
composite, on either word; write the word letters as `tau_1,...,tau_m`
(alternating).  Three exclusion steps.

(a) If `j = max D <= m-2`, then after stage `j` the current element
`y = x.(product so far)` is tested at stages `j+1` and `j+2` with the two
distinct letters `tau_(j+1) != tau_(j+2)`, so `y` ascends both letters and
`y` is the identity.  But `y` is obtained from `x` by a nonempty sequence
of strictly length-increasing appends, so `ell(y) > ell(x) >= 0`,
contradiction.  Hence `j >= m-1`.

(b) If `D` is not contiguous, pick a maximal gap: `i* in D`,
`p notin D` minimal with `i* < p`, and some element of `D` above `p`.
After stage `i*` the current element `z` ends with `tau_(i*)`, i.e. has a
`tau_(i*)`-descent.  If the gap has length at least 2, stages `p, p+1`
test `z` with both letters, forcing `z = e`, contradicting
`ell(z) > ell(x) >= 0` as in (a).  If the gap has length exactly 1, the
next selected letter is `tau_(p+1) = tau_(i*)`, an append of the same
letter at `z`, undefined.  Hence `D` is contiguous with `max D in
{m-1, m}`: `D = [m-d, m-1]` or `D = [m-d+1, m]`.

(c) The two matched composites append the same word: the block
`[m-d+1, m]` of `A_m` appends `sigma_(m-d+1)...sigma_m`; the block
`[m-d, m-1]` of `B_m` appends the alternating word starting with the
letter of `B_m` at `m-d`, which is `sigma_(m-d+1)`, of the same length
`d`: the same word `w`.  It remains to identify the domains.  The
`A_m`-side conditions are: `x` ascends the alternating word
`sigma_1,...,sigma_(m-d)` letterwise, and the appends of `w` ascend
stagewise.  The `B_m`-side conditions are: `x` ascends
`sigma_2,...,sigma_(m-d)` letterwise (the first `m-d-1` letters of `B_m`),
the appends of `w` ascend stagewise, and the final element `x w` ascends
the last letter of `B_m`, namely `sigma_(m+1)`.  Case analysis in
`I_2(m)`:

- `m-d >= 2`.  The `A_m`-side letterwise tests contain both letters, so
  `x = e`; conversely `e` passes all its tests, and `e w = w` has length
  `d < m` and ends with `sigma_m`, so it ascends `sigma_(m+1)`; thus the
  `B_m`-side conditions hold at `e`.  For the converse inclusion: if
  `m-d-1 >= 2` the `B_m`-side letterwise tests already force `x = e`.  If
  `m-d-1 = 1`, the `B_m`-side tests are: `x` ascends `sigma_2`, appends
  ascend, and `x w` ascends `sigma_(m+1)`.  Suppose `x != e`: stagewise
  ascent of `w` at `x` forces `x` to end with `sigma_(m-d)= sigma_2`,
  contradicting the `sigma_2`-ascent.  So `x = e` on both sides: equal
  domains, equal maps `e -> w`.
- `m-d = 1`, i.e. `d = m-1`, `w = sigma_2...sigma_m`.  `A_m`-side: `x`
  ascends `sigma_1` and appends ascend.  `B_m`-side: appends ascend and
  `x w` ascends `sigma_(m+1)`.  Stagewise ascent of `w` forces `x = e` or
  `x = sigma_1` (the only elements whose length grows by `m-1` under
  `w`-appending: `ell(xw) <= m` bounds `ell(x) <= 1`, and `x` must not
  end with `sigma_2`).  At `x = e`: `A`-side passes; `B`-side: `w` has
  length `m-1`, ends with `sigma_m`, ascends `sigma_(m+1)`: passes.  At
  `x = sigma_1`: `A`-side fails (`sigma_1`-descent); `B`-side:
  `x w = w_J` ascends nothing: fails.  Equal domains `{e}`, equal maps.

QED

The pattern of nonzero terms per degree is `1, 2, 2, ..., 2, 1`; the
exhaustive machine verification for `m = 2,...,6`
(`dihedral_termwise.py`, Section 7) confirms both the matching and this
census.

## 5. Theorem A: the 0-Hecke action in every positive exterior degree

**Theorem A.**  Let `(W,S)` be any finite-rank Coxeter system and `A` any
admissible automaton (Section 1), for instance the canonical finite one.
Then for every `k >= 1` the operators `B_s^(k) = Lambda^k E_s +
q Lambda^k U_s` over `Z[q]` satisfy

```text
(B_s^(k))^2 = B_s^(k),
B_s^(k) B_t^(k) B_s^(k) ... (m_(st) factors)
  = B_t^(k) B_s^(k) B_t^(k) ... (m_(st) factors)    for m_(st) < infinity,
```

and the relations hold termwise in the sense of Section 2.  Hence
`pi_s -> B_s^(k)` defines a representation of the 0-Hecke algebra
`H_0(W)` over `Z[q]` for every `k >= 1`.

Proof.  By (2.2) it suffices to prove termwise matching of the composite
partial maps on the automaton, in each `q`-degree of each relation.  All
composites in one relation use letters from one pair `J = {s,t}`.  By
(1.1), the domain of a composite at a state `c` is a conjunction of
residual conditions `y_i in L_c`, and its action appends the selected
word.  Fix any `x` reaching `c`; then `y_i in L_c` iff `x y_i` is reduced,
i.e. iff the corresponding stagewise ascent predicate holds for `x` in
`W`.  By Lemma 1 those predicates depend only on the `W_J`-coordinate of
`x` and coincide with the dihedral predicates.  By Lemma 2, matched terms
have identical dihedral domain predicates and identical appended words.
Therefore, for every state `c` (choosing any `x` reaching it —
reachability), membership of `c` in the two domains is equivalent, and the
two images `c.(same word)` agree by determinism.  So matched composites
are equal as partial maps on states, and zero terms are zero on both
sides.  This is termwise matching on `A`; apply Section 2.  QED

Remarks.

- The scope is every Coxeter system, in particular arbitrary `m_(st)`;
  the covering application uses only `m in {2,3}`.
- On the right Cayley automaton this is a statement in the right-regular
  representation of `W`; the finite canonical automaton is the instance
  used by the transfer computations of claim 18.
- Degree 0 is excluded (Section 2), matching the recorded affine-`A2`
  certificate.

## 6. Corollary B: the counts are 0-Hecke characters

Throughout, `R = (s_1,...,s_n)` is a period whose bi-infinite repetition
is locally reduced; equivalently (claim 18 conventions) `R` is reduced and
its element `w_R = s_1...s_n` is straight (`ell(w_R^m) = m ell(w_R)`).
Fix the canonical automaton and `k >= 1`, and write

```text
T(R) = B_(s_n)^(k) ... B_(s_1)^(k)     (position 1 first).
```

**(B1) Word functoriality.**  By Theorem A and Matsumoto's theorem (any
two reduced words of one element are connected by braid moves), `T(R)`
depends only on `w_R`; write `T_w^(k)`.  If `ell(wv) = ell(w) + ell(v)`
then `T_(wv)^(k) = T_v^(k) T_w^(k)`... in scan order: concatenating
periods multiplies transfers; in particular `T(R^m) = T(R)^m` for the
straight carrier.

**(B2) The counts.**  By claim 18 (recurrence equals all-horizon
locality, plus the Lefschetz normalization
`1_(F recurrent) = sum_(k>=1) (-1)^(k+1) tr Lambda^k F`), the all-horizon
right-local periodic mask count of `R`, graded by selected weight, is

```text
N_R(R; q) = sum_(k>=1) (-1)^(k+1) tr ( B^(k)-product over R )
          = chi(pi_(w_R)),
```

where `chi = sum_(k>=1) (-1)^(k+1) chi_k` and `chi_k` is the trace of the
degree-`k` representation of Theorem A.  (The sum is finite: `k` is
bounded by the number of automaton states.)  The left-local count of `R`
equals the right-local count of the reversed period `R^rev`, which spells
`w_R^(-1)`:

```text
N_L(R; q) = chi(pi_(w_R^(-1))).
```

(The identification of the left scan with the reversed right scan is the
inversion conjugation `x -> x^(-1)` of the two regular representations,
as recorded in the claim-18 checkpoint's operator formulation.)

**(B3) Invariances.**  Immediately from (B1) and trace cyclicity:

1. `N_R` and `N_L` depend only on the straight element `w_R`, not on the
   chosen reduced period spelling it.
2. Both counts are invariant under cyclic rotation of the period, i.e.
   under the elementary conjugations `w -> s_1 w s_1` along first letters
   of reduced words; hence both are constant on cyclic-shift classes of
   straight elements.
3. Both counts are invariant under any diagram automorphism `phi`
   (the canonical automaton is `Aut(Gamma)`-equivariant); for
   `phi`-twisted periods (deck actions containing a graph twist, as in
   Riedtmann configurations) the same argument applies to
   `T(R) P_phi` with `P_phi` the state permutation of `phi`, and trace
   cyclicity gives rotation invariance of the twisted counts as well.

**(B4) The reduction.**  The cyclic-stratum identity of opportunity O2 —
`N_R(R;q) = N_L(R;q)` for every locally reduced period on every
finite-rank simply-laced system — is therefore **equivalent** to the
anti-involution invariance (*) of the single virtual character `chi` on
straight elements.  One direction of attack is now available that was not
before: (*) may be verified braid-class by braid-class, and any proof
device valid up to conjugacy-by-cyclic-shifts suffices on the classes it
reaches.

**Caution.**  (*) is not a formal consequence of the relations: the free
product of three idempotents admits finite-dimensional representations
whose word traces are not reversal-invariant (e.g. three generic
idempotent matrices with `tr(efg) != tr(gfe)`).  Whatever proves (*) must
use the specific structure of the automaton modules.  Conjugacy-class
functoriality of `chi` on straight elements would follow from
cyclic-shift connectivity of conjugate straight elements (a Geck--
Pfeiffer/He--Nie-type statement; for general Coxeter groups see the
literature on cyclic shift classes), but even that would not settle (*):
`w` and `w^(-1)` need not be conjugate in `W` (nor conjugate up to
diagram automorphism) in general, while the computations of Section 7
show the identity holding regardless.

## 7. Machine verification (exact scopes)

Library and scripts:
`.research-scratch/op-invariance/zero-hecke-reversal-20260727/`
(`coxlib.py`, `dihedral_termwise.py`, `automaton_hecke_check.py`,
`probe_reversal.py`).  All arithmetic is exact.

1. **Automaton validation.**  The canonical automaton built by the Brink
   recursion was cross-checked against a brute-force reducedness oracle
   (exact integer matrices) on every word: affine `A2` to length 10
   (1218 extension checks), paw to length 8 (6268), `C4` to length 8
   (6372), `K4` to length 7 (4436) — language agreement exact.  The
   affine-`A2` instance reproduces the independently recorded 16-state
   automaton.  State counts: affine `A2` 16, paw 60, `C4` 125, diamond
   56, `K4` 35, bull 236.
2. **Dihedral termwise matching** (`dihedral_termwise.py`): for
   `m = 2,...,6`, exhaustive expansion of both braid sides in the
   right-regular representation of `I_2(m)`, per `q`-degree, multisets of
   nonzero composite partial maps equal; nonzero-term census
   `1,2,2,...,2,1`.  Idempotent termwise identities verified.
3. **Automaton-level termwise relations** (`automaton_hecke_check.py`):
   idempotent and braid relations verified termwise on the canonical
   automata of six graphs (affine `A2`, paw, `C4`, diamond, `K4`, bull;
   16 to 236 states; 37 generator pairs, `m in {2,3}`).
4. **All-horizon reversal survey** (`probe_reversal.py`): for each graph
   and period length, all periods up to cyclic rotation and graph
   automorphism (reversal deliberately not quotiented), locally reduced
   periodicity decided exactly by automaton recurrence; for every mask
   the one-period monodromy partial map and its full cycle-length
   multiset computed, forward and reversed.  Scope: 24 strata, 156
   locally reduced canonical periods, every mask of each (`2^n` per
   period):

   | graph | lengths | canonical classes | locally reduced reps |
   |---|---|---:|---:|
   | affine `A2` | 3--9 | 612 | 6 |
   | paw | 4--7 | 1692 | 23 |
   | `C4` | 4,6,8 | 1174 | 9 |
   | diamond | 5--7 | 842 | 34 |
   | `K4` | 4--7 | 160 | 13 |
   | bull | 5--6 | 1644 | 71 |

   Result: forward and reversed data agree for every period at all three
   levels: (A) aggregate signed profile, (B) every exterior degree
   separately, (C) the full weight-graded cycle-type census.

## 8. The sharpened frontier: cycle-type reversal invariance

Level (C) above is strictly finer than the OP-level identity and was not
recorded by the earlier campaign (the rank-five census tested level (A)
at horizon 20).  Explicitly, the observation is: for every tested locally
reduced period `R` and every weight `j`, the multiset

```text
{ cycle-type of the one-period monodromy F_b : |b| = j }
```

is the same for the forward and the reversed scan.  Since
`tr Lambda^k F` and all powers `tr Lambda^k (F^p)` are functions of the
cycle type, level (C) simultaneously implies levels (A), (B), and their
analogues for all powers of the period.

Consequences for the proof search:

- The natural target strengthens: find a weight-preserving bijection of
  masks under which forward and reversed monodromies have equal cycle
  type (conjugate recurrent parts).  The bulk-normalization map of the
  claim-18 checkpoint (right normal forms of `b^m` stabilizing to a
  periodic bulk) is the standing candidate; cycle-type preservation is a
  new constraint on it, and a new handle.
- Equivalently, by transposing the reversed composite, level (C) compares
  the up-family `(E_s, U_s)` with the down-family `(E_s, D_s)`,
  `D_s = U_s^T`, in the same scan order: the asymmetry is exactly the
  mismatch between the ascent projection `E_s` (domain of `U_s`) and the
  image projection of `U_s` (domain of `D_s`).  A canonical intertwiner
  between these two masked systems on the recurrent part would prove
  everything at once.
- The degree-one common-adjoint equations have no invertible solution on
  the raw affine-`A2` automaton (recorded: nullity 1, singular), but
  exact block pairings exist on the strongly-connected-component
  associated graded (recorded `j_arm`, `j_terminal` matrices).  The
  graded route — prove that the SCC-graded module and its
  reversal-transpose dual have equal semisimplifications, per exterior
  degree — is the algebraic counterpart of the bijection route, and by
  Brauer--Nesbitt it suffices for (*).

## 9. Reproduction

From the repository root:

```text
uv run python .research-scratch/op-invariance/zero-hecke-reversal-20260727/dihedral_termwise.py
uv run python .research-scratch/op-invariance/zero-hecke-reversal-20260727/automaton_hecke_check.py
uv run python .research-scratch/op-invariance/zero-hecke-reversal-20260727/probe_reversal.py
```

Runtimes: seconds, seconds, and about two minutes respectively.
