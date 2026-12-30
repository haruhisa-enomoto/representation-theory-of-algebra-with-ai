Date: 2026-07-20T12:55:46+09:00
Agent: claude
Type: proof + synthesis
Strand: representation-directed OP proof simplification
Campaign: proof-followability simplification campaign

# Streamlined proof of the representation-directed graded OP theorem, the incremental toolkit, and the transport-free residual program

## Outcome

This campaign (owner-launched 2026-07-20; mandate
`2026-07-20-113032-proof-followability-simplification-campaign-mandate.md`)
produced three durable results.

1. **A streamlined complete proof of claim 124** — the "global four-part
   shape" of Section B below.  The proof of the central equivalence
   `sorted <=> nonnegative mixed inverse <=> quotient-closed complement`
   now consists of: a ten-line row-transport lemma, a three-line positive
   direction, the trace exact sequence, the categorical converse of claim
   126 (restricted-Yoneda lifting), and the first-cancellation transport
   identity of claim 123 used ONCE, in contradiction form.  The only
   surviving occurrence-sensitive step is that transport identity; the
   only surviving categorical converse is the lifting argument.
2. **A new elementary toolkit** — row transport, the per-position closure
   characterization, and the trace identities — that eliminates the
   suffix-coefficient/occurrence-coefficient apparatus, the mixed-basis
   positivity inductions, the two root-coordinate update sequences, and
   all zero-middle anomaly handling from the main proof.
3. **A sharply documented transport-free residual program.**  Three
   prover rounds attempted to remove claim 123's transport identity
   entirely.  They did NOT close it.  They produced a large family of new
   proved theorems (Sections C-D), four refutations (Section E), and six
   exact residual statements (Section F), each true as a consequence of
   claim 123 and battery-verified, each with a recorded closing strategy.

Claim 124's status is unchanged: `proved/agent`, not owner-checked.  No
self-containment claim is made for the residual program.  Computational
certificates are convention checks in their exact finite scopes
(Section G), not evidence of generality.

## A. Conventions

`A` is a basic finite-dimensional representation-directed algebra over an
algebraically closed field; modules are right modules.  Fix a
Hom-compatible order `X_1 < ... < X_N` on `ind A` (`Hom(X_j, X_i) = 0`
for `j > i`; `End(X_i) = k`).  `H` is the Hom matrix (upper
unitriangular), `K = H^{-1}` the AR mesh matrix:

```text
K e_q = e_q - sum_{r in Theta_q} e_r + e_{p(q)}   (X_q nonprojective)
K e_q = e_q - sum_{r in Theta_q} e_r              (X_q projective),
```

where `p(q)` is the position of `tau X_q` and `Theta_q` the positions of
the summands of the AR middle `theta X_q` (of `rad X_q` at a projective).
`R = (i_1, ..., i_N)` is the orbit word (letter = tau-orbit) in the
Coxeter group `W(Delta)` of the simple orbit graph `Delta` (claim 121:
between consecutive occurrences `p(q) < q` of an orbit `i`, each adjacent
orbit occurs at most once, and the window occurrences of adjacent orbits
are exactly `Theta_q`; missing neighbors lie wholly on one side; position
`q` is a first occurrence of its letter iff `X_q` is projective).

For a position set `D` (deleted) with complement `E` (kept):
`C_a := {a} ∪ D_{>a}` for any position `a`; the word of a position set is
its letter sequence in increasing position order; `D` is *sorted* if it
is the Armstrong `R`-sorted support of its element, equivalently
(recognition criterion, literature) every `C_a` is reduced.  Truncations
`D_{<=t}` of sorted sets are sorted.  `M_D` is the mixed
complementary-basis matrix: identity columns at kept positions,
`K`-columns at deleted positions; columns of `M_D^{-1}` are the
coordinates of the representables in the mixed basis
(`[P_X]` kept, `[S_Z]` deleted) of `K_0(mod(mod A))`.  Claim 127: for
Coxeter-reduced `S`, the ideal factor `(mod A)/[add X_{S^c}]` is a strict
tau-category whose Hom matrix is `K_{SS}^{-1} >= 0`, with restricted
meshes and factor-projectives the segment starts.

## B. The streamlined proof (the new preferred presentation of claim 124)

### B1. Row transport

