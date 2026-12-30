# Exact census: recollement superadditivity of the magnitude surplus

Date: 2026-09-04T12:05:00+09:00
Agent: Claude (Fable 5.1)
Script: `experiments/magnitude-module-categories/recollement_superadditivity_census.py`
Cross-check: `experiments/magnitude-module-categories/verify_idempotent_subalgebra_presentation.py`

## Question and scope

For a representation-finite algebra `A` of rank `n` write
`sigma(A) = chi(mod A) - n = 2(N - n) - a`, with `N` indecomposables and `a`
AR arrows counted with multiplicity.  For an idempotent `e` the recollement
`mod A/AeA -> mod A -> mod eAe` suggests comparing magnitudes.  Two
statements were tested exactly:

```text
(RS)  sigma(A) >= sigma(eAe) + sigma(A/AeA)          (equivalently chi(mod A) >= chi(mod eAe) + chi(mod A/AeA)),
(LM)  Delta_x(A) >= Delta_x(fAf)   for x in f,  Delta_x(B) := sigma(B) - sigma(B/BxB).
```

`(LM)` implies `(RS)` by telescoping along a primitive decomposition of `e`
(see the note of 2026-09-04 on recollement superadditivity).  For primitive
`e`, `(RS)` is the proved deletion theorem because `eAe` is local.

Scope: every monomial quotient of every orientation of the Dynkin trees
`D5`, `D6`, `E6` (the census families of
`dynkin-monomial-deletion-defect.md`; 822 algebras, all representation-finite
and certified complete by uncapped QPA knitting), every nonempty proper
vertex subset `e` for `(RS)`, and every subset `f` with `|f| >= 2` and every
`x in f` for `(LM)`.  Ground field `GF(2)`; all algebras are tree monomial
algebras, so their AR quivers are field independent.

`eAe` is built as a monomial algebra (arrows = nonzero paths between
`e`-vertices with no interior `e`-vertex; relations = minimal zero
concatenations), which is exact for tree quivers; the presentation was
cross-checked against QPA's `EndOfBasicModuleAsQuiverAlgebra` on 400 sampled
`(A, e)` pairs with `|e| in {2, 3}` (surpluses agree in every case).

## Result

No violation of `(RS)` or `(LM)` occurs.

| Tree | Algebras | `(RS)` tests | defect `sigma(A)-sigma(eAe)-sigma(A/AeA)` distribution | `(LM)` tests | `Delta_x(A)-Delta_x(fAf)` distribution |
|---|---:|---:|---|---:|---|
| `D5` | 96 | 2,880 | `0:1896, 1:548, 2:436` | 7,200 | `0:5156, 1:1248, 2:796` |
| `D6` | 354 | 21,948 | `0:14116, 1:4124, 2:1980, 3:1728` | 65,844 | `0:47966, 1:9982, 2:4628, 3:3268` |
| `E6` | 372 | 23,064 | `0:13920, 1:2784, 2:4176, 3:376, 4:128, 5:1680` | 69,192 | `0:47300, 1:7860, 2:8152, 3:2440, 4:304, 5:3136` |
| Total | 822 | 47,892 | all `>= 0` | 142,236 | all `>= 0` |

Per-size distributions of the `(RS)` defect are printed by the script; the
defect is symmetric in `|e| <-> n - |e|` in the `D5` and `D6` tables up to
the asymmetry between `eAe` and `A/AeA` (e.g. `D5`, size 1: `0:328, 1:88,
2:64`; size 4: `0:328, 1:100, 2:52`).

The maximal defect observed equals `sigma` of the ambient Dynkin path
algebra in each family (`2` for `D5`, `3` for `D6`, `5` for `E6`), attained
when both `eAe` and `A/AeA` are special biserial while `A` is hereditary of
the full type.

## Non-tree stratum: trivial extensions

Script: `experiments/magnitude-module-categories/recollement_nontree_census.py`
(`--poset-size 0 --trivial-extensions A3 A4 D4 D5 E6`), with `eAe` built as
`End_A(bigoplus_{i in e} P_i)` by QPA and `A/AeA` by QPA's
`QuiverAlgebraOfAmodAeA`.  The trivial extensions `T(kQ)` are self-injective
and not directed; their surpluses agree with BHK Theorem 5.8
(`sigma = 0, 0, 2, 4, 10` for `A_3, A_4, D_4, D_5, E_6`).

