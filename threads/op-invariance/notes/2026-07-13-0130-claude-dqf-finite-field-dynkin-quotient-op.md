Date: 2026-07-13 01:30 JST
Agent: claude
Type: proof

# Theorem DQ-F: graded OP for every factor algebra of a representation-finite hereditary algebra over a finite field

Independent OP campaign (owner-directed 2026-07-13, session
`claude-op-independent-20260713`; separate from the codex ultra campaign).
This note performs exactly the "separate valued/folded audit" that the
Dynkin-quotient audit (`2026-07-12-2152-codex-dynkin-quotient-op-audit.md`)
demanded before any field-scope enlargement, and proves the folded theorem.

Conventions as in the op-invariance ledger header: right modules,
`L_Q`/`L_S` = quotient-/submodule-closed subsets of `ind`, closure under
quotients of DIRECT SUMS, `R_S(A) = R_Q(A^op)` by D-duality (the trivial
half). ORT §9 works with left modules; every ORT citation below is applied
to the pair `(H, H^op)` symmetrically, so the side bookkeeping cancels (the
final statement is symmetric under `A <-> A^op`).

## 0. The theorem

> **THEOREM DQ-F.** Let `F` be a finite field, `H` a representation-finite
> hereditary finite-dimensional `F`-algebra, and `A = H/I` for an arbitrary
> two-sided ideal `I` (vertices may be killed). Realize `H = (Fbar Q)^{F_sigma}`
> (ORT §9/DDPW; `Q` is then a disjoint union of Dynkin quivers, `sigma` a
> quiver automorphism). Let `W = W_Q` (simply-laced Weyl group),
> `W_sigma = <s_[i]>` the folded group, `N_sigma = |ind H|` the number of
> `sigma`-orbits of `ind Fbar Q`. Then `A` satisfies graded OP:
>
> ```text
> R_Q(A;q) = R_S(A;q)
>          = sum_{v in W_sigma, b <=_W v} q^(N_sigma - ell_sigma(v)),   (DQ-F)
> ```
>
> where `b in W_sigma` is the element of the unique reduced subword formed
> by the missing positions of `ind(A)` in an AR-reading word for `w_0(W)`
> (Section 4), `<=_W` is Bruhat order of `W` restricted to `W_sigma`, and
> `ell_sigma` is the length of the Coxeter system `(W_sigma, {s_[i]})`.

Specializations: all quotients of type `B_n`, `C_n`, `F_4`, `G_2` species
over finite fields — the first non-simply-laced quotient class with proved
OP; for split `H = FQ` this is Theorem DQ over a non-algebraically-closed
field. The hereditary case `I = 0` recovers the folded Poincare polynomial
(note `2026-07-11-1701`, Theorem A/B finite-field part).

New relative to the repo: ledger row 1's finite-field clause is hereditary
only (and was marked unverified); note `2026-07-11-1701` proved the
hereditary finite-field count and graded statements; Theorem DQ
(`2026-07-12-2126` + audit `2026-07-12-2152`) is algebraically closed only
and its audit explicitly forbade field-scope enlargement without this
audit. No prior note or CODEX milestone covers folded quotients (grep
check 2026-07-13).

## 1. Inputs and their verification status

All ORT citations are to the audited local source
`references/items/papers/oppermann-reiten-thomas-quotient-closed-subcategories-of-quiver-representations/source/arxiv_2014-01-10.tex`
(published: Compositio Math. 151 (2015) 568-602).

- **(ORT-main)** Cofinite quotient-closed subcategories of `mod Fbar Q`
  correspond to lexicographically leftmost reduced subwords; the missing
  set has exactly `ell(w)` indecomposables. Lines 404-420, 453-500,
  1726-1747. proved/literature (audited 2026-07-11/12, rows 1 and DQ).
