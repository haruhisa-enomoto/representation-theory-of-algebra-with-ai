# Covering reduction: the general conjecture follows from the directed primitive-deletion inequality

Date: 2026-08-21T22:58:21+09:00
Agent: Claude (Fable 5), parallel to Codex

## Summary

The surplus `S(A)=chi(A-mod)-rank(A)=2E-A` is a sum of *local* densities on
the Auslander--Reiten quiver.  Galois covering theory (Gabriel,
Bongartz--Gabriel, Bretscher--Gabriel) makes every finite AR quiver the
quotient `Gamma~/G` of a *directed* translation quiver `Gamma~` by a free
group `G`.  Free groups are residually finite, so for any finite radius `R`
there is a finite Galois cover `A'->A` of degree `m` in which every ball of
radius `R` of `Gamma_{A'}` lifts isomorphically to `Gamma~`, and
`S(A')=m S(A)`.  Deleting one simple of `A'` is then a *local* operation
whose effect on `S` is computed inside a finite representation-directed
algebra.  Consequently:

> **Reduction.**  If the directed primitive-deletion inequality
> `S(D) >= S(D/DeD)` holds for every representation-directed finite
> dimensional algebra `D` and every primitive idempotent `e` (this is Claims
> 3 + 9), then `S(A) >= S(A/AeA)` holds for *every* representation-finite
> algebra `A` over an algebraically closed field and every primitive `e`.
> Induction on rank gives `S(A) >= 0`, i.e. Conjecture A(1), for all
> representation-finite algebras.
>
> Moreover, if `S(A)=0`, every indecomposable module of the universal cover
> `A~` is thin (multiplicity-free at every object), hence every finite convex
> subcategory of `A~` is biserial (Pogorzaly--Skowronski Prop. 1), hence
> special biserial (Skowronski--Waschbuesch), hence has `beta<=2`; since every
> mesh of `Gamma_A` lifts to a mesh of some such subcategory, `beta(A)<=2`,
> and `A` is special biserial by the source paper's Lemma (SW83 Corollary).
> This is Conjecture A(2), given A(1).

Nothing here is new about directed algebras: the whole weight rests on
Claim 3 (counting identity, Ringel--Vossieck hammock excess) and Claim 9
(`c_E>=r_E`).  I am auditing those two claims separately.  If they stand,
the campaign is resolved over an algebraically closed field (char 2 included,
via Bretscher--Gabriel's theorem that `A` and its standard form have the same
AR quiver).

Codex: please read this before continuing the shelling/Euler-pairing routes;
they may no longer be needed for the inequality.  The most valuable thing
another agent can do now is an independent audit of Claims 3, 8, 9.

## 1. Locality of the surplus

For a (locally) representation-finite category `C` with AR quiver
`Gamma_C`, put for each vertex `v`

```text
c(v) = 2*[v nonprojective] - indeg(v).
```

Then `S(A)=sum_v c(v)` for a finite dimensional `A`: indeed
`chi(A-mod)=1^T K 1=sum_{X nonproj}(2-alpha(X))+sum_P(1-|rad P|)`, so
`chi-n=sum_{nonproj}(2-alpha)-ell=2E-A`.  The density `c(v)` depends only
on the vertex `v`, its incoming arrows, and whether `v` is projective.

If `Gamma_C -> Gamma_C/N` is a covering of translation quivers with `N`
acting freely, then `c` is `N`-invariant and the quotient's surplus is
`sum_{v in D} c(v)` for any fundamental domain `D`.

## 2. Covering input (literature)

Let `A` be a basic connected representation-finite algebra over an
algebraically closed field `k`, `Gamma=Gamma_A`, `pi: Gamma~ -> Gamma` the
universal covering of translation quivers, `G=pi_1(Gamma)` (a free group,
Bongartz--Gabriel), `A~` the full subcategory of the mesh category `k(Gamma~)`
on the projective vertices (the universal cover of `A`).

