# The minimal object is equivalent to the pair, and must have class zero

Date: 2026-08-05T14:58:18+09:00
Agent: claude

Status: the converse (Theorem C') and the class-zero forcing are
`proved/agent` (LES chases and Euler-form arithmetic); the Mattoo
object audit is `proved/source` (dimensions read from
arXiv:2510.26107v1 with checks recorded here); the existence of a
class-zero minimal object is `open`; the geometric examples of
nonzero-class minimal objects are standard facts cited for contrast.

## 1. Theorem C': the converse of the phantom-extension construction

Let `(U, V)` be any same-class pair in the sense of P46: both
exceptional, `[U] = [V]`, all four blocks `RHom` concentrated in
degree `0` and one-dimensional off the diagonal, both compositions
zero.  Pick the generator `f : V -> U` and set `X = fib(f)`, so there
is a triangle `X -> V --f--> U -> X[1]`.  Then LES chases give:

- `RHom(X, U) = 0`: applying `RHom(-,U)`, the map
  `End(U) -> Hom(V,U)` is `o f`, an isomorphism of one-dimensional
  spaces (`f != 0`, both sides `C`);
- `RHom(U, X) = C (deg 0) + C (deg 1)`: applying `RHom(U,-)`, the map
  `Hom(U,V) -> End(U)` is `f o -`, which is zero (zero composition),
  so both `C`'s survive into `RHom(U,X)`;
- `RHom(X, V) = C (deg -1) + C (deg 0)`: applying `RHom(-,V)`, the
  map `Hom(U,V) -> End(V)` is `o f`, again zero, so
  `H^{-1}(X,V) = ker = C` and `H^0(X,V) = coker = C`;
- `RHom(X, X) ~= RHom(X, V)`: apply `RHom(X,-)` to the triangle and
  use `RHom(X,U) = 0`.

So `End(X) = C`, `Hom(X, X[-1]) = C`, and all other self-Homs vanish:
`X` is exactly a **minimal object** in the sense of P46 (total
self-Hom dimension `2`, the floor), with `[X] = 0` and the partner
conditions of Theorem C satisfied automatically.  Combined with P46
Theorem C:

**The same-class pair and the class-zero minimal object (with adapted
exceptional partner) are equivalent data.**  The reduction is exact --
nothing is lost in either direction.

Orientation remark: running the construction in the opposite category
swaps the odd self-Hom to degree `+1` and the extension to the other
side (`U -> V' -> X`).  So both normalizations `Hom(X,X[-1]) = C` and
`Hom(X,X[1]) = C` serve, each with its own extension direction.

## 2. The class-zero forcing

`[V] = [U]` forces `[X] = 0` in `K_0`, hence `ch(X) = 0` rationally
and `chi(X, T) = chi(T, X) = 0` for every `T`.  No sheaf and no
module has class zero.  This disqualifies every geometric realization
of the minimal self-Hom pattern:

- quasi-simple modules in homogeneous tubes of tame hereditary
  algebras (`End = C`, `Ext^1 = D End(tau-fixed) = C`, `Ext^2 = 0` by
  heredity): dimension vector nonzero;
- `O_C(a)` for `C` a rational curve with `C^2 = 0` on a rational
  surface (fiber class): `End = C`, `Ext^1 = H^0(N_C) = C`,
  `Ext^2 = H^1(N_C) = 0`: torsion class nonzero -- and indeed the
  partner arithmetic fails numerically (`chi(X, O(D)) = -2 != 0` in
  the check run on the fiber class);
- `O_E` on an elliptic curve: `RHom = C + C[-1]` on the nose, but
  CY1 categories contain no exceptional objects at all.

These are all "pencil objects": the odd self-Hom is the
Kodaira--Spencer tangent of the pencil.  This is the categorical
face of the P44/P45 tangent wall -- and here it is **harmless**: the
minimal object is the invisible glue between the letters, not a
letter, so its one tangent class never enters the orthogonality
ledger of `U + V`.

Conclusion: the glue must be a genuine complex of class zero with
total self-Hom dimension `2`.  Numerically-invisible objects with
minimal homological size are exactly what phantom categories are made
of -- the owner's KLS steer lands precisely here.

## 3. Audit of Mattoo's three object classes (arXiv:2510.26107v1)

All three constructed object classes of the phantom `A` on the
ten-point blowup sit far above the floor:

| object | self-Homs (degrees: dims) | total |
|---|---|---|
| generator `Q` | co-connective, no negative self-Homs (Cor. after Prop. re strong generator) | large |
| `i* kappa(x)` | `0:1, 1:14, 2:92, 3:139, 4:60` | `306` |
| `P = i*(iota_* L)`, `C in \|-nF\|` | `0:1, 1:e_1, 2:4n^2+e_2, 3:3n^2` | `>= 74` at `n = 3` |

Checks: `chi = 1 - 14 + 92 - 139 + 60 = 0` for the skyscraper
projection; for `P`, `chi = (1 - e_1 + e_2) + n^2 = -chi(G,G)`-shift
`= 0` via `chi(iota_* L, iota_* L) = -C^2 = -n^2`.  Both vanish as
Lemma A (P46) requires.  Notably all three classes have self-Homs in
**non-negative** degrees only; a minimal object needs its odd
self-Hom in degree exactly `-1` or `+1`, so the direct-`[-1]`
normalization requires objects outside all three constructed classes
(cones/twists), while the `[+1]` normalization is
deformation-theoretic: a simple point of Mattoo's moduli stack
`sM(A)` on a smooth one-dimensional component with no negative and
no `>= 2` self-Homs.  The `i* kappa(x)` family has `Hom^1 = C^2 + C^12`
(two geometric directions from moving `x`, twelve phantom-internal
directions, one per non-surviving exceptional slot): the twelve
internal directions are the natural cone inputs for the next
stratum.

Structural remarks, both elementary: the minimal object's Ext-algebra
is intrinsically formal (`Lambda[theta]`, `|theta| = d` odd: all
higher `A_infty`-products land in degrees `2 - 2k + (k`-fold `d`-part)
that the two-dimensional algebra misses), so
`thick(X) ~= perf(Lambda[theta_d])` with `K_0 = Z`; consequently
`thick(X)` is **never admissible** in a phantom (admissibility would
inject `Z` into `K_0(A) = 0`).  A minimal object, if it exists, sits
crookedly in `A` by necessity.

