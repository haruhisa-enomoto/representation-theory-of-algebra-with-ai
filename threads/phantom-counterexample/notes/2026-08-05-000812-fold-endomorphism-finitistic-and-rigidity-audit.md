# Finitistic dimensions and rigidity of fold-endomorphism algebras

Date: 2026-08-05T00:08:12+09:00
Agent: codex

## Status and scope

This note proves a two-sided finitistic-dimension theorem for the original
KLS partial-resolution algebra and uses the exact one-periodicity of its
singularity category to settle several fixed-algebra conjecture tests
positively.  It is a target-selection result, not a new counterexample.

The conclusion is structural: the original KLS algebra cannot refute the
Finitistic Dimension, Gorenstein Symmetry, Nakayama, Auslander--Reiten,
Gorenstein Projective, or first Tachikawa conjectures.  Adjoining the phantom
fold `X_i` destroys the finite-global-dimension quotient used in the proof,
so those tests reopen for the enlarged algebra, but no failure witness is
currently available there.

## 1. A two-sided fold-endomorphism theorem

Let `R` be a finite-dimensional Iwanaga--Gorenstein algebra, let
`N=direct-sum_i N_i` be Gorenstein-projective, and suppose each summand has
a fold sequence

```text
0 -> N_i -> Q_i -> N_i -> 0
```

with `Q_i` projective.  Put

```text
M=R direct-sum N,
B=End_R(M),
C=B/BeB ~= stable End_R(N),
```

where `e` is the idempotent of the `R` summand.  Assume
`h=gldim(C)<infinity`.

**Theorem.**  Both little finitistic dimensions of `B` are finite.  With
right modules in the first display and left modules in the second, one has

```text
findim(mod-B)       <= id(R_R)   + h + 2,
findim(B-mod)       <= id(_R R)  + h + 2.
```

Moreover `B` is not self-injective whenever `C!=0`; more precisely, for the
idempotent `f_i` of `N_i` and its image `bar(f_i)` in `C`,

```text
Ext_B^2(bar(f_i)C, B_B) ~= C bar(f_i) != 0,
Ext_B^2(C bar(f_i), _B B) ~= bar(f_i)C != 0.
```

### Proof

Applying `Hom_R(M,-)` to the fold sequence gives the exact right-module
resolution

```text
0 -> f_i B -> Hom_R(M,Q_i) -> f_i B -> bar(f_i)C -> 0.
```

This is the KLS calculation at arXiv:2608.00177v1, `draft6.tex` lines
973--1033.  All three terms before the quotient module are projective over
`B`, so every projective right `C`-module has `B`-projective dimension at
most two.

The dual calculation is also exact.  Applying `Hom_R(-,M)` gives

```text
0 -> B f_i -> Hom_R(Q_i,M) -> B f_i -> C bar(f_i) -> 0.
```

The cokernel is stable `Hom_R(N_i,M)`: a map through a projective extends
across `N_i -> Q_i` because `Ext_R^1(N_i,P)=0` for every projective `P`,
using that `N_i` is Gorenstein-projective.  Thus every projective left
`C`-module likewise has `B`-projective dimension at most two.

A `C`-module has a `C`-projective resolution of length at most `h`; replacing
its terms by the displayed `B`-resolutions gives `B`-projective dimension at
most `h+2`, on either side.  In particular, every simple right quotient
module has `B`-injective dimension at most `h+2`, because its dual is a left
quotient module of `B`-projective dimension at most `h+2`; the mirrored
statement holds for simple left quotient modules.

Solberg's idempotent inequality is

```text
findim(B) <= findim(eBe)
             + sup{id_B(S): S a simple B/BeB-module}.
```

It is recorded in Green--Psaroudakis--Solberg, arXiv:1808.03564,
`arxiv-source.tex` lines 2773--2778, with the right-module finitistic
convention at lines 453--457.  Since `eBe~=R` and the little finitistic
dimension of a side of an Iwanaga--Gorenstein algebra is bounded by the
self-injective dimension on that side, the first inequality follows.  Apply
the same argument to `B^op` for the second.

Finally, applying `Hom_B(-,B)` to the two length-two resolutions and using
the evaluation identifications leaves precisely the corresponding stable
Hom space as the second Ext group.  Each contains the surviving identity of
`N_i`, giving the asserted nonvanishing and excluding self-injectivity.  QED.

## 2. Consequences for the original KLS algebra

