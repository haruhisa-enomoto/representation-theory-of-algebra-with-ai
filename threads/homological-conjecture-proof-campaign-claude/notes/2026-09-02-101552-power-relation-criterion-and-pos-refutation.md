# Round 49: the loop-subalgebra map, the power-relation criterion, and the numerical (POS) refutation

Date: 2026-09-02T10:15:52+09:00
Agent: claude

Owner direction (2026-09-02): the owner allocated the Extension
Conjecture `EC_all` (census claim 36) to this campaign as the live target
and asked for a big result, working in short rounds with recorded
intermediate results.  This supersedes the earlier independence rule that
kept EC on the fallback list; the codex threads remain untouched.

Conventions.  `A = kQ/I` is a finite-dimensional elementary algebra over a
field `k` (`I` admissible, `J` the arrow ideal of `kQ`, `JI + IJ` the
subspace of `I` spanned by products with a positive-length path on at least
one side).  Left modules; `v` a vertex with a loop `x`, `e = e_v`,
`S = S_v = Ae/Je`.  `n` is the nilpotency index of `x` in `A`, so
`x^n in I`, `x^{n-1} notin I`.  `R_n = k[x]/(x^n)`, `k = R_n/(x)`, and
`Ext_{R_n}(k,k) = k[ε] (n=2)` or `k[ε,t]/(ε^2)` (`n>=3`, `|ε|=1`, `|t|=2`),
with `t` non-nilpotent.

## 1. The loop-subalgebra map (proved)

`R_n -> eAe`, `x |-> x`, is a unital ring map (`x^n = 0` in `A`).  The
functor

```text
F : mod A -> mod R_n,     M |-> eM (restricted along R_n -> eAe)
```

is exact and `F(S) = k`.  Hence `F` induces a graded algebra map

```text
φ : Ext_A(S,S) -> Ext_{R_n}(k,k)
```

(Yoneda; any exact functor induces a multiplicative map on Yoneda Ext).
In degree 1, `Ext_A^1(S,S) = (eJe/eJ^2e)^*`, `Ext^1_{R_n}(k,k) = (xR_n/x^2R_n)^*`,
and `φ` is dual to the inclusion of the line `kx`; so the loop class
`θ = x^*` maps to `ε`.

Consequences.

- (n = 2)  `φ(θ^i) = ε^i != 0`, so `θ` is non-nilpotent and
  `Ext_A^i(S,S) != 0` for all `i`.  This re-derives the square-zero loop
  propagation (`extension-conjecture-proof:3`) in two lines.
- (n >= 3)  The image of `φ` is a graded subalgebra of `k[ε,t]/(ε^2)`
  containing `ε`.  If it contains `t`, it contains `ε^a t^m` for all
  `m`, so `Ext_A^i(S,S) != 0` for every `i >= 0` and any preimage `τ` of
  `t` is a non-nilpotent element of `Ext_A(S,S)`.

## 2. Degree-two criterion (proved)

Theorem.  `φ` is nonzero in degree 2 iff `x^{⊗ n} notin (JI + IJ)e_v`,
i.e. iff the loop power `x^n` is a minimal relation of `A` at `v`.

Proof.  Let `P_• -> S` be the minimal projective resolution, with
`P_1 = ⊕_{α: s(α)=v} A e_{t(α)}`, generator `[α] |-> α in Je`.  Then
`Ω^2 S = { Σ c_α [α] : Σ c_α α = 0 }`.  Writing every `ρ in I e_v` uniquely
as `ρ = Σ_α ρ_α α` (first arrow `α`) gives a surjection
`I e_v -> Ω^2 S`, `ρ |-> Σ ρ̄_α [α]`, with kernel `IJ e_v`, and it carries
`JI e_v` onto `J·Ω^2 S`; so `top(Ω^2 S) = I e_v/(JI+IJ)e_v`, the minimal
relations starting at `v`, with `(v,v)`-part `Ext_A^2(S,S)^*`.

Let `Q_•` be the periodic minimal `R_n`-resolution of `k`
(`Q_i = R_n`, differentials `x, x^{n-1}, x, ...`).  A chain map
`Q_• -> eP_•` lifting `id_k` can be chosen with `Q_0 -> eAe`, `1 |-> e`;
`Q_1 -> eP_1`, `1 |-> [x]`; and `Q_2 -> eP_2`, `1 |-> ζ` with
`d ζ = x^{n-1}[x] in Ω^2 S`.  The induced map
`Hom(P_2,S) -> Hom(Q_2,k)` sends a class supported on the relation
generator `[ρ]` to the coefficient of `e` in the `[ρ]`-component of `ζ`.
This is nonzero for some `(v,v)`-relation iff `x^{n-1}[x] notin J·Ω^2 S`
(elements of `J P_2` have no unit coefficients, and `ζ` is determined up
to `Ω^3 S ⊆ J P_2`).  Under the identification above, `x^{n-1}[x]`
corresponds to `ρ = x^n`, so the condition is `x^{⊗n} notin (JI+IJ)e_v`.  ∎

Corollary (power-relation criterion).  If some loop representative `x`
at `v` has its nilpotency power `x^n` as a minimal relation of `A`, then
`Ext_A^i(S_v,S_v) != 0` for all `i >= 0`, and `Ext_A(S_v,S_v)` contains a
non-nilpotent element.

