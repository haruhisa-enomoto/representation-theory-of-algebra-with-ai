# Stratum P-2: GSC reduces to the syzygy depth of one module

Date: 2026-07-24T11:32:11+09:00
Agent: claude

Conventions as in [`CAMPAIGN.md`](../CAMPAIGN.md). `A` is a
finite-dimensional algebra over an arbitrary field, modules are finitely
generated left `A`-modules unless marked right, `Q := _A D(A)` is the
minimal injective cogenerator, `Ω` is the minimal syzygy, and "stable
retract" means a direct summand in the stable category `stmod A`
(equivalently: `X` is a retract of `Y ⊕ P` in `mod A` for some projective
`P`). Recall the audited translation `id(A_A) = pd(_A D(A)) = pd Q`.

## 1. Lemma A (delooping obstruction, unconstrained witness)

**Lemma A.** Let `X` be a module with `id(X) ≤ j < ∞`. If `X` is a
stable retract of `Ω^{j+1} G` for some module `G`, then `X` is
projective.

Proof. Choose module maps `ι: X -> Ω^{j+1}G` and `π: Ω^{j+1}G -> X`
with `π ι = id_X` in `stmod A`. Let

```text
ξ:   0 -> Ω^{j+1}G --u--> P --v--> Ω^j G -> 0
```

be the syzygy sequence (`P` the projective cover of `Ω^j G`; any
projective presentation works). Its class lives in
`Ext^1(Ω^j G, Ω^{j+1}G)`. Applying `Hom(-, X)` to `ξ` gives the exact
sequence

```text
Hom(P, X) --u*--> Hom(Ω^{j+1}G, X) --δ--> Ext^1(Ω^j G, X)
```

with `δ(π) = π_*(ξ)`. Dimension shift on the first argument (valid in
all degrees `>= 1`) gives `Ext^1(Ω^j G, X) ≅ Ext^{j+1}(G, X)`, which
vanishes because `j + 1 > id(X)`. So `π = h u` for some `h: P -> X`:
the retraction `π` factors through a projective, hence `π = 0` in
`stmod A`, hence `id_X = π ι = 0` in `stmod A`, i.e. `X` is a direct
summand of a projective module. QED

Remarks.

- No hypothesis on the witness `G`, none on `A`, and no injective
  hypothesis anywhere: only `id(X)` finite and the retract one step
  deeper than `id(X)`.
- Prior art. Gelinas (arXiv:2004.04828v1, `depth.tex` lines 359-390,
  Proposition `inequalities`) proves the global bound
  `Findim Λ^op <= dell Λ` and, for artinian `Λ`,
  `InjFindim Λ = sup{ id X : id X < ∞ } <= dell Λ`, by a Tor-functor
  argument (stable retracts go to retracts of abelian groups;
  `Tor_n(S, M)` becomes a retract of `Tor_{n+1}(N_S, M) = 0`). Lemma A
  is the local `Ext`-form: it tests one module against its own witness
  and concludes projectivity, not a dimension bound. Ringel--Zhang
  (arXiv:1808.01809v2, `arxiv-source.tex` lines 2044-2060) prove the
  special case `X = Ω^n Q` with witness a Gorenstein-projective `Q''`
  and equality `X = P' ⊕ Ω^{n+1}Q''`, by splitting the syzygy sequence
  of `Ω^n Q''`; their argument needs the semi-Gorenstein-projectivity
  of the witness, Lemma A does not.

## 2. Free bound: deep syzygies of `Q` have finite injective dimension

**Lemma B.** Assume `id(_A A) = n`. Then `id(Ω^k Q) <= n + k - 1` for
all `k >= 1`. In particular `m := id(Ω^n Q) <= 2n - 1 < ∞`.

Proof. Every projective `P` lies in `add(_A A)`, so `id(P) <= n`. From
`0 -> Ω^{k+1}Q -> P_k -> Ω^k Q -> 0`, the long exact sequence of
`Hom(-, -)` sandwiches `Ext^i(-, Ω^{k+1}Q)` between
`Ext^{i-1}(-, Ω^k Q)` and `Ext^i(-, P_k)`, so

```text
id(Ω^{k+1} Q) <= max( id(Ω^k Q) + 1, n ).
```