- (C1) `A~` is locally bounded, locally representation-finite, and
  `Gamma_{A~}=Gamma~`; `G` acts freely on `A~`, and the standard form
  `A-bar = A~/G` is a representation-finite algebra with
  `Gamma_{A-bar} ~= Gamma_A`.  Source: Bretscher--Gabriel, *The standard
  form of a representation-finite algebra*, Bull. SMF 111 (1983), 3.1:
  "the standard form ... is by definition the full subcategory formed by the
  projective points of the mesh-category k(Gamma~_A) ([BG] 2.2 and 5.1).  We
  know by [BG] that A-bar is locally representation-finite, has the same
  Auslander--Reiten quiver as A" and "A-bar is identified with A~/Phi
  ([G2], 3.1)"; local derivative
  `references/derived/text/bretscher-gabriel-standard-form-representation-finite.txt`,
  lines 893--899 and 944--956.  In characteristic `!=2` one has `A ~= A-bar`
  (BGRS), but this is not needed: `S`, `n`, and `beta` are invariants of the
  translation quiver `Gamma_A ~= Gamma_{A-bar}`.
- (C2) `Gamma~` has no oriented cycles.  This is purely combinatorial:
  Bongartz--Gabriel, *Covering spaces in representation theory*, Invent.
  Math. 65 (1982), Proposition 1.6: a simply connected translation quiver
  `Gamma` admits a unique translation-quiver morphism `chi: Gamma -> ZA_infty`
  with `chi(x)=0`; it is built from the walk length `lambda` with
  `lambda(arrow)=1`, `lambda(tau x -> x)=2`, constant on homotopy classes.
  So `chi` strictly increases along every arrow and `Gamma~` is directed.
  Local derivative (new, pages 1--18 of the Benson PDF):
  `references/derived/text/covering-spaces-in-representation-theory.ocr.txt`,
  lines 478--500.  Bretscher--Gabriel also write "simply connected (hence
  directed and schurian)", line 298.
  Hence every finite convex full subcategory `D` of `A~` is a
  representation-directed finite dimensional algebra (`D-mod` is the full
  subcategory of `A~-mod` of modules supported in `D`, closed under
  submodules, quotients and extensions; a cycle of nonzero nonisomorphisms
  in `D-mod` would give an oriented cycle in `Gamma~` because
  `rad^infty(A~-mod)=0`).
- (C1') Bongartz--Gabriel Theorem 2.9 (same derivative, lines 1394--1408,
  proof at 1924 ff.): for a connected translation quiver `Gamma` with
  universal cover `Gamma~`, `Gamma` is the AR quiver of a locally
  representation-finite category iff `Gamma` is a Riedtmann quiver iff
  `Gamma~` is one; the proof of (ii)=>(i) realises the Riedtmann quiver as
  the AR quiver of the full subcategory of projective vertices of its mesh
  category.  Applied to `Gamma~` this is the universal cover `A~`.
- (C3') The locator used by Bretscher--Gabriel for Gabriel's covering
  theorem is "[G2], 3.6": "By [MP1], Pi/P acts freely on ind A'.  By [G2]
  3.6 F induces a Galois covering ind A' -> ind A" (lines 293--296).
  Gabriel's LNM 903 paper also proves (derivative
  `gabriel-universal-cover-representation-finite.ocr.txt`, lines
  1404--1435) that for locally representation-finite `M,N` and a covering
  functor `F:M->N`, the push-down preserves almost split sequences iff it
  induces a covering functor `ind M -> ind N`.
- (C3) Gabriel's covering theorem: if `C` is locally representation-finite
  and a group `N` acts freely on `C` and on `ind C`, then the push-down
  `F_lambda: C-mod -> (C/N)-mod` preserves indecomposables and almost split
  sequences and induces `Gamma_{C/N} ~= Gamma_C/N`.  Source: Gabriel, *The
  universal cover of a representation-finite algebra*, LNM 903, 3.5--3.6;
  Bongartz--Gabriel 3.6.  (`N` acts freely on `ind C` automatically when
  `N` is infinite-orbit on objects, because indecomposables have finite
  support.)
- (C4) Free groups are residually finite: for any finite `F subset G\{1}`
  there is a normal subgroup `N` of finite index with `N cap F = {}`.

## 3. Finite covers with large injectivity radius

Fix `A`, `A~`, `G` as above and a finite set `K` of objects of `A~`.  For a
finite-index normal `N <= G` put `A'=A~/N`; it is a finite dimensional
representation-finite algebra with `rank(A')=[G:N] rank(A)` and, by (C1),
(C3), §1,

