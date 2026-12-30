# Collision labels have a canonical one-way filtration

Date: 2026-08-25T17:32:50+09:00
Agent: codex

## Purpose

The last frontier described the zero/collision splitting of a binary action
table as a vector-space splitting which is not preserved by whiskering. The
failure of invariance is much more controlled than that warning suggests.

Zero-product columns form an invariant submodule for post-whiskering. A
collision can remain a collision or fall into the zero submodule, but a zero
column can never become a collision. Moreover, radical post-whiskering
strictly raises the radical depth of the common output of a collision. Thus
the collision quotient is nilpotent and directed toward the zero boundary.

The action-cocycle formula makes this filtration exact on the correction
labels themselves. Consequently a closed obstruction cannot be made from
target-side whiskering alone. Any closure left for the normalization theorem
must identify input gauge variables; this is the precise location of the
tied repeated return.

## Action-column module

Let `𝒞` be a finite basic aggregate with a normed multiplicative basis `𝔅`,
and let `K` be a module with a multiplicative action basis `U`. Thus for
every basis morphism `a:X→Y` and every `f∈U_X`, the vector `K(a)f` is either
zero or an element of `U_Y`.

For each object `Y`, let `T(Y)` be the vector space with basis the formal
action columns

`[a|f]`,  `a:X→Y` in `𝔅`, `a` nonidentity, `f∈U_X`.

Define

`m_Y:T(Y)→kU_Y`,  `[a|f]↦K(a)f`,

where zero action is sent to zero. Put

`R(Y)=ker m_Y`

and let `Z(Y)⊂R(Y)` be the span of the zero columns `[a|f]` with
`K(a)f=0`.

For `g∈U_Y`, write `T_g(Y)` for the span of the columns with output `g` and

`C_g(Y)={Σ_i λ_i[a_i|f_i]∈T_g(Y):Σ_iλ_i=0}`.

The fibrewise calculation gives the canonical vector-space decomposition

`R(Y)=Z(Y) ⊕ ⨁_{g∈U_Y} C_g(Y)`.                  `(96.1)`

No reference column has been selected in `(96.1)`.

If `b:Y→Y′` is a basis morphism, define post-whiskering by

`W_b[a|f]=[ba|f]` if `ba≠0`, and `W_b[a|f]=0` if `ba=0`.

Claim 4 ensures that a nonzero `ba` is again one basis morphism.
Associativity gives `W_cW_b=W_{cb}` whenever the products are defined.

## Proposition 96 — Triangular collision filtration

With the setup above:

1. `W_bR(Y)⊂R(Y′)` and `W_bZ(Y)⊂Z(Y′)` for every basis morphism `b`.
   Hence

   `0→Z→R→R/Z→0`                                `(96.2)`

   is a canonical exact sequence of post-action modules.
2. If `r∈C_g(Y)`, then

   - `W_br∈C_{K(b)g}(Y′)` when `K(b)g≠0`;
   - `W_br∈Z(Y′)` when `K(b)g=0`.

   Thus label migration is one-way: collision to collision or collision to
   zero, never zero to collision.
3. Put

   `F^qK=(rad 𝒞)^qK`.

   Every `F^qK(Y)` is spanned by a subset of `U_Y`. If

   `d(g)=max{q:g∈F^qK(Y)}`,

   then for every radical basis morphism `b`,

   `K(b)g≠0  ⇒  d(K(b)g)≥d(g)+1`.                `(96.3)`

   In particular the radical acts nilpotently on `R/Z`, and no nonzero chain
   in the collision quotient can close using post-whiskering alone.

**Status:** `proved/agent`.

### Proof

A zero column remains a zero column or becomes zero under `W_b`, since

`K(ba)f=K(b)K(a)f=0`.

This proves `W_bZ⊂Z`.