Base case `k = 1`: the sandwich between `Ext^{i-1}(-, Q)` (zero for
`i >= 2` since `Q` is injective) and `Ext^i(-, P_0)` (zero for `i > n`)
gives `id(Ω Q) <= n`. Induction gives `id(Ω^k Q) <= n + k - 1`. QED

This kills what looked like a necessary hypothesis: the finiteness of
`id(Ω^n Q)` costs nothing. Only its exact value (between `n` and
`2n - 1` in the open regime, see Theorem D) is unknown.

## 3. Master theorem: GSC is a syzygy-depth statement about `D(A)`

**Theorem C.** Let `id(_A A) = n >= 1`, let `X := Ω^n Q` and
`m := id(X) <= 2n - 1`. The following are equivalent:

1. `id(A_A) < ∞` (and then `id(A_A) = n` by Zaks);
2. `X` is projective (equivalently `pd Q <= n`);
3. there exist a module `G` and some `j >= m` such that `X` is a
   stable retract of `Ω^{j+1} G`;
4. the unit `X -> Ω^{m+1} ℧^{m+1} X` of the adjoint pair `(℧, Ω)` on
   `stmod A` is a split monomorphism.

A sufficient form of (3) with the bound of Lemma B: `X` is a stable
retract of `Ω^{2n} G` for some `G`.

Proof. (1) => (2): `pd Q = id(A_A)`, which equals `n` by Zaks equality
(audited `zaks-1969`), so `Ω^n Q` is projective. (2) => (3): a
projective is zero in `stmod A`, hence a stable retract of `Ω^{j+1} 0`
for every `j`. (3) => (2): Lemma A with Lemma B (`id X = m <= j`).
(2) => (1): `pd Q <= n` gives `id(A_A) <= n`.

(3) <=> (4). Deeper implies shallower: `Ω^{j+1}G = Ω^{m+1}(Ω^{j-m}G)`,
so (3) is equivalent to `X` being a stable retract of `Ω^{m+1} N` for
some `N`. Canonicity: `(℧, Ω)` is an adjoint pair on `stmod A` (Guo,
arXiv:2406.00253v2, Submission_v3.tex, section 2), hence so is
`(℧^{m+1}, Ω^{m+1})`. If `ι: X -> Ω^{m+1}N` and `π: Ω^{m+1}N -> X`
satisfy `π ι = id`, let `ι♭: ℧^{m+1}X -> N` be the adjunct of `ι`; the
triangle identity gives `ι = Ω^{m+1}(ι♭) ∘ η` for the unit
`η: X -> Ω^{m+1}℧^{m+1}X`, so `(π ∘ Ω^{m+1}(ι♭)) ∘ η = id` and `η`
splits. The converse is the case `N = ℧^{m+1}X`. QED

**Reading.** Under `id(_A A) = n`, the module `X = Ω^n Q` is an `n`-th
syzygy on the nose, and GSC in this direction says exactly that its
syzygy depth jumps past its own injective dimension: `X` must be a
stable retract of syzygies of depth `m + 1 ∈ [n + 1, 2n]`. The needed
jump beyond the free depth `n` is `m + 1 - n ∈ [1, n]` steps. The
entire conjecture (this orientation) is now the delooping of one
canonical module by at most `n` extra steps, with a completely
unconstrained witness. The side-crossing demanded by Normal form A is
packaged in `Q = D(A)` itself; conditions (2)-(4) are internal to left
modules.

**Theorem D (low-`id` collapse).** Under `id(_A A) = n >= 1`: if
`id(Ω^n Q) <= n - 1`, then `id(A_A) = n`. Hence in the open regime
necessarily `id(Ω^n Q) ∈ [n, 2n - 1]`.

Proof. Take `j := n - 1 >= id(X)` and `G := Q`: then
`X = Ω^n Q = Ω^{j+1} G` exactly, in particular a stable retract.
Lemma A gives `X` projective; conclude by Theorem C. QED

## 4. Shallow-depth variant: constrained witnesses at depth `n + 1`

Below the Lemma-A threshold `m + 1`, a retract still forces
projectivity if the witness is homologically small. Define

```text
𝒢 := { G : Ext^1(Ω^n G, Ω^n Q) = 0 }.
```