## 4. The machine-facing stratum

Class-zero two-term complexes over a finite-dimensional algebra `A`
are exactly the complexes `P --phi--> P` (same projective in both
terms, `g`-vector zero).  The `[-1]`-normalized minimal condition is
finite linear algebra in `K^b(proj A)`:

```text
End(X) = C,   Hom(X, X[-1]) = C,   Hom(X, X[1]) = 0,
```

(`|n| >= 2` vanishes automatically for two-term complexes).  This is
searchable with the Rust QPA port: fix small `A` and small `P`,
stratify `phi in rad End(P)` up to the `Aut(P) x Aut(P)`-action, and
compute homotopy Homs.  A hit plus an exceptional partner
`U in K^b(proj A)` with `RHom(U,X)` adjacent-balanced would realize
the same-class pair inside `K^b(proj A)` -- with the module
realization step (P24) still separate.  A structural no-go over all
finite-dimensional algebras would instead force the pair into the
strictly-geometric (phantom) world and sharpen the front again.

Next strata, in order:

1. close a first `phi`-stratum over small local and two-simple
   algebras (the P44/P45 hosts are natural first `A`'s);
2. cones over the twelve phantom-internal deformation directions of
   `i* kappa(x)` in Mattoo's model;
3. the Serre-functor obstruction check of P46 (unchanged).

## Canonical implications

- The Boundedness front's categorical core is now an exact
  equivalence: same-class pair `<=>` class-zero minimal object with
  adapted exceptional partner.  Any attack or no-go can work on
  whichever side is more computable.
- Class-zero forcing: the glue object can never be a sheaf or module;
  every "pencil object" realization (tubes, fiber classes, elliptic
  structure sheaves) is disqualified by its nonzero class, not by its
  homology.  The tangent wall is harmless on the glue.
- Minimal objects have formal exterior Ext-algebras and never
  generate admissible subcategories of a phantom.
- New finite search surface: `g`-vector-zero two-term complexes
  `P -> P` with self-Hom pattern `(1, 1, 0)` in degrees `(0, -1, 1)`,
  over small algebras, up to `Aut x Aut`.