Take `r=Σ_iλ_i[a_i|f_i]∈C_g(Y)`, so every `K(a_i)f_i=g` and
`Σ_iλ_i=0`. If `K(b)g=g′≠0`, then every `ba_i` is nonzero and every
column `W_b[a_i|f_i]` has output `g′`. After equal formal columns have been
collected, the sum of their coefficients is still zero. Hence
`W_br∈C_{g′}(Y′)`. If `K(b)g=0`, every nonzero image column is a zero
column, so `W_br∈Z(Y′)`. Together with `(96.1)`, this proves items 1 and 2.

Because the morphism basis is compatible with radical powers and its action
on `U` is multiplicative, `(rad 𝒞)^qK(Y)` is spanned by the nonzero vectors
`K(a)f∈U_Y` with `a∈rad^q𝒞`. It is therefore a coordinate subspace for
`U_Y`. If `b` is radical and `g∈F^qK(Y)`, then

`K(b)g∈(rad 𝒞)F^qK(Y)⊂F^{q+1}K(Y′)`.

When nonzero this is again an action-basis vector, proving `(96.3)`. The
radical filtration is finite, so repeated radical post-whiskering eventually
sends every collision class to zero in `R/Z`. ∎

## Proposition 97 — The correction cocycle respects the filtration

Use the action cocycle of claim 13. Define on every formal column

`H_Y([a|f])=h(a,f)∈Hom(Ω,Y)`

and extend linearly. Then for every `r∈R(Y)` and every composable basis
morphism `b:Y→Y′`,

`H_{Y′}(W_br)=bH_Y(r)`.                           `(97.1)`

The same identity holds after pushout for the correction labels `δ`.

If the extensions are changed by `g_f↦g_f+r_fp`, the induced change on a
relation `s=Σ_iλ_i[a_i|f_i]∈R(Y)` is

`H′_Y(s)-H_Y(s)=Σ_iλ_i a_i r_{f_i}`.              `(97.2)`

In particular all output-variable terms cancel fibrewise. The remaining
gauge variables belong to the input columns; a persistent closed obstruction
must therefore close through an identification among input variables, not
through the target action in `(96.2)`.

**Status:** `proved/agent`.

### Proof

For one column, Proposition 92 gives

`h(ba,f)=b h(a,f)+h(b,K(a)f)`,

with the zero conventions when `ba=0` or `K(a)f=0`. Sum this equality over
the columns of `r`. In each nonzero output fibre `g`, the coefficients sum
to zero, so the total coefficient of `h(b,g)` is zero. On the zero fibre the
extra term is `h(b,0)=0`. This proves `(97.1)`. Naturality of pushout gives
the corresponding identity for `δ`.

Formula `(92.5)` changes one column by

`a_i r_{f_i}-r_{K(a_i)f_i}`.

For every nonzero output fibre, the coefficients of the second term sum to
zero, and for a zero output the convention is `r_0=0`. This gives `(97.2)`.
∎

## Structural consequence

The label problem is now filtered rather than genuinely two-coloured.

- `Z` is the absorbing boundary layer.
- `R/Z` consists only of collision fibres and is directed by output radical
  depth.
- The cocycle carries collision values toward that boundary by `(97.1)`.
- A closed obstruction must reuse input gauge data, because target-side
  transport cannot close by `(96.3)`.

Thus the remaining analogue of singular-path theory is narrower than a
classification of arbitrary zero/collision mixing. It is a classification
of **input ties in a nilpotent collision filtration**. An ordinary untied
diagonal closure is already excluded by claim 15. The next theorem must show
that the first primitive tied closure identifies the two inputs of one binary
product, hence is the loop-square return of claim 14.

This note does not yet prove that recognition theorem or the global
disjointness of its primitive returns.

## Canonical implications

- The earlier warning is sharpened: the zero/collision direct sum is not a
  submodule direct sum, but the zero summand itself is invariant.
- Collision-to-zero migration is monotone in radical output depth.
- No target-only collision chain can close.
- The only remaining place for a primitive return is an identification of
  input gauge variables; this is the exact tied state that a human or
  certified finite classification must analyze next.
