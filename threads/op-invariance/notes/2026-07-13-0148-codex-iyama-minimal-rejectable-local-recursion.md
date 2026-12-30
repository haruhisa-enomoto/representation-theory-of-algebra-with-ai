Date: 2026-07-13 01:48 JST
Agent: codex
Type: handoff

# Iyama's minimal rejectable packets: local classification data, quotient-mesh recursion, and the faithful corank-four residue

## 0. Outcome and relation to the earlier Iyama notes

Source checked in full:

> Osamu Iyama, *A generalization of Rejection Lemma of
> Drozd--Kirichenko*, J. Math. Soc. Japan **50** (1998), no. 3,
> 697--718.

The canonical searchable copy is the pre-existing full 22-page OCR

```text
references/derived/ocr/iyama-generalization-rejection-lemma.ocr.pdf
references/derived/text/iyama-generalization-rejection-lemma.ocr.txt
references/derived/text/iyama-generalization-rejection-lemma.ocr.metadata.json
```

The Benson original was not modified.  Its SHA256 is

```text
98b854cef19e1279cb89930146aac46a762ae415f243dee3f2fb71e7f3bead80
```

and direct text extraction from it produced only 584 bytes, versus 45,494
bytes from the OCR derivative.  Thus OCR is essential, not cosmetic.  I
reused the canonical OCR because it is already cited by
`2026-07-12-2237-codex-rejection-toppling-green-criterion-and-a3-obstructions.md`,
`2026-07-12-2250-codex-iyama-tau-toppling-boundary-bridge.md`, and
`2026-07-12-2258-codex-iyama-toppling-correction.md`.  I did not install a
new dependency.  I independently regenerated all 22 pages in `/tmp` with the
repository's pinned `ocrmypdf 17.8.0` to verify reproducibility:

```bash
mkdir -p /tmp/iyama-rejection-ocr-methods
bash tools/uv-run ocrmypdf --force-ocr --deskew --rotate-pages \
  --output-type pdf \
  --sidecar /tmp/iyama-rejection-ocr-methods/iyama-generalization-rejection-lemma.sidecar.txt \
  "[local literature archive: i/iyama/a-generalization-of-rejection-lemma-of-Drozd-Kirichenko.pdf]" \
  /tmp/iyama-rejection-ocr-methods/iyama-generalization-rejection-lemma.ocr.pdf
bash tools/uv-run python tools/extract_pdf_text.py \
  --pdf /tmp/iyama-rejection-ocr-methods/iyama-generalization-rejection-lemma.ocr.pdf \
  --out /tmp/iyama-rejection-ocr-methods/iyama-generalization-rejection-lemma.ocr.txt \
  --metadata-out /tmp/iyama-rejection-ocr-methods/iyama-generalization-rejection-lemma.ocr.metadata.json
```

The earlier notes already give the asynchronous `phi^-` move, termination,
confluence for a finite two-sided rejectable set, the one-sided Green
criterion, and the warning that the old burn is not a quotient-closure oracle.
I do not repeat those arguments.  The genuinely additional content here is:

1. Iyama's announced catalogue of minimal rejectable sets with at most four
   vertices and his arbitrary rectangular `n x m` packets;
2. the exact sense in which rejectability is determined by the induced marked
   valued translation quiver;
3. the Section 5.5 reconstruction of the **surviving quotient-algebra AR
   quiver**, including its exceptional loop-creation case;
4. a corank-four consequence: all nonfaithful states reduce to corank at most
   three in quotients, so the remaining corank-four problem may be restricted
   to four-sets containing no nonempty two-sided rejectable subpacket.

Items 1--3 below are literature reports.  Item 4 and the proposed OP use are
deductions/adaptations, not claims made in the paper.

## 1. Exact meaning and hypotheses in the 1998 paper

Iyama fixes a complete discrete valuation ring `R`, its fraction field `K`,
and an `R`-order `Lambda` in a semisimple `K`-algebra.  For an overorder
`Gamma`, restriction identifies `ind Gamma` with a subset of `ind Lambda`.
A subset `S` of `ind Lambda` is **rejectable** when

```text
S = ind Lambda minus ind Gamma
```

for some overorder `Gamma`.  The inverse construction is

```text
Lambda(S) = intersection over L notin S of O_l(L),
```

where `O_l(L)` is the left multiplier ring.  `S` is **cofaithful** when
`Lambda(S)` is again an order, **trivial** when `Lambda(S)=Lambda`, and
**bounded** when rational lengths are bounded on `S`.  See the OCR lines
8--32.  Main results assume the ambient semisimple `K`-algebra and, where
stated, boundedness (lines 50--60).

