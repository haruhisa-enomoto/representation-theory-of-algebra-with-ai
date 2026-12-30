# Round 55: the killed-generator lemma and the structure of the entrance into `^⊥S`

Date: 2026-09-02T13:34:16+09:00
Agent: claude

Conventions as in round 54 (right modules, paths left to right, `P = eA`,
`S = P/eJ`, `x` a loop at `v`).  All statements are for an arbitrary
finite-dimensional elementary algebra; Ω-finiteness is not used here.

## 1. The killed-generator lemma (proved)

Lemma 1.  Let `N` be a right `A`-module with projective cover
`π: P(N) -> N`, let `g = π(e_g)` be a minimal generator of `N` at a vertex
`w` (so `e_g` is the generator of a summand `e_wA` of `P(N)`), and let
`c in e_wA` satisfy `gc = 0`.  Then `e_g c in ΩN`, and `e_g c` is a minimal
generator of `ΩN` (i.e. `e_g c notin (ΩN)J`) whenever

```text
c notin Σ_{ω in ΩN} (ω)_g · J,
```

where `(ω)_g in e_wA` is the `e_g`-coordinate of `ω`.  Since every
`(ω)_g` lies in `e_wJ`, this holds in particular whenever `c notin e_wJ^2`,
e.g. when `c` is an arrow.

Proof.  `π(e_g c) = gc = 0`.  If `e_g c = Σ_l ω_l r_l` with `ω_l in ΩN` and
`r_l in J`, comparing `e_g`-coordinates gives `c = Σ_l (ω_l)_g r_l`.  ∎

Corollary 1.1 (killed loop).  If `N` has a minimal generator `m` at `v`
with `mx = 0`, then `Ext_A^1(N,S) != 0`.  Hence, for every `i >= 0`: if some
marked minimal generator of `Ω^iS` is killed by the loop, then
`Ext^{i+1}(S,S) != 0`.

Corollary 1.2 (killed bridge).  If `N` has a minimal generator `g` at a
vertex `w` and an arrow `β: w -> v` with `gβ = 0`, then `Ext_A^1(N,S) != 0`.
Consequently, for every module `N in ^⊥S` (in particular for every member
of the terminal set `Z` of an Ω-finite failure and all its syzygies),
every minimal generator is moved to a nonzero element by every arrow
into `v`, and every marked minimal generator of a cap is moved to a
nonzero element by the loop.

Proof.  `Ext^1(N,S) ≅ Hom(ΩN,S)` for the projective cover (maps from
`P(N)` to `S` vanish on `ΩN ⊆ P(N)J`), so it is nonzero iff `ΩN` has a
minimal generator at `v`; apply Lemma 1 with `c = x`, resp. `c = β`.  ∎

Remark.  Round 49's criterion is Lemma 1 for `N = ΩS = eJ`, `g = x`,
`c = x^{n-1}`: the condition `x^{n-1} notin Σ (ω)_x J` is exactly
`x^n notin JI + IJ`.

## 2. Annihilators of marked generators of a cap (proved)

Lemma 2.  Let `M` be a cap (round 54) with marked minimal generator `m`.
Then

```text
ann_{eA}(m) = { c in eA : mc = 0 } ⊆ eAfA,
```

and every `c in ann(m)` can be written `c = Σ_l u_l s_l` with
`u_l in eAe_{w_l}` (paths from `v` to `f`-vertices) and `s_l` paths from
`w_l` to the end vertex of `c`.  In particular the cyclic module `mA`
surjects onto the right module `L_A = eA/eAfA`, and the least `k` with
`mx^k = 0` satisfies `k >= 2` and `x^k in UV = eAfAe`.

Proof.  `e_m c in ΩM`, and `ΩM in add(^⊥S ∪ proj)` is generated at
`f`-vertices, so `e_m c = Σ_l ω_l s_l` with `ω_l in ΩM e_{w_l}`; take
`e_m`-coordinates.  `k >= 2` is Corollary 1.1.  ∎

## 3. What this says about a failure of EC

Suppose EC fails at `v` with last marked degree `N`, so
`Ω^N S = M_1 ⊕ ... ⊕ M_s ⊕ (members of ^⊥S)` with caps `M_j`.  Then:

- every marked generator of `Ω^N S` is not killed by the loop, and its
  loop-nilpotency `k` has `x^k in eAfAe`;
- every generator of every `Ω^i S`, `i > N`, is moved to nonzero elements
  by all arrows into `v`;
- the marked generators of the caps have annihilators inside the
  idempotent ideal `eAfA`, so the cyclic submodules they generate surject
  onto `L_A`.

For Ω-finite `S` these constraints apply to finitely many candidate caps
and to the finite Ω-closed set `Z`.  The next step is to combine
Lemma 1 (applied to the `e_m`-coordinates of `ΩM` for a cap `M`, with
`c = x^k`) with the freeness `M/MfA ≅ L^{w(M)}` of Lemma 3 of round 54, to
decide whether a cap can be a syzygy summand of `S` at all.

## 4. The bridge-cycle splitting as a pullback (proved)

Assume one loop `x` at `v`, arrows `a: v -> w`, `b: w -> v`, `xa = 0`,
`x^2 = ab`, and left multiplication by `b` injective on `eA` (equivalently
on `eJ`, since `b notin J^2`).  Put `K_1 = {c in eA : xc = 0}` (so
`K_1 ⊇ aA ∋ x^2`) and `D = {d in e_wA : ad in xA}`.  Then `Ω^2 S` (for
the presentation `eA ⊕ e_wA -> eJ`, `(c,d) |-> xc + ad`) is the pullback
of the projective cover `eA -> xA` along `-a·: D -> xA`, so

```text
0 -> K_1 -> Ω^2 S -> D -> 0
```

is exact and splits iff `d |-> ad` lifts to an `A`-map `φ: D -> eA` with
`xφ(d) = ad`.  Moreover `D = kb ⊕ ann_{e_wA}(a·)` with
`b·eJ ⊆ ann(a·) = Ω(aA)`, and `x^2·eJ = 0`.  Consequently: if
`ann_{e_wA}(a·) = b·eJ ⊕ N'` for some submodule `N'`, then
`φ(b) = x`, `φ(bc) = xc` (`c in eJ`), `φ|_{N'} = 0` is a well-defined lift,
so `K_1 | Ω^2 S`, and together with `b·eJ ≅ eJ = ΩS` being a summand of
`Ω(aA)` this yields the marked 2-cycle `ΩS -> aA -> ΩS` whenever `aA` is a
summand of `K_1` (e.g. `K_1 = aA`).  Both splittings of round 54's Lemma 5
therefore reduce to the single condition that `b·eJ` split off
`ann_{e_wA}(a·)`.  In `E3` one has `ann(a·) = b·eJ`; in `H2` and `H3`,
`ann(a·) = b·eJ ⊕ N_2` with `N_2` the period-one summand.

## Canonical implications

- Ledger: round 55; killed-generator lemma proved (a minimal generator
  killed by an arrow forces a marked syzygy; round 49 is the special case
  of loop powers), with its consequences for caps and for the terminal set
  of an Ω-finite failure.
