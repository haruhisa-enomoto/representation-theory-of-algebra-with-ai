# Stratum P-24: trace-ideal idempotent dichotomy, RHom-dead layer transfer, and the deterministic run

Date: 2026-07-29T09:37:45+09:00
Agent: claude

Setting: `A` basic finite-dimensional over `k`, complete set of primitive
orthogonal idempotents `{e_v}`. `ι: A_A ↪ I^0 = E(A_A)`,
`𝔷 = tr_{I^0}(A) = {h(1) : h ∈ Hom_A(I^0, A)}` (P-23),
`r(𝔷) = {b ∈ A : 𝔷b = 0}`. When `id(_A A) = n < ∞`:
`T_• : 0 → T_n → ... → T_1 → T_0 (→ DA)` the minimal projective
resolution of `DA_A` (`pd DA_A = n`), `T_i = ⊕_v (e_v A)^{m_{i,v}}`,
`𝒯 = {X ∈ A-mod : Ext^i(X, A) = 0 ∀ i ≥ 0} = {X : Tor_•(DA, X) = 0}`
(grade-`∞` left modules, P-21/P-22). `V_soc = supp T_0
= supp(soc _A A)`. New vertex sets:

  `V_dead := {v : m_{i,v} = 0 for all 0 ≤ i ≤ n}`,
  `W_+ := (∪_{i≥1} supp T_i) \ supp T_0`.

`V_dead` is exactly the set of GNC-left violations if any exist
(FF3(4) at general `n`, re-proved below).

## 1. Idempotent dichotomy for the trace ideal

**Theorem II1.** Let `A` be basic (no id hypothesis).

1. For a primitive idempotent `e_v`: `e_v ∈ 𝔷` ⟺ `P(v) = e_v A` is
   injective.
2. `𝔷 ⊆ rad A` ⟺ `A` has no projective-injective right module.
3. `𝔷 + rad A = rad A + Σ_{P(v) injective} A e_v A`.
4. If `A` has no projective-injective right module, then
   `r(𝔷) ⊇ soc(_A A) ≠ 0`.

Proof. (1, ⟸) If `e_v A` is injective it is a direct summand of
`I^0 = ⊕_w E(e_w A)` via `E(e_v A) = e_v A`; the projection
`h: I^0 ↠ e_v A ⊆ A` has `h(1) = h(Σ_w e_w) = e_v`, so `e_v ∈ 𝔷`.
(1, ⟹) Let `h: I^0 → A` with `h(1) = e_v`. Then `h ∘ ι = λ_{e_v}`
(both right-linear, agree at `1`). Set `r := λ_{e_v} ∘ h : I^0 → e_v A`;
for `x ∈ e_v A`: `r(ι(x)) = e_v · (h∘ι)(x) = e_v · e_v x = x`. So
`ι|_{e_v A}: e_v A → I^0` is a split monomorphism and `e_v A` is a
direct summand of the injective `I^0`.

(3, ⊇) is (1, ⟸) plus `𝔷` two-sided. (3, ⊆) Take `a ∈ 𝔷`, write
`ā = Σ_w c_w ē_w` in `A/rad = ⊕_w k ē_w` (`A` basic, split). If
`c_w ≠ 0` then `b := e_w a e_w ∈ 𝔷` (two-sided ideal) and
`b ∉ rad(e_w A e_w) = e_w (rad A) e_w`, so `b` is a unit of the local
ring `e_w A e_w`: there is `c` with `cb = e_w`, hence `e_w ∈ 𝔷` and,
by (1), `P(w)` is injective. So `a ∈ rad + Σ_{P(w) inj} k e_w`.
(2) is the case "no such `w`" of (3) together with (1).

(4) By (2), `𝔷 ⊆ rad`, so `r(𝔷) ⊇ r(rad) = {b : (rad)b = 0} =
soc(_A A)`, which is nonzero. QED

**Consequence for horn (A*).** Corollary HH3 (P-23) kills all
torsionless chain terminals — in particular horn (A*) — on algebras
with `r(𝔷) = 0`. By II1(4) that mechanism is available only on
algebras carrying a projective-injective right module: on a
proj-inj-free enemy, `r(𝔷) ⊇ soc(_A A)` and the squeeze gives no
contradiction. The `r(𝔷)`-case split of the ledger's attack item (i)
is therefore really a proj-inj case split:

- enemy with some `P(v)` injective: `e_v ∈ 𝔷`, `r(𝔷) ⊆ (1 - e_v)A`,
  and the HH3 route is live;
- enemy with no proj-inj right module: `𝔷 ⊆ rad`, HH3 is dead, and
  horn (A*) must be attacked through the witness origin
  (P-22 frontier 1).

Mirror statements hold for `𝔷' = tr_{E(_A A)}(A)` and left
projective-injectives.

## 2. Layer transfer on RHom-dead modules (general n)