- **(ORT-fold)** §9: `setupt` line 2322 ([DDPW Thm 3.40]: every hereditary
  algebra over a finite field is `(Fbar Q)^{F_sigma}`); `equiv` line 2374
  ([DDPW 2.16]: `F`-stable modules ≃ `H`-modules); `indec` line 2401
  ([DDPW 2.20]: indecomposable `F`-stable modules = twist-orbit bundles
  `wt M`, giving `ind H <-> {sigma-twist-orbits of ind Fbar Q}`); the two
  §9 propositions (lines 2502-2534: for cofinite quotient-closed `C` in
  `mod H`, the forgetful orbit-union `wt C` is cofinite quotient-closed in
  `mod Fbar Q`; line 2538 `conprop`: every orbit-union cofinite
  quotient-closed subcategory arises this way); `fqmain` line 2487 with its
  proof (lines 2552-2580: the leftmost word of an orbit-union subcategory
  groups into `W_sigma`-letters, and conversely the leftmost word of
  `v in W_sigma` uses each orbit-block all-or-nothing). proved/literature.
- **(St)** `(W_sigma, {s_[i]})` is again a Weyl group — ORT lines
  2470-2480 citing [St] (Steinberg). Used only through ORT's published
  assertion, as a Coxeter system on the generators `s_[i]`.
- **(DQ core)** Lemma B (bifeasible subword is unique), Lemma C (the
  contraction is Bruhat), and the factor-algebra passage — note
  `2026-07-12-2126`, §§2-3. Independently reproved: claude 2026-07-13
  (line-by-line; the exchange argument, the subword-criterion argument,
  and the `L_Q(H/I) = {C in L_Q(H) : C subset S}` passage all check).
- **(ADE heap + dual order)** All AR-compatible readings of a Dynkin AR
  quiver are commutation-equivalent reduced `w_0`-words; duality sends the
  reading to the reverse-star word with
  `<E^vee>_(omega^vee) = delta(<E>_omega^(-1))` (2.1), and submodule-closed
  subcategories have colex-rightmost missing sets (2.2) — audit
  `2026-07-12-2152` §§1-2. Independently verified: claude 2026-07-13 (the
  strip/heap argument, the endpoint identity `tau^(-m_i)P_i = I_(i*)`, and
  the (2.1) computation check; Armstrong's commutation lemma is cited from
  the audited local source).
- **(op-realization)** `H^op ≅ (Fbar Q^op)^{F_sigma}` with the same vertex
  orbits, and `W_{Q^op} = W_Q`, `W_{Q^op,sigma} = W_{Q,sigma}` literally —
  note `2026-07-11-1701`, Theorem A(ii). Independently reproved: claude
  2026-07-13 (the three steps `(B^{F})^op = (B^op)^{F}`, path reversal
  intertwining `F_sigma`, and the folded-generator identity all check).

No other inputs are used. In particular the proof below does NOT use the
Frobenius-descent isomorphism `Fbar ⊗_F H ≅ Fbar Q` (the transport in
Section 2 is arranged to be descent-free), and does not assume that Bruhat
order restricted to `W_sigma` is the folded Bruhat order.

## 2. Descent-free transport to sigma-stable subcategories

Fix `H = (Fbar Q)^{F_sigma}` rep-finite. Since twist-orbits are finite
(ORT line 2390, [DDPW Prop 2.13]) and `ind H <->` twist-orbits (ORT
`indec`), `ind Fbar Q` is finite, so `Q` is a disjoint union of Dynkin
quivers and every subcategory is cofinite. Note `sigma`-orbits of vertices
are antichains: `Q` acyclic admits a height function constant on orbits,
so adjacent vertices lie in distinct orbits (this is ORT's standing
non-adjacency, line 2476).

Let `A = H/I`. Define

```text
Sbar := union of the twist-orbits corresponding to ind A ⊆ ind H .
```