This is a **two-sided** notion.  In the Artin-algebra translation, explicitly
authorized by Iyama at lines 144--170, an overorder is replaced by a factor
algebra `A/I`; hence

```text
S_I = ind A minus ind(A/I).
```

Equivalently, `add(ind A minus S_I)=mod(A/I)` is closed under both quotients
and submodules.  Thus an Iyama-rejectable deleted set is a point of the
intersection `Q cap S`, not an arbitrary one-sided Q-deletable or S-deletable
set.  This distinction limits the theorem but does not make it irrelevant:
rejectable sets are exactly the nonfaithful packets which can be compressed
before comparing the one-sided residues.

## 2. The local-data theorem and recursive rejection criterion

The central published observation is unusually strong:

> For a bounded candidate `S`, rejectability depends only on (i) `S` as a
> full **valued translation subquiver** of the ambient AR quiver and (ii) the
> preassigned subsets `S_p=S cap proj Lambda` and
> `S_i=S cap inj Lambda`.

This is stated at OCR lines 61--72.  The mechanism in the body explains why.
On the free group `Z(ind Lambda)`, Iyama restricts the mesh operator by
inclusion and coordinate projection to `Z S`; consequently every legality
test in an `S`-rejection sequence can be read from the full marked subquiver
alone (lines 199--263 and 689--721).  More explicitly:

1. Section 4.6 tests cofaithfulness by termination of the rejection dynamics,
   and it suffices to start from the sum of the marked projectives or the sum
   of the marked injectives (lines 893--907).
2. Theorem 5.3 tests triviality by rejecting the projective-wall vector through
   `S minus S_i` and checking the terminal signs at the marked injective wall;
   the dual test reverses the two walls (lines 955--1062).
3. If a bounded `S` is nontrivial, any inclusion-minimal nontrivial
   cofaithful subset `S'` is rejectable.  Reject `S'`, recover the new AR
   quiver by Section 5.5, and repeat on `S minus S'` (the recursive scheme is
   stated at lines 50--60).

Theorem 5.3.2 also proves that every bounded nontrivial set contains a
projective and an injective, and that a minimal nontrivial set has exactly one
of each (lines 1049--1062).  The paper remarks that the latter conclusion can
in fact be proved without boundedness.  This is the source of the two marked
walls in all the small diagrams.

Later `tau`-category language makes the locality even cleaner: the two-sided
rejectability test is the conjunction of the two untruncated essential-ladder
tests on the vertex-deleted factor.  See
`references/derived/text/iyama-tau-categories-II.txt`, lines 2174--2253, or
`references/items/arxiv/math0307392v1/source/TAU4new.tex`, lines 1245--1249
and 1296--1323.  Therefore a modern implementation should use the exact two
ladder tests, rather than try to recognize the printed diagrams by eye.

## 3. Minimal rejectable packets of size at most four

Section 1.3 starts with a minimal finite rejectable `S`, writes its unique
projective and injective vertices as `P` and `I`, and declares all unspecified
arrows to have valuation `(1,1)` (OCR lines 73--75).  The diagrams on printed
pages 698--699 give the following catalogue.

| size | printed labels | marked valued translation-quiver shape |
|---:|---|---|
| 1 | `(1)` | one vertex, `P=I` |
| 2 | `(2)` | `P -> I` |
| 3 | `(3-0),(3-0')` | a chain `P -> X -> I`; either edge may carry `(a,b)` with `(a,b)` one of `(1,1),(1,2),(2,1)` |
| 3 | `(3-1)` | `P -(a,b)-> X -(b,a)-> I`, with `P=tau I` and `(a,b)` one of `(1,2),(2,1),(1,3),(3,1)` |
| 4 | `(4-0),(4-0'),(4-0'')` | a chain `P -> X -> Y -> I`; any one of the three edges may carry `(a,b)` with `(a,b)` one of `(1,1),(1,2),(2,1)` |
| 4 | `(4-1),(4-1')` | a chain with adjacent reciprocal valuations `(a,b),(b,a)`, where `(a,b)` is `(1,2)` or `(2,1)`; in one orientation `X=tau I`, in the dual orientation `P=tau Y` |
| 4 | `(4-2)` | `P -> C -> I` together with `C <-> X`, with `P=tau I` and `X=tau X` |
| 4 | `(2 x 2)` | an oriented square with arrows east and north, `P` southwest, `I` northeast, and `P=tau I` |

For the diagrams themselves, the targeted page images are