For the KLS construction, `R=Lambda` is Iwanaga--Gorenstein and the thirteen
folds are Gorenstein-projective (`draft6.tex` lines 593--616).  Their fold
sequences are at lines 647--678.  KLS identify the quotient `C` with a
finite-dimensional directed algebra and prove it has finite global dimension
at lines 938--1055.  The theorem therefore applies to their exact algebra
`A` on both sides.

The following fixed-algebra consequences are now rigorous.

1. `A` satisfies the little Finitistic Dimension Conjecture on both sides.
   Hence it satisfies Gorenstein Symmetry by the corrected two-sided
   implication [`homological-implications:50`](../../homological-implications/CLAIMS.md#50-two-sided-finitistic-dimension-implies-gorenstein-symmetry-corrected).
   If the two self-injective dimensions are finite, Zaks's equality makes
   them equal; otherwise they are both infinite.  The Ext calculation above
   shows that a finite common value would be at least two.

2. It satisfies the Nakayama Conjecture by Happel's
   `FDC_L => Vanishing => Nunke => GNC => NC` chain, source-audited in
   [`homological-implications:1`](../../homological-implications/CLAIMS.md#1-happels-side-normalized-finitistic-dimension-chain).
   Since `A` is not self-injective, its dominant dimension is therefore
   finite.

3. KLS identify `D_sg(A)` with a nonzero one-periodic Laurent category
   (`draft6.tex` lines 1100--1212).  For every nonzero object `Y`, the
   one-periodicity transports `id_Y` to a nonzero map `Y -> Y[1]`.
   Consequently `D_sg(A)` has no nonzero presilting objects: the Singular
   Presilting Conjecture holds for `A`.  Chen--Hu's criterion
   `SPC(A)=>ARC(A)` is at arXiv:2011.02729v1, `arxiv-source.tex` lines
   237--253.  It follows that `A` satisfies the Auslander--Reiten and
   Gorenstein Projective conjectures.  It also satisfies the first Tachikawa
   conjecture by
   [`homological-implications:11`](../../homological-implications/CLAIMS.md#11-fixed-algebra-tachikawa-relations).
   The second Tachikawa conjecture is not a test here because `A` is not
   self-injective.

Thus the original KLS algebra is on the positive side of all of these named
conjectures.  Testing longer ordinary resolutions of the same algebra cannot
turn it into a counterexample to them.

## 3. What changes after adjoining the phantom fold

For

```text
A_i=End_Lambda(M_0 direct-sum X_i),
C_i=A_i/A_i e A_i=stable End_Lambda(N direct-sum X_i),
```

the orthogonality `Hom(E,F_i[*])=0` makes `C_i` triangular, with diagonal
blocks the old directed algebra `C_0` and the finite-dimensional local
algebra `D_i`.  A finite-dimensional local algebra has little finitistic
dimension zero: a nonprojective module cannot have finite projective
dimension (Rickard, arXiv:1804.09801v1, `injgen.tex` lines 1131--1142).
The Fossum--Griffith--Reiten triangular inequality at
arXiv:1808.03564, `arxiv-source.tex` lines 2405--2418 therefore shows that
`C_i` has finite little finitistic dimension on both sides.

It does **not** have finite global dimension.  Its local-block residue simple
has infinite projective dimension over `D_i`, and the triangular embedding
preserves that obstruction on the appropriate side.  The fold resolutions
still show that every projective `C_i`-module has `A_i`-projective dimension
at most two, but this no longer resolves the local simple.  Solberg's
inequality needs finite `A_i`-injective dimensions for all quotient simples;
finite `findim(C_i)` alone does not provide them.  Equivalently, the derived
quotient detects nontrivial higher relative Tor, so `A_i e A_i` is not a
homological idempotent ideal.

Accordingly FDC, Gorenstein Symmetry, Nakayama, ARC, and GPC genuinely reopen
for `A_i`, but the construction currently supplies no witness against any of
them.  The new local simple is especially unsuitable for ARC: it already has
at least 21 first self-extensions.  These branches have lower expected value
than changing the periodization itself.

## Canonical implications

- Exclude the original KLS algebra from counterexample searches for FDC,
  GSC, Nakayama, ARC, GPC, and TC1.
- Retain the two-sided fold-endomorphism theorem as a reusable test for later
  partial-resolution constructions.
- Do not transfer those positive conclusions automatically to the enlarged
  folded-corner algebra `A_i`; its quotient has infinite global dimension.
