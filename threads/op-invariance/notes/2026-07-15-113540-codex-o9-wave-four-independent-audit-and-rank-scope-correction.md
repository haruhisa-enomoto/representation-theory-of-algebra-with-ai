Date: 2026-07-15T11:35:40+09:00
Agent: codex
Type: correction
Campaign: universal-op-algebraically-closed
Strand: cumulative-marked-activity
Related strands: characteristic-hall, auslander-differentials, exact-euler-characteristics

# O9 wave-four independent audit and constrained-rank scope correction

## 0. Verdict

The mathematical core of
`2026-07-15-111643-codex-minimal-dm-kernel-blindness-and-mesh-cut-repair.md`
and its three addenda passes independent audit after the wall-avoidance and
actual-relation corrections already made in those addenda.

The exact durable package is:

1. the finite minimal-deficiency theorem and its dummy-completed DM block are
   proved;
2. `kappa(Phi h)=0` is proved when `h` avoids the ambient projective mesh
   columns, and this hypothesis holds for the formal characteristic witnesses
   because their construction explicitly discards projective-wall support;
3. the contravariant simple-functor `Ext^2` formula has the stated orientation;
4. the hereditary `A4` defect block and its one-`Ext^2` support repair are exact;
5. the actual crossing pair refutes the universal simple-`Ext^2` repair, and
   the path `(8->11)rho_7` is an actual relation-ideal occurrence;
6. Hom support union bare relation support is exactly directed reachability.

One further status correction is necessary.  In the crossing example the
relation occurrence repairs the **manually augmented support graph**, which
has a unique perfect matching.  No owner matrix induced by the actual
Auslander differential with its shared coefficients has been constructed.
Consequently neither a differential determinant nor a generic/full-rank
repair is proved, even for this fixed crossing pair.  Any stronger wording in
the parent note about an independent differential variable or an actual
chain-level rank repair is superseded by this scope correction.

## 1. Minimal deficiency and the DM completion

Let `S` be inclusion-minimal with `|N(S)|<|S|`.  Every proper subset satisfies
Hall.  For each `d in S`,

```text
|S|-1 <= |N(S-{d})| <= |N(S)| <= |S|-1.
```

Hence all three quantities are equal, so the deficiency is one,
`N(S-{d})=N(S)`, and Hall gives a perfect matching from `S-{d}` onto `N(S)`.
This proves all assertions of Proposition 1.1, including the singleton case.

After adjoining a right vertex `star` adjacent to every `d in S`, each dummy
edge belongs to a perfect matching: use it and a matching of
`S-{d}` with `N(S)`.  Thus all left vertices lie in the same allowed-edge
component through `star`.  Every vertex of `N(S)` is matched in any perfect
matching and hence joins that same component.  The balanced completion is
therefore one factor-connected deficiency-zero DM block.  This justifies the
DM conclusion without presupposing a matching in the original deficient
graph.

## 2. Exact scope of kernel blindness

With columns indexed by mesh endpoints, write

```text
r_X=[tau X]_split-[E_X]_split+[X]_split.
```

If `h(P)=0` for every ambient indecomposable projective, then only genuine
almost-split columns occur and

```text
Phi h = sum_(X nonprojective) h(X) r_X.
```

Applying the split-to-exact quotient `kappa` kills every summand, proving
`kappa(Phi h)=0`.  This proof is field-independent once the mesh formula is
available.  If this split chain is supplied by Schmidmeier's actual
right-exact presentation, the audited identity identifies its image with the
class of the kernel, so zero charge makes that particular presentation monic.
It does not manufacture a presentation for an arbitrary formal split chain.

The formal characteristic construction really has the required hypothesis:
`scan_marks_and_singleton_witnesses` computes the radical support and skips it
whenever it meets the ambient projective wall before recording singleton
witnesses.  On the minus shore the same statement is applied to the reversed
translation quiver.  By contrast, plus-admissibility of an arbitrary packet
does not imply ambient-projective avoidance.  Thus the corrected statement in
`2026-07-15-112333-codex-kernel-blindness-scope-and-simple-ext2-correction.md`
is exact; the unqualified “every admissible singleton factor hammock” wording
in the parent note is false as a proved scope.

## 3. Simple-functor `Ext^2` orientation

For the contravariant simple functor
`s_X=C(-,X)/rad_C(-,X)` and nonprojective `X`, the almost-split sequence gives

```text
0 -> C(-,tau X) -> C(-,E_X) -> C(-,X) -> s_X -> 0.
```

Applying `Hom(-,s_Y)` and Yoneda gives

```text
Ext^2(s_X,s_Y) = s_Y(tau X).
```

The preceding differential is zero on the simple top because all components
of `tau X -> E_X` are radical.  Over the chosen algebraically closed field,
this is one-dimensional exactly when `Y` is isomorphic to `tau X`, and zero
otherwise.  Therefore the graph convention in the notes is correct:

```text
Ext^2(s_p,s_m) != 0  iff  m=tau(p).
```

No such formula is asserted for projective `p`.

## 4. Independent `A4` verification

An independent QPA run on the equioriented `A4` control reproduces the ten
dimension vectors, the projective set `{0,1,2,3}`, the injective set
`{0,4,5,6}`, and

```text
tau={4:7,5:9,6:1,7:8,8:3,9:2}.
```

The emitted almost-split arrows, together with their translation-incidence
boundary mates, reproduce the twelve arrows in the certificate.  Direct
recalculation of all six factor equations gives the defects in (3.4) of the
parent note; every hammock avoids its relevant projective wall and every
defect has zero module-`K_0` charge.