**Lemma T (transport).**
1. `Sbar` is quotient-closed and submodule-closed in `mod Fbar Q`.
2. `C |-> wt C` (forget the `F`-structure, close under summands) is a
   bijection from `L_Q(A)` onto
   `{D in L_Q(Fbar Q) : D an orbit-union, D ⊆ Sbar}`, and
   `|C| = #orbits(wt C)`.
3. The same holds on the S side after replacing `(H, I, Q)` by
   `(H^op, I^op, Q^op)` via (op-realization) and D-duality.

*Proof.* (2) `mod A ⊆ mod H` is closed under submodules and quotients
(subquotients of `I`-annihilated modules are `I`-annihilated; this uses
quotients of direct sums correctly, as in DQ §3). Hence
`L_Q(A) = {C in L_Q(H) : C ⊆ ind A}`, closures agreeing in `mod A` and
`mod H`. By the §9 forward proposition, `wt C` is an orbit-union member of
`L_Q(Fbar Q)`; it lies in `Sbar` orbit-wise by definition of `Sbar`.
Conversely, by `conprop` an orbit-union `D in L_Q(Fbar Q)` with
`D ⊆ Sbar` equals `wt C` for some `C in L_Q(H)`; its orbits lie in `Sbar`,
so `C ⊆ ind A`, and `C` is quotient-closed in `mod A` by restriction.
Injectivity and the grading are the `indec` bijection.
(1) Quotient-closedness: apply the forward proposition to
`C = ind A in L_Q(H)`. Submodule-closedness: `D(Sbar)` is the orbit-union
of `ind(A^op) in L_Q(H^op)` — here `D(X^{[F]}) ≅ (DX)^{[F]}` because both
sides are indecomposable `Fbar Q^op`-modules with the same
(`sigma`-permuted) dimension vector, and Dynkin indecomposables are
determined by their dimension vectors — so the forward proposition for
`H^op = (Fbar Q^op)^{F_sigma}` makes `D(Sbar)` quotient-closed in
`mod Fbar Q^op`, i.e. `Sbar` submodule-closed in `mod Fbar Q`.
(3) is the same argument verbatim. ∎

**Lemma W (Weyl selection).** The orbit-union members of `L_Q(Fbar Q)` are
exactly `{C_v : v in W_sigma}` under (ORT-main), and the missing position
set of such `C_v` in any orbit-consecutive AR-reading word `omega` (defined
below) is a union of full orbit-blocks.

*Proof.* This is the content of `fqmain`'s published proof: forward, the
leftmost missing word of an orbit-union subcategory groups into
`W_sigma`-letters, so its ORT index is a product of `s_[i]`, i.e. lies in
`W_sigma`; conversely, for `v in W_sigma` the greedy leftmost subword uses,
from each orbit of reflections, all or none — so the missing module set of
`C_v` is a union of twist-orbits and `C_v` is an orbit-union. Block
structure: choose the reading word `omega` so that each `sigma`-orbit of
AR-vertices is consecutive; this is possible because a `sigma`-orbit
`{tau^(-a)P_i : i in [i]}` is an antichain of the AR quiver (arrows join
adjacent Dynkin labels; orbit vertices are non-adjacent), and `sigma` is an
automorphism of the AR quiver. By the (ADE heap) audit, `omega` is a
legitimate reduced AR word in the same commutation class, and missing sets
transport to leftmost reduced `omega`-subwords. A `sigma`-stable missing
module set meets each orbit-block fully or not at all. ∎

## 3. The folding length package (new, self-contained)

Throughout, `v in W_sigma` acts on the root space commuting with the graph
automorphism `sigma` (each generator `s_[i]` does). Orbit vertices are
pairwise non-adjacent, hence orthogonal: for `m ≠ m'` in one orbit,
`<alpha_m, alpha_m'^vee> = 0`.

