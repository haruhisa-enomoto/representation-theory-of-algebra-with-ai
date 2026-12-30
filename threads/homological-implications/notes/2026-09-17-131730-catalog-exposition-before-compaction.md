# Catalog exposition preserved during compaction

Date: 2026-09-17T13:17:30+09:00
Agent: /root
Type: editorial preservation; no new mathematical evidence

The owner requested compact durable statements in CLAIMS.md. This note
preserves the expanded entries that were shortened, together with legacy
provenance fields. It is a historical record, not a second current catalog.
Use [CLAIMS.md](../CLAIMS.md) for current statements and coordinates and the
original evidence notes below for proofs. No proof was reverified and no
evidence status was upgraded by this refactor.

The fixed and universal VGDer equivalences, formerly 62 and 63, are
consolidated at 62 with their separate evidence grades. The finite-cycle
transfer formerly at 178 now occupies 63. All other coordinates are
unchanged; historical notes retain their original numbering.

The surviving entries retain distinct fixed-algebra or universal scopes,
evidence grades, reusable constructions, quantitative results or exact
obstructions. Explicit witness presentations and auxiliary formulas omitted
from their compact statements remain in this record and their primary notes.

## Former entry 1: Happel's side-normalized finitistic-dimension chain

Status: proved/literature

Statement: Let `A` be a finite-dimensional algebra over an algebraically
closed field, and use finitely generated left `A`-modules. Let `FDC_L(A)`
mean `findim(_A mod) < ∞`; let `VC_D(A)` be
`K^b(add(D(A_A)))⊥ = 0`; let `NuC_D(A)` say that every nonzero left module
`X` has `Ext_A^i(D(A_A),X) != 0` for some `i >= 0`; and let `GNC_D(A)` be
the restriction of that condition to simple left modules. Then

```text
FDC_L(A) => VC_D(A) => NuC_D(A) => GNC_D(A) => NC(A).
```

Under duality `GNC_D(A)` is the standard left injective-resolution condition
`GNC_L(A^op)`, not `GNC_L(A)`. The final node is the ordinary Nakayama
conjecture; its left/right formulations agree. This claim therefore does not
identify the two fixed-algebra GNC sides.

Evidence:
- [`2026-07-21-040114-expanded-map-and-source-audit.md`](../notes/2026-07-21-040114-expanded-map-and-source-audit.md)

Dependencies: none
Date: 2026-07-20T22:21:46+09:00
Agent: codex
Type: literature

## Former entry 2: provenance

Date: 2026-07-20T21:15:34+09:00
Agent: codex
Type: literature

## Former entry 3: One-sided Wakamatsu tilting has cross-side consequences

Status: proved/literature

Statement: Let `WTC_L(A)` assert that every Wakamatsu tilting finitely
generated left `A`-module of finite projective dimension is tilting, and define
`WTC_R(A)` dually. Let `DWTC_L(A)` be the cotilting half: a Wakamatsu tilting
left module of finite injective dimension is cotilting. Artin duality gives
`DWTC_L(A)<=>WTC_R(A)`. For a fixed Artin algebra the two halves give

```text
WTC_L(A) => GNC_R(A),
WTC_R(A) => GNC_L(A),
WTC_L(A) => [id(A_A)<infinity => id(_A A)<infinity],
WTC_R(A) => [id(_A A)<infinity => id(A_A)<infinity].
```

Consequently `(WTC_L(A) and WTC_R(A)) => GSC(A)`, and universal validity of
one chosen side gives `WTC_all => GNC_all, GSC_all` by applying it also to
`A^op`. The one-sided fixed arrows `WTC_L(A)=>GNC_L(A)` and
`WTC_L(A)=>GSC(A)` are not established by this source. Claim 26 shows that
the tilting-complement route also lands on the opposite-side node
`GNC_D(A)=GNC_L(A^op)`, not on same-side `GNC_L(A)`.

Evidence:
- [`2026-07-21-040114-expanded-map-and-source-audit.md`](../notes/2026-07-21-040114-expanded-map-and-source-audit.md)

Dependencies: none
Date: 2026-07-21T04:01:14+09:00
Agent: codex
Type: literature

## Former entry 4: Universal GNC--ARC equivalence

Status: proved/literature

Statement: Over the class of Artin algebras, the generalized Nakayama
conjecture holds for every algebra if and only if the Auslander--Reiten
conjecture holds for every algebra. Here `ARC(A)` says that a finitely generated
left module `M` with
`Ext_A^i(M,M ⊕ A) = 0` for every `i > 0` is projective. This is a
universal equivalence and does not assert `GNC(A) <=> ARC(A)` for a fixed `A`.
Together with fixed `GNC(A) => NC(A)`, it gives

```text
ARC_all <=> GNC_all => NC_all.
```

No audited source establishes `ARC(A) => NC(A)` for one fixed algebra. The
Müller and Auslander--Reiten arguments pass to an endomorphism algebra.

Evidence:
- [`2026-07-20-211534-initial-implication-map.md`](../notes/2026-07-20-211534-initial-implication-map.md)

Dependencies: none
Date: 2026-07-20T21:15:34+09:00
Agent: codex
Type: literature

## Former entry 5: Generalized Auslander--Reiten implies Auslander--Reiten locally

Status: proved/agent

Statement: For every Artin algebra `A`, `GARC(A) => ARC(A)`. Indeed, the
`n = 0` instance of GARC says exactly that
`Ext_A^i(M,M ⊕ A) = 0` for all `i > 0` implies
`pd_A(M) <= 0`.

Evidence:
- [`2026-07-20-211534-initial-implication-map.md`](../notes/2026-07-20-211534-initial-implication-map.md)

Dependencies: none
Date: 2026-07-20T21:15:34+09:00
Agent: codex
Type: proof

## Former entry 6: provenance

Date: 2026-07-20T21:15:34+09:00
Agent: codex
Type: literature

## Former entry 7: Generalized Nakayama implies Auslander--Gorenstein

Status: proved/literature

Statement: Let `A` be an Artin algebra and use finitely generated left
modules. Let `GNC_L(A)` be the standard injective-resolution generalized
Nakayama condition. Let `AGC(A)` say that if the terms `E^i(A)` in the
minimal injective resolution of `_A A` satisfy `pd_A E^i(A) <= i` for all
`i`, then `A` is Iwanaga--Gorenstein. Then

```text
GNC_L(A) => AGC(A).
```

Tang--Huang give the argument directly. The other arrows in their displayed
standard-left chain have different evidence grades and are recorded separately
in claims 24 and 25.

Evidence:
- [`2026-07-21-040114-expanded-map-and-source-audit.md`](../notes/2026-07-21-040114-expanded-map-and-source-audit.md)

Dependencies: none
Date: 2026-07-20T22:21:46+09:00
Agent: codex
Type: literature

## Former entry 8: Verified tilting and cotilting complement branches

Status: proved/literature

Statement: For a fixed Artin algebra `A`, let `CC_tilt(A)` say that every
almost-complete tilting module has only finitely many non-isomorphic
indecomposable complements. Let `CC_inj-cotilt(A)` be the analogous statement
restricted to injective almost-complete cotilting modules. Then

```text
WTC(A) => CC_tilt(A),
GNC_L(A) <=> CC_inj-cotilt(A).
```

Together with claim 2 this gives `FDC_L(A) => WTC(A) => CC_tilt(A)`. Claim
26 corrects the reported complement bridge to the exact cross-side statement
`CC_tilt,L(A) => GNC_D(A)=GNC_L(A^op)`.

Evidence:
- [`2026-07-21-040114-expanded-map-and-source-audit.md`](../notes/2026-07-21-040114-expanded-map-and-source-audit.md)

Dependencies: 2
Date: 2026-07-20T22:21:46+09:00
Agent: codex
Type: literature

## Former entry 9: Kvamme--Marczinzik Co-Gorenstein chain

Status: proved/literature

Statement: Let `A` be an Artin algebra. Let `CoGC_R(A)` be the conjectural
conditional assertion that if every right syzygy category
`Omega^n(mod-A)` is extension closed for `n >= 1`, then `A` is right
Co-Gorenstein. Then, for a fixed algebra,

```text
GNC_L(A) => CoGC_R(A) => NC(A).
```

The mixed sides are intentional: the source's projective-resolution form of
GNC on right modules is dual to the standard left injective-resolution GNC.
The resolution-bound `KMC_L(A)` in the 2019 handout is exactly
`CoGC_R(A^op)`: Kvamme--Marczinzik's finite-stage theorem identifies its
injective-dimension bounds with extension closure of all syzygy categories,
and its conclusion with the Co-Gorenstein conclusion. Consequently

```text
GNC_L(A^op) => KMC_L(A) => NC(A).
```

The opposite algebra is load-bearing. The handout's unqualified same-side
arrow `GNC_L(A) => KMC_L(A)` is not supplied by the cited primary source.

Evidence:
- [`2026-07-21-040114-expanded-map-and-source-audit.md`](../notes/2026-07-21-040114-expanded-map-and-source-audit.md)

Dependencies: none
Date: 2026-07-20T22:21:46+09:00
Agent: codex
Type: literature

## Former entry 10: Quasi-generator conjecture and Wakamatsu tilting

Status: proved/literature

Statement: For a finite-dimensional algebra `A` over a field, let `QGC(A)`
say that every self-orthogonal `n`-quasi-generator has projective dimension
at most `n`. Then `QGC(A) => ARC(A)` for a fixed algebra. Over all
finite-dimensional algebras over a field,

```text
WTC_all <=> QGC_all.
```

The equivalence is universal only: both directions may replace `A` by an
endomorphism algebra. The published 2024 version, not arXiv v1, is the source
for the reverse implication.

Evidence:
- [`2026-07-21-040114-expanded-map-and-source-audit.md`](../notes/2026-07-21-040114-expanded-map-and-source-audit.md)

Dependencies: none
Date: 2026-07-20T22:21:46+09:00
Agent: codex
Type: literature

## Former entry 11: Fixed-algebra Tachikawa relations

Status: proved/agent

Statement: For a finite-dimensional algebra `A`, let `TC1(A)` say that
`Ext_A^i(D(A_A),A)=0` for all `i>0` forces `A` to be self-injective. For a
self-injective `A`, let `TC2(A)` say that every self-orthogonal finitely
generated module is projective. Then

```text
ARC(A) => TC1(A),
A self-injective: ARC(A) <=> TC2(A).
```

The first implication follows by applying ARC to `D(A_A)`: it has no positive
self-extensions because it is injective. For self-injective `A`, the
`Ext_A^{>0}(M,A)` part of ARC is automatic, so ARC and TC2 are identical.
The reported universal relation with NC has a different evidence grade and is
recorded in claim 27. In particular, no fixed `NC(A) => TC1(A)` is asserted.

Evidence:
- [`2026-07-21-040114-expanded-map-and-source-audit.md`](../notes/2026-07-21-040114-expanded-map-and-source-audit.md)

Dependencies: none
Date: 2026-07-20T22:21:46+09:00
Agent: codex
Type: proof

## Former entry 12: Gorenstein bimodule conjecture is a disjunctive node

Status: proved/literature

Statement: For a fixed finite-dimensional algebra `A`, let `GBC(A)` be the
assertion that the regular `A`-bimodule is Gorenstein-projective only if `A`
is self-injective. Then

```text
GBC(A) <=> (NC(A) or TC1(A)).
```

Thus `NC(A) => GBC(A)` and `TC1(A) => GBC(A)`. The reverse equivalence is a
logical disjunction and does not yield `GBC(A) => NC(A)` or
`GBC(A) => TC1(A)` separately. The same fixed-algebra node is equivalent in
strength to the conjecture that existence of `n`-torsion-free
Auslander--Reiten sequences for every `n>=1` forces `A` to be self-injective.
Moreover `FDC(A) => GBC(A)` for a fixed algebra.

Evidence:
- [`2026-07-21-040114-expanded-map-and-source-audit.md`](../notes/2026-07-21-040114-expanded-map-and-source-audit.md)

Dependencies: none
Date: 2026-07-20T22:21:46+09:00
Agent: codex
Type: literature

## Former entry 13: provenance

Date: 2026-07-20T22:21:46+09:00
Agent: codex
Type: literature

## Former entry 14: provenance

Date: 2026-07-20T22:21:46+09:00
Agent: codex
Type: literature

## Former entry 15: provenance

Date: 2026-07-20T22:21:46+09:00
Agent: codex
Type: literature

## Former entry 16: Finite finitistic extension degree implications

Status: proved/literature

Statement: Write `finite-FED(A)` for `fed(A)<∞`, where `fed` is the supremum
of finite self-extension degrees. For a left Noetherian ring,

```text
UAC(A) => finite-FED(A) => FDC_L(A),
finite-FED(A) => GARC(A) => ARC(A).
```

For an Artin algebra, `finite-FED(A) => GSC(A)`, using
`fed(A)=fed(A^op)` and the one-sided conclusion on both sides. GARC on only
one side does not by itself give full Gorenstein symmetry. If the left
self-injective dimension is finite, Diveris's theorem strengthens the second
line to

```text
finite-FED_L(A) <=> GARC_L(A).
```

Only the displayed one-sided finite injective dimension is needed for this
equivalence; on an Iwanaga--Gorenstein algebra it applies on both sides.

Evidence:
- [`2026-07-21-040114-expanded-map-and-source-audit.md`](../notes/2026-07-21-040114-expanded-map-and-source-audit.md)

Dependencies: none
Date: 2026-07-20T22:21:46+09:00
Agent: codex
Type: literature

## Former entry 17: Numerical GARC is refuted and is strictly stronger than ARC

Status: refuted

Statement: The universal modern numerical generalized Auslander--Reiten
conjecture GARC_all is false even for local symmetric algebras over Q.
For S=Q<x,y>/(x^2,y^2,xy+2yx), C=T(S), and the left S-module N with
basis v,w and xv=yv=w, xw=yw=0, the four-dimensional module
Y=C tensor_S N is indecomposable and nonprojective, has End_st-C(Y)=Q,
Ext_C^1(Y,Y)=Q, and Ext_C^n(Y,Y)=0 for every n>=2. Thus its nonzero
positive Yoneda ideal is square-zero. The eight-dimensional symmetric
quantum complete intersection C satisfies ARC, so the implication
ARC(C) => GARC(C) fails even in this symmetric setting.

Evidence:
- [Explicit symmetric witness, exact all-degree calculation and literature antecedent](../notes/2026-09-13-085434-square-zero-yoneda-boundary-and-rigid-extension-splitting.md), sections 2-3 and 6.
- [`2026-07-21-040114-expanded-map-and-source-audit.md`](../notes/2026-07-21-040114-expanded-map-and-source-audit.md)

Dependencies: 164 for ARC of C; the displayed witness is checked directly
in the note and the symmetric ext-finite phenomenon is already in the literature.

## Former entry 18: provenance

Date: 2026-07-20T22:21:46+09:00
Agent: codex
Type: literature

## Former entry 19: Boundedness, Proj=Inj, and maximal-self-orthogonal branch

Status: proved/literature for the original arrows; proved/agent for
ARC_all<=>MSOC_all and its new formal consequences, without independent audit

Statement: Use the finitely generated right-module conventions of Enomoto,
arXiv:2301.13498v2. For a fixed Artin algebra `A`, let `BC_R(A)`, `PIC_R(A)`,
`MSOC_R(A)`, and `wMSOC_R(A)` denote respectively the boundedness,
Proj=Inj, maximal self-orthogonal, and weak maximal self-orthogonal
conjectures defined in that paper. The fixed-algebra arrows are

```text
BC_R(A) => ARC_R(A),
PIC_R(A) => ARC_R(A) and GNC_R(A),
MSOC_R(A) => wMSOC_R(A), ARC_R(A), and GNC_R(A),
wMSOC_R(A) => ARC_R(A).
```

At universal level,

```text
BC_all => PIC_all and MSOC_all,
PIC_all => MSOC_all <=> wMSOC_all <=> ARC_all.
```

The forward BC arrows and the reverse ARC-to-wMSOC arrow pass to an
endomorphism algebra. They do not assert fixed `BC_R(A) => PIC_R(A)` or fixed
`ARC_R(A) => wMSOC_R(A)`. Also `PIC_all` is equivalent to the exact-category
rank equality for Ext-progenerators and Ext-injective cogenerators stated in
Proposition 5.5.

The full ARC--MSOC equivalence in claim 177 holds over each fixed
commutative artinian base, including every fixed field. Its construction
changes the algebra and does not assert fixed ARC_R(A)=>MSOC_R(A).

Evidence:
- [`2026-07-21-040114-expanded-map-and-source-audit.md`](../notes/2026-07-21-040114-expanded-map-and-source-audit.md)
- [Full four-corner ARC--MSOC transfer](../notes/2026-09-17-112426-four-corner-transfer-arc-msoc-equivalence.md)

Dependencies: 177 for the full ARC--MSOC equivalence and the resulting
PIC_all=>MSOC_all; none for the original literature arrows.

## Former entry 20: WTC and the restricted Wakamatsu conjectures

Status: proved/literature

Statement: For a self-orthogonal module `U`, let `X_U` consist of the modules
`X` admitting an exact `add(U)`-coresolution
`0 -> X -> U^0 -> U^1 -> ...` whose successive images lie in `^perp U`.
For a self-orthogonal `T`, let `Y_T` consist of the modules `Y` admitting an
exact `add(T)`-resolution `... -> T_1 -> T_0 -> Y -> 0` whose successive
images lie in `T^perp`. Enomoto's tilt-up conjecture says that Wakamatsu
tilting modules `T,U` with `T in X_U`, `U in Y_T`, and `U` tilting have `T`
tilting. His `IGWTC` says that every Wakamatsu tilting module over an
Iwanaga--Gorenstein Artin algebra is tilting.

Over all Artin algebras,

```text
WTC_all => tilt-up_all => IGWTC_all.
```

The first arrow is universal only: its exact-category realization may replace
the algebra by an endomorphism algebra. The second arrow is the globalization
of a genuine fixed-algebra implication: for every Iwanaga--Gorenstein Artin
algebra `A`, `tilt-up_R(A) => IGWTC_R(A)`, by taking `U=D(A)`. The same source
also gives an equivalent-strength exact-category Gorenstein-symmetry
formulation of `WTC_all`.

Evidence:
- [`2026-07-21-040114-expanded-map-and-source-audit.md`](../notes/2026-07-21-040114-expanded-map-and-source-audit.md)