**Lemma RT (row transport).**  Let `D` be any position set.
(i) For omitted `a` and selected `x > a`:
`(M_D^{-1})_{a,x} = (K_{C_a C_a}^{-1})_{a,x}`.
(ii) For selected `r` and selected `x >= r`:
`(M_D^{-1})_{r,x} = (K_{DD}^{-1})_{r,x} = (K_{D_{>=r} D_{>=r}}^{-1})_{r,x}`.
(iii) At unselected columns `M_D^{-1}` is the identity.

*Proof.*  Write `M_D = I - A` with `A e_x = e_x - K e_x` at selected `x`
and `A e_a = 0` otherwise; `A` is strictly upper triangular because every
entry of `e_x - K e_x` sits at positions `< x`.  So
`M_D^{-1} = sum_k A^k`, and `(A^k)_{v_0, v_k}` is a sum over strictly
ascending chains `v_0 < v_1 < ... < v_k` in which every vertex after
`v_0` is selected (only selected columns are nonzero), with entry product
taken from the columns of `K` at the chain vertices.  A chain starting at
`a` therefore lives in `{a} ∪ D_{>a} = C_a`, uses only rows inside `C_a`,
and never uses column `a` (chains ascend).  The same chain expansion for
`K_{C_a C_a} = I - B` uses identical entries on these chains: columns of
`B` at `x in D_{>a}` are the restrictions of `e_x - K e_x` to rows in
`C_a`, and the only differing column — column `a` — is never used.  This
proves (i); (ii) is the same argument inside `{r} ∪ D_{>r} = D_{>=r}`,
plus the fact that trailing principal blocks of a unitriangular matrix
invert to the corresponding blocks of the inverse.  (iii) is immediate.
qed

### B2. Trace formula and per-position characterization

**Lemma TF (trace formula).**  For any `D` with kept category
`E`, any module `M`: `Hom(A, M)/[add E](A, M) ≅ M/t_E(M)`, where `t_E`
is the trace of `add E` in `M`.  Hence, writing `Cbar = (mod A)/[add E]`,

```text
dim M/t_E(M) = sum over deleted original projectives P of
               dim Hom_Cbar(P, M),
```

and for deleted `x`: `X_x` is a quotient of an object of
`add{X_e : e < x, e not in D}` iff `Hom_Cbar(P, X_x) = 0` for every
deleted original projective `P`.  If moreover `D` is reduced, claim 127
gives

```text
dim X_x - dim t_E(X_x)
  = sum_{P in D projective} (K_{DD}^{-1})_{P,x} =: g_D(x) >= 0.  (L2')
```

*Proof.*  A map `A -> M` factors through `add E` iff its image lies in
`t_E(M)`: one direction is the definition of the trace; conversely a map
with image in `t_E(M)` lifts along an epi `B_0 ->> t_E(M)` with
`B_0 in add E` because `A` is projective.  Decompose `A` into the
indecomposable projectives (basic algebra); kept projectives die in
`Cbar`.  For `M = X_x`: later kept objects admit no nonzero maps to
`X_x`, so `t_E(X_x)` is the trace of the earlier kept objects, and it is
everything iff `X_x` is a quotient of one object of `add(E_{<x})` (the
sum map of finitely many images is the image of the sum).  qed

**Lemma A (per-position characterization).**  The complement `E` is
quotient-closed iff for every `x in D`, `X_x` is not a quotient of an
object of `add{X_e : e < x, e not in D}`.

*Proof.*  (only if) Such a quotient is indecomposable, so quotient
closure would force `X_x in E`.  (if) Let `B in add E`, `B ->> M` epi,
`Y` an indecomposable summand of `M`; then `B ->> Y`.  If `Y = X_y` with
`y in D`: summands `X_e` of `B` with `e > y` have `Hom(X_e, X_y) = 0`,
and `e = y` is impossible (`X_y not in add E`), so the restriction to
the summands with `e < y` is still epi, contradicting the condition at
`y`.  qed

### B3. The main equivalence

**Theorem.**  For every position set `D`:

```text
D is sorted   <=>   M_D^{-1} >= 0   <=>   add X_{D^c} is quotient-closed.
```