**Claim 1 (orbit sign-coherence).** For `u in W_sigma` and a vertex orbit
`[i]`: either `u(alpha_m) > 0` for all `m in [i]` ("ascent-orbit") or
`u(alpha_m) < 0` for all `m in [i]` ("descent-orbit"). Moreover
`ell_W(u s_[i]) = ell_W(u) + |[i]|` in the first case and
`ell_W(u) − |[i]|` in the second.

*Proof.* `u(alpha_{sigma m}) = sigma(u(alpha_m))` and `sigma` preserves
positivity, giving coherence on the orbit. For the length: multiply by the
commuting reflections `s_m` (`m in [i]`) one at a time; at each step the
current element sends the next `alpha_{m'}` to `u(alpha_{m'})` (the
already-used `s_m` fix `alpha_{m'}` by orthogonality), so each step changes
`ell_W` by `+1` (resp. `−1`). ∎

**Lemma FL (P1/P2, joint induction on `ell_sigma`).** For `u in W_sigma`:

- (P1) every `W_sigma`-reduced expression `u = s_[i_1]…s_[i_k]` is *tight*:
  `ell_W(u) = sum_j |[i_j]|`;
- (P2) `[i]` is a descent-orbit of `u` (Claim 1) iff
  `ell_sigma(u s_[i]) = ell_sigma(u) − 1`.

*Proof.* Induction on `n = ell_sigma(u)`; base `u = e` trivial.
(P1) at level `n`: the length-`(n−1)` prefix `u'` is `W_sigma`-reduced,
tight by IH; `ell_sigma(u' s_[i_n]) = n` forces, by IH-(P2) applied to
`u'`, that `[i_n]` is an ascent-orbit of `u'`; Claim 1 adds `|[i_n]|`.
(P2) at level `n`, direction (⇐): if `ell_sigma(u s_[i]) = n−1`, extend a
`W_sigma`-reduced expression of `v = u s_[i]` by `s_[i]` to get a reduced
expression of `u`, tight by (P1) (just proved at level `n`) — so
`ell_W(u) = ell_W(v) + |[i]|`, i.e. `ell_W(u s_[i]) < ell_W(u)`, and by the
Claim 1 dichotomy `[i]` is a descent-orbit of `u`.
Direction (⇒): let `[i]` be a descent-orbit of `u` and suppose
`ell_sigma(u s_[i]) = n+1`. Apply (⇐) at level `n+1` to `w = u s_[i]`
(legitimate: (⇐) at a level uses (P1) at that level, whose proof uses only
strictly lower IH): since `ell_sigma(w s_[i]) = n = (n+1) − 1`, `[i]` is a
descent-orbit of `w`. But for `m in [i]`,
`w(alpha_m) = u s_[i](alpha_m) = u(−alpha_m) = −u(alpha_m) > 0`
(orthogonality within the orbit gives `s_[i](alpha_m) = −alpha_m`),
contradicting descent. By the parity of Coxeter lengths,
`ell_sigma(u s_[i]) = n−1`. ∎

**Lemma GR (grading).** Let `v in W_sigma` and let `X` be ANY position set
in `omega` which (i) is a union of full orbit-blocks, (ii) is a reduced
`W`-subword for `v` (`|X| = ell_W(v)`). Then the block-grouped expression
of `v` is `W_sigma`-reduced and `#blocks(X) = ell_sigma(v)`.

*Proof.* The grouped expression has block-sum `|X| = ell_W(v)`, i.e. it is
tight; tightness forces every prefix step to be a Claim 1 ascent (any
descent step makes the total `< sum`). By (P2), each step raises
`ell_sigma` by exactly 1, so `ell_sigma(v) = #blocks(X)`. ∎

## 4. Assembly: the Q side

Fix the orbit-consecutive AR reading `omega` of Lemma W (a reduced
`w_0`-word, length `N = ell(w_0)`, positions <-> `ind Fbar Q`). By Lemma T,
`Sbar` is quotient- and submodule-closed in `mod Fbar Q`; by (ORT-main) and
the audit's (2.2), its missing position set `B` is simultaneously the
leftmost and the rightmost reduced `omega`-subword for its element `b`.
By (DQ core) Lemma B, `B` is the UNIQUE reduced subword for `b`; by
Lemma W applied to `Sbar` (an orbit-union), `b in W_sigma` and `B` is
block-graded, so `ell_sigma(b) = #blocks(B)` (Lemma GR).