Dependencies: none
Date: 2026-07-20T22:21:46+09:00
Agent: codex
Type: literature

## Former entry 21: provenance

Date: 2026-07-20T22:21:46+09:00
Agent: codex
Type: literature

## Former entry 22: Iwanaga--Gorenstein self-orthogonality chain

Status: proved/agent

Statement: Let `A` be an Iwanaga--Gorenstein Artin algebra and use finitely
generated right modules. Then

```text
GARC_R(A) => IGSO_R(A) => IGWTC_R(A) => ARC_R(A)
                                      <=> SPC_R(A)
                                      <=> GPC_R(A).
```

For the first arrow, put `d=id(A_A)`. If `M` is self-orthogonal, then
`Ext_A^i(M,M+A)=0` for `i>d`; GARC with cutoff `d` gives finite projective
dimension. For the second, every Wakamatsu tilting module is self-orthogonal,
so IGSO gives it finite projective dimension, and Mantese--Reiten's
fixed-algebra criterion makes it tilting. For the third, if `M` is an ARC
test module, then `A+M` is Wakamatsu tilting. IGWTC gives `pd(M)<infinity`,
while `Ext_A^{>0}(M,A)=0` and the finite-projective-dimension Ext formula force
`pd(M)=0`. The last equivalences are claim 14 on the
Iwanaga--Gorenstein stratum. No endomorphism algebra is introduced in any of
these fixed-algebra arrows.

Evidence:
- [`2026-07-21-040114-expanded-map-and-source-audit.md`](../notes/2026-07-21-040114-expanded-map-and-source-audit.md)

Dependencies: 14, 16, 21
Date: 2026-07-20T22:21:46+09:00
Agent: codex
Type: proof

## Former entry 23: provenance

Date: 2026-07-20T22:21:46+09:00
Agent: codex
Type: literature

## Former entry 24: Formal standard-left Nakayama edges

Status: proved/agent

Statement: For every Artin algebra `A`, using finitely generated left
modules,

```text
SNC_L(A) => GNC_L(A),
AGC(A) => NC(A).
```

The first implication is the restriction of SNC to simple modules together
with the standard simple-module formulation of GNC. For the second, if all
terms in the minimal injective resolution of `_A A` are projective, then the
Auslander condition holds. AGC makes `A` Iwanaga--Gorenstein; finite injective
dimension together with the minimal all-projective injective resolution forces
that resolution to have length zero, so `A` is self-injective.

Evidence:
- [`2026-07-21-040114-expanded-map-and-source-audit.md`](../notes/2026-07-21-040114-expanded-map-and-source-audit.md)

Dependencies: 7
Date: 2026-07-20T22:21:46+09:00
Agent: codex
Type: proof

## Former entry 25: Cross-side finitistic-dimension to strong-Nakayama bridge

Status: proved/literature

Statement: Let `A` be a finite-dimensional algebra over a field. Yamagata's
proof gives the cross-side fixed-algebra implications

```text
FDC_R(A) => SNC_L(A),
FDC_L(A) => SNC_R(A).
```

Indeed, after applying `Hom_A(-,A)` to a left projective resolution, the
finite-projective-dimension module to which the finitistic bound is applied is
a **right** module. Consequently the same source gives `FDC_all => SNC_all`
at universal scope. It does not prove the same-side fixed statement
`FDC_L(A) => SNC_L(A)` reported by Tang--Huang. That candidate remains
unverified, and it cannot be recovered by silently assuming the still-open
fixed left-right finiteness symmetry of finitistic dimension.

Evidence:
- [`2026-07-21-040114-expanded-map-and-source-audit.md`](../notes/2026-07-21-040114-expanded-map-and-source-audit.md)

Dependencies: none
Date: 2026-07-20T22:21:46+09:00
Agent: codex
Type: literature

## Former entry 26: Complement-to-opposite-generalized-Nakayama bridge

Status: proved/literature

Statement: Work with finitely generated left modules over a basic Artin
algebra `A`. For every simple left module `S`, let `P_S` be the direct sum of
the projective covers of all simple modules not isomorphic to `S`. Unger's
exact author-level restatement of the Happel--Unger result gives the
equivalence

```text
every P_S has finitely many complements
  <=> every P_S has a sink complement
  <=> GNC_D(A)=GNC_L(A^op).
```

Because every `P_S` is an almost-complete partial tilting module,

```text
CC_tilt,L(A) => GNC_D(A)=GNC_L(A^op).
```

The original proceedings chapter remains inaccessible after the recorded
public and Benson searches, but the later source states the exact theorem and
explicitly attributes it to that chapter. Its convention is load-bearing:
the injective cogenerator is `D(A_A)`, visually verified on the prepared
source page because extraction drops the subscript. Thus the same-side
`CC_tilt,L(A)=>GNC_L(A)` reported by Mantese--Reiten is not used.

Evidence:
- [`2026-07-21-040114-expanded-map-and-source-audit.md`](../notes/2026-07-21-040114-expanded-map-and-source-audit.md)

Dependencies: none
Date: 2026-07-20T22:21:46+09:00
Agent: codex
Type: literature

## Former entry 27: Self-injective transport and universal Nakayama equivalences

Status: proved/agent

Statement: Fix any field k and nonzero finite-dimensional k-algebra Gamma.
Let Lambda=T_2(Gamma) be the two-fold trivial extension with diagonal
blocks Gamma, off-diagonal blocks D Gamma, and both off-diagonal products
zero. It is Frobenius of dimension 4 dim_k Gamma, with Nakayama
automorphism exchanging its two blocks. For e=diag(1,0), put
F(X)=Lambda e tensor_Gamma X, using finite left modules.

For any X with Ext_Gamma^{>0}(X,Gamma)=0 and every finite Y,
Ext_Lambda^n(FX,FY)=Ext_Gamma^n(X,Y) naturally for every n>=0.
On all finite modules F is fully faithful, reflects projectivity,
and preserves stable Hom and composition. In particular it preserves
indecomposability and ordinary and stable endomorphism rings.

More generally, for any finite q>=0, regular-Ext vanishing only in
degrees 1 through q gives the same Ext comparison in degrees 0 through q,
with Y still unrestricted. The finite-range extension is proved/agent;
it has not received the independent audits of the all-degree theorem.

Thus TC2(T_2(Gamma)) implies ARC(Gamma). Universally over all
finite-dimensional algebras over the same fixed field k,

```text
TC2_all,k <=> ARC_all,k <=> GNC_all,k <=> AGC_all,k <=> NC_all,k
```

Universal GPC over the same field is also equivalent to these assertions.
Each of these implies TC1_all,k. The same transfer and the same
equivalence of TC2, ARC, GNC, AGC and NC (with TC2 implying TC1) hold
over all artin R-algebras for each fixed commutative artinian ring R,
with D=Hom_R(-,E) for E an injective envelope of R/rad R; the field
statement is the case R=k. The GPC equivalence is recorded only over a
field. The equivalences do not assert fixed-algebra equivalences or
resolve any of the conjectures.

Evidence:
- [Two-fold extension, actual Ext transport and same-field source audit](../notes/2026-09-10-163013-two-fold-trivial-extension-and-universal-nakayama-equivalences.md)
- [First-principles proof audit and publication assessment](../notes/2026-09-12-225259-two-fold-transfer-proof-audit-and-publication-assessment.md)
- [Source audit of the classical Nakayama--Tachikawa implications](../notes/2026-07-21-040114-expanded-map-and-source-audit.md)
- [Formal GPC closure](../notes/2026-09-13-101130-completable-wakamatsu-modules-and-complement-finiteness.md), section 8.
- [Finite-range Ext transport and quantitative consequences](../notes/2026-09-13-113804-yamagata-morita-reduction-and-uniform-finite-ext-tests.md), section 2.
- [Artin-algebra extension and artin-algebra source audit](../notes/2026-09-14-000302-artin-algebra-extension-of-two-fold-transfer.md)

Dependencies: 4, 7, 11, 24; the source-matched universal
NC=>TC2 implication and fixed-field scope are recorded in the note.

## Former entry 28: Compact Wakamatsu-silting refinement

Status: proved/agent

Statement: Use finite left modules. For a fixed Artin algebra A, let
CWSC(A) assert that every compact Wakamatsu-silting complex in
D^b(mod A) is silting. The source-matched fixed-algebra implications are

    FDC(A) => CWSC(A) => WTC(A).

At universal Artin-algebra scope, CWSC_all iff WTC_all. The same
equivalence holds over all finite-dimensional algebras over each fixed
field k, with the field unchanged.

More precisely, let P in degrees [-a,0] be a minimal projective
representative of a normalized compact Wakamatsu-silting complex T,
with P^{-a} nonzero. There is a Wakamatsu-tilting module W over the
algebra of A-module complexes in this interval, with pd_B W=a, such
that W tilting implies T silting. Over k this algebra is
B=A tensor_k k(-a->...->0)/(paths of length two), of dimension
(2a+1) dim_k A. Thus a CWSC counterexample produces a WTC counterexample
over this explicit algebra. No fixed CWSC(A) iff WTC(A) is asserted.

Evidence:
- [Original source audit](../notes/2026-07-21-040114-expanded-map-and-source-audit.md)
- [Actual module construction, Ext comparison, proper coresolution and independent audits](../notes/2026-09-10-232849-compact-wakamatsu-silting-and-module-counterexamples.md)

Dependencies: 2.

## Former entry 29: Weakly-Gorenstein symmetry implies Gorenstein symmetry

Status: proved/literature

Statement: Let `WGSC(A)` say that the fixed Artin algebra `A` is left weakly
Gorenstein if and only if it is right weakly Gorenstein, where left weakly
Gorenstein means
`Gproj(mod A) = {M | Ext_A^{>0}(M,A)=0}` and the right notion is dual. Then

```text
WGSC(A) => GSC(A).
```

The proof is fixed-algebra: finite self-injective dimension on one side makes
`A` weakly Gorenstein on the corresponding side; WGSC transfers weak
Gorensteinness, and the Gorenstein-projective-dimension criterion gives finite
self-injective dimension on the other side.

Evidence:
- [`2026-07-21-040114-expanded-map-and-source-audit.md`](../notes/2026-07-21-040114-expanded-map-and-source-audit.md)

Dependencies: none
Date: 2026-07-21T04:01:14+09:00
Agent: codex
Type: literature

## Former entry 30: Conditional projective-cogeneration characterization of symmetry

Status: proved/literature

Statement: Let `A` be a finite-dimensional algebra over a field and assume
`id_A(_A A)<infinity`. Then

```text
id_{A^op}(A_A)<infinity
    <=> Coloc_{D(A-Mod)}(Proj A) = D(A-Mod).
```

In the project notation this is the conditional equivalence between the
remaining Gorenstein-symmetry conclusion and `PC_L(A)`. Applying the theorem
to `A^op` gives the side-reversed statement. The hypothesis is essential;
this is not an unconditional `GSC(A) => PC_L(A)`.

Evidence:
- [`2026-07-21-040114-expanded-map-and-source-audit.md`](../notes/2026-07-21-040114-expanded-map-and-source-audit.md)

Dependencies: 13
Date: 2026-07-21T04:01:14+09:00
Agent: codex
Type: literature

## Former entry 31: Auslander's eventual-Ext condition implies GARC

Status: proved/literature

Statement: Let `AC_L(A)` be Auslander's eventual-Ext condition for a
left-noetherian ring: every finitely generated left module `M` has a bound
`b_M` such that eventual vanishing of `Ext_A^i(M,N)` implies vanishing above
`b_M`, for every finitely generated `N`. Then

```text
UAC_L(A) => AC_L(A) => GARC_L(A) => ARC_L(A).
```

Christensen--Holm's theorem gives finite projective dimension together with
`pd_A(M)=sup{i | Ext_A^i(M,A)!=0}`; under the GARC cutoff hypothesis this is
at most the cutoff. For an Artin algebra satisfying `AC_L(A)`, finite left
self-injective dimension also implies finite right self-injective dimension
and finiteness of both little finitistic dimensions. However, fixed
`AC_L(A) => FDC_L(A)` is explicitly open. Only the universal implication
`AC_all => FDC_all` is known, via `AC(A^e) => FDC(A)`.

Evidence:
- [`2026-07-21-040114-expanded-map-and-source-audit.md`](../notes/2026-07-21-040114-expanded-map-and-source-audit.md)

Dependencies: 5
Date: 2026-07-21T04:01:14+09:00
Agent: codex
Type: literature

## Former entry 32: Equivalent Wakamatsu-tilting branch

Status: proved/agent

Statement: Let `EWTC(A)` say that every self-orthogonal finitely generated
module `T` admitting a finite exact coresolution
`0 -> A -> T_0 -> ... -> T_n -> 0`, with each `T_i` in `add(T)`, is tilting.
For a left-noetherian ring,

```text
AC_L(A) => GARC_L(A) => EWTC(A) => ARC_L(A).
```

The first arrow is claim 31. For the middle arrow, the finite coresolution and
self-orthogonality give eventual vanishing of
`Ext_A^i(T,T+A)`; qualitative GARC gives finite projective dimension, the
missing tilting axiom. The final arrow is the `n=0` case. At universal level,

```text
WTC_all <=> EWTC_all,
```

but both directions pass to `End_A(T)^op`; no fixed
`WTC(A) <=> EWTC(A)` or `GARC(A) => WTC(A)` is asserted.

Evidence:
- [`2026-07-21-040114-expanded-map-and-source-audit.md`](../notes/2026-07-21-040114-expanded-map-and-source-audit.md)

Dependencies: 5, 31
Date: 2026-07-21T04:01:14+09:00
Agent: codex
Type: proof

## Former entry 33: provenance

Date: 2026-07-21T04:01:14+09:00
Agent: codex
Type: literature

## Former entry 34: Symmetric Auslander condition and GARC

Status: proved/agent

Statement: Define `SAC_L(A)` by requiring that

```text
Ext_A^{>0}(M,A)=0 and Ext_A^{>>0}(M,M)=0
    => Ext_A^{>0}(M,M)=0
```

for every finitely generated left module. For a left-noetherian ring,

```text
SAC_L(A) <=> GARC_L(A).
```

The equivalence is stated and proved in the literature for commutative
Noetherian rings. The same dimension-shifting proof uses no commutativity or
locality and gives the displayed left-noetherian statement; this expanded
scope is therefore graded `proved/agent`. Here “symmetric” is part of the
historical name and does not assert left-right symmetry. On commutative
Noetherian local rings the equivalence is `proved/literature`.

Evidence:
- [`2026-07-21-040114-expanded-map-and-source-audit.md`](../notes/2026-07-21-040114-expanded-map-and-source-audit.md)

Dependencies: 5
Date: 2026-07-21T04:01:14+09:00
Agent: codex
Type: proof

## Former entry 36: Extension and no-loop branch

Status: proved/literature

Statement: For a fixed Artin algebra `A`, let `EC(A)` say that a simple
module `S` with `Ext_A^1(S,S)!=0` has nonzero self-extensions in infinitely
many degrees. This is the same node originally called the Extreme No Loop
Conjecture and later called the Very Strong No Loop Conjecture. Let `SNL(A)`
say that a simple of finite projective dimension
has no first self-extension; and let `NL(A)` be the finite-global-dimension
restriction. Then

```text
EC(A) => SNL(A) => NL(A).
```

For a self-injective Artin algebra there is also the fixed implication

```text
GARC(A) => EC(A).
```

`SNL` is a theorem for finite-dimensional elementary algebras, hence for
finite-dimensional algebras over an algebraically closed field. `EC` remains
open in general. The withdrawn arXiv:1309.0304v4 is not evidence: its author
withdrew it because the crucial cohomological-finiteness claim for a dga is
wrong.

Evidence:
- [`2026-07-21-040114-expanded-map-and-source-audit.md`](../notes/2026-07-21-040114-expanded-map-and-source-audit.md)

Dependencies: 5
Date: 2026-07-21T04:01:14+09:00
Agent: codex
Type: literature

## Former entry 37: Extension does not imply GARC

Status: refuted

Statement: The fixed converse `EC(A) => GARC(A)` is false even for local
self-injective finite-dimensional algebras. Every such local algebra satisfies
EC: for its unique nonprojective simple, a minimal infinite projective
resolution stays nonzero and applying `Hom_A(-,S)` kills all differentials.
Schulz's local self-injective algebra satisfies this condition but fails GARC.
Since SNL and NL are automatic on a self-injective algebra, neither of those
conditions implies GARC either. No implication between EC and ARC/TC2 in
either direction is asserted.

Evidence:
- [`2026-07-21-040114-expanded-map-and-source-audit.md`](../notes/2026-07-21-040114-expanded-map-and-source-audit.md)

Dependencies: 17, 36
Date: 2026-07-21T04:01:14+09:00
Agent: codex
Type: proof

## Former entry 38: Igusa--Todorov dimension implications

Status: proved/literature

Statement: For every Artin algebra `A`, the Igusa--Todorov dimensions satisfy

```text
findim(A) <= phi-dim(A) <= psi-dim(A) <= gldim(A).
psi-dim(A) <= 2 phi-dim(A).
```

Consequently the fixed conditions `finite-psi-dim(A)` and
`finite-phi-dim(A)` are equivalent and give

```text
finite-psi-dim(A) <=> finite-phi-dim(A) => FDC(A).
```

Thus either universal finiteness conjecture would imply `FDC_all`.

Evidence:
- [`2026-07-21-040114-expanded-map-and-source-audit.md`](../notes/2026-07-21-040114-expanded-map-and-source-audit.md)

Dependencies: none
Date: 2026-07-21T04:01:14+09:00
Agent: codex
Type: literature

## Former entry 39: Igusa--Todorov dimension conjectures are refuted

Status: refuted

Statement: The universal conjectures that every Artin algebra has finite
`phi`-dimension or finite `psi`-dimension are both false. Hanson--Igusa give a
54-dimensional algebra S over every field with infinite `phi`-dimension
and findim S=0; the inequality in claim 38 also forces infinite
`psi`-dimension. Thus every finite-pd S-module is projective. A
separate conjecture that `phi-dim(A)=phi-dim(A^op)` is also false; Barrios--Mata
give a finite-dimensional counterexample. The analogous equality
`psi-dim(A)=psi-dim(A^op)` is false as well: Mata's thesis computes a
radical-square-zero family with unequal values. These refutations do not
reverse or invalidate the sufficient implications in claim 38.

