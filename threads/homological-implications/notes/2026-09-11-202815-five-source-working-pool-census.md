# Census of the five-source working pool

Date: 2026-09-11T20:28:15+09:00
Agent: /root
Status column added: 2026-09-11T20:32:53+09:00
Implication columns added: 2026-09-11T20:43:40+09:00
Evidence: repository census; no mathematical status upgrade

This is an itemized count of the historical working pool for a reader familiar
with the five source collections. It counts problem entries, including those
now resolved, excluded, parked, or assigned elsewhere. It does not count papers,
proof claims, attempts, or successful campaign allocations.

## Totals

| Collection | Entries | Status | Basis |
|---|---:|---|---|
| FD Atlas | 70 | Mixed; [item statuses](../../fd-atlas-problem-resolution/STATUS.md) | [Frozen catalog](../../fd-atlas-problem-resolution/QUESTIONS.md) |
| ARS book | 24 | Mixed; [item statuses](../../auslander-reiten-smalo-book-problems/STATUS.md) | [13 conjectures and 11 problems](../../auslander-reiten-smalo-book-problems/QUESTIONS.md) |
| Auslander papers | 70 | Mixed; [item statuses](../../auslander-questions/STATUS.md) | [Question catalog](../../auslander-questions/QUESTIONS.md) |
| Homological implications | 101 | 32 refuted; other statuses below | Itemization below |
| Brick-related questions | 50 | 18 refuted; other statuses below | Itemization below |
| Sum before cross-collection deduplication | 315 | Includes resolved and uncertified entries | 70 + 24 + 70 + 101 + 50 |

The sum is not the number of distinct mathematical problems in the union.
For example, Cartan determinant occurs in the Atlas, ARS and homological
collections; the two Auslander–Reiten composition-factor questions occur
in both the Auslander and brick collections.

## Counting convention and coverage

A countable entry is an explicitly tracked conjecture or question, including a
historical named problem now known as a theorem, or an explicitly recorded
local problem. Separately posed statements are retained even if they have the
same universal strength or were answered by one construction. Aliases,
opposite-side copies, repeated source versions, and routine equivalent
reformulations are folded together. A multipart question stays together unless
its variants were explicitly tracked separately; this separates the ordinary-
and derived-equality alternatives in Guo's tensor question, for example.

The two new lists were assembled from the present-facing homological claim
catalog and implication map, its recorded adjacent-problem discussion and
subsequent problem-allocation notes, and the brick status/source overview with
its explicit links to the four-target and historical filtration campaigns.
A generic link to another catalog does not import that entire catalog.
Neither list is an inventory of every question in every referenced paper.
Questions first noticed while inspecting a source for this census are not
added. Background conjectures from other areas mentioned only as comparison
tests are also outside this count.

The brick list includes two explicitly local questions, marked below. The
homological list retains the two finite-module Co-Gorenstein formulations
alongside the two original arbitrary-module questions: the recorded source
correction shows that these are different assertions, not aliases.

These counts correct the earlier incomplete lower bound of 30 unresolved
homological statements. They do not assert that 101 homological entries, or
315 total entries, remain open or are available for allocation. In particular,
they do not broaden the current fixed-pool mandate. Guo's complement problem
and the rICE cokernel question remain historical entries with the previously
recorded selection-provenance restrictions. All owner exclusions and
concurrent assignments persist.

The linked records own exact hypotheses, source provenance and current
mathematical status. Older notes may have corrected status or implication
claims; a locator here identifies the problem, not an endorsement of every
historical assertion in that note. The status column transcribes the available repository evidence; it performs
no new proof or external publication-status audit.

## Compact status key

- **open**: recorded as unresolved; this does not exclude known special cases.
- **partial/A** or **partial/L**: only a proper scope or part is settled;
  the full entry remains unresolved.
- **proved/A** = **proved/agent**; **proved/L** = **proved/literature**.
  For an existence or classification question, this means the recorded
  affirmative answer or classification. Parentheses preserve a field limit.
- **refuted/A** or **refuted/L**: refuted, with agent-proof or literature
  evidence respectively. A single admissible counterexample refutes a
  universal assertion. The tag does not claim publication novelty.
- **answered no/A**: a question has an agent-proved negative answer.
- **unverified**: a historical question is recorded, but its present status
  is not certified by the linked records. This is not an assertion of openness.

Agent evidence is not owner-checked. These are mathematical statuses, not
allocation permissions: parked problems and targets assigned elsewhere retain
those restrictions. A field-qualified proof does not settle a broader
arbitrary-field formulation. In particular, the no-loop rows retain their
recorded elementary scope, Keller retains its split-basic scope, and the
hereditary-completion result retains its algebraically closed scope.

## Reading the implication columns

Fix an algebraically closed field k. Unless a row says otherwise, an arrow
compares assertions for **all finite-dimensional k-algebras**: P ⇒ Q means
that proving P throughout this class would prove Q throughout this class.
The argument may change the algebra. Fixed-algebra and module-side details
stay in the linked evidence. The status column retains its recorded source
scope; the arrows compare the restrictions to this common field setting.

**H1–H101** name the homological rows and **B1–B50** the brick rows.
**⇔** marks a recorded equivalence. **with Hn** means an additional required
hypothesis, and **self-inj.** or **symmetric** restricts that particular
arrow to the indicated algebra class. A dash means no link is recorded in
this compact selection, not independence. Follow chains for further
consequences; the table does not list their full transitive closure.

The arrows remain meaningful when a conjecture has been refuted: a
counterexample to the target obstructs its antecedent, not conversely.
Only structural implications with the evidence listed below are included.
No arrows are inferred merely from a shared example, simultaneous truth
on a special class, or the fact that an antecedent is already false.

## Homological implications: 101 entries

