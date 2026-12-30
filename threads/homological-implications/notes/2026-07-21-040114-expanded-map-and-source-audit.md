# Expanded implication map and side correction

## Scope

This checkpoint corrects a left/right identification in the initial Happel
chain and adds source-checked branches found by the first complete local-corpus
pass.  It distinguishes a statement for one algebra from a universal
conjecture whose proof may replace the algebra by an endomorphism algebra.

The default convention in the repository is finitely generated left modules.
Some sources use right modules; those statements are retained with an explicit
side or translated by replacing the source algebra with its opposite.

## 1. Correction to Happel's chain

For a finite-dimensional algebra `A`, the standard left generalized Nakayama
condition is

```text
GNC_L(A): every indecomposable injective left A-module occurs in the
          minimal injective resolution of _A A.
```

Equivalently, every simple left module `S` has
`Ext_A^i(S,A) != 0` for some `i >= 0`.  Auslander--Reiten state this
equivalence in *On a Generalized Version of the Nakayama Conjecture*, page 69;
the local extraction is
`references/derived/text/auslander-reiten-generalized-nakayama-1975.txt`.

Happel's item (5), however, is

```text
Ext_A^i(D(A_A),S) != 0 for some i >= 0 for every simple left S.
```

Under duality this is `GNC_L(A^op)`, not `GNC_L(A)`.  Happel explicitly gives
the chain on pages 1--2 of *Homological Conjectures in Representation Theory
of Finite-Dimensional Algebras*:

```text
FDC_L(A) => VC_D(A) => NuC_D(A) => GNC_D(A) => NC(A),
```

where `GNC_D(A)` denotes the displayed `Ext(D(A_A),S)` condition.  The source
also warns that it has a dual hierarchy and that fixed-algebra validity of a
condition need not imply validity of its dual.  Thus the chain is valid, but
its fourth node must not be silently identified with `GNC_L(A)`.  Checkable
locators are pages 1--2 and
`references/derived/text/happel-homological-conjectures.txt`.

A separate, standard-left chain is displayed by Xi Tang and Zhaoyong Huang,
*Higher differential objects in additive categories*, arXiv:1912.10409v1,
TeX lines 963--987:

```text
FDC_L(A) => SNC_L(A) => GNC_L(A) => AGC(A) => NC(A).
```

Here `SNC_L(A)` uses `Ext_A^i(M,A)`, and `AGC(A)` says that the
injective-resolution Auslander condition `pd_A E^i(A) <= i` for all `i`
forces `A` to be Iwanaga--Gorenstein. The evidence grades in the displayed
chain are not uniform:

- lines 983--987 directly prove `GNC_L(A) => AGC(A)`;
- `SNC_L(A) => GNC_L(A)` is formal by restricting SNC to simple modules;
- `AGC(A) => NC(A)` is formal after applying AGC to an all-projective minimal
  injective resolution; and
- `FDC_L(A) => SNC_L(A)` is reported with a citation to Yamagata, Theorem
  3.4.3, whose load-bearing text has not yet been checked.

The last reported arrow was initially retained as an `unverified` candidate.
The later primary-source audit in Section 12 corrects it to the cross-side
pair `FDC_R(A)=>SNC_L(A)` and `FDC_L(A)=>SNC_R(A)`. This AGC must not be confused with
Christensen--Holm's eventual-Ext Auslander condition `(AC)`.

## 2. Complement and Co-Gorenstein branches

Francesca Mantese and Idun Reiten, *Wakamatsu Tilting Modules*, Journal of
Algebra 278 (2004), 532--552, prove for a fixed Artin algebra:

```text
FDC(A) => WTC(A) => CC_tilt(A).
```

Here `CC_tilt(A)` says that every almost-complete tilting module has only
finitely many non-isomorphic indecomposable complements. Proposition 4.4(i)
is the first arrow, while Theorem 4.5 and its following paragraph give
`WTC(A) => CC_tilt(A)`. The same paragraph reports
`CC_tilt(A) => GNC_L(A)`, but the proof is outsourced to Happel--Unger. The
full proceedings paper is not publicly available in the checked sources or in
the targeted Benson lookup. The source-gap audit in Section 30 uses Unger's
later exact restatement to correct this to the cross-side arrow
`CC_tilt,L(A)=>GNC_D(A)=GNC_L(A^op)`. The local extraction of Mantese--Reiten is
`references/derived/text/mantese-reiten-wakamatsu-tilting-2004.txt`, journal
pages 545--547.

Aslak Buan and Oyvind Solberg, *Relative cotilting theory and almost complete
cotilting modules*, CMS Conf. Proc. 24 (1998), 77--92, Theorem 3.4, gives the
fixed-algebra reformulation

```text
GNC_L(A) <=> CC_inj-cotilt(A),
```

where the right side says that every injective almost-complete cotilting
module has finitely many complements.  Check proceedings page 82/PDF page 6
and `references/derived/text/buan-solberg-relative-cotilting-1998.txt`, lines
320--340.

Sondre Kvamme and Rene Marczinzik, *Co-Gorenstein algebras*,
arXiv:1805.00274v2, formulate the syzygy condition on right modules.  Their
Conjecture 1 says that if every
subcategory `Omega^n(mod-A)` is extension closed, then `A` is right
Co-Gorenstein.  Propositions labelled `finite injective dimension` and
`lemma implies Nakayama lemma` prove

```text
GNC_L(A) => CoGC_R(A) => NC(A).
```

Indeed, their projective-resolution formulation of GNC for `D(_A A)` is the
dual of the standard left injective-resolution GNC.  Thus this branch
deliberately connects opposite module sides; it is not `GNC_R(A)`.

Exact TeX locators are lines 240--268 and 642--689 of
`source/Co-Gorenstein_algebras.tex` in catalog item `arxiv:1805.00274v2`.
The 2019 handout's resolution-bound `KMC` wording has not yet been proved
identical to this formulation and remains a terminology audit item.

## 3. Quasi-generators and Wakamatsu tilting

Tiago Cruz, *Higher Morita--Tachikawa correspondence*, Bulletin of the London
Mathematical Society 56 (2024), 2647--2660, defines `QGC(A)` to say that every
self-orthogonal `n`-quasi-generator has projective dimension at most `n`.
For a fixed algebra, the case `n=0` gives

```text
QGC(A) => ARC(A).
```

Propositions 4.4--4.5 and Corollary 4.6 prove only at universal level, because
both directions pass to an endomorphism algebra,

```text
WTC_all <=> QGC_all.
```

Check published pages 2657--2659 and
`references/derived/text/cruz-higher-morita-tachikawa-2024.txt`, lines
640--725.  The published paper controls this claim: arXiv:2304.01370v1 lacks
the reverse implication.

## 4. Tachikawa and Gorenstein-bimodule branches

For a finite-dimensional algebra, let

```text
TC1(A): Ext_A^i(D(A_A),A)=0 for all i>0 implies A is self-injective;
TC2(A): if A is self-injective, every self-orthogonal module is projective.
```

The fixed-algebra implications are formal:

```text
ARC(A) => TC1(A),
ARC(A) <=> TC2(A) when A is self-injective.
```

The first follows by applying ARC to `D(A_A)`; the second follows because
`Ext_A^{>0}(M,A)=0` is automatic for self-injective `A`. Christensen--Holm,
*Auslander's condition on the vanishing of cohomology*, Appendix A, gives
these definitions and the scope-sensitive diagram. It also reports the
universal equivalence

```text
NC_all <=> (TC1_all and TC2_all).
```

Footnote 8 explicitly corrects the stronger fixed-algebra assertion: it is
not known that `NC(A)` is equivalent to `TC1(A) and TC2(A)`. The appendix
cites Tachikawa's monograph and Yamagata's handbook chapter for the universal
equivalence; the later dependency audit in Section 12 checked those
load-bearing arguments and upgraded the universal edge to
`proved/literature`.

Tiago Cruz and Rene Marczinzik, *Higher torsion-free Auslander--Reiten
sequences and the dominant dimension of algebras*, arXiv:2404.02274v1, TeX
lines 225--246, introduce the fixed-`n` torsion-free Auslander--Reiten
condition. Lines 474--486 formulate its all-`n` conjectural version and give
the antecedents `TC1` and `NC`; this is the original source for the `TFAR`
node used here.

The same authors, *A new formula for the classical dominant
dimension using bimodules*, arXiv:2508.18398v1, define the Gorenstein bimodule
conjecture `GBC(A)` at TeX lines 1095--1103. Lines 1111--1155 prove the exact
fixed-algebra equivalences

```text
GBC(A) <=> (NC(A) or TC1(A))
       <=> the n-torsion-free Auslander--Reiten-sequence conjecture for A.
```

Consequently `NC(A) => GBC(A)` and `TC1(A) => GBC(A)`, but `GBC(A)` does not
imply either disjunct separately. Here the second equivalent-strength
conjecture says that an algebra having `n`-torsion-free Auslander--Reiten
sequences for every `n>=1` must be self-injective. Lines 1173--1180 also give
the direct fixed-algebra implication `FDC(A) => GBC(A)`.

## 5. Injective generation and finitistic dimensions

Using left-module notation, let `IG(A)` mean that injective modules generate
the unbounded derived category `D(A-Mod)` as a localizing subcategory, and
let `PC(A)` mean that projectives cogenerate it as a colocalizing subcategory.
Jeremy Rickard, *Unbounded derived categories and the finitistic dimension
conjecture*, arXiv:1804.09801v1, uses right modules.  Translating his
Theorem 4.3 and the two propositions in section 5 gives, for a fixed
finite-dimensional algebra over any field,

```text
IG(A) => PC(A^op) => BigFDC(A) => FDC(A).
```

Exact TeX locators are lines 275--292, 456--500, and 627--669 of
`source/injgen.tex`.  The opposite on the `PC` node is essential.  Theorem
4.4(a), lines 561--591, also identifies IG with vanishing of the full derived
right perpendicular of the injective cogenerator, so `IG(A)` implies the
bounded `VC_D(A)` and `NuC_D(A)` conditions.

## 6. Singular-presilting, Gorenstein-projective, and Fg conditions

For a finite-dimensional algebra `A`, let `SPC(A)` say that its singularity
category contains no nonzero presilting object, and let `GPC(A)` say that a
self-orthogonal finitely generated Gorenstein-projective module is projective.
Yiping Chen, Wei Hu, Yongyun Qin, and Ren Wang, *Singular equivalences and
Auslander--Reiten conjecture*, arXiv:2011.02729v1, TeX lines 237--253 and
699--713, give the fixed-algebra chain

```text
SPC(A) => ARC(A) => GPC(A).
```

If `A` is Iwanaga--Gorenstein, the first arrow is an equivalence.  Pu Zhang,
arXiv:1211.5624v3, TeX lines 75--99 and Theorem 2.4 at lines 219--226,
independently records `ARC(A) => GPC(A)` and proves
`GPC(A) <=> GPC(A^op)`.

Karin Erdmann, Miles Holloway, Nicole Snashall, Oyvind Solberg, and Rachel
Taillefer, *Support varieties for selfinjective algebras*,
arXiv:math/0311311v1, work with an indecomposable finite-dimensional algebra
over an algebraically closed field.  Their conditions `Fg1+Fg2` are stated at
TeX lines 236--245 and 347--376.  Theorem 1.5(a), lines 385--401, and the
corollary at lines 330--337 give

```text
(Fg1+Fg2)(A) => A is Iwanaga-Gorenstein and ARC(A),
```