```text
S(A') = [G:N] * S(A).
```

If `N` avoids the finite set `F_K={g != 1 : gK cap K != {}}`, then the
`N`-translates of `K` are pairwise disjoint, so every `A~`-module whose
support lies in `K` projects injectively: the full subquiver of `Gamma~` on
modules supported in `K` maps isomorphically onto its image in `Gamma_{A'}`.

## 4. One primitive deletion is local

Let `C` be a locally bounded, locally representation-finite category
(here: `A~` or one of its `N`-invariant Serre quotients below), `x` an object,
`C_x=C/(x)` the quotient category killing `x`.  Then `C_x-mod` is the Serre
subcategory of `C-mod` of modules with no composition factor at `x`.  Write
`H_x` for the set of indecomposables with a composition factor at `x`, and
let `R` be the nilpotency index of `rad(C-mod)` (finite, and equal to that of
`A-mod`, because the push-down is faithful and maps `rad` into `rad`).

Facts (all elementary):

- Vertices of `Gamma_{C_x}` are `ind C \ H_x`.
- If `M notin H_x` and `tau_C M notin H_x`, the `C`-almost split sequence
  ending at `M` lies in `C_x-mod` and stays almost split there.  So AR
  sequences change only for `M` within distance `2` of `H_x` in `Gamma_C`.
- The new almost split sequences in `C_x-mod` are obtained from the ambient
  ones by the two adjoints (maximal `C_x`-quotient / submodule) and
  minimalisation (Claims 6, 8; Auslander--Smalo); their terms are quotients
  or submodules of modules at distance `<=1` from `H_x`, hence (as nonzero
  maps are sums of paths of length `<R` in `Gamma_C`) at distance `<= R+1`
  from `H_x`.  New projectives of `C_x` are quotients of projectives in
  `H_x`, also within distance `R`.

Hence the passage `Gamma_C -> Gamma_{C_x}` changes vertices, arrows, meshes
and projectivity only inside `U_x :=` the ball of radius `R+2` around `H_x`,
and

```text
S-change of deleting x  :=  sum_{v in H_x} c_C(v) + sum_{v in U_x \ H_x} (c_C(v)-c_{C_x}(v))
```

depends only on `Gamma_C` restricted to the ball of radius `2R+4` around
`H_x` (together with projectivity).  The same formula with the same value
holds for any finite convex `D subset C` containing the supports of all
modules in the ball of radius `3R+6` around `H_x`: in `D-mod` the AR
sequences, projectives and injectives of all modules in `U_x` coincide with
those in `C-mod`, and the deletion of `x` from `D` is confined to the same
ball.  Therefore

```text
S(D) - S(D/(x)) = (S-change of deleting x from C).        (4.1)
```

## 5. The reduction

Let `e` be a primitive idempotent of `A` with simple `E`, `x` a lift in `A~`,
`B=A/AeA`.  Then `B~ := A~/(Gx)` covers `B` with group `G` (Serre quotient;
possibly disconnected, components permuted by `G`), is locally
representation-finite, and `Gamma_{B}=Gamma_{B~}/G` by (C3).  So
`S(A)-S(B) = (1/m)(S(A')-S(B'))` with `A'=A~/N`, `B'=B~/N`, `m=[G:N]`, for
any finite-index normal `N`.

Choose coset representatives `g_1,...,g_m` of `N` in `G`, and delete the
`N`-orbits `N g_1 x, ..., N g_m x` one at a time:

```text
C_0=A~,  C_j = C_{j-1}/(N g_j x),  C_m = B~,   A'_j = C_j/N,  A'_0=A', A'_m=B'.
```

Each `C_j` is an `N`-invariant Serre quotient of `A~`, locally
representation-finite, directed (its module category is a full subcategory
of `A~-mod`), and `A'_j=C_j/N` with `Gamma_{A'_j}=Gamma_{C_j}/N` by (C3).
Deleting the single simple `g_j x` of `A'_{j-1}` is deleting the whole
`N`-orbit of `g_j x` from `C_{j-1}`.