The four distinct witnesses `3,4,7,8` are simple.  Direct contacts plus
ordinary Hom therefore give

```text
G_0 = [1 0 0
       1 0 0
       0 1 1].
```

Its unique minimal deficient left set is `{1,2}`, with neighborhood `{4}`.
The block split chain is

```text
q_1^+ + q_2^+ - q_4^- = -e_0+e_2+e_5.
```

For interval modules of `1->2->3->4`, this is the genuine sequence

```text
0 -> M_2 -> M_0 -> M_5 -> 0,
```

where the first map includes the terminal interval and the quotient is the
initial interval.  Hence its split chain is nonzero while its exact `K_0`
class is zero.

The almost-split sequence ending at `7` is

```text
0 -> 8 -> 9 -> 7 -> 0,
```

so `Ext^2(s_7,s_8)=k`.  Adding the corresponding owner edge `(2,5)` gives

```text
G_2 = [1 0 0
       1 1 0
       0 1 1],
```

with the unique matching `(1,4),(2,5),(3,6)`.  This is an exact fixed-example
support repair and a valid independent-variable generic-support calculation.
It is not a universal differential construction; crossing refutes that
candidate.

## 5. Crossing refutation and the actual relation occurrence

The QPA oracle independently reproduces the crossing translation and the
relevant actual AR arrows.  The minus witnesses are the simple modules
`8,3,4`, the problematic plus witness `7` is simple, and the Hom dimensions
are

```text
Hom(8,11)=1, Hom(3,11)=Hom(4,11)=0,
Hom(8,10)=0, Hom(3,10)=1, Hom(4,10)=0,
Hom(8,7)=Hom(3,7)=Hom(4,7)=0.
```

These ranks persist from `GF(2)` to its algebraic closure.  Including direct
contacts gives

```text
G_Hom = [1 1 0
         0 1 1
         0 0 0].
```

Since `tau(7)=11` and none of the three minus witnesses is `11`, simple
`Ext^2` adds no edge to the last row.  Thus `{9}|empty` is a genuine
defect-one block and the universal simple-`Ext^2` mesh-cut candidate is
refuted in the selected algebraically closed field.

The AR sequence ending at `7` has actual relation

```text
rho_7 : 11 -> 5 -> 7 = 0,
```

and `8->11` is an actual irreducible arrow.  In any actual bound-quiver
presentation of the Auslander category, the free path

```text
(8->11)rho_7 = 8->11->5->7
```

is therefore a nonzero presentation-level element of `J R` (up to the chosen
path-multiplication convention).  Its endpoints cross the isolated owner cut.
If one manually adds that occurrence as edge `(9,5)`, the selected support is

```text
G_rel = [1 1 0
         0 1 1
         1 0 0],
```

and it has the unique matching `(0,11),(4,12),(9,5)`.

What is not supplied is a functorial owner matrix whose entry is this
occurrence and whose other entries carry the actual differential's shared
coefficients.  Treating each displayed occurrence as an independent scalar
defines a generic support matrix, not the actual constrained differential.
Accordingly the fixed result is “actual relation occurrence plus support
matching,” not “actual differential rank repair.”  The latter, its universal
version, and unit-current normalization all remain open.

The actual-relation addendum is also necessary: an arbitrary
representation-finite category need not be the undeformed path category of
its AR quiver modulo ordinary mesh relations.  Only the fixed crossing
relation above is certified; the universal route must use an actual
relation-ideal or bar presentation.

## 6. Bare relation support is reachability

For an actual presentation `Gamma=kQ/R`, choose any directed path `p:x->y`.
If its residue is nonzero, then `Hom_Gamma(x,y)` is nonzero.  If its residue is
zero, the nonzero free path belongs to `e_y R e_x`.  Conversely, nonzero Hom
or relation support between two vertices requires at least one directed path
between them.  Hence

```text
Hom support union bare relation-ideal support
  = directed reachability support.
```

This proves the warning in
`2026-07-15-112808-codex-bare-relation-support-is-reachability-addendum.md`.
Giving every such pair an independent variable merely restates
Characteristic Hall.  The tool-bearing content can only come from the
filtration and shared coefficients of the actual differential, followed by a
constrained-rank theorem.

## 7. Re-verification and artifact scope

The permanent verifier was rerun with

```bash
uv run python experiments/op-invariance/characteristic_dm_mesh_cut_probe.py
```

All thirteen top-level checks passed, including the three `A3/A4` Hall checks,
the six `A4` factor-hammock and charge checks, and the crossing refutation.
An earlier redirected rerun was byte-identical to the stored JSON after
deleting the generated date.  The script's `scope` metadata was corrected to
mention the crossing masks `599/6246`; the paired JSON and Markdown were then
regenerated.  The script also passes `py_compile`, and the JSON parses.

## Proposed ledger changes

- Record the minimal-deficiency/dummy-DM theorem, wall-avoiding kernel-charge
  blindness, and the contravariant simple-functor `Ext^2` formula as
  `proved/agent`, with this independent audit.
- Record the `A4` masks `15/113`, zero charges, exact interval relation, and
  one-`Ext^2` **support** repair at fixed-example scope.
- Record the crossing masks `599/6246` as a refutation of universal simple-
  `Ext^2` mesh-cut positivity.  The relay `(8->11)rho_7` is an actual
  relation-ideal occurrence whose augmented support has a unique matching;
  do not call it a constructed actual differential matrix or a proved
  generic/full-rank repair.
- Record Hom support union bare actual-relation support as reachability.
  Retain O9 only as a constrained-coefficient rank problem for the actual
  Auslander differential, together with the still-separate unit-current and
  cross-rank-purity gates.
