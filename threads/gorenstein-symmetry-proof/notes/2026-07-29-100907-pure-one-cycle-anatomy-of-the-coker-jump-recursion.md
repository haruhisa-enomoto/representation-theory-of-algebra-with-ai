# Stratum P-26: pure 1-cycle anatomy of the coker-jump recursion

Date: 2026-07-29T10:09:07+09:00
Agent: claude
Thread: gorenstein-symmetry-proof

Setting: `id(_A A) = 2`; conventions of claims 28–32. For a module `X`
on either side, `can_X : X → X**`, `t(X) = ker(can_X)`,
`q(X) = coker(can_X)`; AB sequence for left `X`:
`0 → Ext^1(Tr X, A) → X → X** → Ext^2(Tr X, A) → 0` with Ext on the
right side (mirror for right `X`, Ext on the left side). The claim-29
run alternates torsion descent (`E ↦ t(E)`) and coker jumps
(terminal `E` torsionless ↦ new obstruction space `q(E)`); horn (C)
is a never-halting run, and over a finite field it splits into
(C*-per) eventually periodic and (C*-∞) unbounded (claim 32(c)).

A **pure 1-cycle** is the shortest possible periodic behavior: a
type-(a) terminal `E` (nonzero, torsionless, fully orthogonal:
`Ext^{1,2}(E, A) = 0`) with `q(E) ≅ E` and `q(E)` again torsionless,
so the run repeats `E` verbatim forever. This note records the proved
anatomy of such a configuration. It is NOT yet a kill; the goal is to
pin the structure until one of the constraints snaps.

## Lemma II6 (self-extension anatomy)

Let `E` be a pure 1-cycle. Fix an isomorphism `q(E) ≅ E` and write
`π : E** → E` for the induced epimorphism. Then:

1. `0 → E →^{can_E} E** →^{π} E → 0` is exact.
2. `E**` is torsionless and fully orthogonal, and the dual sequence
   `0 → E* →^{π*} E*** →^{(can_E)*} E* → 0` is exact.
3. `(can_E, can_{E**}, can_E)` is a morphism of short exact sequences
   from (1) to its double dual
   `0 → E** →^{(can_E)**} E**** →^{π**} E** → 0`, and the snake gives
   `0 → q(E) → q(E**) → q(E) → 0`: `q(E**)` is a self-extension of
   `E` of dimension `2 dim E = dim E**`.
4. `φ := can_E ∘ π ∈ End(E**)` satisfies `φ² = 0` and
   `ker φ = im φ = can_E(E) ≅ E`.
5. `𝔷·E = 0` and `𝔷²·E** = 0` for the trace ideal `𝔷` of claim 31.

Proof. (1) is the definition of `π` (torsionless kills `t`). (2):
`E**` is a dual, and `can_{X*}` is always a split monomorphism (see
II7), so `t(E**) = 0`; the long exact sequence of `Hom(−, A)` on (1)
uses `Ext^{1,2}(E, A) = 0` twice: it closes the dual sequence on the
right and gives `Ext^{1,2}(E**, A) = 0` (degree `> 2` is free from
`id(_A A) = 2`). (3): both squares commute by naturality of `can`
applied to `can_E` and to `π`; the snake sequence starts
`0 → t(E) → t(E**) → t(E) → q(E) → q(E**) → q(E) → 0` and
`t(E) = t(E**) = 0`. (4): `π ∘ can_E = 0` gives `φ² = 0`;
`φ(x) = 0 ⟺ π(x) ∈ ker(can_E) = t(E) = 0 ⟺ x ∈ ker π = im can_E`.
(5): obstruction spaces are `A/𝔷`-modules (claim 31(a)), and in (1)
the outer terms are killed by `𝔷`. ∎

## Lemma II7 (the dual cycle is split)

For any module `X`, `(can_X)* ∘ can_{X*} = id_{X*}`; hence `can_{X*}`
is a split monomorphism and every dual module is torsionless. For a
pure 1-cycle `E`, set `F := E*` (right module). Then:

