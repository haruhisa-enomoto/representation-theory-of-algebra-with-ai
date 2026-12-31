# Durable claims: homological implications

This catalog contains current statements, evidence grades, source links and
dependencies. Proofs, explicit witnesses, intermediate calculations and route
history belong in the linked notes. An entry may collect closely related
conclusions of one reusable theorem. Scope and module side are local to each
statement; a universal equivalence may change the algebra.

Scope: implications, equivalences and refutations among named homological
conjectures (the conjecture map). Partial results from the stopped
September 8--13 attack on these conjectures are in
[`classical-conjecture-campaign`](../classical-conjecture-campaign/CLAIMS.md);
resolutions of other recorded paper conjectures are in
[`paper-conjecture-resolutions`](../paper-conjecture-resolutions/CLAIMS.md).
Old numbers before the 2026-10-07 split are mapped in
[the split note](notes/2026-10-07-075440-thread-split.md).

Navigation: [conjecture map and conventions](LEDGER.md#current-theory-map),
[FD Atlas crosswalk](LEDGER.md#fd-atlas-crosswalk), and
[expanded exposition and provenance](notes/2026-09-17-131730-catalog-exposition-before-compaction.md) (historical).
The frozen Atlas questions and their dossiers are owned by
[`fd-atlas-problem-resolution`](../fd-atlas-problem-resolution/LEDGER.md).

External counterexamples from the audited OpenAI release are owned by
[openai-homological-counterexample-audit](../openai-homological-counterexample-audit/CLAIMS.md). The implication claims here retain their
exact scopes; their universal conjecture endpoints are no longer all open.

### 1. Happel's side-normalized finitistic-dimension chain

Status: proved/literature

Statement: For a finite-dimensional algebra A over an algebraically closed field,
using finite left modules, let VC_D mean K^b(add D(A_A))^perp=0,
NuC_D mean every nonzero X has Ext_A^i(D(A_A),X)!=0 for some i>=0,
and GNC_D its restriction to simples. Then
FDC_L(A) => VC_D(A) => NuC_D(A) => GNC_D(A) => NC(A).
Here GNC_D(A)=GNC_L(A^op), not standard same-side GNC_L(A).

Evidence:
- [Source and proof record](notes/2026-07-21-040114-expanded-map-and-source-audit.md)

Dependencies: none in this catalog.

### 2. Finitistic dimension implies Wakamatsu tilting

Status: proved/literature for the classical arrow; proved/agent for the
subcategory extension and restricted cogenerator implication, without independent audit

Statement: Let `A` be an Artin algebra. If the little finitistic dimension of
finitely generated left `A`-modules is finite, then every Wakamatsu tilting
left `A`-module of finite projective dimension is a tilting module. Thus the
fixed-algebra implication `FDC(A) => WTC(A)` holds in these conventions.

More generally, let B be Artin and W a self-orthogonal additive
summand-closed subcategory of mod-B admitting a proper W-coresolution of B.
If findim(mod-B)=d is finite and the first d+1 terms of one such
coresolution have finite pd, there is a classical tilting T in W with
pd T<=d and W intersect {pd finite}=add(T). If all members of W have finite pd,
or MSOC_R(B) holds, then W=add(T). Without assuming FDC, infinite
support of a finite-pd-term proper coresolution forces pd K_n>=n
for its successive cokernels K_n, starting with K_0=B.

Consequently, over each fixed artinian base, universal FDC implies
the finite-cogenerator version of PIC for extension- and summand-closed
E with an Ext-progenerator P and enough Ext-injectives whenever one
E-injective coresolution of P has terms of finite intrinsic pd_E.
Arbitrarily long finite initial coresolutions of this kind already suffice.
The resulting cogenerator I satisfies |I|=|P| and Hom(P,I) is tilting
over End(P). No unrestricted FDC=>PIC or FDC=>BC is asserted.

Evidence:
- [Source and proof record](notes/2026-07-20-211534-initial-implication-map.md)
- [Finite-support coresolutions, dimension growth and the relative-injective consequence](notes/2026-09-17-143300-finite-support-coresolutions-and-finitistic-dimension.md)

Dependencies: 3, 27, 86 (universal ARC--MSOC consequence only).

### 3. One-sided Wakamatsu tilting has cross-side consequences

Status: proved/literature

Statement: For an Artin algebra A, let WTC_L and WTC_R assert tilting for finite
Wakamatsu tilting modules of finite projective dimension on the indicated
side. The finite-injective-dimension cotilting assertion DWTC_L equals
WTC_R. The fixed-algebra implications are

    WTC_L(A) => GNC_R(A),
    WTC_R(A) => GNC_L(A),
    WTC_L(A) => [id(A_A)<infinity => id(_A A)<infinity],
    WTC_R(A) => [id(_A A)<infinity => id(A_A)<infinity].

Thus bilateral WTC implies GSC for A, and WTC_all implies GNC_all
and GSC_all. One fixed WTC side supplies only the displayed orientation.

Evidence:
- [Source and proof record](notes/2026-07-21-040114-expanded-map-and-source-audit.md)

Dependencies: none in this catalog.

### 4. Universal GNC--ARC equivalence

Status: proved/literature

Statement: Over Artin algebras, ARC_all <=> GNC_all. Here ARC(A) asserts
projectivity of every finite left M with Ext_A^{>0}(M,M direct_sum A)=0.
The equivalence is universal; fixed ARC(A)=>GNC(A) or ARC(A)=>NC(A)
is not asserted.

Evidence:
- [Source and proof record](notes/2026-07-20-211534-initial-implication-map.md)

Dependencies: none in this catalog.

### 5. Generalized Auslander--Reiten implies Auslander--Reiten locally

Status: proved/agent

Statement: For every Artin algebra A, GARC(A) => ARC(A), with finite modules
on the same side and the numerical cutoff convention for GARC.

Evidence:
- [Source and proof record](notes/2026-07-20-211534-initial-implication-map.md)

Dependencies: none in this catalog.

### 6. Universal GARC implies universal WTC

Status: proved/literature

Statement: If the generalized Auslander--Reiten conjecture holds for every
Artin algebra, then the Wakamatsu tilting conjecture holds for every Artin
algebra. More precisely, for a Wakamatsu tilting bimodule `_S T_R` with
`pd(T_R) < ∞`, GARC for `S` implies that `T_R` is tilting. Since
`S = End_R(T)` need not equal `R`, this records only a universal implication,
not `GARC(R) => WTC(R)`.

Evidence:
- [Source and proof record](notes/2026-07-20-211534-initial-implication-map.md)

Dependencies: none in this catalog.

### 7. Generalized Nakayama implies Auslander--Gorenstein

Status: proved/literature

Statement: For every Artin algebra A, standard left injective-resolution
GNC_L(A) implies AGC(A). Here AGC asserts that the Auslander condition
pd_A E^i(A)<=i for every term of the minimal left regular injective
resolution forces A to be Iwanaga--Gorenstein.

Evidence:
- [Source and proof record](notes/2026-07-21-040114-expanded-map-and-source-audit.md)

Dependencies: none in this catalog.

### 8. Verified tilting and cotilting complement branches

Status: proved/literature

Statement: For a fixed Artin algebra A, let CC_tilt mean finiteness of the
indecomposable complements of every almost-complete tilting module,
and CC_inj-cotilt the injective almost-complete cotilting restriction.
Then WTC(A)=>CC_tilt(A) and GNC_L(A)<=>CC_inj-cotilt(A).
The complement-to-GNC arrow is cross-side as stated in claim 26.

Evidence:
- [Source and proof record](notes/2026-07-21-040114-expanded-map-and-source-audit.md)

Dependencies: 2.

### 9. Kvamme--Marczinzik Co-Gorenstein chain

Status: proved/literature

Statement: For an Artin algebra A, let CoGC_R(A) assert that extension closure
of every right syzygy category Omega^n(mod-A), n>=1, forces right
Co-Gorensteinness. Then GNC_L(A)=>CoGC_R(A)=>NC(A).
The handout's resolution-bound predicate KMC_L(A) equals CoGC_R(A^op),
so GNC_L(A^op)=>KMC_L(A)=>NC(A).

Evidence:
- [Source and proof record](notes/2026-07-21-040114-expanded-map-and-source-audit.md)

Dependencies: none in this catalog.

### 10. Quasi-generator conjecture and Wakamatsu tilting

Status: proved/literature

Statement: For a finite-dimensional algebra A over a field, QGC(A) asserts that
every self-orthogonal n-quasi-generator has projective dimension at most n.
Then QGC(A)=>ARC(A), and WTC_all<=>QGC_all over finite-dimensional
algebras over a field. The equivalence may change the algebra.

Evidence:
- [Source and proof record](notes/2026-07-21-040114-expanded-map-and-source-audit.md)

Dependencies: none in this catalog.

### 11. Fixed-algebra Tachikawa relations

Status: proved/agent

Statement: For a finite-dimensional algebra A, let TC1(A) assert that
Ext_A^{>0}(DA,A)=0 forces self-injectivity. Let TC2(A), for self-injective
A, assert projectivity of every finite self-orthogonal module. Then
ARC(A)=>TC1(A), and ARC(A)<=>TC2(A) when A is self-injective.

Evidence:
- [Source and proof record](notes/2026-07-21-040114-expanded-map-and-source-audit.md)

Dependencies: none in this catalog.

### 12. Gorenstein bimodule conjecture: fixed disjunction and universal equivalence

Status: proved/literature (fixed-algebra statements); proved/agent (universal equivalence)

Statement: For a finite-dimensional algebra A, let GBC(A) assert that
Gorenstein-projectivity of the regular A-bimodule forces self-injectivity.
Then GBC(A)<=>[NC(A) or TC1(A)], and FDC(A)=>GBC(A).
The same GBC predicate is equivalent to existence of n-torsion-free
Auslander--Reiten sequences for every n>=1 forcing self-injectivity.
The disjunction alone gives neither separate fixed-algebra reverse.
Over every fixed field k, GBC_all,k is equivalent to ARC_all,k and hence
to the universal class in 27. This converse changes the algebra.

Evidence:
- [Source and proof record](notes/2026-07-21-040114-expanded-map-and-source-audit.md)
- [Three-fold witness and universal GBC consequence](notes/2026-09-18-184744-marczinzik-tachikawa-first-and-derived-equivalence-audit.md), universal consequences.

Dependencies: 90 (universal converse); 11 (forward implication).

### 13. Injective generation implies big finitistic dimension

Status: proved/literature

Statement: For a finite-dimensional algebra `A` over a field, use left
modules. Let `IG(A)` mean that injectives generate `D(A-Mod)` as a localizing
subcategory, and let `PC(A)` mean that projectives cogenerate it as a
colocalizing subcategory. Then

```text
IG(A) => PC(A^op) => BigFDC_L(A) => FDC_L(A).
```

The opposite algebra on `PC` is essential. Moreover `IG(A)` implies the
bounded `VC_D(A)` and `NuC_D(A)` conditions.

Evidence:
- [Source and proof record](notes/2026-07-21-040114-expanded-map-and-source-audit.md)

Dependencies: none in this catalog.

### 14. Singular-presilting and Gorenstein-projective branch

Status: proved/literature

Statement: For a fixed finite-dimensional algebra `A`, let `SPC(A)` say that
`D_sg(A)` has no nonzero presilting object, and let `GPC(A)` say that every
self-orthogonal finitely generated Gorenstein-projective module is
projective. Then

```text
SPC(A) => ARC(A) => GPC(A).
```

If `A` is Iwanaga--Gorenstein, then all three nodes coincide:

```text
SPC(A) <=> ARC(A) <=> GPC(A).
```

In addition, `GPC(A) <=> GPC(A^op)` for Artin algebras.

Evidence:
- [Source and proof record](notes/2026-07-21-040114-expanded-map-and-source-audit.md)

Dependencies: none in this catalog.

### 15. Fg gives Gorensteinness and ARC in the audited scope

Status: proved/literature

Statement: Let `A` be an indecomposable finite-dimensional algebra over an
algebraically closed field satisfying EHSST's `Fg1+Fg2` finite-generation
hypotheses for a commutative Noetherian graded subalgebra of `HH^*(A)`. Then
`A` is Iwanaga--Gorenstein and satisfies `ARC(A)`. Consequently it also
satisfies `SPC(A)` and `GPC(A)`.

Evidence:
- [Source and proof record](notes/2026-07-21-040114-expanded-map-and-source-audit.md)

Dependencies: 14.

### 16. Finite finitistic extension degree implications

Status: proved/literature

Statement: Let fed(A) be the supremum of finite self-extension degrees. For
left Noetherian rings, UAC(A)=>[fed(A)<infinity]=>FDC_L(A), and
[fed(A)<infinity]=>GARC(A)=>ARC(A).
For Artin algebras, fed(A)=fed(A^op) and finite fed implies GSC.
Under finite left self-injective dimension, finite-FED_L(A)<=>GARC_L(A);
the hypothesis is one-sided.

Evidence:
- [Source and proof record](notes/2026-07-21-040114-expanded-map-and-source-audit.md)

Dependencies: none in this catalog.

### 17. Numerical GARC is refuted and is strictly stronger than ARC

Status: refuted

Statement: Numerical GARC_all is false even for local symmetric algebras over Q.
An eight-dimensional such algebra satisfying ARC admits an indecomposable
nonprojective module Y with stable End(Y)=Q, Ext^1(Y,Y)=Q and
Ext^n(Y,Y)=0 for every n>=2. Thus fixed ARC does not imply numerical GARC.

Evidence:
- [Explicit symmetric witness, exact all-degree calculation and literature antecedent](notes/2026-09-13-085434-square-zero-yoneda-boundary-and-rigid-extension-splitting.md), sections 2-3 and 6.
- [Source and proof record](notes/2026-07-21-040114-expanded-map-and-source-audit.md)

Dependencies: classical-conjecture-campaign:83 (ARC of the witness algebra).

### 18. Side-split finitistic Auslander conjecture

Status: proved/literature

Statement: Let `lFAC(A)` mean that the supremum of the finite small left
Auslander bounds is finite, and define `rFAC(A)` dually. Then

```text
lFAC(A) => FDC_L(A),
rFAC(A) => FDC_L(A^op).
```

At universal level `lFAC_all <=> rFAC_all`, and either named universal
conjecture implies `FDC_all`. FAC is distinct from ARC and from Auslander's
refuted eventual-Ext condition.

Evidence:
- [Source and proof record](notes/2026-07-21-040114-expanded-map-and-source-audit.md)

Dependencies: none in this catalog.

### 19. Boundedness, Proj=Inj, and maximal-self-orthogonal branch

Status: proved/literature for the original arrows; proved/agent for
ARC_all<=>MSOC_all, its formal consequences, the restricted equivalences,
and the relative-injective bound, without independent audit

Statement: For finite right modules over an Artin algebra A, BC bounds the
number of indecomposable types in any self-orthogonal module by |A|;
PIC requires |T|=|A| for Wakamatsu tilting T; MSOC requires every such T
to be maximal self-orthogonal; weak MSOC restricts this to projectively
Wakamatsu tilting T. The literature gives the fixed arrows

    BC=>ARC; PIC=>ARC,GNC; MSOC=>weak MSOC,ARC,GNC; weak MSOC=>ARC.

Universally BC=>PIC and MSOC, and weak MSOC<=>ARC. Claim 86 adds
ARC<=>MSOC over each fixed commutative artinian base, hence PIC=>MSOC.
Universal PIC is also equivalent to equality of the numbers of types in
an Ext-progenerator and an Ext-injective cogenerator of any
extension- and summand-closed finite-module subcategory.

Over each fixed artinian base, universal BC is equivalent to the bound
#ind I(E)<=|P| for every extension- and summand-closed E with an
Ext-progenerator P, where I(E) consists of its Ext-injectives; enough
Ext-injectives is not assumed. For resolving E this equivalence holds
already at fixed A with P=A; testing E=^perp T for self-orthogonal T
suffices. For general E, locally BC(End_A(P)) gives this
bound. Thus universal BC implies that enough Ext-injectives plus a
finite Ext-progenerator always give a finite Ext-injective cogenerator I
with |I|=|P|, without functorial finiteness. This universal existence-and-
equality assertion implies PIC; its reverse to BC is not established.
For E with enough Ext-injectives, universal ARC makes existence of I
equivalent to a finite-support relative injective coresolution of P.
Fixed PIC at End(P) also makes such finite support sufficient,
including equality.

For fixed A, PIC on injective right Wakamatsu modules equals GNC_R(A),
and PIC on projective right Wakamatsu modules equals GNC_L(A).
If A is self-injective, BC(A)<=>PIC(A)<=>TC2(A).
BC restricted to self-orthogonal Gorenstein-projective right modules
is equivalent to GPC_R(A). Thus these universal restrictions have
strength C over each fixed field (27); so does PIC restricted to
Wakamatsu modules admitting a tilting completion (82).

Over each fixed field, write P_d and P_fin for PIC restricted to pd<=d
and finite pd, respectively. Then WTC_all=>P_fin=>P_d=>C for d>=0,
and P_0<=>P_1<=>C. P_d is equivalent to the assertion |M|=|B| for every
self-orthogonal M admitting a proper add(M)-coresolution of B of length
at most d, with no pd_B M hypothesis. No field-uniform constructive
transfer C=>P_fin is recorded here; unrestricted C is now refuted.

Evidence:
- [Source and proof record](notes/2026-07-21-040114-expanded-map-and-source-audit.md)
- [Full four-corner ARC--MSOC transfer](notes/2026-09-17-112426-four-corner-transfer-arc-msoc-equivalence.md)
- [Restricted numerical conjectures and completion boundary](notes/2026-09-17-133601-pic-bc-rank-transfer-and-restricted-equivalences.md)
- [Bounded-pd PIC, numerical quasi-generators and the degree-two gap](notes/2026-09-17-134846-finite-pd-pic-quasigenerator-rank-and-the-degree-two-gap.md)
- [BC controls relative injectives without a known cogenerator](notes/2026-09-17-141951-boundedness-controls-relative-injectives-without-a-cogenerator.md)
- [Finite-support criterion and the restricted FDC consequence](notes/2026-09-17-143300-finite-support-coresolutions-and-finitistic-dimension.md)

Dependencies: 27, 82 (restricted universal identifications); 86 (ARC--MSOC equivalence and formal consequences).

### 20. WTC and the restricted Wakamatsu conjectures

Status: proved/agent

Statement: For self-orthogonal U,T, let X_U consist of modules admitting proper
add(U)-coresolutions, and Y_T of modules admitting proper add(T)-resolutions.
The successive images are in ^perp U and T^perp, respectively.
Conjecture 4.11 of Enomoto, arXiv:2301.13498v2 (called tilt-up in older
notes), says that Wakamatsu tilting T,U with T in X_U, U in Y_T and
U tilting have T tilting. IGWTC asserts that every Wakamatsu
tilting module over an Iwanaga--Gorenstein Artin algebra is tilting.
Over Artin algebras, WTC_all=>Conjecture 4.11_all=>IGWTC_all.
The second arrow also holds at each fixed Iwanaga--Gorenstein algebra.
WTC_all has the source's equivalent exact-category Gorenstein-symmetry
formulation. These original statements are proved/literature.

For right Wakamatsu T_A and Gamma=End_A(T),
pd(_Gamma T)<=id(A_A) and id(_Gamma T)<=id(_A A) whenever the respective
bound is finite. Also |Gamma|=|T_A| and |_Gamma T|=|A|. Consequently,
over each fixed artinian base, PIC restricted to pd<=d implies PIC on
algebras with either regular injective dimension <=d, for every d>=0.
In particular finite-pd PIC implies PIC whenever one regular id is finite.

WTC restricted to modules with both pd and id finite implies IGWTC;
the bound-d restriction implies IGWTC on d-Iwanaga--Gorenstein algebras.
Universally, IGWTC is equivalent to each of: End_A(T) is
Iwanaga--Gorenstein for every Wakamatsu T over Iwanaga--Gorenstein A;
the left little finitistic dimension of every such End_A(T) is finite.
These additional transfers are proved/agent, without independent audit.

Evidence:
- [Source and proof record](notes/2026-07-21-040114-expanded-map-and-source-audit.md)
- [Finite regular id, rank transfer and endomorphism tests](notes/2026-09-17-150912-finite-regular-injective-dimension-and-wakamatsu-rank-transfer.md)
- [Source identification and exact-category attribution audit](notes/2026-09-17-170454-exact-comparison-proof-and-attribution-audit.md)

Dependencies: 2 (finite-findim criterion).

### 21. Additional Enomoto conjectures and finite strata

Status: proved/literature

Statement: Use the finitely generated right-module conventions of Enomoto,
arXiv:2301.13498v2. Let `IGSO_R(A)` be the repository label for the assertion
that every self-orthogonal module over an Iwanaga--Gorenstein Artin algebra
`A` has finite projective dimension, and let `RankWT_R(A)` label the assertion
that every self-orthogonal `T` with `|T|=|A|` is Wakamatsu tilting. Then

```text
IGSO_R(A) => GPC_R(A)          if A is Iwanaga--Gorenstein,
IGSO_R(A) <=> TC2_R(A)         if A is self-injective.
```

If `#ind(T^perp)` is finite, a self-orthogonal `T` is projectively Wakamatsu
tilting, Wakamatsu tilting, maximal self-orthogonal, or of rank `|A|` all at
once. Consequently `RankWT_R` holds for representation-finite Artin
algebras. In that stratum `BC_R`, `PIC_R`, `MSOC_R`, `wMSOC_R`, `ARC_R`, and
`GNC_R` also hold. If the algebra is additionally Iwanaga--Gorenstein, it
satisfies `IGSO_R` and `IGWTC_R`.

The labels `IGSO` and `RankWT` are project notation; the source states both
conjectures without names. Their unrestricted assertions are now refuted:
IGSO by claim 78 and RankWT by claim 67. The implications and positive
strata in this entry remain valid.

Evidence:
- [Source and proof record](notes/2026-07-21-040114-expanded-map-and-source-audit.md)

Dependencies: 14, 19, 20.

### 22. Iwanaga--Gorenstein self-orthogonality chain

Status: proved/agent

Statement: For every Iwanaga--Gorenstein Artin algebra A, with finite right
modules, GARC_R(A)=>IGSO_R(A)=>IGWTC_R(A)=>ARC_R(A), and
ARC_R(A)<=>SPC_R(A)<=>GPC_R(A). All arrows are fixed-algebra.

For any Artin algebra A, self-orthogonal M with Ext_A^{>=2}(M,A)=0
has first syzygy K satisfying Ext_A^{>0}(K,K direct_sum A)=0;
thus ARC_R(A) implies pd M<=1. Consequently, if
id(A_A)<=1, the fixed assertions ARC_R, BC_R, PIC_R, MSOC_R,
"every self-orthogonal module has pd<=1", and "every Wakamatsu tilting
module is 1-tilting" are equivalent. They imply S-tau_R(A).
The opposite bound id(_A A)<=1 already follows without ARC; it is
not an additional conjecture implication (gorenstein-symmetry-proof:1).
Over each fixed artinian base, the BC and PIC restrictions to id(A_A)<=1,
and the IGSO and IGWTC restrictions to Iwanaga--Gorenstein algebras of
self-injective dimension <=1, all have universal strength C from claim 27.
The self-orthogonality conclusion cannot extend to dimension two (78);
unrestricted C=>BC, PIC, GSC or IGWTC is not asserted.

Evidence:
- [Source and proof record](notes/2026-07-21-040114-expanded-map-and-source-audit.md)
- [One-syzygy proof, fixed rank equivalences and symmetry](notes/2026-09-17-145151-arc-boundedness-and-symmetry-in-self-injective-dimension-one.md)
- [Correction: dimension-one symmetry is unconditional](notes/2026-09-17-150912-finite-regular-injective-dimension-and-wakamatsu-rank-transfer.md#attribution-correction-concerning-dimension-one)

Dependencies: 14, 16, 21, 27; 78 only for the dimension-two boundary;
gorenstein-symmetry-proof:1 (unconditional dimension-one symmetry).

### 23. Periodic maximal Cohen--Macaulay modules imply IG self-orthogonality

Status: proved/literature

Statement: Let `A` be a two-sided Noetherian semiperfect
`n`-Iwanaga--Gorenstein ring, using finitely generated right modules. If every
indecomposable nonprojective maximal Cohen--Macaulay module is periodic, then
every module `M` with `Ext_A^u(M,M)=0` for all `u>n` has finite projective
dimension. In particular `IGSO_R(A)` holds.

This applies to CM-finite Iwanaga--Gorenstein rings, monomial
Iwanaga--Gorenstein finite-dimensional quiver algebras (including gentle
algebras), and hypersurface rings. These are verified classes, not new
conjecture-to-conjecture arrows.

Evidence:
- [Source and proof record](notes/2026-07-21-040114-expanded-map-and-source-audit.md)

Dependencies: 21.

### 24. Formal standard-left Nakayama edges

Status: proved/agent

Statement: For every Artin algebra A, standard finite-left-module
SNC_L(A)=>GNC_L(A), and AGC(A)=>NC(A).

Evidence:
- [Source and proof record](notes/2026-07-21-040114-expanded-map-and-source-audit.md)

Dependencies: 7.

### 25. Cross-side finitistic-dimension to strong-Nakayama bridge

Status: proved/literature

Statement: For a finite-dimensional algebra A over a field,
FDC_R(A)=>SNC_L(A) and FDC_L(A)=>SNC_R(A).
Thus FDC_all=>SNC_all. The same-side fixed-algebra arrows are not
established by the audited source.

Evidence:
- [Source and proof record](notes/2026-07-21-040114-expanded-map-and-source-audit.md)

Dependencies: none in this catalog.

### 26. Complement-to-opposite-generalized-Nakayama bridge

Status: proved/literature

Statement: For a basic Artin algebra A and each simple left S, let P_S be the
sum of the projective covers of the other simple types. The following
are equivalent: every P_S has finitely many complements; every P_S has
a sink complement; GNC_D(A)=GNC_L(A^op).
Consequently CC_tilt,L(A)=>GNC_L(A^op).

Evidence:
- [Source and proof record](notes/2026-07-21-040114-expanded-map-and-source-audit.md)

Dependencies: none in this catalog.

### 27. Self-injective transport and universal Nakayama equivalences

Status: proved/literature (all-degree Ext transport and universal equivalences); proved/agent (stable-Hom and finite-range refinements)

Statement: For an Artin algebra Gamma over a fixed commutative artinian base R,
the two-fold trivial extension Lambda=T_2(Gamma) is Frobenius. Its
induction F(X)=Lambda e tensor_Gamma X on finite left modules is fully
faithful, reflects projectivity and preserves stable Hom and composition.
If Ext_Gamma^i(X,Gamma)=0 for 1<=i<=q, then
Ext_Lambda^i(FX,FY)=Ext_Gamma^i(X,Y) for every Y and 0<=i<=q;
q=infinity is allowed. Hence TC2(T_2(Gamma))=>ARC(Gamma), and

    TC1_all,R <=> TC2_all,R <=> ARC_all,R <=> GNC_all,R <=> AGC_all,R
              <=> NC_all,R <=> GPC_all,R.

Over each fixed field k, dim_k Lambda=4 dim_k Gamma. These are universal equivalences.
The finite-range refinement lacks the independent audits of the
all-degree field theorem. TC1 enters through Marczinzik's three-fold
endomorphism transfer (90), not through the two-fold transfer alone.

Evidence:
- Enomoto, [arXiv:2609.19172v1](https://arxiv.org/abs/2609.19172v1), Proposition 2.4, Theorem 3.1 and Corollary 3.4.
- [Marczinzik draft audit and exact Artin-base scope](notes/2026-09-18-184744-marczinzik-tachikawa-first-and-derived-equivalence-audit.md), Theorem 4.1 and Corollary 4.3.
- [Two-fold extension, actual Ext transport and same-field source audit](notes/2026-09-10-163013-two-fold-trivial-extension-and-universal-nakayama-equivalences.md)
- [First-principles proof audit and publication assessment](notes/2026-09-12-225259-two-fold-transfer-proof-audit-and-publication-assessment.md)
- [Source audit of the classical Nakayama--Tachikawa implications](notes/2026-07-21-040114-expanded-map-and-source-audit.md)
- [Formal GPC closure](notes/2026-09-13-101130-completable-wakamatsu-modules-and-complement-finiteness.md), section 8.
- [Finite-range Ext transport and quantitative consequences](notes/2026-09-13-113804-yamagata-morita-reduction-and-uniform-finite-ext-tests.md), section 2.
- [Artin-algebra extension and artin-algebra source audit](notes/2026-09-14-000302-artin-algebra-extension-of-two-fold-transfer.md)

Dependencies: 4, 7, 11, 24, 90.

### 28. Compact Wakamatsu-silting refinement

Status: proved/agent

Statement: For finite left modules over an Artin algebra A, let CWSC(A) assert
that every compact Wakamatsu-silting complex in D^b(mod A) is silting.
Then FDC(A)=>CWSC(A)=>WTC(A), while CWSC_all<=>WTC_all over Artin
algebras and over finite-dimensional algebras over each fixed field.
A normalized counterexample with minimal projective amplitude [-a,0]
gives a Wakamatsu module of projective dimension a over the algebra of
A-module complexes in that interval. Over k this algebra has dimension
(2a+1) dim_k A. The construction changes the algebra.

Evidence:
- [Original source audit](notes/2026-07-21-040114-expanded-map-and-source-audit.md)
- [Actual module construction, Ext comparison, proper coresolution and independent audits](notes/2026-09-10-232849-compact-wakamatsu-silting-and-module-counterexamples.md)

Dependencies: 2.

### 29. Weakly-Gorenstein symmetry implies Gorenstein symmetry

Status: proved/literature

Statement: For an Artin algebra A, let WGSC(A) assert equality of the truth
values of left and right weak Gorensteinness, where left weakly Gorenstein
means Gproj(A)={M:Ext_A^{>0}(M,A)=0} on finite left modules.
Then WGSC(A)=>GSC(A).

Evidence:
- [Source and proof record](notes/2026-07-21-040114-expanded-map-and-source-audit.md)

Dependencies: none in this catalog.

### 30. Conditional projective-cogeneration characterization of symmetry

Status: proved/literature

Statement: For a finite-dimensional algebra A over a field with
id(_A A)<infinity, finite id(A_A) is equivalent to projectives
cogenerating D(A-Mod) as a colocalizing category. The finite left
self-injective-dimension hypothesis is essential.

Evidence:
- [Source and proof record](notes/2026-07-21-040114-expanded-map-and-source-audit.md)

Dependencies: 13.

### 31. Auslander's eventual-Ext condition implies GARC

Status: proved/literature

Statement: For a left Noetherian ring, AC_L asserts that each finite M has a
bound b_M such that eventual Ext_A^i(M,N)-vanishing, for any finite N,
implies vanishing above b_M; UAC uses one bound for all M. Then
UAC_L=>AC_L=>GARC_L=>ARC_L.
For an Artin algebra satisfying AC_L, finite left self-injective
dimension implies finite right self-injective dimension and both FDC sides.
Universally AC_all=>FDC_all via AC(A^e)=>FDC(A); fixed AC_L=>FDC_L
is not established.

Evidence:
- [Source and proof record](notes/2026-07-21-040114-expanded-map-and-source-audit.md)

Dependencies: 5.

### 32. Equivalent Wakamatsu-tilting branch

Status: proved/agent

Statement: For a left Noetherian ring A, EWTC(A) asserts that a finite
self-orthogonal T admitting a finite add(T)-coresolution of A is tilting.
Then AC_L(A)=>GARC_L(A)=>EWTC(A)=>ARC_L(A).
At universal Artin-algebra scope WTC_all<=>EWTC_all; the equivalence
may change the algebra.

Evidence:
- [Source and proof record](notes/2026-07-21-040114-expanded-map-and-source-audit.md)

Dependencies: 5, 31.

### 33. Auslander's universal conjecture is refuted

Status: refuted

Statement: The conjecture that every Artin algebra satisfies `AC` is false,
even for commutative local finite-dimensional self-injective algebras. The
Jorgensen--Sega example recorded by Diveris has `fed(A)=0` while failing AC;
hence it satisfies finite-FED, GARC, ARC, FDC, and GSC but fails AC and UAC.
Thus none of those fixed properties implies AC or UAC. This refuted
“Auslander conjecture” is distinct from the Auslander--Reiten conjecture (which was subsequently refuted over every nonzero commutative ring in `hexagon:2612.03817v1` / `PALOMAR-2026-12-24-000158`).

Evidence:
- [Source and proof record](notes/2026-07-21-040114-expanded-map-and-source-audit.md)

Dependencies: 16, 31.

### 34. Symmetric Auslander condition and GARC

Status: proved/agent

Statement: For a left Noetherian ring A, let SAC_L(A) assert that
Ext_A^{>0}(M,A)=0 and Ext_A^{>>0}(M,M)=0 force Ext_A^{>0}(M,M)=0
for every finite left M. Then SAC_L(A)<=>GARC_L(A).
The commutative Noetherian local scope is proved/literature; the
left-Noetherian extension is proved/agent. SAC does not mean side symmetry.

Evidence:
- [Source and proof record](notes/2026-07-21-040114-expanded-map-and-source-audit.md)

Dependencies: 5.

### 35. Relative finitistic-dimension conjectures

Status: proved/literature

Statement: For the admissible exact structures `F=F_G` used by
Auslander--Solberg, let `Rfindim(A)` say that every individual relative little
finitistic dimension `findim_F(A)` is finite, and let `Gfindim(A)` say that
their single supremum over all such `F` is finite. For a fixed algebra,

```text
Gfindim(A) => Rfindim(A) => FDC(A).
```

Over all Artin algebras, the fixed-structure endomorphism-algebra comparison
of Auslander--Solberg gives

```text
FDC_all <=> Rfindim_all.
```

The reverse direction is universal only. The uniform assertion
`Gfindim_all` is refuted by Auslander-questions Claim 2 and must not be
included in this equivalence. In particular, fixed `FDC(A) => Gfindim(A)`
is false. No fixed `FDC(A) => Rfindim(A)` is asserted.

Evidence:
- [Source and proof record](notes/2026-07-21-040114-expanded-map-and-source-audit.md)
- [Uniform-quantifier correction and Kronecker proof](../auslander-questions/notes/2026-09-07-111356-unbounded-relative-finitistic-dimension.md)

Dependencies: auslander-questions:2 (refutation of the uniform assertion).

### 36. Extension and no-loop branch

Status: proved/literature

Statement: For an Artin algebra A, EC asserts that a simple with nonzero first
self-Ext has nonzero self-Ext in infinitely many degrees; it is also
called the Extreme or Very Strong No Loop Conjecture. Let SNL assert
Ext^1(S,S)=0 for simples of finite pd, and NL its finite-global-dimension
restriction. Then EC=>SNL=>NL; for self-injective A, GARC(A)=>EC(A).
SNL holds for finite-dimensional elementary algebras.

Evidence:
- [Source and proof record](notes/2026-07-21-040114-expanded-map-and-source-audit.md#17-extension-and-no-loop-conjectures)
- [Counterexample to all three unrestricted assertions](../fd-atlas-problem-resolution/notes/2026-12-13-081238-tang-no-loop-audit.md)

Dependencies: 5.

### 37. Extension does not imply GARC

Status: refuted

Statement: Fixed EC(A)=>GARC(A) is false even for local self-injective
finite-dimensional algebras. All local self-injective algebras satisfy
EC, SNL and NL, whereas Schulz's example fails GARC. Thus SNL and NL
also do not imply GARC.

Evidence:
- [Source and proof record](notes/2026-07-21-040114-expanded-map-and-source-audit.md)

Dependencies: 17, 36.

### 38. Igusa--Todorov dimension implications

Status: proved/literature

Statement: For every Artin algebra A,
findim(A)<=phi-dim(A)<=psi-dim(A)<=gldim(A) and
psi-dim(A)<=2 phi-dim(A). Thus finite phi-dimension and finite
psi-dimension are equivalent fixed properties, each implying FDC(A).

Evidence:
- [Source and proof record](notes/2026-07-21-040114-expanded-map-and-source-audit.md)

Dependencies: none in this catalog.

### 39. Igusa--Todorov dimension conjectures are refuted

Status: refuted

Statement: Universal finiteness of phi- and psi-dimension is false over every
field: a 54-dimensional algebra has findim zero and both dimensions
infinite. The separate equalities phi-dim(A)=phi-dim(A^op) and
psi-dim(A)=psi-dim(A^op) are also false for finite-dimensional algebras.

Evidence:
- [Source and proof record](notes/2026-07-21-040114-expanded-map-and-source-audit.md)
- [Current Hanson--Igusa source and independent findim-zero proof](notes/2026-09-09-185059-positive-syzygy-nilpotence-and-frobenius-transport.md)

Dependencies: 38.

### 40. Historical first and second finitistic-dimension conjectures

Status: refuted

Statement: For left modules, FDC1 means BigFindim=findim, FDC2 means finite
findim (the ordinary FDC), and BigFDC means finite BigFindim.
For each A, (FDC1_L and FDC2_L)=>BigFDC_L=>FDC2_L.
FDC1_all is false: for every m>2 a finite-dimensional monomial-relation
algebra has findim_L=m and BigFindim_L=m+1. Neither BigFDC_L nor
FDC2_L implies FDC1_L. FDC2_all and BigFDC_all are now refuted;
the external witnesses are owned by openai-homological-counterexample-audit:3,4.

Evidence:
- [Source and proof record](notes/2026-07-21-040114-expanded-map-and-source-audit.md)
- [Audited external refutation and exact field scope](../openai-homological-counterexample-audit/notes/2026-10-07-085615-consequences-and-repository-impact.md)

Dependencies: 13; openai-homological-counterexample-audit:3,4.

### 41. Delooping, subderived, and derived-delooping chains

Status: proved/agent

Statement: For every Artin algebra A, with delooping invariants taken on
finitely generated right modules,
`BigFindim_L(A) ≤ ddell_R(A) ≤ sub-ddell_R(A) ≤ dell_R(A)`.
Consequently `DLC_R(A) => SubDDLC_R(A) => DDLC_R(A) => BigFDC_L(A) => FDC_L(A)`,
with the opposite-side chain obtained by replacing A with `A^op`.
The ordinary comparison also holds modulewise:
`ddell M≤sub-ddell M` for every finitely generated module M.
The middle inequality is proved/agent; the other numerical inequalities
are proved/literature. Finiteness gives the corresponding universal chain.

Evidence:
- [Source and proof record](notes/2026-07-21-040114-expanded-map-and-source-audit.md)
- [`paper-conjecture-resolutions:9`](../paper-conjecture-resolutions/CLAIMS.md#9-derived-delooping-is-bounded-by-sub-derived-delooping)

Dependencies: 13, 40.

### 42. Delooping and derived-delooping finiteness are refuted

Status: refuted

Statement: The universal delooping-level conjecture is false. Kershaw and
Rickard construct a finite-dimensional algebra with infinite right delooping
level while the opposite algebra has big finitistic dimension one. In that
same example the later derived delooping level is one, so it does not refute
`DDLC_all`, `BigFDC_all`, or `FDC_all`; its sub-derived delooping level is
infinite, so the analogous universal `SubDDLC_all` condition is also refuted.
The separate complex infinite-finitistic-dimension example now refutes
`DDLC_all` through claim 41; it also gives an algebra with infinite right
derived, sub-derived and ordinary delooping levels.

Evidence:
- [Source and proof record](notes/2026-07-21-040114-expanded-map-and-source-audit.md)
- [Audited external refutation and exact field scope](../openai-homological-counterexample-audit/notes/2026-10-07-085615-consequences-and-repository-impact.md)

Dependencies: 41; openai-homological-counterexample-audit:3.

### 43. Snashall--Solberg finite-generation branch

Status: refuted

Statement: Let SS(A) assert finite generation of HH^*(A)/N, with N generated
by homogeneous nilpotent elements. In claim 15's scope, Fg1+Fg2 implies
SS(A). Universal SS is false for finite-dimensional algebras.

Evidence:
- [Source and proof record](notes/2026-07-21-040114-expanded-map-and-source-audit.md)
- [Paper attribution, 1 October 2026](notes/2026-10-01-230025-recent-paper-attributions.md#hochschild): Additional symmetric example; paper statement only; no proof audit in this update.

Dependencies: 15.

### 44. Hochschild-vanishing branch

Status: refuted

Statement: For finite-dimensional algebras, let HC and Han assert that eventual
vanishing of Hochschild cohomology and homology, respectively, forces
finite global dimension. In claim 15's scope, Fg1+Fg2 implies HC
(proved/agent). For symmetric A, HC(A)<=>Han(A).
Both universal conjectures are refuted; Han fails over C even with
HH_n(A)=0 for every n>=1. Fixed SS(A)=>HC(A) is also false.

Evidence:
- [Source and proof record](notes/2026-07-21-040114-expanded-map-and-source-audit.md)
- [Source and proof record](../han-counterexample-paper-review/notes/2026-08-04-133846-v1-audit-and-conjecture-relations.md)

Dependencies: 15, 43.

### 45. Cartan determinant conjecture remains isolated

Status: open

Statement: The Cartan determinant conjecture asserts det C_A=1 for Artin
algebras A of finite global dimension. It remains open; no audited
conjecture-to-conjecture arrow connects it to this thread's main map.

Evidence:
- [Source and proof record](notes/2026-07-21-040114-expanded-map-and-source-audit.md)

Dependencies: none in this catalog.

### 46. Universal left-right and zero-case reductions

Status: proved/literature

Statement: Universally over the classes in the cited source, FDC, BigFDC,
injective generation IG and delooping finiteness DLC are each equivalent
to preservation of that property on passage from A to A^op.
Universal DDLC is equivalent to the assertion
ddell_R(A)=0 => DDLC_L(A) for every A. The dual projective-cogeneration
version of the IG equivalence also holds. These reductions may change
the algebra and give no fixed-algebra reverse arrow.

Evidence:
- [Source and proof record](notes/2026-07-21-040114-expanded-map-and-source-audit.md)

Dependencies: 13, 41.

### 47. Restricted finitistic extension degree on commutative rings

Status: proved/literature

Statement: For a commutative Noetherian ring R of finite Krull dimension, put
extdeg X=sup{i:Ext_R^i(X,X)!=0} and
rfed R=sup{extdeg(M direct_sum R):extdeg(M direct_sum R)<infinity}.
Then rfed R<infinity <=> SAC(R) <=> GARC(R) => ARC(R), and
SAC(R)<=>[rfed R<=dim R]. This rfed differs from fed in claim 16.

Evidence:
- [Source and proof record](notes/2026-07-21-040114-expanded-map-and-source-audit.md)

Dependencies: 34.

### 48. Tau-Hochschild versions of Happel and Han

Status: proved/literature

Statement: For a finite-dimensional k-algebra A with A/J separable, put
tau_n=tau Omega^(n-1) on bimodules,
HH_tau^n(A)=D Hom_{A-A}(A,tau_n A) and
HH_n^tau(A)=Hom_{A-A}(DA,tau_n A), n>=1.
There are degreewise injections HH^n(A)->HH_tau^n(A) and surjections
HH_n^tau(A)->HH_n(A). Thus HC=>tauHC and Han=>tauHan, where the
tau predicates require eventual vanishing to force finite global dimension.
For bound-quiver algebras of infinite global dimension they are equivalent
to infinite co-plus and plus global dimension, respectively.
Both universal tau predicates and both converse arrows remain open.

Evidence:
- [Source and proof record](notes/2026-07-21-040114-expanded-map-and-source-audit.md)
- [Source and proof record](../han-counterexample-paper-review/notes/2026-08-04-133846-v1-audit-and-conjecture-relations.md)

Dependencies: 44.

### 49. Fg implies the periodicity conjecture

Status: proved/literature

Statement: For a finite-dimensional algebra `A`, let `PerC(A)` be the
periodicity property

```text
every simple A-module is periodic
  => Omega_{A^e}^p(A) is isomorphic to A for some p>0.
```

Over an algebraically closed field, the antecedent is equivalently the
standard twisted-periodic condition. In the same field scope, the
EHSST/Green--Snashall--Solberg--Zacharia finite-generation condition gives
the fixed-algebra implication

```text
(Fg1+Fg2)(A) => PerC(A).
```

For self-injective algebras satisfying `Fg`, periodicity is equivalent to
periodicity of all simple modules. The implication `PerC` also holds
for connected eventually-periodic algebras. Over a perfect field, the
Herschend--Iyama question whether every finite-global-dimension twisted
fractionally Calabi--Yau algebra is fractionally Calabi--Yau has an
affirmative answer if and only if `PerC` holds for all trivial extensions of
finite-dimensional finite-global-dimension algebras. This is neither a
fixed-algebra arrow nor an equivalence with full `PerC_all`.

Evidence:
- [Source and proof record](notes/2026-07-21-040114-expanded-map-and-source-audit.md)

Dependencies: 15.

### 50. Two-sided finitistic dimension implies Gorenstein symmetry (corrected)

Status: proved/literature (corrected 2026-07-23)

Statement: For an Artin algebra A, under id(A_A)<infinity one has
findim_L(A)<infinity iff id(_A A)<infinity. Consequently
(FDC_L(A) and FDC_R(A))=>GSC(A), and FDC_all=>GSC_all.
One fixed FDC side supplies only this oriented implication; it does not
establish full GSC(A).

Evidence:
- [Source and proof record](notes/2026-07-21-040114-expanded-map-and-source-audit.md)
- [`gorenstein-symmetry-counterexample note 2026-07-23-115349`](../gorenstein-symmetry-counterexample/notes/2026-07-23-115349-zaks-audit-and-ar-side-correction.md)

Dependencies: 2, 3.

### 51. Dominant-dimension conjectures between FDC and Tachikawa

Status: proved/agent

Statement: Use finite right modules over connected basic nonsemisimple
finite-dimensional algebras. IDPD asserts projectivity of every finite-pd
module of infinite dominant dimension; SGIRes asserts injectivity of every
semi-Gorenstein-injective module of finite proper add(A direct_sum DA)-
resolution dimension. The fixed arrows FDC_R=>IDPD_R and SGIRes_R=>TC1_R
are proved/literature. The additional arrows are
IDPD_R(A)=>NC(A) and IDPD_R(End_A(A direct_sum DA))=>SGIRes_R(A).
Thus universally FDC=>IDPD=>SGIRes=>TC1.

For fixed A, NC is equivalent to projectivity of classical tilting
modules of infinite dominant dimension, also restricting to pd<=1.
If id(A_A)=d<infinity, an ordinary finite add(A direct_sum DA)-resolution
of N and Ext_A^i(DA,N)=0 for 1<=i<=d force N injective.
Left weak Gorensteinness also gives this ordinary-resolution conclusion
for semi-Gorenstein-injective N; so do split local radical-cube-zero
algebras on both sides. In general, an ordinary relative resolution of
such N of length r gives Ext_A^n(N,N)=0 for n>r, and DN Gorenstein-
projective forces N injective. Universal finiteness of finitistic dominant
and codominant dimensions is refuted in this finite-dimensional scope.

Evidence:
- [Source and proof record](notes/2026-07-21-040114-expanded-map-and-source-audit.md)
- [Tilting restriction, costable obstruction and one-sided SGIRes criterion](notes/2026-09-10-231716-dominant-dimension-tilting-and-one-sided-relative-resolutions.md)
- [Weak-Gorenstein criterion and every split short local algebra](notes/2026-09-11-003109-short-local-and-weak-gorenstein-relative-resolutions.md)

Dependencies: 11.

### 52. Co-Gorenstein symmetry reduction and converse guardrail

Status: proved/literature for the symmetry and dimension comparisons;
proved/agent for the Auslander-stratum equivalences

Statement: For an Artin algebra A, use finitely generated modules and
write right-CoGor(A) for Ω∞(mod-A)=Gproj(A), with left-CoGor defined
oppositely. Here Ω∞ means an infinite projective coresolution. Define
CoGSym(A) by right-CoGor(A)⇔left-CoGor(A), and CoGorConv(A) by
bilateral Co-Gorensteinness implying Iwanaga--Gorensteinness. Then
CoGSym(A) implies GSC(A). The side conventions are
id(A_A)<∞⇒right-CoGor(A) and id(_A A)<∞⇒left-CoGor(A); either finite
self-injective dimension together with the opposite Co-Gorenstein
property forces Iwanaga--Gorensteinness.
Under the full Auslander condition, Iwanaga--Gorensteinness, right-CoGor,
and left-CoGor are equivalent. Thus AGC(A) is equivalent to each
conditional assertion ACCoGor_L/R(A) that the Auslander condition
forces the corresponding Co-Gorenstein property. The Auslander
condition itself implies CoGSym(A) and CoGorConv(A), and
[CoGorConv(A)⇒AGC(A)] is equivalent to AGC(A).
Both finite-module universal predicates CoGSym_all and CoGorConv_all
are refuted in Claim 59. The arbitrary-module questions are distinct.

Evidence:
- [Original implication audit](notes/2026-07-21-040114-expanded-map-and-source-audit.md)
- [Category-scope and side correction](notes/2026-09-06-220521-finite-co-gorenstein-asymmetry.md)
- [Auslander-stratum equivalence and correction of the converse edge](../finite-stage-auslander-gorenstein-proof/notes/2026-09-25-224115-co-gorenstein-gap-and-transpose-witness.md)

Dependencies: 7.

### 53. Auslander-condition weak-Gorenstein reformulations

Status: proved/literature

Statement: For an Artin algebra A, let AusCond be the injective-resolution
Auslander condition and ACWG_L/R the conditional assertion that AusCond
forces left/right weak Gorensteinness. Then
AGC(A)<=>ACWG_L(A)<=>ACWG_R(A). These are conditional predicates,
not implications from bare weak-Gorenstein symmetry.

Evidence:
- [Source and proof record](notes/2026-07-21-040114-expanded-map-and-source-audit.md)

Dependencies: 7.

### 54. Self-orthogonal Wakamatsu, faithful, and tau-tilting chain

Status: proved/literature

Statement: For finite left modules over an Artin algebra A, let SFC assert
faithfulness of every self-orthogonal full-rank module, and SτC assert
that every self-orthogonal tau-tilting module is 1-tilting. Then
SWC_L(A)=RankWT_R(A^op)=>SFC_L(A)=>SτC_L(A).
For self-injective A, SFC_L(A)<=>TC2_L(A).
SτC is proved for local, syzygy-finite Gorenstein, representation-finite
and minimal representation-infinite Artin algebras; its universal form is
refuted over every field (via Claim 74 applied to the SNC witnesses in `openai-homological-counterexample-audit` and `auslander-reiten-counterexample:1`; see `self-orthogonal-tau-tilting`). The source's delooping criterion uses End_A(T)^op and is
module-specific, not fixed DLC(A)=>SτC(A).

Evidence:
- [Source and proof record](notes/2026-07-21-040114-expanded-map-and-source-audit.md)

Dependencies: 21.

### 55. Finitistic dimension implies AGC and reformulates it on the Auslander stratum

Status: proved/literature

Statement: For an Artin algebra A, AGC(A) is equivalent to each of the four
conditional assertions that the Auslander condition forces finiteness
of left or right little or big finitistic dimension. On the Auslander
stratum all four dimensions and both self-injective dimensions agree.
In particular FDC_L(A)=>AGC(A) and FDC_R(A)=>AGC(A); no unconditional
reverse is asserted off that stratum.

Evidence:
- [Source and proof record](notes/2026-07-21-040114-expanded-map-and-source-audit.md)

Dependencies: 7, 53.

### 56. Auslander--Reiten-map characterization theorem

Status: proved/literature

Statement: A finite-dimensional algebra over any field is Auslander--Gorenstein
iff its right Auslander--Reiten map is well-defined and bijective.
The map assigns to each indecomposable injective the last nonzero term
of its minimal projective resolution, required to be indecomposable
projective. This characterizes the algebra, rather than the conditional
AGC predicate.

Evidence:
- [Source and proof record](../ar-map-characterization-paper-review/notes/2026-08-05-121233-v1-proof-audit.md)
- [Source and proof record](notes/2026-07-21-040114-expanded-map-and-source-audit.md) (original conjecture and forward implication)

Dependencies: none in this catalog.

### 57. Finite-stage Auslander--Gorenstein strengthening

Status: proved/agent (implication); refuted (universal FSAGC)

Statement: For a finite-dimensional algebra A with s simple types, let FSAGC
assert that (4s-2)-Gorensteinness forces Iwanaga--Gorensteinness, where
the former imposes the Auslander bounds on the first 4s-2 regular
injective terms. Then FSAGC(A)=>AGC(A). Universal FSAGC is refuted by
the infinite-dominant-dimension algebra in openai-homological-counterexample-audit:4;
for monomial algebras the conclusion holds with self-injective dimension
at most 4s-2.

Evidence:
- [Source and proof record](notes/2026-07-21-040114-expanded-map-and-source-audit.md)
- [Audited external refutation and exact field scope](../openai-homological-counterexample-audit/notes/2026-10-07-085615-consequences-and-repository-impact.md)

Dependencies: 7; openai-homological-counterexample-audit:4.

### 58. IG self-orthogonality implies self-orthogonal tau-tilting

Status: proved/agent

Statement: For every Iwanaga--Gorenstein Artin algebra A,
IGSO_L(A)=>SτC_L(A), with finite left modules.

Evidence:
- [Source and proof record](notes/2026-07-21-040114-expanded-map-and-source-audit.md)

Dependencies: 21, 54.

### 59. Finite-module Co-Gorenstein symmetry and converse are false

Status: refuted

Statement: With Claim 52's finitely generated module conventions,
CoGSym_all and CoGorConv_all are false over every field. There is a
six-dimensional radical-square-zero algebra which is left
Co-Gorenstein and not right Co-Gorenstein, with both little finitistic
dimensions zero. There is also a three-dimensional commutative algebra
which is bilaterally Co-Gorenstein and not Iwanaga--Gorenstein, with
both little finitistic dimensions zero. Consequently neither FDC side
implies either CoGSym or CoGorConv. The latter example also refutes
CoGSym⇒CoGorConv and AGC⇒CoGorConv. These statements do not resolve
the corresponding original questions about arbitrary modules.

Evidence:
- [Explicit asymmetry proof and Barrios--Mata source match](notes/2026-09-06-220521-finite-co-gorenstein-asymmetry.md)
- [Kvamme--Marczinzik converse counterexample and implication audit](notes/2026-07-21-040114-expanded-map-and-source-audit.md)

Dependencies: 52, 55.

### 60. AGC as contravariant finiteness of the syzygy intersection

Status: proved/literature

Statement: For an Artin algebra A, let OmegaCap_L(A) be the intersection of
the finite left syzygy categories Omega^n(mod A), n>=1. Then AGC(A)
is equivalent to the conditional assertion that the Auslander condition
forces OmegaCap_L(A) to be contravariantly finite, and to its right-side
analogue. On this stratum the same criterion uses the module Auslander
category or the intersection of all n-torsionfree categories.
OmegaCap is not unconditionally identified with modules admitting a
single infinite projective coresolution.

Evidence:
- [Source and proof record](notes/2026-07-21-040114-expanded-map-and-source-audit.md)

Dependencies: 7.

### 61. AGC as conditional syzygy stability

Status: proved/agent

Statement: Call mod A syzygy-stable if add Omega^d(mod A)=add Omega^(d+1)(mod A)
for some d>=0. For an Artin algebra, AGC is equivalent to the conditional
assertion ACStab_L that the Auslander condition forces left syzygy
stability, and to ACStab_R. The direct finitistic comparisons are
ACStab_L<=>ACFDC_R and ACStab_R<=>ACFDC_L.
For raw properties, syzygy-finite=>syzygy-stable=>DLC on each side.
Raw syzygy stability need not imply Iwanaga--Gorensteinness; universal
raw stability and fixed FDC_L/R=>raw stability on the same side are false.

Evidence:
- [Source and proof record](notes/2026-07-21-040114-expanded-map-and-source-audit.md)

Dependencies: 55, 60.

### 62. Universal Gorenstein symmetry as a virtually-Gorenstein derived-equivalence conjecture

Status: proved/literature for the universal equivalence;
proved/agent for the fixed-algebra equivalence

Statement: For an Artin algebra A, let VGDer(A) assert that finiteness of
either self-injective dimension forces A to be derived equivalent to
a virtually Gorenstein Artin algebra. Then GSC(A)<=>VGDer(A)
(proved/agent), and GSC_all<=>VGDer_all (proved/literature).
Virtually Gorenstein uses equality of the classes of modules of virtually
finite projective and injective dimension. These are conditional
equivalences, not universal virtual Gorensteinness.

Evidence:
- [Source and proof record](notes/2026-07-21-040114-expanded-map-and-source-audit.md)

Dependencies: none in this catalog.

### 63. Finite Wakamatsu cycles transfer to Gorenstein symmetry

Status: proved/agent; no independent audit

Statement: Fix a commutative artinian base R. Let A_i be Artin R-algebras
and _A_(i+1) T_i _A_i finite faithfully balanced Wakamatsu tilting
bimodules, indexed modulo n>=1. Set E=product_i A_i and let C have
components e_i C e_(i+1)=DT_i and all others zero, using standard R-duality.
The square-zero extension B=E direct_sum C has
id(B_B)=max_i pd(_A_(i+1) T_i) and id(_B B)=max_i pd(T_i _A_i),
including infinity. If all right pd are finite and some T_i is not
tilting, B violates Gorenstein symmetry over R.
Consequently universal GSC is equivalent to WTC restricted to modules
whose endomorphism algebra is R-linearly Morita equivalent to the original
algebra, and also to the isomorphic-endomorphism restriction. These
restrictions retain finite right pd. No implication to unrestricted WTC
is asserted.

Evidence:
- [Ordinary coinduction proof, finite-cycle and Morita transfers, and the injective-lift obstruction](notes/2026-09-17-121856-wakamatsu-cycles-and-gorenstein-symmetry.md)

Dependencies: none in this catalog.

### 64. Idempotent Nakayama joins the universal GNC--ARC class

Status: proved/literature

Statement: For an idempotent e in an Artin algebra C, write e'=1-e,
Cbar=C/CeC and Cbar'=C/Ce'C. A Wedderburn context has Cbar'=0 and
grade_C(Cbar)>=2, using right modules. INC_R(C) asserts, for every such
e, that Ext_C^i(Cbar,C)=0 for all i>=0 forces Cbar=0.
Then SNC_R(C)=>INC_R(C), and similarly on the left. Universally over
Artin algebras, SNC_all=>INC_all<=>ARC_all<=>GNC_all; the trace-ideal
formulation INC' is also equivalent. The equivalences may change the
algebra; the constructions preserve finite-dimensionality and the field.

Evidence:
- [Source and proof record](notes/2026-07-21-062422-idempotent-and-yamagata-branches.md)

Dependencies: 4.

### 65. Yamagata reduction to Morita algebras and uniform finite Ext tests

Status: proved/agent; the original YamDom=>NC and stated known classes are proved/literature

Statement: Fix a field k. YamDom_k asserts a finite uniform dominant-dimension
bound for connected non-self-injective algebras with at most n simples,
for every n; YamMorita restricts to endomorphism algebras of generators
over self-injective algebras. UARC_k asserts a bound a(s)>=1 such that
Ext_A^i(X,X direct_sum A)=0 for 1<=i<=a(s) forces projectivity over
every algebra with at most s simples. UTC2 uses only self-Ext over
self-injective algebras. UTC1_k asserts a bound c(s)>=1 such that
Ext_A^i(DA,A)=0 for 1<=i<=c(s) forces self-injectivity for every
algebra with at most s simples. Then
YamDom_k<=>YamMorita_k<=>UTC2_k<=>UARC_k<=>UTC1_k=>C_k.
The Morita reduction takes n simples to at most 2n-1, with no decrease
in dominant dimension. Nondecreasing bounds transform from UTC1 to
UARC by a(s)=max(1,c(3s+1)-1), from UTC1 to YamDom by
f(n)=c(3n-2), and from YamDom to UTC1 by c(s)=max(1,f(2s)-1).
No reverse from ordinary C_k or connection to FDC is established.
YamDom is refuted over every field by claim 94, including among algebras of finite dominant dimension. [Two simples suffice](../yamdom-counterexample/notes/2026-12-31-213210-every-finite-rigidity-length-over-split-local-symmetric-algebras.md). Its monomial bound is still
optimally 2n-2 for n>=2.

Evidence:
- [Quantitative Morita reduction, finite Ext tests and novelty boundary](notes/2026-09-13-113804-yamagata-morita-reduction-and-uniform-finite-ext-tests.md)
- [Finite Tachikawa I transfer and uniform equivalence](notes/2026-09-18-214115-finite-tachikawa-transfer-and-doubled-first-obstruction.md), section 5.
- [Original Yamagata formulation, implication and known-class source audit](notes/2026-07-21-062422-idempotent-and-yamagata-branches.md)
- [Audited external refutation and exact field scope](../openai-homological-counterexample-audit/notes/2026-10-07-085615-consequences-and-repository-impact.md)

Dependencies: 27, 90; openai-homological-counterexample-audit:4.

### 66. Current finite-dimensional scopes of Keller's singular-Hochschild conjecture

Status: proved/agent

Statement: Over an arbitrary field, Keller's specified comparison
`Phi_A:HH_sg^*(A,A)->HH^*(S_dg(A),S_dg(A))`, with right `A`-modules,
is induced by an isomorphism from Wang's left singular Hochschild complex
to the Hochschild complex of `S_dg(A)` in `Ho(B_infinity)` in either scope:
`A` is finite-dimensional split basic, with arbitrary radical multiplication;
or `A` is finite-dimensional with split semisimple quotient and radical
square zero. The latter scope includes nonbasic algebras.

Evidence:
- [`keller-singular-hochschild-proof:6`](../keller-singular-hochschild-proof/CLAIMS.md)
- [`keller-singular-hochschild-proof:1`](../keller-singular-hochschild-proof/CLAIMS.md)
- [Independent dual-cobar audit and finite-stage sign
  correction](../keller-singular-hochschild-proof/notes/2026-09-05-145927-independent-dual-cobar-audit-and-sign-correction.md)
- [Paper attribution, 1 October 2026](notes/2026-10-01-230025-recent-paper-attributions.md#keller): Xi–Zhang split-algebra statement match; prior agent evidence retained; no proof audit in this update.

Dependencies: none in this catalog.

### 67. Full-rank self-orthogonal counterexamples and finite-dimensional equivalence

Status: proved/literature

Statement: Over C there is a basic connected quasi-hereditary algebra with a
faithful basic full-rank pretilting module having no tilting completion
and not Wakamatsu tilting. There is also such an algebra with a
nonfaithful self-orthogonal full-rank finite-pd module with no completion.
Thus universal RankWT=SWC and SFC are refuted.
Over finite-dimensional algebras over each field, RankWT_all<=>SFC_all;
the reverse construction changes the algebra. An all-Artin extension of
that reverse is not asserted.

Evidence:
- [`tilting-completion-paper-review` complete v1 audit](../tilting-completion-paper-review/notes/2026-08-24-113514-v1-complete-proof-audit.md)

Dependencies: 21, 54.

### 68. The Singular Presilting Conjecture is false in positive characteristic

Status: proved/literature

Statement: For every prime p and field K of characteristic p and positive
transcendence degree over F_p, there is a local K-algebra of dimension
2p+2 and radical cube zero with a nonzero singular presilting object.
It satisfies ARC and GPC, so SPC_all and the fixed converses ARC=>SPC
and GPC=>SPC are false. The example is not Iwanaga--Gorenstein.

Evidence:
- [Source and proof record](notes/2026-09-01-131515-xi-zhang-singular-presilting-counterexample-audit.md)

Dependencies: 14.

### 69. Finitistic dimension implies the self-orthogonal tau-tilting conjecture

Status: proved/agent

Statement: For an Artin algebra A and a finite self-orthogonal tau-tilting
left module T, put R=A/Ann_A(T). If findim(mod-R)<infinity or R is right
Co-Gorenstein, T is 1-tilting. Otherwise there are finite right R-modules
L_j with pd L_j=j+1 for every j>=0 and
Ext^1_{R^op}(L_0,R)=Tor_2^A(R,T)!=0.
Consequently FDC_all=>SτC_all over Artin algebras. The finitistic
hypothesis is on the quotient, not on A itself.

Evidence:
- [Source and proof record](notes/2026-09-02-071408-fdc-implies-self-orthogonal-tau-tilting-audit.md) (independent re-audit and map import)
- [`self-orthogonal-tau-tilting:1`](../self-orthogonal-tau-tilting/CLAIMS.md)
- [Source and proof record](../self-orthogonal-tau-tilting/notes/2026-07-21-074451-fdc-obstruction.md) (original proof)

Dependencies: 54, 67.

### 70. Derived delooping can strictly exceed the opposite big finitistic dimension

Status: proved/agent

Statement: Over every field k and for every integer r≥2, let
`A=k<x_1,...,x_r>/(all words of length three)` and
`B=[[k,D(_A A)],[0,A]]`. Then B is connected and basic, with two simple
modules and dimension `2r²+2r+3`, and
`Findim B^op=1`, whereas `q-ddell B=q-dell B=2` for every positive
delooping degree q, using right-module delooping conventions and
arbitrary left modules for `Findim B^op`. In particular Guo–Igusa's
equality `ddell B=Findim B^op` is false already in dimension 15.

Evidence:
- [Proof and source audit](notes/2026-09-06-225605-derived-delooping-exceeds-finitistic-dimension.md)
- [Finite QPA verification](../../results/homological-implications/derived-delooping-gap.md)
- [Paper attribution, 1 October 2026](notes/2026-10-01-230025-recent-paper-attributions.md#delooping): Same equality question, different paper witnesses and an unbounded-gap family; no proof audit in this update.

Dependencies: none in this catalog.

### 71. Projectively Wakamatsu tilting need not be AR tilting

Status: proved/agent

Statement: For every field k and r≥2, set
`B=k[x₁,…,xᵣ]/(xᵢxⱼ : 1≤i,j≤r)`, `A=B[z]/(z²)`, and
`T=Hom_k(A,k)`, using finite right modules. Then T is projectively
Wakamatsu tilting but not AR tilting. Its perpendicular category
`T⊥={N : Ext_A^{>0}(T,N)=0}` consists exactly of the modules whose
restriction to B is injective, equivalently those with
`Ext_A²(T,N)=0`; the simple A-module has no left T⊥-approximation.
This answers Enomoto's existence question at arXiv:2301.13498v2,
TeX lines 564–567, over every field.

Evidence:
- [Proof and literature audit](notes/2026-09-07-092713-projectively-wakamatsu-need-not-be-ar-tilting.md)

Dependencies: none in this catalog.

### 72. Guo's derived-delooping tensor extension is false

Status: proved/agent, using a verified-computationally F_5 certificate

Statement: Over every field k of characteristic five there are split
basic algebras L,B of dimensions 3,10 satisfying
q-dell L=Findim L^op=0 for every q>=1 and ddell B=Findim B^op=1, while
ddell(L tensor_k B)=2>1=Findim((L tensor_k B)^op). Delooping uses finite
right modules and opposite Findim uses arbitrary left modules. This
refutes the derived-equality second-factor variant in Guo's final
Question, part (2), including over algebraically closed fields. The
variant requiring ordinary delooping equality is not settled here.

Evidence:
- [Full proof, finite certificate criterion and scalar extension](notes/2026-09-10-111437-a-counterexample-to-derived-delooping-tensor-additivity.md)
- [Reproducible certificate manifest](../../results/homological-implications/guo-tensor-counterexample.md)

Dependencies: classical-conjecture-campaign:1, classical-conjecture-campaign:45, classical-conjecture-campaign:48.

### 73. The Finitistic Auslander Conjecture is false

Status: refuted

Statement: Universal FAC is false over every field of characteristic not two.
A six-dimensional local algebra with both findim sides zero has finite
modules V_h of infinite pd and lAb(V_h)=LAb(V_h)=h for all h>=1,
so both flAb and FLAb are infinite. Here lAb and LAb are eventual-Ext
bounds against finite and arbitrary targets; flAb and FLAb are the
suprema of finite bounds on finite and arbitrary sources, respectively.
One can take dim V_h=3*2^(h-1), or three over C.
Over C, a fixed sixteen-dimensional algebra with center C and left
findim one has a semibrick of faithful fourteen-dimensional grade-one
ordinary bricks with those same unbounded finite Auslander bounds.

Evidence:
- [Complete independently audited proof](notes/2026-09-10-205257-finitistic-auslander-counterexample.md)
- [Exact source match and proof audits](notes/2026-09-10-205257-finitistic-auslander-source-and-proof-audits.md)
- [Finite QPA verification and certificate manifest](../../results/homological-implications/fac-squaring-gf17.md)

Dependencies: classical-conjecture-campaign:62 (faithful-semibrick refinement only).

### 74. Strong Nakayama witnesses give square-zero self-orthogonal tau-tilting witnesses

Status: proved/agent

Statement: Over each fixed commutative artinian base C, every finite left module
M over an Artin C-algebra R gives an Artin C-algebra B and tau-tilting U
whose square-zero annihilator is isomorphic to M as a C-module, with
Ext_B^1(U,U)=0 and Ext_B^q(U,U)=Ext_R^(q-2)(M,R) for q>=2.
Moreover |B|=|U|=|R|+2|C|, length_C B=length_C R+length_C M+3 length_C C,
and length_C U=length_C R+3 length_C C. If M!=0, U is not 1-tilting.
Consequently SτC_all,C=>SNC_all,C, and SNC_all,C is equivalent to SτC
restricted to square-zero annihilators. Over a field the original
two-corner realization has first positive self-Ext in degree g+2,
of dimension (dim R) dim Ext_R^g(N,R), for a finite-grade right input N.
No fixed-algebra arrow or unrestricted reverse is asserted.
The Artin-base extension has no independent audit.

Evidence:
- [Explicit construction and both directions](notes/2026-09-10-222052-strong-nakayama-to-square-zero-self-orthogonal-tau-tilting.md)
- [Exact first-self-extension formula](notes/2026-09-10-222052-the-first-self-extension-detects-the-regular-grade.md)
- [Independent full audits](notes/2026-09-10-222052-square-zero-grade-and-diagonal-proof-audits.md)
- [Two-vertex realization and universal branch audit; alternative proof not independently audited](notes/2026-09-13-130543-two-vertex-snc-transfer-and-universal-branch-audit.md).
- [Artin-base construction and universal transfer; not independently audited](notes/2026-09-16-185647-artin-base-strong-nakayama-tau-tilting-transfer.md).

Dependencies: 54; self-orthogonal-tau-tilting:5.

### 75. Tensor products do not preserve CM-freeness

Status: refuted

Statement: Over every field there are split four-dimensional CM-free
algebras A and A^op whose sixteen-dimensional tensor product has a
three-dimensional indecomposable nonprojective Gorenstein-projective
module. Thus the Hu--Luo--Xiong--Zhou tensor-CM-free conjecture is false,
including over C. The counterexample already occurs in Kvamme's work;
the independently obtained complete resolution adds no new campaign
resolution.

Evidence:
- [Counterexample, independent proof and exact prior-source match](notes/2026-09-11-012453-cm-free-tensor-counterexample-and-prior-source.md)
- [QPA check over Q and F_2](../../results/homological-implications/cm-free-tensor-witness.md)

Dependencies: none in this catalog.

### 76. Eventual regular Ext does not detect injective dimension

Status: refuted

Statement: Li's Conjecture 3.16 in arXiv:2608.10049v2 is false. There is a
seven-dimensional complex algebra Lambda for which, using RIGHT modules,

    id(Lambda_Lambda)=id(_Lambda Lambda)=infinity,
    dim Ext_Lambda^2(D(Lambda^op),Lambda)=3,
    Ext_Lambda^n(D(Lambda^op),Lambda)=0 for all n>=3,
    sup_i pd_Lambda(E_i)=infinity,

where E_i are the terms of the minimal right regular injective resolution.
Thus the three quantities in the conjecture are (infinity,2,infinity).
For every m>=0 there is also a nine-dimensional complex algebra with exact
triple (infinity,m+2,infinity).

More generally, for every finite-dimensional selfinjective k-algebra S and
finite nonprojective LEFT S-module C, B=[[S,C],[0,k]] has infinite regular
injective dimensions on both sides and

    Ext_B^n(DB,B) = Ext_S^(n-1)(C,C)^(direct_sum(dim_k C+1)), n>=2,

as k-vector spaces, with LEFT B-modules. If r>=1 is the largest nonzero
positive self-Ext degree of C, B^op has Li triple (infinity,r+1,infinity).

Evidence:
- [Counterexample and exact source](notes/2026-09-11-020208-eventual-regular-ext-does-not-detect-injective-dimension.md)
- [General construction and fixed-dimensional family](notes/2026-09-11-020208-fixed-dimensional-algebras-with-arbitrary-regular-ext-cutoffs.md)
- [Independent full audits](notes/2026-09-11-020208-regular-ext-counterexample-independent-audits.md)
- [Bounded QPA verification](../../results/homological-implications/eventual-regular-ext-counterexample.md)

Dependencies: none in this catalog.

### 77. Small quantum full-rank self-orthogonal counterexamples

Status: proved/agent

Statement: Let k contain an element q of infinite multiplicative order,
put S=k<x,y>/(x^2,y^2,xy+qyx), and let C be the LEFT S-module with
basis e,f and xe=ye=f, xf=yf=0. The split basic connected algebra
B=End_S(S direct_sum C), with ordinary composition, has dimension ten
and two simple modules. It admits a faithful self-orthogonal RIGHT
module T of dimension seven with two nonisomorphic indecomposable
summands and infinite projective dimension which is not Wakamatsu tilting.

There is a split basic connected one-point extension Gamma of B of
dimension fourteen, with three simple modules, admitting a self-orthogonal
RIGHT module Z of dimension fourteen with three nonisomorphic
indecomposable summands and infinite projective dimension. Its
annihilator is a one-dimensional square-zero ideal. These are explicit
counterexamples to the Self-orthogonal Wakamatsu-tilting and
Self-orthogonal Faithful conjectures, whose universal statements already
have the prior counterexamples recorded in 67.

Evidence:
- [Complete construction, proof and source comparison](notes/2026-09-11-101710-quantum-full-rank-self-orthogonal-counterexamples.md)
- [Bounded QPA verification and certificate manifest](../../results/homological-implications/quantum-full-rank-counterexamples.md)

Dependencies: none in this catalog.

### 78. Regular quantum endomorphism algebras satisfy ARC but can fail IGSO

Status: proved/agent

Statement: Let S=k<x,y>/(x²,y²,xy+qyx) over any field, q!=0, and let R be
a nonzero finite left S-module whose scalar extension is a sum of
regular pencil modules C(lambda,a) (top-to-radical maps (J_a(lambda),I),
or (I,J_a(0)) at infinity). Then B=End_S(S direct_sum R) has both
self-injective dimensions two. On either side, vanishing of the first
two regular Ext groups and first three self-Ext groups forces projectivity.
In particular B satisfies ARC.
Over algebraically closed k put d=sum_lambda max{a:C(lambda,a)|R},
X_s=Omega_S^s(S/rad S) and F=Hom_S(S direct_sum R,-). For n>=1,
dim Ext_B^n(FX_s,FX_s)=max(n(d-1)-d,0) if d>=2, and is one if d=1.
Every other nonprojective indecomposable GP module has nonzero first self-Ext.
If q has infinite order and R=C(t,1), t!=0, B has dimension ten and
two simples; one right simple L is self-orthogonal of infinite pd.
Its positive regular Ext is one-dimensional only in degree two;
Omega² L is nonprojective GP with first self-Ext k and all higher
self-Ext zero. Thus universal IGSO is refuted, already over Q and C.

Evidence:
- [All-module ARC theorem, relative GP description and exact string self-Ext](notes/2026-09-13-072120-arc-for-regular-quantum-endomorphism-algebras.md)
- [Complete proof, consequences and exact source comparison](notes/2026-09-11-110423-iwanaga-gorenstein-self-orthogonality-counterexample.md)
- [Independent complete audit of the counterexample](notes/2026-09-11-110423-iwanaga-gorenstein-independent-audit.md)
- [Rational QPA certificate and source-audit manifest](../../results/homological-implications/quantum-ig-self-orthogonality.md)

Dependencies: none in this catalog.

### 79. Hereditary-completion characterization

Status: proved/agent

Statement: Let k be algebraically closed, d≥3, and A a finite-dimensional
k-algebra with gldim A≤d and finite-dimensional H=H^0Π, where
Π=Π_(d+1)(A) is its undeformed Calabi–Yau completion. Then Π is
F-liftable in the sense of Hanihara–Iyama if and only if A is hereditary.
Here F=add Π * add Π[1] * ... * add Π[d−1], and F-liftability requires
a silting lift in F for every d-cluster-tilting object of per Π/pvd Π.

Without assuming F-liftability, pass to basic A and put
E=Ext_A^d(DA,A). The quiver of H has no loops, and its new-arrow quiver,
with arrow space E/(rad A·E+E·rad A), is acyclic. If S_i,S_j are
exceptional and Ext_A^r(S_j,S_i)=0 for every r>0, then
Ext_A^1(S_i,S_j) and Ext_A^d(S_i,S_j) cannot both be nonzero;
the full subquiver of H on i,j has no two-cycle. In particular H
has no loops or two-cycles for every triangular A in the stated range.

Evidence:
- [Full proof and exact pre-existing conjecture](notes/2026-09-11-154325-hereditary-completion-characterization.md)
- [Independent full proof and written-integration audit](notes/2026-09-11-154325-hereditary-completion-full-independent-audit.md)
- [Pairwise quiver criterion without F-liftability](notes/2026-09-11-150047-hereditary-completions-for-triangular-algebras.md)
- [Independent pairwise audit](notes/2026-09-11-150047-triangular-completion-independent-audit.md)

Dependencies: none in this catalog.

### 80. A Hopf counterexample to universal silting liftability

Status: proved/agent

Statement: Let k be any field of characteristic two, let
E=k<x,y>/(x²,y²,xyxy+yxyx) have cohomological generator degrees two
and zero differential, and put Π=Ω(DE). Then Π is a smooth connective
bimodule 8-Calabi–Yau dg algebra with H⁰(Π)=k and is not liftable:
per Π/pvd Π has a 7-cluster-tilting object outside the image of all
silting objects of per Π. Thus Hanihara–Iyama's universal liftability
conjecture is refuted. The cluster category has K₀≅Z/8 and a disconnected
cluster-tilting mutation graph. Under its Koszul-dual identification with
pvd E/per E, the canonical object has class 1 and the non-liftable
object has class 3; both are indecomposable.

Evidence:
- [Complete proof and exact source comparison](notes/2026-09-11-122030-hopf-counterexample-to-silting-liftability.md)
- [Independent complete proof audit](notes/2026-09-11-122354-hopf-silting-liftability-independent-audit.md)
- [Exact graded QPA certificate and reproduction record](../../results/homological-implications/hopf-silting-liftability.md)

Dependencies: none in this catalog.

### 81. Infinitely many complements refute Guo's complement conjecture

Status: proved/agent

Statement: Over C, a nine-dimensional algebra has an undeformed completed
4-Calabi--Yau completion Pi admitting Guo's good deformed preprojective
presentation and satisfying HH_0^cont(Pi)=C³, HH_1^cont(Pi)=0.
Its cluster category has a liftable almost-complete 2-cluster-tilting
object with infinitely many indecomposable complements obtained by
silting mutation. This refutes Guo's prediction of exactly three.
The corresponding Calabi--Yau reduction is the cluster category of
C<p,q>/(pq+qp), |p|=|q|=-1, differential zero.

Evidence:
- [Complete proof and exact source comparison](notes/2026-09-11-135504-guo-infinite-complement-counterexample.md)
- [Independent complete proof audit](notes/2026-09-11-135504-guo-complement-independent-audit.md)
- [Exact rational QPA certificate and reproduction record](../../results/homological-implications/guo-infinite-complements.md)

Dependencies: none in this catalog.

### 82. Completable Wakamatsu modules and tilting-complement finiteness

Status: proved/agent

Statement: Let A be an Artin algebra, T a finite right Wakamatsu tilting
module of finite projective dimension, and U a finite self-orthogonal
right module of finite projective dimension with T in add(U). Then
G=Hom_A(U,T) is a self-orthogonal generator over Gamma=End_A(T),
using left Gamma-modules, and G is projective iff U belongs to add(T).
In particular ARC_L(Gamma) implies T is tilting whenever T admits a
tilting completion.

Universally over Artin algebras, and separately over all finite-dimensional
algebras over each fixed field k, the following are equivalent: ARC;
finiteness of the number of indecomposable complements of every
almost-complete tilting module; WTC restricted to modules admitting a
tilting completion; WTC restricted to projective dimension at most one;
and WTC restricted to projective dimension zero. By claim 27 these
assertions join C at fixed-field scope. No fixed-algebra equivalence or
implication to unrestricted WTC or FDC is asserted.

Over each fixed field, a finite-pd Wakamatsu T admits a perfect silting
completion iff it admits a classical tilting-module completion. More
generally, if Q is perfect and T direct_sum Q is presilting, successive
left add(T)-approximation cones produce a finite-pd module V with
T direct_sum V self-orthogonal and thick(T,Q)=thick(T,V).
Either MSOC_R(A) or ARC_L(End_A(T)) forces Q in add(T).
Universally at this scope, this maximality among perfect presilting
objects, and WTC restricted to silting-completable modules, are each
equivalent to C. No general completion existence is asserted.

Evidence:
- [Ordinary Ext transfer, all reverse arrows, sources and novelty caveat](notes/2026-09-13-101130-completable-wakamatsu-modules-and-complement-finiteness.md).
- [Restricted WTC definitions, Cruz specialization, Wei reduction and novelty audit](notes/2026-09-13-102857-restricted-wtc-and-complement-equivalence-novelty-audit.md).
- [Perfect T-biduality, finite mutation descent and silting completion equivalence](notes/2026-09-17-140227-wakamatsu-silting-completions-reduce-to-module-completions.md).

Dependencies: 4, 26, 27.

### 83. Injective Wakamatsu tests encode C together with Gorenstein symmetry

Status: proved/agent

Statement: Fix a field k and use finite left modules over finite-dimensional
k-algebras. In each restriction below, WTC retains the hypotheses that T
is Wakamatsu tilting and pd_A T is finite, and the conclusion that T is
tilting. Universally, the following are equivalent: C and GSC together;
WTC restricted to injective T; WTC restricted to id_A T<=1; and WTC
restricted to T in add(U) for some classical cotilting U. Here C is the
equivalence class in claim 27. No equivalence with unrestricted WTC is
asserted, and no implication C=>GSC is asserted.

For every fixed Artin algebra A, WTC on classical cotilting left modules
is equivalent to the one-sided assertion
S_RL(A): id(A_A)<infinity implies id(_A A)<infinity. Consequently this
cotilting restriction is equivalent to GSC universally. Writing WTC_inj,L(A)
for the injective restriction gives the fixed-algebra implications

```text
(GNC_L(A) and S_RL(A)) => WTC_inj,L(A) => (NC(A) and S_RL(A)).
```

Evidence:
- [Injective tests, cotilting completion, exact sides and source antecedents](notes/2026-09-13-110212-injective-wakamatsu-tests-and-gorenstein-symmetry.md).

Dependencies: 27, 82.

### 84. Projective-injective corners and self-orthogonal dominant modules

Status: proved/agent

Statement: Let A be an Artin algebra, P an additive generator of its
nonzero projective-injective right modules, B=End_A(P), and
F=Hom_A(-,P), with values in left B-modules. For finite right modules
M,N of infinite dominant dimension and all i>=0,
Ext_B^i(FM,FN)=Ext_A^i(N,M). Moreover Ext_B^{>0}(FM,B)=0, and FM is
projective iff M belongs to add(P). Consequently ARC_L(B) forces every
self-orthogonal M of infinite dominant dimension to be projective-injective.
No dominant-dimension hypothesis on A or faithfulness of P is required.

Over all finite-dimensional algebras over each fixed field k, C from
claim 27 is equivalent to each of the following assertions: every
self-orthogonal module of infinite dominant dimension is projective-injective;
IDPD restricted to self-orthogonal modules; and IDPD restricted to
self-orthogonal modules of projective dimension at most one. Both IDPD
restrictions retain finite projective dimension and the conclusion of
projectivity. No implication from C or WTC to unrestricted IDPD is asserted.

Evidence:
- [Evaluation, all-degree Ext comparison, restricted equivalences and novelty boundary](notes/2026-09-13-121049-projective-injective-corners-and-self-orthogonal-dominant-modules.md).

Dependencies: 27, 51.

### 85. Wakamatsu counterexample lifts and universal left–right symmetry

Status: proved/agent

Statement: Fix any field k. For every nonzero finite-dimensional
k-algebra A put N=D(_A A), C=k[epsilon]/(epsilon^2), and
B=[[A,0],[N,C]], where C acts on N through C->k. For every finite
right Wakamatsu tilting A-module T, the right B-module
U=(T,0) direct_sum fB, with f=diag(0,1), is Wakamatsu tilting,
pd_B U=pd_A T, and U is classical tilting iff T is classical tilting.
The algebra B is connected and right Kasch, has center isomorphic
to C, dimension 2 dim_k A+2, one more simple type than A, and
findim_L(B)=0. In particular WTC_L(B) holds and WTC_R(B) implies
WTC_R(A).

Over all finite-dimensional k-algebras, universal WTC is equivalent
to each of: WTC_L(A)=>WTC_R(A) for every A; equality of the two
sides' truth values for every A; WTC_R restricted to findim_L=0;
WTC_R restricted to right-Kasch algebras (even connected with center C);
and the assertion findim_L(A)<infinity=>WTC_R(A) for every A.
Here WTC_R and WTC_L separately assert classical tilting for finite
Wakamatsu tilting modules of finite projective dimension on the
indicated side. For every d>=0 the lift also identifies universal
WTC restricted to pd<=d with its side symmetry and its right-Kasch
restriction. No WTC=>FDC or resolution of WTC is asserted.

For every finite right self-orthogonal X, put jX=(X,0). Then jX direct_sum fB is
self-orthogonal with pd unchanged and rank defect
|jX direct_sum fB|-|B|=|X|-|A|. It is Wakamatsu tilting when X is.
For P=BC or PIC, P_all is equivalent to its restriction to connected
right-Kasch algebras with center C, to its restriction to findim_L=0,
and to each fixed-algebra schema FDC_L(A)=>P(A), WTC_L(A)=>P(A),
or SNC_R(A)=>P(A) for every A. BC and PIC are side-invariant, so
either side can be used in these schemata. These do not prove
FDC_all, WTC_all or SNC_all implies P_all.

Evidence:
- [Proper coresolutions, quotient-tensor descent, automatic opposite side and bounded novelty check](notes/2026-09-13-123023-wakamatsu-counterexample-lifts-and-left-right-symmetry.md).
- [Exact BC/PIC rank-defect transfer and quantifier distinction](notes/2026-09-17-133601-pic-bc-rank-transfer-and-restricted-equivalences.md)

Dependencies: 82, 27 (bounded-pd identifications only).

### 86. Four-corner transfer and universal ARC--MSOC equivalence

Status: proved/agent; no independent audit

Statement: Over each fixed commutative artinian base R,
ARC_all,R<=>MSOC_all,R<=>Ext antisymmetry on basic Wakamatsu tilting
modules <=>absence of proper inclusions add(T) inside add(U) for two
Wakamatsu tilting modules. The Ext relation is T>=U iff Ext^{>0}(T,U)=0;
transitivity is not asserted.
For every finite right Wakamatsu tilting T over an Artin R-algebra A,
put Gamma=End_A(T). The four-corner host Lambda in the evidence has a
fully faithful coinduction F with FX projective iff X is in add(T),
Ext_Lambda^i(FX,FY)=Ext_A^i(X,Y) for i>=0 when Ext_A^{>0}(T,Y)=0,
and Ext_Lambda^i(FX,Lambda)=Ext_A^i(X,T) for i>0.
Thus it transports every MSOC counterexample to an ordinary ARC witness.
Its right and left self-injective dimensions are respectively
max{id(T_A),pd(_Gamma T)} and max{id(_Gamma T),pd(T_A)}, including infinity.
Over k its dimension is 3 dim A+3 dim Gamma+2 dim T.
No fixed ARC(A)=>MSOC(A) is asserted.

Evidence:
- [Construction, all-degree corner adjunctions, projectivity detection and source boundary](notes/2026-09-17-112426-four-corner-transfer-arc-msoc-equivalence.md)
- [Exact self-injective dimensions and the remaining GSC--WTC condition](notes/2026-09-17-120405-four-corner-injective-dimensions-and-the-wakamatsu-gap.md)
- [Formal Ext-antisymmetry equivalence and the implication-map pivot](notes/2026-09-17-124520-wakamatsu-ext-antisymmetry-and-the-map-pivot.md)
- [Recheck of the four-corner transfer used by the exact-category comparison](notes/2026-09-17-170454-exact-comparison-proof-and-attribution-audit.md).

Dependencies: 27 (identification with the other Nakayama--Tachikawa nodes only).

### 87. Exact-category Nakayama--Tachikawa and dimension counterparts

Status: proved/agent; no independent audit; exact GSC/WTC is proved/literature

Statement: Fix a commutative artinian R. Quantify over essentially small,
idempotent-complete, Hom-finite R-linear exact categories E with a
projective generator P and injective cogenerator I, using intrinsic Ext.
Each of the following has universal strength C: exact ARC;
self-orthogonal objects are projective in Frobenius E (exact TC2);
Ext_E^{>0}(I,P)=0 implies E Frobenius (exact TC1);
P injective implies E Frobenius; a projective-injective coresolution
of P implies E Frobenius (exact NC); and exact MSOC, for Wakamatsu
objects defined by proper coresolutions of P. The same holds for exact
GNC: Q in add(I) with an add(Q)-coresolution of P has add(Q)=add(I).
All coresolutions decompose into conflations with cokernels in E.

Exact FDC, SNC and BC have the universal strengths of their ordinary
counterparts, even allowing E with P alone. They assert respectively
finite little intrinsic findim; Ext_E^{>=0}(X,P)=0 implies X=0;
and |X|<=|P| for self-orthogonal X. Structural PIC, |P|=|I|, and
object PIC, |U|=|P| for every Wakamatsu U, each have strength ordinary
PIC. Object WTC (finite-pd Wakamatsu objects are tilting) has strength
ordinary WTC. Both object formulations allow E with P alone.
Exact GSC, pd_E I finite iff id_E P finite, has strength
ordinary WTC, not an established equivalence with ordinary GSC.
These are universal equivalences. Ordinary TC1_all=>TC2_all is now
established separately by 90 and 27; no fixed-algebra reverse is asserted.

Evidence:
- [Definitions, Morita transfer, exact TC1 witness and all reverse implications](notes/2026-09-17-154243-exact-category-nakayama-tachikawa-and-dimension-counterparts.md).
- [Object WTC/PIC, intrinsic dimensions and fixed-category implications](notes/2026-09-17-161628-exact-wakamatsu-rank-and-finitistic-dimension-transfer.md).
- [Proof recheck, existing definitions and attribution assessment](notes/2026-09-17-170454-exact-comparison-proof-and-attribution-audit.md).

Dependencies: 27, 86 (ordinary C and MSOC equivalences); 20 (literature exact GSC/WTC).

### 88. Exact Wakamatsu, bounded rank and restricted finitistic dimension

Status: proved/agent; no independent audit or certified novelty

Statement: Use the exact-category setting of 87, with intrinsic
f(E)=findim(E), g(E)=findim(E^op). At each fixed E, f(E)<infinity
implies object WTC(E), without requiring an injective cogenerator.
If I exists and s=pd_E I<infinity, then f(E)<infinity, object WTC(E),
and id_E P<infinity are equivalent; when they hold,
f(E)=g(E)=pd_E I=id_E P=s and |P|=|I|.

For d>=0 let W_d and P_d denote ordinary universal WTC and PIC
restricted to Wakamatsu modules of pd<=d. Over each fixed artinian R,
W_d is equivalent to each of: exact object WTC restricted to pd<=d;
finite f(E) for every E with pd_E I<=d; f(E)=pd_E I on that class;
every Wakamatsu object in every E with id_E P<=d is d-tilting.
Here d-tilting requires pd<=d and a proper core of P of length <=d.
In particular ordinary WTC is equivalent to exact FDC restricted to
categories with pd_E I finite.

P_d is equivalent to each of: exact object PIC restricted to pd<=d;
structural PIC on E with pd_E I<=d; structural PIC on E with
id_E P<=d; unrestricted object PIC on E with id_E P<=d.
The object versions need only P; I is required in the distinguished-
dimension restrictions. The versions with finite dimensions in place
of <=d also hold. No WTC=>unrestricted PIC or FDC=>BC is established.

Evidence:
- [Morita transfer, sharp dimensions, bounded equivalences and hypothesis boundary](notes/2026-09-17-161628-exact-wakamatsu-rank-and-finitistic-dimension-transfer.md).
- [Audit of all bounded transfers and their literature antecedents](notes/2026-09-17-170454-exact-comparison-proof-and-attribution-audit.md).

Dependencies: 87 (exact-category conventions and comparison).

### 89. Exact Gorenstein Wakamatsu tilting is equivalent to Conjecture 4.11

Status: proved/agent; no independent audit or certified novelty

Statement: Use the exact-category setting of 87. Exact IGWTC asserts
that every Wakamatsu object is tilting whenever both pd_E I and id_E P
are finite. Over each fixed commutative artinian R, exact IGWTC is
equivalent to Enomoto's Conjecture 4.11 as defined in 20. For every d>=0,
the restriction to pd_E I=id_E P<=d is equivalent to that conjecture restricted
to pairs (T,U) with the already-tilting module U of pd<=d.
The bounds d=0 and d=1 each have universal strength C.
Thus WTC=>Conjecture 4.11<=>exact IGWTC=>ordinary IGWTC; neither unrestricted constructive reverse
connecting the middle class to WTC or ordinary IGWTC is established. Claim 99 gives a bounded reverse with a tilting return.

At each fixed Artin algebra A, Conjecture 4.11(A) is equivalent to IGWTC
on X_U(mod-A) for every classical tilting right A-module U.
For each intrinsically Gorenstein E, Conjecture 4.11(End_E(P)) implies
IGWTC(E), with right-module conventions for this endomorphism algebra.

Evidence:
- [Bound-preserving equivalence, finite-resolution lemma and reverse category construction](notes/2026-09-17-163256-exact-gorenstein-wakamatsu-is-tilt-up.md).
- [Proof audit and a checked literature alternative via Wakamatsu duality](notes/2026-09-17-170454-exact-comparison-proof-and-attribution-audit.md).

Dependencies: 20 (Conjecture 4.11 and known arrows); 87, 88 (exact conventions, ARC transfer and intrinsic dimensions).

### 90. Marczinzik's three-fold witness proves universal TC1 implies ARC

Status: proved/literature (all-degree Artin-base theorem); proved/agent (quantitative refinements over a field; no independent audit or certified novelty)

Statement: Fix a commutative artinian ring R and its standard duality D.
For a finite right module M over an artin R-algebra A with
Ext_A^{>0}(M,M direct_sum A)=0, put Gamma=T_3(A),
X=M tensor_A e_1 Gamma and B_M=End_Gamma(Gamma direct_sum X),
using composition multiplication. Then B_M is an artin R-algebra,
domdim B_M=infinity and Ext_B_M^{>0}(D B_M,B_M)=0.
If B_M is self-injective, M is projective. In particular TC1(B_M)
forces M projective and TC1_all,R=>ARC_all,R. No TC1(A)=>ARC(A)
at the original fixed algebra is asserted.

Over each fixed field k, allow Gamma=T_r(A), r>=3. If p>=q>=0,
Ext_A^i(M,A)=0 through p and Ext_A^i(M,M)=0 through q imply
domdim B_M>=q+2 and Ext_B_M^i(D B_M,B_M)=0 through
min(p+1,2q+3). For indecomposable nonprojective M with
Ext_A^{>0}(M,A)=0, let t=inf{i>=1:Ext_A^i(M,M)!=0}.
Then domdim B_M=t+1 and the first nonzero Ext_B_M^i(D B_M,B_M)
occurs in degree 2t+2, with both quantities infinite if t=infinity.
Here B_M is non-self-injective and s(B_M)=r s(A)+1; increasing r
beyond three does not further delay that first degree.

Evidence:
- Marczinzik, *The Nakayama conjecture, Tachikawa's first conjecture and derived equivalences*, supplied draft dated September 18, 2026, Theorem 4.1, pp. 2--6.
- [Preserved PDF identity, complete transfer audit and conventions](notes/2026-09-18-184744-marczinzik-tachikawa-first-and-derived-equivalence-audit.md).
- [Finite-range comparison and exact first nonzero regular Ext degree](notes/2026-09-18-214115-finite-tachikawa-transfer-and-doubled-first-obstruction.md), sections 1--4.
- [Paper attribution, 1 October 2026](notes/2026-10-01-230025-recent-paper-attributions.md#equivalences): Enomoto–Marczinzik v2 global implication attribution; no proof audit in this update.

Dependencies: none in this catalog; the note supplies the quantitative proof and classical sources.

### 91. Universal Nakayama is equivalent to the Chen--Xi derived-invariance conjecture

Status: proved/literature

Statement: Over finite-dimensional algebras over each fixed field k,
the following universal assertions are equivalent: NC_all,k;
TC1_all,k; every algebra of infinite dominant dimension is a Morita
algebra; NC(A)<=>NC(End_A(U)) for every classical tilting right module U;
invariance of the truth of NC(A) under k-linear bounded derived
equivalences; invariance of finiteness of dominant dimension under those
equivalences (Chen--Xi). Here a Morita algebra is End_S(V) for a finite
generator-cogenerator V over a self-injective algebra S. These assertions
join the class in 27; the derived statements are not extended to arbitrary
artinian base rings.

Evidence:
- Marczinzik, supplied September 18, 2026 draft, Theorem 5.1 and Corollary 5.2, pp. 7--9.
- [Proof audit and checked Chen--Xi/Xi--Zhang dependencies](notes/2026-09-18-184744-marczinzik-tachikawa-first-and-derived-equivalence-audit.md), Section 5 audit.
- [Paper attribution, 1 October 2026](notes/2026-10-01-230025-recent-paper-attributions.md#equivalences): Enomoto–Marczinzik v2 derived-invariance equivalence attribution; no proof audit in this update.

Dependencies: 90 (TC1=>ARC); 27 (universal Nakayama equivalences).

### 92. Gendo-symmetric restriction with dominant and left finitistic dimensions two

Status: proved/agent; no independent audit or certified publication novelty

Statement: Over each fixed field k, for any nonzero finite-dimensional A
put S=T(A), let A be the quotient right S-module, and set
B(A)=End_S(S direct_sum A), with composition multiplication.
This gendo-symmetric algebra has dimension 5 dim A and 2s(A) simple
types, and is connected if A is. For f selecting A and e selecting S,
F=- tensor_A fB is exact and fully faithful, preserves all Ext between
transported modules, and satisfies pd_B FM=pd_A M, including for
arbitrary modules. For finite self-orthogonal T, U=FT direct_sum eB
is self-orthogonal, has the same projective dimension and rank defect,
is Wakamatsu tilting if T is, and is classical tilting iff T is.
Moreover id(_B B) is finite iff id(_A A) is finite, with
id(_B B)<=2 id(_A A)+2 in the finite case, and id(A_A)<=id(B_B).

Each of FDC, BigFDC, WTC, BC, PIC and GSC over all finite-dimensional
k-algebras is equivalent to its restriction to the algebras B(A),
and hence to its restriction to gendo-symmetric algebras. The WTC
reduction preserves every fixed input projective-dimension bound.
These are separate restrictions of the respective conjectures, not
equivalences between them. SNC witness transport fails in degree zero.

More sharply, put C(A)=[[A,0],[DA,k[epsilon]/(epsilon^2)]], with
epsilon acting trivially on DA, and H(A)=B(C(A)). Then H is connected,
domdim H=findim_L H=Findim_L H=2, and both self-injective dimensions
are infinite. Its center is local with radical cube zero and radical
square of dimension one; dim H=10 dim A+10 and s(H)=2s(A)+2.
The composite right-module embedding preserves arbitrary projective
dimensions; the self-orthogonal/Wakamatsu lift preserves rank defect,
projective dimension and tilting termination. Each of FDC_R, BigFDC_R,
WTC_R, BC_R and PIC_R retains its universal strength on the H(A),
hence on the class with these restrictions. GSC already holds on H(A)
and is not included in this sharper reduction. For every n>=1 there is
such an H of dimension 20n+20 with a right module of projective dimension n.

Evidence:
- [Explicit blocks, exact embedding, Wakamatsu lift and descent, and oriented GSC reduction](notes/2026-09-18-215655-gendo-symmetric-hosts-for-finitistic-wakamatsu-and-symmetry.md).
- [External statement comparison](notes/2026-10-23-075749-october-literature-comparisons-and-citation-updates.md#gorenstein-symmetry-reductions): Tang, [hexagon:2610.00396v1](https://hexagonmath.org/2610.00396v1), reports the matching GSC construction and inequalities only; no external proof audit or evidence upgrade.
- [Sharp left big and little bound, dominant dimension, self-injective dimensions, center and universal transport](notes/2026-09-18-221345-dominant-dimension-two-hosts-with-fixed-left-finitistic-dimension.md).

Dependencies: 85 (triangular Wakamatsu lift).

### 93. Strong no-loop does not imply Extension

Status: refuted

Statement: Both fixed-algebra implications SNL(A) ⇒ EC(A) and NL(A) ⇒ EC(A) fail among elementary algebras over every field of characteristic zero.

Evidence:

- [The vertex simples and restriction to the central subalgebra](../extension-conjecture-proof/notes/2026-11-30-213851-tang-extension-counterexample-audit.md#canonical-implications)

Dependencies: 36, extension-conjecture-proof:100.

### 94. Nine simples and unbounded finite dominant dimension over every field

Status: proved/agent

Statement: For each field k and integer s≥4 invertible in k there is a connected eight-simple symmetric algebra with an indecomposable nonprojective module whose first positive self-extension is in degree 3s−7. Its nine-simple generator endomorphism algebra has dominant dimension and maximum simple grade both 3s−6. A 25-simple nonselfinjective algebra has first positive Ext(DB,B) in degree 6s−12. For the optimal simple count see [the split local construction](../yamdom-counterexample/notes/2026-12-31-213210-every-finite-rigidity-length-over-split-local-symmetric-algebras.md). For different methods and degrees see [seven-simple and 19-simple families](../yamdom-counterexample/notes/2026-12-31-211939-seven-simples-and-unbounded-finite-dominant-dimension.md).

Evidence: [Nine simples and unbounded finite dominant dimension over every field](notes/2026-12-02-233529-nine-simple-yamagata-over-every-field.md).

Dependencies: 65, 90, [Negative-degree calculation and symmetric transfer over the original field](../auslander-reiten-counterexample/notes/2026-10-09-081633-symmetric-tachikawa-over-infinite-order-fields.md) (twist comparison).

### 95. Arbitrary free Grothendieck ranks over a commutative four-dimensional algebra

Status: proved/agent

Statement: Over every field the local symmetric algebra R=k[x,y]/(x²,y(y−x)) has, for each positive r, a thick subcategory of Dᵇ(mod R) containing per R with Grothendieck group free of rank r+1. A fixed four-simple 1-Iwanaga–Gorenstein algebra with no nonperfect presilting objects also gives arbitrarily large finite free ranks.

Evidence: [Arbitrary free Grothendieck ranks over a commutative four-dimensional algebra](notes/2026-12-02-233812-thick-ranks-over-every-field.md).

Dependencies: none.

### 96. No-loop does not imply strong no-loop

Status: proved/agent

Statement: Among finite-dimensional F₂-algebras the fixed-algebra implication NL(A) ⇒ SNL(A) fails. Numerical GARC(A) does not imply NL(A), SNL(A) or EC(A) in this class.

Evidence: [Fixed-algebra deductions from the finite-global-dimension example](../fd-atlas-problem-resolution/notes/2026-12-13-081238-tang-no-loop-audit.md#field-scope-and-further-consequences).

Dependencies: 36, fd-atlas-problem-resolution:86.

### 97. Strong Nakayama and ARC over each fixed field

Status: proved/agent

Statement: Over finite-dimensional algebras over each fixed field, universal SNC, GNC and ARC are constructively equivalent. In the new direction a nonzero finite right module of grade g gives a one-dimensional injective right simple of grade ≥g+1 over another algebra over the same field, including g=∞. No same-algebra reverse implication or extension to arbitrary Artin bases is asserted.

Evidence: [Determinant and wedge transfer](../auslander-reiten-counterexample/notes/2026-12-16-153518-a-determinant-and-a-wedge-turn-any-strong-nakayama-witness-into-a-scalar-arc-witness.md), [ordinary wedge](../auslander-reiten-counterexample/notes/2026-12-16-153307-the-two-axes-are-a-wedge-of-arbitrary-derived-endomorphism-algebras.md).

Dependencies: 4, 24, auslander-reiten-counterexample:18.

### 98. Exact Boundedness and ARC can hold without either count

Status: proved/agent

Statement: Over every field there are opposite exact categories E and F
as in claim 87, each with finite P,I. In F every object has finite pd
but findim is infinite. BC and ARC hold, while a projective Wakamatsu
object fails tilting and both structural and object PIC fail. Up to
additive closure F has exactly one tilting object of each nonnegative
pd. In E findim is zero and object WTC holds, yet BC and both counting
assertions fail. The numbers of projective and injective types differ by
one. In fixed ordinary module categories over each field, FDC and WTC
together do not imply PIC or BC, and PIC does not imply BC, even at
finite global dimension for the latter separation.

Evidence:

[Stable shifts, exact separations and tilting objects](notes/2026-12-31-194631-fixed-exact-separations-and-tilting-in-every-degree.md).
Constructing subagent coxeter. No independent audit or owner check.

Dependencies: 87, 88 (conventions), auslander-reiten-counterexample:1,
boundedness-counterexample:84.

### 99. Ordinary Gorenstein hosts and exact categories with pointwise finite pd

Status: proved/agent

Statement: In claim 89 assume End_E(I) returns to End_E(P) by a finite
chain of tilting modules, each next algebra the preceding endomorphism
algebra. Then E embeds fully faithfully and exactly into finite modules
over an ordinary Iwanaga–Gorenstein algebra, preserving Ext and both
dimensions. Wakamatsu objects transfer with unchanged pd, summand-count
defect and tilting status. The common dimension bound includes the pd
along the return. Thus through each bound ordinary IGWTC has exactly the
strength of exact IGWTC with such a bounded return, or just with
Morita-equivalent endomorphism algebras. Separately the WTC and structural
PIC transfers in claim 88 for pd_E I≤d still hold with every object
required to have finite pd, so finite global dimension there has the
strength of ordinary WTC restricted to pd≤d.

Evidence:

[Induction over a cycle and intersection with finite pd](notes/2026-12-31-194758-ordinary-gorenstein-hosts-and-pointwise-finite-pd.md).
Constructing subagent coxeter. No independent audit or owner check.

Dependencies: 63, 87, 88, 89.