Evidence:
- [`2026-07-21-040114-expanded-map-and-source-audit.md`](../notes/2026-07-21-040114-expanded-map-and-source-audit.md)

- [Current Hanson--Igusa source and independent findim-zero proof](../notes/2026-09-09-185059-positive-syzygy-nilpotence-and-frobenius-transport.md)

Dependencies: 38

## Former entry 40: Historical first and second finitistic-dimension conjectures

Status: refuted

Statement: For finitely generated left modules, write

```text
FDC1_L(A): BigFindim_L(A) = findim_L(A),
FDC2_L(A): findim_L(A) < infinity,
BigFDC_L(A): BigFindim_L(A) < infinity.
```

Thus `FDC2_L(A)` is the conjecture now ordinarily called `FDC_L(A)`. For
every fixed algebra the formal relations are

```text
(FDC1_L(A) and FDC2_L(A)) => BigFDC_L(A) => FDC2_L(A).
```

The universal first conjecture is false, already for finite-dimensional
monomial-relation algebras. Such examples have finite but unequal big and
little finitistic dimensions, so neither `BigFDC_L(A)` nor `FDC2_L(A)` alone
implies `FDC1_L(A)`. The second conjecture and the big finitistic-dimension
conjecture remain open for finite-dimensional algebras. The primary 1992
Huisgen--Zimmermann paper is source-audited: its summary and introduction
state the left-module conventions and the values
`findim_L(A)=m`, `BigFindim_L(A)=m+1` (reusable text lines 12--30), and
Theorem E plus its remark realize every pair `(m,m+1)` for `m>2` by a
finite-dimensional monomial-relation algebra (lines 478--489).

Evidence:
- [`2026-07-21-040114-expanded-map-and-source-audit.md`](../notes/2026-07-21-040114-expanded-map-and-source-audit.md)

Dependencies: 13
Date: 2026-07-21T04:01:14+09:00
Agent: codex
Type: literature

## Former entry 43: Snashall--Solberg finite-generation branch

Status: refuted

Statement: Let `SS(A)` assert that `HH^*(A)/N`, where `N` is the ideal
generated by homogeneous nilpotent elements, is a finitely generated algebra.
In the algebraically closed, indecomposable finite-dimensional scope used for
the repository's `Fg1+Fg2` condition,

```text
(Fg1+Fg2)(A) => SS(A).
```

Indeed, `Fg1+Fg2` makes `HH^*(A)` itself a finitely generated algebra, so its
quotient is finitely generated. The universal Snashall--Solberg conjecture is
false: Xu--Zhang give explicit finite-dimensional algebras for which the
quotient is not finitely generated. Their examples do not reverse the fixed
`Fg=>SS` implication and supply no implication between `SS` and ARC, FDC, or
the Hochschild-vanishing conjectures.

Evidence:
- [`2026-07-21-040114-expanded-map-and-source-audit.md`](../notes/2026-07-21-040114-expanded-map-and-source-audit.md)

Dependencies: 15
Date: 2026-07-21T04:01:14+09:00
Agent: codex
Type: literature

## Former entry 44: Hochschild-vanishing branch

Status: refuted

Statement: Let `HC(A)` be Happel's property

```text
HH^n(A)=0 for all sufficiently large n => gldim(A)<infinity,
```

and let `Han(A)` be the analogous assertion with Hochschild homology
`HH_n(A)`. In the finite-generation scope of claim 15,

```text
(Fg1+Fg2)(A) => HC(A).
```

This is a `proved/agent` consequence: eventual vanishing makes the acting
graded algebra finite-dimensional, and `Fg2` then makes
`Ext_A^*(A/J,A/J)` finite-dimensional, forcing finite global dimension. For
a symmetric finite-dimensional algebra, degreewise Hochschild duality gives

```text
HC(A) <=> Han(A),
```

and hence `symmetric+Fg=>Han`. The universal Happel conjecture is refuted,
and the universal Han conjecture is now also refuted: Kong--Liu--Shen
construct a finite-dimensional complex algebra `A` with
`HH_n(A)=0` for every `n>=1` and `gldim(A)=infinity`. Moreover `SS(A)` does
not imply `HC(A)`: the quantum-exterior counterexample has finitely generated
Hochschild cohomology modulo nilpotence but eventual Hochschild-cohomology
vanishing and infinite global dimension.

Evidence:
- [`2026-07-21-040114-expanded-map-and-source-audit.md`](../notes/2026-07-21-040114-expanded-map-and-source-audit.md)
- [`2026-08-04-133846-v1-audit-and-conjecture-relations.md`](../../han-counterexample-paper-review/notes/2026-08-04-133846-v1-audit-and-conjecture-relations.md)

Dependencies: 15, 43
Date: 2026-07-21T04:01:14+09:00
Agent: codex
Type: proof

## Former entry 45: Cartan determinant conjecture remains isolated

Status: open

Statement: The Cartan determinant conjecture `CDC(A)` says that an Artin
algebra of finite global dimension has Cartan determinant one.  It remains
open in general.  The audited sources give reductions and known classes but
no conjecture-to-conjecture implication connecting `CDC` with FDC, ARC, GNC,
GSC, Han, or the Keller singular-Hochschild statement.  It
remains an isolated adjacent node rather than being connected through shared
known classes or algebra-changing preservation theorems.

Evidence:
- [`2026-07-21-040114-expanded-map-and-source-audit.md`](../notes/2026-07-21-040114-expanded-map-and-source-audit.md)

Dependencies: none
Date: 2026-07-21T04:01:14+09:00
Agent: codex
Type: literature

## Former entry 46: Universal left-right and zero-case reductions

Status: proved/literature

Statement: Define the following universal symmetry statements over the
indicated class:

```text
FDCsym_all:     for every A, FDC_L(A) => FDC_R(A),
BigFDCsym_all:  for every A, BigFDC_L(A) => BigFDC_R(A),
IGsym_all:      for every A, IG(A) => IG(A^op),
DLCsym_all:     for every A, DLC_R(A) => DLC_L(A),
DDLC0sym_all:   for every A, ddell_R(A)=0 => DDLC_L(A).
```

Then

```text
FDC_all    <=> FDCsym_all,
BigFDC_all <=> BigFDCsym_all,
IG_all     <=> IGsym_all,
DLC_all    <=> DLCsym_all,
DDLC_all   <=> DDLC0sym_all.
```

The dual projective-cogeneration analogue of the IG equivalence also holds.
These are universal equivalent-strength reductions: each reverse proof may
replace an algebra by a constructed algebra and does not establish any
converse for one fixed `A`. The first equivalence is the finitistic-dimension
question also called “Happel's question”; it is unrelated to Happel's
Hochschild-cohomology conjecture `HC`.

Evidence:
- [`2026-07-21-040114-expanded-map-and-source-audit.md`](../notes/2026-07-21-040114-expanded-map-and-source-audit.md)

Dependencies: 13, 41
Date: 2026-07-21T04:01:14+09:00
Agent: codex
Type: literature

## Former entry 47: Restricted finitistic extension degree on commutative rings

Status: proved/literature

Statement: For a commutative Noetherian ring `R`, define

```text
rfed(R)=sup{extdeg(M+R) | extdeg(M+R)<infinity},
extdeg(X)=sup{i | Ext_R^i(X,X)!=0}.
```

If `R` has finite Krull dimension, then

```text
rfed(R)<infinity <=> SAC(R) <=> GARC(R) => ARC(R).
```

In fact `SAC(R)` is equivalent to `rfed(R)<=dim(R)`. This applies in
particular to commutative finite-dimensional algebras. The invariant `rfed`
is not the `fed` of claim 16: it tests `extdeg(M+R)` rather than
`extdeg(M)`. The constant-rank variant `rfed_n` is tied to SACC, but its
return implication to SAC requires positive depth and gives no new
nonsemisimple commutative Artinian bridge.

Evidence:
- [`2026-07-21-040114-expanded-map-and-source-audit.md`](../notes/2026-07-21-040114-expanded-map-and-source-audit.md)

Dependencies: 34
Date: 2026-07-21T04:01:14+09:00
Agent: codex
Type: literature

## Former entry 48: Tau-Hochschild versions of Happel and Han

Status: proved/literature

Statement: Let `A` be a finite-dimensional associative `k`-algebra with
`A/J` separable. For `n>=1`, write `tau_n=tau Omega^(n-1)` for the higher
Auslander--Reiten translate on `A`-bimodules and set

```text
HH_tau^n(A) = D Hom_{A-A}(A,tau_n A),
HH_n^tau(A) = Hom_{A-A}(D A,tau_n A).
```

Let `tauHC(A)` and `tauHan(A)` say, respectively, that eventual vanishing of
these tau-Hochschild cohomology or homology groups forces finite global
dimension. Then the degreewise inclusion and surjection

```text
HH^n(A) -> HH_tau^n(A),
HH_n^tau(A) -> HH_n(A)
```

give the fixed-algebra implications

```text
HC(A) => tauHC(A),
Han(A) => tauHan(A).
```

For a bound-quiver algebra, the infinite-global-dimension form of
`tauHC(A)` is equivalent to infinite co-plus global dimension, and the
corresponding form of `tauHan(A)` is equivalent to infinite plus global
dimension. The universal tau versions remain open. In particular, the
Kong--Liu--Shen counterexample to ordinary Han does not by itself refute
`tauHan_all`: vanishing of the target of
`HH_n^tau(A) ->> HH_n(A)` says nothing about its source. Deciding `tauHan(A)`
for their algebra is exactly the problem of deciding whether it has infinite
plus global dimension. Likewise, the refutation of `HC_all` does not refute
`tauHC_all`; neither converse implication is established.

Evidence:
- [`2026-07-21-040114-expanded-map-and-source-audit.md`](../notes/2026-07-21-040114-expanded-map-and-source-audit.md)
- [`2026-08-04-133846-v1-audit-and-conjecture-relations.md`](../../han-counterexample-paper-review/notes/2026-08-04-133846-v1-audit-and-conjecture-relations.md)

Dependencies: 44
Date: 2026-07-21T04:01:14+09:00
Agent: codex
Type: literature

## Former entry 50: Two-sided finitistic dimension implies Gorenstein symmetry (corrected)

Status: proved/literature (corrected 2026-07-23)

Statement: For a fixed Artin algebra `A`,

```text
(FDC_L(A) and FDC_R(A)) => GSC(A),
FDC_L(A) => [id(A_A)<infinity => id(_A A)<infinity].
```

The exact Auslander--Reiten Proposition 6.10 content, with sides checked
against the primary derivative (lines 4026--4041), is: under
`id(A_A)<infinity`, `id(_A A)<infinity` is equivalent to
`findim_L(A)<infinity`; the hypothesis side is opposite to the
finitistic-dimension side. Together with the mirrored form and Zaks's
equality this gives the displayed two-sided implication, and universal
`FDC_all => GSC_all`.

