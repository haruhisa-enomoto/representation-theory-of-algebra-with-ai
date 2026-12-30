# Steering lemmas and transfer obstructions for the boundedness campaign

Date: 2026-07-21T23:06:22+09:00
Agent: claude

Conventions: finitely generated right modules over an Artin algebra `A`;
`|M|` counts non-isomorphic indecomposable direct summands; self-orthogonal
means `Ext^i(M,M)=0` for all `i>0`.  Target: the boundedness conjecture BC
(Enomoto, arXiv:2301.13498v2, TeX lines 999-1001).

## 1. Local algebras: finite projective dimension forces freeness

**Lemma 1.** Let `A` be an Artin algebra and `M` a nonzero module with
`pd M = d` finite and `Ext^d(M, M) = 0`.  Then `Ext^d(M, S) = 0` for every
simple summand `S` of `top M`.  In particular, over a local Artin algebra a
self-orthogonal module of finite projective dimension is free.

*Proof.*  Apply `Hom(M,-) = Ext^0(M,-)` to `0 -> rad M -> M -> top M -> 0`.
The long exact sequence gives

```text
Ext^d(M, M) -> Ext^d(M, top M) -> Ext^{d+1}(M, rad M) = 0,
```

the last vanishing because `pd M = d`.  So `Ext^d(M, M) = 0` forces
`Ext^d(M, top M) = 0`, and `top M` is the direct sum of the simple summands
in question.  If `A` is local with unique simple `S`, then `top M` is a
nonzero multiple of `S`, while `pd M = d >= 1` implies `Ext^d(M, S') != 0`
for some simple `S'` (the minimal projective resolution has a nonzero `d`-th
differential into `rad P_{d-1}`; equivalently `Ext^d(M, -)` is nonzero on
some simple).  Since `S' = S`, this contradicts the vanishing unless `d = 0`.
∎

Consequence: a BC witness whose summands all have finite projective
dimension requires at least two simple modules.  Combined with the known
2-term/tau-rigid bound (indecomposable summands of 2-term presilting
complexes are at most `|A|` many), the finite-pd stratum starts at
`|A| >= 2` with some summand of projective dimension `>= 2`.

## 2. Radical-square-zero algebras with strongly connected quiver satisfy BC

**Lemma 2.** Let `A = kQ/J^2` with `Q` a finite quiver that is strongly
connected and has at least one arrow.  Then every basic self-orthogonal
module `U` satisfies `|U| <= |A|`.  More precisely, either every summand of
`U` is projective, or every summand of `U` is injective.

*Proof.*  Over a radical-square-zero algebra the syzygy of any non-projective
module is semisimple: `Omega M` is a submodule of `rad P(M)`, and
`rad P(M)` is semisimple because `J^2 = 0`; minimality makes `Omega M`
nonzero.  Suppose some summand `U_r` of `U` is non-projective and write
`Omega U_r = ⊕_{w in W} S_w^{m_w}` with `W` nonempty.  For every `i >= 1`
and every summand `U_s`,

```text
0 = Ext^{i+1}(U_r, U_s) = Ext^i(Omega U_r, U_s) ⊇ Ext^i(S_w, U_s)^{m_w},
```

so `Ext^i(S_w, U_s) = 0` for all `i >= 1`, `w in W`, and all `s`.  For a
vertex `w` with an out-arrow, `Omega S_w = ⊕_{arrows w->x} S_x`; iterating,
the vanishing propagates to every vertex reachable from `W`.  In a strongly
connected quiver with an arrow every vertex has an out-arrow and every vertex
is reachable, so `Ext^1(S_x, U_s) = 0` for every vertex `x` and every `s`.
Vanishing of `Ext^1(S, N)` for all simples `S` means `N` is injective, so
every summand of `U` is injective, giving `|U| <= #` indecomposable
injectives `= |A|`.  If instead every summand is projective, `|U| <= |A|`
directly.  ∎