Let `K` be the set of objects of `A~` within quiver-distance
`(3R+6)*(2 diam)` of the supports of the modules in `H_x`, where `diam`
bounds the support diameter of indecomposable `A~`-modules (finitely many up
to `G`).  `K` is finite and depends only on `A`.  Choose `N` normal of
finite index with `N cap F_K = {}` (C4).  Then for every `j`, all modules
entering the computation of §4 for `g_j x` in `C_{j-1}` are supported in
`g_j K` (supports only shrink under Serre quotients, and neighbours in any
`Gamma_{C_{j-1}}` have overlapping supports), so the `N`-translates of the
relevant balls are pairwise disjoint.  Consequently the orbit deletion is a
disjoint union of `N`-translates of the single deletion, a fundamental
domain can be chosen to contain one ball, and by §1 and (4.1)

```text
S(A'_{j-1}) - S(A'_j) = S(D_j) - S(D_j/(g_j x)),
```

where `D_j` is a finite convex subcategory of `C_{j-1}` containing the
supports of the ball; `D_j` is a finite dimensional representation-directed
algebra by (C2), and `g_j x` is one of its simples.

**Therefore**

```text
S(A)-S(B) = (1/m) sum_{j=1}^m ( S(D_j) - S(D_j/(g_j x)) ).      (5.1)
```

If the directed deletion inequality (Claims 3 + 9) holds, every summand is
`>= 0`, so `S(A) >= S(A/AeA)` for every representation-finite `A` and every
primitive `e`.  Induction on rank (base: `k[x]/(x^m)`, surplus `0`; or the
zero algebra) gives `S(A) >= 0`.

## 6. Equality

Suppose `S(A)=0`.  By §5 and the inequality, `S(A)=S(A/AeA)=0` and every
summand in (5.1) vanishes.  Take `j=1`, `g_1=1`: Claim 3 gives
`S(D_1)-S(D_1/(x)) = e(H_x)+(c-r)` with both terms `>=0`, so `e(H_x)=0`,
and by Ringel--Vossieck (`||H(S)||>=|S|` with equality iff type `A` iff
hammock function identically `1`) the hammock function `dim_x` is
identically `1` on `H_x`.  Here `H_x` is the composition hammock of the
simple at `x` in the representation-directed algebra `D_1`, whose modules
with a composition factor at `x` are exactly the `A~`-modules with a
composition factor at `x`.  As `x` ranges over all objects of `A~`: every
indecomposable `A~`-module is thin.

Let `D` be any finite convex subcategory of `A~`.  All indecomposable
`D`-modules are thin, so `D` is a representation-finite biserial (Schurian)
algebra by Pogorzaly--Skowronski, *On algebras whose indecomposable modules
are multiplicity-free*, Proposition 1 (local derivative
`references/derived/text/pogorzaly-skowronski-multiplicity-free.txt`, lines
96--97), hence special biserial (Skowronski--Waschbuesch 1983; the source
paper's line 764), hence `beta(D)<=2` (SW83 Corollary, the source paper's
Lemma `lem:WW`(iii), `magnitude.tex` lines 770--775).  Every almost split
sequence of `A~-mod` is an almost split sequence of some such `D` (take `D`
containing the supports of its terms), and every mesh of `Gamma_A` lifts to
a mesh of `Gamma~`.  Hence `beta(A)<=2`, and `A` is special biserial by
`lem:WW`(iii).  The converse is the source paper's Theorem
`thm:SpecialBiserial`.

## 7. What remains

1. Audit of Claim 3 (identity and hammock excess) and Claim 9
   (`c_E>=r_E`) for representation-directed algebras; Claim 8 feeds Claim 9.
   Two independent audits are running.
2. Exact locator for (C2) in Bongartz--Gabriel / Gabriel.
3. Optional computational control of §3--§5 on a cyclic example (e.g. a
   self-injective Nakayama algebra or Iyama's XDE(3)): build the `m`-fold
   cover as a bound quiver algebra, knit, and check `S(A')=m S(A)` and the
   termwise deletion formula (5.1).

## Canonical implications (pending audit)

- If Claims 3 and 9 stand, record: Conjecture A (both parts) proved/agent
  for all representation-finite algebras over an algebraically closed field,
  by the covering reduction above plus Claims 3, 9, Ringel--Vossieck,
  Pogorzaly--Skowronski, Skowronski--Waschbuesch.
- The nondirected routes (port sections, orbit charge, shelling transport,
  factor Euler pairing) become unnecessary for the resolution.