1. The exact sequence of II6(2) is the AB data of `F` in split form:
   `t(F) = 0`, `can_F = can_{E*}` is a split mono, and
   `F** = E*** ≅ F ⊕ F` with `q(F) ≅ F`.
2. `F` is a right-side pure 1-cycle with SPLIT canonical sequence.
3. Iterated duals double: the `2k`-th dual of `E` has dimension
   `2^k dim E`, the `(2k+1)`-st has dimension `2^k dim E*`. In
   Krull–Schmidt terms, `F** ≅ F ⊕ F` says the additive map
   `[X] ↦ [X**]` on the split Grothendieck group has the eigenvector
   `[F]` with eigenvalue `2`.

Proof. The identity: for `f ∈ X*` and `x ∈ X`,
`((can_X)*(can_{X*}(f)))(x) = can_{X*}(f)(can_X(x)) = can_X(x)(f)
= f(x)`. (1): in II6(2) the epi is `(can_E)*`, which `can_{E*}`
splits, so `E*** = can_{E*}(E*) ⊕ π*(E*) ≅ F ⊕ F`, and
`coker(can_F) ≅ π*(E*) ≅ F`. (2)–(3) follow by induction, dualizing
the split sequence. ∎

Remark. The left cycle is a possibly non-split self-extension
(II6(1)); its dual cycle is always split. If the LEFT sequence also
splits, `E** ≅ E ⊕ E` — allowed by all constraints so far.

## Lemma II8 (terminals live in `r(𝔷)`)

Let `E` be ANY type-(a) terminal (torsionless, `𝔷E = 0`), not
necessarily periodic. Then:

1. Any embedding `E ↪ A^N` (torsionless) lands in `r(𝔷)^N`, where
   `r(𝔷) = {a : 𝔷a = 0}` is a two-sided ideal and a left
   `Ā = A/𝔷`-module.
2. Every `f ∈ E* = Hom_A(E, A)` has image in `r(𝔷)`, and
   `E* = Hom_A(E, r(𝔷)) = Hom_Ā(E, r(𝔷))` (`r(𝔷)` as an
   `(Ā, A)`-bimodule; the right `A`-structure of `E*` does not
   descend to `Ā` in general).
3. Support pin: `supp(soc _A E) ⊆ supp(soc _A r(𝔷))`.

Proof. (1): components of the embedding are killed by `𝔷` since `E`
is; `r(𝔷)` is a left ideal because `𝔷x ⊆ 𝔷` for `x ∈ A`, a right
ideal directly. (2): `f(E)` is a homomorphic image of a `𝔷`-killed
module inside `A`; `A`-linear maps between `𝔷`-killed modules are
`Ā`-linear. (3): from (1), `soc E ↪ soc(r(𝔷)^N)`. ∎

This re-derives HH3 (`r(𝔷) = 0` kills type-(a) terminals) and claim
33 (`domdim(A_A) ≥ 1` kills them); the new content is that the whole
duality theory of a terminal is the `Ā`-module theory of `E` against
the dualizing ideal `r(𝔷)`.

## Proposition II9 (top-Ext pin on the dual cycle)

Let `0 → A → I⁰ → I¹ → I² → 0` be the minimal injective coresolution
of `_A A`; then `I^j = D(T_j)`, so `I² = ⊕_{v ∈ supp T₂} I(v)^{m_{2,v}}`.
For ANY right module `M`, `q(M) ≅ Ext²_{A\text{-mod}}(Tr M, A)` is a
quotient of `Hom_A(Tr M, I²)`, and
`dim Hom_A(Tr M, I(v)) = dim e_v(Tr M)`. Consequently, for a
right-side 1-cycle `F` (`q(F) ≅ F`):

1. `dimvec(Tr F)` must meet `supp T₂`: if `e_v Tr F = 0` for all
   `v ∈ supp T₂` then `F = 0`.