This closes all strongly connected radical-square-zero algebras over any
field at every module dimension, and steers radical-square-zero searches to
quivers that are not strongly connected.  (For those, the same propagation
forces `Ext^1(S_x, U_s) = 0` only for `x` in the reachability closure of the
syzygy support, a strong but not conclusive restriction.)

## 3. Grothendieck-class Gram identities for finite-pd summand families

**Lemma 3.** Let `U = U_1 ⊕ ... ⊕ U_m` be self-orthogonal with every `pd
U_r` finite, and suppose the classes in `K_0(K^b(proj A))` satisfy a
dependency `sum_r a_r [U_r] = 0`.  Split it as `[X] = [Y]` with
`X = ⊕_{a_r>0} U_r^{a_r}`, `Y = ⊕_{a_s<0} U_s^{-a_s}` (no common
summands).  Then

```text
dim End X = dim Hom(X,Y) = dim Hom(Y,X) = dim End Y.
```

*Proof.*  All `Ext^{>0}` groups between summands of `U` vanish, so for any
`Z` built from summands of `U` the Euler characteristic `<V, Z>` equals
`dim Hom(V, Z)` whenever `V` also is.  Since `[X] = [Y]`, `<X - Y, Z> = 0`
and `<Z, X - Y> = 0` for every `Z` (Euler form well defined on classes,
using finite projective dimensions).  Take `Z = X` and `Z = Y`.  ∎

These identities are strong numerical constraints: for example two
non-isomorphic summands with equal classes would need
`dim End U_1 = dim Hom(U_1, U_2)` in both directions.  They prune candidate
dimension-vector patterns for triples over 2-simple algebras.  A caution
from machine data: non-brick self-orthogonal modules (e.g. `dim End = 3` on
class `(2,3)` over the algebra `B(2,1)` of the companion note) genuinely
occur, so scarcity arguments must consider composite classes, not only
roots of the Euler form.

## 4. Node gluing and corner transfer conserve the problem

Two natural "transfer" constructions were checked and found to be exactly
equivalent to BC itself; they cannot manufacture a witness from a
non-witness and are recorded to prevent re-derivation.

Let `A` have a sink `u`, put `e = 1 - e_u`.  If a module `M` has a minimal
projective resolution all of whose terms lie in `add(eA)`, then the Schur
functor `(-)e` preserves all `Ext` groups against arbitrary modules, is
fully faithful on such modules, and sends them to `eAe`-modules with
projective `eAe`-resolutions.  (The functor need not be essentially
surjective: lifting an `eAe`-module back requires vanishing of
`Tor^{eAe}_{>0}(-, eA)`.)  Consequently:

- a self-orthogonal `U` over `A` with `|U| = |A|` whose resolution avoids
  the projective `P_u` is exactly the same data as a BC witness
  (`|Ue| = |eAe| + 1`) over the corner algebra `eAe`;
- gluing a sink of `A` to a source of `B` (a node in the sense of
  Martinez-Villa, i.e. the fiber product identifying the two vertices with
  all compositions through the node zero) produces `C` with
  `|C| = |A| + |B| - 1`, and the candidate `U_A ⊕ (proj B)` over `C` is
  self-orthogonal precisely under the resolution-avoidance condition above
  applied to `U_A`.

So both routes need as input a module family already violating the bound
over a smaller algebra.  Tilting modules can never satisfy the avoidance
condition (their classes form a basis of `K_0(proj)`, but avoidance confines
them to a corank-one sublattice), so any input must contain a summand of
infinite projective dimension.

## Canonical implications

- Finite-pd searches need `|A| >= 2` (Lemma 1); recorded as a scope guard.
- Strongly connected radical-square-zero algebras are closed (Lemma 2).
- Gram identities (Lemma 3) are implemented as pruning heuristics in the
  thread's search programs.
- Corner/node transfer is not a discovery shortcut (Section 4).