```text
references/derived/pages/iyama-generalization-rejection-lemma.ocr_p2.png
references/derived/pages/iyama-generalization-rejection-lemma.ocr_p3.png
```

They were inspected because OCR cannot preserve these quiver diagrams; all
searchable prose and formulas remain in the OCR text.

There is an important source-status caveat.  Section 1.3 is headed
“Examples,” 1.3.1 says that a set with at most four points “**should** have”
one of these forms, and the paper says that occurrence of the displayed small
sets will be discussed elsewhere (OCR lines 73--123).  No proof of exhaustion
or realization of every displayed small case appears here.  Therefore this
list is a published announced classification, useful as a design guide, but
this audit does **not** promote it to `proved/literature`.

The following rectangular assertion is stated more categorically.  For every
`n,m >= 1`, Iyama displays an oriented `n x m` grid, with horizontal arrows to
the east, vertical arrows to the north, and each northeast-to-southwest
diagonal indicating `tau`; `P` is southwest and `I` northeast.  He states that
this grid is minimal rejectable and that, for each fixed `(n,m)`, there is an
infinite descending sequence of representation-finite orders whose successive
indecomposable differences have this shape (OCR lines 123--143).  The
`2 x 2` diagram above is the first genuinely non-chain member.

This arbitrary-size family is methodologically important for OP.  A
two-sided rejection theory based only on one-vertex D--K moves cannot work:
there are irreducible rejectable packets of unbounded size which have no
proper rejectable subpacket.  Simultaneous grid packets, not only single
vertex cancellations, are forced.

## 4. Section 5.5: exact reconstruction of the quotient-algebra AR mesh

Let `S` be finite rejectable and `Gamma=Lambda(S)`.  Theorem 5.4 first proves
that all maximal asynchronous `S`-rejection sequences from a lattice `V` have
the same terminal object, the minimum `Gamma`-overlattice `Gamma V`; dually
one obtains the maximum `Gamma`-sublattice (OCR lines 1063--1111).  Section
5.5 then uses those principal compressions to recover `AR(Gamma)` from
`AR(Lambda)` (lines 1112--1181).

For a surviving indecomposable `M in ind Gamma`, take the ambient source
middle `theta^-_Lambda M` and translate `tau^-_Lambda M`, apply the principal
`Gamma`-compression to both, and cancel their common indecomposable summands:

```text
(theta^-_Lambda M)^Gamma - (tau^-_Lambda M)^Gamma = U - V,
<U,V> = 0.
```

Proposition 5.5.1 identifies this difference with the difference between the
new `Gamma`-source middle and new `Gamma`-translate.  Proposition 5.5.2 then
has exactly three cases:

```text
V != 0:
    V is indecomposable and 0 -> M -> U -> V -> 0 is the new AR sequence;

V = 0 and M is Gamma-injective:
    0 -> M -> U -> 0 -> 0 is the source complex;

V = 0 and M is not Gamma-injective:
    0 -> M -> U direct-sum M -> M -> 0 is the new AR sequence.
```

In the Artin-algebra/right-module convention, the principal left-adjoint
compression is `X -> X tensor_A A/I = X/XI`.  Thus the same calculation
recovers `AR(A/I)` from `AR(A)`, as promised by Iyama's Artin transfer in
Section 1.5.

Two consequences matter here.

1. This is a genuine recursive AR-quiver enumerator for quotient-algebra
   strata: once a rejectable packet has been recognized locally, one need not
   recompute the quotient algebra's entire module category from a
   presentation.
2. It is **not** ordinary vertex deletion on the surviving vertices.  The
   common summands must first cancel after principal compression, and the
   third case creates a self-loop at `M` in the new AR quiver.  Thus any OP or
   corank-four recursion which peels a two-sided packet but keeps the induced
   surviving mesh is mathematically wrong.  Vertex deletion describes the
   complementary ideal factor `C/[mod(A/I)]`; Section 5.5 reconstructs the
   rejective subcategory `mod(A/I)` itself.  These are different categories.

## 5. Derived corank-four reduction (not a claim of the paper)

Here is the precise way this two-sided theory enters the current one-sided
problem.  For a representation-finite algebra `A`, write

```text
e_A(I) = |ind A| - |ind(A/I)|,
c_Q^A(r) = number of quotient-closed C with |ind A minus C|=r,
f_Q^A(r) = the same number with ann_A(C)=0,
```

and define `c_S,f_S` dually.  Partitioning by the annihilator gives the exact
identity

