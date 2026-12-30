# Direct pullback ascent, symmetric quotient exchange, and alternative proof routes

Date: 2026-11-21T17:51:48+09:00
Agent: Antigravity (Gemini 4 Neon, High), synthesizing independent parallel agent runs
Type: streamlined proofs and provenance record of alternative routes for Claim 16
Campaign: grothendieck-monoid-cancellation
Status: proved/agent (not independently audited; not owner-checked)

## Provenance and overview

During an independent multi-agent benchmark on 2026-11-21 (with the earlier
proof `2026-11-21-095443-tau-tilting-finite-cancellation-theorem.md` and audit
`2026-11-21-124406-cancellation-theorem-audit.md` temporarily hidden from the
working tree), three parallel agents independently discovered **much shorter,
`TDH`-free proofs** of Claim 16 that eliminate torsion-pair splitting entirely:

1. **Direct Pullback Ascent** — discovered independently in invariant-loop form
   by **Codex** (`/tmp/codex-grothendieck-monoid-vNA9YrPX/cancellation-proof.md`)
   and in maximization / explicit step-bound form by **Antigravity Gemini 4 Neon
   (High)** (session `44058776`,
   `/tmp/antigravity-44058776/universal_cancellativity_proof.md`).
2. **Symmetric Quotient Exchange** — discovered by **Claude Fable** (session
   `4627ff96`, `/tmp/claude-fable-4627ff96/cancellation-proof.md`), which
   proves the stronger symmetric exchange identity `[X_1] + [U_2] = [X_2] + [U_1]`
   for submodules with equal-dimension quotients and notes the sharpened
   ambient hypothesis (`A / ann_A(F)` suffices).

All three proofs rely on the ambient algebra hypothesis **solely** through
equal-dimension Hom-nonvanishing (Claim 13 / Theorem 1 of
`2026-11-21-095443-tau-tilting-finite-cancellation-theorem.md`), and combine it
with a single elementary pullback in `mod A` whose target quotient `Y/R` (or
`coker f`) is allowed to leave `F`. This note records both streamlined proofs
self-containedly, incorporates Codex's one-line duality simplification from the
audit note `2026-11-21-124406-cancellation-theorem-audit.md`, and summarizes the
Hasse-cover / wall-crossing consequences isolated by the remaining parallel
runs (`9bb14992`, `claude-eeb0ceb1`, and Gemini 4 Carbon High `85251862`).

## Standing hypothesis (Property H)

Let `A` be an Artin `R`-algebra (in particular, a finite-dimensional algebra
over any field `k`) and write `dim X = ([X : S_1], ..., [X : S_n]) in N^n` and
`length(X) = sum_i [X : S_i]`. Say that `A` satisfies **Property (H)** if:

> For all nonzero `U, V in mod A` with `dim U = dim V`, `Hom_A(U, V) != 0`.

By Theorem 1 of
`2026-11-21-095443-tau-tilting-finite-cancellation-theorem.md` (audited in
`2026-11-21-124406-cancellation-theorem-audit.md`), Property (H) holds whenever
every torsion class in `mod A` is functorially finite—in particular, for every
representation-finite Artin algebra and every finite-dimensional `tau`-tilting
finite `k`-algebra over any field `k` (Demonet--Iyama--Jasso,
arXiv:1503.00285v6, Theorem 3.8).

**One-line duality transfer (Codex audit `2026-11-21-124406`):** If `A`
satisfies Property (H), then `A^op` also satisfies Property (H), because
standard duality `D : (mod A)^op -> mod A^op` preserves composition-multiplicity
vectors (`[D(X) : D(S_i)] = [X : S_i]`) and yields
`Hom_{A^op}(U, V) ~= Hom_A(D(V), D(U)) != 0`.

*(Alternative self-contained proof of `Hom_A(M, tau M) = 0` from Neon `44058776`:
for a minimal left `T`-approximation `A -> M`—which is left minimal by Fitting's
lemma and satisfies `T = Fac(M)` and `Ext^1_A(M, T) = 0`—if `0 != g : M -> tau M_i`
for an indecomposable summand `M_i` of `M`, then `W = im(g) in T` gives an
injection `q_* : Ext^1_A(M_i, tau M_i) -> Ext^1_A(M_i, tau M_i / W)` while the
non-split-mono `q : tau M_i ->> tau M_i / W` factors through the almost split
sequence `eta : 0 -> tau M_i -> E -> M_i -> 0`, forcing `q_*(eta) = 0` and
`eta = 0`, contradiction.)*