Throughout this section `id(_A A) = n < ∞` (any `n ≥ 1`); only
`pd(DA_A) = n` is used. Recall (minimality of `T_•`, as in FF3(4)):
for a simple left module `S(v)`, the differentials of `T_• ⊗ S(v)`
vanish, so `Tor_i(DA, S(v)) ≅ T_i ⊗ S(v) ≅ k^{m_{i,v}}` for all `i`.
In particular `S(v) ∈ 𝒯 ⟺ v ∈ V_dead`, and `𝒯 ∩ {simples} ≠ ∅ ⟺
V_dead ≠ ∅` — the GNC-left violations (this re-proves FF3(4) at
general `n`).

**Theorem II2.** Let `E ∈ 𝒯` with `top E = ⊕_v S(v)^{a_v}`. Then:

1. `supp(top E) ∩ V_soc = ∅` (so `a_v ≠ 0` forces `m_{0,v} = 0`);
2. `Tor_j(DA, rad E) ≅ Tor_{j+1}(DA, top E) ≅ ⊕_v k^{a_v m_{j+1,v}}`
   for `0 ≤ j ≤ n - 1`;
3. `Tor_n(DA, rad E) = 0`.

In words: the full Tor-profile of `rad E` is forced by the top of
`E`, shifted down by one degree.

Proof. Long exact sequence of `DA ⊗ -` on
`0 → rad E → E → top E → 0`, using `Tor_i(DA, E) = 0` for all `i`
and `Tor_{n+1}(DA, -) = 0` (`pd DA_A = n`): the segments
`0 = Tor_{j+1}(E) → Tor_{j+1}(top E) → Tor_j(rad E) → Tor_j(E) = 0`
give (2); the top segment
`0 = Tor_{n+1}(top E) → Tor_n(rad E) → Tor_n(E) = 0` gives (3); the
bottom `Tor_0(E) = 0 ↠ Tor_0(top E)` gives `DA ⊗ top E = 0`, which
by the simple computation above is (1). The dimension formulas are
the simple computation applied to `top E`. QED

**Corollary II2.1 (descent).** If `E ∈ 𝒯` and
`supp(top E) ⊆ V_dead`, then `rad E ∈ 𝒯`.

Proof. All the right-hand sides in II2(2) vanish because
`m_{j+1,v} = 0` for `v ∈ V_dead`; with II2(3) all Tor of `rad E`
vanish. QED

**Theorem II3 (support dichotomy for `𝒯`).** Let `id(_A A) = n` and
`𝒯 ≠ 0`. Then at least one of:

1. `V_dead ≠ ∅`, and every `v ∈ V_dead` gives a simple
   `S(v) ∈ 𝒯` (a GNC-left violation); or
2. there is `E ∈ 𝒯` with `supp(top E) ∩ W_+ ≠ ∅`.

Consequently: if `V_dead = ∅` (GNC-left holds for `A`) and no member
of `𝒯` has top meeting `W_+`, then `𝒯 = 0`. In particular, if
`W_+ = ∅` and `V_dead = ∅` then `V_soc` is all of the vertices —
`soc(_A A)` is sincere — and then `𝒯 = 0` holds for the elementary
reason that every nonzero `X` has a nonzero composite
`X ↠ S(v) ↪ soc(_A A) ⊆ A`, i.e. `X^* ≠ 0`.

Proof. Take `0 ≠ E ∈ 𝒯`. Every vertex of `supp(top E)` avoids
`V_soc = supp T_0` (II2(1)), so it lies in `W_+ ∪ V_dead`. If some
lies in `W_+` we are in case (2). Otherwise `supp(top E) ⊆ V_dead`;
by II2.1 `rad E ∈ 𝒯`, and we iterate on `rad E`. Since `E` has
finite Loewy length, either some layer meets `W_+` (case (2), using
that the running module stays in `𝒯`), or the last nonzero module in
the chain is semisimple, lies in `𝒯`, and is supported in `V_dead`,
which is then nonempty (case (1); the membership of each
`S(v)`, `v ∈ V_dead`, in `𝒯` is the simple computation above). QED

**Scope remarks.** (a) `𝒯 ≠ 0 ⟹ id(A_A) = ∞` (FF3(5)) is id-free on
the left, so II2/II3 constrain the horn-(B)-type certificate at
EVERY `n`, not just `n = 2` — the first general-`n` sharpening since
claim 13. (b) The enemy's `𝒯`-member is pinned: its top lives in
`W_+ ∪ V_dead`, and modulo GNC-left it must touch `W_+` — the
vertices that enter the coresolution of `_A A` only after the socle
step. (c) For the sibling `𝒯`-scan: search modules with top
supported in `W_+ ∪ V_dead` only; `V_dead ≠ ∅` alone is already a
certified counterexample signature at finite `id(_A A)` (simple
member + FF3(5)), strictly cheaper than any module scan where it
occurs.