hence also `SPC(A)` in this exact scope.  No arbitrary-field broadening is
recorded here.

## 7. Finitistic extension degree, FAC, and refuted GARC

Kosmas Diveris, *Finitistic extension degree*, arXiv:1111.7281v2, defines
`fed(A)` at TeX lines 90--96.  Write `finite-FED(A)` for `fed(A)<infinity`.
For a left Noetherian ring, lines 115--121 and 140--168 give

```text
UAC(A) => finite-FED(A) => FDC(A),
finite-FED(A) => GARC(A) => ARC(A).
```

For Artin algebras `fed(A)=fed(A^op)` (line 187).  Applying Proposition 2.14
on both sides therefore gives `finite-FED(A) => GSC(A)`.  Proposition 2.14
alone does **not** prove `GARC(A) => GSC(A)`: it proves only the direction
`id(_A A)<infinity => id(A_A)<infinity` under the source's left GARC, and the
paper says left-right symmetry of GARC is unknown.

The Schulz algebra in Example 3.7/Remark 3.8, TeX lines 241--246, is a
self-injective Artin algebra with `fed(A)=infinity`; it fails modern numerical
GARC but satisfies ARC.  Thus `GARC_all` is refuted, and the fixed converse
`ARC(A) => GARC(A)` is false.

Jiaqun Wei, *Auslander Bounds and Homological Conjectures*,
arXiv:0802.1085v3, defines the left and right finitistic Auslander bounds at
TeX lines 1087--1124.  With the sides explicit,

```text
lFAC(A) => FDC_L(A),
rFAC(A) => FDC_L(A^op).
```

The named universal conjectures satisfy `lFAC_all <=> rFAC_all` and either
implies `FDC_all`; see lines 1098--1130.  FAC is not ARC, nor the refuted
eventual-Ext Auslander condition.

## 8. Self-orthogonal-module branch from Enomoto

Haruhisa Enomoto, *Maximal self-orthogonal modules and a new generalization
of tilting modules*, arXiv:2301.13498v2, uses finitely generated **right**
modules (TeX lines 343--348).  Section 5 defines:

- `BC(A)`: every self-orthogonal module `U` has `|U| <= |A|`;
- `PIC(A)`: every Wakamatsu tilting module `T` has `|T|=|A|`;
- `MSOC(A)`: every Wakamatsu tilting module is maximal self-orthogonal;
- `wMSOC(A)`: every projectively Wakamatsu tilting module is maximal
  self-orthogonal.

See TeX lines 993--1019.  Proposition 5.8, TeX lines 1062--1102, contains two
different logical scopes.

For one fixed algebra in the paper's right-module convention:

```text
BC(A)       => ARC_R(A),
PIC(A)      => ARC_R(A) and GNC_R(A),
MSOC(A)     => wMSOC(A), ARC_R(A), and GNC_R(A),
wMSOC(A)    => ARC_R(A).
```

At universal level:

```text
BC_all => PIC_all and MSOC_all,
wMSOC_all <=> ARC_all.
```

The first universal proof uses `Gamma=End_A(T)` and applies BC to the left
`Gamma`-module `T`; the reverse `ARC_all => wMSOC_all` likewise applies ARC
to `Gamma`.  Therefore neither `BC(A) => PIC(A)` nor
`ARC(A) => wMSOC(A)` is a fixed-algebra arrow.  The displayed diagram on PDF
page 15 suppresses this distinction, so the proof is load-bearing for scope.
Proposition 5.5, TeX lines 1021--1032, gives a further universal
equivalent-strength reformulation of `PIC_all` by equality of the ranks of an
Ext-progenerator and Ext-injective cogenerator in suitable exact categories.

The same paper introduces two adjacent restricted conjectures at TeX lines
912--925:

- over Iwanaga--Gorenstein Artin algebras, every self-orthogonal module has
  finite projective dimension; its self-injective restriction is TC2, and its
  Gorenstein-projective restriction is GPC;
- `IGWTC`: every Wakamatsu tilting module over an Iwanaga--Gorenstein Artin
  algebra is tilting.

Lemma `wtc-gsc` and Proposition `wtc-tilt-up`, TeX lines 935--980, give the
universal-only implication

```text
WTC_all => exact-category tilt-up conjecture_all.
```

The first statement and the equivalent-strength exact-category
Gorenstein-symmetry formulation may pass through an endomorphism algebra. In
the reverse direction of Lemma `wtc-gsc`, TeX line 945 has
`Gamma=End_E(T)`, although `T` is not an object defined there. Enomoto's 2017
realization theorem and the immediately following formula `Gamma_Gamma=FP`
show that `End_E(P)` is intended. This is recorded as a source typo, not used
as a new mathematical premise.

The following corollary, TeX lines 982--989, contains a stronger scope fact
than the compact universal diagram suggests. For one fixed
Iwanaga--Gorenstein Artin algebra `A`, the tilt-up conjecture for `A` implies
`IGWTC_R(A)`: given a Wakamatsu tilting `T`, take `U=D(A)`. Then
`T in X_U`, `U in Y_T`, and `U` is tilting. Thus

```text
tilt-up_R(A) => IGWTC_R(A)             [fixed Iwanaga--Gorenstein A],
```

and the universal chain `WTC_all => tilt-up_all => IGWTC_all` follows, with
only the first arrow intrinsically algebra-changing.

There is one further unnamed rank conjecture at TeX lines 1106--1110. Using
the repository label `RankWT_R(A)`, it says that a self-orthogonal right
module `T` with `|T|=|A|` is Wakamatsu tilting. Theorem 3.22, TeX lines
726--746, proves this whenever `#ind(T^perp)` is finite, hence for every
representation-finite algebra. In that finite stratum it identifies
projectively Wakamatsu tilting, Wakamatsu tilting, rank-maximal
self-orthogonal, and maximal self-orthogonal modules.

For the other unnamed conjecture, write `IGSO_R(A)` for the assertion that
every self-orthogonal right module over an Iwanaga--Gorenstein `A` has finite
projective dimension. TeX lines 912--921 show formally that

```text
IGSO_R(A) => GPC_R(A)                 [A Iwanaga--Gorenstein],
IGSO_R(A) <=> TC2_R(A)                [A self-injective].
```

Corollary 4.6, TeX lines 891--906, proves `IGSO_R(A)` and `IGWTC_R(A)` for
representation-finite Iwanaga--Gorenstein Artin algebras. Proposition 5.7,
Theorem 3.22, and Proposition 5.8 together also show that every
representation-finite Artin algebra satisfies `BC_R`, `PIC_R`, `MSOC_R`,
`wMSOC_R`, `RankWT_R`, `ARC_R`, and `GNC_R`.

Rene Marczinzik, *On self-orthogonal modules in Iwanaga--Gorenstein rings*,
*Annals of Representation Theory* 1 (2024), 67--70, works with finitely
generated right modules over two-sided Noetherian semiperfect rings. The
version of record, canonically extracted at
`references/derived/text/marczinzik-self-orthogonal-ig-2024.txt`, lines
102--179, proves `IGSO_R(A)` whenever every indecomposable nonprojective
maximal Cohen--Macaulay right module is periodic. This includes CM-finite
Iwanaga--Gorenstein rings, monomial Iwanaga--Gorenstein finite-dimensional
quiver algebras (hence gentle algebras), and hypersurface rings. The proof on
published page 69 was visually checked because arXiv:2303.10433v1 incorrectly
says merely that `X` is nonzero and concludes `Omega^n(M)=0`; the corrected
version says nonzero in the stable category and concludes that
`Omega^n(M)` is projective. The arXiv v1 proof is therefore not used as
load-bearing evidence.

Combining the definition of `IGSO_R(A)` with Mantese--Reiten's fixed-algebra
result at `references/derived/text/mantese-reiten-wakamatsu-tilting-2004.txt`,
lines 807--819, gives a further fixed implication for Iwanaga--Gorenstein
Artin algebras:

```text
IGSO_R(A) => IGWTC_R(A).
```

Indeed, a Wakamatsu tilting module is self-orthogonal, so IGSO makes its
projective dimension finite; Mantese--Reiten then make it tilting because the
regular module has finite injective dimension. This synthesis is an agent
proof from the two exact literature statements, not an explicitly labelled
implication in either source.

## 9. Negative and terminology results from the first corpus pass

- No general conjecture-to-conjecture arrow was found connecting the Cartan
  determinant, Han, or Keller singular-Hochschild conjectures to FDC, ARC,
  GNC, GSC, or one another.  The audited local sources give preservation,
  reduction, or common known classes only.
- Happel's Hochschild-cohomology conjecture is refuted; Han's conjecture is a
  homology replacement, not a logical consequence.
- The strong no-loop conjecture is a theorem in its stated scope.  The
  stronger Extension conjecture implies it formally.  For a self-injective
  Artin algebra, `GARC(A) => Extension(A)` is recorded in
  arXiv:1309.1088v1, TeX lines 137--168.
- arXiv:1309.0304v4 is withdrawn because of a crucial false claim that a dga
  is cohomologically finite-dimensional.  It is not evidence for any edge.

## 10. Historical source audit for the self-orthogonal branch

The historical dependencies named by Enomoto were checked separately because
several compact diagrams suppress an endomorphism algebra or use older names.

- Dieter Happel, *Selforthogonal modules* (1995), works with finitely generated
  left modules over an Artin algebra. The accessible official preview defines
  the inequality now called BC as `delta(X) <= n` for every self-orthogonal
  `X`, describes it as a version of the classical Nakayama conjecture, and says
  it was open even for local algebras and even under finite projective
  dimension. The preview does not expose the later name “Boundedness
  conjecture”; the unavailable remainder is not used for any implication.
- Happel--Unger, *Complements and the Generalized Nakayama Conjecture*, CMS
  Conf. Proc. 24 (1998), 293--310, remains inaccessible after public and
  targeted Benson searches. Unger's later exact author-level restatement,
  audited in Section 30, resolves the convention and proves the cross-side
  implication `CC_tilt,L(A)=>GNC_D(A)=GNC_L(A^op)`; it does not support the
  reported same-side arrow. Buan--Solberg independently supplies the
  different primary equivalence `GNC_L(A) <=> CC_inj-cotilt(A)`.
- Enomoto, *Classifying exact categories via Wakamatsu tilting*,
  arXiv:1610.07589v3, supplies the realization machinery behind the
  algebra-changing universal implications. In particular its Morita embedding
  uses the projective generator `P`, confirming the `End_E(P)` correction
  noted above.
- Wakamatsu, *Tilting modules and Auslander--Gorenstein algebras* (2004), uses
  a bimodule `_S T_R` with `S=End_R(T)`. Corollary 3.2 and Theorem 4.2 in the
  reusable derivative give dualities across `R` and `S`; thus the deduction
  `BC_all => PIC_all` is genuinely universal and cannot be relabelled as a
  fixed-algebra arrow.
- Luo--Huang, arXiv:0712.1328v1, call the projective-module formulation of ARC
  “GNC” at TeX lines 92--97 and 369--372. Their statement that GPC is a special
  case therefore means the fixed implication `ARC(A) => GPC(A)`, already
  recorded under the modern name; it is not `GNC_L(A) => GPC(A)`.
- Rickard--Schofield, *Cocovers and tilting modules* (1989), ask whether a
  self-orthogonal finite-projective-dimension module of full Grothendieck rank
  is tilting. Their counterexample refutes the more general completion
  question, not the full-rank criterion itself. It therefore supports the
  historical motivation for `RankWT` but supplies no counterexample to that
  node.