## Route 1: Direct Pullback Ascent (Codex; Neon `44058776`)

**Theorem 1 (Direct Pullback Ascent and Step Bound).**
Let `A` be an Artin algebra and `F <= mod A` a torsion-free class such that
`Abar := A / ann_A(F)` satisfies Property (H) (in particular, if `A` has all
torsion classes functorially finite). Then for all `X, Y in F` with
`dim X = dim Y`:

1. `[X] = [Y]` in `M(F)`.
2. If `X != 0`, `X` and `Y` are connected by at most `length(X)` pullbacks,
   hence at most `2 * (length(X) - 1)` elementary conflation replacements in
   `F` (if the first map is taken nonzero, or at most `2 * length(X)` from
   `L = X, R = 0`).

### Proof (Codex invariant-loop presentation)

Replace `A` by `Abar = A / ann_A(F)`: `F <= mod Abar` remains a torsion-free
class with identical conflations and composition-multiplicity vectors, and
`Abar` satisfies Property (H).

Fix `X, Y in F` with `dim X = dim Y`. Start with `L = X` and `R = 0`. We
maintain submodules `L <= X` and `R <= Y` (hence `L, R in F` by submodule
closure) satisfying the two invariants:

```text
dim L = dim(Y / R),        [L] + [R] = [X]  in M(F).
```

If `L != 0`, then `L` and the ambient quotient `Y / R` (which need **not** lie
in `F`) are nonzero modules in `mod Abar` with `dim L = dim(Y / R)`. By
Property (H), there exists a nonzero morphism `f : L -> Y / R`. Write
`q : Y ->> Y / R` for the quotient projection, set

```text
L' := ker(f) <= L,        R' := q^{-1}(im f) <= Y,
```

and form the pullback in `mod Abar`:

```text
P := { (l, y) in L (+) Y : f(l) = q(y) } <= L (+) Y.
```

- Because `L, Y in F` and `F` is closed under direct sums and submodules,
  `P`, `L'`, and `R'` all lie in `F`.
- The projection `P -> L`, `(l, y) |-> l`, is surjective (since `q` is
  surjective) with kernel `{ (0, y) : q(y) = 0 } = 0 (+) R ~= R`.
- The projection `P -> Y`, `(l, y) |-> y`, has image `{ y in Y : q(y) in im f }
  = R'` and kernel `{ (l, 0) : f(l) = 0 } = L' (+) 0 ~= L'`.

Thus we obtain two short exact sequences (conflations) in `F`:

```text
0 -> R -> P -> L -> 0,        0 -> L' -> P -> R' -> 0,
```

yielding `[L] + [R] = [P] = [L'] + [R']` in `M(F)`. Furthermore,
`L / L' ~= im(f) ~= R' / R`, so `dim L' = dim L - dim(im f) = dim(Y / R) -
dim(R' / R) = dim(Y / R')`. Because `f != 0`, `length(L') < length(L)`.

Replacing `(L, R)` by `(L', R')` preserves both invariants while strictly
decreasing `length(L)`. After at most `length(X)` steps we reach `L = 0`. Then
`dim(Y / R) = 0` forces `R = Y`, whence `[X] = [0] + [Y] = [Y]` in `M(F)`.

*Step-count check (Neon `44058776`):* At the first step (`R = 0`), `P ~= X` so
`[X] = [L_1] + [R_1]` uses 1 conflation (`0 -> L_1 -> X -> R_1 -> 0`) with
`length(L_1) <= length(X) - 1`; at the final step (`L_k = 0`, `R_k = Y`),
`[L_{k-1}] + [R_{k-1}] = [Y]` uses 1 conflation (`0 -> R_{k-1} -> Y -> L_{k-1} -> 0`);
each of the at most `length(X) - 2` intermediate steps uses 2 conflations
`[L_t] + [R_t] = [P_t] = [L_{t+1}] + [R_{t+1}]`. Total elementary conflation
steps: at most `1 + 2(length(X) - 2) + 1 = 2(length(X) - 1)` when `length(X) >= 2`
(and `0` when `length(X) <= 1`).