**Lemma E.** (a) Every semi-Gorenstein-projective `G` (i.e.
`Ext^{>=1}(G, A) = 0`) lies in `𝒢`, over any `A` and for any `n >= 0`.
(b) If `id(_A A) = n`, every `G` of finite projective dimension lies
in `𝒢`. (c) `𝒢` is closed under extensions, finite sums, and
summands. (d) If `X = Ω^n Q` is a stable retract of `Ω^{n+1} G` with
`G ∈ 𝒢`, then `X` is projective.

Proof. (a) `Ext^1(Ω^n G, Ω^n Q) ≅ Ext^{n+1}(G, Ω^n Q)` (first-argument
shift), and for semi-Gorenstein-projective `G` the second argument
shifts down: `Ext^{i+1}(G, Ω Z) ≅ Ext^i(G, Z)` for `i >= 1` (the
syzygy sequence of `Z` has projective middle and
`Ext^{>=1}(G, proj) = 0`; this is Ringel--Zhang's displayed lemma,
`arxiv-source.tex` lines 2050-2056). Iterating `n` times lands in
`Ext^1(G, Q) = 0` since `Q` is injective. (b) With `id(_A A) = n`,
both `Ext^i(G, P)` and `Ext^{i+1}(G, P)` vanish for `i > n` and `P`
projective, so `Ext^{n+1}(G, Ω^n Q) ≅ Ext^{n+1+k}(G, Ω^{n+k} Q)` for
all `k >= 0`, which vanishes once `n + 1 + k > pd G`. (c) Horseshoe
plus middle-exactness of `Ext`. (d) Same proof as Lemma A: the
obstruction group `Ext^1(Ω^n G, X)` vanishes by definition of `𝒢`.
QED

The genuinely open gap is thus only the window
`j + 1 ∈ [n + 1, m]` with an arbitrary witness: there
`Ext^1(Ω^j G, X) ≅ Ext^{j+1}(G, Ω^n Q) ≅ Ext^{j+1+k}(G, Ω^{n+k} Q)`
propagates upward without dying, and no anchor at an injective is
available. Guard: the pure statement `dell(Q) <= n` (Guo's delooping
level, depth `n + 1`, arbitrary witness) does **not** suffice by these
methods unless `m = n`.

## 5. Weak Gorensteinness per algebra

Ringel--Zhang audit completed (`arxiv-source.tex`):

- Definition (lines 2014-2016): `A` is *right weakly Gorenstein* iff
  `A^op` is left weakly Gorenstein; *left weakly Gorenstein* means
  every semi-Gorenstein-projective left module is Gorenstein-projective.
- Their GSC formulation (lines 2022-2026): `id(_A A) < ∞` implies
  `pd Q < ∞`. Same orientation as this note.
- Free move with proof (lines 2027-2033): `id(_A A) <= n` implies
  `Ω^n M` semi-Gorenstein-projective for every `M`, via
  `Ext^i(Ω^n M, A) = Ext^{n+i}(M, A) = Ext^i(M, Σ^n A) = 0`
  (`Σ` = cosyzygy; `Σ^n A` injective when `id(_A A) <= n`).
- Their conclusion "`A` is right weakly Gorenstein" (lines 2033-2037)
  runs through their `Ω℧`-quiver theory (no `ℕ`-component); recorded
  as context, not used as a dependency here.
- Their transfer statement (lines 2018-2026): if right weakly
  Gorenstein always implied left weakly Gorenstein (Marczinzik's
  question [M1, question 1]), GSC would follow. Census claim
  [`homological-implications:29`](../../homological-implications/CLAIMS.md)
  records this conjecture-level implication.

**Theorem F (per-algebra form).** Let `A` be left weakly Gorenstein.
If `id(_A A) < ∞` then `id(A_A) = id(_A A)`. Dually with sides
swapped. In particular GSC holds for every algebra that is left or
right weakly Gorenstein (each side of GSC needs only one of the two;
both sides weakly Gorenstein gives both directions).