| ID | Problem | Status | Implies | Implied by | Prior record |
|---|---|---|---|---|---|
| <a id="h1"></a>H1 | Little finitistic dimension (FDC) | open | [H32](#h32); ⇔ [H36](#h36); ⇔ [H52](#h52); [H56](#h56); [H62](#h62); [H80](#h80); [H2](#h2) (with [H45](#h45)) | [H2](#h2); [H25](#h25); ⇔ [H36](#h36); [H41](#h41); ⇔ [H52](#h52) | [Recorded problem](2026-09-08-164107-classical-homological-conjectures-status-and-focus.md) |
| <a id="h2"></a>H2 | Big finitistic dimension | open | [H1](#h1) | [H1](#h1) + [H45](#h45); [H22](#h22); [H48](#h48) | [Recorded problem](2026-09-08-164107-classical-homological-conjectures-status-and-focus.md) |
| <a id="h3"></a>H3 | Auslander–Reiten (ARC) | open | ⇔ [H6](#h6); [H11](#h11); [H24](#h24); ⇔ [H27](#h27) | ⇔ [H6](#h6); [H23](#h23); ⇔ [H27](#h27); [H99](#h99) | [Recorded problem](2026-09-08-164107-classical-homological-conjectures-status-and-focus.md) |
| <a id="h4"></a>H4 | Gorenstein symmetry (GSC) | open | ⇔ [H65](#h65) | [H8](#h8); [H33](#h33); [H59](#h59); ⇔ [H65](#h65) | [Recorded problem](2026-09-08-164107-classical-homological-conjectures-status-and-focus.md) |
| <a id="h5"></a>H5 | Nakayama (NC) | open | ⇔ [H12](#h12); ⇔ [H13](#h13); [H19](#h19) | ⇔ [H12](#h12); ⇔ [H13](#h13); [H17](#h17); [H56](#h56); [H67](#h67) | [Recorded problem](2026-09-08-164107-classical-homological-conjectures-status-and-focus.md) |
| <a id="h6"></a>H6 | Generalized Nakayama (GNC) | open | ⇔ [H3](#h3); ⇔ [H13](#h13); [H17](#h17); ⇔ [H66](#h66) | ⇔ [H3](#h3); [H10](#h10); ⇔ [H13](#h13); [H16](#h16); ⇔ [H66](#h66); [H81](#h81) | [Recorded problem](2026-09-08-164107-classical-homological-conjectures-status-and-focus.md) |
| <a id="h7"></a>H7 | Strong Nakayama / Nunke (SNC) | open | [H66](#h66) | [H62](#h62); [H80](#h80) | [Recorded problem](2026-09-08-164107-classical-homological-conjectures-status-and-focus.md) |
| <a id="h8"></a>H8 | Wakamatsu tilting (WTC) | open | [H4](#h4); [H16](#h16); ⇔ [H18](#h18); [H28](#h28); ⇔ [H32](#h32); ⇔ [H35](#h35); [H89](#h89) (with [H31](#h31)) | [H10](#h10) + [H89](#h89); [H15](#h15); ⇔ [H18](#h18); ⇔ [H32](#h32); ⇔ [H35](#h35) | [Recorded problem](2026-09-08-164107-classical-homological-conjectures-status-and-focus.md) |
| <a id="h9"></a>H9 | Boundedness (BC) | open | [H10](#h10); [H26](#h26); [H88](#h88) | — | [Recorded problem](2026-09-08-164107-classical-homological-conjectures-status-and-focus.md) |
| <a id="h10"></a>H10 | Proj=Inj (PIC) | open | [H6](#h6); [H8](#h8) (with [H89](#h89)) | [H9](#h9) | [Recorded problem](2026-09-08-164107-classical-homological-conjectures-status-and-focus.md) |
| <a id="h11"></a>H11 | Tachikawa I | open | [H19](#h19) | [H3](#h3); [H57](#h57) | [Recorded problem](2026-09-08-164107-classical-homological-conjectures-status-and-focus.md) |
| <a id="h12"></a>H12 | Tachikawa II | open | ⇔ [H5](#h5) | ⇔ [H5](#h5); [H30](#h30) | [Recorded problem](2026-09-08-164107-classical-homological-conjectures-status-and-focus.md) |
| <a id="h13"></a>H13 | Auslander–Gorenstein (AGC) | open | ⇔ [H5](#h5); ⇔ [H6](#h6) | ⇔ [H5](#h5); ⇔ [H6](#h6); [H60](#h60); [H64](#h64) | [Recorded problem](2026-09-08-164107-classical-homological-conjectures-status-and-focus.md) |
| <a id="h14"></a>H14 | Cartan determinant (CDC) | open | — | — | [Recorded problem](2026-09-08-164107-classical-homological-conjectures-status-and-focus.md) |
| <a id="h15"></a>H15 | Generalized Auslander–Reiten (GARC) | refuted/L | [H8](#h8); [H38](#h38) (self-inj.) | [H34](#h34) | [Refutation: Claim 17](../CLAIMS.md) |
| <a id="h16"></a>H16 | Finiteness of almost-complete tilting complements | open | [H6](#h6) | [H8](#h8) | [Claim 8](../CLAIMS.md) |
| <a id="h17"></a>H17 | Kvamme–Marczinzik Co-Gorenstein conjecture (extension-closed syzygies) | open | [H5](#h5) | [H6](#h6) | [Claim 9](../CLAIMS.md) |
| <a id="h18"></a>H18 | Quasi-generator conjecture | open | ⇔ [H8](#h8) | ⇔ [H8](#h8) | [Claim 10](../CLAIMS.md) |
| <a id="h19"></a>H19 | Gorenstein bimodule conjecture | open | ⇔ [H20](#h20) | [H5](#h5); [H11](#h11); ⇔ [H20](#h20) | [Claim 12](../CLAIMS.md) |
| <a id="h20"></a>H20 | All-degree torsion-free Auslander–Reiten sequence conjecture | open | ⇔ [H19](#h19) | ⇔ [H19](#h19) | [Claim 12](../CLAIMS.md) |
| <a id="h21"></a>H21 | Injectives generate the unbounded derived category | open | [H22](#h22) | — | [Claim 13](../CLAIMS.md) |
| <a id="h22"></a>H22 | Projectives cogenerate the unbounded derived category | open | [H2](#h2) | [H21](#h21) | [Claim 13](../CLAIMS.md) |
| <a id="h23"></a>H23 | Singular Presilting Conjecture | refuted/L | [H3](#h3) | — | [Refutation: Claim 68](../CLAIMS.md) |
| <a id="h24"></a>H24 | Gorenstein-projective self-orthogonality conjecture | open | — | [H3](#h3) | [Claim 14](../CLAIMS.md) |
| <a id="h25"></a>H25 | Finitistic Auslander Conjecture | refuted/A | [H1](#h1) | — | [Refutation: Claim 135](../CLAIMS.md) |
| <a id="h26"></a>H26 | Maximal self-orthogonal conjecture (MSOC) | open | [H27](#h27) | [H9](#h9) | [Claim 19](../CLAIMS.md) |
| <a id="h27"></a>H27 | Weak maximal self-orthogonal conjecture (wMSOC) | open | ⇔ [H3](#h3) | ⇔ [H3](#h3); [H26](#h26) | [Claim 19](../CLAIMS.md) |
| <a id="h28"></a>H28 | Exact-category / Wakamatsu tilt-up conjecture | open | [H29](#h29) | [H8](#h8) | [Claim 20](../CLAIMS.md) |
| <a id="h29"></a>H29 | Wakamatsu tilting over Iwanaga–Gorenstein algebras (IGWTC) | open | — | [H28](#h28); [H30](#h30) | [Claim 20](../CLAIMS.md) |
| <a id="h30"></a>H30 | Iwanaga–Gorenstein self-orthogonality (IGSO) | refuted/A | [H12](#h12); [H29](#h29) | — | [Refutation: Claim 153](../CLAIMS.md) |
| <a id="h31"></a>H31 | Full-rank self-orthogonal Wakamatsu tilting (RankWT / SWC) | refuted/L | ⇔ [H61](#h61); [H89](#h89) (with [H8](#h8)) | ⇔ [H61](#h61) | [Refutation: Claim 67](../CLAIMS.md) |
| <a id="h32"></a>H32 | Compact Wakamatsu-silting conjecture | open | ⇔ [H8](#h8) | [H1](#h1); ⇔ [H8](#h8) | [Claim 28](../CLAIMS.md) |
| <a id="h33"></a>H33 | Weak Gorenstein symmetry | open | [H4](#h4) | — | [Claim 29](../CLAIMS.md) |
| <a id="h34"></a>H34 | Auslander's eventual-Ext conjecture (AC) | refuted/L | [H15](#h15) | — | [Claim 33](../CLAIMS.md) |
| <a id="h35"></a>H35 | Equivalent Wakamatsu Tilting Conjecture (EWTC) | open | ⇔ [H8](#h8) | ⇔ [H8](#h8) | [Claim 32](../CLAIMS.md) |
| <a id="h36"></a>H36 | Pointwise relative finitistic dimension (Rfindim) | open | ⇔ [H1](#h1) | ⇔ [H1](#h1); [H37](#h37) | [Claim 35](../CLAIMS.md) |
| <a id="h37"></a>H37 | Uniform relative finitistic dimension (Gfindim) | refuted/A | [H36](#h36) | — | [Refutation: Auslander Claim 2](../../auslander-questions/CLAIMS.md) |
| <a id="h38"></a>H38 | Extension / Extreme No Loop / Very Strong No Loop | open | [H39](#h39) | [H15](#h15) (self-inj.) | [Claim 36](../CLAIMS.md) |
| <a id="h39"></a>H39 | Strong No Loop | partial/L (elementary) | [H40](#h40) | [H38](#h38) | [Claim 36](../CLAIMS.md) |
| <a id="h40"></a>H40 | No Loop | partial/L (elementary) | — | [H39](#h39) | [Claim 36](../CLAIMS.md) |
| <a id="h41"></a>H41 | Finite Igusa–Todorov phi-dimension | refuted/L | [H1](#h1); ⇔ [H42](#h42) | ⇔ [H42](#h42) | [Claim 39](../CLAIMS.md) |
| <a id="h42"></a>H42 | Finite Igusa–Todorov psi-dimension | refuted/L | ⇔ [H41](#h41) | ⇔ [H41](#h41) | [Claim 39](../CLAIMS.md) |
| <a id="h43"></a>H43 | Left–right phi-dimension symmetry | refuted/L | — | — | [Claim 39](../CLAIMS.md) |
| <a id="h44"></a>H44 | Left–right psi-dimension symmetry | refuted/L | — | — | [Claim 39](../CLAIMS.md) |
| <a id="h45"></a>H45 | Historical first FDC: equality of big and little dimensions | refuted/L | [H2](#h2) (with [H1](#h1)) | — | [Claim 40](../CLAIMS.md) |
| <a id="h46"></a>H46 | Delooping finiteness (DLC) | refuted/L | [H47](#h47) | — | [Claim 42](../CLAIMS.md) |
| <a id="h47"></a>H47 | Sub-derived delooping finiteness | refuted/L | [H48](#h48) | [H46](#h46) | [Claim 42](../CLAIMS.md) |
| <a id="h48"></a>H48 | Derived delooping finiteness (DDLC) | open | [H2](#h2) | [H47](#h47) | [Claim 42](../CLAIMS.md) |
| <a id="h49"></a>H49 | Snashall–Solberg finite generation modulo nilpotents | refuted/L | — | — | [Claim 43](../CLAIMS.md) |
| <a id="h50"></a>H50 | Happel's Hochschild-cohomology vanishing conjecture | refuted/L | ⇔ [H51](#h51) (symmetric); [H53](#h53) | ⇔ [H51](#h51) (symmetric) | [Claim 44](../CLAIMS.md) |
| <a id="h51"></a>H51 | Han's Hochschild-homology vanishing conjecture | refuted/L | ⇔ [H50](#h50) (symmetric); [H54](#h54) | ⇔ [H50](#h50) (symmetric) | [Claim 44](../CLAIMS.md) |
| <a id="h52"></a>H52 | Happel's left–right finitistic-dimension question | open | ⇔ [H1](#h1) | ⇔ [H1](#h1) | [Claim 46](../CLAIMS.md) |
| <a id="h53"></a>H53 | Tau-Hochschild Happel question | open | — | [H50](#h50) | [Claim 48](../CLAIMS.md) |
| <a id="h54"></a>H54 | Tau-Hochschild Han conjecture | open | — | [H51](#h51) | [Claim 48](../CLAIMS.md) |
| <a id="h55"></a>H55 | Periodicity: periodic simples force a periodic algebra | refuted/A | [H90](#h90) | — | [Refutation: Periodicity Claim 7](../../periodicity-conjecture-proof/CLAIMS.md) |
| <a id="h56"></a>H56 | Infinite dominant dimension versus projective dimension (IDPD) | open | [H5](#h5); [H57](#h57) | [H1](#h1) | [Claim 51](../CLAIMS.md) |
| <a id="h57"></a>H57 | Semi-Gorenstein-injective proper relative resolutions (SGIRes) | open | [H11](#h11) | [H56](#h56) | [Claim 51](../CLAIMS.md) |
| <a id="h58"></a>H58 | Finitistic dominant dimension is finite | refuted/L | — | — | [Claim 51](../CLAIMS.md) |
| <a id="h59"></a>H59 | Finite-module Co-Gorenstein symmetry | refuted/A | [H4](#h4) | — | [Refutation: Claim 59](../CLAIMS.md) |
| <a id="h60"></a>H60 | Finite-module bilateral Co-Gorenstein converse | refuted/L | [H13](#h13) | — | [Refutation: Claim 59](../CLAIMS.md) |
| <a id="h61"></a>H61 | Full-rank self-orthogonal faithfulness (SFC) | refuted/L | ⇔ [H31](#h31); [H62](#h62) | ⇔ [H31](#h31) | [Refutation: Claim 67](../CLAIMS.md) |
| <a id="h62"></a>H62 | Self-orthogonal tau-tilting (SτC) | open | [H7](#h7) | [H1](#h1); [H61](#h61) | [Claim 54](../CLAIMS.md) |
| <a id="h63"></a>H63 | Auslander–Reiten-map characterization | proved/L | — | — | [Claim 56](../CLAIMS.md) |
| <a id="h64"></a>H64 | Finite-stage Auslander–Gorenstein question (FSAGC) | open | [H13](#h13) | — | [Claim 57](../CLAIMS.md) |
| <a id="h65"></a>H65 | Derived equivalence to a virtually Gorenstein algebra (VGDer) | open | ⇔ [H4](#h4) | ⇔ [H4](#h4) | [Claim 62](../CLAIMS.md) |
| <a id="h66"></a>H66 | Idempotent Nakayama | open | ⇔ [H6](#h6) | ⇔ [H6](#h6); [H7](#h7) | [Claim 64](../CLAIMS.md) |
| <a id="h67"></a>H67 | Yamagata's uniform dominant-dimension conjecture | open | [H5](#h5) | — | [Claim 65](../CLAIMS.md) |
| <a id="h68"></a>H68 | Keller's singular Hochschild conjecture | partial/A (split basic) | — | — | [Claim 66](../CLAIMS.md) |
| <a id="h69"></a>H69 | Derived delooping equals opposite big finitistic dimension | refuted/A | — | — | [Claim 70](../CLAIMS.md) |
| <a id="h70"></a>H70 | Projectively Wakamatsu tilting versus AR tilting: existence of a strict example | proved/A | — | — | [Claim 72](../CLAIMS.md) |
| <a id="h71"></a>H71 | Tensor products preserve CM-freeness (Hu–Luo–Xiong–Zhou) | refuted/L | — | — | [Claim 146](../CLAIMS.md) |
| <a id="h72"></a>H72 | Li Conjecture 3.16: regular Ext and injective-resolution dimensions | refuted/A | — | — | [Claim 148](../CLAIMS.md) |
| <a id="h73"></a>H73 | Derived invariance of diagonal Gorenstein-projectivity | partial/A | — | — | [Claim 150](../CLAIMS.md) |
| <a id="h74"></a>H74 | Iyama–Yang Conjecture 6.2: Grothendieck-rank bound | refuted/A | [H99](#h99) | — | [Claim 151](../CLAIMS.md) |
| <a id="h75"></a>H75 | Hanihara–Iyama hereditary-completion characterization | proved/A (alg. closed) | — | — | [Claim 154](../CLAIMS.md) |
| <a id="h76"></a>H76 | Hanihara–Iyama universal silting liftability | refuted/A | — | — | [Claim 156](../CLAIMS.md) |
| <a id="h77"></a>H77 | Guo Conjecture 7.10: number of higher cluster complements | refuted/A | — | — | [Claim 157](../CLAIMS.md) |
| <a id="h78"></a>H78 | Tomonaga: d-silting over d-representation-infinite algebras | partial/A | — | — | [Claim 158](../CLAIMS.md) |
| <a id="h79"></a>H79 | Hanihara–Iyama constant cluster-summand count | partial/A | — | — | [Claim 159](../CLAIMS.md) |
| <a id="h80"></a>H80 | Happel's bounded-derived perpendicular vanishing (VC) | open | [H7](#h7) | [H1](#h1) | [Claim 1](../CLAIMS.md) |
| <a id="h81"></a>H81 | Happel's thick-subcategory Grothendieck-rank problem | refuted/A | [H6](#h6) | — | [Rank counterexample: Claim 151](../CLAIMS.md) |
| <a id="h82"></a>H82 | Chen / Beligiannis Problem A: CM-finiteness versus decomposition of arbitrary Gorenstein-projectives | unverified | ⇔ [H83](#h83) | ⇔ [H83](#h83) | [Expanded map §19](2026-07-21-040114-expanded-map-and-source-audit.md) |
| <a id="h83"></a>H83 | Chen / Beligiannis CM-type Problem B: CM-finite implies virtually Gorenstein | unverified | ⇔ [H82](#h82); [H84](#h84) | ⇔ [H82](#h82) | [Expanded map §19](2026-07-21-040114-expanded-map-and-source-audit.md) |
| <a id="h84"></a>H84 | Chen / Beligiannis CM-type Problem C: CM-free and arbitrary Gorenstein-projectives | unverified | — | [H83](#h83) | [Expanded map §19](2026-07-21-040114-expanded-map-and-source-audit.md) |
| <a id="h85"></a>H85 | Beligiannis–Reiten: vanishing K0 of the Wakamatsu complementary category | unverified | — | — | [Expanded map §19](2026-07-21-040114-expanded-map-and-source-audit.md) |
| <a id="h86"></a>H86 | Beligiannis–Reiten: full-rank finite-pd Wakamatsu tilting is tilting | unverified | — | — | [Expanded map §19](2026-07-21-040114-expanded-map-and-source-audit.md) |
| <a id="h87"></a>H87 | Injective dimension of the radical equals global dimension | proved/L | — | — | [Expanded map §27](2026-07-21-040114-expanded-map-and-source-audit.md) |
| <a id="h88"></a>H88 | Finite-projective-dimension boundedness (FBC) | open | — | [H9](#h9) | [Expanded map §28](2026-07-21-040114-expanded-map-and-source-audit.md) |
| <a id="h89"></a>H89 | Full-rank finite-pd self-orthogonal modules are tilting (PEC) | refuted/L | [H8](#h8) (with [H10](#h10)) | [H31](#h31) + [H8](#h8) | [Refutation: Claim 67](../CLAIMS.md) |
| <a id="h90"></a>H90 | Herschend–Iyama: remove the fractional Calabi–Yau twist | open | — | [H55](#h55) | [Expanded map §32](2026-07-21-040114-expanded-map-and-source-audit.md) |
| <a id="h91"></a>H91 | Beligiannis's original arbitrary-module Co-Gorenstein symmetry | unverified | — | — | [Recorded problem](2026-09-06-220521-finite-co-gorenstein-asymmetry.md) |
| <a id="h92"></a>H92 | Beligiannis's original arbitrary-module bilateral Co-Gorenstein converse | unverified | — | — | [Recorded problem](2026-09-06-220521-finite-co-gorenstein-asymmetry.md) |
| <a id="h93"></a>H93 | Guo–Igusa: compare derived and sub-derived delooping (including higher-degree comparison) | partial/A | — | — | [Recorded problem](2026-09-07-214014-torsionless-tensor-factors.md) |
| <a id="h94"></a>H94 | Guo: tensor extension with ordinary-delooping equality in the second factor | open | — | — | [Recorded problem](2026-09-10-121718-iterated-approximations-and-the-ordinary-tensor-question.md) |
| <a id="h95"></a>H95 | Guo: tensor extension with derived-delooping equality in the second factor | refuted/A | — | — | [Recorded problem](2026-09-10-111437-a-counterexample-to-derived-delooping-tensor-additivity.md) |
| <a id="h96"></a>H96 | Guo: tensor extension for infinitely deloopable factors | proved/A | — | — | [Recorded problem](2026-09-07-084414-infinitely-deloopable-tensor-factors.md) |
| <a id="h97"></a>H97 | Guo: quiver-and-relation bounds on delooping gaps | partial/A | — | — | [Recorded problem](2026-09-08-094945-serial-delooping-gap-controlled-by-cycle.md) |
| <a id="h98"></a>H98 | Guo: arbitrarily large ordinary/derived delooping gaps for one-sided serial algebras | answered no/A | — | — | [Gap bound: Claim 75](../CLAIMS.md) |
| <a id="h99"></a>H99 | Iyama–Yang: no proper presilting enlargement of the projectives | open | [H3](#h3) | [H74](#h74) | [Recorded problem](2026-09-11-093952-quantum-rank-example-transfer-obstructions.md) |
| <a id="h100"></a>H100 | Beligiannis's broad finite-type torsion-pair telescope conjecture | refuted/A | — | — | [Recorded problem](2026-09-10-231305-compact-detection-of-hrs-aisles-and-the-telescope-scope.md) |
| <a id="h101"></a>H101 | Stable telescope for smashing localizing subcategories of stable module categories | partial/L | — | — | [Recorded problem](2026-09-11-095041-quantum-orbit-endomorphisms-and-nonclassical-conjectures.md) |

The first 14 entries are the classical core. Entries 15–79 are further
tracked conjectures and questions, and entries 80–101 recover the explicitly
recorded adjacent problems.

Nunke is folded into Strong Nakayama, SWC into RankWT, and Extreme/Very
Strong No Loop into Extension. The injective-cotilting complement
characterization is recorded under GNC, rather than added as another
independently posed question. UAC, SAC, finite-FED, the Auslander-condition
wrappers ACWG/ACFDC/ACBigFDC/ACOmegaCF/ACStab, and the generic symmetry or
zero-case constructions are not counted as extra problems solely because
they occur as graph predicates. The independently posed FDC symmetry
question and VGDer conjecture are retained. No finite computation,
auxiliary lemma, host-specific obstruction, or subclass closure adds an entry.

The two Beligiannis–Reiten Wakamatsu questions are separately identified
in the existing map. Their exact source passages are at lines 5300–5307 and
5347–5350 of the local derivative
Homological and Homotopical Aspects of Torsion Theories,
printed pages 76–77. The intervening general compact-generator problem is
not imported into the pool by this census.

## Brick-related questions: 50 entries

| ID | Problem | Status | Implies | Implied by | Prior record |
|---|---|---|---|---|---|
| <a id="b1"></a>B1 | First brick Brauer–Thrall | proved/L | — | — | [Source guide](../../brick-conjectures/SOURCES.md#mp-survey) |
| <a id="b2"></a>B2 | Second brick Brauer–Thrall | open | [B9](#b9); [B15](#b15); [B5](#b5) (with [B4](#b4)) | [B5](#b5); [B7](#b7) | [Source guide](../../brick-conjectures/SOURCES.md#mp-orth) |
| <a id="b3"></a>B3 | Uniqueness of the simple n-element semibrick forces brick-finiteness | open | — | — | [Source guide](../../brick-conjectures/SOURCES.md#mp-orth) |
| <a id="b4"></a>B4 | Chindris–Kinser–Weyman stable-brick conjecture | open | [B5](#b5) (with [B2](#b2)) | — | [Source guide](../../brick-conjectures/SOURCES.md#mp-orth) |
| <a id="b5"></a>B5 | Stable second brick Brauer–Thrall | open | [B2](#b2); [B8](#b8) | [B2](#b2) + [B4](#b4) | [Source guide](../../brick-conjectures/SOURCES.md#mp-orth) |
| <a id="b6"></a>B6 | Wang's critical-to-strict conjecture for one-point extensions | partial/A | — | — | [Source guide](../../brick-conjectures/SOURCES.md#wang-one-point) |
| <a id="b7"></a>B7 | Mousavand–Paquette generic-brick three-way conjecture | partial/A | [B2](#b2) | — | [Source guide](../../brick-conjectures/SOURCES.md#mp-generic) |
| <a id="b8"></a>B8 | Demonet's integral non-rigid g-vector conjecture | open | [B15](#b15) | [B5](#b5) | [Source guide](../../brick-conjectures/SOURCES.md#asai) |
| <a id="b9"></a>B9 | Almost all bricks rigid implies brick-finite | open | — | [B2](#b2) | [Source guide](../../brick-conjectures/SOURCES.md#mp-tau) |
| <a id="b10"></a>B10 | Almost all bricks tau-rigid implies brick-finite | proved/L | — | — | [Source guide](../../brick-conjectures/SOURCES.md#mp-tau) |
| <a id="b11"></a>B11 | Auslander–Reiten's local composition-factor question | refuted/A | — | — | [Status overview](../../brick-conjectures/STATUS.md#brick-brauer-thrall-and-neighboring-questions) |
| <a id="b12"></a>B12 | Auslander–Reiten's global composition-factor question | refuted/A | — | — | [Status overview](../../brick-conjectures/STATUS.md#brick-brauer-thrall-and-neighboring-questions) |
| <a id="b13"></a>B13 | Finiteness / size bounds for Ext-orthogonal rigid semibricks | refuted/A | — | — | [Source guide](../../brick-conjectures/SOURCES.md#mp-tau) |
| <a id="b14"></a>B14 | Explicit numerical test for brick-finiteness in algebra families | open | — | — | [Source guide](../../brick-conjectures/SOURCES.md#mp-generic) |
| <a id="b15"></a>B15 | Enomoto's infinite-semibrick conjecture | open | [B17](#b17) | [B2](#b2); [B8](#b8) | [Source guide](../../brick-conjectures/SOURCES.md#enomoto) |
| <a id="b16"></a>B16 | Asai's bicompact torsion-class conjecture | partial/A | — | — | [Source guide](../../brick-conjectures/SOURCES.md#asai) |
| <a id="b17"></a>B17 | Angeleri Hügel–Sentieri: all wide subcategories functorially finite implies brick-finite | open | — | [B15](#b15) | [Owning ledger](../../brick-semibrick-bicompact/LEDGER.md) |
| <a id="b18"></a>B18 | Sentieri's infinite-rank WD/WCD characterization | partial/A | — | — | [Status overview](../../brick-conjectures/STATUS.md#related-results-and-open-questions) |
| <a id="b19"></a>B19 | Enomoto's factorial-Schubert Conjecture A.8 | refuted/L | — | — | [Source guide](../../brick-conjectures/SOURCES.md#lry-schubert) |
| <a id="b20"></a>B20 | Enomoto's preprojective root-sum exact-sequence Conjecture 4.18 | refuted/A | — | — | [Source guide](../../brick-conjectures/SOURCES.md#enomoto-bruhat) |
| <a id="b21"></a>B21 | Enomoto's neighboring semibrick-pair Conjecture 4.19 | partial/L | — | — | [Source guide](../../brick-conjectures/SOURCES.md#enomoto-bruhat) |
| <a id="b22"></a>B22 | Ringel: finitely many brick-chain filtrations of a fixed module | proved/A | — | [B25](#b25) | [Status overview](../../brick-conjectures/STATUS.md#related-results-and-open-questions) |
| <a id="b23"></a>B23 | Pavón: finitely many torsion parts of a fixed module | proved/A | — | — | [Status overview](../../brick-conjectures/STATUS.md#related-results-and-open-questions) |
| <a id="b24"></a>B24 | Pavón: homogeneous transfinite filtrations imply torsion-simplicity | proved/A | — | — | [Source guide](../../brick-conjectures/SOURCES.md#pavon-torsion-simple) |
| <a id="b25"></a>B25 | Ringel: the factorial bound on brick-chain filtrations | refuted/A | [B22](#b22) | — | [Status overview](../../brick-conjectures/STATUS.md#related-results-and-open-questions) |
| <a id="b26"></a>B26 | Finite-type refinement of the factorial brick-chain bound (recorded local problem) | proved/A | — | — | [Status overview](../../brick-conjectures/STATUS.md#related-results-and-open-questions) |
| <a id="b27"></a>B27 | Hanson–Igusa: classify pairwise completion for tau-tilting finite gentle algebras | proved/A | — | — | [Source guide](../../brick-conjectures/SOURCES.md#hanson-igusa-gentle-completion) |
| <a id="b28"></a>B28 | Hanson–Igusa: pairwise completion for nonmonomial two-path algebras | refuted/A | — | — | [Source guide](../../brick-conjectures/SOURCES.md#hanson-igusa-two-path) |
| <a id="b29"></a>B29 | Hanson: injectivity of the interval-heart Hall morphism | refuted/A | — | — | [Source guide](../../brick-conjectures/SOURCES.md#hanson-hall-injectivity) |
| <a id="b30"></a>B30 | Barnard–Hanson: semibrick-pair completion detected by wide rank | refuted/A | — | — | [Status overview](../../brick-conjectures/STATUS.md#related-results-and-open-questions) |
| <a id="b31"></a>B31 | Treffinger: semibrick labels determine bounded torsion classes | proved/A | — | — | [Status overview](../../brick-conjectures/STATUS.md#related-results-and-open-questions) |
| <a id="b32"></a>B32 | Gorsky–Williams: equal brick sets determine maximal-green-sequence equivalence under JHP | proved/A | — | — | [Status overview](../../brick-conjectures/STATUS.md#related-results-and-open-questions) |
| <a id="b33"></a>B33 | Gorsky–Williams: comparison of maximal-green-sequence orders | refuted/A | — | — | [Status overview](../../brick-conjectures/STATUS.md#related-results-and-open-questions) |
| <a id="b34"></a>B34 | Uniform ambient brick finiteness for homogeneous categories Filt(B) (recorded local problem) | refuted/A | — | — | [Status overview](../../brick-conjectures/STATUS.md#related-results-and-open-questions) |
| <a id="b35"></a>B35 | Brick-directed algebras: uniqueness of the brick component in each dimension vector | partial/A | [B36](#b36) | — | [Source guide](../../brick-conjectures/SOURCES.md#aimp-brick-splitting) |
| <a id="b36"></a>B36 | Brick-directed algebras: a common containing semistability region | partial/A | — | [B35](#b35) | [Source guide](../../brick-conjectures/SOURCES.md#aimp-brick-splitting) |
| <a id="b37"></a>B37 | Enomoto: realizability of order-duals of finite wide lattices | refuted/A | — | — | [Source guide](../../brick-conjectures/SOURCES.md#enomoto-wide-dual) |
| <a id="b38"></a>B38 | Enomoto: finite wide lattices are strongly Sperner | partial/A | — | [B39](#b39) | [Source guide](../../brick-conjectures/SOURCES.md#enomoto-strong-sperner) |
| <a id="b39"></a>B39 | Enomoto: symmetric Boolean decompositions of finite wide lattices | partial/A | [B38](#b38) | — | [Source guide](../../brick-conjectures/SOURCES.md#enomoto-strong-sperner) |
| <a id="b40"></a>B40 | Aoki et al.: real-rootedness of finite wide-rank polynomials | refuted/A | — | — | [Source guide](../../brick-conjectures/SOURCES.md#enomoto-strong-sperner) |
| <a id="b41"></a>B41 | Kase: reconstruct classical tilting inside the support tau-tilting poset | refuted/A | — | — | [Source guide](../../brick-conjectures/SOURCES.md#kase-faithful-tilting-poset) |
| <a id="b42"></a>B42 | Enomoto: order-theoretic detection of faithful torsion classes | refuted/A | — | — | [Source guide](../../brick-conjectures/SOURCES.md#kase-faithful-tilting-poset) |
| <a id="b43"></a>B43 | Enomoto: order-theoretic detection of faithful functorially finite torsion classes | refuted/A | — | — | [Source guide](../../brick-conjectures/SOURCES.md#kase-faithful-tilting-poset) |
| <a id="b44"></a>B44 | Enomoto: order-theoretic detection of functorially finite torsion classes | open | — | — | [Recorded problem](../../brick-conjectures/notes/2026-09-11-105630-torsion-posets-do-not-detect-faithfulness.md) |
| <a id="b45"></a>B45 | Enomoto–Sakai: enough Ext-projectives gives finitely many indecomposable Ext-projectives | refuted/A | — | — | [Source guide](../../brick-conjectures/SOURCES.md#enomoto-sakai-ie-projectives) |
| <a id="b46"></a>B46 | Enomoto: existence of a wide category with enough but infinitely many indecomposable projectives | proved/A | — | — | [Recorded problem](../../brick-conjectures/notes/2026-09-11-132410-existing-answers-to-projective-and-hasse-questions.md) |
| <a id="b47"></a>B47 | Enomoto: regularity of finite torsion Hasse graphs | proved/L | — | — | [Recorded problem](../../brick-conjectures/notes/2026-09-11-132410-existing-answers-to-projective-and-hasse-questions.md) |
| <a id="b48"></a>B48 | Hafezi–Nasr-Isfahani–Wei: general cokernel equality for rICE-closed categories | refuted/A | — | — | [Source guide](../../brick-conjectures/SOURCES.md#hafezi-nasr-isfahani-wei-cokernel) |
| <a id="b49"></a>B49 | Configuration-space equality for finite representation type algebras | partial/A | — | — | [Source guide](../../brick-conjectures/SOURCES.md#configuration-space-equality) |
| <a id="b50"></a>B50 | Hanson–Igusa: 0-Hall picture-group conjecture | proved/A | — | — | [Source guide](../../brick-conjectures/SOURCES.md#hanson-hall-injectivity) |

The same-dimension infinite-semibrick formulation is folded into second
brick Brauer–Thrall. Enomoto's infinite-semibrick conjecture is different:
it imposes no common-dimension requirement. Asai's HRS-heart reformulation
is not an additional entry. The three faithfulness/classical-tilting
questions are retained separately because their sources pose different
reconstruction tasks, although one allocation answered them together.
The two brick-directed geometry questions are likewise distinct.

The count includes resolved historical questions and preprojective-specific
entries retained by the overview; their presence does not release the owner's
exclusion of preprojective-brick targets. The general combinatorial
gamma-realization, Gal and Charney–Davis comparisons made for a particular
wide-lattice example are background comparisons, not newly admitted brick
problems.

## Implication evidence

These locators support the displayed arrows, separately from the problem-status
locators in each row. Agent implications retain their recorded evidence grade.

| Displayed relation | Evidence |
|---|---|
| [H21](#h21) → [H22](#h22) → [H2](#h2) → [H1](#h1) | [Homological Claim 13](../CLAIMS.md) |
| [H1](#h1) → [H80](#h80) → [H7](#h7) | [Homological Claim 1](../CLAIMS.md) |
| [H7](#h7) → [H66](#h66) | [Homological Claim 64](../CLAIMS.md) |
| [H3](#h3) ⇔ [H6](#h6) | [Homological Claim 4](../CLAIMS.md) |
| [H6](#h6) ⇔ [H13](#h13) ⇔ [H5](#h5) ⇔ [H12](#h12) | [Homological Claim 27](../CLAIMS.md) (agent proof, same field) |
| [H6](#h6) ⇔ [H66](#h66) | [Homological Claim 64](../CLAIMS.md) |
| [H3](#h3) ⇔ [H27](#h27) | [Homological Claim 19](../CLAIMS.md) |
| [H1](#h1) → [H32](#h32) | [Homological Claim 28](../CLAIMS.md) |
| [H32](#h32) ⇔ [H8](#h8) | [Homological Claim 28](../CLAIMS.md) (reverse: agent proof, same field) |
| [H8](#h8) ⇔ [H18](#h18) | [Homological Claim 10](../CLAIMS.md) |
| [H8](#h8) ⇔ [H35](#h35) | [Homological Claim 32](../CLAIMS.md) |
| [H8](#h8) → [H16](#h16) → [H6](#h6) | [Homological Claim 8](../CLAIMS.md); [Homological Claim 26](../CLAIMS.md) |
| [H8](#h8) → [H4](#h4) | [Homological Claim 3](../CLAIMS.md) |
| [H4](#h4) ⇔ [H65](#h65) | [Homological Claim 63](../CLAIMS.md) |
| [H9](#h9) → [H10](#h10) → [H6](#h6) | [Homological Claim 19](../CLAIMS.md) |
| [H9](#h9) → [H26](#h26) → [H27](#h27) | [Homological Claim 19](../CLAIMS.md) |
| [H9](#h9) → [H88](#h88) | [Expanded map](2026-07-21-040114-expanded-map-and-source-audit.md) §28 (restriction) |
| [H6](#h6) → [H17](#h17) → [H5](#h5) | [Homological Claim 9](../CLAIMS.md) |
| [H3](#h3) → [H11](#h11) → [H19](#h19) | [Homological Claim 11](../CLAIMS.md); [Homological Claim 12](../CLAIMS.md) |
| [H5](#h5) → [H19](#h19) | [Homological Claim 12](../CLAIMS.md) |
| [H19](#h19) ⇔ [H20](#h20) | [Homological Claim 12](../CLAIMS.md) |
| [H23](#h23) → [H3](#h3) → [H24](#h24) | [Homological Claim 14](../CLAIMS.md) |
| [H34](#h34) → [H15](#h15) | [Homological Claim 31](../CLAIMS.md) |
| [H15](#h15) → [H8](#h8) | [Homological Claim 6](../CLAIMS.md) |
| [H25](#h25) → [H1](#h1) | [Homological Claim 18](../CLAIMS.md) |
| [H8](#h8) → [H28](#h28) → [H29](#h29) | [Homological Claim 20](../CLAIMS.md) |
| [H30](#h30) → [H29](#h29) | [Homological Claim 22](../CLAIMS.md) |
| [H30](#h30) → [H12](#h12) | [Homological Claim 21](../CLAIMS.md) (self-injective specialization of IGSO) |
| [H33](#h33) → [H4](#h4) | [Homological Claim 29](../CLAIMS.md) |
| [H1](#h1) ⇔ [H36](#h36) | [Homological Claim 35](../CLAIMS.md) |
| [H37](#h37) → [H36](#h36) | [Homological Claim 35](../CLAIMS.md) |
| [H38](#h38) → [H39](#h39) → [H40](#h40) | [Homological Claim 36](../CLAIMS.md) |
| [H15](#h15) → [H38](#h38) (self-inj.) | [Homological Claim 36](../CLAIMS.md) |
| [H41](#h41) ⇔ [H42](#h42) | [Homological Claim 38](../CLAIMS.md) |
| [H41](#h41) → [H1](#h1) | [Homological Claim 38](../CLAIMS.md) |
| [H46](#h46) → [H47](#h47) | [Homological Claim 41](../CLAIMS.md) |
| [H47](#h47) → [H48](#h48) | [Derived/sub-derived comparison](../../paper-conjecture-resolutions/notes/2026-08-13-042003-derived-versus-sub-derived-delooping.md) (agent proof) |
| [H48](#h48) → [H2](#h2) | [Homological Claim 41](../CLAIMS.md) |
| [H45](#h45) + [H1](#h1) → [H2](#h2) | [Homological Claim 40](../CLAIMS.md) |
| [H1](#h1) ⇔ [H52](#h52) | [Homological Claim 46](../CLAIMS.md) |
| [H50](#h50) → [H53](#h53) | [Homological Claim 48](../CLAIMS.md) |
| [H51](#h51) → [H54](#h54) | [Homological Claim 48](../CLAIMS.md) |
| [H50](#h50) ⇔ [H51](#h51) (symmetric) | [Homological Claim 44](../CLAIMS.md) |
| [H1](#h1) → [H56](#h56) → [H57](#h57) → [H11](#h11) | [Homological Claim 51](../CLAIMS.md) (middle arrow: repaired agent proof) |
| [H56](#h56) → [H5](#h5) | [Homological Claim 51](../CLAIMS.md) |
| [H59](#h59) → [H4](#h4) | [Homological Claim 52](../CLAIMS.md) |
| [H60](#h60) → [H13](#h13) | [Homological Claim 52](../CLAIMS.md) |
| [H31](#h31) ⇔ [H61](#h61) | [Homological Claim 67](../CLAIMS.md) (reverse: same-field construction) |
| [H61](#h61) → [H62](#h62) | [Homological Claim 54](../CLAIMS.md) |
| [H1](#h1) → [H62](#h62) | [Homological Claim 69](../CLAIMS.md) |
| [H62](#h62) → [H7](#h7) | [Homological Claim 139](../CLAIMS.md) (agent proof, same field) |
| [H64](#h64) → [H13](#h13) | [Homological Claim 57](../CLAIMS.md) |
| [H67](#h67) → [H5](#h5) | [Homological Claim 65](../CLAIMS.md) |
| [H81](#h81) → [H6](#h6) | [Expanded map](2026-07-21-040114-expanded-map-and-source-audit.md) §19 |
| [H82](#h82) ⇔ [H83](#h83) → [H84](#h84) | [Expanded map](2026-07-21-040114-expanded-map-and-source-audit.md) §19 (recorded CM-type implications) |
| [H31](#h31) + [H8](#h8) → [H89](#h89) | [Expanded map](2026-07-21-040114-expanded-map-and-source-audit.md) §28 (definitions) |
| [H10](#h10) + [H89](#h89) → [H8](#h8) | [Expanded map](2026-07-21-040114-expanded-map-and-source-audit.md) §28 (definitions) |
| [H55](#h55) → [H90](#h90) | [Expanded map](2026-07-21-040114-expanded-map-and-source-audit.md) §32 (restriction to the relevant trivial extensions) |
| [H74](#h74) → [H99](#h99) → [H3](#h3) | [Iyama–Yang source comparison](2026-09-11-093952-quantum-rank-example-transfer-obstructions.md), §1 |
| [B5](#b5) → [B2](#b2) → [B15](#b15) | [Brick implication map](../../brick-conjectures/LEDGER.md); [Brick campaign Claim 6](../../brick-semibrick-bicompact/CLAIMS.md) |
| [B5](#b5) → [B8](#b8) → [B15](#b15) | [Brick implication map](../../brick-conjectures/LEDGER.md); [Asai source](../../brick-conjectures/SOURCES.md#asai) |
| [B7](#b7) → [B2](#b2) | [Brick implication map](../../brick-conjectures/LEDGER.md) |
| [B2](#b2) → [B9](#b9) | [Brick implication map](../../brick-conjectures/LEDGER.md) |
| [B2](#b2) + [B4](#b4) → [B5](#b5) | [Stable-BT formulation](../../brick-conjectures/STATUS.md#brick-brauer-thrall-and-neighboring-questions) (definitions) |
| [B15](#b15) → [B17](#b17) | [Recorded all-wide-finiteness obstruction](../../brick-semibrick-bicompact/notes/2026-09-09-135351-minimal-witness-monobricks-and-universal-extensions.md), lines 151–153 |
| [B39](#b39) → [B38](#b38) | [Stronger Boolean formulation](../../brick-conjectures/SOURCES.md#enomoto-strong-sperner) |
| [B35](#b35) → [B36](#b36) | [Brick-component and semistability comparison](../../brick-conjectures/notes/2026-09-10-224353-brick-components-and-maximal-semistability-regions.md) |
| [B25](#b25) → [B22](#b22) | [Factorial bound and pointwise finiteness](../../brick-conjectures/STATUS.md#related-results-and-open-questions) (bound implies finiteness) |

## Deduplicated total and completed answers

Count checked: 2026-09-11T21:10:36+09:00; Agent: /root.

| Measure | Count |
|---|---:|
| Raw entries in five collections | 315 |
| Redundant occurrences or fully covered bundles removed | 48 |
| Distinct problem entries | **267** |
| Complete substantive answers recorded, including the algebraically closed field scope | **121** |
| Entries without a recorded complete substantive answer in that scope | **146** |

This is a conservative repository-status count, not a new proof or literature
audit. “Complete” includes positive proofs, counterexamples and complete
algorithmic characterizations, with both literature and agent evidence.
It does not mean 121 new discoveries, publications or owner-checked proofs.
For finite-dimensional algebra questions, the count accepts complete answers
over algebraically closed fields; a counterexample over C suffices to refute
the assertion without a characteristic restriction. Questions intrinsically
about orders, general rings or modular blocks retain their original context.
The remaining 146 include partial results, unverified historical statuses and
open-ended programs, rather than 146 certified open conjectures.

Five wording-defect cases (AUS-005, AUS-014, AUS-041, AUS-042 and AUS-047)
remain outside the substantive-resolution count: their literal versions fail,
but the recorded corrected questions remain unsettled. Proper-subclass results
such as the recorded split-basic Keller comparison remain partial here; no
unrecorded transport theorem is credited by this count.

Deduplication merges repeated statements, their module-side duals and routine
reformulations. It does not identify separately posed conjectures just because
they have equivalent universal strength. AUS-025 bundles the unrestricted and
finite-injective-dimension rank bounds: both are already represented by H9
and H88 after duality, so the bundle adds no third problem and does not merge
those two distinct bounds. ARS P10 (endomorphism-ring length) remains distinct
from FDA23-003 (Loewy length).

The following crosswalk accounts for every removed occurrence. Exact statements
are in the linked source catalogs above and their relation maps; H/B coordinates
refer to this census. The left coordinate is retained.

| Retained coordinate | Repeated coordinates removed |
|---|---|
| [H90](#h90) | FDA23-012 |
| [H55](#h55) | FDA23-017 |
| [H4](#h4) | FDA23-018, ARS C13, AUS-021 |
| [H13](#h13) | FDA23-019, AUS-018 |
| [H14](#h14) | FDA23-028, ARS C6 |
| [H1](#h1) | FDA23-029, ARS C11, AUS-022 |
| [H52](#h52) | FDA23-030 |
| [H5](#h5) | FDA23-031, FDA23-032, ARS C8, AUS-023 |
| [H6](#h6) | FDA23-033, FDA23-034, ARS C9, AUS-019 |
| [H7](#h7) | FDA23-035, ARS C12 |
| [H40](#h40) | FDA23-036 |
| [H39](#h39) | FDA23-037, ARS C7 |
| [H38](#h38) | FDA23-038 |
| [H87](#h87) | FDA23-039 |
| [H9](#h9) | FDA23-048 |
| [H88](#h88) | FDA23-049 |
| [H12](#h12) | FDA23-051 |
| [H3](#h3) | FDA23-053, ARS C10, AUS-020 |
| [H89](#h89) | FDA23-054, AUS-029 |
| [H16](#h16) | FDA23-056 |
| [H8](#h8) | FDA23-058 |
| FDA23-004 | ARS C1 |
| FDA23-059 | ARS C2 |
| FDA23-060 | ARS C3 |
| FDA23-022 | ARS P5 |
| ARS C5 | AUS-048 |
| [H34](#h34) | AUS-024 |
| [H37](#h37) | AUS-032 |
| [B11](#b11) | AUS-043 |
| [B12](#b12) | AUS-044 |
| [H9](#h9) and [H88](#h88) | AUS-025 (already covered two-part bundle) |

For reproducibility, the 121 completed-answer coordinates are:

- [H15](#h15), [H23](#h23), [H25](#h25), [H30](#h30), [H31](#h31), [H34](#h34), [H37](#h37), [H39](#h39), [H40](#h40), [H41](#h41), [H42](#h42), [H43](#h43), [H44](#h44), [H45](#h45), [H46](#h46), [H47](#h47), [H49](#h49), [H50](#h50), [H51](#h51), [H55](#h55), [H58](#h58), [H59](#h59), [H60](#h60), [H61](#h61), [H63](#h63), [H69](#h69), [H70](#h70), [H71](#h71), [H72](#h72), [H74](#h74), [H75](#h75), [H76](#h76), [H77](#h77), [H81](#h81), [H87](#h87), [H89](#h89), [H95](#h95), [H96](#h96), [H98](#h98), [H100](#h100).
- [B1](#b1), [B10](#b10), [B11](#b11), [B12](#b12), [B13](#b13), [B19](#b19), [B20](#b20), [B22](#b22), [B23](#b23), [B24](#b24), [B25](#b25), [B26](#b26), [B27](#b27), [B28](#b28), [B29](#b29), [B30](#b30), [B31](#b31), [B32](#b32), [B33](#b33), [B34](#b34), [B37](#b37), [B40](#b40), [B41](#b41), [B42](#b42), [B43](#b43), [B45](#b45), [B46](#b46), [B47](#b47), [B48](#b48), [B50](#b50).
- FDA23-002, FDA23-003, FDA23-004, FDA23-007, FDA23-008, FDA23-009, FDA23-014, FDA23-022, FDA23-026, FDA23-044, FDA23-046, FDA23-047, FDA23-059, FDA23-060, FDA23-069.
- AUS-001, AUS-002, AUS-003, AUS-004, AUS-007, AUS-008, AUS-016, AUS-017, AUS-027, AUS-028, AUS-031, AUS-034, AUS-039, AUS-040, AUS-045, AUS-046, AUS-049, AUS-050, AUS-053, AUS-054, AUS-056, AUS-058, AUS-062, AUS-064, AUS-067, AUS-069, AUS-070.
- ARS C4.
- ARS P1, ARS P2, ARS P3, ARS P4, ARS P6, ARS P8, ARS P9, ARS P10.

The field-scope additions to the existing complete-status labels are AUS-031, AUS-049, FDA23-002, FDA23-003, FDA23-004, FDA23-059, FDA23-060, FDA23-007, FDA23-008, [H39](#h39), [H40](#h40), ARS C4, ARS P1, ARS P2, ARS P4, ARS P6, ARS P8, ARS P9. Their source/status rows expressly cover algebraically closed, perfect or infinite split fields.

## Reproducibility

The H/B rows are the census itself: H1–H101 and B1–B50. The first three totals are checked against the
frozen FDA23 coordinates, the ARS C/P headings, and the AUS coordinates.
Local links, row IDs, and reciprocal implication columns were checked.
All displayed arrows occur in the evidence table, including their additional
hypotheses and class restrictions. No mathematical computation was run and
no data output was produced.