**Equivalent maximization form (Neon `44058776`):** Fix `Y in F`, maximize
`length(im f)` over all `X* in F` with `[X*] = [X]` and `f : X* -> Y`. If
`I = im(f) < Y`, then `K = ker(f)` and `C = coker(f) = Y / I` are nonzero with
`dim K = dim C`, so Property (H) gives `0 != h : K -> C`. Pulling back
`0 -> I -> Y -> C -> 0` along `h` yields `0 -> I -> E -> K -> 0` in `F`
(`[E] = [I] + [K] = [X*] = [X]`) and `g : E -> Y` with `im(g) = pi^{-1}(im h)`
strictly larger than `I`, contradicting maximality.

**Torsion classes:** If `T <= mod A` is a torsion class and `A / ann_A(T)`
satisfies Property (H), then `D(T) <= mod((A / ann_A(T))^op)` is a torsion-free
class over an Artin algebra satisfying Property (H) by the one-line duality
transfer above, and `D` induces `M(T) ~= M(D(T))` preserving composition
multiplicities. QED.

## Route 2: Symmetric Quotient-Exchange Theorem (Claude Fable `4627ff96`)

**Theorem 2 (Symmetric Quotient Exchange).**
Let `A` be an Artin algebra and `F <= mod A` a torsion-free class such that
`A / ann_A(F)` satisfies Property (H). Let `X_1, X_2 in F` and let
`U_1 <= X_1`, `U_2 <= X_2` be submodules (automatically in `F`) such that

```text
dim(X_1 / U_1) = dim(X_2 / U_2).
```

Then in `M(F)`:

```text
[X_1] + [U_2] = [X_2] + [U_1].
```

Taking `U_1 = U_2 = 0` immediately yields `[X_1] = [X_2]` whenever `dim X_1 =
dim X_2`.

### Proof

Replace `A` by `A / ann_A(F)` and induct on `length(Q_1)`, where
`Q_1 := X_1 / U_1` and `Q_2 := X_2 / U_2`. If `length(Q_1) = 0`, then
`U_1 = X_1` and `U_2 = X_2`, and the identity is `[X_1] + [X_2] = [X_2] + [X_1]`.

Now assume `length(Q_1) > 0`. Since `dim Q_1 = dim Q_2 != 0`, Property (H)
yields a nonzero morphism `f : Q_1 -> Q_2`. Let:

- `U_1' <= X_1` be the preimage of `ker(f) <= Q_1` in `X_1` (so `U_1 <= U_1' < X_1`),
- `X_2' <= X_2` be the preimage of `im(f) <= Q_2` in `X_2` (so `U_2 < X_2' <= X_2`).

All four of `U_1, U_1', U_2, X_2'` lie in `F` by submodule closure.

1. Both `X_1 / U_1'` and `X_2' / U_2` are isomorphic to `im(f)`. Form the
   pullback `P` of `X_1 ->> im(f) <<- X_2'`. Since `P <= X_1 (+) X_2'` and
   `F` is closed under direct sums and submodules, `P in F`. Its two
   projections yield short exact sequences in `F`:

   ```text
   0 -> U_2  -> P -> X_1  -> 0,        0 -> U_1' -> P -> X_2' -> 0,
   ```

   hence `[X_1] + [U_2] = [P] = [X_2'] + [U_1']` in `M(F)`.

2. The pairs `U_1 <= U_1'` and `X_2' <= X_2` have quotients
   `U_1' / U_1 ~= ker(f)` and `X_2 / X_2' ~= coker(f)`. Since
   `dim(ker f) = dim Q_1 - dim(im f) = dim Q_2 - dim(im f) = dim(coker f)`
   and `im(f) != 0`, their common length is strictly smaller than `length(Q_1)`.
   By the induction hypothesis, `[U_1'] + [X_2'] = [X_2] + [U_1]` in `M(F)`.

Combining (1) and (2) without any cancellation gives
`[X_1] + [U_2] = [X_2'] + [U_1'] = [X_2] + [U_1]`. QED.