Proof. Say `id(_A A) = n`. `X = Ω^n Q` is semi-Gorenstein-projective
(free move above), hence Gorenstein-projective by hypothesis, hence
`X` is a cycle of a complete resolution: `X ≅ Ω^{j+1} G_j` for cycles
`G_j` of the same complete resolution and every `j >= 0`. Take
`j = m = id(X)` (finite by Lemma B) and apply Lemma A: `X` is
projective, so `id(A_A) <= n`; Zaks finishes. The dual statement is
this theorem over `A^op`. QED

This sharpens the census arrow `WGSC => GSC` (claim 29) from a
statement about all algebras at once to a per-algebra criterion, with
no transfer conjecture involved.

## 6. Dual lead (open): the right module `X^*`

For semi-Gorenstein-projective `X` (in particular `X = Ω^n Q`), the
dual of a projective resolution `P_• -> X` is exact:
`0 -> X^* -> P_0^* -> P_1^* -> ...`, since its cohomology is
`Ext^i(X, A) = 0`. Truncating shows `X^*` is a stable retract of
`Ω^{t}(right modules)` for **every** `t` — the right module `X^*` is
infinitely deloopable for free. Lemma A over `A^op` then gives:

```text
X^* is projective  <=>  id((X^*)_A) < ∞.
```

If moreover `X` is reflexive, `X ≅ X^{**}` is then projective and GSC
follows. So this orientation of GSC also follows from:
`id((Ω^n Q)^*_A) < ∞` and `Ω^n Q` reflexive. Both conditions are
open; Ringel--Zhang's Questions 3-4 (lines 2061-2075) show reflexivity
of semi-Gorenstein-projectives is subtle (it can fail). Recorded as a
secondary attack surface.

## 7. Consequences for the counterexample thread

A GSC counterexample with `id(_A A) = n < ∞`, `id(A_A) = ∞` must
satisfy, with `X = Ω^n D(A)`:

- `X` is not projective and `id(X) ∈ [n, 2n - 1]` (Theorem D);
- `X` is not a stable retract of `Ω^{j+1} G` for any module `G` and
  any `j >= id(X)`; equivalently the canonical unit
  `X -> Ω^{id(X)+1} ℧^{id(X)+1} X` does not split (Theorem C). In
  particular `X` is not a stable retract of any `2n`-th syzygy.
- `X` is not a stable retract of `Ω^{n+1} G` for any `G ∈ 𝒢`
  (Lemma E): witnesses of finite projective dimension and
  semi-Gorenstein-projective witnesses are both excluded at every
  depth.
- `A` is not left weakly Gorenstein (Theorem F): some
  semi-Gorenstein-projective left module is not Gorenstein-projective.
  With Ringel--Zhang's right-weak-Gorensteinness of `A` (their
  `Ω℧`-argument, their theory), such an `A` would also answer
  Marczinzik's left/right weak-Gorenstein transfer question in the
  negative — two conjectures would fall at once.

The unit-splitting test is finite linear algebra over the base field
for an explicit algebra (compute `℧ = Tr Ω Tr` iterates, then decide
split-ness of one map in `stmod`), so it is a viable computational
sieve for the sibling thread's candidates once `id(_A A)` is known.

## 8. Status and frontier after this stratum

Proved here (arbitrary base field): Lemmas A, B, E; Theorems C, D, F.
The campaign target is now the single statement:

```text
(depth jump)  Under id(_A A) = n, the module X = Ω^n D(A) is a stable
retract of Ω^{j+1} G for some G and some j >= id(X).
```

Free: `X` is an `n`-th syzygy, `id(X) <= 2n - 1`, `X` is
semi-Gorenstein-projective, `X^*` is infinitely deloopable on the
right. Needed: at most `n` more steps of depth with a free witness.
At `n = 1` the statement is a theorem (Stratum P-1 via Bongartz gives
`X` projective outright). The first open case is `n = 2`,
`id(X) ∈ {2, 3}`: one or two extra depth steps.

Next candidate tools: Gelinas's torsionfreeness criterion for
delooping (relates unit-splitting to torsionfreeness of transposes of
`℧`-iterates — audit next), the four fetched delooping papers
(2311.00661v2, 2410.16422v1, 2606.11684v1), and the Bongartz-type
universal coresolution completions dualized to presentations
`0 -> A^d -> D(E) -> Q -> 0` (the P-1 mechanism in left-module form).