## 11. First forward-citation audit

The first forward pass found one substantive new positive stratum, already
recorded above through Marczinzik's published periodic-MCM theorem. The other
screened forward results classify as confirmations, preservation results, or
attack criteria rather than new conjecture-to-conjecture arrows:

- Divaani-Aazar--Fallah--Tousi, *On the Wakamatsu tilting conjecture*,
  arXiv:2407.06353v3 and the 2025 version of record, reconfirm
  `GARC_all => WTC_all` at TeX lines 451--475, prove WTC for a tensorly
  faithful subclass, and list additional known rings. They add no bridge to
  BC, PIC, MSOC, wMSOC, or IGWTC.
- Sun--Liu (2025) prove that WTC is invariant under stable equivalences of
  adjoint type. This is a preservation theorem between algebras, not an
  implication between conjectures.
- Cruz's published 2024 paper adds the reverse universal implication
  `QGC_all => WTC_all` missing from arXiv:2304.01370v1; this is already claim
  10.
- Liu--Feng--Gao, arXiv:2604.10118v1, develop projectively Wakamatsu tilting
  modules under one-point extensions. The results are structural/transfer
  statements and the v1 proof text has evident wording defects; no graph edge
  is extracted.
- Huang, arXiv:2603.04856v2 and the 2026 version of record, characterizes
  finiteness and equality of the two projective dimensions of a Wakamatsu
  tilting bimodule by generalized-Gorenstein/Foxby dimensions. Unequal
  relative dimensions could test WTC, but the result neither proves nor
  refutes a named node.
- Chen--Hu's resolving-duality work, Divaani-Aazar--Fallah--Tousi
  arXiv:2512.11600v2, Zhao--Sun arXiv:2605.20720v1, and the recent exact-category
  overviews screened in this pass give no additional conjecture implication.

Focused searches for later work on BC, PIC, MSOC, wMSOC, `RankWT`, `IGWTC`,
and the exact-category Gorenstein-symmetry formulation yielded no further
global resolution, counterexample, or implication. These are first-pass zero
yields only; they do not yet satisfy the campaign's two independent-pass
criterion.

## 12. Historical dependency corrections

The remaining Yamagata, Tachikawa, and handout-KMC dependencies were audited
after the first corpus pass.

Kunio Yamagata, *Frobenius algebras*, *Handbook of Algebra* 1 (1996),
841--887, Theorem 3.4.3, is available in an official ScienceDirect
transcript. Its proof of the FDC-to-SNC step starts with a left module, applies
`Hom_A(-,A)`, and then invokes the finitistic bound on a **right** module.
Consequently the exact fixed statements are

```text
FDC_R(A) => SNC_L(A),       FDC_L(A) => SNC_R(A),
```

not the same-side arrow printed by Tang--Huang. The universal consequence
`FDC_all=>SNC_all` is valid. Cummings, arXiv:2211.04394v1, `intro.tex` lines
7--13 and `fin_dim.tex` lines 16--35, confirms that fixed left-right symmetry
of finiteness remains open, so the side cannot be erased.

Kvamme--Marczinzik, arXiv:1805.00274v2, TeX lines 233--262, 542--577, and
603--620, identify the handout's resolution-bound condition with their
extension-closed-syzygy condition after passage to the opposite algebra:

```text
KMC_handout,L(A) = CoGC_R(A^op).
```

Thus their fixed chain translates to

```text
GNC_L(A^op) => KMC_handout,L(A) => NC(A).
```

The handout's same-side first arrow is not certified by that primary source.

Finally, Tachikawa's *Quasi-Frobenius Rings and Generalizations*, section 8,
printed pages 114--116, and Yamagata's Theorem 3.4.3 certify

```text
NC_all <=> (TC1_all and TC2_all).
```

The endomorphism-ring constructions make this universal. The relevant Benson
scan was prepared through the repository pipeline as
`references/derived/text/tachikawa-qf-rings-ch8-p115-119.ocr.txt`; its
load-bearing pages were visually checked when the dependency was audited.
Christensen--Holm, arXiv:0801.0401v2, TeX lines 1658--1710, explicitly record
Yamagata's clarification that the fixed-algebra equivalence is not known.

Happel--Unger, *Complements and the Generalized Nakayama Conjecture* (1998),
remains inaccessible after the documented public and Benson searches.
Section 30 records Unger's later exact restatement: the valid fixed arrow is
cross-side, `CC_tilt,L(A)=>GNC_D(A)=GNC_L(A^op)`, and the same-side report is
discarded.

## 13. Auslander's condition, GARC, SAC, and EWTC

Christensen--Holm, arXiv:0801.0401v2, TeX lines 400--409 define the fixed
eventual-Ext condition `AC_L(A)`. Their Theorem at lines 795--803 proves, for
a left-noetherian AC ring and a module with eventually vanishing
`Ext_A^i(M,M+A)`,

```text
pd_A M = sup{i | Ext_A^i(M,A)!=0} < infinity.
```

If the vanishing begins above `n`, the right side is at most `n`. Hence the
strong fixed implication is

```text
AC_L(A) => GARC_L(A) => ARC_L(A).
```

This does not pass through FDC. The same source says at lines 390--398 and
434--443 that fixed `AC(A)=>FDC(A)` is unknown. The historical universal
implication `AC_all=>FDC_all` instead applies AC to the enveloping algebra
`A^e`. Lines 869--885 show UAC is side-symmetric for Artin algebras, whereas
AC symmetry is unknown; lines 1147--1184 give `AC<=>UAC` under finite
one-sided self-injective dimension.

Wei, arXiv:0802.1085v3, TeX lines 1302--1334, defines `EWTC(A)` by omitting
only finite projective dimension from the tilting axioms and proves

```text
WTC_all <=> EWTC_all
```

universally, using `End_A(T)^op`. Lines 1341--1343 give the fixed
`EWTC(A)=>ARC(A)`, and lines 1365--1377 give `AC(A)=>EWTC(A)`. There is also a
definition-level fixed agent proof

```text
GARC_L(A) => EWTC_L(A):
```

the finite `add(T)`-coresolution and self-orthogonality give eventual
`Ext_A(T,T+A)` vanishing, after which qualitative GARC supplies finite
projective dimension. This does not imply fixed `GARC(A)=>WTC(A)`.

Wei's qualitative GARC agrees with Diveris's numerical cutoff formulation for
left-noetherian rings: finite projective dimension is the largest degree in
which `Ext_A(M,A)` is nonzero. This scope extension is recorded as an agent
proof. Celikbas--Takahashi, arXiv:1112.6201v1, TeX lines 616--669, prove
`SAC<=>GARC` for commutative Noetherian local rings. Their dimension-shifting
argument uses no commutativity or locality, giving the same equivalence for
left-noetherian rings as a separate agent proof.

The universal AC conjecture is refuted. Jorgensen--Sega,
arXiv:math/0306001v2, give a commutative finite-dimensional self-injective
counterexample; Diveris, arXiv:1111.7281v2, TeX lines 90--96, records that it
has `fed=0`. Thus finite-FED, GARC, ARC, FDC, and GSC do not imply AC or UAC.
Schulz's self-injective example at Diveris lines 241--246 conversely satisfies
ARC, FDC, and GSC while failing GARC and finite-FED.

## 14. Compact Wakamatsu-silting refinement

Jiaqun Wei, *Wakamatsu-silting complexes*, arXiv:1307.0203v1, TeX lines
1074--1088, formulates the conjecture that every compact Wakamatsu-silting
complex over an Artin algebra is silting. Lines 1098--1122 prove the fixed
chain

```text
FDC(A) => compact-Wakamatsu-silting(A) => WTC(A).
```

The second arrow is the stalk-complex specialization: lines 1052--1068
identify Wakamatsu tilting modules with Wakamatsu-silting stalks. The source
does not assign an abbreviation; the claim catalog uses `CWSC` only as a
repository label.

## 15. Weak Gorenstein symmetry and projective cogeneration

Marczinzik, arXiv:1608.04212v1, works with finitely generated right modules
and uses the earlier name “nearly Gorenstein.” TeX lines 397--405 define the
one-sided properties; lines 477--486 prove that the right-module
semi-Gorenstein-projective condition implies both `SNC_R(A)` and `GSC(A)`.
Lines 918--922 then ask whether that one-sided condition forces its opposite,
the predecessor of the weak-Gorenstein symmetry question. These one-sided
results are useful known-class evidence, not a replacement for the symmetry
conjecture itself.

Ringel--Zhang, arXiv:1808.01809v2, TeX lines 2014--2025, formulate the
left--right weakly-Gorenstein question and explicitly state that a positive
answer implies the Gorenstein symmetry conjecture. Their argument at lines
2027--2044 is fixed-algebra: finite self-injective dimension on one side makes
the algebra weakly Gorenstein on the corresponding side, and weak-Gorenstein
symmetry transfers this to the other side. Thus

```text
WGSC(A) => GSC(A).
```

Zhaoyong Huang, arXiv:2408.05468v1, TeX lines 252--280 and 707--710,
reformulates the same weak-Gorenstein symmetry conjecture. Corollary 4.8,
lines 834--847, gives a later independent proof of the displayed implication.

The paper's use of `ARC` for an injective-resolution Auslander condition is a
nomenclature collision and is not the repository's Auslander--Reiten node.

Liran Shaul, arXiv:2303.08756v2, TeX lines 182--215, 318--349, and
1301--1339, proves that for a finite-dimensional algebra, under
`id_A(_A A)<infinity`,

```text
id_{A^op}(A_A)<infinity <=> PC_L(A).
```

Finite-dimensional algebras automatically have the dualizing complex and
bi-injective resolution required in the general theorem. Applying it to the
opposite algebra gives the side-reversed statement. It is not an
unconditional reverse `GSC=>PC`.

## 16. Relative finitistic dimensions

The 2019 handout distinguishes pointwise relative finiteness `Rfindim(A)`
from uniform boundedness over all admissible exact structures `Gfindim(A)`.
Formally,

```text
Gfindim(A) => Rfindim(A) => FDC(A).
```

Auslander--Solberg, *Relative homology and representation theory II*, section
6, define the uniform supremum and prove

```text
FDC_all <=> Gfindim_all,
```

by passing to an endomorphism algebra. Consequently
`FDC_all<=>Rfindim_all` as well, but there is no fixed converse. The prepared
reusable source is
`references/derived/text/auslander-solberg-relative-homology-ii-section6.txt`.
Exact-label searches found no independent primary formulation of the
handout's other relative nodes and no evidence for a relative analogue of its
ordinary implication diagram.

## 17. Extension and no-loop conjectures

Igusa--Liu--Paquette, arXiv:1103.5361v1, TeX lines 99--105 and 634--647,
give the fixed formal chain

```text
Extension(A) => Strong-No-Loop(A) => No-Loop(A).
```

Lines 638--647 identify Extension's original name as the Extreme No Loop
Conjecture. “Very Strong No Loop” is a later alias for the same statement,
not another graph node.

Their theorem at lines 509--530 proves Strong No Loop for finite-dimensional
elementary algebras, hence over an algebraically closed field. Diveris--Purin,
arXiv:1309.1088v1, TeX lines 137--168, prove the fixed self-injective arrow

```text
GARC(A) => Extension(A).
```