By (DQ core) Lemma C, for every `v in W`:

```text
C_v ⊆ Sbar   iff   b <=_W v .
```

Combining with Lemmas T and W:

```text
L_Q(A)  <->  { v in W_sigma : b <=_W v } ,
```

and the `A`-grading of the subcategory attached to `v` is

```text
#orbits(C_v) = N_sigma − #blocks(missing(C_v)) = N_sigma − ell_sigma(v)
```

by Lemma GR (the missing set of `C_v` is block-graded by Lemma W and its
position set is a reduced subword for `v` by (ORT-main) plus the heap
transport). This proves

```text
R_Q(A;q) = sum_{v in W_sigma, b <=_W v} q^(N_sigma − ell_sigma(v)).   (4.1)
```

## 5. The S side and the comparison

`R_S(A;q) = R_Q(A^op;q)` by D-duality. Apply Section 4 to
`(H^op, I^op, Q^op, sigma)` — legitimate by (op-realization) — with the
reverse-dual reading `omega^vee` (an AR reading for `Fbar Q^op`, in the
correct commutation class by the audited §2). This gives

```text
R_Q(A^op;q) = sum_{u in W_{Q^op,sigma}, b^op <=_W u} q^(N_sigma − ell_sigma(u)),
```

with `W_{Q^op,sigma} = W_{Q,sigma}` as the same subgroup of `W = W_{Q^op} =
W_Q` on the same generators, and the same `ell_sigma` (op-realization).
The missing positions of `Sbar^op = D(Sbar)` in `omega^vee` are `B^vee`,
so by the audited identity (2.1):

```text
b^op = <B^vee>_(omega^vee) = delta(b^(-1)),
```

where `delta(s_i) = s_(i*)` is the `w_0`-diagram involution of `W`.

**delta preserves the folded data.** `delta` commutes with `sigma`: on each
connected Dynkin component the automorphism group is abelian unless the
component is `D_4`, where `w_0 = −1` makes `delta = id`; and for `sigma`
permuting components, `delta` is canonical hence intertwined. Therefore
`delta([i])` is again a vertex orbit, `delta(s_[i]) = s_(delta[i])` is a
folded generator, and `delta` restricts to an automorphism of the Coxeter
system `(W_sigma, {s_[i]})`. Consequently `u |-> delta(u^(-1))` is a
bijection of `W_sigma` preserving `ell_sigma`, and it is a Bruhat-order
automorphism of `W` (inversion and diagram automorphisms preserve Bruhat
order). Hence

```text
{ u in W_sigma : delta(b^(-1)) <=_W u }  =  delta(inv({ v in W_sigma : b <=_W v })),
```

with `ell_sigma` preserved, so the S-side sum equals the Q-side sum (4.1).
This proves (DQ-F). ∎

## 6. Corollaries

1. **Weak OP** for the class: `#L_Q(A) = #L_S(A) = #{v in W_sigma : v >= b}`.
2. **Quotient heredity / refined OP on the class.** The class "factor
   algebras of rep-finite hereditary algebras over finite fields" is closed
   under further quotients, and every member satisfies OP; by the Mobius
   normal form (ledger row 11), every member therefore satisfies the
   annihilator/bi-closure-refined OP — the sole surviving refinement (row
   20) — with each stratum an explicit difference of folded interval
   polynomials. The same already held for the algebraically closed class of
   Theorem DQ; this is worth recording since row 20 was only
   verified-computationally.
3. **New concrete classes.** All quotients of `B_n/C_n/F_4/G_2` species
   over finite fields satisfy graded OP; e.g. every quotient of the
   `B_3`-species of the machine control below.