## 3. The claim-29 run is deterministic; horn (C*) splits

Setting of P-21/P-22: `id(_A A) = 2`, a counterexample, run started
at a reflexive witness with obstruction space `E^{(0)}`.

**Proposition II4.** The successor of an obstruction space `E` in
the claim-29/30 process depends only on the isomorphism class of
`E`:

- descent: `E ↦ t(E)` while `0 ≠ t(E) ≠ E`;
- jump (torsionless non-reflexive terminal): `E ↦ q(E)`;
- spawn (reflexive terminal with `Tr E ∉ ⊥∞`, first violation
  degree `k`): `E ↦ Ext^k(Tr E, A)`;
- halt states (A*) (totally reflexive) and (B*) (fixed point,
  `E^* = 0`).

Hence the run after `E^{(0)}` is deterministic, and:

1. if any isomorphism class recurs, the run is eventually periodic;
2. over a finite field `k`, every non-halting run is either
   eventually periodic or has `limsup dim E^{(k)} = ∞`;
3. over an arbitrary field, a non-halting run with bounded
   obstruction dimensions and no recurrence must pass through
   infinitely many pairwise nonisomorphic modules of bounded
   dimension (consistent with, and re-witnessing, the
   representation-infiniteness of any counterexample, claim 16).

Proof. Each rule is an isomorphism-invariant construction on `E`
(FF2, FF4, GG2). (1) is determinism; (2) holds because a finite
field admits finitely many isomorphism classes of modules of each
dimension, so bounded non-periodic is impossible; (3) is the
remaining case. QED

**Consequence.** Horn (C*) splits into two targets: (C*-per)
eventually periodic runs — a FINITE certificate per algebra, which
tooling can detect by hashing iso-classes — and (C*-∞) runs with
unbounded obstruction dimension. Killing (C*-per) is a bounded
algebraic problem (a cycle gives a finite system of identities:
composing the transform steps around the cycle must return the same
module; the tail transform law HH4 computes the full Ext-tail
around one period). This is the first finite handle on (C*). The
campaign's field freedom (owner mandate) makes (2) available: over
`GF(q)` the trichotomy refines to (A*), (B*), (C*-per), (C*-∞).

## 4. Consistency

- Selfinjective `A`: every `P(v)` injective, `𝔷 ∋ Σ e_v`-parts and
  indeed `𝔷 = A` (HH2(3)); II1(3) reads `A = rad + Σ_v A e_v A` ✓.
- QF-3 case (1,1) of claim 17 (now empty, claim 22): there `I^0`
  was projective; II1 would give `𝔷 ⊄ rad` — consistent with the
  case being killed by other means; no circularity.
- II2 at `n = 2` recovers GG3(5) (`Hom(E, S(v)) = 0` for
  `v ∈ V_soc`) as the `j`-free part, and adds the two forced
  isomorphisms for `rad E`.
- Sincere-socle degenerate case in II3 agrees with the elementary
  torsionless argument; no appeal to the machinery is needed there.
- The subquotient warning of FF3(4) is respected: II2 controls only
  the radical FILTRATION of `E`, never arbitrary composition
  factors.

## 5. Frontier

1. Proj-inj-free enemies: `𝔷 ⊆ rad` makes `Ā = A/𝔷` local-free…
   structure of `Ā` on this profile (attack item (i) continues):
   compute `𝔷` for concrete `id = 2` Gorenstein algebras with and
   without proj-inj summands to calibrate how big `𝔷` gets when
   `domdim = 0`.
2. (C*-per): write the cycle identities explicitly for a length-1
   cycle (`E ≅ q(E)` after one jump, or `E ≅ Ext^k(Tr E, A)` after
   one spawn) and try to kill short cycles outright — a bounded
   problem in AB-theory.
3. (B*): combine II3 with the locked-simple data (claim 24(d)):
   the locked simple `S` has `Ext^2(DA, P(S)) ≠ 0`, i.e.
   `m_{2,S}`-adjacent data; check whether `S ∈ W_+` is forced on
   the enemy profile — if yes, the `𝒯`-member's top and the locked
   simple compete for the same vertices.
4. GNC-left at finite `id(_A A)`: is `V_dead = ∅` provable when
   `id(_A A) = n`? A positive answer removes branch (1) of II3 and
   pins `𝒯`-tops to `W_+`. Literature check: Auslander–Reiten
   k-Gorenstein circle and the co-Gorenstein results (P-7) may
   already contain this.
5. General `n` transport of the trichotomy itself is still blocked
   by the `A[k]`-family obstruction (P-12); II2/II3 bypass it only
   for the `𝒯`-part of the story.

Dependencies: P-21 (FF2, FF3), P-22 (GG2, GG3), P-23 (HH2, HH3,
HH4); claims 13, 16, 22, 24. Theorems II1, II2, II3, Propositions
II2.1, II4 proved inline. No literature input beyond what those
strata audited.