Extension remains open in general. arXiv:1309.0304v4 is excluded because its
withdrawal notice identifies the crucial cohomological-finiteness claim for a
dga as wrong. Bouhada--Huang--Lin--Liu, arXiv:2411.15449v1, gives only a
Koszul special case.

The converse `Extension=>GARC` is false. Every local self-injective algebra
satisfies Extension by its minimal resolution of the unique simple, while
Schulz's local self-injective algebra fails GARC. This counterexample synthesis
is `proved/agent`; no arrow between Extension and ARC/TC2 is known in either
direction.

## 18. Igusa--Todorov dimension conjectures

Hanson--Igusa, arXiv:1911.00614v1, TeX lines 160--186, record

```text
findim(A) <= phi-dim(A) <= psi-dim(A) <= gldim(A).
```

The Igusa--Todorov survey arXiv:2310.09283v1, TeX lines 296--313, also records
`psi-dim(A)<=2 phi-dim(A)`. Thus finite `psi`-dimension is equivalent to
finite `phi`-dimension, and either implies FDC. Hanson--Igusa's theorem at
lines 638--640 and 743--754 constructs a
finite-dimensional algebra with infinite `phi`-dimension, refuting both the
universal `phi`- and `psi`-dimension conjectures. Lines 881--887 explicitly
warn that this does not refute FDC. Barrios--Mata, arXiv:2211.06473v1, TeX
lines 124--134 and the example beginning at line 772, separately refute the
left-right `phi`-dimension symmetry conjecture. Gustavo Mata's 2015 thesis,
*Funciones de Igusa--Todorov*, Chapter 4, Example 4.2.5, printed pages 77--78
and reusable derivative
`references/derived/text/mata-funciones-igusa-todorov-2015.txt`, lines
3734--3751, gives a radical-square-zero family with
`psi-dim(A)=2n-3` and `psi-dim(A^op)<n`, refuting the analogous
`psi`-dimension symmetry conjecture. The exact later value `n-1` is reported
in arXiv:2310.09283v1 but is not needed for the refutation.

## 19. Adjacent conditions classified but not admitted as named graph nodes

Happel's *Reduction techniques for homological conjectures* contains an
unnamed condition `(3'')`: every thick `C` in `D^b(A)` with finitely generated
`K_0(C)` has rank at most the number of simples. The coherent reading uses
`K_0(C)`; the printed `K_0(A)` is inconsistent with both proof and example.
His rank induction changes the algebra, so the safe relation is only

```text
K0-thick-rank_all => GNC_all.
```

The reusable derivative is
`references/derived/text/happel-reduction-techniques-tail.txt`, lines
467--554. Searches found no stable later name, fixed-algebra refinement,
counterexample, or resolution, so this remains an auxiliary unnamed node.

Chen's monograph arXiv:1712.04587v1, TeX lines 3781--3826, poses three
virtually-Gorenstein/CM-type problems. Beligiannis, arXiv:1305.2311v1, TeX
lines 1607--1614 and 1640--1728, yields the universal relation

```text
Problem A_all <=> Problem B_all => Problem C_all,
```

where B asks whether CM-finite Artin algebras are virtually Gorenstein and C
asks whether CM-free implies every arbitrary Gorenstein-projective is
projective. These lettered problems have no stable names and do not connect to
another admitted named conjecture, so they are classified as adjacent but not
added to the main graph. Current-status searches found no general resolution
or counterexample.

Beligiannis--Reiten's book also contains a `K_0` Wakamatsu-tilting problem and
a full-rank Wakamatsu-tilting condition. Its phrase “lies between” supplies no
local proof or direction, so no implication is promoted from that wording.

## 20. Saturation state after productive passes A--C

The catalog now contains 66 identity/hash-audited items. Passes A, B, and C
all produced new candidate relations or scope corrections: among others the
IG `SPC/ARC/GPC` equivalence, conditional `FED<=>GARC`, compact
Wakamatsu-silting, WGSC, EWTC, relative finitistic, extension/no-loop, and
Igusa--Todorov branches. They therefore do not count as the two consecutive
zero-yield passes required by the campaign contract. Fresh finitistic-variant
and independent survey-census passes remain in progress.

## 21. Correction: one-sided WTC has cross-side consequences

Beligiannis--Reiten's `(WT)` statement was initially read as the repository's
one-sided `WTC_L(A)`.  The source instead writes the tilting and cotilting
halves together.  This matters at fixed-algebra level.

Write `DWTC_L(A)` for the second/cotilting half: a Wakamatsu tilting left
module of finite injective dimension is cotilting. Artin duality gives
`DWTC_L(A)<=>WTC_R(A)`, not `WTC_L(A)`. Xi, arXiv:0803.3364v3, TeX lines
210--230, independently separates the two halves and reports GNC and GSC as
special cases of the second one; at fixed-algebra level the module sides must
still be expanded as below.

The book works with right modules.  Its prepared reusable text at
`references/derived/text/beligiannis-reiten-torsion-theories.txt`, lines
4843--4877, defines both halves.  Lines 4892--4906 prove GNC using the
**cotilting** half for right modules and prove one direction of Gorenstein
symmetry using the **tilting** half.  Dualizing and then displaying both sides
gives the exact fixed consequences

```text
WTC_L(A) => GNC_R(A),
WTC_R(A) => GNC_L(A),
WTC_L(A) => [id(A_A)<infinity => id(_A A)<infinity],
WTC_R(A) => [id(_A A)<infinity => id(A_A)<infinity].
```

Thus both WTC sides together imply `GSC(A)`.  Universal `WTC_all` still
implies `GNC_all` and `GSC_all`, because universal validity includes the
opposite algebra.  But neither fixed `WTC_L(A)=>GNC_L(A)` nor fixed
`WTC_L(A)=>GSC(A)` follows from this source.  Section 30 confirms that the
tilting-complement route also lands at opposite-side GNC.

An apparent fixed equivalence between WTC and DWTC in
arXiv:2407.06353v1 was deleted from v2 and the controlling v3. It is not used
as evidence.

The existing prepared page image was checked here because the printed module
subscripts, not a theorem number, were load-bearing.  Claim 3, project
foundations, and the live graph are corrected accordingly.

## 22. Historical first/second and big finitistic dimensions

The terminology in modern representation-theory papers suppresses an older
distinction. For left modules, the two conjectures advertised by Bass were

```text
First FDC:   BigFindim_L(A) = findim_L(A),
Second FDC:  findim_L(A) < infinity.
```

The second is the repository's ordinary `FDC_L(A)`, while `BigFDC_L(A)` only
asserts `BigFindim_L(A)<infinity`. Consequently the fixed logical relations
are exactly

```text
(First-FDC_L(A) and FDC_L(A)) => BigFDC_L(A) => FDC_L(A).
```

The first arrow needs both hypotheses: equality with an infinite little
dimension would not establish finiteness. The converse implications fail.
Huisgen--Zimmermann's finite-dimensional monomial examples have finite but
unequal big and little finitistic dimensions, and Smalo's examples make the
finite gap arbitrarily large.

The exact definitions and status are recorded in Cortes-Izurdiaga--Estrada--
Guil Asensio, arXiv:2006.02182v1, TeX lines 224--260. Lines 243--247 give the
two historical conjectures and lines 255--260 distinguish the refuted first
from the open second conjecture for Artin algebras. Lines 264--282 also report
that contravariant finiteness of the finite-projective-dimension subcategory
implies both; this is a sufficient condition, historically called an
“Auslander--Reiten condition” there, and is not the repository's `ARC` node.
Guo--Igusa, arXiv:2311.00661v2, TeX lines 101--115, independently records the
same definitions and current distinction.

The primary counterexample is B. Huisgen--Zimmermann, *Homological domino
effects and the first Finitistic Dimension Conjecture*, Invent. Math. 108
(1992), 369--384. The published PDF is filed as
`paper:huisgen-zimmermann-first-finitistic-dimension-1992` and was processed
through the reusable reference pipeline. Its summary and introduction
(page-delimited derivative lines 12--30) define the left little and big
dimensions, state both historical conjectures, and announce examples over
every field with values `(m,m+1)` for every `m>2`. Theorem E and its remark
(lines 478--489) construct the finite-dimensional monomial-relation examples
and record that every such pair occurs. This closes the earlier primary-source
gap.

## 23. Delooping and derived-delooping conjectures

Guo, arXiv:2406.00253v2, uses finitely generated **right** modules throughout
(TeX lines 132--149). For a right module `M`, lines 155--189 define

```text
dell(M) = inf{n >= 0 | Omega^n M is a stable retract of Omega^(n+1)N
                        for some right module N},
```

and define `ddell(M)` through finite exact sequences
`0 -> C_n -> ... -> C_0 -> M -> 0` whose terms have the prescribed higher
delooping bounds. The algebra invariants are the suprema over simple right
modules. Write `DLC_R(A)` and `DDLC_R(A)` for finiteness of these two
invariants and define the left versions by passing to `A^op`.

The exact inequality at Guo lines 192--200 is

```text
BigFindim_L(A) = BigFindim(A^op) <= ddell_R(A) <= dell_R(A).
```

Thus the correctly normalized fixed chain is

```text
DLC_R(A) => DDLC_R(A) => BigFDC_L(A) => FDC_L(A),
DLC_R(A) => SubDDLC_R(A) => BigFDC_L(A).
```

with the side-reversed chain obtained from `A^op`. Guo--Igusa,
arXiv:2311.00661v2, TeX lines 202--204 fixes the same right convention,
lines 794--800 proves the same inequality, and lines 1157--1164 gives the
finite-derived-delooping consequence. The equality
`ddell_R(A)=BigFindim_L(A)` proposed at lines 794--800 and 1148--1151 is
stronger than the finiteness conjecture and remains a separate open node.
Guo--Igusa lines 627--647 also define the sub-derived invariant and prove the
second displayed chain. Their Kershaw--Rickard computation at lines 980--1006
has infinite sub-derived but derived delooping level one. Thus natural
universal sub-derived finiteness is refuted, and the source explicitly leaves
`DDLC` versus `SubDDLC` incomparable.

The ordinary delooping-level conjecture is refuted. Kershaw--Rickard,
arXiv:2305.09109v1, TeX lines 80--93 fixes the right-module convention,
lines 241--266 constructs a finite-dimensional algebra of infinite delooping
level, and lines 280--322 proves that its opposite has big finitistic
dimension one. Guo--Igusa lines 785--800 compute derived delooping level one
for the example. Hence this counterexample does not reach `DDLC`, `BigFDC`,
or `FDC`. Guo, arXiv:2406.00253v2, lines 119--125 and 192--203, still reports
no example of infinite derived delooping level. A search of later local
sources through 2026 found preservation counterexamples for delooping level,
but no counterexample to derived-delooping finiteness.

## 24. Snashall--Solberg and Hochschild vanishing

For a finite-dimensional algebra `A`, let `N` be the ideal of `HH^*(A)`
generated by its homogeneous nilpotent elements. The Snashall--Solberg
conjecture `SS(A)` is that `HH^*(A)/N` is a finitely generated algebra.
Snashall, arXiv:0811.4506v1, TeX lines 145--196 gives the definition and the
original conjecture.

In the algebraically closed, indecomposable scope already used in claim 15,
the fixed implication is

```text
(Fg1+Fg2)(A) => SS(A).
```

Erdmann--Holloway--Snashall--Solberg--Taillefer,
arXiv:math/0311311v1, TeX lines 239--245 and 347--382, defines the two `Fg`
conditions and proves that they make `HH^*(A)` a finitely generated
`k`-algebra. The displayed implication then follows by taking the quotient.