## 7. Scope boundaries

- Infinite non-algebraically-closed fields are NOT covered: the folding
  realization is Frobenius-specific. A conditional route exists (Gottwald
  arXiv:1705.04280 gives the S-side classification for hereditary algebras
  over arbitrary fields; a valued-heap lemma for species AR quivers would
  then run the DQ argument), but the preprint is not owner-endorsed and
  the valued-heap lemma is not written; left open.
- Artin algebras over non-field artinian base rings: open (row 26 residue).
- The index set uses Bruhat order of `W` restricted to `W_sigma`. It
  presumably equals the Bruhat order of the folded system (standard
  folding folklore), but this is neither needed nor claimed here.
- `G_2`-type quotients: the theorem covers them, but note that `D_4`-fold
  ambient species with `sigma`-stable orientations have `rad^2 = 0`, so
  their proper quotients are semisimple-ish; the `B/C/F` cases carry the
  substance.

## 8. Machine control (not proof input)

`experiments/op-invariance/dqf_folded_interval_control.py` (paired
`data/op-invariance/dqf_folded_interval_control.json`,
`results/op-invariance/dqf_folded_interval_control.md`): B3 = fold of A5
(`1->2->3<-4<-5`, `sigma: i <-> 6−i`), quotient by `(x1x2, x5x4)`.
All 12 checks pass: the hereditary B3 anchor (48 sigma-stable closed sets
per side, folded profile `[1,3,5,7,8,8,7,5,3,1]`, matching the independent
2026-07-11-1616 hunt); the unfolded Theorem DQ interval
`[1,5,14,27,39,44,39,27,14,5,1]` on both sides (fresh independent
re-verification of DQ); uniqueness of `B` among all 3003 candidate
subwords; `b in W_sigma` with `ell_sigma(b) = #blocks(B) = 3`; and the new
folded prediction `[1,3,5,6,5,3,1]` matching the sigma-stable orbit-graded
profiles on BOTH sides exactly.

## Adversarial checklist pass (self-audit)

1. Direct sums: closures use the Gen/trace criterion throughout (Lemma T
   proof; control implements trace spans). 2. Sides: all ORT §9 inputs are
applied symmetrically to `(H, H^op)`; the D-duality half is the trivial
one; gradings were checked at both endpoints (`v = b` gives `ind A`,
`v = w_0` gives the empty subcategory). 3. No OP-strength lemma remains:
the new lemmas (T, W, FL, GR, delta-commutation) are each independently
proved above; the literature nodes are published ORT text at audited line
numbers. 4. No pointwise refinement is used or claimed. 5. Not a census
extrapolation: the control is labelled control. 6. Hereditary A3 fork
sanity is subsumed by the B3 control's unfolded check. 7. Scope stated
exactly (finite fields; quotients of rep-finite hereditary). 8. Cited by
filename; CODEX numbering not used.

## Proposed ledger changes

If the owner records this as progress:

1. New row (op-invariance): "Over any FINITE field, every factor algebra
   `A = H/I` of a representation-finite hereditary algebra `H` satisfies
   graded OP, with common profile the orbit-graded folded Bruhat interval
   `sum_{v in W_sigma, b <= v} q^(N_sigma − ell_sigma(v))` (Theorem DQ-F).
   Includes all quotients of `B/C/F/G` species — first non-simply-laced
   quotient class. proved/agent." Evidence: this note; control artifacts
   above.
2. Annotate the DQ row: field-scope enlargement to finite fields done via
   the folded audit requested by `2026-07-12-2152`; algebraically closed
   and finite-field cases now both closed; infinite non-closed fields
   remain open (Gottwald-conditional route sketched here).
3. Annotate row 20 (refined OP): the annihilator refinement is now
   proved/agent on the two quotient-closed classes of DQ/DQ-F (Corollary
   6.2), beyond its computational verification.