*(a) sorted => `M_D^{-1} >= 0`.*  `D` and every `C_a` are reduced
(Armstrong's criterion), so `K_{DD}^{-1} >= 0` and every
`K_{C_a C_a}^{-1} >= 0` by claim 127.  By Lemma RT these matrices
contain every row of `M_D^{-1}` on selected columns, and unselected
columns are the identity.  qed

*(b) `M_D^{-1} >= 0` => quotient-closed.*  This is the categorical
converse of claim 126 (2026-07-18 synthesis, Section 3): effectivity of
the mixed expansions makes every restricted representable effective,
hence projective and representable (the restricted-Yoneda lifting
argument, using AR duality and directedness); the representing objects
assemble into a right adjoint with monomorphic-on-Hom counit, and the
projective-wall dimension count shows an outside indecomposable quotient
would force the counit to be an isomorphism.  Cited, not reproved.

*(c) quotient-closed => `M_D^{-1} >= 0`.*  For any module `Y`, the trace
`t := t_E(Y)` lies in `add E`, giving the exact sequence of functors
`0 -> P_t -> P_Y -> F_Y -> 0` with `F_Y` vanishing on `add E`.  Every
composition factor of `F_Y` is a simple `S_Z`: if `Z` were kept,
`S_Z(Z) != 0` would contradict the vanishing.  So
`[P_Y] = [P_t] + sum m_Z [S_Z]` with `m_Z >= 0` and `t in add E`: an
effective mixed expansion.  Columns of `M_D^{-1}` are exactly these
coordinates, so `M_D^{-1} >= 0`.  qed

*(d) `M_D^{-1} >= 0` => sorted* (contradiction form).  Assume
`M_D^{-1} >= 0`.  What is used from claim 123 (2026-07-17 definitive
note): the Strong Exchange criteria (7.7)-(7.8) — `D` is sorted iff `D`
is reduced and every `{a} ∪ D_{>a}` (`a` omitted) is reduced; if `D` is
nonreduced there are selected `z < x` such that the honest root walk
started at `z` through the selected suffix first cancels at `x`; if `D`
is reduced but not sorted there is an omitted `a` whose honest walk
first cancels at a selected `x` — and the first-cancellation transport
identity (7.4), proved by the operator-difference telescope (7.5)-(7.6)
with the missing-neighbor terms vanishing at first cancellation:

```text
(M_D^{-1})_{start, x} = -1 - sum_{events e} c_e (M_D^{-1})_{e, x},
```

where the events `e` are the omitted occurrences between the start and
`x` at which the honest walk's coordinate `c_e > 0` is erased
(positivity of `c_e` holds because the honest walk is positive before
its first cancellation).  In either failure case every term
`(M_D^{-1})_{., x}` on the right is an entry of the assumed-nonnegative
inverse, so the identity reads `>= 0 = -1 - (>= 0)`, a contradiction.
No separate nonnegativity lemma for the event rows is needed.  Hence
`D` is sorted.  qed

### B4. Assembly of the theorem

By B3, quotient-closed complements are exactly the sorted position sets.
The full deleted set `[N]` has quotient-closed complement `0`, so `[N]`
is sorted; in particular the full orbit word `R` is reduced.  Let `w_A`
be the element it spells, `ell(w_A) = N`.  The Bruhat Subword Property
identifies the elements spelled by reduced subwords of `R` with the
interval `[e, w_A]`; Armstrong sorting selects for each `u <= w_A` its
unique lexicographically first reduced support `left_R(u)`, of size
`ell(u)`.  Hence the quotient-closed subcategories are exactly
`add X_{left_R(u)^c}`, `u <= w_A`, and

```text
R_Q(A;q) = sum_{u <= w_A} q^{N - ell(u)}.
```

Vector-space duality is a contravariant equivalence
`mod A -> mod A^{op}` exchanging quotients with submodules, reversing
the Hom-compatible order, the AR quiver, and the orbit word (`A^{op}` is
again representation-directed).  Applying the classification to `A^{op}`
and reversing identifies submodule-closed subcategories with complements
of the colexicographically maximal (right-sorted) supports
`right_R(u) = reverse(left_{R^{rev}}(u^{-1}))`, so
`R_S(A;q)` equals the same Bruhat sum and
`left_R(u)^c -> right_R(u)^c` is the explicit size-preserving bijection.
The sorting-lattice description (`qcl` is the opposite of Armstrong's
sorting lattice on `[e, w_A]`) uses only this classification plus
Armstrong's sorting order, unchanged from the current write-up.
Changing the Hom-compatible linear extension swaps adjacent commuting
generators and transports supports with their module labels, so nothing
depends on that choice; disconnected algebras split as products.

### B5. What was removed versus the previous architecture

Gone from the main proof: the restriction-defect operator and its
positive cone; the occurrence-coefficient/suffix-coefficient apparatus
(old Sections on `mu_D(a,x)` and the two root-coordinate update
sequences); the greedy complementary-basis row recurrence and response
formalism; separate event-row nonnegativity; all zero-middle anomaly
case analysis (subsumed by RT + 127 and by D' below); the two-sided
Hom-rigidity lemma (already removed in 2026-07-18); the coefficientwise
graded word-mesh inverse.  Retained: claim 121 (ladder geometry), claim
122 (interval-word lemma, inside claim 127's proof), claim 127, claim
126's categorical converse (in (b)), claim 123's transport identity and
exchange criteria (in (d), contradiction form), Armstrong and Bruhat
literature.  New: Lemmas RT, TF, A.

## C. The incremental architecture (discovery layer; all proved this campaign)

The streamlined proof was found through an incremental reorganization
which is durable in its own right.  All statements below are
`proved/agent` (this campaign); "transport-free" always means
independent of claim 123; some items cite claim 126's converse, which is
independent of claim 123.

**Increment framework.**  Both families — deleted sets of
quotient-closed complements (`F_Q`) and sorted sets (`F_S`) — are closed
under truncation, and membership is a conjunction of one legality
condition per selected position depending only on the earlier part
(Lemma A for `F_Q`; Armstrong for `F_S`).  Hence `F_Q = F_S` reduces to
the *increment comparison* at a sorted base `D_0` with quotient-closed
complement and one new top position `m`: `legal_Q(D_0,m)` ("`X_m` not a
quotient of an object of `add` of the earlier kept modules") iff
`legal_S(D_0,m)` ("`D' := D_0 ∪ {m}` sorted").  At projective `X_m` both
hold automatically (an epi onto a projective splits; a letter with no
earlier occurrence keeps its simple-root coordinate 1).  The increment
comparison is a THEOREM (it follows from B3, hence routes through claims
123+126); its transport-free status is exactly the residual program of
Section F.

Standing increment data below: `D_0` sorted, `X_m` nonprojective,
`i = i_m`, `p = p(m)`, `Theta_D := Theta_m ∩ D_0 = {z_1 > ... > z_s}`
(letters `l_j`, distinct, adjacent to `i`, one per window), `D' = D_0 ∪
{m}`; Case A: `p not in D_0`; Case B: `p in D_0`.  Backward walk:
`v_b = pi(D_0 ∩ (b,m))(alpha_i)` (rightmost letter first); a *witness*
is an omitted `b` with `v_b = alpha_{i_b}`.  `h(a,x) :=
(K_{C_a C_a}^{-1})_{a,x} >= 0` (claim 127; `C_a` is reduced since `D_0`
is sorted).  `g_S` as in (L2').

**Lemma D' (mesh-layer trace; transport-free).**  With
`pi : theta X_m ->> X_m` the almost-split epi:
`t_{E'}(X_m) = pi(t_{E'}(theta X_m))`; trace commutes with finite direct
sums; kept middles contribute their whole summand; deleted middles `Z`
satisfy `t_{E'}(Z) = t_{E_0}(Z)` (no maps back from `X_m`).  Hence
`X_m` is covered by earlier kept modules iff the induced map

```text
Cbar_0(A, tau X_m) --> ⨁_{Z in Theta_D} Cbar_0(A, Z)
```

is surjective (`Cbar_0` = the `D_0`-factor; `Cbar_0(A, W) ≅
W/t_{E_0}(W)` by TF, zero on kept objects).  Case split: if `p not in
D_0` the domain is zero, so covered iff `Theta_D` is empty (M1,
2420/2420 verified); if `p in D_0` and `Theta_D` is empty, covered holds
automatically — the zero-middle configuration is trivial in this
architecture (M2, 1018/1018).  Properness of the deleted traces uses
quotient-closure of `E_0` (Lemma A at the base).

**Transfer and recursion (transport-free).**  L3 (transfer): for reduced
`S` and `W in S`, `g_S(W) = g_{S_{<=t}}(W)` for any `t >= W` (maps
through later objects vanish backwards; truncations of reduced sets are
reduced).  L4 (g-recursion): `g_S K_{SS} = alpha^T` gives, at `q in S`:
`g_S(q) = [q projective] + sum_{r in Theta_q ∩ S} g_S(r)
- [p(q) in S] g_S(p(q))`.  (R1) (one-step formula): for reduced `D'`,

```text
g_{D'}(m) = sum_{Z in Theta_D} g_{D_0}(Z) - [p in D_0] g_{D_0}(p),
```

obtained by applying L4 to `S = D'` at `q = m` (`Theta_m ∩ D' =
Theta_D`) and replacing `g_{D'}` by `g_{D_0}` on `D_0` via L3.

**Witness theory (transport-free).**  W1: for reduced `D'`, `D'` is
sorted iff there is no witness.  (For omitted `a`, `C_a` is reduced by
sortedness of `D_0`, so `C_a ∪ {m}` is nonreduced iff
`w_a(alpha_i) = alpha_{i_a}` with `w_a` the tail product: a simple
reflection sends a positive root negative only from its own simple root,
and the tail states are positive because suffixes of the reduced `D'`
are reduced; conditions at selected `a` are suffix conditions, vacuous.)  W2: no witness lies above `p` (only
`s_i` changes the `i`-coordinate; no `i`-occurrence in `(p,m)`).  W3
(Case A): `p` is a witness iff `Theta_D` is empty; if `Theta_D != {}`
with top `z_1`, the state below `z_1` is `alpha_i + alpha_{l_1}` and the
`l_1`-coordinate survives to `p`.

**Theorem 9.1 (positive direction at an increment; transport-free).**
If `D'` is sorted then `E'` is quotient-closed, `X_m` is not covered,
and `g_{D'}(m) > 0`.  Proof: rows of `M_{D'}^{-1}` are nonnegative by RT
+ Armstrong + 127 (as in B3(a)); claim 126's sharp converse
(`U >= 0` and `alpha^T S >= 0` suffice) gives closure; Lemma A and (L2')
finish.  Via (R1) this is (B1): sorted Case B has
`sum_Z g_0(Z) > g_0(p)`.

**Theorem 10.1 (psi-formula; transport-free) and visibility.**  For
omitted `a` with `C_a` reduced, row `a` of `M_{D'}^{-1}` equals
`h(a, .)` at selected columns `< m` and at column `m` equals

```text
psi_a(m) = sum_{r in Theta_m ∩ C_a} h(a,r) - [p in C_a] h(a,p).
```

(Leading blocks invert to leading blocks; expand the inverse against the
`m`-column of `K` restricted to `C'_a := C_a ∪ {m}`.)  Corollary 10.2:
row `a` has a negative entry iff `psi_a(m) < 0`; in Case A every witness
`a < p` has `p not in C_a`, hence a NONNEGATIVE row (invisible;
387/387); the `p`-witness is always visible with value exactly `-1`; in
Case B visibility at `a` is the strict inequality
`sum_Z h(a,Z) < h(a,p)`.

**Location and bridging theorems (transport-free; from the Lemma-F
analysis).**  Location: if `K_{D'D'}^{-1} >= 0`, every negative entry of
`K_{C'_a C'_a}^{-1}` lies in row `a` (row `m` is the last row; selected
rows are suffix blocks of `K_{D'D'}^{-1}`).  Bridging: an omitted `a`
with `K_{C'_a C'_a}^{-1}` not `>= 0` must have the next occurrence of
its orbit letter inside `C'_a` (run-merging).  Proof of the tail step in
the corrected form: the tail set `T = D'_{>a}` indexes a trailing
principal block of `K_{D'D'}`, so `K_{TT}^{-1}` is the corresponding
block of `K_{D'D'}^{-1} >= 0`, and claim 122 makes the split word of `T`
reduced; if `a`'s letter never recurs in `C'_a`, prepending it cannot
create split-nonreducedness (its simple-root coordinate stays 1), so
`K_{C'_a C'_a}^{-1} >= 0`, a contradiction.

**Splitting and inversion-root identification (transport-free).**  (S1):
for `b <= p`,

```text
v_b = x_b + sum_{j=1}^{s} y^j_b,
y^j_b = pi(D_0 ∩ (b, z_j))(alpha_{l_j}),
x_b   = pi(D_0 ∩ (b, p))(alpha_i)        (p omitted),
x_b   = -pi(D_0 ∩ (b, p))(alpha_i)       (p selected),
```

proved by peeling the windows with claim 121's one-per-window facts
(5208/5208 verified).  (INV): walk states with selected targets are
inversion roots of the reduced suffix word `(D_0)_{>b}`.  (WR): a
witness `b* < p` with `s >= 1` yields, in the inversion set of
`(D_0)_{>b*}`,

```text
beta_{z_1} + ... + beta_{z_s} - beta_t = alpha_{i_{b*}},        (‡)
```

with `t` the flip of the pruned `x`-walk, `b* < t <= p`, `t = p` exactly
in Case B, while sortedness keeps `alpha_{i_{b*}}` OUT of that inversion
set.  Biconvexity alone does not refute (‡) — the same relation occurs
legitimately in Case B.

**Descent and localization for nonreduced increments (transport-free).**
R3.1: in Case A, the psi-formula (valid whenever `C_a` is reduced —
no reducedness of `D'` needed) makes every omitted row except `a = p`
nonnegative; so the only possible Case-A witness is `p`, with
`psi_p(m) = sum_j h(p, z_j) - 1`.  R3.2: if `p in D'` and no middle
survives in `D'`, then `(K_{D'D'}^{-1})_{p,m} = -1` (such instances are
Case 1).  R3.3 (descent): if `D'` is old-nonreduced and `p` is omitted,
the virtual increment `((D_0)_{<p}, p)` is again old-nonreduced; the
descent along the tau-orbit of `X_m` terminates at a Case-B instance
(it cannot reach the first `i`-occurrence).  322/322 and 104/104.

**The (N2) module reduction (transport-free).**  Theorem 14.1 (coker
identification): for omitted `a` with `C_a` reduced, `V = X_a`,
`iota* : Hom_Cbar(V, X_p) -> Hom_Cbar(V, theta X_m)` post-composition
with the AR mono:
`-psi_a(m) = dim ker(iota*) - dim Hom_{Cbar+}(V, X_m)`, where `Cbar+`
is the (generally nonreduced) `C'_a`-factor; for reduced `C'_a`,
`ker(iota*) = 0`.  Theorem 15.1 (superset principle): if some reduced
`S` containing `C'_{a*}` has `(K_{SS}^{-1})_{a*,m} = 0`, then
`Hom_{Cbar+}(V, X_m) = 0` and `psi_{a*}(m) <= 0`.  Lemma 15.2: an
omitted `q` in `(a*, m)` always exists (else `C'_{a*}` is a contiguous
infix of the reduced `R`, hence reduced).  Correction calculus: for a
good `q` (with `S_q := C'_{a*} ∪ {q}` reduced of vanishing corner), the
through-`q` corrections `c(x) := (K_{S_q S_q}^{-1})_{a*,x} - h(a*,x)`
are `>= 0` and satisfy `-psi_{a*}(m) = sum_{Z in Theta_D} c(Z) - c(p)`.

**Case-A exclusion partials (transport-free; round 3).**  P4
(nested-prefix theorem): for selected `r` and omitted `b < r`,
`pi(D_0 ∩ (b,r))(alpha_{i_r}) != alpha_{i_b}` — inversion sets of
prefixes are nested inside the suffix word's inversion set, which
sortedness at `b` keeps `alpha_{i_b}` out of (21834/21834).  P1/P1': a
Case-A witness with `s >= 1` forces the pruned walk negative, hence the
virtual increment `((D_0)_{<p}, p)` nonreduced; so (N1) holds whenever
that virtual word is reduced, in particular whenever `tau X_m` is
projective (430/430).  P2: any surviving witness sits strictly below the
second `i`-occurrence `p_2`, with exact shape pinned by `i`-coordinate
rigidity.  P3: guard letters — a middle letter with no (selected)
occurrence below `z_j` blocks witnesses below `z_j` (resp. pins their
letter).  FLIP: a witness makes the flip `t` a W1-witness of the
truncated virtual increment `(D_0 ∩ (t,p), p)`, whose window
prepend-words are all reduced.

## D. Status of the increment comparison

Positive direction (sorted increment => not covered): transport-free
(Theorem 9.1; uses claim 126's converse and claim 127).  Negative
direction (nonsorted increment => covered): proved via claims 123 + 126
(easy half) + Lemma A localization; its transport-free replacement is
complete EXCEPT the residuals of Section F, distributed as: reduced
Case A = (N1); reduced Case B = (N2); nonreduced = (EX-A') + (EX-B').

## E. Refutations and durable obstructions (this campaign)

1. **Naive full-theta knitting is false.**  Resolving deleted middles by
   whole AR middles until projectives characterizes neither coverage nor
   sortedness: a stuck deleted projective can be redundant.  Witnesses:
   `A3lin` increments `(1,3,4)` and `(0,1,3,4)`; 55 mismatches on
   `D5binom` (battery T3 statistics).  The corrected criterion is Lemma
   D' (trace-quotients, not full middles).
2. **The pruned/honest dictionary (COEF) is false.**  "Columns of
   `K_{D'D'}^{-1}` equal honest-walk coefficients" fails in 2343 reduced
   increments (first: `A3lin`, `D' = {0,4}`); all mismatches sit at or
   below omitted-occurrence resets.  Consequently NO reset-free walk
   formula bridges the Coxeter walk (reducedness, witnesses) and the
   factor category (Homs, `g`); this is the principled irreducibility
   statement for the retained transport identity.
3. **The telescope stop-type hypothesis is false.**  Whether the
   `i`-orbit descent through selected occurrences reaches the orbit
   projective does not discriminate sorted from nonsorted reduced
   Case-B increments (`probe_gapB.py`: 226 nonsorted and 527 sorted
   reach it; 244/303 stop at an omission).
4. **The largest-omission shortcut for (SUP-E) is false.**  The largest
   omitted `q in (a*, m)` yields a reduced `S_q` only in 316 of 470
   instances; the existential form is the correct statement.
5. **Structural insight.**  Case-A witnesses below `p` are
   module-invisible (their `M_{D'}^{-1}`-rows are nonnegative), and
   (COEF) is false; so the remaining residue can be closed neither by
   row-positivity/factor-Hom arguments alone nor by reset-free walk
   arguments.  Any transport-free closure must prove the inversion-set
   impossibility (‡-A) / identities directly, or realize the resets by
   module-level epis.

## F. The transport-free residual program (exact statements)

Each statement below is TRUE (a consequence of claim 123 via Section B),
battery-verified in the stated scope, and OPEN as a transport-free
claim.  Together they are precisely what separates the campaign from a
fully claim-123-free proof.

- **(N1)** Case A, `D'` reduced, not sorted `=> Theta_D = {}`.
  Proved sub-cases: reduced virtual increment; projective `tau X_m`
  (P1/P1'); the remainder is
  **(N1-res)**: nonreduced virtual increment, `s >= 1`: no witness below
  `p_2`.  Verified: zero instances of (witness, `s >= 1`) across all 13
  algebras (with 1340 `s = 0` witnesses at `p`).
- **(N2)** Case B, `D'` reduced, not sorted, `a*` the rightmost witness:
  `sum_{Z in Theta_D} h(a*, Z) < h(a*, p)`.  Reduced to
  **(SUP-E)** (some omitted `q in (a*, m)` has `S_q` reduced; 470/470),
  **(COR)** (every reduced `S_q` has vanishing `(a*, m)`-corner;
  no exception), and the **strict imbalance**
  `sum_Z c(Z) > c(p)` (equivalently `ker(iota*) != 0`; 470/470).
  The "<=" half of (N2) follows from (SUP-E) + (COR) alone
  (Theorems 14.1 + 15.1).
- **(EX-A')** `D'` old-nonreduced, `p` omitted `=> s = 0` (then the
  witness is `p` with value `-1`; 322/322).
- **(EX-B')** `D'` old-nonreduced, `p` selected, split-reduced (Case 2;
  then `s >= 1` by R3.2) `=>` some omitted `a < p` has `h(a,p) >= 1`
  and `h(a, z_j) = 0` for all `j` (104/104; empirically unique with
  `h(a,p) = 1`).

Recorded closing strategies: (i) localize the grand induction to
*interval-sorted bases* so FLIP's truncated virtual increment becomes a
legitimate smaller instance and the witness descends on window length
(the inheritance failure below the flip is exactly why localization is
needed); (ii) rank-2 parabolic projections of (‡) onto the
`{i, l_j}`-subsystems, using one-per-window and sortedness of all
`C_a`-projections; (iii) run-merging/mesh combinatorics at the specific
pair `(p, {z_j})` for (EX-B') and the strict imbalance (the
root-relation -> Hom-relation bridge); (iv) a composition-pairing lower
bound `c(Z) >= h_S(a*, q) * something(q, Z)` for the imbalance; (v) the
`i`-orbit run telescope with a path bijection for (UR-B) (naive
stop-type already refuted).

Every witness value observed across the entire battery equals exactly
`-1` (2302 reduced + 426 nonreduced instances), suggesting a common
"unique minimal illegal extension" mechanism behind all residuals.

## G. Computational certificates

- Experiment: `experiments/op-invariance/incremental_architecture_battery.py`
  (13 algebras over GF(2): `A2`, `A3lin`, `A3fork_in`, `A3fork_out`,
  `A3rad2`, `A4lin`, `A4rad2`, `A4ab`, `D4in`, `D4out`, `square`,
  `A5rad2`, `D5binom`; GF(3) re-runs of the increment equivalence on
  `A3fork_in`, `A3rad2`, `square`).  Data:
  `data/op-invariance/incremental_architecture_battery.json`.  Summary:
  `results/op-invariance/incremental_architecture_battery.md`.
- The finer per-theorem probes cited above (`probe_lemmaE.py`,
  `probe_exE.py`, `probe_N2.py`, `mine_c0.py`, `verify_sup.py`,
  `verify_exist.py`, `lemmaF_probe.py`, `exF_probe.py`,
  `probe_exF2.py`, `probe_s1.py`, `probe_coef.py`, `probe_n1.py`,
  `probe_gapB.py`, `mine_structure.py`) live in the campaign scratch
  directory `.research-scratch/op-invariance/2026-07-20-followability/`
  together with the full round-1/2/3 documents (`lemma-E-proof.md`,
  `lemma-F-proof.md`, `unified-residual-proof.md`, `n1-proof.md`);
  scratch is non-canonical and disposable — everything load-bearing is
  consolidated in this note.
- All GF(2)/GF(3) module computations are convention checks in their
  exact finite scopes.  The Coxeter-side computations are field-free.

## H. Proposed ledger changes

- Add **claim 128** (proved/agent): per-position closure
  characterization (Lemma A), trace formulas (TF, (L2')), the mesh-layer
  trace criterion (Lemma D' with the M1/M2 case split and the trivial
  zero-middle configuration), the increment framework
  (truncation-closure, legality decomposition, projective base case),
  transfer L3, g-recursion L4, and the one-step formula (R1).
  Dependencies: 121, 127.
- Add **claim 129** (proved/agent): the row-transport lemma RT and the
  three-line positive direction (sorted `=> M_D^{-1} >= 0`), with the
  location and bridging theorems.  Dependencies: 122, 127, Armstrong
  (literature).
- Add **claim 130** (proved/agent for all listed theorems; the residual
  program `verified-computationally` + consequences of 123): increment
  comparison status, witness theory W1-W3, psi-formula and visibility,
  Theorem 9.1, splitting (S1), inversion-root identification and (‡),
  descent R3.1-R3.3, coker identification 14.1, superset principle 15.1,
  correction calculus, P1-P4 and FLIP, the four refutations, and the
  exact residual statements (N1-res), (SUP-E), (COR), strict imbalance,
  (EX-A'), (EX-B').  Dependencies: 121, 122, 123, 126, 127, 128, 129.
- Update **claim 124**: record the streamlined four-part proof (Section
  B) as the preferred presentation; dependencies now
  {121, 122, 123 (transport identity + exchange criteria only, used
  once in contradiction form), 126 (categorical converse only), 127,
  128, 129}; note the removed machinery.
- Update **claim 123**: its load-bearing residue for claim 124 is the
  first-cancellation transport identity (7.4)-(7.6) and the exchange
  criteria (7.7)-(7.8); the greedy complementary-basis framing and row
  recurrences are otherwise superseded by claim 129.
- Update **claim 126**: load-bearing residue is the categorical converse
  (restricted-Yoneda lifting, right adjoint, projective wall); the
  right-cancellation/antimatroid shelling is superseded by the shorter
  Lemma A route (claim 128) but remains correct.
- Rewrite opportunity **O17**: the occurrence-coordinate calculation is
  now a single transport identity used once in contradiction form, with
  a principled irreducibility statement ((COEF) refutation,
  invisibility); the open target is the residual program of claim 130
  with its five recorded closing strategies; best next discriminators:
  the interval-sorted localized induction and the rank-2 projection of
  (‡).