The universal Snashall--Solberg conjecture is refuted. Xu--Zhang,
arXiv:1109.3956v1, TeX lines 73--99 announces explicit families of
counterexamples, and lines 536--560 computes examples with
`HH^*(A)/N` not finitely generated.

Let `HC(A)` denote Happel's Hochschild-cohomology conjecture

```text
HH^n(A)=0 for all sufficiently large n => gldim(A)<infinity,
```

and let `Han(A)` be the homological analogue with `HH_n(A)`.  `HC_all` is
refuted, while `Han_all` remains open for ordinary finite-dimensional
algebras.  In the `Fg1+Fg2` scope there is a formal fixed implication

```text
(Fg1+Fg2)(A) => HC(A).
```

Indeed, eventual Hochschild-cohomology vanishing makes the acting graded
algebra `H` finite-dimensional, and `Fg2` then makes
`Ext_A^*(A/J,A/J)` finite-dimensional, forcing finite global dimension.  For
symmetric algebras the degreewise duality `HH^n(A)=D HH_n(A)` gives
`HC(A)<=>Han(A)`, hence `symmetric+Fg=>Han`.  These two deductions are graded
`proved/agent`; they were not located as explicit implication theorems.

The branches do not otherwise collapse: the quantum-exterior example in
arXiv:0811.4506v1, TeX lines 528--543, satisfies `SS(A)` but fails `HC(A)`.
No source-checked implication was found between Han, HC, SS and ARC or FDC.

## 25. Cartan determinant and Keller singular Hochschild conjectures

For an Artin algebra `A`, the Cartan determinant conjecture `CDC(A)` says

```text
gldim(A)<infinity => det C(A)=1,
```

where the columns of `C(A)` record the composition multiplicities of the
indecomposable projectives. Qin, arXiv:1410.3223v2, TeX lines 610--624 and
791--809, gives the definition and open status. Its later results are
recollement reductions and derived-invariance statements, not arrows from
another conjecture.

For a finite-dimensional algebra `A` with separable `A/rad(A)`, Keller's
singular Hochschild conjecture `KSHC(A)` says that the natural graded
comparison between singular Hochschild cohomology and the Hochschild
cohomology of the dg singularity category lifts to an isomorphism between the
corresponding cochain objects in `Ho(B_infinity)`. Keller,
arXiv:1809.05121v10, TeX lines 263--342 and 371--386, gives the comparison,
the lift conjecture, and a first known class. Chen--Li--Wang,
arXiv:2007.06895v3, TeX lines 3065--3112, states the precise
finite-dimensional formulation and warns that fixed `KSHC(A)` is not known
to be left-right symmetric.

Both conjectures remain open generally. The catalog and pair searches found
only known classes, reductions, and preservation results, with no logical
implication to or from FDC, ARC, GNC, GSC, Han, or each other. They are
therefore admitted as isolated adjacent nodes.

## 26. Universal left-right and zero-case reductions

Cummings, arXiv:2211.04394v1, gives three equivalent-strength universal
reductions for finite-dimensional algebras. TeX
`content_files/fin_dim.tex`, lines 34--56, and `content_files/IG.tex`, lines
111--122, prove

```text
FDC_all <=> [for every A, FDC_L(A) => FDC_R(A)],
BigFDC_all <=> [for every A, BigFDC_L(A) => BigFDC_R(A)],
IG_all <=> [for every A, IG(A) => IG(A^op)],
```

with the dual projective-cogeneration statement as well. The first symmetry
problem is also called “Happel's question”; this is a terminology collision
with Happel's refuted Hochschild-cohomology conjecture `HC`.

Sun--Zhang, arXiv:2211.08135v2, TeX lines 160--195 and 603--627, proves the
analogous Artin-algebra equivalence

```text
DLC_all <=> [for every A, DLC_R(A) => DLC_L(A)].
```

Guo, arXiv:2406.00253v2, TeX lines 418--426, sharpens the derived-delooping
test to

```text
DDLC_all <=> [for every A, ddell_R(A)=0 => DDLC_L(A)].
```

All reverse directions use an algebra construction. These are therefore
universal reformulations, not fixed-algebra converse arrows.

## 27. Restricted FED and auxiliary GSC/Cartan formulations

For a commutative Noetherian ring, Dey--Kumashiro--Sarkar,
arXiv:2209.12718v4, TeX lines 1454--1477, defines

```text
rfed(R)=sup{extdeg(M+R) | extdeg(M+R)<infinity}
```

and proves, when `dim(R)<infinity`,

```text
rfed(R)<infinity <=> rfed(R)<=dim(R) <=> SAC(R) <=> GARC(R) => ARC(R).
```

The `SAC<=>GARC` identification is stated at lines 394--415. This specializes
to commutative finite-dimensional algebras. It must not be merged with
Diveris's `fed`, which uses `extdeg(M)` rather than `extdeg(M+R)`. The
constant-rank `rfed_n/SACC` refinement at lines 1523--1565 needs positive
depth to return to SAC and yields no new nonsemisimple Artinian edge.

Two further exact relations are kept auxiliary rather than promoted to named
major nodes:

- Chen--Iyengar--Marczinzik, arXiv:2210.08691v1, TeX lines 516--539,
  reformulate
  `GSC(A)` as the conjunction
  `Gid_A(J)=id_A(A)` and
  `Gid_{A^op}(J)=id_{A^op}(A)`, with infinite values allowed. These are
  unnamed equalities of equivalent strength.
- Fuller--Huisgen--Zimmermann's 1986 Cartan/GNC paper does not connect CDC to
  GNC. Its reusable derivative
  `references/derived/text/fuller-huisgen-zimmermann-gnc-cartan-1986.txt`,
  lines 498--520, gives only the conditional criterion
  `id(_A A)<infinity` together with `det C(A)!=0` implies GNC. The CDC and GNC
  investigations are explicitly separate, so no conjecture arrow is added.
- Marczinzik's arXiv:1801.05674v1 conjecture
  `id_A(J(A))=gldim(A)` is no longer open: Chen--Iyengar--Marczinzik,
  arXiv:2210.08691v1, TeX lines 210--240, proves it for every semiperfect
  Noetherian ring, hence every Artin algebra. It is recorded as a resolved
  adjacent node and yields no further conjecture arrow.

## 28. Nonstandard finite-projective-dimension rank variants

Schroer's 2023 *Atlas of Finite-Dimensional Algebras* lists two adjacent
self-orthogonal conjectures which have no stable short names in the primary
literature. For classification only, use the repository labels

```text
FBC(A): every self-orthogonal finite-pd module M has |M|<=|A|,
PEC(A): every self-orthogonal finite-pd module M with |M|=|A| is tilting.
```

The exact formulations are Atlas Conjectures 13.46 and 13.55, reusable text
lines 11407--11418 and 11445--11460; Happel's 1995 prepared preview at
`references/derived/text/happel-selforthogonal-1995.txt`, lines 21--29,
contains the older finite-pd rank problem. “Perfect exceptional” is later
terminology for the modules in PEC, not a stable conjecture name.

The following relations are formal:

```text
BC(A) => FBC(A),
(RankWT(A) and WTC(A)) => PEC(A),
(PIC(A) and PEC(A)) => WTC(A).
```

They follow by restriction and by substituting the definitions of RankWT,
PIC, and WTC. Because FBC and PEC lack stable names and add no independent
literature edge, they remain auxiliary labels rather than main graph nodes.
The Atlas's `D(A)` specialization is the already recorded oriented
Gorenstein-symmetry/WTC case, not another node.

## 29. Saturation state after productive pass D

Pass D was again productive: it corrected the fixed WTC side, separated the
historical first and second finitistic-dimension conjectures, added the
opposite-side delooping chain, and admitted the Snashall--Solberg and
Hochschild-vanishing nodes. It therefore resets rather than advances the
campaign's consecutive zero-yield counter. A complete catalog disposition
audit and independently formulated pass are still in progress.

## 30. Correction: tilting complements also land on opposite-side GNC

The original Dieter Happel--Luise Unger chapter, *Complements and the
generalized Nakayama conjecture*, CMS Conference Proceedings 24 (1998),
293--310, remains inaccessible after targeted Benson, AMS, Bielefeld, Open
Library, Internet Archive, Crossref, OpenAlex, repository, and identifier
searches. The exact-source obstruction is preserved in the source-gap audit.

Luise Unger's later chapter *Combinatorial aspects of the set of tilting
modules* in the *Handbook of Tilting Theory*, filed as
`book:angeleri-huegel-happel-krause-handbook-tilting`, gives an exact
author-level restatement and attributes the result to Happel--Unger. It fixes
finitely generated left modules in the first reusable derivative, lines
7--11. The second derivative, lines 56--102, defines the relevant GNC using a
minimal projective resolution of `D(A_A)`, defines the projective
almost-complete tilting modules `P_S`, and states

```text
every P_S has finitely many complements
  <=> every P_S has a sink complement
  <=> GNC_D(A)=GNC_L(A^op),
```

with contravariant finiteness as a further equivalent condition. Extraction
loses the regular module's side subscript, so the already prepared source-page
image was checked for that load-bearing symbol; it is `D(A_A)`. Since
`CC_tilt,L(A)` quantifies over every almost-complete partial tilting module,
it implies the first condition. Thus the exact arrow is

```text
CC_tilt,L(A) => GNC_D(A)=GNC_L(A^op),
```

not the same-side statement reported in Mantese--Reiten. This also confirms
that the route `WTC_L=>CC_tilt,L` reaches the same opposite-side GNC node as
the direct WTC consequence in claim 3.

## 31. Tau-Hochschild Happel and Han conjectures

Cibils--Lanzilotta--Marcos--Solotar, arXiv:2509.05135v2, works with
finite-dimensional associative `k`-algebras whose semisimple quotient is
separable (TeX lines 217--234). Lines 299--325 define
`tau_n=tau Omega^(n-1)` on bimodules and the tau-Hochschild groups

```text
HH_tau^n(A)=D Hom_{A-A}(A,tau_n A),
HH_n^tau(A)=Hom_{A-A}(D A,tau_n A).
```

Lines 952--965 define the tau versions of Happel's question and Han's
conjecture. In implication form, `tauHC(A)` and `tauHan(A)` say that eventual
vanishing of the respective groups forces finite global dimension. The
degreewise maps at lines 350--360,

```text
HH^n(A) -> HH_tau^n(A),       HH_n^tau(A) -> HH_n(A),
```

give the exact fixed arrows

```text
HC(A) => tauHC(A),            Han(A) => tauHan(A).
```

For bound-quiver algebras, lines 993--1023 identify positive `tauHC` with
infinite co-plus global dimension and positive `tauHan` with infinite plus
global dimension. Lines 1032--1045 explicitly warn that the converse passage
to ordinary Hochschild (co)homology does not follow. The universal tau
versions remain open (lines 1211--1237). The extension-conjecture result at
lines 1192--1205 assumes an actual loop and is only a conditional known case,
not a general `EC=>tauHC,tauHan` graph arrow.

Pass E found this branch and is therefore productive; the consecutive
zero-yield counter remains zero.

## 32. Periodicity conjecture and its Fg sufficient condition

For a finite-dimensional algebra `A`, write `PerC(A)` for the periodicity
property that periodicity of every simple module forces periodicity of the
regular `A`-bimodule:

```text
all simple A-modules are periodic
  => Omega_{A^e}^p(A) is isomorphic to A for some p>0.
```

Usui, arXiv:2301.06242v3, TeX lines 244--251 gives the module convention,
and lines 1463--1477 state the Erdmann--Skowronski conjecture and prove it for
connected eventually-periodic algebras. Lines 1547--1621 show that the same
class has finite big finitistic dimensions on both sides and satisfies GSC
and AC. These are shared known-class results, not arrows between `PerC` and
those nodes.

There is, however, a genuine fixed implication from `Fg`. Green--Snashall--
Solberg--Zacharia, arXiv:1412.4953v1, TeX lines 880--891 define the same
finite-generation condition as the project's `Fg1+Fg2`. Lines 823--843
record that, over an algebraically closed field, periodicity of all simples
already forces self-injectivity and yields the twisted-periodic bimodule
form. Lines 893--950 then prove for self-injective `Fg` algebras that
periodicity of all simples is equivalent to periodicity of the algebra.
Consequently

```text
(Fg1+Fg2)(A) => PerC(A)
```

in that field scope. Haugland--Sandoy, arXiv:2503.14098v1, TeX lines
193--232 and 717--719, independently uses the same `Fg` convention and states
that a twisted-periodic algebra satisfies `Fg` exactly when it is periodic.
The universal `PerC` node remains open.

The ordinary Hochschild/no-loop cross-check produced no further graph edge.
On the twisted-periodic stratum, the Haugland--Sandoy statement is
`periodic<=>Fg`, but this does not give `PerC(A)=>Fg(A),SS(A),HC(A)` as a
property implication: `PerC(A)` is vacuously true when not all simples are
periodic. Neither `HC` nor `SS` supplies the positive-degree nonnilpotent
Hochschild class used in the periodicity criterion. If all simples are
periodic, then dimension shifting already makes every nonzero
`Ext_A^1(S,S)` recur in infinitely many degrees, so `EC` is automatic on the
test stratum and adds no leverage toward bimodule periodicity.

Chan--Darpö--Iyama--Marczinzik, arXiv:2012.11927v4, TeX lines 329--338,
gives one useful but
strictly restricted universal reduction. Over a perfect field, the
Herschend--Iyama “remove the twist” question

```text
finite gldim and twisted fractionally Calabi--Yau
  => fractionally Calabi--Yau
```

has an affirmative answer for all finite-dimensional algebras if and only if
`PerC` holds for every trivial extension `T(A)` with `A` finite-dimensional
of finite global dimension. The construction changes `A` to `T(A)` and tests
only this subclass, so it is recorded as an attack route rather than a fixed
edge or an equivalence with full `PerC_all`.

## 33. Fixed finitistic dimension implies Gorenstein symmetry

Auslander--Reiten, *Applications of Contravariantly Finite Subcategories*
(1991), give the load-bearing oriented result in reusable derivative lines
4029--4056. They use right modules; applying their statement to `A^op` says
that, under finite left self-injective dimension, finite left finitistic
dimension is equivalent to finite right self-injective dimension.
Because the text layer mangles the side subscripts, the normalization is
checked independently in Chen--Iyengar--Marczinzik,
arXiv:2210.08691v1, TeX lines 537--539. Thus `FDC_L(A)` supplies the
implication

```text
id(_A A)<infinity => id(A_A)<infinity.
```

Claims 2 and 3 supply the other orientation:

```text
FDC_L(A) => WTC_L(A)
         => [id(A_A)<infinity => id(_A A)<infinity].
```

Consequently, for every fixed Artin algebra,

```text
FDC_L(A) => GSC(A).
```

Tang--Huang, arXiv:1912.10409v1, TeX lines 963--982, also display this exact
fixed implication and cite Auslander--Reiten Proposition 6.10. This bridge is
not obtained by silently replacing `FDC_L(A)` with a two-sided assumption:
the two oriented halves above both use the same left finitistic-dimension
property.

## 34. Two dominant-dimension conjectures between FDC and Tachikawa

The current version of Marczinzik's paper, arXiv:1608.04212v2, works with
finite-dimensional connected basic nonsemisimple algebras over a field and
introduces two new homological conjectures without short names. To keep their
right-module scope visible, use the repository labels:

- `IDPD_R(A)`: every nonprojective finitely generated right `A`-module of
  infinite dominant dimension has infinite projective dimension;
- `SGIRes_R(A)`: every noninjective semi-Gorenstein-injective finitely
  generated right `A`-module has infinite
  `add(A+D(A))`-resolution dimension.

These labels are not the author's terminology. TeX lines 597--605 prove the
fixed implication

```text
FDC_R(A) => IDPD_R(A).
```

Lines 624--648 formulate both conjectures and state the universal chain

```text
FDC_all => IDPD_all => SGIRes_all => TC1_all.
```

The intended middle implication is more precisely the algebra-changing
conditional

```text
IDPD_R(End_A(A+D(A))) => SGIRes_R(A).
```

Thus it is universal only after quantifying over all algebras and does not
prove `IDPD_R(A)=>SGIRes_R(A)` for the same algebra. The last implication is
fixed, after retaining the source's right-module convention (line 638):

```text
SGIRes_R(A) => TC1_R(A)=TC1_L(A^op).
```

There are two load-bearing defects in the source's support for the middle
step.  First, lines 263--268 attribute to Mueller the arbitrary-module
formula

```text
domdim_End(G) Hom_A(G,N)
  = inf{i>=1 | Ext_A^i(G,N)!=0}+1.
```

Mueller's 1968 paper, reusable extraction lines 139--178 (Lemma 3 at
160--164), directly proves only the specialization `N=G`, which computes the
dominant dimension of `End_A(G)`.  The quoted arbitrary-`N` enhancement is
correct, but that primary locator alone does not certify it.  Second, the
printed argument at lines 636--637 obtains a module of finite projective
dimension and infinite dominant dimension, whereas `IDPD` gives a
contradiction only when that module is nonprojective.  The source does not
handle the projective case.

Here is a repair.  Put `G=A+D(A)`, `B=End_A(G)`, and
`Y=Hom_A(G,N)`.  If `N` is semi-Gorenstein-injective, then
`Ext_A^{>0}(G,N)=0`.  Apply `Hom_A(G,-)` to an injective resolution of `N`.
The Ext vanishing makes the resulting complex exact, and every injective term
belongs to `add(D(A))`; its image under `Hom_A(G,-)` is therefore
projective-injective over `B`.  Hence `Y` has infinite dominant dimension.
This proves directly the only part of the arbitrary-module formula needed
here.  A finite `add(G)`-resolution of `N` similarly becomes a finite
projective resolution of `Y`.

Assume `IDPD_R(B)`.  It first forces the finite-projective-dimensional module
`Y` to be projective.  In a minimal injective resolution of `Y`, let `C` be
its first cosyzygy.  Since `Y` has infinite dominant dimension, its injective
envelope is projective-injective, `C` again has infinite dominant dimension,
and the defining short exact sequence gives `pd_B(C)<=1`.  If `C` were
projective, that sequence would split and make `Y` injective; otherwise
`IDPD_R(B)` contradicts `pd_B(C)<=1`.  Thus `Y` is projective-injective.  The
standard equivalence `Hom_A(G,-):add(G)->proj(B)` restricts from
`add(D(A))` to the projective-injective `B`-modules, so `N` is injective.
This contradicts the assumed SGIRes counterexample and proves the displayed
algebra-changing implication.  The repair is `proved/agent`; the two endpoint
arrows in this section remain `proved/literature`.

Lines 651--668 prove `SGIRes_R(A)` for Gorenstein algebras. This is a known
class, not a converse or a resolution of the universal node.

The paper also separates these nodes from the analogous finiteness question
for dominant dimension. Lines 609--615 ask whether the supremum of the finite
dominant dimensions of modules is always finite. Lines 959--967 and
1010--1017 construct finite-dimensional algebras of infinite finitistic
codominant dimension over fields containing an element of infinite
multiplicative order. Duality gives opposite algebras of infinite finitistic
dominant dimension, so that separate universal finiteness question is
refuted. It is not `IDPD`: one bounds finite dominant dimensions, while the
other constrains projective dimensions of modules whose dominant dimension
is infinite.

## 35. Co-Gorenstein symmetry and refuted converse

Apostolos Beligiannis, *The homological theory of contravariantly finite
subcategories: Auslander--Buchweitz contexts, Gorenstein categories and
(co-)stabilization*, Communications in Algebra 28 (2000), 4547--4596, DOI
10.1080/00927870008827105, is cataloged as
`paper:beligiannis-homological-theory-2000`. The published PDF was prepared
through the repository extractor; its reusable text is
`references/derived/text/beligiannis-homological-theory-2000.txt`.

Derivative lines 2202--2206 define left and right Co-Gorensteinness and say
that neither their equivalence nor the converse from bilateral
Co-Gorensteinness to Gorensteinness was known. Lines 2387--2397 formulate the
first as a conjecture and explain the two consequences below. Use repository
labels, not author terminology:

```text
CoGSym(A): right-CoGor(A) <=> left-CoGor(A),
CoGorConv(A): [right-CoGor(A) and left-CoGor(A)] => Gorenstein(A).
```