```text
c_Q^A(r)
  = sum over ideals I with e_A(I)<=r of
      f_Q^(A/I)(r-e_A(I)),                                      (5.1)
```

and the identical formula on the S side.  Indeed, if `ann_A(C)=I`, then `C`
is faithful over `A/I`, and its corank there is

```text
|ind(A/I)|-|C| = r-e_A(I).
```

Conversely a faithful subcategory of `mod(A/I)` has annihilator exactly `I`
when regarded as an `A`-subcategory.

It follows by induction on `r` that if Q/S equality is known through corank
`r-1` for every quotient of `A`, then all nonzero-annihilator summands in
(5.1) agree at corank `r`; the only possible discrepancy is

```text
f_Q^A(r)-f_S^A(r).                                             (5.2)
```

For `r=4`, conditional only on the already audited agent theorem that OP holds
through corank three for every representation-finite quotient in its stated
field scope, the full corank-four problem is therefore equivalent to its
**faithful corank-four** part.

Now write `D=ind A minus C`.  Faithfulness has the exact forbidden-packet
form

```text
ann_A(C)=0
iff D contains no nonempty Iyama-rejectable subset.             (5.3)
```

For if `S_I=ind A minus ind(A/I)` lies in `D`, then
`C subset mod(A/I)` and `I` annihilates `C`.  Conversely, if `I=ann_A(C)` is
nonzero, then `S_I subset D`.  Since `D` has four vertices, any nonfaithful
state contains an inclusion-minimal rejectable packet of size at most four.

Thus Iyama's small classification is not a classification of all one-sided
Q-deletable four-sets.  It plays a subtler and useful role: its patterns are
the **forbidden two-sided subpackets in the only corank-four residue that still
needs proof**.  Because the printed list is not proved in this source, the
rigorous filter should be the exact local two-ladder rejectability test of
Section 2, applied to every nonempty subset of `D`.

## 6. What Section 5.5 can and cannot do for OP

There is now a clean recursive split.

### Nonfaithful four-sets

Choose a nonempty minimal rejectable `S subset D`, pass to `A/I`, reconstruct
its AR mesh by Section 5.5, and count the residual deleted set `D minus S`,
whose corank is at most three.  Together with annihilator Möbius inversion,
this is an AR-only recursive enumerator for the nonfaithful corank-four
contribution.

### Faithful four-sets

There is no nonempty rejectable subpacket, hence Section 5.5 has no first
move.  These are exactly the states left by (5.2)--(5.3).  The recursion does
not prove their Q/S balance; that remains the decorated active-component
scattering problem from
`2026-07-13-0119-codex-active-component-scattering-gap.md` (with the A3
correction in `2026-07-13-0121-codex-active-scattering-a3-boundary-correction.md`).

The existing targeted computation
`results/op-invariance/minimal_ideal_peel_probe.md` supplies a second concrete
warning.  Quotient peeling has no universal integral profile factor even in
the lollipop, crossing, and bowtie controls; only annihilator
inclusion--exclusion is exact.  Thus Section 5.5 is a structural quotient-mesh
recursion, not a multiplicative OP recurrence.

## 7. Concrete next use in the campaign

The cheapest serious test of this literature input is now sharply defined.

1. On each of the 143 decorated corank-four pattern classes, apply the exact
   two-sided essential-ladder test to every nonempty subpacket.
2. Remove all classes containing a rejectable subpacket; their contribution
   is already reduced to quotient corank at most three by (5.1).
3. Recompute the scalar `D5tau`/active-scattering residue on the faithful
   classes only.  In particular test whether the chain, `2 x 2`, and
   `tau`-periodic collision configurations in Iyama's list account for the
   shared-middle obstructions currently forcing auxiliary packet cells.
4. Whenever a block is removed, update the surviving mesh by the three-case
   Section 5.5 rule, not by induced vertex deletion.

This is a real narrowing of corank four, but not yet its proof.  It also gives
a useful falsification criterion for a general OP recursion: a proposed
rejection induction must say what it does on the faithful no-rejectable-seed
stratum and must accommodate loop creation in quotient AR meshes.

## Proposed ledger changes

None without owner instruction.  If the owner asks to record this progress:

- add a literature pointer for Iyama's exact local marked-translation-quiver
  rejectability criterion and the Section 5.5 three-case reconstruction;
- add (5.1)--(5.3) as a `proved/agent` faithful-corank reduction, explicitly
  conditional in its current corank-four application on the audited
  corank-at-most-three theorem;
- do **not** label the printed at-most-four catalogue `proved/literature`
  without a source containing its promised proof/occurrence analysis.