| Algebra | `N` | `(RS)` tests | `(LM)` tests |
|---|---:|---:|---:|
| `T(kA_3)` | 12 | 6 | 9 |
| `T(kA_4)` | 20 | 14 | 28 |
| `T(kD_4)` | 24 | 14 | 28 |
| `T(kD_5)` | 40 | 30 | 75 |
| `T(kE_6)` | 72 | 62 | 186 |

No violation; defect distribution `0:20, 2:17, 3:2, 4:25, 6:5, 8:10, 9:2, 10:45`
over the 126 `(RS)` tests, and `Delta_x(A) - Delta_x(fAf)` distribution
`0:52, 1:4, 2:32, 3:24, 4:40, 5:10, 6:23, 8:100, 10:41` over the 326 `(LM)`
tests.  Wall time 11 s.

## Non-tree stratum: incidence algebras of posets with at most six points

Same script (`--poset-size 6 --cap 60`, ground field `GF(2)`), one
unlabeled poset per isomorphism class from `lib/incidence_posets.py`.  Here
`eAe` is the incidence algebra of the induced subposet, so every idempotent
subalgebra has commutativity relations whenever the subposet does.  Posets
containing an induced crown (`2+2` with all four relations) or a
four-element antichain with a common bound are excluded by a prefilter
(their incidence algebras contain hereditary `A~_3` or `D~_4` idempotent
subalgebras, hence are representation-infinite); posets whose knitting hit
the cap (`100` for sizes at most 5, `60` for size 6) were skipped as
uncertified.  Scope is therefore "every poset with at most six points whose
incidence algebra was certified representation-finite by exhausted
knitting", listed below.

| Size | Posets | Prefiltered | Uncertified (cap hit) | Certified finite | `(RS)` tests | `(LM)` tests |
|---|---:|---:|---:|---:|---:|---:|
| 1 | 1 | 0 | 0 | 1 | 0 | 0 |
| 2 | 2 | 0 | 0 | 2 | 4 | 4 |
| 3 | 5 | 0 | 0 | 5 | 30 | 45 |
| 4 | 16 | 0 | 1 | 15 | 210 | 420 |
| 5 | 63 | 13 | 2 | 48 | 1,440 | 3,600 |
| 6 | 318 | 126 | 21 | 171 | 10,602 | 31,806 |
| Total | 405 | 139 | 24 | 242 | 12,286 | 35,875 |

No violation of `(RS)` or `(LM)`.  Size-6 defect distributions:
`(RS)` `0:3550, 1:1242, 2:2146, 3:1816, 4:700, 5:1148`;
`(LM)` `0:13021, 1:5072, 2:5385, 3:5110, 4:1114, 5:2104`.  Wall time
about 9 s for sizes at most 5 and 130 s for size 6 (two sequential
chunks; three parallel chunks with cap `100` exhausted memory and were
killed, which is why the cap was lowered).

## Reproduction

```bash
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/magnitude-module-categories/verify_idempotent_subalgebra_presentation.py
uv run python experiments/magnitude-module-categories/recollement_superadditivity_census.py D5
uv run python experiments/magnitude-module-categories/recollement_superadditivity_census.py D6
uv run python experiments/magnitude-module-categories/recollement_superadditivity_census.py E6
uv run python experiments/magnitude-module-categories/recollement_nontree_census.py --poset-size 0 --trivial-extensions A3 A4 D4 D5 E6
uv run python experiments/magnitude-module-categories/recollement_nontree_census.py --poset-size 5 --cap 100 --trivial-extensions
uv run python experiments/magnitude-module-categories/recollement_nontree_census.py --min-size 6 --poset-size 6 --cap 60 --chunk 0/2 --trivial-extensions
uv run python experiments/magnitude-module-categories/recollement_nontree_census.py --min-size 6 --poset-size 6 --cap 60 --chunk 1/2 --trivial-extensions
```

Wall time about 3 s, 27 s, 27 s respectively.

## Status

`verified-computationally` in the stated scope.  `(RS)` and `(LM)` for
non-primitive `e` remain `open` conjectures; the primitive case of `(RS)`
is `proved/agent` (Claim 21's deletion theorem).  The tree stratum contains
no commutativity relation or oriented cycle; the trivial-extension and
poset strata above supply both.