Correction (2026-07-23): the previous version of this claim asserted the
one-sided fixed implication `FDC_L(A) => GSC(A)` through a mis-sided
normalization of AR 6.10 (`under id(_A A)<infinity, findim_L(A)<infinity
<=> id(A_A)<infinity`). That normalization is refuted from inside the
census: the unconditional same-side inequality `findim_L(A) <= id(_A A)`
(minimal-resolution argument; also Zaks's appendix) would then prove
`GSC(A)` for every Artin algebra. The WTC route through claims 2 and 3
gives the same orientation `id(A_A)<infinity => id(_A A)<infinity` as the
corrected AR form, not the opposite one, so `FDC_L(A)` alone yields only
that orientation. Tang--Huang's `FDC => GSC` display is a conjecture-level
universal arrow and is not evidence for the one-sided fixed arrow.

Evidence:
- [`2026-07-21-040114-expanded-map-and-source-audit.md`](../notes/2026-07-21-040114-expanded-map-and-source-audit.md)
- [`gorenstein-symmetry-counterexample note 2026-07-23-115349`](../../gorenstein-symmetry-counterexample/notes/2026-07-23-115349-zaks-audit-and-ar-side-correction.md)

Dependencies: 2, 3
Date: 2026-07-23T11:53:49+09:00
Agent: claude (correcting codex 2026-07-21T04:01:14+09:00)
Type: literature

## Former entry 51: Dominant-dimension conjectures between FDC and Tachikawa

Status: proved/agent

Statement: Let `A` be in Marczinzik's standing scope of finite-dimensional
connected basic nonsemisimple algebras over a field. Use finitely generated
right modules and the following repository labels for his two unnamed
conjectures:

- `IDPD_R(A)`: every nonprojective module of infinite dominant dimension has
  infinite projective dimension;
- `SGIRes_R(A)`: every noninjective semi-Gorenstein-injective module has
  infinite proper `add(A+D(A))`-resolution dimension.

For a fixed finite-dimensional algebra,

```text
FDC_R(A) => IDPD_R(A),
SGIRes_R(A) => TC1_R(A)=TC1_L(A^op).
```

These two fixed-algebra implications are `proved/literature`. Also,
IDPD_R(A)=>NC(A), and the following fixed-algebra conditions are equivalent:
NC(A); every classical tilting module of infinite dominant dimension is
projective; the same assertion restricted to classical tilting modules of
projective dimension at most one.

The exact algebra-changing implication is

```text
IDPD_R(End_A(A+D(A))) => SGIRes_R(A).
```

Consequently, at universal level,

```text
FDC_all => IDPD_all => SGIRes_all => TC1_all.
```

Over any field, id(A_A)=d<infinity implies SGIRes_R(A). More strongly,
a finite ordinary add(A direct_sum DA)-resolution of N and
Ext_A^i(DA,N)=0 for 1<=i<=d force N injective. Properness and finite
left regular injective dimension are unnecessary.

Left weak Gorensteinness of A also implies SGIRes_R(A), with the
stronger conclusion for finite ordinary relative resolutions. The
ordinary-resolution conclusion holds on both sides for every split
local algebra A with (rad A)^3=0, over every field. In general, a
semi-Gorenstein-injective N with an ordinary relative resolution of
length r has Ext_A^n(N,N)=0 for n>r; if DN is Gorenstein-projective,
then N is injective.

The distinct universal finiteness assertions for finitistic dominant and
codominant dimensions are refuted in the source's finite-dimensional scope.

Evidence:
- [`2026-07-21-040114-expanded-map-and-source-audit.md`](../notes/2026-07-21-040114-expanded-map-and-source-audit.md)
- [Tilting restriction, costable obstruction and one-sided SGIRes criterion](../notes/2026-09-10-231716-dominant-dimension-tilting-and-one-sided-relative-resolutions.md)
- [Weak-Gorenstein criterion and every split short local algebra](../notes/2026-09-11-003109-short-local-and-weak-gorenstein-relative-resolutions.md)

Dependencies: 11

## Former entry 53: Auslander-condition weak-Gorenstein reformulations

Status: proved/literature

Statement: Let `A` be an Artin algebra and let `AusCond(A)` denote the
injective-resolution Auslander condition used in `AGC(A)`. Use the repository
labels

```text
ACWG_L(A): AusCond(A) => A is left weakly Gorenstein,
ACWG_R(A): AusCond(A) => A is right weakly Gorenstein.
```

Then

```text
AGC(A) <=> ACWG_L(A) <=> ACWG_R(A).
```

Indeed, under `AusCond(A)`, Huang proves that `A` is Gorenstein if and only if
it is left weakly Gorenstein, if and only if it is right weakly Gorenstein.
When `AusCond(A)` fails, all three displayed conditional properties are
vacuously true, so the equivalence is fixed-algebra as written and also holds
universally. This is an equivalent-strength reduction, not an implication
from the bare symmetry property `WGSC(A)` to `AGC(A)`. Huang calls `AGC`
“ARC”; project terminology retains the injective-resolution node `AGC` and
does not confuse it with the module self-orthogonality `ARC`.

Evidence:
- [`2026-07-21-040114-expanded-map-and-source-audit.md`](../notes/2026-07-21-040114-expanded-map-and-source-audit.md)

Dependencies: 7
Date: 2026-07-21T04:01:14+09:00
Agent: codex
Type: literature

## Former entry 54: Self-orthogonal Wakamatsu, faithful, and tau-tilting chain

Status: proved/literature

Statement: Let `A` be an Artin algebra and use finitely generated left
modules. Define

```text
SFC_L(A): every self-orthogonal T with |T|=|A| is faithful,
SτC_L(A): every self-orthogonal tau-tilting T is 1-tilting.
```

Chen--Li--Zhang--Zhao call these the Self-orthogonal Faithful Conjecture and
the Self-orthogonal tau-tilting Conjecture. Their Self-orthogonal
Wakamatsu-tilting Conjecture `SWC_L(A)` is exactly the left-module version of
Enomoto's existing `RankWT` node, namely
`SWC_L(A)=RankWT_R(A^op)`. For every fixed Artin algebra,

```text
RankWT_R(A^op) = SWC_L(A) => SFC_L(A) => SτC_L(A).
```

Consequently `RankWT_all=>SFC_all=>SτC_all` at universal scope. If `A` is
self-injective, the source also identifies

```text
SFC_L(A) <=> TC2_L(A).
```

The universal `SτC` node is open. It is proved in the source for local,
syzygy-finite Gorenstein (including finite-global-dimension),
representation-finite, and minimal representation-infinite Artin algebras.
The source's endomorphism-algebra criterion is module-specific: for
`B=End_A(T)^op`, it assumes finite `dell_B(DT)` or finite global delooping
level of `B`. It is not an implication `DLC(A)=>SτC(A)`.

Evidence:
- [`2026-07-21-040114-expanded-map-and-source-audit.md`](../notes/2026-07-21-040114-expanded-map-and-source-audit.md)

Dependencies: 21
Date: 2026-07-21T04:01:14+09:00
Agent: codex
Type: literature

## Former entry 55: Finitistic dimension implies AGC and reformulates it on the Auslander stratum

Status: proved/literature

Statement: For an Artin algebra `A`, let

```text
ACFDC_L(A): AusCond(A) => FDC_L(A),
ACFDC_R(A): AusCond(A) => FDC_R(A),
ACBigFDC_L(A): AusCond(A) => BigFDC_L(A),
ACBigFDC_R(A): AusCond(A) => BigFDC_R(A),
```

where `AusCond` is the injective-resolution Auslander condition in `AGC` and
the side subscripts have their standing meanings. Then

```text
FDC_L(A) => ACFDC_L(A) <=> AGC(A)
                            <=> ACFDC_R(A)
                            <=> ACBigFDC_L(A)
                            <=> ACBigFDC_R(A),
FDC_R(A) => ACFDC_R(A) <=> AGC(A).
```

Indeed, Guo proves for a fixed algebra satisfying the Auslander condition
that Iwanaga--Gorensteinness is equivalent to finite left little finitistic
dimension. The first arrow is formal: unconditional `FDC_L(A)` implies the
conditional `AusCond(A)=>FDC_L(A)`. Off the Auslander-condition stratum the
last two displayed conditional properties are both vacuous. Thus
`FDC_L(A)=>AGC(A)` is a genuine fixed-algebra implication.

The Auslander condition and `n`-Gorensteinness are left-right symmetric.
Huang--Qin prove that on this stratum the left and right little and big
finitistic dimensions agree with the two self-injective dimensions. Applying
Guo to `A^op` therefore gives the second fixed arrow and all four conditional
reformulations. At universal scope, `FDC_all=>AGC_all`, and `AGC_all` is
equivalent to the universal validity of each of the four conditional nodes.
None of these conditionals gives an unconditional reverse `AGC(A)=>FDC(A)`
when `AusCond(A)` fails.

The primary source is the published 1998 paper copied unchanged from the
owner's Benson archive and prepared with the repository extractor. Reusable
text lines 11--18 give the algebra and left-module conventions; lines
333--357 state the eight equivalent conditions; lines 362--449 prove them;
and lines 451--456 explicitly identify the restricted finitistic-dimension
formulation. Klász--Marczinzik, arXiv:2508.19079v1, TeX lines 321--327,
independently corroborates the interpretation. Huang--Qin,
arXiv:math/0409161v2, TeX lines 50--91, 359--369, 531--581, and 588--608,
gives the left-right/big-dimension refinement and explicitly states
`FDC=>AGC=>NC` in its historical terminology.

Evidence:
- [`2026-07-21-040114-expanded-map-and-source-audit.md`](../notes/2026-07-21-040114-expanded-map-and-source-audit.md)

Dependencies: 7, 53
Date: 2026-07-21T04:01:14+09:00
Agent: codex
Type: literature

## Former entry 56: Auslander--Reiten-map characterization theorem

Status: proved/literature

Statement: Let `A` be a finite-dimensional algebra over a field and use
finitely generated right modules.
Say that `A` has a well-defined right Auslander--Reiten map when the
last nonzero term in the minimal projective resolution of every indecomposable
injective is indecomposable projective; this assigns an indecomposable
projective to each indecomposable injective. Then

```text
A is Auslander--Gorenstein
    <=> its Auslander--Reiten map is well-defined and bijective.
```

This proves Marczinzik's former `ARMapC_R` conjecture and strengthens its
original algebraically closed-field formulation. It is an adjacent
characterization theorem, not another spelling of
project `AGC`: it characterizes whether the fixed algebra is already
Auslander--Gorenstein, whereas `AGC(A)` is the conditional assertion
`AusCond(A)=>Iwanaga--Gorenstein(A)`. No implication between these two
conditional properties is asserted.

Klász--Kleinau--Marczinzik--Marquardt, arXiv:2608.03856v1, TeX lines
192--230 state the arbitrary-field/right-module formulation and identify the
conjecture; lines 451--520 prove the new converse. The forward implication is
the Auslander--Reiten theorem already audited from the published primary
source. The new proof's left-right Auslander-condition input and finite
self-injective-dimension criterion were also checked against their classical
sources; the full dependency audit and the two compressed proof steps are in
the linked v1 note.

Evidence:
- [`2026-08-05-121233-v1-proof-audit.md`](../../ar-map-characterization-paper-review/notes/2026-08-05-121233-v1-proof-audit.md)
- [`2026-07-21-040114-expanded-map-and-source-audit.md`](../notes/2026-07-21-040114-expanded-map-and-source-audit.md) (original conjecture and forward implication)

Dependencies: none

## Former entry 57: Finite-stage Auslander--Gorenstein strengthening

Status: proved/agent

Statement: If `A` has `s` simple modules, let `FSAGC(A)` be the repository
label for the following unnamed question posed by Klász:

```text
if A is (4s-2)-Gorenstein, then A is Iwanaga--Gorenstein.
```

Here `d`-Gorenstein means that the first `d` terms of the minimal injective
resolution satisfy the corresponding Auslander projective-dimension bounds.
For every fixed finite-dimensional algebra,

```text
FSAGC(A) => AGC(A),
```

because `AusCond(A)` implies `(4s-2)`-Gorensteinness. Thus also
`FSAGC_all=>AGC_all`. This formal implication is `proved/agent`; the source
describes its question as a strengthening of AGC but does not state this
conditional-property arrow in project notation.

The universal finite-stage question remains open. Klász proves the
stronger conclusion that a `(4s-2)`-Gorenstein monomial algebra is
`(4s-2)`-Iwanaga--Gorenstein. The source calls project `AGC` the
“Auslander--Reiten Conjecture”; `FSAGC` is a repository label, not a name used
there.

Evidence:
- [`2026-07-21-040114-expanded-map-and-source-audit.md`](../notes/2026-07-21-040114-expanded-map-and-source-audit.md)

Dependencies: 7
Date: 2026-07-21T04:01:14+09:00
Agent: codex
Type: proof

## Former entry 58: IG self-orthogonality implies self-orthogonal tau-tilting

Status: proved/agent

Statement: Let `A` be an Iwanaga--Gorenstein Artin algebra and use finitely
generated left modules. Put `IGSO_L(A)=IGSO_R(A^op)`. Then

```text
IGSO_L(A) => SτC_L(A).
```

Indeed, `IGSO_L(A)` gives finite projective dimension for every
self-orthogonal module. Chen--Li--Zhang--Zhao prove that a self-orthogonal
tau-tilting module of finite projective dimension is 1-tilting. This is a
fixed implication on the Iwanaga--Gorenstein stratum; it does not yield
`SτC_all` for arbitrary Artin algebras.

Evidence:
- [`2026-07-21-040114-expanded-map-and-source-audit.md`](../notes/2026-07-21-040114-expanded-map-and-source-audit.md)

Dependencies: 21, 54
Date: 2026-07-21T04:01:14+09:00
Agent: codex
Type: proof

## Former entry 60: AGC as contravariant finiteness of the syzygy intersection

Status: proved/literature

Statement: Let `A` be an Artin algebra and put

```text
OmegaCap_L(A) = intersection_{n>=1} Omega^n(mod A).
```

This is the intersection of all finitely generated left syzygy categories;
it is not, without extra hypotheses, the category of modules admitting one
infinite projective coresolution. Define the repository predicate

```text
ACOmegaCF_L(A):
  AusCond(A) => OmegaCap_L(A) is contravariantly finite in mod A,
ACOmegaCF_R(A) = ACOmegaCF_L(A^op).
```

Then, for every fixed Artin algebra,

```text
AGC(A) <=> ACOmegaCF_L(A) <=> ACOmegaCF_R(A).
```

Consequently the three universal assertions are equivalent in strength.
Huang proves that, under `AusCond(A)`, Iwanaga--Gorensteinness is equivalent
to contravariant finiteness of `OmegaCap_L(A)`. He proves simultaneously that
the same condition may be expressed using the finitely generated modules
satisfying the module Auslander condition, the intersection of all
`n`-torsionfree categories, or the opposite covariant approximation
condition. Applying the theorem to `A^op`, and using left--right symmetry of
`AusCond`, gives the displayed right-hand version.

Huang writes `Omega^infinity(mod A)` for the intersection by definition. The
project keeps `OmegaCap` in this claim to distinguish it from the actual
infinite-syzygy category in modern Co-Gorenstein theory. The two agree on the
Auslander-condition stratum by the extension-closure result used in claim 52,
but they must not be identified unconditionally. Likewise, this conditional
equivalence is not a bare assertion that contravariant finiteness of an
arbitrary syzygy intersection implies `AGC`.

Exact source: Huang, *On Auslander-Type Conditions of Modules*,
arXiv:1012.1703v2. TeX lines 229--235 fix the left-module convention;
545--568 define the ring/module Auslander conditions and their symmetry;
1511--1537 define and identify the three all-order categories; and
1560--1614 prove the five-way Gorenstein/approximation equivalence.

Evidence:
- [`2026-07-21-040114-expanded-map-and-source-audit.md`](../notes/2026-07-21-040114-expanded-map-and-source-audit.md)

Dependencies: 7
Date: 2026-07-21T04:01:14+09:00
Agent: codex
Type: literature

## Former entry 61: AGC as conditional syzygy stability

Status: proved/agent

Statement: Following Chen--Li--Zhang--Zhao, call `mod A` syzygy-stable when
there is a `d>=0` such that

```text
add Omega^d(mod A) = add Omega^(d+1)(mod A).
```

Equality then persists at all later stages. Define

```text
ACStab_L(A): AusCond(A) => mod A is syzygy-stable,
ACStab_R(A) = ACStab_L(A^op).
```

For every fixed Artin algebra,

```text
AGC(A) <=> ACStab_L(A) <=> ACStab_R(A),
```

and hence the three universal assertions are equivalent in strength. If
`AusCond(A)` and `AGC(A)` hold, then `A` is `d`-Iwanaga--Gorenstein for some
`d`, and the cited source proves syzygy stability. Conversely, under
`AusCond(A)`, Auslander--Reiten prove extension closure, direct-summand
closure, and contravariant finiteness of each finite syzygy category. If the
chain stabilizes at `d`, its intersection `OmegaCap_L(A)` is that
contravariantly finite category; claim 60 then gives `AGC(A)`. Passage to
`A^op` gives the right version.

The side normalization is load-bearing: Auslander--Reiten's left syzygy
chain detects finite left finitistic **injective** dimension, which Artin
duality identifies with `findim_R(A)`. Thus the direct finitistic comparison
is `ACStab_L(A)<=>ACFDC_R(A)` and, oppositely,
`ACStab_R(A)<=>ACFDC_L(A)`; claim 55 then puts both in the displayed AGC
equivalence family.

The unconditional raw property “syzygy-stable” is much weaker and does not
imply Iwanaga--Gorensteinness. In particular the commutative radical-square-
zero counterexample in claim 59 is syzygy-finite, hence syzygy-stable, but is
not Iwanaga--Gorenstein. The source also proves the fixed raw-property arrows
`syzygy-finite_L=>syzygy-stable_L=>DLC_L`, and dually on the right; these are
property/class relations, not new conjecture arrows in the main graph.
Kershaw--Rickard's infinite-delooping example and its opposite refute the
bare universal syzygy-stability assertion and the same-side raw candidates
`FDC_L=>syzygy-stable_L` and `FDC_R=>syzygy-stable_R`. This does not affect
the conditional `ACStab` nodes.

Exact inputs: Chen--Li--Zhang--Zhao, arXiv:2501.02466v1, TeX lines 319--334
(terminology and raw-property implications); Auslander--Reiten 1994 reusable
derivative lines 1417--1437 and 2215--2238 (the AusCond syzygy-category
properties); Huang, arXiv:1012.1703v2, TeX lines 1511--1537 and 1560--1614
(claim 60's intersection criterion); and Kershaw--Rickard,
arXiv:2305.09109v1, TeX lines 80--103, 241--266, and 280--323 (the raw
counterexamples). The displayed conditional equivalence is the agent's
composition of these exact results.

Evidence:
- [`2026-07-21-040114-expanded-map-and-source-audit.md`](../notes/2026-07-21-040114-expanded-map-and-source-audit.md)

Dependencies: 55, 60
Date: 2026-07-21T04:01:14+09:00
Agent: codex
Type: proof

## Former entry 62: Universal Gorenstein symmetry as a virtually-Gorenstein derived-equivalence conjecture

Status: proved/literature

Statement: For an Artin algebra `A`, define the repository predicate

```text
VGDer(A):
  if id(_A A)<infinity or id(A_A)<infinity,
  then A is derived equivalent to a virtually Gorenstein Artin algebra.
```

Here “virtually Gorenstein” has Beligiannis's exact meaning: the modules of
virtually finite projective dimension coincide with those of virtually finite
injective dimension. Then

```text
GSC_all <=> VGDer_all.
```

Beligiannis states this universal equivalence explicitly immediately before
Conjecture 11.8. Claim 63 records the stronger fixed-algebra decomposition as
an agent proof rather than silently upgrading the source's conjecture-level
quantifier.

This is an equivalent-strength attack formulation, not a resolution of GSC
and not a claim that every Artin algebra is virtually Gorenstein. The same
theorem permits stable equivalence of Morita type in the sufficient
direction, but the conjecture as posed uses derived equivalence.

Exact source: Beligiannis, *Cohen--Macaulay Modules, (Co)torsion Pairs and
Virtually Gorenstein Algebras*, Journal of Algebra 288 (2005), 137--211.
Reusable derivative lines 3288--3310 give Definition 8.1 and the inclusion of
Gorenstein algebras in the virtually Gorenstein class; lines 5178--5190 give
Theorem 11.6 and the explicit equivalent Conjecture 11.8.

Evidence:
- [`2026-07-21-040114-expanded-map-and-source-audit.md`](../notes/2026-07-21-040114-expanded-map-and-source-audit.md)

Dependencies: none
Date: 2026-07-21T04:01:14+09:00
Agent: codex
Type: literature

## Former entry 63: Fixed Gorenstein symmetry is equivalent to the VGDer conditional

Status: proved/agent

Statement: With `VGDer(A)` as in claim 62, every fixed Artin algebra satisfies

```text
GSC(A) <=> VGDer(A).
```

Beligiannis's Theorem 11.6 gives `VGDer(A)=>GSC(A)`: whenever either
self-injective dimension is finite, the asserted derived equivalence forces
`A` to be Iwanaga--Gorenstein. Conversely, if `GSC(A)` holds and one side is
finite, then `A` is Iwanaga--Gorenstein. Reusable derivative lines
3288--3310 show that `A` is therefore itself virtually Gorenstein, so the
identity is the required derived equivalence. If neither side is finite, both
conditional predicates are true. This fixed refinement is a formal
decomposition of the source's universal equivalence, not a new resolution.

Evidence:
- [`2026-07-21-040114-expanded-map-and-source-audit.md`](../notes/2026-07-21-040114-expanded-map-and-source-audit.md)

Dependencies: 62
Date: 2026-07-21T04:01:14+09:00
Agent: codex
Type: proof

## Former entry 64: Idempotent Nakayama joins the universal GNC--ARC class

Status: proved/literature

Statement: Use right modules for this definition.  For an idempotent `e` of an
Artin algebra `C`, put `e'=1-e`,

```text
Cbar=C/CeC,       Cbar'=C/Ce'C.
```

Call `(C,e)` a Wedderburn context when `Cbar'=0` and
`grade_C(Cbar)>=2`.  Define `INC_R(C)` to say that for every such `e`,

```text
Ext_C^i(Cbar,C)=0 for every i>=0  =>  Cbar=0,
```

and put `INC_L(C)=INC_R(C^op)`.  Then the fixed same-side implications are

```text
SNC_R(C) => INC_R(C),
SNC_L(C) => INC_L(C).
```

At universal scope over Artin algebras, either side gives

```text
SNC_all => INC_all <=> ARC_all <=> GNC_all.
```

Buchweitz also gives an equivalent universal trace-ideal formulation `INC'`.
His generator formulation of GNC is formally identical, for one fixed
algebra, to ARC: an ARC test module becomes a self-orthogonal generator after
adjoining the regular module, while a generator already contains the regular
module in its additive closure.  For Artin algebras, the
Auslander--Reiten theorem then identifies the universal generator condition
with standard injective-resolution GNC.

The INC equivalences are nevertheless **not fixed-algebra arrows**.
Buchweitz's proof passes from `(C,e)` to the corner algebras `eCe` and
`e'Ce'`, and in the reverse direction replaces `A` by
`End_A(M+A)`.  Thus no `INC(A)<=>ARC(A)` or `INC(A)<=>GNC(A)` is asserted.
`INC_all` is an open equivalent-strength reformulation, not a resolution of
GNC or ARC.

Exact source: Buchweitz, *Morita Contexts, Idempotents, and Hochschild
Cohomology---with Applications to Invariant Rings*, arXiv:math/0301347v1.
TeX lines 563--640 define the two Morita defects; 720--728 fix the right-module
convention; 865--881 define grade; 1361--1400 define and characterize
Wedderburn contexts; and 1451--1559 state and prove
`SNC=>INC'<=>INC<=>GNC`, including closure under the algebra-changing
constructions.  The source works for rings finite over a commutative
noetherian ring, and the same constructions stay within the
finite-dimensional subclass.

Evidence:
- [`2026-07-21-062422-idempotent-and-yamagata-branches.md`](../notes/2026-07-21-062422-idempotent-and-yamagata-branches.md)

Dependencies: 4
Date: 2026-07-21T06:24:22+09:00
Agent: codex
Type: literature

## Former entry 65: Yamagata reduction to Morita algebras and uniform finite Ext tests

Status: proved/agent; the original YamDom=>NC and stated known classes are proved/literature

Statement: Fix any field k. Let YamDom_k assert a finite uniform bound on
domdim A for connected non-self-injective k-algebras with at most n simples,
for each n. Let YamMorita_k restrict this to endomorphism algebras of
generators over self-injective algebras. Define UARC_k by the existence
of a function a(s)>=1 such that, over every k-algebra A with at most s
simples, Ext_A^i(X,X direct_sum A)=0 for 1<=i<=a(s) forces X projective.
Define UTC2_k similarly on self-injective algebras, with only self-Ext.
All modules are finite. Then

```text
YamDom_k <=> YamMorita_k <=> UTC2_k <=> UARC_k => C_k.
```

More precisely, every connected non-self-injective A with n simples and
domdim A>=2 admits a connected non-self-injective Morita algebra E over
the same field with s(E)<=2n-1 and domdim E>=domdim A, including infinity.
Its self-injective base can be chosen to be T_2(Gamma). A nondecreasing
YamMorita bound f gives the general bound max{1,f(2n-1)}. A UTC2 bound c
gives the UARC bound a(s)=c(2s); a nondecreasing UARC bound a gives the
YamDom bound a(n)+1.

These are uniform initial-range assertions, not numerical GARC or
eventual-Ext conditions. They do not follow here from ordinary C, and
no implication to or from FDC is established. The non-self-injective
quantifier is essential: the weaker variant bounding only already-finite
dominant dimensions is not identified with these assertions.

YamDom remains open. Its literature-known classes include monomial
algebras, with optimal bound 2n-2 for n>=2, and the recorded
Nakayama-corner and acyclic-corner classes. No field extension, symmetric
base, or bound on module dimension is assumed in the new reductions.

Evidence:
- [Quantitative Morita reduction, finite Ext tests and novelty boundary](../notes/2026-09-13-113804-yamagata-morita-reduction-and-uniform-finite-ext-tests.md)
- [Original Yamagata formulation, implication and known-class source audit](../notes/2026-07-21-062422-idempotent-and-yamagata-branches.md)

Dependencies: 27.

## Former entry 67: Full-rank self-orthogonal counterexamples and finite-dimensional equivalence

Status: proved/literature

Statement: There is a finite-dimensional basic connected quasi-hereditary
complex algebra `B` and a faithful basic pretilting left `B`-module `M` such
that `|M|=n(B)`, but `M` is not Wakamatsu tilting and is not a summand of any
tilting module.  There is also such an algebra `Gamma` and a basic
self-orthogonal left `Gamma`-module `T` with

```text
|T|=n(Gamma),    pd_Gamma(T)<infinity,    Ann_Gamma(T)!=0,
```

and `T` has no tilting completion.  Hence the repository's universal
all-Artin nodes `RankWT_all=SWC_all` and `SFC_all` are both refuted.

Write `RankWT_fd-all=SWC_fd-all` and `SFC_fd-all` for the corresponding
universal assertions over all finite-dimensional algebras over fields.  Then

```text
RankWT_fd-all <=> SFC_fd-all.
```

The forward implication is the fixed-algebra arrow in claim 54.  The reverse
holds only at universal scope: by contraposition, a non-Wakamatsu full-rank
self-orthogonal module over `B` produces a nonfaithful full-rank
self-orthogonal module over a one-point extension `Gamma`.  The construction
preserves the base field but changes the algebra.  No fixed-algebra reverse
arrow and no extension of that reverse implication to all Artin algebras is
asserted.

Evidence:
- [`tilting-completion-paper-review` complete v1 audit](../../tilting-completion-paper-review/notes/2026-08-24-113514-v1-complete-proof-audit.md)

Dependencies: 21, 54

## Former entry 68: The Singular Presilting Conjecture is false in positive characteristic

Status: proved/literature

Statement: For every prime `p`, let `k=F_p`, let `K` contain an element `t`
transcendental over `k`, and apply Xi--Zhang's construction with `F(T)=T^p`.
The resulting finite-dimensional local `K`-algebra `A_F` has

```text
dim_K(A_F)=2p+2,    rad(A_F)^3=0,
```

and `D_sg(A_F)` contains the nonzero presilting object
`M_F=A_F/A_F h_t`. Thus `SPC_all` is refuted, including over algebraically
closed fields of positive characteristic and positive transcendence degree.
Xu's radical-cube-zero theorem gives `ARC(A_F)`, and claim 14 then gives
`GPC(A_F)`. Consequently neither fixed-algebra converse
`ARC(A)=>SPC(A)` nor `GPC(A)=>SPC(A)` is valid. The example is not
Iwanaga--Gorenstein and does not affect claim 14's equivalence in that class.

Evidence:
- [`2026-09-01-131515-xi-zhang-singular-presilting-counterexample-audit.md`](../notes/2026-09-01-131515-xi-zhang-singular-presilting-counterexample-audit.md)

Dependencies: 14

## Former entry 69: Finitistic dimension implies the self-orthogonal tau-tilting conjecture

Status: proved/agent

Statement: Let `A` be an Artin algebra, let `T` be a self-orthogonal
tau-tilting finitely generated left `A`-module, put `I=Ann_A(T)`, and set
`R=A/I`.  If the little finitistic dimension of finitely generated right
`R`-modules is finite, or if `R` is right Co-Gorenstein, then `T` is
`1`-tilting over `A`.  Consequently, over all Artin algebras,

```text
FDC_all => SτC_all.
```

The arrow is universal only: the finitistic hypothesis is applied to the
quotient `R=A/Ann_A(T)`, not to `A`.  If `T` is not `1`-tilting, a minimal
`A`-projective resolution of `T` reduced modulo `I` and dualized over `R`
yields right `R`-modules `L_j` with `pd_{R^op}(L_j)=j+1` for every `j>=0`
and `Ext^1_{R^op}(L_0,R)=Tor_2^A(R,T)!=0`.  Thus every counterexample to
`SτC` produces an Artin algebra of infinite little finitistic dimension, and
a refutation of `SτC_all` is at least as hard as a refutation of `FDC_all`.
The refutations of `RankWT_all` and `SFC_all` in claim 67 do not descend to
this node: Chang--Tang's modules are not tau-rigid.

Evidence:
- [`2026-09-02-071408-fdc-implies-self-orthogonal-tau-tilting-audit.md`](../notes/2026-09-02-071408-fdc-implies-self-orthogonal-tau-tilting-audit.md) (independent re-audit and map import)
- [`self-orthogonal-tau-tilting:1`](../../self-orthogonal-tau-tilting/CLAIMS.md)
- [`2026-07-21-074451-fdc-obstruction.md`](../../self-orthogonal-tau-tilting/notes/2026-07-21-074451-fdc-obstruction.md) (original proof)

Dependencies: 54, 67
Date: 2026-09-02T07:14:08+09:00
Agent: claude (importing codex 2026-07-21T07:44:51+09:00; re-audited)
Type: proof

## Former entry 76: Finite graded self-Ext detection and Euler restrictions

Status: proved/agent

Statement: Let B be a finite-dimensional nonnegatively graded algebra
over any field, with B_0=k and largest degree L. Let X be a nonzero
finite graded left module of width w. Write H_X(z)=Σ_j dim X_j z^j
and E_X(z)=Σ_d dim End_d(X)z^d, where maps in End_d raise degree by d.
If Ext_B^i(X,X)=0 for 1<=i<=L+2w, then
E_X(z)=H_X(z)H_X(z^−1)/H_B(z^−1).
For graded Frobenius B of socle degree L>=1, this identity implies
E_X(z)=z^L E_X(z^−1); vanishing through 2L-1 forces projectivity
when X is generated in one degree.

If H_B=1+ez+ez²+z³ with e>=1, every nonzero X supported in three
consecutive degrees and satisfying Ext_B^1(X,X)=Ext_B^2(X,X)=0 has
dim Ext_B^3(X,X)_(-1)>=dim End_B(X)_0>=1. Thus, for Frobenius B
of this form, vanishing in degrees 1,2,3 forces projectivity for
modules generated in one degree.

For self-orthogonal X and graded Frobenius B with
H_B=1+ez+ez²+z³, e>=5, H_B divides H_X in Z[z,z^−1] and
2e+2 divides dim X. If dim X=2e+2, then H_X=z^a H_B and
E_X=H_B for some integer a. For commutative B of this Hilbert
series with any e>=1, H_X=E_X=H_B alone implies X is graded
isomorphic to B, without a self-Ext vanishing assumption.

For connected graded Frobenius B, the rational function
D_X=E_X-H_X(z)H_X(z^−1)/H_B(z^−1) is invariant under graded
syzygies, cosyzygies and projective summands. For any local Frobenius
algebra B, delta_B(M)=(dim B)(dim End_B(M))-(dim M)^2 is invariant
under stable isomorphisms and syzygies, without a grading assumption.
For connected graded Frobenius B with L>=1, an ordinary module M of
dimension m with delta_B(M)!=0 has nonzero self-Ext in some degree
1<=i<=L(2m-1), improved to L+2m-2 if B is generated by B_1.
Zero defect is not asserted to imply projectivity.

Evidence:
- [Proof, gradability source match and symmetric host](../notes/2026-09-09-152931-graded-euler-restrictions-for-tachikawa-ii.md)
- [Finite certification, three-degree theorem, and the forced third extension](../notes/2026-09-13-005321-three-degree-self-ext-detection-for-graded-frobenius-algebras.md)
- [Stable defects, an ordinary-module test, and the mixed-degree boundary](../notes/2026-09-13-042726-syzygy-invariant-euler-defects-and-mixed-generation.md)
- [Commutative projectivity at the regular Hilbert vector](../notes/2026-09-13-045417-commutative-projectivity-at-the-regular-hilbert-vector.md)

Dependencies: the ordinary-module defect test uses 164;
the graded assertions and ungraded stable defect do not.

## Former entry 84: The b-action detects right projectivity

Status: proved/agent

Statement: Let A have basis 1,a,b,c,w_0,w_1 over any field, with
ac=ba=w_0, bc=ca=w_1 and all other radical-basis products zero.
For every finite right A-module N and n>=3, right multiplication by b
on Tor_n^A(N,DA) has rank 2 beta_(n-2)(N), where beta_i is the ith
minimal right Betti number. Equivalently this is the rank of left
multiplication by b on Ext_(Aop)^n(N,A). Thus N is projective if this
action vanishes in any degree n>=3. For the minimal projective cover P->N,

    b Ext_(Aop)^2(N,A)=0 iff Omega N is contained in PJ^2.

This implies b Ext_(Aop)^1(N,A)=0; together with
b Hom_(Aop)(N,A)=0 it forces N=0. For a minimal complex G of finite
right free modules, H_(j+1)(G)=0 and b H^j(G*)=b H^(j+2)(G*)=0
imply H_j(G)b=0, where G*=Hom_(Aop)(G,A).
The detector does not extend to arbitrary minimal free complexes:
there is a right A-free complex G with nonzero homology in every
positive degree, although Hom_(Aop)(G,A) and G tensor_A DA are
exact in every positive degree. The general complex detector is not asserted.
Moreover an actual minimal right C_1(A)-resolution has an initial
diagonal G with b H^j(G*)=0 for j=0,1,2 but H_0(G)b!=0.
Its next dual b-action is nonzero; it is not a semi-Gorenstein-projective
counterexample. Thus actual neighboring compatibility does not remove
the homology correction under those three b-annihilation hypotheses.

Evidence:
- [Split chain-map factorization, exact Tor rank and right duplicated-algebra proof](../notes/2026-09-09-173121-the-b-action-detects-right-projectivity.md)
- [Exact diagonal complexes and the adjacent-corner action obstruction](../notes/2026-09-09-220658-diagonal-complexes-and-the-adjacent-corner-obstruction.md)
- [Second-Ext criterion, actual envelope and the homology correction](../notes/2026-09-09-224608-second-ext-detection-and-first-syzygy-support.md)
- [Actual duplicated module realizing the nonzero correction](../notes/2026-09-09-231446-an-actual-homology-correction-in-a-duplicated-resolution.md)

Dependencies: none.

## Former entry 87: Constraints on the top derived-evaluation term

Status: proved/agent

Statement: Let A be a finite-dimensional algebra over any field and T a
finite left A-module with pd_A T=n>=2 and Ext_A^i(T,T)=0 for all i>0.
Put S=End_A(T)^op, Delta=Ext_A^n(T,A), with its source left S-action
and target right A-action, and Q=T tensor_S Delta, an A-bimodule. Then
for j=0,1,

    Tor_j^A(Delta,T)=Tor_j^A(Q,T)=Tor_j^A(Q,Q)=0,

and Hom_(Aop)(Q,A)=0. Here Tor_0 denotes ordinary tensor product.
When n=2, let K be the fiber of the derived evaluation
T tensor_S^L RHom_A(T,A) -> A. Then K has finite-dimensional
cohomology in each degree, H^qK=0 for q>2, H^2K=Q, and for every q

    Ext_A^1(T,H^qK)=0,
    d_2: Hom_A(T,H^qK) -> Ext_A^2(T,H^(q-1)K)

is an isomorphism in the hyper-Ext spectral sequence. In particular
Ext_A^i(T,Q)=0 for all i>0. If Q is nonzero, then
Ext_A^2(T,H^1K) is nonzero. These assertions do not require
Wakamatsu balancedness and do not assert Q=0.

Evidence:
- [Balanced actions, top edges, and an explicit higher self-Tor countertest](../notes/2026-09-09-175548-finite-projective-dimension-and-the-top-evaluation-term.md)

Dependencies: none.

## Former entry 88: Unbounded compatible rigid syzygies over fixed symmetric algebras

Status: proved/agent

Statement: Let k be any field and m>=3, with m odd unless char k=2.
There is a split basic symmetric k-algebra B_m of dimension m 2^m
with m simple modules and a simple module S whose minimal syzygies
are indecomposable and pairwise nonisomorphic. For n>0,
dim Ext_(B_m)^n(S,S) is binomial(n+m-1,m-1) if m divides n and
zero otherwise. For every r>=1 the basic module
N_r=direct_sum_(0<=j<r) Omega^(mj)S has r indecomposable summands
and Ext_(B_m)^i(N_r,N_r)=0 for 1<=i<=m-2. For r>=2 its self-Ext
in degree m-1 is nonzero. The module B_m direct_sum N_r is also
(m-2)-rigid and is a generator-cogenerator. Thus, for each fixed
finite q>=1, one symmetric algebra admits q-rigid basic
generator-cogenerators with arbitrarily many summands; the algebra
may depend on q. The case m=3 has dimension 24 over every field.

Evidence:
- [Symmetrizing trace, exact resolution and both signs of Tate degree](../notes/2026-09-09-181902-exterior-covers-and-unbounded-compatible-rigid-syzygies.md)

Dependencies: none in this catalog; the symmetric Tate duality source
is identified in the evidence note.

## Former entry 91: Tate models, infinite radicals and the Auslander–Reiten component restriction

Status: proved/agent, with source-matched category and component ingredients

Statement: Let A be finite-dimensional symmetric over a field k and X a
nonprojective finite module with Ext_A^n(X,X)=0 for all n>0. Set E=End_st(X)
and [1]=Omega^(-1). Its graded stable endomorphism algebra is E in degree
zero, DE in degree -1, with the usual dual bimodule action and square-zero
product on DE. A strictly unital minimal A-infinity model has no m_r for
r>=4; its sole possible higher operation is a normalized Hochschild
cocycle m_3:E^3->DE. The inclusion thick(X)->stable mod A has neither adjoint.

If E=k, thick(X)=per(B) for B=k[epsilon]/(epsilon^2), |epsilon|=-1, d=0.
This category has Serre functor [-1] and no strong generator. Over every
field it occurs in D^b(mod Lambda) for a nine-dimensional Lambda of global
dimension four; no realization in a finite symmetric stable category is asserted.
Its indecomposables are shifts of the right dg B-modules L_r, with generators
e_i of degree -2i, 0<=i<r, d(e_0)=0, d(e_i)=e_(i-1)epsilon for i>0.

More generally suppose X=M is indecomposable and E=R is split local,
J=rad R, R/J=k. Let r_st be the categorical radical of stable mod A. Then
r_st^infinity(M,M)=J and r_st^infinity(M,Omega M)=Hom_st(M,Omega M)=DR.
The ordinary module-category infinite radical maps onto each stated stable
space. The ordinary Auslander–Reiten component containing M is NOT
generalized standard (meaning zero ordinary infinite radical between its vertices).
Thus Tachikawa II holds for modules in generalized-standard components
under this split-local hypothesis, in particular over algebraically closed fields.

There are pairwise nonisomorphic indecomposable stable objects Z_r, r>=1,
Z_1=M, given by summands M[-2i], 0<=i<r, and consecutive degree-one maps
eta, the residue functional R->k in DR. Their endomorphism algebras are
R fiber_product_k ... fiber_product_k R (r factors). For 0<=s<r,
dim Hom_st(Z_r,Z_r[2s])=1+(r-s)dim J; for 0<=s<r-1,
Hom_st(Z_r,Z_r[2s+1])=(DR/k eta)^(r-s-1); all larger nonnegative degrees
vanish. The projective-free almost-split middle term ending in M is Z_2,
so End_st(Z_2)=R fiber_product_k R, Ext^1(Z_2,Z_2)=DR/k eta,
Ext^2(Z_2,Z_2)=R as vector spaces, and higher self-Ext vanishes.
If R=k, ambient stable AR triangles are
Z_r[-2]->Z_(r+1) direct_sum Z_(r-1)[-2]->Z_r->Z_r[-1], with Z_0=0.
Their ordinary component contains infinitely many distinct nonperiodic tau-orbits.
The objects Z_r[2a] and Z_r[2a+1] form two whole ambient stable components.
Within one, a nonzero map Z_r[2a]->Z_s[2b] has radical depth
2(b-a)+r-s; the other has the same formula after a common shift.
The ambient stable infinite radical restricted to thick(M) has square zero.
On projective-free ordinary representatives its ordinary counterpart has
nilpotence exponent at most 2(ell-1), where ell is the Loewy length of A;
intermediate objects stay in that restricted category.
These statements do not exclude witnesses in arbitrary components or resolve TC2.

Evidence:
- [Tate model, adjoint obstruction and ordinary derived realization](../notes/2026-09-09-185059-two-degree-tate-models-and-the-stable-realization-obstruction.md)
- [Interval classification and the spherical case](../notes/2026-09-10-083249-self-orthogonal-objects-inside-one-thick-subcategory.md)
- [All-degree strings, infinite-radical factorizations and component exclusion](../notes/2026-09-10-114734-self-orthogonality-infinite-radicals-and-auslander-reiten-components.md)
- [Exact ambient radical depth and restricted nilpotence](../notes/2026-09-10-120749-projective-factor-nilpotence-and-stable-radical-depth.md), sections 1–4.

Dependencies: exact Tate duality and minimal-model sources in the first note;
121; Skowroński, *Generalized standard Auslander–Reiten components* (1994),
Theorem 2.3, p. 522, with the original-source audit in the string note.

## Former entry 92: Finite projective dimension under comparison maps and algebra extensions

Status: proved/agent; Frobenius restriction also has an exact classical literature match

Statement: Let A be a finite-dimensional k-algebra. For a finite
Frobenius extension A subset S, restriction preserves the projective
dimension of every finite left S-module of finite projective dimension.
Consequently findim S<=findim A, with equality if the extension splits
as A-bimodules. In particular findim(A tensor_k C)=findim A for every
finite-dimensional Frobenius k-algebra C. For the radical-square-zero
cyclic Nakayama algebra C_r on r>=1 vertices, identify finite left
A tensor_k C_r-modules with r-periodic A-complexes X. Such X has finite
projective dimension exactly when it is acyclic and all cycle modules
Z_iX have finite projective dimension. For acyclic X,
pd_(A tensor C_r) X=max_i pd_A Z_iX, including infinite values and
with pd(0)=0. The Frobenius convention is
_S S_A isomorphic to Hom_A(_A S_S,_A A_A), where _A S is finitely
generated projective and (s f a)(x)=f(xs)a.

For any actual A-map f:U->V and projective epimorphism p:P->V,
put K_f=ker((f,p):U direct_sum P->V). Let s(f) be the first n>=0
such that Omega^n f is invertible modulo projectives, or infinity.
Then s(f)<infinity exactly when pd K_f<infinity, and in that case
pd K_f<=s(f)<=pd K_f+1, with pd(0)=0. No map between the initial
Hanson--Igusa modules M_k,N_k (k>=1) induces a stable isomorphism
after any finite number of syzygies.

For every finite A--B bimodule M, the triangular algebra
Lambda=[[B,0],[M,A]] satisfies
findim_L Lambda<=findim_L A+findim_L B+1 when both bounds are finite.
For any finite-dimensional A and T=A/rad A, the algebra [[A,T],[T,A]],
with the quotient actions and both cross products zero, has left
finitistic dimension zero. These assertions hold over every field.

For Gamma=[[A,DA],[A,A]] with both cross products zero and
e_1=diag(0,1), every nonzero, possibly infinitely generated left
Gamma-module M of finite projective dimension satisfies
pd_Gamma M=pd_A(e_1M), with e_1M nonzero. Consequently Gamma and A
have equal little finitistic dimensions and equal big finitistic
dimensions, separately on each side, over every field. No finite
projective dimension of DA is assumed.

Evidence:
- [Positive nilpotence, cycle criterion and action-correct Frobenius proof](../notes/2026-09-09-185059-positive-syzygy-nilpotence-and-frobenius-transport.md)
- [Actual comparison maps, arbitrary triangular gluing and the cyclic return summand](../notes/2026-09-10-104126-actual-syzygy-maps-and-fixed-enlargement-obstructions.md)
- [Cyclic dual/regular matrix algebra and arbitrary-module restriction](../notes/2026-09-10-131726-a-cyclic-matrix-algebra-preserves-finitistic-dimensions.md)

Dependencies: 39 for the Hanson--Igusa input pairs; Nakayama--Tsuzuku's
exact primary antecedents are identified in the first evidence note.

## Former entry 94: Finite-pd modules under the Auslander condition and injective cuts

Status: proved/agent; the injective-term estimate and canonical tilting construction also have exact literature matches

Statement: Let A be a finite-dimensional algebra over any field and use
finite left modules. Assume pd I^i(A)<=i in the minimal injective
resolution. Let T be the basic sum of injective types occurring there
and d=pd T. Then T is exactly the sum of finite-pd indecomposable
injectives, d is finite, and pd I(S)=grade S for every simple S,
including infinite values. A module M of finite pd satisfies
pd I^q(M)<=pd M+q. The exact category of finite-pd modules has enough
projectives add(A) and enough injectives add(T).
For each nonzero minimal regular cosyzygy C_n, pd C_n=n and
Ext_A^j(C_n,C_n)=0 for all j>0; for n>d, T direct_sum C_n is tilting.
Nevertheless, over a six-dimensional Auslander--Gorenstein algebra
of self-injective dimension one, an arbitrary individual-summand cut
of the injective envelope of a projective module can have both
intersection and projected image nonprojective of infinite pd and
period one. This last assertion uses repeated copies of one injective
type. There is also an Auslander--Gorenstein algebra of self-injective
dimension two whose actual regular C_1 has pd one and is self-orthogonal,
but a whole-isotypic cut between distinct injective types gives two
infinite-pd pieces. Neither assertion excludes a better decomposition.

Over every field there is also a ten-dimensional Auslander--Gorenstein
algebra A=B tensor_k k[x]/(x^2), where B has quiver
1 --a-> 2 --b-> 1 and relation ba=0, with self-injective dimension
and finitistic dimension two. Its finite-pd exact category consists
exactly of representations with free k[x]/(x^2)-modules at both
vertices. It has infinitely many pairwise nonisomorphic exact-simple
objects of pd two, over every field. Over finite fields their
dimensions are unbounded. The regular projective A has exact
composition series of lengths four and five, so even unique length
fails for a self-orthogonal object under the full Auslander condition.

Evidence:
- [Finite injective generator, rigid cosyzygies and explicit projective cut](../notes/2026-09-09-192536-finite-injective-generators-and-projective-summand-cuts.md)
- [Whole-isotypic cut of an actual canonical cosyzygy](../notes/2026-09-09-200507-whole-isotypic-cuts-of-a-canonical-cosyzygy.md)
- [Infinitely many exact simples and two composition lengths for the regular module](../notes/2026-09-10-100427-finite-pd-composition-series-under-the-auslander-condition.md)

Dependencies: none in this catalog; exact primary antecedents are
identified in the evidence note.

## Former entry 101: Extremal graded Tachikawa restrictions and a canonical two-cycle countertest

Status: proved/agent

Statement: Let A be finite-dimensional and nonnegatively graded over
any field, with A_0=k, top degree L and h(t)=H_A(t). If
Ext_A^i(DA,A)=0 for every i>0, then dim A_L=1 and
H_(Hom_A(DA,A))(t)=h(t)^2/h(t^(-1)), with minimum degree L and
one-dimensional component there. With an internal shift adding L,
C=End_A(A direct_sum DA[L]) is nonnegatively graded; unless A is
self-injective, C_0 is the radical-square-zero two-cycle. In the
hypothetical non-self-injective case under full vanishing, nonzero
extremal degree-zero maps u:A->DA[L] and v:DA[L]->A satisfy
rank(u)+rank(v)<dim A, and C is nonprojective over C_0 on both sides.

The extremal Hilbert identities and degree-zero structure alone,
even with projectivity of every C_i as a left C_0-module, do not
imply the Ext vanishing: A=k<x,y>/(x^2,y^2,yx) satisfies them, but
H_(Ext_A^1(DA,A))=2t+t^2 and dim Ext_A^i(DA,A)=4i for i>=2.
With sigma exchanging x,y, it also satisfies both graded flip
identities and equality in all type bounds of claim 89 when char k!=2.
No assertion is made that infinite dominant dimension can be omitted
from a further grading argument.

Under the full vanishing hypothesis, let P be the alternating cochain
complex of A and Q=DA[L] given by u,v, and d its lowest nonzero internal
homology degree. Then H^j(Q tensor_A P)_d=H^j(P)_d for every j, with
no homology below d. This is ordinary complex homology, not positive self-Tor.
On one fixed sixteen-dimensional algebra, regradings give the same
canonical Hom identity and extremal homology in degree one while every
positive self-Tor of Q vanishes in an arbitrarily long initial internal
range. Full Tachikawa I vanishing fails for that algebra.

Evidence:
- [Extremal-degree proof, complete Ext calculation and canonical component actions](../notes/2026-09-09-213938-the-extremal-hilbert-restriction-and-a-canonical-two-cycle.md)
- [Zero-shift periodic Ext, strict rank defect and the tensor countertest](../notes/2026-09-10-104126-relative-bar-and-uniform-strong-nakayama-detection.md), sections 6–7.
- [Lowest homology transport and weighted internal separation](../notes/2026-09-10-111054-derived-dual-powers-and-the-extremal-homology-defect.md), sections 5–7.

Dependencies: `homological-implications:89` for the flip identities
being tested; the new statements are proved directly.

## Former entry 103: Regular Wakamatsu tails and the Auslander–Reiten branch

Status: proved/agent

Statement: Let A be finite-dimensional over any field and T a finite
left Wakamatsu tilting module with pd_A T=n<infinity. Write its minimal
Hom_A(-,T)-exact coresolution as 0->K_i->T_i->K_(i+1)->0, with
K_0=A and T_i in add(T), and put Q_i=End_A(K_i)/[add(T)]. If this
coresolution does not terminate, then all K_i have finite projective
dimension and, for i>=n,

    Q_i is isomorphic to a fixed nonzero unital ring Q,
    pd_A K_i=i+c,
    0<=c<=n-1 if n>=1, and c=0 if n=0.

The positive self-Ext groups stabilize for i>=n. Their exact highest
nonzero degree is c when c>0; they all vanish when c=0. For i>=n and
r>=1, Ext_A^r(K_(i+r),K_i)=Q_(i+r); for r>=n+1,
Ext_A^r(K_r,A)=Q_r. These identifications send the corresponding
canonical splices to the identity.
For C_l=[T_0->...->T_l] in degrees 0,...,l, the diagonal augmentation
A->product_l C_l has a retraction in D(A-Mod). A retraction factoring
through a finite subproduct exists exactly when the coresolution
terminates. In the c=0 nonterminating branch, V=T direct_sum K_n is
classical tilting, Gamma=End_A(V)^op, and P=Hom_A(V,T) is projective
Wakamatsu over Gamma but not a generator. For E=End_Gamma(P)^op,
P is a nonprojective finite right E-module with
Ext_(Eop)^{>0}(P,E direct_sum P)=0. At universal scope over a fixed
field, every projective Wakamatsu module is a generator if and only
if Auslander–Reiten holds for every finite-dimensional algebra.
No termination or nonzero canonical occurrence is asserted.

Evidence:
- [Regular-tail identities, tilting transport, purity and finite-stage obstruction](../notes/2026-09-09-220658-regular-tail-self-extensions-and-the-auslander-reiten-branch.md)

Dependencies: none in this catalog; balanced Wakamatsu duality and
the endofinite pure-injectivity theorem are source-matched in the note.

## Former entry 104: The highest Wakamatsu self-extension has zero coinvariants

Status: proved/agent

Statement: Let A be finite-dimensional over any field and T a finite
left Wakamatsu tilting module of finite projective dimension n. Suppose
its minimal regular coresolution does not terminate, with the tail
notation and offset c of claim 103. Put B=A^op, S=End_A(T)^op,
Q=End_A(K_i)/[add(T)] for i>=n, and let L be the canonical localization
of A into T's derived right perpendicular. There is an actual dg
homological epimorphism B->R=REnd_A(L), with H^0(R)=Q, degreewise
finite cohomology, and H^q(R)=Ext_A^q(K_i,K_i) for q>0. Its Hochschild
chain complex has no positive cohomological degrees. If c>0 and
H=Ext_A^c(K_i,K_i), with the canonical Q-bimodule actions, then

    H!=0, HH_0(B,H)=HH_0(Q,H)=0,
    HH_1(B,H)=0.

Here the B-actions restrict along the canonical B->Q. Consequently
Q/rad Q cannot be a single split matrix block when c>0. If a late
K_i has just one indecomposable type outside add(T), with residue
division ring k, nontermination forces c=0 and yields the right ARC
counterexample over S from claim 103. No unsplit local-ring exclusion,
vanishing over Q in Hochschild degree one, or full WTC resolution is
asserted.

Evidence:
- [Actual localization, two-algebra cyclicity, finite bar edges and the split-block exclusion](../notes/2026-09-09-224608-wakamatsu-localization-and-highest-self-extension-traces.md)
- [The unit removes the first Hochschild edge also when c=1](../../gorenstein-symmetry-proof/notes/2026-09-09-231446-the-localization-unit-and-the-first-nonzero-self-tor.md), section 5.

Dependencies: `homological-implications:103` for the tail identities
and ARC branch; Iyama–Yang and Keller are source-matched in the note.

## Former entry 105: Adjacent Wakamatsu mutations retain a positive self-extension

Status: proved/agent

Statement: In the positive-offset setting of claim 103, fix i>=n+1,
X=K_i, Z=K_(i+1), Q=End_A(X)/[add(T)], and H=Ext_A^c(X,X).
Every alpha in Q defines a reverse adjacent extension
0->X->E_alpha->Z->0 by pushing out the canonical coresolution
sequence. Then

    Ext_A^(c+1)(E_alpha,E_alpha)=H/(alpha H+H alpha),
    Ext_A^q(E_alpha,E_alpha)=0 for q>c+1.

Choose a representative a of alpha and its ordinary Fitting
decomposition X=X_e direct_sum X_f, with a invertible on X_e and
nilpotent on X_f. In C=per(A)/thick(T), write x_f for the image of
X_f. If X_f=0, E_alpha belongs to add(T). Otherwise, setting
d=max{q>=0: Hom_C(x_f,x_f[q])!=0} and V=Hom_C(x_f,x_f[d]),
the exact highest positive self-Ext degree of E_alpha is d+1 and

    Ext_A^(d+1)(E_alpha,E_alpha)
       =V/(alpha_f V+V alpha_f)!=0,
    thick_C(image E_alpha)=thick_C(x_f).

The displayed quotients are vector spaces with the indicated actions.
Thus no such extension produces a nonzero rigid relative object;
generation by the surviving summand is not asserted automatically.

Evidence:
- [Actual extensions, both actions, nilpotent cone and exact Fitting summand](../notes/2026-09-09-224608-adjacent-wakamatsu-mutations-and-the-surviving-summand.md)

Dependencies: `homological-implications:103`; the Iyama–Yang
subfactor theorem is source-matched in the note.

## Former entry 106: Acyclic degree-one tails admit finite tilting replacements

Status: proved/agent

Statement: Let T be a finite left Wakamatsu tilting module of finite
projective dimension over a finite-dimensional algebra A over any field.
In a nonterminating tail of claim 103, let K_i be sufficiently late and
suppose Ext_A^q(K_i,K_i)=0 for q>=2. Remove its add(T) summands, leaving X.
On the indecomposable types X_a of X, put an arrow a->b exactly when
Ext_A^1(X_a,X_b)!=0, counting loops as cycles. If this full graph is
acyclic, there is a finite module Y filtered by the X_a with
Ext_A^{>0}(Y,Y)=0 and thick(Y)=thick(X), such that T direct_sum Y is
classical tilting. Nontermination then gives a nonprojective finite right
S=End_A(T)^op-module P with Ext_(Sop)^{>0}(P,S direct_sum P)=0.
It is impossible if T has as many indecomposable summand types as A has
simple types. The earlier semisimple relative-endomorphism case implies
the stated acyclicity and is included.
In particular, let n=pd(DA_A)=id(_A A)<infinity and C_n be the n-th
right regular cosyzygy. If Ext_(Aop)^q(C_n,C_n)=0 for q>=2 and the full
Ext¹ graph of its noninjective types is acyclic, then id(A_A)<infinity.
For n<=2 the higher-Ext condition is automatic. For a full cyclic strongly
connected component of the types X_a, let M_0 be a direct sum of positive
copies of every type in that component. If 0->M_0->E->F->0 has F filtered
by those types, then Ext_A^1(E,E)!=0, including F=0. Thus no finite
extension envelope retaining that whole sum is rigid. Neither arbitrary
acyclicity of the canonical graph nor a full resolution is asserted.

Evidence:
- [Finite universal coextensions, the actual transported core and GSC](../notes/2026-09-09-234817-acyclic-cosyzygy-extensions-and-gorenstein-symmetry.md)
- [The semisimple case and its actual simultaneous cosyzygies](../notes/2026-09-09-231446-semisimple-cosyzygy-endomorphisms-and-gorenstein-symmetry.md)
- [Cyclic envelopes and the exact universal-coextension recurrence](../notes/2026-09-10-001224-cyclic-coextensions-and-the-persistent-reverse-extension.md)

Dependencies: `homological-implications:103,104`; `gorenstein-symmetry-proof:13,103,106`
for the canonical specialization and the semisimple sufficient condition.
The standard universal coextension is source-matched to Hille–Perling in the note.

## Former entry 111: Radical degeneration loses Ext vanishing and finite injective dimension

Status: proved/agent

Statement: Over every field k and for every r>=1, there are a split
path-length-graded algebra A_r and a finite left brick M_r with
dim A_r=8^r, dim M_r=4^r, pd M_r=r, and

    Ext_(A_r)^i(M_r,M_r)=0 for all i>0,
    Ext_(A_r)^i(M_r,A_r)=0 for i!=r,
    dim Ext_(A_r)^r(M_r,A_r)=2^r.

Nevertheless gr_rad M_r has a nonzero projective direct summand, and
dim Ext_(A_r)^i(gr_rad M_r,A_r)=binomial(r,i)3^i for 0<=i<=r.
Under gr_rad A_r=A_r, the extended radical Rees family over k[t]
has torsion submodule k[t]/(t) in its first regular Ext group.
The algebra varies with r; no all-degree regular-orthogonal module
or failure of an algebra-dependent detection bound is asserted.

There is also, for every r, a nongradable indecomposable left module X_r
of infinite projective dimension over a split graded algebra B_r,
with dim B_r=4*8^r, dim X_r=3*4^r,
Ext_(B_r)^i(X_r,B_r)=0 for i<r and first nonzero regular Ext of
dimension 3*2^r in degree r, while
dim Hom_(B_r)(gr_rad X_r,B_r)=3.
This variant is not asserted to be self-orthogonal or a brick.

Over every field there is also a split commutative local symmetric
algebra A of dimension five whose radical associated graded algebra
G has infinite injective dimension. For the simple G-module k,
dim Ext_G^i(k,G)=3*2^(i-1) for every i>=1. Let
R=sum_(d in Z) (rad A)^d t^(-d), with (rad A)^d=A for d<=0,
be the extended radical Rees algebra over k[t], and let K=k[t] be
the Rees module of the simple A-module. For every i>=1,
Ext_R^i(K,R) is finite t-primary torsion with exactly 2^(i-1)
cyclic elementary summands, all of exponent one:
Ext_R^i(K,R) is isomorphic to (k[t]/(t))^(2^(i-1)) as k[t]-modules.
Ext_R^0(K,R) is free of rank one. The generic module has nonzero Hom
into A and is not a Strong Nakayama witness. This A admits a different
positive grading.

Evidence:
- [Radical filtration, rigid-brick tensor family and exact Rees torsion](../notes/2026-09-10-013400-radical-degeneration-and-arbitrarily-long-ext-vanishing.md)
- [Symmetric five-dimensional algebra and regular Rees torsion in every degree](../notes/2026-09-10-023442-filtered-euler-transfer-and-unbounded-rees-torsion.md), sections 2–3.
- [Exponent-one pairing factorization](../notes/2026-09-10-083249-uniform-rees-annihilation-and-the-thickening-defect.md), section 7.

Dependencies: none in this catalog; explicit projective resolutions and
Künneth over a field.

## Former entry 115: Injective repairs of radical maps and their summand obstruction

Status: proved/agent

Statement: Let A be finite-dimensional over any field and M a finite
indecomposable noninjective left module with Ext_A^1(M,M)=Ext_A^2(M,M)=0.
Put E=End_A(M), let J_inj be its ideal of maps through injectives,
and choose alpha in rad(E). Let I be the injective envelope of
ker(alpha), extend its inclusion to j:M->I, and set
f=(alpha,j):M->M direct_sum I and L=coker(f). Then f is monic and
Ext_A^1(L,L)!=0. This nonrigidity also holds for any finite injective
I and j making f monic, without minimality.

If alpha belongs to J_inj, then j is the injective envelope of M
and L is isomorphic to M direct_sum Omega^(-1)M. If alpha does not
belong to J_inj and Ext_A^1(I,M)=0, then L is indecomposable.
In the latter costable branch, without the cross-Ext vanishing,
every nontrivial idempotent ell of End_A(L) has nonzero obstruction
(ell pi)^*xi in ker(alpha_*:Ext_A^1(I,M)->Ext_A^1(I,M)), where
pi:M direct_sum I->L and xi is the repaired extension class.

If M satisfies Ext_A^{>0}(M,M direct_sum A)=0, its ordinary
cosyzygy C=Omega^(-1)M satisfies the full ARC condition exactly when,
with I the injective envelope of M, Ext_A^{>0}(I,A)=0,
Hom_A(I,A)->Hom_A(M,A) is surjective, and Ext_A^{>=2}(I,M)=0.
Unconditional ordinary indecomposability of the minimal repair is
false over a seven-dimensional algebra, even for projective input
and nonzero costable alpha; every summand in that example has
nonzero first regular Ext. No general ARC summand extraction is asserted.

Evidence:
- [Whole-cokernel Ext, exact splitting, idempotent obstruction and the explicit decomposition](../notes/2026-09-10-100427-global-injective-repairs-and-their-summands.md)

Dependencies: none; the maps, exact sequences and symbolic example are
proved in the evidence note.

## Former entry 121: Projective-factor nilpotence and failure of infinite-radical lifting

Status: proved/agent

Statement: Let A be finite-dimensional over a field, of Loewy length ell.
On projective-free finite modules the ideal P of maps through finite
projectives satisfies P^ell=0, and P^(ell-1)=0 if A is self-injective
and ell>=2. The self-injective bound is sharp over every field.
For fixed projective-free X,Y, stable quotienting maps the ordinary
module-category infinite radical onto the stable infinite radical,
with kernel P(X,Y) intersect rad_mod^infinity(X,Y).

This kernel can be nonzero even at a stable brick over a symmetric
algebra with P^2=0. Over every field of characteristic different from
two, B=k[x,y]/(x^2,y^2) and U=B/(y-x) satisfy
End_st(U)=k, rad_st^infinity(U,U)=0, and
rad_mod^infinity(U,U)=P(U,U)=k x_U!=0. Moreover
dim_k Ext_B^i(U,U)=1 for every i>=1, so U is not self-orthogonal.

Over an algebraically closed field of characteristic different from two,
this same B has an extension- and Omega^(+/-1)-closed full Frobenius
subcategory E with projective-injectives add B and countably infinitely
many indecomposables. Its intrinsic infinite radical equals the ambient
ordinary infinite radical restricted to E, with exact nilpotence index
five. The simple B-module has no right E-approximation. Every
nonprojective indecomposable of E has nonzero self-Ext^1.

Evidence:
- [Uniform bound, quotient identity and explicit all-degree countertest](../notes/2026-09-10-120749-projective-factor-nilpotence-and-stable-radical-depth.md), sections 2 and 5.
- [Frobenius closure, the exact radical and approximation failure](../notes/2026-09-10-123754-a-countable-frobenius-subcategory-with-nilpotent-infinite-radical.md).

Dependencies: none; finite module length, stable quotienting and explicit maps.

## Former entry 125: Exact grade and the finite homological core under the Auslander condition

Status: proved/agent

Statement: Let A be basic finite-dimensional over any field and satisfy
pd I^q(A)<=q for every q>=0. Use left modules, and let T=D(eA) be the
basic sum of occurring injective types, d=pd_A T, and f the sum of
primitive labels of left projectives with finite injective dimension.
For every finite M, grade M=min{grade S:S a composition factor of M},
including infinity. The full regular-orthogonal modules are exactly
mod(A/AeA); the bounded derived regular-dual kernel consists exactly of
complexes whose cohomology lies there. This kernel description alone
requires only finite pd of every occurring regular injective term,
and holds without basicness. Under that weaker hypothesis every finite
grade is at most pd T.

One has thick(T)=thick(Af), whose ordinary modules are precisely those
of both finite pd and finite id. The module fT is classically tilting
over fAf, with endomorphism algebra (eAe)^op; in particular |e|=|f|.
The actual localization R=Cone(Af tensor_(fAf)^L fA->A) is nonpositive,
with H^0R=A/AfA and RHom_right-A(R,A)=0. Its left regular dual vanishes
iff e=f. Otherwise its first nonzero degree is
min{grade_left S_i:i outside f}<=d, and that cohomology is naturally
Ext_left-A^g(A/AfA,A), for this minimum g.

For Gamma=eAe and N=eA, restriction is fully faithful on per(A) into
D^b(Gamma-mod) and gives natural Gamma-A bimodule isomorphisms
Ext_Gamma^q(D Gamma,N)=Ext_A^q(T,A) for every q>=0. The generator N is
a cogenerator iff d=0. If d>0, N direct_sum D Gamma has nonzero self-Ext
in degree d and no self-Ext above d. No finite pd over Gamma, equality
e=f, or termination of the regular resolution is asserted.

Evidence:
- [Exact grade, bounded kernel and remaining quotient Tor](../notes/2026-09-10-152237-exact-grade-and-the-missing-simple-derived-kernel.md)
- [Common thick category, actual quotient and both full duals](../notes/2026-09-10-152237-the-finite-homological-core-and-its-two-regular-duals.md)
- [Natural corner Ext and loss of injectivity under canonical tilting](../notes/2026-09-10-152237-the-injective-corner-retains-the-positive-ext-degree.md)

Dependencies: 94 for the actual finite-pd injective generator and
resolution estimates on both sides; 55 for the established finite-
injective-dimension implication on the Auslander stratum.

## Former entry 128: Resolution support and the common mixed-Tor obstruction

Status: proved/agent

Statement: Over any field, let Gamma be finite-dimensional, X a finite
left module, X*=Hom_Gamma(X,Gamma), and F the functor of claim 27.
The injective envelope of FX lies in add(T_2(Gamma)e) iff X is
torsionless. If Ext_Gamma^{>0}(X,Gamma)=0, every term of its minimal
injective resolution lies there iff X is Gorenstein-projective.
A nonprojective FX is not stably isomorphic to its Nakayama transform.

Under the same regular-Ext hypothesis, Y=T(Gamma) tensor_Gamma X
preserves nonprojectivity and, naturally for every n>=0,
Ext_T(Gamma)^n(Y,Y)=Ext_Gamma^n(X,X) direct_sum D Tor_n^Gamma(X*,X).
Every cyclic pushdown of T_r(Gamma)e tensor_Gamma X gives this same Y.
For the cyclic block shift sigma, T_r(Gamma) crossed C_r is
Mat_r(T(Gamma)) in every characteristic and gives the same corner module.
If also Ext_Gamma^{>0}(X,X)=0, the positive Yoneda ideal of Y is square-zero:
Ext_T(Gamma)^p(Y,Y) Ext_T(Gamma)^q(Y,Y)=0 for all p,q>0.
This does not assert vanishing of the individual groups.

For any Frobenius Lambda, finite self-orthogonal U=Lambda direct_sum M,
nu=D Hom_Lambda(-,Lambda), and A=End_Lambda(U)^op, naturally for n>=0,
Ext_(A^op)^n(DA,A)=Ext_Lambda^n(U,nu^(-1)U) and
Ext_A^n(DA,A)=Ext_Lambda^n(nu U,U). If M is nonprojective, A is
not self-injective. For Lambda=T_2(Gamma), M=FX and full ARC input X,
both families equal D Tor_n^Gamma(X*,X) for n>0. The endomorphism
algebra of Lambda direct_sum M direct_sum nu M has dominant dimension
q+1, where q is the first positive nonzero such Tor degree, or infinity.
Universally over each fixed field, TC1 implies TC2 for symmetric algebras;
no implication to TC2 for arbitrary self-injective algebras is asserted.

For arbitrary finite left Gamma-modules X,Z and n>=1,
Tor_n^Gamma(X*,Z)=Hom_st-Gamma(X,Omega^(n+1)Z) naturally.
There is a natural exact sequence
0 -> Hom_st-Gamma(X,Omega Z) -> X* tensor_Gamma Z -> Hom_Gamma(X,Z)
-> Hom_st-Gamma(X,Z) -> 0, with the evaluation middle map.
For nonprojective full ARC input X, set M=FX, V_n=Tor_n^Gamma(X*,X),
and K=ker(X* tensor_Gamma X -> End_Gamma(X)). In stable mod T_2(Gamma),
M[a] direct_sum nu M[b] is presilting exactly when all V_n (n>0) vanish
and either a=b, or abs(a-b)=1 and K=0. Differences at least two never
work. No division-ring hypothesis on End_st-Gamma(X) is required.

In the matched configuration of claim 126, N=eA and N*=Ae, put
R=cone(Ae tensor^L_Gamma eA -> A). Then
Tor_n^Gamma(N*,N)=H^(-n-1)R as A-bimodules for n>=1.
Each surviving group has all regular Ext zero on both A sides and
infinite projective dimension on both sides. Its vanishing is unproved.

Evidence:
- [Actual injective envelopes and complete-resolution support](../notes/2026-09-10-165729-complete-resolution-support-and-gorenstein-projectivity.md)
- [Cyclic symmetric completion and the mixed Tor formula](../notes/2026-09-10-170058-cyclic-symmetric-completion-retains-the-mixed-tor.md)
- [Both endomorphism regular-Ext families and the orbit sum](../notes/2026-09-10-170058-the-endomorphism-core-retains-the-mixed-nakayama-defect.md)
- [Negative Tate degrees and the actual canonical quotient](../notes/2026-09-10-170058-mixed-tor-and-the-negative-canonical-quotient.md)
- [Arbitrary-module Tor identity and exact shifted-orbit obstruction](../notes/2026-09-12-232235-induced-self-orthogonality-and-the-two-orbit-obstruction.md)
- [Group-graded Yoneda products and the square-zero ideal of the symmetric induced module](../notes/2026-09-13-082944-finite-covers-cohomology-operators-and-square-zero-yoneda.md), sections 2 and 6.

Dependencies: 27, 126.

## Former entry 132: Finite-pd brick reductions and their repair obstructions

Status: proved/agent

Statement: Fix any field k and finite left modules. For every nonzero
finite-dimensional A, B=A tensor_k k[epsilon]/(epsilon²) has
findim B=findim A and no nonzero ordinary brick of finite pd.
Thus the universal assertion that unbounded finite pd over an algebra
forces unbounded finite-pd ordinary-brick pd over that same algebra is
equivalent to universal little FDC over k.
For every A, findim_left A>0 iff A has a projective-free stable brick
of pd one, iff A is not right Kasch.

For n>=1 let A_n be the radical-square-zero line on n+1 vertices and
B_n=A_n tensor_k k[epsilon]/(epsilon²). Then dim B_n=4n+2 and
findim B_n=n. The B_n-module with the dual numbers at each vertex
and epsilon on every arrow is a stable brick of pd n. The endpoint
kernel repairs from the module supported by the dual numbers only at the
initial vertex reach it in n steps while preserving pd n. This makes no fixed-algebra unboundedness assertion.

For finite-pd M with d=pd M>=1, a stably nilpotent endomorphism alpha,
and a projective epimorphism p:P→M, let K=ker[(alpha,p):M⊕P→M].
Then pd K=d; for every beta:P→P with p beta=alpha p, the restriction
of diag(alpha,beta) to K factors through P. For e>=1, put
R_e=k[x_1,...,x_e]/(x_1,...,x_e)². Then Lambda_e=k(0→1) tensor R_e
has dimension 3(e+1) and
findim one, but X_e=(R_e→0) requires at least e single-endomorphism
repairs to become a stable brick; e choices suffice. Every nonprojective
summand selected along any such sequence has pd one. More generally
for a finite commutative local R the exact optimum from (R→0) is
its maximal ideal's minimal number of generators.

For e>=2, simultaneously repairing a basis of rad End_st X_e gives
an indecomposable pd-one module with stable End k⊕k^(e³−e), with
square-zero radical. At e=2 stable-End dimension increases from 3 to 7.
Neither general termination nor same-algebra higher-pd stable-brick
extraction is asserted.

Evidence:
- [Tensor elimination and the ordinary/stable distinction](../notes/2026-09-10-191201-finite-projective-dimension-and-the-ordinary-brick-obstruction.md)
- [Exact iteration and the simultaneous-repair obstruction](../notes/2026-09-10-193751-iterated-repairs-and-the-number-of-radical-generators.md)

Dependencies: 92 for Frobenius transport and the periodic-cycle comparison.

## Former entry 134: Fixed faithful-brick and semibrick reductions of finitistic dimension

Status: proved/agent

Statement: Fix any field k and finite left modules. For every nonzero
finite-dimensional k-algebra A there are fixed algebras Lambda_2,Lambda_3
with center k, dimensions 2 dim_k A+4 and 2 dim_k A+5, respectively, and
findim_left Lambda_j=max(1,findim_left A). Every nonzero finite A-module M
admits an ordinary Lambda_2-brick B_M with
pd B_M=max(1,pd_A M), including infinity, and
Ext_Lambda_2^q(B_M,B_M)=Ext_A^q(M,M) for q>=2.
The same pd is attained by a faithful ordinary brick of regular grade one.
Here regular grade is the least q>=0 with Ext^q(-,Lambda_j) nonzero.
All these nonprojective ordinary bricks are projective-free stable bricks.

For every nonempty finite or countable sequence of nonzero finite A-modules
M_i there is a semibrick S={N_i} over the single algebra Lambda_3, with
each N_i faithful, End(N_i)=k, regular grade one, and
pd N_i=max(1,pd_A M_i), including infinity. If every M_i has finite pd,
W=Filt(S) is a length wide subcategory of mod Lambda_3, with simple objects
exactly S and with all objects of finite ambient pd. Every nonzero object
is faithful of regular grade one. For all nonzero E,F in W,
Ext_W^1(E,F)=Ext_Lambda_3^1(E,F)!=0; hence W has no nonzero projective
or injective objects in its own exact structure. Moreover
sup{pd_Lambda_3 E:E in W}=sup_i max(1,pd_A M_i).
No higher intrinsic/ambient Ext identification is asserted.

For either construction, let N frame M direct_sum A and put i(U)=(0,U).
Then Omega_Lambda_j N = i(Omega_A M) direct_sum a projective module and
Omega_Lambda_j^q N = i(Omega_A^q M) for q>=2, up to isomorphism.
For R=res_Lambda_3(S), the smallest resolving subcategory containing S,
R intersect i(mod A)=i(res_A{M_i}). Its ambient pd supremum, for finite-pd
inputs, is again sup_i max(1,pd_A M_i).

For each fixed k, universal little FDC is equivalent to boundedness of
finite pd on ordinary bricks in each finite-dimensional k-algebra, and
also to boundedness on projective-free stable bricks in each algebra.
It is further equivalent to boundedness of finite pd in each semibrick
of faithful grade-one ordinary bricks over every algebra with center k.
These reductions change the algebra and assert no uniform bound or
same-algebra brick extraction.

Evidence:
- [Fixed framing, regular grade, Ext and minimal syzygies](../notes/2026-09-10-202227-fixed-kronecker-framing-and-finite-projective-dimension.md)
- [Faithful semibricks, wide categories and resolving recovery](../notes/2026-09-10-202227-faithful-semibricks-wide-categories-and-resolving-recovery.md)

Dependencies: none; the second note locates the semibrick--wide literature ingredient.

## Former entry 135: The Finitistic Auslander Conjecture is false

Status: refuted

Statement: Over every field k of characteristic different from two there
is a six-dimensional local algebra A with findim_left A=findim_right A=0
and finite left modules V_h, for all h>=1, satisfying
lAb_A(V_h)=LAb_A(V_h)=h and pd_A V_h=infinity. Thus both flAb(A) and
FLAb(A) are infinite. Here lAb and LAb bound eventual positive Ext
vanishing against every finite target and every arbitrary target,
respectively; flAb is the supremum of finite lAb values on finite sources,
and FLAb the supremum of finite LAb values on arbitrary sources.
One can take dim_k V_h=3*2^(h-1); over C all V_h can have dimension three.
Consequently Wei's universal FAC is false, and FDC(A) does not imply
FAC(A) for a fixed algebra.

Over C a single sixteen-dimensional algebra Lambda with center C and
findim_left Lambda=1 admits a semibrick {N_h:h>=1} of faithful
fourteen-dimensional ordinary bricks with lAb(N_h)=LAb(N_h)=h,
infinite projective dimension and regular grade one. Regular grade is
the least q>=0 with Ext_Lambda^q(N_h,Lambda) nonzero.

Evidence:
- [Complete independently audited proof](../notes/2026-09-10-205257-finitistic-auslander-counterexample.md)
- [Exact source match and proof audits](../notes/2026-09-10-205257-finitistic-auslander-source-and-proof-audits.md)
- [Finite QPA verification and certificate manifest](../../../results/homological-implications/fac-squaring-gf17.md)

Dependencies: 134 for the faithful-semibrick refinement only; the
six-dimensional counterexample is proved directly from its multiplication.

## Former entry 139: Strong Nakayama witnesses give square-zero self-orthogonal tau-tilting witnesses

Status: proved/agent

Statement: Over every field k, let R be a nonzero finite-dimensional
k-algebra and N a finite right R-module. Put
A=[[R,R],[R tensor_k N,R]], with the outside R-actions and both products
between the off-diagonal blocks zero. Let e1 be the first block identity
and T=e1A direct_sum (R,0). Then T is tau-tilting, its annihilator is the
lower-left square-zero ideal J, and it is self-orthogonal exactly when
Ext_R^i(N,R)=0 for every i>=0. If N is nonzero, T is not 1-tilting.
For finite g=inf{i>=0:Ext_R^i(N,R)!=0}, its first positive self-Ext
is in degree g+2 and has dimension (dim_k R) dim_k Ext_R^g(N,R).

More generally, fix a commutative artinian base C. For every artin
C-algebra R and finite left R-module M there are an artin C-algebra B
and a tau-tilting U with square-zero annihilator isomorphic to M as a
C-module, satisfying

```text
Ext_B^1(U,U)=0,
Ext_B^q(U,U)=Ext_R^{q-2}(M,R)                     (q>=2),
|B|=|U|=|R|+2|C|,
length_C B=length_C R+length_C M+3 length_C C,
length_C U=length_C R+3 length_C C.
```

If M is nonzero, U is not 1-tilting. Thus S-tau_all,C implies SNC_all,C
over each fixed commutative artinian base. Universal SNC is equivalent
to S-tau restricted to modules with square-zero annihilator; over a
field it is also equivalent to the conclusion for every original
displayed pair (A,T). No same-algebra implication or unrestricted reverse
implication is asserted. The artin-base extension is proved/agent without
an independent audit; it strengthens the scope of the existing arrow.

Evidence:
- [Explicit construction and both directions](../notes/2026-09-10-222052-strong-nakayama-to-square-zero-self-orthogonal-tau-tilting.md)
- [Exact first-self-extension formula](../notes/2026-09-10-222052-the-first-self-extension-detects-the-regular-grade.md)
- [Independent full audits](../notes/2026-09-10-222052-square-zero-grade-and-diagonal-proof-audits.md)
- [Two-vertex realization and universal branch audit; alternative proof not independently audited](../notes/2026-09-13-130543-two-vertex-snc-transfer-and-universal-branch-audit.md).
- [Artin-base construction and universal transfer; not independently audited](../notes/2026-09-16-185647-artin-base-strong-nakayama-tau-tilting-transfer.md).

Dependencies: 54 for the tau-tilting dictionary;
`self-orthogonal-tau-tilting:5` for the reverse implication on all
square-zero-annihilator pairs only.

## Former entry 151: Arbitrarily large Grothendieck ranks over a fixed selfinjective algebra

Status: proved/agent

Statement: Let k be a field, q in k* have infinite multiplicative order,
and S=k<x,y>/(x^2,y^2,xy+qyx). For every r>=1 and nonzero parameters
t_1,...,t_r in distinct q^Z-orbits, let C_t be the LEFT S-module with
basis e,f and xe=tf, ye=f, xf=yf=0. The full inverse image T_r of
thick(C_(t_1),...,C_(t_r)) under Db(S-mod)->stable(S-mod) is a proper
thick subcategory containing per(S), and K0(T_r) is free of rank r+1.
Its quotient by per(S) has no nonzero presilting object. Over C with q=2,
all finite ranks at least two occur over this one four-dimensional local
selfinjective algebra.

The inclusion of T_r into Db(S-mod) has K0 kernel of rank r and has
neither left nor right adjoint. Standard truncations do not preserve T_r.
The object S direct_sum C_(t_1) direct_sum ... direct_sum C_(t_r)
classically generates T_r, but T_r has no strong generator, whereas
Db(S-mod) has Rouquier dimension at most two.
Thus T_r is not triangle equivalent to Db(B-mod) for any finite-dimensional
algebra B. For every nonprojective module N in T_r intersect S-mod,
Ext_S^1(N,N) is nonzero and End_S(S direct_sum N) has dominant dimension two.

Consequently Iyama--Yang Conjecture 6.2 in arXiv:1408.2678v5 is false.
The general refutation also follows from the prior Xi--Zhang example;
this is not counted as a new campaign resolution.

Evidence:
- [Complete characteristic-zero and selfinjective construction](../notes/2026-09-11-085419-large-grothendieck-ranks-over-a-fixed-selfinjective-algebra.md)
- [Independent full proof audits](../notes/2026-09-11-085419-grothendieck-rank-independent-audits.md)
- [Prior-literature implication and target exclusion](../notes/2026-09-11-085419-iyama-yang-rank-bound-already-follows-from-xi-zhang.md)

- [Literature comparison and embedding consequences](../notes/2026-09-11-092657-rank-subcategory-literature-and-pathologies.md)

- [Further-conjecture transfer obstructions](../notes/2026-09-11-093952-quantum-rank-example-transfer-obstructions.md)

- [Nonclassical target tests and the exact stable telescope source](../notes/2026-09-11-095041-quantum-orbit-endomorphisms-and-nonclassical-conjectures.md)

Dependencies: none; the construction is proved in full in the evidence.

## Former entry 153: Regular quantum endomorphism algebras satisfy ARC but can fail IGSO

Status: proved/agent

Statement: Let k be any field, q∈k×, and
S=k<x,y>/(x²,y²,xy+qyx). Over an algebraic closure, let C(λ,a)
have a-dimensional top and radical, with (x,y) acting from top to
radical as (J_a(λ),I_a) for λ finite and (I_a,J_a(0)) for λ=∞,
and killing the radical. Let R be any nonzero finite LEFT S-module
whose scalar extension is a direct sum of these modules. For
B=End_S(S⊕R), with ordinary composition, id(_B B)=id(B_B)=2.
Every finite RIGHT B-module N satisfying Ext_B¹(N,B)=Ext_B²(N,B)=0
and Ext_B^i(N,N)=0 for i=1,2,3 is projective. The same holds on the
left. Thus every such B satisfies ordinary ARC.

Over algebraically closed k, sum over the parameters occurring in R and
put d=Σ_λ max{a:C(λ,a) is a summand of R},
X_s=Ω_S^s(S/rad S) for s∈Z, and F=Hom_S(S⊕R,−).
For d≥2 and n≥1, dim Ext_B^n(FX_s,FX_s)=max(n(d−1)−d,0).
For d=1 these dimensions are all one. Every nonprojective indecomposable
GP module not isomorphic to an FX_s has nonzero first self-Ext.

If q has infinite multiplicative order and R=C(t,1), t∈k×, this B
is split basic and connected, of dimension ten with two simple modules.
Its one-dimensional RIGHT simple L=top Hom_S(S⊕C(t,1),C(t,1))
satisfies Ext_B^i(L,L)=0 for every i>0 and pd_B L=∞. Thus Enomoto's
Conjecture 4.8 (universal IGSO) is refuted. Already q=2,t=1 over Q or C
gives a counterexample.

For this module, Ext_B^i(L,B) is one-dimensional for i=2 and zero
for every other i>0. Its second syzygy X is nonprojective
Gorenstein-projective, with Ext_B^1(X,X) one-dimensional and
Ext_B^i(X,X)=0 for i≥2. In particular
Hom_D_sg(B)(L,L[1]) is one-dimensional, where
D_sg(B)=Db(mod-B)/Kb(proj-B).

Evidence:
- [All-module ARC theorem, relative GP description and exact string self-Ext](../notes/2026-09-13-072120-arc-for-regular-quantum-endomorphism-algebras.md)
- [Complete proof, consequences and exact source comparison](../notes/2026-09-11-110423-iwanaga-gorenstein-self-orthogonality-counterexample.md)
- [Independent complete audit of the counterexample](../notes/2026-09-11-110423-iwanaga-gorenstein-independent-audit.md)
- [Rational QPA certificate and source-audit manifest](../../../results/homological-implications/quantum-ig-self-orthogonality.md)

Dependencies: none; the evidence supplies the proofs and identifies the
classical relative Frobenius and matrix-pencil inputs.

## Former entry 157: Infinitely many complements refute Guo's complement conjecture

Status: proved/agent

Statement: Over C, let A=CQ/(ab) for the oriented triangle
1 --a→ 2 --b→ 3 --c→ 1, and let Π be its completed undeformed
4-Calabi–Yau completion. Then Π admits a good completed deformed
preprojective presentation in Guo's sense, H^0Π=A has dimension nine,
and Π is 2-rigid: HH_0^cont(Π)=C^3 and HH_1^cont(Π)=0.
Writing Pi=e_i A and Si=top Pi, set
Z=(S3⊕P2⊕P3)⊗_A^LΠ, with that ordering of summands, and let
π:per Π→C_Π=per Π/pvd Π. The object Y=π(Z1⊕Z2) is liftable almost
complete 2-cluster-tilting in Guo's convention and has an infinite
family of pairwise nonisomorphic indecomposable complements obtainable
by silting mutation with Z1⊕Z2 fixed. This refutes Guo's Conjecture 7.10,
which predicts exactly three. The Calabi–Yau reduction of C_Π by add Y
is C_R for a dg algebra R quasi-isomorphic to the graded algebra
C⟨p,q⟩/(pq+qp), |p|=|q|=−1, with zero differential;
dim H^−nR=n+1 for every n≥0.

Evidence:
- [Complete proof and exact source comparison](../notes/2026-09-11-135504-guo-infinite-complement-counterexample.md)
- [Independent complete proof audit](../notes/2026-09-11-135504-guo-complement-independent-audit.md)
- [Exact rational QPA certificate and reproduction record](../../../results/homological-implications/guo-infinite-complements.md)

Dependencies: none in this catalog.

## Former entry 159: Equivariant cluster-summand counts and cyclic-action obstructions

Status: proved/agent

Statement: Let k be algebraically closed, d≥2, and let a finite group
G of invertible order act strictly on a Hom-finite idempotent-complete
k-linear triangulated category C. Assume C^G has its compatible
triangulated structure with exact induction I and forgetting U. For
a G-invariant d-cluster-tilting object T with End_C(T)=k, let α be the
scalar cocycle defined by isomorphisms gT→T. Then I(T) is
d-cluster-tilting and its number of distinct indecomposable summands
is the number of simple k_(α^−1)G-modules. If the action factors through a cyclic group, α is
a coboundary. If a G-linearized cluster-tilting brick has a class
generating K0(C)=Z/N, N≥2, the gcd of the simple k_(α^−1)G-module
dimensions is coprime to N.

For the characteristic-two graded Hopf algebra E and module M of
claim 156, let G have odd order and act by grading-preserving
trace-preserving automorphisms. Put r=#Irr_k(G) and B=E#kG. Then
S(B)=pvd B/per B is the cluster category of a smooth connective
8-CY dg algebra with H0=k^r. The basic sums of the simple kG-modules
and of their tensors with M are 7-cluster-tilting, each with r
summands. Every 7-cluster-tilting object obtained by inducing a
cluster-tilting brick of S(E) has r summands. Every finite odd-order
strict dg automorphism image of the explicit cobar model in 156
fixing the linear class of its degree −7 generator is cyclic.

For G=C3 acting by x↦ζx, y↦ζ^−1y, with ζ a primitive cube root,
dim B=24 and K0(S(B))=Z/2⊕Z/2⊕Z/8. Its two displayed
three-summand objects have no isomorphic summands in common.

Evidence:
- [Proof, source scope and fixed-pool allocation](../notes/2026-09-11-174154-equivariant-cluster-summand-counts.md)
- [Independent audit and repaired K0 justification](../notes/2026-09-11-174154-equivariant-cluster-summand-independent-audit.md)

Dependencies: 156.

## Former entry 168: Graded Tachikawa counterexamples violate finite-global-dimension boundedness

Status: proved/agent

Statement: Let A be a basic finite-dimensional self-injective k-algebra,
over any field, graded in degrees 0,...,L with L>=1 and gl.dim A_0
finite. Write r=|A|. Suppose M is an indecomposable nonprojective graded
A-module, normalized to support [0,w], with Ext_A^i(M,M)=0 for all i>0.
Set W=w+rL and let B_W have blocks f_j B_W f_i=A_(j-i) for
0<=i<=j<=W, zero otherwise, with multiplication inherited from A.
Then B_W has finite global dimension, and, writing <d> for raising
internal degrees by d, the window module

    T=(direct_sum_(d=0,...,W-L) A<d>)
      direct_sum (direct_sum_(j=0,...,rL) M<j>)

is basic and self-orthogonal with |T|=|B_W|+1=r(W+1)+1.
If A_0 is semisimple, gl.dim B_W<=W and self-Ext vanishing for M
only in degrees 1,...,W suffices for this conclusion about T.
Consequently boundedness |U|<=|B| for self-orthogonal modules over
all finite-global-dimension algebras would imply ordinary Tachikawa II
for every A as above. This is a conditional implication, not a
resolution or a constructed counterexample to either conjecture.

Evidence:
- [Window Ext comparison, projective-injective count, and the exact boundedness gap](../notes/2026-09-13-064903-finite-window-transfer-to-pretilting-boundedness.md)

Dependencies: 164 for ordinary rigid gradability in the final conditional
implication; the graded construction is independent of that result.

## Former entry 171: Rigid square-zero-extension modules split above indecomposable quotients

Status: proved/agent

Statement: Let k be any field, R a finite-dimensional k-algebra,
I a finite R-bimodule, and B=R direct_sum I the split square-zero
extension. For a finite left B-module Z with Ext_B^1(Z,Z)=0, assume
X=Z/IZ is indecomposable as an R-module. Then 0->IZ->Z->X->0
splits as R-modules. Moreover Z admits a compatible integer grading
supported in degrees d,d+1, with X in degree d and IZ in degree d+1,
for the algebra grading B_0=R, B_1=I. If its natural surjection
I tensor_R X -> IZ is an isomorphism, then Z=B tensor_R X up to
B-isomorphism. No flatness or self-injectivity hypothesis is needed.

Equivalently for extension families: fix indecomposable X, a finite
R-module W and an R-linear surjection mu:I tensor_R X->W. Give
an R-extension 0->W --j->Z --p->X->0 its B action by
i z=j(mu(i tensor p(z))). Every nonzero R-extension class gives a
nonrigid B-module. A zero class need not give a rigid module.

Evidence:
- [All-field graded splitting and the fixed-quotient induced-module obstruction](../notes/2026-09-13-085434-square-zero-yoneda-boundary-and-rigid-extension-splitting.md), sections 4-5.

Dependencies: 164 for all-field rigid gradability.

## Former entry 177: Four-corner transfer and universal ARC--MSOC equivalence

Status: proved/agent; no independent audit

Statement: Let A be an Artin R-algebra, for a fixed commutative artinian
base R, and T a finite Wakamatsu tilting right A-module. Put
Gamma=End_A(T). Let Lambda have diagonal blocks Gamma,A,A,Gamma and
successive cyclic off-diagonal bimodules T,DA,DT,D Gamma, with all
products of two off-diagonal elements zero. Here D is the standard
R-duality. For the idempotent e_1 at the first A-block, the functor
F(X)=Hom_A(Lambda e_1,X) is fully faithful, and F(X) is projective
iff X belongs to add(T). For every X, every Y with Ext_A^{>0}(T,Y)=0,
and i>=0, Ext_Lambda^i(F(X),F(Y))=Ext_A^i(X,Y). For every X and i>0,
Ext_Lambda^i(F(X),Lambda)=Ext_A^i(X,T) as R-modules.

Consequently ARC_R(Lambda) implies that T is maximal self-orthogonal,
and ARC_all,R<=>MSOC_all,R. Every MSOC counterexample gives a finite
ordinary ARC counterexample over Lambda without additional hypotheses.
Over a field k, dim_k Lambda=3 dim_k A+3 dim_k Gamma+2 dim_k T.
Together with claim 27, MSOC joins the universal TC2--ARC--GNC--AGC--NC
equivalence class over each fixed artinian base. No fixed-algebra
ARC_R(A)=>MSOC_R(A) or resolution of these conjectures is asserted.

The same Lambda has the exact self-injective dimensions
id(Lambda_Lambda)=max{id(T_A),pd(_Gamma T)} and
id(_Lambda Lambda)=max{id(_Gamma T),pd(T_A)}, including infinity.

Universally over the same R, ARC is also equivalent to antisymmetry of
the relation T>=U iff Ext_A^{>0}(T,U)=0 on basic Wakamatsu tilting
modules, and to the absence of proper inclusions add(T) inside add(U)
between Wakamatsu tilting modules. These are formal consequences;
transitivity of the Ext relation is not asserted.

Evidence:
- [Construction, all-degree corner adjunctions, projectivity detection and source boundary](../notes/2026-09-17-112426-four-corner-transfer-arc-msoc-equivalence.md)
- [Exact self-injective dimensions and the remaining GSC--WTC condition](../notes/2026-09-17-120405-four-corner-injective-dimensions-and-the-wakamatsu-gap.md)
- [Formal Ext-antisymmetry equivalence and the implication-map pivot](../notes/2026-09-17-124520-wakamatsu-ext-antisymmetry-and-the-map-pivot.md)

Dependencies: 27 only for the Nakayama--Tachikawa identification;
the transfer and ARC--MSOC equivalence use the classical Wakamatsu
bimodule characterization identified in the note.

## Former entry 178: Finite Wakamatsu cycles transfer to Gorenstein symmetry

Status: proved/agent; no independent audit

Statement: Fix a commutative artinian base R. Let A_i be Artin R-algebras
and _A_(i+1) T_i _A_i finite faithfully balanced Wakamatsu tilting
bimodules, indexed cyclically modulo n>=1. Set E=product_i A_i,
let e_i C e_(i+1)=DT_i be the only nonzero components of an E-bimodule,
where D is standard R-duality, and put B=E direct_sum C with C^2=0. Then
id(B_B)=max_i pd(_A_(i+1) T_i) and
id(_B B)=max_i pd(T_i _A_i), including infinity. If all right projective
dimensions are finite and some T_i is not tilting, B is an ordinary
Gorenstein-symmetry counterexample over the same R.

Consequently universal GSC is equivalent to WTC restricted to
End_A(T) R-linearly Morita equivalent to A, and also to the restriction
where End_A(T) is R-algebra isomorphic to A. All WTC restrictions retain
finite pd(T_A). In the isomorphic case the smaller host is A direct_sum DT
with square-zero ideal, after transporting the left action on T along
the chosen isomorphism. No finite injective dimension of T is required.
No implication to unrestricted WTC is asserted.

Evidence:
- [Ordinary coinduction proof, finite-cycle and Morita transfers, and the injective-lift obstruction](../notes/2026-09-17-121856-wakamatsu-cycles-and-gorenstein-symmetry.md)

Dependencies: none in this catalog; the note identifies the classical
Wakamatsu inputs and the Minamoto--Yamaura trivial-extension antecedent.