2. `dim F ≤ Σ_{v ∈ supp T₂} m_{2,v} · dim e_v(Tr F)`.

Proof. The AB sequence of the right module `M` computes `q(M)` as
`Ext²` of the left module `Tr M` into `A`, which is the top
cohomology of `Hom(Tr M, I•)` — a quotient of `Hom(Tr M, I²)`. The
coresolution dualizes the minimal projective resolution
`0 → T₂ → T₁ → T₀ → DA → 0` of `DA_A` (apply `D`); and
`Hom_A(G, D(e_vA)) ≅ D(e_vA ⊗_A G) = D(e_vG)` for left `G`. ∎

## Lemma II10 (Euler identity for fully orthogonal left modules)

For a left module `X` with `Tor_{1,2}(DA, X) = 0` (equivalently
`Ext^{1,2}(X, A) = 0`, i.e. fully orthogonal at `id(_A A) = 2`),
tensoring `T•` with `X` is exact, and with `d = dimvec X`,
`m_j = (m_{j,v})_v`:

  `dim X* = ⟨m₀ − m₁ + m₂, d⟩` (since `DA ⊗_A X ≅ D(X*)`).

The claim-29(b) identity for `X ∈ 𝒯` is the special case `X* = 0`.
Consistency on a pure 1-cycle: `dimvec E** = 2 dimvec E` gives
`dim E*** = 2 dim E*`, matching II7(1) — the cycle is arithmetically
self-consistent; no dimension contradiction exists at this level.

## Status and failed kill attempts (recorded honestly)

- Splitting the left sequence would give `E** ≅ E ⊕ E`; dualizing is
  then consistent (`E*** ≅ E* ⊕ E*` is true anyway by II7). No
  contradiction — a naive `E*** ≅ E*` reflexivity assumption would
  kill it instantly, but duals are only split-monomorphically
  reflexive (`can_{X*}` split mono, not iso, in general).
- Dimension doubling of iterated duals (II7(3)) is not obstructed:
  no known bound on `dim X**` in terms of `dim X` at `id = 2`.
- The Euler identity (II10) is exactly compatible with the cycle.

The live pressure points are: (i) the eigenvalue-2 Krull–Schmidt
structure of `[F**] = 2[F]` — finitely many indecomposables of each
dimension over a finite field, and `(−)**` preserves iso-classes, so
the multiset of indecomposable summands of `F` must be an
eigenvector; (ii) `q(E**)` is a self-extension of `E` (II6(3)) — if
the run through `E**` is also constrained, the tower
`E, E**, E****, …` gives infinitely many fully-orthogonal torsionless
modules with controlled `q`; (iii) the pin II9(1) crossed with the
locked-simple annihilations (claim 24(d)) on `Tr F`.

## Canonical implications

- Claim 34: pure 1-cycles at `id(_A A) = 2` carry the proved
  structure II6–II10; any kill of horn (C*-per) at period 1 must
  break one of the recorded pressure points; and every type-(a)
  terminal's dual theory is `Ā`-module theory against `r(𝔷)` (II8).

## Frontier

1. Kill the split dual cycle `F** ≅ F ⊕ F` via Krull–Schmidt: study
   `(−)**` on indecomposables of bounded dimension over GF(2); an
   eigenvector of eigenvalue 2 needs `dim`-doubling chains of
   indecomposables inside `add`-orbits — is that compatible with
   `t(F) = 0` and `q(F) ≅ F` componentwise?
2. Period `p ≥ 2` and cycles with descent (`t^m(q(E)) ≅ E`): does
   the snake morphism of II6(3) transport along descent?
3. Cross II9(1) with claim 24(d) (`U_S`-annihilations) and claim 32
   (II3 layer transfer) to constrain `Tr F` at `supp T₂`.
4. (C*-∞): unbounded runs still need a growth obstruction; the
   doubling tower of II7(3) may be the wrong scale — compare with
   `q`-jump dimension `dim q(E) = dim E** − dim E`.
