# Thread: implications among homological conjectures

Status: active
Active mode: directed investigation (missing implications across the map); no agent running
Last updated: 2026-12-31T21:32:10+09:00 by Codex
Claim catalog: CLAIMS.md
Active state: none

Scope: the scoped graph of implications, equivalences and refutations among
named homological conjectures for finite-dimensional and Artin algebras
(finitistic dimension, Nakayama family, Tachikawa/ARC, Gorenstein symmetry,
Wakamatsu tilting, delooping, Hochschild nodes), with their exact-category
counterparts. On 2026-10-07 the thread was split
([split note and old-to-new numbers](notes/2026-10-07-075440-thread-split.md)):

- partial results of the stopped September 8--13 classical campaign are in
  [`classical-conjecture-campaign`](../classical-conjecture-campaign/LEDGER.md);
- the September 27--28 open-resolution campaigns and their 33 resolutions
  of recorded paper conjectures are in
  [`paper-conjecture-resolutions`](../paper-conjecture-resolutions/LEDGER.md)
  (claims 40--72).

## Gorenstein symmetry

GSC fails for ordinary finite-dimensional algebras over every field by
[gorenstein-symmetry-counterexample:255](../gorenstein-symmetry-counterexample/CLAIMS.md#255-gorenstein-symmetry-fails-over-every-field) (`proved/literature`, published as [`hexagon:2612.01488v1`](https://hexagonmath.org/2612.01488v1) Theorem A alongside Tang v2 [`hexagon:2612.01633v2`](https://hexagonmath.org/2612.01633v2); Lean 4 formalization of Theorem A registered as [`PALOMAR-2026-12-23-000024`](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-23-000024&version=1); the uniform-ℤ-algebra refinement remains `proved/agent`). Corollary B of `hexagon:2612.01488v1` also refutes little finitistic dimension (`FDC`) over every field at `proved/literature` level.

## Extension and the two no-loop assertions

Over F₂, [fd-atlas-problem-resolution:86](../fd-atlas-problem-resolution/CLAIMS.md#86-a-loop-at-finite-global-dimension) refutes all three conjectures. The simple has finite projective dimension and a Frobenius-twisted loop. [Claim 96](CLAIMS.md#96-no-loop-does-not-imply-strong-no-loop) separates no-loop from strong no-loop at a fixed algebra and shows that the self-injective hypothesis in the GARC implication cannot simply be dropped.

The universal Extension Conjecture fails over every characteristic-zero field. All vertex simples of the witness have infinite projective dimension, so it separates strong no-loop and no-loop from Extension at a fixed algebra. [Implications 36 and 93](CLAIMS.md#93-strong-no-loop-does-not-imply-extension) · [extension-conjecture-proof:100](../extension-conjecture-proof/CLAIMS.md#100-a-loop-with-last-self-extension-in-degree-eight)

Tang’s characteristic-zero algebra satisfies [ordinary ARC on both sides](../extension-conjecture-mechanism/notes/2026-12-31-184314-ordinary-arc-for-normal-parameters.md) and fails [numerical GARC for the marked right simple](../extension-conjecture-mechanism/notes/2026-11-30-215653-projective-dimension-and-the-auslander-reiten-conditions.md) (extension-conjecture-mechanism:14, proved/agent).

## Audited external resolution — 7 October 2026

The universal class C, SNC, FDC, WTC, Boundedness, Proj=Inj and
self-orthogonal tau-tilting now have refutations in the scopes of the
[audit and field scope](../openai-homological-counterexample-audit/notes/2026-10-07-085615-consequences-and-repository-impact.md). The three primary OpenAI results pass an independent proof audit
and their principal Lean targets compile. Direct external witnesses belong
to [openai-homological-counterexample-audit](../openai-homological-counterexample-audit/CLAIMS.md); implication theorems stay here.
The ARC/Tachikawa counterexamples use k=F₂(q,H₁,H₂) and its extensions.
FDC also fails over every field, including F₂, by the cyclic averaging
variation in [openai-homological-counterexample-audit:5](../openai-homological-counterexample-audit/CLAIMS.md#5-infinite-finitistic-dimension-over-every-field)
at proved/agent level.
The [336-dimensional characteristic-zero witness](../openai-homological-counterexample-audit/CLAIMS.md#7-explicit-336-dimensional-characteristic-zero-counterexample)
now supplies five simples, Loewy length seven, and finite left modules of
dimensions 16(m+1) with projective dimensions 4+2m. Its elementary
square-zero-extension proof passes an agent audit; it retains a separate
`proved/agent` evidence record and makes no opposite-side claim.
The square-zero tau-tilting and other agent-derived transfers retain their
prior evidence grades.

## ARC, Tachikawa, Boundedness, and Resolving PIC — December 2026 updates

The [integral augmentation](../auslander-reiten-counterexample/CLAIMS.md#1-an-integral-scalar-arc-witness-over-every-field)
gives ARC and symmetric TC2 counterexamples over every nontrivial commutative ring and every field, including 𝔽₂ (published as [`hexagon:2612.03817v1`](https://hexagonmath.org/2612.03817v1), alongside topological char-0 [`hexagon:2612.03868v1`](https://hexagonmath.org/2612.03868v1); Theorems A and C formally verified in Lean 4 and registered as [`PALOMAR-2026-12-24-000158`](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-24-000158&version=1), including `Γ_k` refuting TC1, NC, GNC, AGC, YamDom, and GBC over every field). The external
audit above has its own field scope. The universal equivalences in
[claim 27](CLAIMS.md#27-self-injective-transport-and-universal-nakayama-equivalences)
and [claim 90](CLAIMS.md#90-marczinziks-three-fold-witness-proves-universal-tc1-implies-arc)
precede the refutation and give TC1 counterexamples over the same fields.
The constructions may change the algebra.

Finite-pd Boundedness is also refuted over every field by [boundedness-counterexample:84](../boundedness-counterexample/CLAIMS.md#84-finite-pd-boundedness-fails-over-every-field) (`proved/agent`), with an infinite self-orthogonal subcategory in finite global dimension in characteristic zero ([boundedness-counterexample:106](../boundedness-counterexample/CLAIMS.md#106-an-infinite-self-orthogonal-subcategory-at-finite-global-dimension)) and exact excess `d` over `ℂ` (`boundedness-counterexample:113`, `proved/literature`). In contrast to unrestricted PIC (refuted over every field), contravariantly finite resolving PIC (`|P| = |I|`) is proved for split pairs and over every algebraically closed field in every characteristic ([resolving-pic:148, 154](../resolving-pic/CLAIMS.md), `proved/agent`, independently audited; Lean 4 formalization submitted to Palomar as `hun1emyo1gtm`).

## Owner direction

- Seek missing universal implications freely across the conjecture map.
  Prefer simple connections between established conjectures. The PIC/BC
  questions and (ARC and GSC)=>WTC remain available without priority.
- Explore what changes when module categories are enlarged to exact
  categories under suitable finiteness hypotheses. Compare FDC, WTC, PIC,
  BC and the others in their own right, not only as conditions equivalent
  to C.
- Use the cyclic and endomorphism constructions (support separation,
  endomorphism comparison) as methods across the map, for different
  conjectures; Tachikawa is not the center. Sharpening the broad
  gendo-symmetric restriction is wanted.
- Manuscripts: on 2026-09-18 the owner stopped updates to the Tachikawa
  paper (now on arXiv). The active paper
  holds René Marczinzik's joint manuscript, imported verbatim on 2026-09-24.
  Do not revise it, resume the archived expansion, or start a new paper
  without owner direction.
- The classical campaign stays stopped. Another open-resolution campaign
  needs owner renewal (see `paper-conjecture-resolutions`). Tachikawa I,
  the parked boundedness campaign and weak Gorenstein symmetry keep their
  own threads. Independent audits stay deferred per
  standing research conventions.

## October literature comparisons

Tang's [gendo-symmetric reduction](https://hexagonmath.org/2610.00396v1)
uses the same construction and oriented GSC inequalities as claim 92.
The [statement comparison](notes/2026-10-23-075749-october-literature-comparisons-and-citation-updates.md#gorenstein-symmetry-reductions)
cites this overlap without replacing the broader agent proof or upgrading
its evidence status. The prime-field reduction and weak-Gorenstein overlap
are recorded in their owning threads.

Coulembier–Heng's [tensor-action method](https://arxiv.org/abs/2610.17646v1)
and Alarcon–Gatica–Lanzilotta's [locally Gorenstein classes](https://arxiv.org/abs/2610.23592v1)
supply reported conditional tools for finitistic dimension. Their
[exact hypotheses](notes/2026-10-23-075749-october-literature-comparisons-and-citation-updates.md#two-conditional-tools-for-finitistic-dimension)
are essential; neither is a universal finiteness conclusion. External
proofs were not audited in this comparison.

## Conventions

- `P(A)` denotes a conjecture instantiated at a fixed algebra `A`.
  `P_all` denotes its assertion for every algebra in the stated class.
- An ordinary arrow is algebra-by-algebra. An arrow marked `universal only`
  may change the algebra and therefore does not assert `P(A) => Q(A)`.
- Modules are finitely generated left modules by default. A source using right
  modules is translated through the opposite algebra only when this is stated.
- The exact field or Artin-algebra scope is attached to each durable claim; no
  edge is silently extended beyond its source.

Abbreviations currently in use include finitistic dimensions (`FDC1`, `FDC`,
`BigFDC`), delooping (`DLC`, `DDLC`, `SubDDLC`), vanishing/Nakayama
(`VC_D`, `NuC_D`, `SNC`, `INC`, `GNC`, `NC`, `YamDom_K`), Wakamatsu tilting and its dual
(`WTC`, `DWTC`), Gorenstein and Auslander--Reiten families (`GSC`, `VGDer`,
`AGC`, `ARC`, `GARC`), and the adjacent Hochschild nodes (`Fg`, `SS`, `HC`, `Han`,
`KSHC`). Precise definitions and the remaining rank/relative abbreviations
are in the claim catalog.

## Fixed-field rank and dominant-dimension bounds

[YamDom Claim 8](../yamdom-counterexample/notes/2026-12-31-213210-every-finite-rigidity-length-over-split-local-symmetric-algebras.md)
gives every finite dominant dimension ≥2 for each simple count ≥2
over any field, with that same maximum simple grade and first positive
regular dual Ext one degree earlier. The local symmetric cores have
cyclic stable bricks of prescribed finite rigidity length. Claim 94
and [the seven-simple construction](../yamdom-counterexample/notes/2026-12-31-211939-seven-simples-and-unbounded-finite-dominant-dimension.md)
retain their separate methods.

On a fixed commutative four-dimensional local algebra, thick subcategories containing all perfect complexes have arbitrarily large finite free Grothendieck ranks (claim 95). [Root-of-unity construction](notes/2026-12-02-233529-nine-simple-yamagata-over-every-field.md) · [Periodic constructions](notes/2026-12-02-233812-thick-ranks-over-every-field.md).

## Current theory map

The [counterexample structure survey](../homological-counterexample-structure/SURVEY.md)
collects literature on what witnesses force beyond the implication graph:
failed approximations, infinite complements, relative Gorenstein categories,
derived orthogonal objects, and stratifying ideals. Its
[claim catalog](../homological-counterexample-structure/CLAIMS.md) owns the
additional structural prerequisites; the existing transfer theorems remain
in this thread.

The [full implication map](MAP.md) separates fixed-algebra, cross-side,
universal and field-specific panels. Exact claims and evidence are in
[CLAIMS.md](CLAIMS.md); the following is only an orientation summary.

At universal scope, write C for the equivalence class
TC1 <=> TC2 <=> ARC <=> GNC <=> AGC <=> NC <=> GPC <=> MSOC <=> weak MSOC.
Over finite-dimensional algebras over each fixed field, **SNC also belongs to C** by the [determinant and wedge transfer](CLAIMS.md#97-strong-nakayama-and-arc-over-each-fixed-field) (proved/agent). It takes a given nonzero module of infinite grade to a one-dimensional injective simple ARC witness over the same field, changing the algebra. This gives WTC=>SNC in this field scope. The unrestricted Artin-base reverse transfer remains open.

Marczinzik's supplied September 18 draft proves TC1=>ARC over each fixed
commutative artinian base through a three-fold trivial extension and an
endomorphism algebra (90). Its [proof audit](notes/2026-09-18-184744-marczinzik-tachikawa-first-and-derived-equivalence-audit.md)
passes; the implication has proved/literature status for that exact draft.
Together with Enomoto's arXiv:2609.19172v1, this identifies the first seven
nodes in Artin-base scope (27). ARC/MSOC (86) remains proved/agent
without an independent audit or certified publication novelty. INC joins
the universal Artin-algebra class (64). This universal class is refuted by the [audit and field scope](../openai-homological-counterexample-audit/notes/2026-10-07-085615-consequences-and-repository-impact.md); the equivalences remain valid.

```text
FDC => S-tau => SNC => C
BC => PIC => C
FDC => WTC => C and GSC
WTC <=> CWSC; WTC <=> QGC over a fixed field
WTC => Enomoto Conjecture 4.11 <=> exact IGWTC => ordinary IGWTC => C
DDLC => BigFDC => FDC
```

Here S-tau is the self-orthogonal tau-tilting conjecture. Each arrow retains
its catalog scope. In particular FDC=>S-tau=>SNC holds over each fixed
artinian base (69, 74); the square-zero-annihilator restriction of S-tau
is equivalent to SNC (74). The quantitative Yamagata formulations are
equivalent to uniform finite-initial-range TC1, TC2 and ARC over each
fixed field, and imply C (65); no reverse from C is established.

The [quantitative cyclic transfer](notes/2026-09-18-214115-finite-tachikawa-transfer-and-doubled-first-obstruction.md)
also determines the first obstruction (90, proved/agent). If an
indecomposable nonprojective M satisfies Ext_A^{>0}(M,A)=0 and has its
first nonzero self-Ext in degree t, the constructed endomorphism algebra
has dominant dimension t+1 and its first nonzero Ext^i(DB,B) in degree
2t+2. Both are infinite when t is infinite. Additional cyclic corners
beyond three do not improve this degree. These refinements have not
been independently audited or certified as new in the literature.

Over each fixed field, C is also equivalent to the Chen--Xi conjecture
that derived equivalences preserve finiteness of dominant dimension,
to derived or tilting invariance of the truth of NC(A), and to every
infinite-dominant-dimension algebra being Morita (91, proved/literature).
The same audit gives GBC_all<=>C over each fixed field (12, proved/agent):
the three-fold endomorphism witness satisfies both the NC and TC1
antecedents. This does not turn the fixed-algebra GBC disjunction into
either separate reverse implication.

A [different endomorphism construction](notes/2026-09-18-215655-gendo-symmetric-hosts-for-finitistic-wakamatsu-and-symmetry.md)
now transfers unrestricted modules: B(A)=End_{T(A)}(T(A) direct_sum A),
with A inflated from the quotient, is gendo-symmetric and admits an exact
fully faithful embedding preserving projective dimensions. Each of FDC,
BigFDC, WTC, BC, PIC and GSC retains its own universal strength on these
hosts (92, proved/agent). Wakamatsu modules retain their projective
dimension, rank defect and failure of finite tilting termination.
The [sharper composite construction](notes/2026-09-18-221345-dominant-dimension-two-hosts-with-fixed-left-finitistic-dimension.md)
retains FDC_R, BigFDC_R, WTC_R, BC_R and PIC_R at full universal
strength on connected gendo-symmetric algebras with dominant dimension
and both left finitistic dimensions exactly 2. Both self-injective
dimensions are infinite, and the center is local with radical cube zero
and one-dimensional radical square. Right finite projective dimensions
are unbounded across this class. GSC already holds on these sharper
hosts; its broader reduction uses separately checked dimension bounds.
No new implication among these conjectures follows merely from their
common restriction, and SNC's degree-zero vanishing does not survive.

Universal BC also implies the finite-cogenerator version of PIC:
an extension- and summand-closed category with an Ext-progenerator P
and enough Ext-injectives has a finite Ext-injective cogenerator I with
|I|=|P|, without functorial finiteness (19). The stronger bound on all
relative injectives, even without enough injectives, is equivalent to BC;
see the [exact-category transfer](notes/2026-09-17-141951-boundedness-controls-relative-injectives-without-a-cogenerator.md).
FDC implies this existence and equality when one relative injective
coresolution of P has terms of finite intrinsic projective dimension
(2). Under C, finite-cogenerator existence is equivalent to finite
support of one such coresolution, without a pd hypothesis (19).
The [support and dimension-growth proof](notes/2026-09-17-143300-finite-support-coresolutions-and-finitistic-dimension.md)
leaves PIC=>unrestricted finite-cogenerator existence open.

Universal weak Gorenstein symmetry is now refuted at `proved/agent`
evidence level by the 29-dimensional rational algebra in
[`weak-gorenstein-symmetry-counterexample:12`](../weak-gorenstein-symmetry-counterexample/CLAIMS.md#12-a-twenty-nine-dimensional-rational-counterexample-to-weak-gorenstein-symmetry).
The proof has not been independently audited or owner-checked.
The implication `WGSC(A)=>GSC(A)` in claim 29 remains valid; both
regular injective dimensions of the counterexample are infinite.
It also answers Ringel--Zhang's CM-finite and CM-free questions 9.2
negatively. The [consequence proof](../weak-gorenstein-symmetry-counterexample/notes/2026-09-25-160727-consequences-of-the-rational-counterexample.md)
gives little finitistic dimensions 1 on the left and 0 on the right,
and verifies strong Nakayama and Wakamatsu tilting on both sides.

Further equivalence families are navigation targets, not resolutions:

- C is equivalent to the tilting-complement conjecture and the completable,
  projective-dimension-at-most-one and projective-dimension-zero restrictions
  of WTC (82). Over each fixed field, silting-completable WTC and
  maximality of finite-pd Wakamatsu modules among perfect presilting
  objects also characterize C (82). Ext antisymmetry on Wakamatsu
  tilting modules and absence of proper Wakamatsu enlargements also
  characterize C (86).
- Over a fixed field, C and GSC together are equivalent to the injective,
  cotilting-completable and injective-dimension-at-most-one restrictions of
  WTC. The already-cotilting restriction is equivalent to GSC (83).
- The finite-cycle and endomorphism-algebra-Morita-return restrictions of WTC
  are equivalent to GSC over a fixed artinian base, retaining finite right
  projective dimension (63). VGDer is equivalent to GSC (62).
- Over a fixed field, self-orthogonal infinite-dominant-dimension and restricted
  IDPD formulations characterize C (84). Universal symmetry reductions
  for dimension conjectures (46) and WTC (85) retain their recorded scopes.
- On Artin algebras with id(A_A)<=1, fixed ARC, BC, PIC and MSOC are
  equivalent; they make every self-orthogonal module have pd<=1 and every
  Wakamatsu tilting module 1-tilting (22). The opposite regular id<=1
  bound is already unconditional (gorenstein-symmetry-proof:1).
  Universally the BC/PIC restrictions to this class, and IGSO/IGWTC on
  Iwanaga--Gorenstein algebras of dimension <=1, all have strength C.
  The [one-syzygy proof](notes/2026-09-17-145151-arc-boundedness-and-symmetry-in-self-injective-dimension-one.md)
  has constructing-agent status only. Its self-orthogonality conclusion
  fails in dimension two by the existing example in 78.
- Finite-pd PIC implies PIC whenever either regular injective dimension
  is finite; the pd<=d version controls regular id<=d (20).
  WTC restricted to modules of both finite pd and finite id implies
  IGWTC. IGWTC is equivalent to Gorensteinness, or to finite left
  findim, of End_A(T) for all Wakamatsu T over Gorenstein A (20).
  The [endomorphism transfer](notes/2026-09-17-150912-finite-regular-injective-dimension-and-wakamatsu-rank-transfer.md)
  is proved/agent and leaves C=>PIC in dimension two open.
- For Hom-finite idempotent-complete exact R-categories with finite
  projective generator P and injective cogenerator I, exact ARC, TC1,
  TC2, NC, GNC and MSOC have universal strength C (87). In particular,
  Ext_E^{>0}(I,P)=0 forces E Frobenius under C. Ordinary universal
  TC1=>TC2 is now established separately by 90 and 27.
  Exact FDC, SNC, BC and PIC retain their ordinary
  universal strengths; exact GSC has strength WTC (the last is known).
  The [exact-category comparison](notes/2026-09-17-154243-exact-category-nakayama-tachikawa-and-dimension-counterparts.md)
  supplies the formulations and proofs, with constructing-agent status.
- Exact object WTC and object PIC retain ordinary WTC/PIC strength,
  with P alone sufficient (87). Structural PIC |P|=|I| is distinct
  at fixed E. Intrinsic finite findim implies WTC within the same E.
  If pd_E I is finite, finite findim, WTC(E) and finite id_E P are
  equivalent, with equal finitistic dimensions and |P|=|I| (88).
  Thus WTC equals exact FDC restricted to finite-pd injective cogenerators.
  The [bounded comparison](notes/2026-09-17-161628-exact-wakamatsu-rank-and-finitistic-dimension-transfer.md)
  also identifies pd<=d PIC with rank assertions on categories having
  pd_E I<=d or id_E P<=d, and proves the corresponding WTC transfer.
  These results are proved/agent, with literature antecedents identified.
- Exact IGWTC, requiring both pd_E I and id_E P finite, is equivalent
  to Enomoto's Conjecture 4.11 (89). The equivalence preserves bounds: pd_E I
  and id_E P at most d correspond to pd U<=d on the already-tilting
  input in that conjecture. Bounds zero and one have strength C. The
  [proof](notes/2026-09-17-163256-exact-gorenstein-wakamatsu-is-tilt-up.md)
  uses X_U for the reverse transfer and has proved/agent status.

The [proof and attribution audit](notes/2026-09-17-170454-exact-comparison-proof-and-attribution-audit.md)
rechecked 87--89 as a constructing-agent rederivation, not independent
verification; novelty of exact TC1, the bounded package and the
Conjecture 4.11 equivalence is uncertified.

## Durable claims

[CLAIMS.md](CLAIMS.md) holds the current statements. Claims 1--70 are the
July 2026 literature map and its corrections. Claims 71 onward are later network
edges and node resolutions (FAC, IGSO, Guo's conjectures, the
missing-implication results of September 13--18). The
[full map](MAP.md) is the navigation view. Older numbering is in the
[split note](notes/2026-10-07-075440-thread-split.md); earlier displaced
detail is in the [2026-09-17 catalog exposition](notes/2026-09-17-131730-catalog-exposition-before-compaction.md).

## Current opportunities

After the external refutations, implications with a false universal
antecedent are vacuous at unrestricted Artin-algebra scope and over the
refuted fields. The previously recorded gaps below now concern constructive
transfers, fixed-algebra statements, or uniform fixed-field schemata outside
that scope; they are not unresolved global truth values. This factual
change does not alter the owner's standing research direction.

[Fixed-category separations](notes/2026-12-31-194631-fixed-exact-separations-and-tilting-in-every-degree.md) (Claim 98, proved/agent). Over every field an exact category with finite P and I has ARC, BC and finite pd for each object, yet its findim is infinite and WTC and both forms of PIC fail. Its opposite has findim zero and WTC, with BC and both counts false. On a fixed ordinary algebra FDC and WTC together do not imply PIC or BC. Even in finite global dimension PIC does not imply BC.

[Bounded reverse](notes/2026-12-31-194758-ordinary-gorenstein-hosts-and-pointwise-finite-pd.md) (Claim 99, proved/agent). The reverse from ordinary IGWTC holds if a finite chain of classical tilting modules returns from End(I) to End(P), with the bound including their projective dimensions. This includes Morita-equivalent endomorphism rings at no extra cost. In Claim 88 one may require all objects to have finite pd in the WTC and structural PIC comparisons with pd I bounded.

The unrestricted constructive reverse from ordinary IGWTC to exact IGWTC (Enomoto's Conjecture 4.11) and its comparison with ordinary WTC remain open. The dimension-two restriction has no reduction to C here. The fixed examples do not give universal transfers. Without finite P even a Hom-finite abelian category can fail exact FDC by the symbolic finite-support example in Claim 88.

The previous attack on C=>PIC restricted to finite projective
dimension remains open. The [bounded-pd investigation](notes/2026-09-17-134846-finite-pd-pic-quasigenerator-rank-and-the-degree-two-gap.md)
identifies the pd<=0 and pd<=1 restrictions with C and gives the equivalent
finite-coresolution rank test. The pd<=2 case and the unrestricted finite-pd
implication remain open; numerical Euler and low-self-Ext routes did not close them.
The [silting-completion reduction](notes/2026-09-17-140227-wakamatsu-silting-completions-reduce-to-module-completions.md)
proves that a finite-pd Wakamatsu module has a silting-complex completion
exactly when it has a tilting-module completion (82, proved/agent).
Completion existence remains missing in the pd<=2 case.

The current PIC/BC investigation has [restricted equivalences and exact
rank-defect transport](notes/2026-09-17-133601-pic-bc-rank-transfer-and-restricted-equivalences.md): their self-injective restrictions have
strength C, while their restrictions to connected right-Kasch algebras or
findim_L=0 retain their full universal strength (19, 85). No new
unrestricted reverse between BC, PIC and C is proved. The completion
route cannot assume every self-orthogonal module has a Wakamatsu completion.

Search for missing universal implications across the existing map. Candidate
boundaries include SNC=>unrestricted S-tau, WTC=>S-tau,
and WTC versus FDC. The stronger arrows from C to PIC, FDC or WTC
and (C and GSC)=>WTC remain open. For C=>SNC and WTC=>SNC the
remaining scope is arbitrary Artin bases (claim 97). These are
nonexhaustive possibilities, not an ordered queue.

Reusable mechanisms and current gaps:

- Four-corner transfer proves ARC=>MSOC and transports mixed and regular Ext
  (86). Its self-injective-dimension formulas and the finite-cycle transfer
  (63) give restrictions of WTC; a general return chain is missing.
- The SNC transpose has projective dimension one, but needs tau-rigidity for
  self-orthogonality and has a nonzero first coresolution defect. Whole
  annihilator vanishing does not imply layerwise vanishing; the two-term
  silting route lacks all-degree ordinary Ext transport.
  See the [transpose obstruction](notes/2026-09-16-193937-snc-wakamatsu-transpose-obstruction.md)
  and [map pivot](notes/2026-09-17-124520-wakamatsu-ext-antisymmetry-and-the-map-pivot.md).
- The (C and GSC)=>WTC route still lacks control of low positive self-Ext
  (`classical-conjecture-campaign:32--35`). A general tilting completion cannot be assumed. The source
  comparison for the restricted statements in 82 is already recorded.
- Symmetric transport (`classical-conjecture-campaign:56`) needs all mixed Tor vanishings; square-zero
  Yoneda multiplication does not mean the Ext groups vanish. This
  two-fold/symmetric obstruction does not apply to the three-fold
  TC1=>ARC construction (90). Grading and
  Rees transfers (`classical-conjecture-campaign:19,40--41`) are not automatic Ext-preserving functors.
- Brick transport (`classical-conjecture-campaign:62`) still needs a uniform finitistic bound. Finite DDLC
  gluing and endomorphism constructions (`classical-conjecture-campaign:63,65,72,73`) describe closed
  classes, not a universal reduction. The derived diagonal GP route (`classical-conjecture-campaign:74`)
  remains open in general.

The historical literature census and stopped-campaign allocations are in
linked records; they do not create a new search queue.


## Corrections and durable obstructions

- The old fixed CoGorConv=>AGC arrow is withdrawn (52). Under the
  Auslander condition, either finite-module Co-Gorenstein property is
  already equivalent to Iwanaga--Gorensteinness; the printed passage
  in Beligiannis Corollary 6.21(1) has the same missing Ext-vanishing
  step as the related lemma audit. The
  [transpose witness and source correction](../finite-stage-auslander-gorenstein-proof/notes/2026-09-25-224115-co-gorenstein-gap-and-transpose-witness.md)
  preserve the valid CoGSym=>GSC arrow.
- Fixed WTC_L gives GNC_R and only one oriented half of GSC (3).
  FDC_L=>SNC_R is cross-side (25), and one-sided FDC does not give full
  GSC (50). Happel's GNC_D is GNC_L(A^op) (1).
- GBC is equivalent to the disjunction NC or TC1 (12); it does not imply
  each separately by that fixed-algebra disjunction. Universally over a
  fixed field, it is now equivalent to C by the three-fold witness.
  Numerical/eventual GARC is distinct from ARC.
  Ordinary Ext is not singular self-Hom, and the Wakamatsu Ext relation
  need not be transitive.
- General numerical GARC (17), AC/UAC (33), finite phi/psi dimension (39),
  FDC1 (40), DLC/SubDDLC (42), SS (43), HC/Han (44), finite-module
  CoGSym/CoGorConv (59), RankWT/SFC (67, 77), SPC (68), FAC (73)
  and IGSO (78) are refuted at their catalog scopes. Conditional arrows
  from these predicates remain meaningful. The arbitrary-module
  Co-Gorenstein questions are distinct from the finite-module refutations.
- Han's refutation does not decide tauHan (48); a zero target of a
  surjection does not force a zero source. S-tau counterexamples would
  force infinite little finitistic dimension (69).
- Hereditary completion is proved in the permitted algebraically closed
  scope (79); universal liftability is refuted (80). Both are excluded
  from fresh allocation there. Unrestricted derived telescope is already
  refuted; the stable/localizing question is distinct (`classical-conjecture-campaign:68`).
- The unpublished Gao--Koenig SNC-prime tuple and informal depth-Yamagata
  assertions are not graph nodes. Withdrawn arXiv:1309.0304v4 is not
  admissible evidence. The [full map](MAP.md) retains cross-thread
  refutations of periodicity and uniform relative finitistic dimension.


## FD Atlas crosswalk

The [`fd-atlas-problem-resolution` thread](../fd-atlas-problem-resolution/LEDGER.md)
owns the frozen December 2023 Atlas statements, current statuses, and
literature dossiers.  Its [`QUESTIONS.md`](../fd-atlas-problem-resolution/QUESTIONS.md)
defines the immutable `FDA23` coordinates, its
[`STATUS.md`](../fd-atlas-problem-resolution/STATUS.md) gives their current
assessments, and its
[`RELATIONS.md`](../fd-atlas-problem-resolution/RELATIONS.md) gives the
Atlas-facing relation view.  This thread remains canonical for the exact
implication claims and their evidence.

The overlap is organized as follows.  The claim coordinates are the principal
entries in [`CLAIMS.md`](CLAIMS.md), not an exhaustive replacement for the
per-question bibliography.

| Frozen Atlas coordinates | Shared subject | Principal implication claims |
|---|---|---|
| `FDA23-017` | Periodicity | `49` |
| `FDA23-018` | Gorenstein symmetry | `3`, `22` (known unconditional dimension-one scope), `29`, `50`, `52`, `62`--`63`; exact counterpart at `87` |
| `FDA23-028` | Cartan determinant | `45` |
| `FDA23-029`--`FDA23-030` | Finitistic dimension and left--right symmetry | `1`--`3`, `13`, `16`, `25`, `38`, `40`--`42`, `46`, `50`--`51`, `55`; exact FDC at `87`--`88` |
| `FDA23-031`--`FDA23-035` | Nakayama, generalized Nakayama, and strong Nakayama | `1`, `3`--`4`, `7`--`9`, `12`, `24`--`27`, `51`, `64`--`65`; exact counterparts at `87`; TC1 and derived equivalences at `90`--`91`; fixed-field SNC at `97` |
| `FDA23-036`--`FDA23-038` | No-loop hierarchy, both failed converses and GARC | `36`–`37`, `93`, `96` |
| `FDA23-048`--`FDA23-058` | Selforthogonality, Tachikawa, tilting complements, and Wakamatsu tilting | `2`--`11`, `14`, `19`--`28` (including dimension-one equivalences at `22`), `31`--`32`, `54`, `58`, `67`; exact counterparts at `87`--`88`; TC1 and tilting invariance at `90`--`91`; SNC to ARC witnesses at `97` |

When an implication claim is strengthened or renumbered, maintain this
crosswalk and the reciprocal Atlas relation link in the same checkpoint.


Other navigation: [Enomoto questions](../enomoto-questions/LEDGER.md),
[historical five-source census](notes/2026-09-11-202815-five-source-working-pool-census.md).