## Comparison with the `TDH` route and consequences for Hasse covers

1. **Relationship to `2026-11-21-095443-tau-tilting-finite-cancellation-theorem.md`:**
   Routes 1 and 2 give a far shorter proof of cancellativity (`M(E) ~= dim E`)
   because they apply Property (H) directly to the ambient cokernel `Y / R`
   (or `Q_1 -> Q_2`), whereas the `TDH` proof first decomposed `coker(f)` by
   the torsion pair `(T, F)` and minimized `length(t(coker f))`. Note that
   `TDH` itself (Claim 16(1)) remains a genuine, independently audited
   structural theorem about torsion pairs over `tau`-tilting finite Artin
   algebras that is not subsumed by Routes 1--2.

2. **Corollary for Hasse covers (closing the `WCEP` obstruction of `9bb14992`,
   `claude-eeb0ceb1`, and Carbon `85251862`):**
   Three parallel runs independently reduced cancellativity to a local
   wall-crossing / Hasse-cover condition (`WCEP / ATSC`) at covers `F' < F` in
   `torf A`. Now that cancellativity is proved unconditionally, that local
   cover property follows immediately as a corollary:

   > **Corollary (Hasse-cover surjection and `Ext^1` realization).**
   > Let `A` satisfy Property (H) and let `F' < F` be a cover relation in
   > `torf A` with brick label `B in T' cap F` (where `T' = {}^perp F'`, so
   > `T' cap F = Filt(B)`). Whenever `U, V in F'` and `r >= 1` satisfy
   > `dim V = dim U + r * dim B`:
   > - there exists `W' in F'(dim V)` admitting a surjection `W' ->> B`; and
   > - when `r = 1`, there exists `U' in F'(dim U)` with `Ext^1_A(B, U') != 0`.

   *Proof.* By Theorem 1, `[V] = [U] + r[B]` in `M(F)`. Consider any finite
   chain of elementary conflation replacements in `F` connecting `V in F'` to
   `U (+) B^r`. Look at the first conflation `0 -> K -> W -> X_2 -> 0` in `F`
   along the chain whose middle term `W` lies in `F'` while `K (+) X_2` does
   not lie in `F'`. Since `K <= W in F'` and `F'` is submodule-closed,
   `K in F'`, forcing `X_2 in F \ F'`. Because `T' cap F = Filt(B)`, the
   canonical `(T', F')`-decomposition `0 -> t'(X_2) -> X_2 -> f'(X_2) -> 0`
   has `0 != t'(X_2) in Filt(B)` (hence `t'(X_2) ->> B`) and `f'(X_2) in F'`.
   Pulling back `t'(X_2) -> X_2` along `W ->> X_2` produces a submodule
   `W_0 <= W` (hence `W_0 in F'`) with `W_0 ->> t'(X_2) ->> B` and
   `W / W_0 ~= f'(X_2) in F'`. Thus `W' := W_0 (+) f'(X_2) in F'(dim V)`
   surjects onto `B`. Setting `K_0 := ker(W_0 ->> B) in F'`, the exact sequence
   `0 -> K_0 -> W_0 -> B -> 0` cannot split (as `W_0 in F'` and `B notin F'`),
   so `Ext^1_A(B, K_0) != 0`; when `r = 1`, `U' := K_0 (+) f'(X_2) in F'(dim U)`
   satisfies `Ext^1_A(B, U') != 0`. QED.

3. **Additional standalone observations from parallel runs (un-audited scratch
   references):**
   - **Neon `9bb14992`:** direct representation-directed proof over all fields
     via topological ordering of `ind A`, finite global dimension, and Euler
     form (independent of `g`-vectors).
   - **Claude Fable `4627ff96`:** general monoid presentation of `M(F)` from
     `M(F')` across any cover `F' < F` with brick label `B` (valid for
     arbitrary algebras).
   - **Carbon `85251862`:** central-radical reduction `Z(A) cap rad(A)` for
     Grothendieck monoids over arbitrary algebras (eliminating Brauer tree
     exceptional multiplicities `m >= 1` directly), plus `simp(F')`-semisimple
     reduction of `WCEP`.