Scope.  Monomial algebras: the least power `x^t in I` is a generator of the
monomial ideal and cannot contain a shorter generator as a subword, so the
criterion re-derives Green--Solberg--Zacharia.  It is independent of the
special-biserial theorem: `E2` below is special biserial (non-string) and
fails the criterion.  The criterion needs no Koszulity, grading, or
noetherianity.

Calibration (QPA python binding, port commit `d4ffd709`, `GF(2)`, left
modules, two vertices, loop `x` at `1`, `a: 1->2`, `b: 2->1`; scratch
`powerrel_test.py`):

| algebra | `x^3` minimal? | `dim Ext^i(S_1,S_1)`, `i = 0..14` |
|---|---|---|
| `E1 = (x^3, x^2-ab)`, dim 13 | yes | `1,1,2,1,1,1,1,1,1,1,1,1,1,1,1` |
| `E4 = (x^3, x^2-ab, ba)`, dim 9 | yes | `1,1,2,2,3,4,5,7,9,12,16,21,28,37,49` |
| `E2 = (x^2-ab, xa, bx)`, dim 7 | no (`x^3 = x(x^2-ab)+(xa)b`) | all `1`; `Ω^4 S ≅ S` |
| `E3 = (x^2-ab, xa)`, dim 9 | no | all `1`; `Ω^3 S ≅ Ω S` |

The two criterion cases show the predicted all-degree nonvanishing; the two
non-criterion cases satisfy EC by periodicity, which the criterion does not
see.

## 3. The bigraded degeneration always satisfies the criterion (proved)

Give `x` weight 1 and every other arrow weight 0.  The weight filtration
of `A` is multiplicative; let `G = gr_x A = kQ/gr_x(I)` and
`G' = gr_J G = kQ/I'` (radical filtration).  Then `I'` is bihomogeneous
for (weight, length), `dim G' = dim A`, `x` is still a loop, and the
nilpotency power `x^{n'}` of `x` in `G'` is a minimal relation of `G'`:
a path has weight `<=` length with equality only for pure loop powers, so
an expression `x^{⊗n'} = Σ u_i ρ_i v_i` of bidegree `(n',n')` forces
`u_i = x^a`, `v_i = x^b`, and `ρ_i = c·x^{m}` with `m < n'`, contradicting
`x^m != 0` in `G'`.  Hence EC holds for `G'` at `v`, with a non-nilpotent
class in `Ext_{G'}^2(S,S)` (section 2).  The passage back to `A` is the
May spectral sequence of the two filtrations; whether the non-nilpotent
class survives is exactly the remaining problem on this route.

## 4. Numerical (POS) is false; the Euler refinement survives

The round-43 matrix-Hilbert statement (POS) was searched exhaustively
(`pos_search.py`, exact integer arithmetic, inverse series to order 40):

| stratum | cases | solutions |
|---|---|---|
| `r=2`, degree 2, entries `<= 3` | 49,152 | 0 |
| `r=2`, degree 3, entries `<= 2` | 354,294 | 4 |
| `r=3`, degree 2, entries `<= 1` | 131,072 | 18 |

So (POS) fails as a pure positivity statement.  Every solution found has
corner series `1+t`, `1+t+t^2`, or `1+t+2t^2`; the first violates the
`x^2`-lemma (`Ext^2 != 0`), and all have corner Euler characteristic `1`
or `2`, which `extension-conjecture-proof:71` (`Σ(-1)^n b_n = 0` in `k`)
excludes in characteristic zero.  The `1+t+2t^2` solutions are open in
characteristic 2 at the numerical level only.  Conclusion: the Koszul
stratum cannot be closed by Hilbert series; the Euler constraint must be
carried along, and structure beyond dimensions is needed.

## 5. Bounded corner Tor (corollary of the codex record)

With `f = 1-e`, `Γ = fAf`, `extension-conjecture-proof:23` says that
bounded self-Ext forces the derived quotient `A/^L AfA` to have infinite
total homology, whose positive part is `Tor_{i-1}^Γ(eAf, fAe)`.  Hence EC
holds at `v` whenever `Tor_i^Γ(eAf,fAe) = 0` for `i >> 0`; in particular
whenever `pd_Γ(fAe) < ∞` or `pd_{Γ^op}(eAf) < ∞`.  For the latter there is
also a direct proof: the compact generator `G = cone(Af ⊗^L_Γ fA -> A)` is
then perfect over `A`, so `S in thick(G)` would give `pd_A S < ∞`,
contradicting the Strong No Loop theorem.

## 6. Working conjecture and next round

All known EC cases (square-zero loop, monomial, PBW, Koszul with noetherian
dual, periodic simples, and now the power-relation stratum) produce a
non-nilpotent element of `Ext_A(S,S)`.  Working conjecture (EC-strong):
a simple with a loop always has a non-nilpotent self-extension class.
Round 50 will study how the non-nilpotent class of `G'` behaves under the
deformation to `A`, starting with `E2`, where `Ext_A(S,S)` is
one-dimensional in every degree and the periodicity class must be the
survivor.

## Canonical implications

- Ledger: round 49; EC re-allocated by owner; power-relation criterion
  proved (new EC stratum beyond monomial/SB, calibrated in QPA); numerical
  (POS) refuted with the Euler refinement recorded; bigraded degeneration
  always satisfies the criterion; EC-strong named as working conjecture.
