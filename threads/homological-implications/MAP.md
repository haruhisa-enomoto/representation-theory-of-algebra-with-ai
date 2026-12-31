# Implication map: homological conjectures

This is a navigation view of [CLAIMS.md](CLAIMS.md), which owns the exact
statements, hypotheses, evidence grades and dependencies. Read
[ledger conventions](LEDGER.md#conventions) before combining arrows;
field and Artin-algebra scopes are not interchangeable. This file contains
both literature results and agent proofs, as identified in the catalog.
Current research direction is in [LEDGER.md](LEDGER.md#owner-direction).

Extension ⇒ strong no-loop ⇒ no-loop at each fixed algebra ([Claim 36](CLAIMS.md#36-extension-and-no-loop-branch)). The first converse fails for elementary algebras in characteristic zero ([Claim 93](CLAIMS.md#93-strong-no-loop-does-not-imply-extension)). The second fails over F₂. There even numerical GARC need not imply no-loop ([Claim 96](CLAIMS.md#96-no-loop-does-not-imply-strong-no-loop)). The finite-global-dimension witness [fd-atlas-problem-resolution:86](../fd-atlas-problem-resolution/CLAIMS.md#86-a-loop-at-finite-global-dimension) refutes all three unrestricted loop assertions.

Ordinary Gorenstein symmetry is refuted over every field (`proved/literature`, published as [`hexagon:2612.01488v1`](https://hexagonmath.org/2612.01488v1) Theorem A + Tang v2 [`hexagon:2612.01633v2`](https://hexagonmath.org/2612.01633v2); Lean 4 formalization registered as `PALOMAR-2026-12-23-000024`) by [gorenstein-symmetry-counterexample:255](../gorenstein-symmetry-counterexample/CLAIMS.md#255-gorenstein-symmetry-fails-over-every-field); Corollary B also refutes little finitistic dimension (`FDC`) over every field at `proved/literature` level.

Shaul refutes ordinary Gorenstein symmetry for two-sided noetherian rings and gives opposite answers to left and right injective generation for the same ring. That example is non-Artinian. [gorenstein-symmetry-counterexample:15](../gorenstein-symmetry-counterexample/CLAIMS.md#15-shauls-two-sided-noetherian-counterexample)

Universal weak Gorenstein symmetry is refuted at `proved/agent` level;
see [`weak-gorenstein-symmetry-counterexample:12`](../weak-gorenstein-symmetry-counterexample/CLAIMS.md#12-a-twenty-nine-dimensional-rational-counterexample-to-weak-gorenstein-symmetry).
This does not refute ordinary Gorenstein symmetry or invalidate the
conditional implication in claim 29.
The same example answers both questions in Ringel--Zhang 9.2 negatively:
it is CM-free on both sides but not left weakly Gorenstein. Its little
finitistic dimensions are 1 on the left and 0 on the right; strong
Nakayama and Wakamatsu tilting hold on both sides. See the
[consequence proof](../weak-gorenstein-symmetry-counterexample/notes/2026-09-25-160727-consequences-of-the-rational-counterexample.md).

The [OpenAI audit](../openai-homological-counterexample-audit/notes/2026-10-07-085615-consequences-and-repository-impact.md) refutes the universal C class,
SNC, FDC, WTC, Boundedness and Proj=Inj over k=F₂(q,H₁,H₂) and its
extensions, with the recorded transfer evidence grades. FDC also fails
over every field, including F₂, by the cyclic averaging variation in
[openai-homological-counterexample-audit:5](../openai-homological-counterexample-audit/CLAIMS.md#5-infinite-finitistic-dimension-over-every-field)
at proved/agent level.
An [audited 336-dimensional characteristic-zero example](../openai-homological-counterexample-audit/CLAIMS.md#7-explicit-336-dimensional-characteristic-zero-counterexample)
gives explicit finite left modules with pd=4+2m, via the
[elementary Tor criterion](../openai-homological-counterexample-audit/CLAIMS.md#6-elementary-tor-criterion-for-infinite-finitistic-dimension).
Both additions have `proved/agent` evidence. They refine the available
construction, without changing the implication arrows below.
Self-orthogonal tau-tilting is refuted through claim 74 at
proved/agent level. The arrows below remain valid. Open-ended requests
for missing arrows now need constructive, fixed-algebra, or unrefuted-field
scope when their universal antecedents are false. The primary counterexample
catalog is [openai-homological-counterexample-audit](../openai-homological-counterexample-audit/CLAIMS.md).

The [integral ARC witness](../auslander-reiten-counterexample/CLAIMS.md#1-an-integral-scalar-arc-witness-over-every-field)
refutes ARC and symmetric TC2 over every nontrivial commutative ring and every field, including finite fields ([`hexagon:2612.03817v1`](https://hexagonmath.org/2612.03817v1), [`hexagon:2612.03868v1`](https://hexagonmath.org/2612.03868v1); Lean 4 formalization of Theorems A and C registered as `PALOMAR-2026-12-24-000158`). Theorem C's `Γ_k` (and the earlier universal equivalences in claims 27 and 90) carry the refutation to TC1 and the other classical Nakayama nodes over every field. Finite-pd Boundedness is refuted over every field by [boundedness-counterexample:84](../boundedness-counterexample/CLAIMS.md) (`proved/agent`; see also `:106, :113`). By contrast, contravariantly finite resolving PIC (`|P| = |I|`) holds for split pairs and over every algebraically closed field in every characteristic ([resolving-pic:148, 154](../resolving-pic/CLAIMS.md), `proved/agent`, audited; Lean formalization submitted `hun1emyo1gtm`).

## Fixed and universal panels
Claims [87](CLAIMS.md#87-exact-category-nakayama--tachikawa-and-dimension-counterparts),
[88](CLAIMS.md#88-exact-wakamatsu-bounded-rank-and-restricted-finitistic-dimension)
and [89](CLAIMS.md#89-exact-gorenstein-wakamatsu-tilting-is-equivalent-to-conjecture-411)
compare module conjectures with exact-category counterparts. Fix an artinian base R and use
essentially small, idempotent-complete, Hom-finite R-linear exact
categories with a projective generator P and injective cogenerator I.
Ext and dimensions are intrinsic. Every row below is a universal
equivalence, allowing endomorphism algebras and opposite categories.
Here C is the ordinary universal TC1/TC2/ARC/Nakayama equivalence class.

| Exact-category assertion | Ordinary universal strength |
|---|---|
| FDC: finite little intrinsic findim | FDC |
| WTC: finite-pd Wakamatsu objects are tilting | WTC |
| BC: self-orthogonal X has at most as many summand types as P | BC |
| Object PIC: every Wakamatsu U has the same number of summand types as P | PIC |
| Structural PIC: P and I have equal numbers of summand types | PIC |
| GSC: pd I finite iff id P finite | WTC (literature) |
| IGWTC: all Wakamatsu objects are tilting when pd I and id P are finite | Enomoto's Conjecture 4.11 |
| SNC: Ext^{>=0}(X,P)=0 implies X=0 | SNC |
| ARC: Ext^{>0}(X,X direct_sum P)=0 implies X projective | C |
| TC2: self-orthogonal objects in Frobenius categories are projective | C |
| TC1: Ext^{>0}(I,P)=0 implies the category is Frobenius | C |
| P injective implies the category is Frobenius | C |
| NC: P has a projective-injective coresolution implies the category is Frobenius | C |
| GNC: no proper add(Q) inside add(I) can coresolve P | C |
| MSOC: Wakamatsu objects are maximal self-orthogonal | C |

FDC, SNC, BC, object WTC and object PIC allow categories with P alone. The
[proof and definitions](notes/2026-09-17-154243-exact-category-nakayama-tachikawa-and-dimension-counterparts.md)
and [Wakamatsu/rank comparison](notes/2026-09-17-161628-exact-wakamatsu-rank-and-finitistic-dimension-transfer.md)
retain conflation coresolutions and relative Wakamatsu hypotheses.
Structural PIC is automatic for mod-A, while object PIC there is the
usual conjecture; their universal equivalence passes to X_U(E).
The comparison has proved/agent status without independent audit or
certified novelty, with the standard embedding and known results attributed.
The [proof/attribution audit](notes/2026-09-17-170454-exact-comparison-proof-and-attribution-audit.md)
rederived the package without withdrawing an implication. The basic
Morita comparisons are formal corollaries; exact GSC/WTC and the
structural PIC interpretation have explicit literature antecedents.

Tang’s characteristic-zero algebra satisfies [ordinary ARC on both sides](../extension-conjecture-mechanism/notes/2026-12-31-184314-ordinary-arc-for-normal-parameters.md) and fails [numerical GARC for the marked right simple](../extension-conjecture-mechanism/notes/2026-11-30-215653-projective-dimension-and-the-auslander-reiten-conditions.md) (extension-conjecture-mechanism:14, proved/agent).

Inside one exact category, writing f(E)=findim(E) and g(E)=findim(E^op),

```text
f(E)<infinity => object WTC(E)
object PIC(E) => ARC(E), GNC(E), structural PIC(E)
BC(E) and object PIC(E) => MSOC(E)
BC(E) and BC(E^op) => structural PIC(E).
```

If s=pd_E I<infinity, then f(E)<infinity, object WTC(E), and
id_E P<infinity are equivalent; when they hold,
f(E)=g(E)=pd_E I=id_E P=s and |P|=|I|.

Let W_d and P_d be ordinary universal WTC and PIC restricted to pd<=d.
Claim 88 gives the further universal comparisons for every d>=0:

| Ordinary assertion | Equivalent exact-category assertions |
|---|---|
| W_d | f(E)<infinity for all E with pd_E I<=d; equivalently f(E)=pd_E I on that class |
| W_d | Every Wakamatsu object is d-tilting whenever id_E P<=d |
| P_d | Structural PIC whenever pd_E I<=d; equivalently whenever id_E P<=d |
| P_d | Unrestricted object PIC whenever id_E P<=d |

Thus ordinary WTC is exact FDC restricted to finite-pd injective
cogenerators, while unrestricted exact FDC retains ordinary FDC's
strength. The bounded formulas also hold with finite dimensions instead
of <=d. The [Gorenstein comparison](notes/2026-09-17-163256-exact-gorenstein-wakamatsu-is-tilt-up.md)
identifies exact IGWTC with Enomoto's Conjecture 4.11:

```text
WTC => Conjecture 4.11 <=> exact IGWTC => ordinary IGWTC.
```

The bound pd_E I=id_E P<=d corresponds exactly to bounding the
already-tilting input U in Conjecture 4.11 by pd U<=d. Bounds zero and one
each have strength C. The unrestricted constructive reverse from ordinary IGWTC remains open.

[Bounded reverse](notes/2026-12-31-194758-ordinary-gorenstein-hosts-and-pointwise-finite-pd.md) (Claim 99, proved/agent). The reverse from ordinary IGWTC holds if a finite chain of classical tilting modules returns from End(I) to End(P), with the bound including their projective dimensions. This includes Morita-equivalent endomorphism rings at no extra cost. In Claim 88 one may require all objects to have finite pd in the WTC and structural PIC comparisons with pd I bounded.

[Fixed-category separations](notes/2026-12-31-194631-fixed-exact-separations-and-tilting-in-every-degree.md) (Claim 98, proved/agent). Over every field an exact category with finite P and I has ARC, BC and finite pd for each object, yet its findim is infinite and WTC and both forms of PIC fail. Its opposite has findim zero and WTC, with BC and both counts false. On a fixed ordinary algebra FDC and WTC together do not imply PIC or BC. Even in finite global dimension PIC does not imply BC.

Without a finite projective generator, exact FDC is already false for
a Hom-finite abelian category; the comparison note gives a symbolic example.

[Auslander Claim 8](../auslander-questions/CLAIMS.md#8-finite-projective-dimension-does-not-ensure-relative-almost-split-sequences)
refutes the relative almost-split existence question AUS-034 over every field:
an eleven-dimensional algebra has finitistic dimension one, but its finite-
projective-dimension category has no right almost split morphism ending at
a specified simple of projective dimension one. A quantitative Jordan-chain
obstruction defeats every finite proposed domain. Thus a finite finitistic
bound does not ensure relative almost-split existence. The [proof and scope](../auslander-questions/notes/2026-09-07-134608-finite-projective-dimension-without-right-almost-split.md)
retain the distinction from the infinity-Gorenstein question and ordinary FDC.
The claim is proved/agent and remains owned by the Auslander thread.

The implication from AR tilting to projectively Wakamatsu tilting is
strict by [Claim 71](CLAIMS.md#71-projectively-wakamatsu-tilting-need-not-be-ar-tilting).
An Ext-progenerator of a perpendicular category does not force its
covariant finiteness, even for the injective cogenerator of a commutative
local algebra. The comparison at finite projective dimension and the
representation-finite results in Claim 21 retain their scope.

At ordinary degree one, [`classical-conjecture-campaign:2`](../classical-conjecture-campaign/CLAIMS.md#2-tensoring-with-torsionless-modules)
weakens the second-factor assumption to a single projective embedding.
Its sub-derived preservation theorem does not prove derived tensor
additivity for a factor of positive level. The gap-one algebra in Claim 70
fails the equality premise of Guo's proposed extension, so its tensor powers
alone are not counterexamples to that question.

The tensor-product result in
[`classical-conjecture-campaign:1`](../classical-conjecture-campaign/CLAIMS.md#1-tensor-products-with-infinitely-deloopable-factors)
is modulewise and holds for arbitrary finite-dimensional factors over
any field. It supplies a way to construct derived-delooping certificates
from high syzygy summands in both factors. It gives upper bounds and
does not by itself amplify the strict ddell–Findim gap of Claim 70.

The source-checked graph now has several panels. Its main fixed-algebra
branches are:

```text
standard left side

IG --13--> PC(op) --13--> BigFDC_L --13--> FDC_L --2--> WTC_L --8--> CC_tilt,L --26--> GNC_R
                                             |
                                             `--55--> AGC

GSC <==62==> VGDer

WTC_L --3--> GNC_R
WTC_R --3--> GNC_L
(WTC_L and WTC_R) --3--> GSC
(FDC_L and FDC_R) --50--> GSC
FDC_L --50--> [id(A_A) finite => id(_A A) finite]

SNC_L --24--> GNC --7--> AGC --24--> NC
SNC_L --64--> INC_L             SNC_R --64--> INC_R
FSAGC --57---------------> AGC <==53==> ACWG_L <==53==> ACWG_R
AGC <==55==> ACFDC_L <==55==> ACFDC_R
AGC <==55==> ACBigFDC_L <==55==> ACBigFDC_R
AGC <==60==> ACOmegaCF_L <==60==> ACOmegaCF_R
AGC <==61==> ACStab_L <==61==> ACStab_R
AGC <==52==> ACCoGor_L <==52==> ACCoGor_R
GNC <==8==> CC_inj-cotilt

GNC --9--> CoGC_R --9--> NC
CoGSym [refuted: 59] --52--> GSC

cross-side:
FDC_R --25--> SNC_L               FDC_L --25--> SNC_R

Happel's opposite-side chain

FDC_L --1--> VC_D --1--> NuC_D --1--> GNC_R --1--> NC

ARC and adjacent nodes

finite-FED --16--> FDC, GARC, GSC
GARC --5--> ARC --11--> TC1 --12--> GBC
SPC --14--> ARC --14--> GPC          QGC --10--> ARC
ARC -/-> SPC, GPC -/-> SPC [68]      SPC_all [refuted: 68]
NC --12---------------------------------------> GBC
GBC <==12==> TFAR

finitistic and delooping refinements

Gfindim -> Rfindim -> FDC       Gfindim_all [refuted: auslander-questions:2]
finite-psi-dim <=> finite-phi-dim -> FDC
FDC_R -> IDPD_R -> NC           SGIRes_R -> TC1_R
id(A_A)<infinity -> SGIRes_R
IDPD_R(End_A(A+D(A))) -> SGIRes_R(A)   [proved/agent]
FDC -> CWSC -> WTC; universal fixed-field CWSC <=> WTC
DLC_R -> SubDDLC_R -> DDLC_R -> BigFDC_L -> FDC_L
(FDC1_L and FDC_L) -> BigFDC_L

Hochschild adjacent branch

Fg --15--> Iwanaga--Gorenstein, ARC
Fg --43,44--> SS, HC
Fg --49--> PerC                    PerC_all [refuted: periodicity-conjecture-proof:7]
symmetric A: HC <=> Han
HC_all [refuted:44]       Han_all [refuted:44]
KSHC_all [open; split-basic arbitrary-radical existence proved/agent:66,
          strong split-semisimple square-zero scope proved/agent:66]

Iwanaga--Gorenstein right-module branch

IGSO_all [refuted:78; implications below remain valid]
IGSO_R --22--> IGWTC_R             Conjecture 4.11_R --20--> IGWTC_R
   |
   `--21--> GPC_R

self-orthogonal faithful/tau-tilting branch

RankWT_R(A^op)=SWC_L --54--> SFC_L --54--> SτC_L
self-injective A: SFC_L <==54==> TC2_L
Iwanaga--Gorenstein A: IGSO_L --58--> SτC_L
findim(mod-(A/Ann_A(T))) finite --69--> T is 1-tilting   [fixed module; quotient algebra]
```

ACCoGor_L/R means the conditional assertion that the full Auslander
condition forces left/right finite-module Co-Gorensteinness. Claim 52
identifies these assertions with AGC; it does not prove them. The old
fixed CoGorConv-to-AGC edge is withdrawn: its asserted implication has
exactly the strength of AGC itself. See the
[transpose and source audit](../finite-stage-auslander-gorenstein-proof/notes/2026-09-25-224115-co-gorenstein-gap-and-transpose-witness.md).

Claim 22 adds a fixed-algebra collapse for Artin algebras with id(A_A)<=1:

```text
ARC_R(A) <=> BC_R(A) <=> PIC_R(A) <=> MSOC_R(A)
         <=> every self-orthogonal right M has pd M<=1
         <=> every right Wakamatsu tilting module is 1-tilting
         => S-tau_R(A).
```

Over each fixed artinian base, C is therefore equivalent to BC and PIC
restricted to id(A_A)<=1, and to IGSO and IGWTC restricted to
Iwanaga--Gorenstein algebras of self-injective dimension <=1.
The opposite regular bound id(_A A)<=1 is already unconditional;
see the [attribution correction](notes/2026-09-17-150912-finite-regular-injective-dimension-and-wakamatsu-rank-transfer.md#attribution-correction-concerning-dimension-one).
These are proved/agent consequences of the
[one-syzygy argument](notes/2026-09-17-145151-arc-boundedness-and-symmetry-in-self-injective-dimension-one.md),
without independent audit. The existing dimension-two example (78)
rules out extending the self-orthogonality conclusion to all Gorenstein
algebras; it does not refute ARC=>BC or ARC=>PIC there.

Claim 20 gives the further universal transfers, over each fixed artinian base:

```text
PIC_(pd<=d) => PIC on algebras with either regular id<=d
PIC_(finite pd) => PIC on algebras with either regular id finite
WTC_(finite pd and finite id) => IGWTC.
```

IGWTC is equivalently Gorensteinness of End_A(T), or finite left findim
of End_A(T), for every Wakamatsu T over Gorenstein A. The
[finite coresolution and resolution proof](notes/2026-09-17-150912-finite-regular-injective-dimension-and-wakamatsu-rank-transfer.md)
does not assume Gorensteinness of the endomorphism algebra. These are
proved/agent implications and reformulations, not resolutions.

`ARMapC_R` is now an isolated adjacent characterization theorem: by
Klász--Kleinau--Marczinzik--Marquardt, arXiv:2608.03856v1, a
finite-dimensional algebra over any field is Auslander--Gorenstein exactly
when its right-module Auslander--Reiten map is well-defined and bijective
(claim 56). It is not project `AGC` or module `ARC`.

The right-module self-orthogonal branch from Enomoto's
arXiv:2301.13498v2 is:

```text
BC_R ---------> ARC_R
PIC_R --------> ARC_R, GNC_R
MSOC_R -> wMSOC_R -> ARC_R
   `----------------> GNC_R
```

The uniform relative finitistic-dimension assertion is false already for the
Kronecker algebra over every field; [Auslander Claim 2](../auslander-questions/CLAIMS.md#2-uniform-relative-finitistic-dimension-is-infinite-for-the-kronecker-algebra)
gives an explicit proof and the older Dlab–Ringel coverage. The corrected
[Claim 35](CLAIMS.md#35-relative-finitistic-dimension-conjectures) retains only
the pointwise relative FDC equivalence at universal scope. Ordinary FDC is
unaffected.

[Auslander Claim 9](../auslander-questions/CLAIMS.md#9-bounded-tests-for-the-left-perpendicular-to-projective-dimension-one)
gives an explicit bounded criterion for the left Ext¹-perpendicular of
modules of projective dimension at most one, answering AUS-031 in
algorithmic form over algebraically closed and finite fields. Any failure
for X has a witness of base-ring length at most max{a,a(a−1)d}, with
a=length_R A and d=length_R Ext²_A(X,A). The bounded criterion holds over
every Artin algebra. This does not imply contravariant finiteness of P¹(A)
or add an implication to FDC. Ownership stays in the Auslander thread.

At universal level over Artin algebras:

```text
lFAC_all [refuted by claim 73] -> FDC_all <=> Rfindim_all
Gfindim_all [refuted: auslander-questions:2]
DLC_all [refuted] -> SubDDLC_all [refuted] -> DDLC_all -> BigFDC_all -> FDC_all

BC_all -> PIC_all -> GNC_all <=> ARC_all <=> wMSOC_all
MSOC_all <==86==> ARC_all

SNC_all --64--> INC_all <==64==> GNC_all <==4==> ARC_all

ARC_all <==82==> CC_tilt,all <==82==> WTC_(completable),all
        <==82==> WTC_(pd<=1),all <==82==> WTC_(pd=0),all

GARC_all [refuted] --6--> WTC_all
WTC_all --3--> GNC_all, GSC_all <==62==> VGDer_all
WTC_all --20--> Conjecture 4.11_all <==89==> exact IGWTC_all --89--> IGWTC_all

RankWT_all [refuted:67] --54--> SFC_all [refuted:67] --54--> SτC_all
FDC_all --69--> SτC_all --74--> SNC_all    [also over each fixed artinian base]
SτC_(square-zero annihilator),all <==74==> SNC_all

CoGSym_all [refuted: 59] --52--> GSC_all
FDC_all --55--> AGC_all <==55==> ACFDC_L_all <==55==> ACFDC_R_all
                 AGC_all <==55==> ACBigFDC_L_all <==55==> ACBigFDC_R_all
                 AGC_all <==60==> ACOmegaCF_L_all <==60==> ACOmegaCF_R_all
                 AGC_all <==61==> ACStab_L_all <==61==> ACStab_R_all
                 AGC_all <==52==> ACCoGor_L_all <==52==> ACCoGor_R_all
FSAGC_all --57--> AGC_all

FDC_all --51--> IDPD_all --51(agent repair)--> SGIRes_all --51--> TC1_all
```

Claim 19 inserts the finite-cogenerator version of PIC between BC_all
and PIC_all, over each fixed artinian base: every extension- and
summand-closed E with an Ext-progenerator P and enough Ext-injectives
has a finite Ext-injective cogenerator I with |I|=|P|. No functorial
finiteness is required. This assertion is PIC_all together with the
corresponding universal cogenerator-existence assertion (ENO-004).
The bound #ind I(E)<=|P| without assuming enough injectives is itself
equivalent to BC_all. These additions are proved/agent, not resolutions;
see the [relative-injective proof](notes/2026-09-17-141951-boundedness-controls-relative-injectives-without-a-cogenerator.md).

FDC_all implies this finite-cogenerator assertion on the restriction
where one relative injective coresolution of P has finite-pd terms
after applying Hom(P,-), with no uniform bound assumed (2).
Under ARC_all, existence of a finite cogenerator is equivalent to
existence of one finite-support relative injective coresolution of P
(19). Infinite support of a proper finite-pd-term coresolution gives
finite modules K_n with pd K_n>=n over End(P). These are conditional
implications, not unrestricted FDC=>PIC or PIC=>BC; see the
[finite-support proof](notes/2026-09-17-143300-finite-support-coresolutions-and-finitistic-dimension.md).

For finite-dimensional algebras over each fixed field k, claims 27 and 90
give the Nakayama--Tachikawa panel below. The TC1 reverse is Marczinzik's
audited September 18 draft; the other classical equivalences are in
Enomoto's arXiv:2609.19172v1. Both are recorded as proved/literature.

```text
TC1_all,k <=> TC2_all,k <=> ARC_all,k <=> GNC_all,k <=> AGC_all,k <=> NC_all,k
GPC_all,k <=> ARC_all,k                            [formal closure: 27]
GBC_all,k <=> ARC_all,k                            [12; proved/agent]
Chen--Xi derived-invariance conjecture <=> C_k      [91; proved/literature]
CC_tilt,all,k <=> ARC_all,k                        [82]
WTC_(silting-completable),all,k <=> ARC_all,k      [82; proved/agent]
MSOC_all,k <=> ARC_all,k                          [86; no independent audit]

WTC_all,k => (C and GSC)_all,k                     [83]
(C and GSC)_all,k <=> WTC_(injective),all,k
                 <=> WTC_(id<=1),all,k
                 <=> WTC_(cotilting-completable),all,k
GSC_all,k <=> WTC_(cotilting),all,k                [83]

C_all,k <=> DSO_all,k <=> IDPD_(self-orthogonal),all,k
                     <=> IDPD_(self-orthogonal,pd<=1),all,k  [84]

S-tau_all,k --74--> SNC_all,k
S-tau_(square-zero annihilator),all,k <==74==> SNC_all,k
SNC_all,k <==97==> ARC_all,k <==4==> GNC_all,k
```

[Claim 97](CLAIMS.md#97-strong-nakayama-and-arc-over-each-fixed-field) supplies a field-preserving construction from any nonzero finite module of infinite grade to an injective simple ARC witness. Thus C and SNC have the same universal strength over each fixed field. This reverse transfer changes the algebra and has proved/agent status.

Claim 86 also gives the formal universal consequences
PIC=>MSOC, WTC=>MSOC, and FDC=>S-tau=>SNC=>MSOC, at the recorded
scopes of their prerequisite arrows. These consequences inherit its
proved/agent status without independent audit.
It also identifies C with universal antisymmetry of T>=U defined by
Ext^{>0}(T,U)=0 on Wakamatsu tilting modules, and with the assertion
that add(T) cannot be properly contained in add(U) for two such modules.
The Ext relation need not be transitive.

These relations use algebra-changing constructions. No fixed-algebra reverse
implications are asserted. Claim 27's TC1/TC2/ARC/GNC/AGC/NC/GPC cycle and claim
86's ARC/MSOC equivalence and claim 74's S-tau/SNC relations also hold
over each fixed commutative artinian base; the other displayed extensions
retain their individually recorded scopes.
Claim 91 also identifies C_k with derived or tilting invariance of the
truth of NC(A), and with every algebra of infinite dominant dimension
being Morita. Chen--Xi asks for invariance of finiteness of dominant
dimension, not of its numerical value. The
[source audit](notes/2026-09-18-184744-marczinzik-tachikawa-first-and-derived-equivalence-audit.md)
checks the infinite-dimension canonical-tilt argument and preserves the
field restriction. Claim 12's universal GBC converse uses the same
three-fold endomorphism witness; its fixed-algebra disjunction is unchanged.
Here DSO asserts that every self-orthogonal module of infinite dominant
dimension is projective-injective; the restricted IDPD statements retain
finite projective dimension and the conclusion of projectivity.

The adjacent tau-Hochschild panel is

```text
HC --48--> tauHC
Han --48--> tauHan
```

Both tau nodes remain open; neither converse is known.

Kong--Liu--Shen's arXiv:2608.00177v1 now refutes `Han_all` over
finite-dimensional complex algebras with the stronger conclusion
`HH_n(A)=0` for every `n>=1`. It does not decide `tauHan_all`: the map in
claim 48 is a surjection onto ordinary Hochschild homology, and a zero target
does not force a zero source. Their algebra is instead a concrete candidate
whose infinite plus global dimension must be decided.

The unrestricted periodicity conjecture is refuted by
[periodicity-conjecture-proof:7](../periodicity-conjecture-proof/CLAIMS.md#7-twisted-periodicity-need-not-imply-periodicity),
at proved/agent status. This preserves the fixed known implication
`Fg --49--> PerC` over an algebraically closed field. Simultaneous validity
of PerC, BigFDC, GSC, and AC on eventually-periodic algebras is a known-class
result, not a set of graph arrows.

Over finite-dimensional algebras over a field there is the additional panel:

```text
WTC_all <==10==> QGC_all --10--> ARC_all
YamDom_k <==65==> YamMorita_k <==65==> UTC2_k <==65==> UARC_k <==65==> UTC1_k => C_k
RankWT_fd-all <==67==> SFC_fd-all    [reverse universal only; algebra changes]
```

Here YamMorita restricts Yamagata to endomorphism algebras of generators
over self-injective algebras. UTC1, UTC2 and UARC require a finite initial
Ext-vanishing test whose length depends only on the number of simples,
over the same fixed field k. UTC1 tests Ext_A^i(DA,A) for self-injectivity.
These are stronger uniform formulations, not ordinary TC1/TC2/ARC,
numerical GARC, or eventual-Ext conditions. No
reverse implication from C or connection to FDC is established. The
Yamagata assertion bounds all non-self-injective algebras, not merely
those already known to have finite dominant dimension. Claim 94 refutes all four uniform statements over every fixed field, with unbounded finite dominant dimensions at nine simple types.

Claim 90's quantitative cyclic construction has a sharper degree statement:
under Ext_A^{>0}(M,A)=0 for indecomposable nonprojective M, its
endomorphism algebra B has dominant dimension t+1 and first nonzero
Ext_B^i(DB,B) in degree 2t+2, where t is the first nonzero self-Ext
degree of M. The infinite case recovers the all-degree transfer.
This refinement and the UTC1 equivalence have proved/agent status.

There is also a common restriction theorem outside the Tachikawa family
(92, proved/agent). For each individual P in
{FDC, BigFDC, WTC, BC, PIC, GSC}, over each fixed field k,

```text
P_all,k <==92==> P on gendo-symmetric algebras
        <==92==> P on B(A)=End_{T(A)}(T(A) direct_sum A).
```

Here A is inflated from T(A)->A. The construction preserves arbitrary
module projective dimensions, lifts Wakamatsu modules with rank defect
unchanged, and has an oriented GSC transfer. WTC also retains every
fixed input projective-dimension bound. This does not identify the
different P with one another. The SNC witness condition is not preserved.

For P in {FDC_R, BigFDC_R, WTC_R, BC_R, PIC_R}, claim 92 sharpens this
to the connected algebras H(A)=B([[A,0],[DA,k[epsilon]/(epsilon^2)]])
with epsilon DA=0. These are gendo-symmetric and satisfy

```text
domdim H = findim_L H = Findim_L H = 2,
id(_H H) = id(H_H) = infinity.
```

Their centers are local with radical cube zero and one-dimensional
radical square. Each individual P retains its full universal strength
on this explicit family. In particular WTC_L already holds there while
WTC_R retains full strength. GSC is true on every H(A), so it is not
part of this sharper restriction.

Chang--Tang's complex examples refute both all-Artin nodes in the preceding
universal panel.  Their reverse construction stays within finite-dimensional
algebras over the same field but passes to a one-point extension, so claim 67
does not add a fixed-algebra reverse arrow or an all-Artin equivalence.

Universal left-right symmetry and DDLC zero-case reductions are equivalent in
strength to FDC, BigFDC, IG, DLC, and DDLC respectively; claim 46 records the
algebra-changing scopes.

The distinction between fixed and universal arrows is load-bearing. The
Auslander--Reiten, idempotent-Nakayama, quasi-generator, GARC--WTC, BC--PIC,
and ARC--MSOC constructions can change the algebra.

Claim 63 gives GSC-equivalent finite-cycle and Morita-return restrictions
of WTC over each fixed commutative artinian base. Every Wakamatsu bimodule
in the cycle retains the finite right projective dimension hypothesis.
No return cycle is available for a general WTC input.

For P=BC or PIC, the restriction to self-injective algebras has universal
strength C (19), whereas the restriction to connected right-Kasch algebras
with dual-number center, or to findim_L=0, has strength P_all (85).
PIC on injective right Wakamatsu modules equals fixed GNC_R; its
projective restriction equals fixed GNC_L (19). These restrictions do not
supply C_all=>PIC_all or PIC_all=>BC_all. The corresponding local
FDC/WTC/SNC sufficient-condition schemata for P are equivalent to P_all,
not proofs of the conjecture-level arrows. See the [rank-transfer proof](notes/2026-09-17-133601-pic-bc-rank-transfer-and-restricted-equivalences.md).

PIC restricted to finite pd is implied by both PIC_all and WTC_all and
implies C. Its pd<=0 and pd<=1 restrictions are equivalent to C; the
pd<=2 implication from C remains open here. Equivalently, one asks for
full rank of self-orthogonal modules with a proper finite coresolution
of the regular module, without assuming their own pd finite (19).
See the [bounded-pd rank test](notes/2026-09-17-134846-finite-pd-pic-quasigenerator-rank-and-the-degree-two-gap.md).

For a finite-pd Wakamatsu module over a finite-dimensional algebra, a
silting-complex completion exists iff a tilting-module completion exists
(82). Universally over each fixed field, C is also equivalent to:
whenever T is such a module and Q is perfect with T direct_sum Q
presilting, Q belongs to add(T). The [finite mutation descent](notes/2026-09-17-140227-wakamatsu-silting-completions-reduce-to-module-completions.md)
proves these statements at proved/agent status without independent audit.
It supplies no general completion and leaves C=>PIC_(pd<=2) open.