Derivative lines 112--119 fix Beligiannis's convention: `mod(A)` consists of
finitely presented right modules. Lines 2364--2386 print a stronger criterion
that right Co-Gorensteinness together with finite right finitistic projective
or injective dimension forces Gorensteinness. This would imply incoming FDC
arrows, but it is not safe evidence. The written proof uses
`Omega^d(mod A)=Omega^(d+t)(mod A)` merely from `findim(A)=d`. A focused
[MathOverflow correction discussion](https://mathoverflow.net/questions/278086/questions-on-syzygies-and-gorenstein-algebras)
identifies that step as false and supplies a Nakayama example with finite
finitistic dimension but unequal consecutive syzygy categories. Direct
inspection confirms that the printed proof contains no replacement
hypothesis, and no later repair was found. Therefore the tempting arrows to
`CoGSym` are disputed rather than verified.

There is a stronger negative result. Kvamme--Marczinzik,
arXiv:1805.00274v2, TeX lines 564--600 prove that

```text
A = k[x,y]/(x^2,xy,yx,y^2)
```

is right Co-Gorenstein but not Iwanaga--Gorenstein. It is commutative, so it
is also left Co-Gorenstein. Lines 582--596 give the exact argument, and line
588 observes that every finitely generated module has projective dimension
zero or infinity. Hence `findim_L(A)=findim_R(A)=0`. This refutes both
`CoGorConv_all` and the proposed fixed arrows
`FDC_L,FDC_R=>CoGorConv`. Since both Co-Gorenstein sides hold, the same
example refutes `CoGSym=>CoGorConv`; and since claim 55 gives `AGC(A)` from
its finite finitistic dimension, it also refutes `AGC=>CoGorConv`. It directly
refutes Beligiannis's stronger printed criterion as well. This does not affect
the separate Guo/Huang--Qin proof of `FDC_L,FDC_R=>AGC`.

AR94 also identifies the exact surviving stabilization statement. Reusable
lines 2926--2961 require extension closure of every
`X_d=add Omega^d(mod A)` and equate finite left finitistic injective dimension
with `X_t=X_(t+i)` for all `i>0` and some `t`. On the Auslander-condition
stratum, AR94 lines 1417--1437 and 2215--2238 provide extension and summand
closure, while claim 55 and duality identify that finite dimension with AGC.
This is a useful restricted reformulation, but it is not the broader printed
Co-Gorenstein/FDC implication and does not require a new graph node.

Lines 2331--2356 establish that finite left self-injective dimension implies
right Co-Gorensteinness and that

```text
Gorenstein(A)
  <=> [left-CoGor(A) and id(_A A)<infinity]
  <=> [right-CoGor(A) and id(A_A)<infinity].
```

Applying these statements also to `A^op` proves the fixed implication

```text
CoGSym(A) => GSC(A).
```

The fixed conditional reduction `CoGorConv(A)=>AGC(A)` nevertheless survives.
The injective-resolution Auslander condition is left--right symmetric
(Huang, arXiv:2408.05468v1, TeX lines 423--439) and is precisely
`k`-Gorensteinness for every `k` in Beligiannis's use.  Beligiannis derivative
lines 2364--2377 show that this condition gives both original Co-Gorenstein
properties.  Kvamme--Marczinzik add an extension-closure condition to the
modern definition at TeX lines 457--465, but their lines 613--639 show that
the Auslander bounds make every right syzygy category extension closed; the
opposite-algebra statement gives the left side.  Their lines 692--701 also
repair, under exactly this extension-closure hypothesis, the identification
of infinite syzygies with the intersection of all finite syzygy categories.
Together with their characterization at lines 542--561 and Beligiannis's
Gorenstein-projective characterization at derivative lines 2301--2313, this
makes `A` bilaterally Co-Gorenstein in the strengthened modern sense.
Consequently `CoGorConv(A)` supplies the Iwanaga--Gorenstein conclusion
required by `AGC(A)`.  This implication is meaningful even though claim 59
refutes the universal antecedent `CoGorConv_all`.

The recurring primary citation behind the Auslander-condition step has now
also been closed. The published Auslander--Reiten 1994 paper was copied
unchanged from the Benson archive and prepared through the repository
extractor as `paper:auslander-reiten-k-gorenstein-syzygy-1994`. Reusable
text lines 80--108 and 155--186 give the side-symmetric `k`-Gorenstein
convention, and lines 1390--1437 give the required extension closure. This
primary check adds no further implication.

The verified `CoGSym=>GSC` implication also holds at universal scope without
replacing the algebra. The extracted subscripts in the self-injective dimensions are
unreliable, so source pages 45--46 were rendered through the repository tool
solely to verify those load-bearing left/right subscripts. No PDF was opened
to recover numbering. The images are reusable under
`references/derived/pages/beligiannis-homological-theory-2000/`.

This is not claim 9's `CoGC_R`: that node is the conditional assertion that
extension closure of all right syzygy categories forces right
Co-Gorensteinness. There is also a historical name collision. Beligiannis
calls the consequence of `CoGSym_all` an “Auslander--Reiten Conjecture,” but
the displayed assertion is project `GSC_all`; the second conjecture in his
paragraph is project `AGC_all`, not module `ARC_all`.

## 36. AGC as weak Gorensteinness under the Auslander condition

Zhaoyong Huang, *Auslander-type Conditions and Weakly Gorenstein Algebras*,
arXiv:2408.05468v1, works with Artin algebras. TeX lines 423--439 define the
left-right symmetric injective-resolution Auslander condition exactly as in
project `AGC`. Lines 906--936 prove that an algebra satisfying this condition
is Gorenstein if and only if it is left weakly Gorenstein, equivalently right
weakly Gorenstein; lines 969--986 restate the reduction directly.

Define the repository conditional labels

```text
ACWG_L(A): AusCond(A) => left-weakly-Gorenstein(A),
ACWG_R(A): AusCond(A) => right-weakly-Gorenstein(A).
```

Since `AGC(A)` itself means `AusCond(A)=>Gorenstein(A)`, Huang's result gives
the fixed equivalent-strength reformulations

```text
AGC(A) <=> ACWG_L(A) <=> ACWG_R(A).
```

The equivalence remains correct when `AusCond(A)` fails, because all three
conditionals are then vacuous, and hence also holds universally. It does not
give `WGSC(A)=>AGC(A)`: the bare left-right equivalence may hold when both weak
properties fail. Huang calls the injective-resolution conjecture “ARC”; the
project retains `AGC` to distinguish it from module self-orthogonality ARC.

## 37. Self-orthogonal faithful and tau-tilting conjectures

Chen--Li--Zhang--Zhao, *Comparing tau-tilting modules and 1-tilting
modules*, arXiv:2501.02466v1, works with left modules over an Artin algebra.
TeX lines 151 and 172--174 define self-orthogonality, 1-tilting, and
tau-tilting. Lines 390--425 formulate three conjectures and give the exact
fixed-algebra chain

```text
SWC_L(A) => SFC_L(A) => SτC_L(A).
```

Here `SWC_L` says that every self-orthogonal full-rank module is Wakamatsu
tilting, `SFC_L` replaces the conclusion by faithfulness, and `SτC_L` says
that every self-orthogonal tau-tilting module is 1-tilting. Enomoto,
arXiv:2301.13498v2, TeX lines 1106--1110 poses `SWC` verbatim in his
right-module convention. Thus project `SWC_L(A)` is not a new node: it is
exactly `RankWT_R(A^op)`.

The same source states at lines 405--409 that for self-injective `A`,
`SFC_L(A)<=>TC2_L(A)`. Lines 446--463 prove `SτC` for local,
syzygy-finite Gorenstein, representation-finite, and minimal
representation-infinite algebras. Lines 436--441 prove it for an individual
self-orthogonal tau-tilting module of finite projective dimension. Combining
this last result with project `IGSO_L(A)=IGSO_R(A^op)` gives, on the fixed
Iwanaga--Gorenstein stratum,

```text
IGSO_L(A) => SτC_L(A).
```

That last displayed implication is an agent proof by direct substitution of
the two verified statements. It does not globalize to arbitrary non-
Gorenstein algebras. Finally, lines 468--472 use `B=End_A(T)^op` and the
module-specific assumption `dell_B(DT)<infinity`, or finite global delooping
level of `B`. Since both the algebra and invariant differ from project
`DLC(A)`, no delooping-conjecture arrow is admitted.

## 38. AGC as restricted finitistic dimension under the Auslander condition

Jin Yun Guo, *Auslander Reiten Conjecture and Functor J_k^2*, *Archiv der
Mathematik* 70 (1998), 351--356, was copied unchanged from the owner's Benson
archive to the local source catalog and prepared with the repository's
reusable extractor. No direct `pdftotext` command was used. In
`references/derived/text/guo-auslander-reiten-functor-j2k-1998.txt`, lines
11--18 give the `k`-Gorenstein and finitely generated left-module
conventions. Lines 333--357 state eight equivalent conditions for an algebra
which is `k`-Gorenstein for every `k`; conditions (1) and (8) are
Gorensteinness and finite left little finitistic dimension. Lines 362--449
prove the equivalence, and lines 451--456 state the conjectural interpretation.

Use the repository conditional labels

```text
ACFDC_L(A): AusCond(A) => FDC_L(A),
ACFDC_R(A): AusCond(A) => FDC_R(A),
ACBigFDC_L(A): AusCond(A) => BigFDC_L(A),
ACBigFDC_R(A): AusCond(A) => BigFDC_R(A).
```

The first exact fixed reduction is therefore

```text
FDC_L(A) => ACFDC_L(A) <=> AGC(A).
```

The first arrow is tautological, while Guo proves the equivalence. In
particular this is the genuine fixed-algebra implication
`FDC_L(A)=>AGC(A)`, not merely a universal reduction. The fixed equivalence
is legitimate even off the Auslander-condition stratum, where both
conditionals are vacuous.

Huang--Qin, *Homological Behavior of Auslander's k-Gorenstein Rings*,
arXiv:math/0409161v2, TeX lines 50--91 fixes the left convention and the
left-right symmetry of the Auslander condition. Lines 359--369 define the
left little and big dimensions; lines 531--581 identify both left/right
little and big dimensions with the two self-injective dimensions on the
Auslander-condition stratum. Lines 588--608 explicitly state, in their
historical terminology, `FDC=>AGC=>NC`. Consequently the full fixed package is

```text
FDC_L(A) => AGC(A) <= FDC_R(A),
AGC(A) <=> ACFDC_L(A) <=> ACFDC_R(A)
       <=> ACBigFDC_L(A) <=> ACBigFDC_R(A).
```

Universally, `FDC_all=>AGC_all`, and `AGC_all` is equivalent to universal
validity of each conditional node. No unconditional reverse from `AGC(A)` to
a finitistic-dimension property follows when `AusCond(A)` fails.

Klász--Marczinzik,
arXiv:2508.19079v1, TeX lines 321--327, independently reports this same
interpretation, but Guo's primary paper is the load-bearing evidence.

## 39. Auslander--Reiten-map characterization

Klász, *Monomial Auslander--Gorenstein algebras*, arXiv:2508.06957v1, TeX
lines 183--200 defines the Auslander--Reiten map and states Marczinzik's
conjecture: over an algebraically closed field, a finite-dimensional algebra
is Auslander--Gorenstein if and only if this map is well-defined and
bijective. The forward implication is the cited Auslander--Reiten theorem;
the converse remains open generally. Lines 2438--2444 prove the equivalence
for monomial algebras, encompassing the paper's earlier gentle and Nakayama
cases.

The underlying published Auslander--Reiten theorem is now available as the
reusable derivative
`references/derived/text/auslander-reiten-k-gorenstein-syzygy-1994.txt`:
lines 2704--2740 give the indecomposable projective/injective correspondence,
and lines 2777--2801 locate the matched terms in the minimal resolutions.
The primary audit agrees with Klász's current formulation and produces no
additional graph edge.

The source uses right modules, so this becomes the adjacent open node
`ARMapC_R`. It is not identified with
project `AGC`: the former is an equivalence characterizing whether `A`
already is Auslander--Gorenstein, while the latter is the conditional
property `AusCond(A)=>Iwanaga--Gorenstein(A)`. The survey
arXiv:2508.19079v1, TeX lines 401--414 also states the conjecture. Its claimed
incidence-algebra-of-lattices case points at lines 1069--1077 to work in
preparation, so that announced class is recorded as unverified rather than as
a certified theorem.

## 40. A finite-stage strengthening of AGC

Klász, arXiv:2508.06957v1, TeX lines 254--263 asks whether a finite-dimensional
algebra with `s` simple modules which is `(4s-2)`-Gorenstein must be
Iwanaga--Gorenstein. Lines 2505--2528 prove the stronger bounded conclusion
for monomial algebras. The source presents this as an unnumbered question,
not as a named conjecture, so the project uses the explicit repository label
`FSAGC`.

There is an immediate fixed implication

```text
FSAGC(A) => AGC(A):
AusCond(A) => (4s-2)-Gorenstein(A) => Iwanaga--Gorenstein(A).
```

This is `proved/agent`, with the exact finite-stage source statement as its
input. The same argument gives `FSAGC_all=>AGC_all`. The source's phrase
“stronger Auslander--Reiten Conjecture” refers to project `AGC`, not the
module self-orthogonality node `ARC`.

## 41. Productive Pass F and auxiliary dispositions

The source- and citation-neighborhood Pass F reset the zero-yield counter.
Besides §§35--40, it added recent sources whose exact results do not create
further graph arrows:

- Guo, arXiv:2506.02307v1, TeX lines 423--604 proves finitistic/delooping
  equalities and finiteness for serial and Nakayama classes; these are
  known-class results, not `DDLC`/`SubDDLC` comparison arrows.
- Giatagantzidis, arXiv:2507.12978v1, TeX lines 597--651, 1351--1368, and
  1744--1778 gives arrow-removal preservation and reduction results for
  finitistic dimensions, global dimension, Iwanaga--Gorensteinness, `Fg`,
  and singularity categories; the algebra changes, so these are not
  conjecture-to-conjecture implications.
- Armenta, arXiv:2607.10913v1, TeX lines 64--145 and 512--581 gives a
  tau-Hochschild/Serre structural criterion for finite global dimension. It
  neither adds an `HC`/`Han`/`tauHC`/`tauHan` edge nor settles derived
  invariance of the tau-Hochschild groups.

The 2025 Beijing Normal University thesis by Y. J. Chen and W. Hu, *On the
upper bound of finitistic dimension*, remains an explicit public-source gap:
focused English and Chinese searches did not locate an accessible copy.
Pass F is productive and therefore cannot count as either of the two final
independent zero-yield passes.

The post-Pass-F backward audit also prepared and cataloged Auslander--Reiten,
*k-Gorenstein Algebras and Syzygy Modules* (1994), from the owner's Benson
archive. Its reusable derivative closes the recurring primary provenance gap
for the Auslander-condition extension closure and the forward AR-map
correspondence. It corroborates the existing claims without adding a new
relation; the exact catalog snapshot is therefore 110 items.

## 42. Approximation and syzygy-stability reformulations of AGC

A targeted forward check of AR94's stabilization theorem exposed Zhaoyong
Huang, *On Auslander-Type Conditions of Modules*, arXiv:1012.1703v2. The
exact v2 source was fetched through `tools/fetch_arxiv.py`, bringing the
audited catalog to 111 items. TeX lines 229--235 fix left modules, lines
545--568 define the regular and module Auslander conditions, and lines
1511--1537 define

```text
OmegaCap_L(A) = intersection_{n>=1} Omega^n(mod A)
```

and identify it, under `AusCond(A)`, with the modules satisfying every module
Auslander condition and with the intersection of all `n`-torsionfree
categories. Huang writes `Omega^infinity` for this intersection. That notation
must not be confused away from the Auslander stratum with the modern
Co-Gorenstein category of modules admitting an actual infinite projective
coresolution.

Huang's TeX lines 1560--1614 prove that, for an Artin algebra satisfying
`AusCond`, Iwanaga--Gorensteinness is equivalent to contravariant finiteness
of each of the three identified left categories and to the dual covariant
condition. Wrapping both sides in the same AusCond antecedent and applying
the theorem to `A^op` gives the fixed equivalent-strength family

```text
AGC(A) <=> ACOmegaCF_L(A) <=> ACOmegaCF_R(A),
```

where `ACOmegaCF` is the repository label defined in claim 60. This is an
attack reformulation, not a resolution of AGC and not an unconditional
approximation theorem off the Auslander stratum. The backward bibliography
audit found no extra core edge; in particular Huang's `CoG_infinity(0)` is a
module category, not a Co-Gorenstein condition, and the virtual-Gorenstein
condition is commented out in arXiv v2.

Chen--Li--Zhang--Zhao, arXiv:2501.02466v1, TeX lines 302--334 call an exact
category **syzygy-stable** when its stable-summand syzygy categories satisfy
`X_d=X_(d+1)` for some `d`. One equality persists at every later stage. They
prove that Iwanaga--Gorenstein categories are syzygy-stable and that
syzygy-stability implies finite global delooping level. Combining this with
AR94 derivative lines 1417--1437, 2215--2238, and 2926--2961 and with
Huang's approximation criterion gives

```text
AGC(A) <=> ACStab_L(A) <=> ACStab_R(A).
```

The direct finitistic orientation crosses sides:
`ACStab_L<=>ACFDC_R` and `ACStab_R<=>ACFDC_L`, since stabilization of the
left syzygy chain detects left finitistic injective dimension, which Artin
duality turns into right little finitistic projective dimension. Claim 61
records this composition as `proved/agent`.

The conditional wrapper is essential. The bare raw-property arrows are
`syzygy-finite_L=>syzygy-stable_L=>DLC_L` and their right analogues.
Kershaw--Rickard, arXiv:2305.09109v1, TeX lines 80--103, 241--266, and
280--323 refute bare universal syzygy-stability and the same-side raw
`FDC=>syzygy-stable` candidates. No independent link from the conditional
nodes to module ARC, GSC, WTC, CoGC, or the self-orthogonal tau branch was
found. Because these equivalent-strength nodes are a genuine yield, the two
required final zero-yield passes must begin only after this section is
integrated.

## 43. Gorenstein symmetry through virtual Gorensteinness

The first post-integration inverse-language pass exposed Beligiannis's
equivalent-strength reformulation of Gorenstein symmetry. The exact published
artifact, *Cohen--Macaulay Modules, (Co)torsion Pairs and Virtually Gorenstein
Algebras*, Journal of Algebra 288 (2005), 137--211, was available in the
owner's Benson archive. It was copied unchanged into the ignored source
workspace and prepared with `tools/prepare_reference.py`; no direct PDF text
command or PDF-only theorem-number search was used. The audited catalog now
contains 112 items.

Reusable derivative lines 3288--3310 define a virtually Gorenstein Artin
algebra and note that every Iwanaga--Gorenstein algebra belongs to that class.
Lines 5178--5186 prove that if one self-injective dimension of `A` is finite
and `A` is derived equivalent, or stably equivalent of Morita type, to a
virtually Gorenstein algebra, then `A` is Iwanaga--Gorenstein. Lines
5187--5190 explicitly say that GSC is equivalent to the following conjecture:
an Artin algebra with finite right or left self-injective dimension is derived
equivalent to a virtually Gorenstein algebra.

With `VGDer(A)` denoting exactly that conditional predicate, the relation is
fixed-algebra as well as universal:

```text
GSC(A) <=> VGDer(A),
GSC_all <=> VGDer_all.
```

The forward fixed implication uses `A` itself: under `GSC(A)`, finite
self-injective dimension on either side makes `A` Iwanaga--Gorenstein and
hence virtually Gorenstein. The reverse is Beligiannis's theorem. If neither
side is finite, both predicates are vacuously true. Claim 62 records the
source's exact universal equivalence as `proved/literature`; claim 63 records
this fixed decomposition as `proved/agent`. This is an equivalent-strength
attack formulation rather than a resolution, and it must not be confused
with the stronger assertion that every Artin algebra is virtually Gorenstein.

The same pass also exposed two adjacent named candidates whose exact arXiv
sources were not locally available: Buchweitz's Idempotent Nakayama
Conjecture in arXiv:math/0301347v1, reportedly related to SNC and GNC, and
Yamagata's uniform dominant-dimension conjecture, treated in
arXiv:1605.09634 and arXiv:1609.00588 and formally stronger than universal
NC. Canonical fetching through `tools/fetch_arxiv.py` failed first at sandbox
DNS and then at the environment's escalation allowance. Search snippets are
discovery evidence only, so neither candidate relation is admitted here.
They are precise unresolved-source obligations, and this productive pass
resets the consecutive-zero-yield counter.

## Canonical implications

- Replace the false fixed-side identification in claim 1 and in project
  foundations by separate `NuC_D/GNC_D` and `SNC_L/GNC_L` nodes.
- Add durable claims for the source-checked branches above.
- Mark modern numerical `GARC_all` refuted while retaining conditional
  implications from the fixed-algebra property.
- Add arXiv:2301.13498v2 to the active corpus and use its proof, rather than
  its compact diagram alone, to assign fixed versus universal scope.
- Record its two unnamed conjectures under the explicit repository labels
  `IGSO` and `RankWT`, without presenting those labels as the author's names.
- Add the periodic-maximal-Cohen--Macaulay cases of `IGSO` and the formal fixed
  implication `IGSO => IGWTC`.
- Keep CDC, Han, Keller, the exact handout `KMC` formulation, and relative
  diagrams outside the implication graph except for the now-audited relative
  finitistic and KMC/CoGC relations.
- Replace the false one-sided fixed `WTC_L=>GNC_L,GSC` reading by the exact
  cross-side GNC and oriented self-injective-dimension consequences.
- Distinguish historical First FDC, ordinary/Second FDC, and Big FDC; add only
  the formal conjunction chain and record the First FDC refutation.
- Add the side-reversing `DLC_R=>DDLC_R=>BigFDC_L=>FDC_L` branch and record
  that DLC, but not DDLC, is refuted.
- Add `Fg=>SS,HC`, the symmetric `HC<=>Han` stratum, and the refutation record
  for the universal Snashall--Solberg and Happel conjectures.
- Correct the complement theorem to the cross-side
  `CC_tilt,L=>GNC_D=GNC_L(A^op)` arrow, while preserving the inaccessible
  original-source record.
- Add `HC=>tauHC` and `Han=>tauHan`; keep the two tau conjectures open and do
  not infer converses from their larger graded spaces.
- Add the fixed algebraically closed-field implication `Fg=>PerC`; keep the
  eventual-periodic FDC/GSC/AC results as known-class evidence rather than
  graph arrows.
- Add the fixed Artin-algebra implication `FDC_L=>GSC`, with its two
  side-normalized self-injective-dimension halves kept explicit.
- Add the unnamed `IDPD/SGIRes` dominant-dimension branch under explicit
  repository labels, keeping its algebra-changing middle arrow universal.
- Add the verified `CoGSym=>GSC` reduction, guarding Beligiannis's historical
  use of “Auslander--Reiten conjecture.”
- Mark `CoGorConv_all` refuted, retain the repaired conditional reduction
  `CoGorConv=>AGC`, and reject the printed
  `FDC=>CoGSym,CoGorConv` criterion; its proof step fails and the radical-
  square-zero commutative example directly refutes the CoGorConv targets.
- Add `AGC <=> ACWG_L <=> ACWG_R` as an equivalent-strength reduction under
  the injective-resolution Auslander condition, not as an arrow from `WGSC`.
- Identify Enomoto's `RankWT` with the left-module `SWC` after passage to the
  opposite algebra, and add `RankWT=>SFC=>SτC` together with the
  self-injective `SFC<=>TC2` relation.
- Add the fixed Iwanaga--Gorenstein-stratum implication `IGSO_L=>SτC_L`, but
  do not manufacture a `DLC=>SτC` arrow from an endomorphism-algebra
  criterion.
- Add `AGC<=>ACFDC_L` from Guo's primary paper.
- Admit `ARMapC_R` as an isolated open characterization node, with the monomial
  case proved and the announced lattice case still unverified.
- Add the repository finite-stage node `FSAGC` and the formal implication
  `FSAGC=>AGC`, recording that its source poses a question rather than a named
  conjecture.
- Add the approximation and syzygy-stability conditional reformulations
  `ACOmegaCF_L/R<=>AGC<=>ACStab_L/R`, keeping the syzygy-intersection and
  actual-infinite-syzygy conventions distinct and the finitistic orientation
  cross-sided.
- Add `VGDer(A)<=>GSC(A)` and its universal form as Beligiannis's
  virtually-Gorenstein derived-equivalence reformulation; retain the two new
  Idempotent-Nakayama and Yamagata candidates as source gaps rather than
  admitting snippet-level arrows.

Date: 2026-07-21T04:01:14+09:00
Agent: codex
Type: literature
