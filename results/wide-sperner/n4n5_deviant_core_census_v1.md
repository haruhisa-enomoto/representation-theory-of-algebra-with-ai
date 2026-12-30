# n=4,5 deviant-core census (v1)

- Date: 2026-07-11  Agent: claude  Thread: wide-sperner
- Script: `experiments/wide-sperner/n4n5_deviant_core_census.py`
- Command: `cd <local-path> && uv run python experiments/wide-sperner/n4n5_deviant_core_census.py`
- Corpus: `data/wide-sperner/sb_zoo_sweep_v1.json` (status=checked, v in {4,5}); applet http://127.0.0.1:8080/api (client wsp-n4census)
- Scope: v=4 654/654 cases; v=5 183/183 cases (full); elapsed 15.0 s

## Conventions

- **corpus**: sb_zoo_sweep_v1.json cases with status=checked, v in {4,5}; algebra bodies rebuilt as in hermit_pattern_study.py (vertices '1'..'v', arrow labels abcdefghij in corpus order, monoRelations = case mono_relations, no biRelations)
- **fetch**: /indec/brick, /module/sbrick (all semibricks, all sizes), /indec/simple, /subcat/wide, /pair/2_smc
- **supp**: supp(B) = vertices with nonzero dim (walk-word dim vector); supp(S) = union of member supports
- **wide_match**: W(S) = minimum-cardinality wide containing all members of S (sanity gate: matching is a bijection); rk(S) = |S|
- **core**: simple member S_i of S is FREE iff i not in supp(B) for every other member B; CORE = semibrick with no free simples; the empty semibrick is excluded from the census
- **deviation**: delta(S) = rk(S) - |supp(S)|/2; DEVIANT iff delta < 0; doubly deviant iff delta <= -1
- **t1_stuck**: core S is T1-STUCK iff no simple S_i (S_i not in S) is compatible, i.e. {S_i, B} is a 2-element semibrick for every member B (equivalently S u {S_i} is a semibrick; both tests run and cross-checked)
- **phi**: phi(frozenset(first)) = frozenset(second) over /pair/2_smc entries; phi^{-1}(S) = all firsts with second = S
- **law3**: for every T1-stuck deviant core S, phi(S) or phi^{-1}(S) contains no simple member
- **p2**: per support class F, multiset {rk(C) : C core, supp(C)=F} is symmetric about |F|/2
- **partners**: simple partner of non-simple brick B = simple S_v with {B, S_v} a semibrick; formula under test: #partners = n - |top-supp(B) u soc-supp(B)|, top = walk peaks (no adjacent walk-arrow in), soc = walk valleys (none out)

## 1. Core census: (rk, |supp|) distribution (cores only; deviant cells marked *)

### n=4  (654 cases, 43383 semibricks, 17521 cores)

| rk \ supp | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| 1 | 0 | 3316 | 2725* | 1324* |
| 2 | 0 | 0 | 2725 | 6107 |
| 3 | 0 | 0 | 0 | 1324 |
| 4 | 0 | 0 | 0 | 0 |

Deviant cores by delta: {'-1': 1324, '-1/2': 2725}  (total 4049; doubly deviant 1324)

### n=5  (183 cases, 40840 semibricks, 15462 cores)

| rk \ supp | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| 1 | 0 | 1164 | 1031* | 732* | 315* |
| 2 | 0 | 0 | 1031 | 3724 | 3209* |
| 3 | 0 | 0 | 0 | 732 | 3209 |
| 4 | 0 | 0 | 0 | 0 | 315 |
| 5 | 0 | 0 | 0 | 0 | 0 |

Deviant cores by delta: {'-3/2': 315, '-1': 732, '-1/2': 4240}  (total 5287; doubly deviant 1047)

**DOUBLY DEVIANT cores (delta <= -1): 2371** — first 20 shown; all in the JSON.

- case 1060 (v=4, v4|0>0,0>1,1>2,3>1|allow=0.1,1.2): S=['!c*!b*!a*b*!d'] rk=1 supp=[1, 2, 3, 4] delta=-1
- case 1068 (v=4, v4|0>0,0>1,1>2,3>2|allow=0.1,1.2): S=['b*c*!d'] rk=1 supp=[1, 2, 3, 4] delta=-1
- case 1068 (v=4, v4|0>0,0>1,1>2,3>2|allow=0.1,1.2): S=['a*b*c*!d'] rk=1 supp=[1, 2, 3, 4] delta=-1
- case 1068 (v=4, v4|0>0,0>1,1>2,3>2|allow=0.1,1.2): S=['!b*a*b*c*!d'] rk=1 supp=[1, 2, 3, 4] delta=-1
- case 1068 (v=4, v4|0>0,0>1,1>2,3>2|allow=0.1,1.2): S=['!c*!b*!a*b*c*!d'] rk=1 supp=[1, 2, 3, 4] delta=-1
- case 1074 (v=4, v4|0>0,0>1,2>0,2>3|allow=0.1,2.0): S=['!b*!a*!c*d'] rk=1 supp=[1, 2, 3, 4] delta=-1
- case 1081 (v=4, v4|0>0,0>1,2>0,3>1|allow=0.1,2.0): S=['c*a*b*!d'] rk=1 supp=[1, 2, 3, 4] delta=-1
- case 1106 (v=4, v4|0>0,0>1,2>1,3>2|allow=3.2): S=['b*!c*!d'] rk=1 supp=[1, 2, 3, 4] delta=-1
- case 1112 (v=4, v4|0>0,1>0,1>2,2>3|allow=2.3): S=['!b*c*d'] rk=1 supp=[1, 2, 3, 4] delta=-1
- case 1118 (v=4, v4|0>0,1>0,1>2,3>1|allow=1.0,3.1): S=['!c*b*!a*!b*!d'] rk=1 supp=[1, 2, 3, 4] delta=-1
- case 1130 (v=4, v4|0>0,1>0,2>1,2>3|allow=2.1): S=['!b*!c*d'] rk=1 supp=[1, 2, 3, 4] delta=-1
- case 1175 (v=4, v4|0>1,0>2,1>0,1>3|allow=0.2,2.1): S=['!b*!c*d'] rk=1 supp=[1, 2, 3, 4] delta=-1
- case 1205 (v=4, v4|0>1,0>2,1>0,3>1|allow=0.2): S=['!b*a*!d'] rk=1 supp=[1, 2, 3, 4] delta=-1
- case 1208 (v=4, v4|0>1,0>2,1>0,3>1|allow=2.0): S=['!b*a*!d'] rk=1 supp=[1, 2, 3, 4] delta=-1
- case 1214 (v=4, v4|0>1,0>2,1>0,3>2|allow=0.2): S=['!a*b*!d'] rk=1 supp=[1, 2, 3, 4] delta=-1
- case 1216 (v=4, v4|0>1,0>2,1>0,3>2|allow=0.2,2.1): S=['c*b*!d'] rk=1 supp=[1, 2, 3, 4] delta=-1
- case 1216 (v=4, v4|0>1,0>2,1>0,3>2|allow=0.2,2.1): S=['!a*b*!d'] rk=1 supp=[1, 2, 3, 4] delta=-1
- case 1216 (v=4, v4|0>1,0>2,1>0,3>2|allow=0.2,2.1): S=['a*c*b*!d'] rk=1 supp=[1, 2, 3, 4] delta=-1
- case 1216 (v=4, v4|0>1,0>2,1>0,3>2|allow=0.2,2.1): S=['!b*!c*!a*b*!d'] rk=1 supp=[1, 2, 3, 4] delta=-1
- case 1218 (v=4, v4|0>1,0>2,1>0,3>2|allow=2.1): S=['c*b*!d'] rk=1 supp=[1, 2, 3, 4] delta=-1

## 2. T1-stuck deviant cores

| n | stuck deviant cores | cases with >=1 | by rank | profiles (rk,|supp|,delta) | stuck NON-deviant cores |
|---|---|---|---|---|---|
| 4 | 549 | 300 | {'1': 549} | {'(rk=1,|supp|=4,delta=-1)': 549} | 6500 |
| 5 | 1778 | 166 | {'1': 64, '2': 1714} | {'(rk=1,|supp|=5,delta=-3/2)': 64, '(rk=2,|supp|=5,delta=-1/2)': 1714} | 3133 |

## 3. Law 3: phi(S) or phi^{-1}(S) has no simple member (T1-stuck deviant cores)

| n | satisfied | violated | phi len ok (=n-rk) | phi has simple | phi no simple | phi is core | phi stats |
|---|---|---|---|---|---|---|---|
| 4 | 214 | 335 | 549 | 429 | 120 | 191 | {'phi_len_ok': 549, 'phi_has_simple': 429, 'phi_not_core': 358, 'n_inv_1': 549, 'phi_is_core': 191, 'phi_no_simple': 120} |
| 5 | 949 | 829 | 1778 | 1208 | 570 | 922 | {'phi_len_ok': 1778, 'phi_has_simple': 1208, 'phi_not_core': 856, 'n_inv_1': 1778, 'phi_no_simple': 570, 'phi_is_core': 922} |

Per-rank law verdicts and (phi, phi^-1) simple-membership crosstab (neither clean = violated):

- n=4: by rank {'rk1_sat': 214, 'rk1_viol': 335}; crosstab {'phi_clean&inv_clean': 43, 'phi_clean&inv_simple': 77, 'phi_simple&inv_clean': 94, 'phi_simple&inv_simple': 335}; phi(S) delta histogram {'1': 549}
- n=5: by rank {'rk1_sat': 57, 'rk1_viol': 7, 'rk2_sat': 892, 'rk2_viol': 822}; crosstab {'phi_clean&inv_clean': 170, 'phi_clean&inv_simple': 400, 'phi_simple&inv_clean': 379, 'phi_simple&inv_simple': 829}; phi(S) delta histogram {'1': 547, '1/2': 1021, '3/2': 210}

**LAW-3 VIOLATIONS: 1164** — full detail in the JSON (`flagged.law3_violations`).

- case 1060 (v=4, v4|0>0,0>1,1>2,3>1|allow=0.1,1.2): S=['!c*!b*!a*b*!d'] phi=['!d', '3', 'b'] phi_simples=['3'] inv_simples=[['4']]
- case 1068 (v=4, v4|0>0,0>1,1>2,3>2|allow=0.1,1.2): S=['!b*a*b*c*!d'] phi=['2', 'a*b*c', 'b*c*!d'] phi_simples=['2'] inv_simples=[['4']]
- case 1118 (v=4, v4|0>0,1>0,1>2,3>1|allow=1.0,3.1): S=['!c*b*!a*!b*!d'] phi=['!a*!b*!d', '!b', '3'] phi_simples=['3'] inv_simples=[['4']]
- case 1205 (v=4, v4|0>1,0>2,1>0,3>1|allow=0.2): S=['!b*a*!d'] phi=['!d', '3', 'a'] phi_simples=['3'] inv_simples=[['4']]
- case 1208 (v=4, v4|0>1,0>2,1>0,3>1|allow=2.0): S=['!b*a*!d'] phi=['!d', '3', 'a'] phi_simples=['3'] inv_simples=[['4']]
- case 1214 (v=4, v4|0>1,0>2,1>0,3>2|allow=0.2): S=['!a*b*!d'] phi=['!d', '2', 'b'] phi_simples=['2'] inv_simples=[['4']]
- case 1216 (v=4, v4|0>1,0>2,1>0,3>2|allow=0.2,2.1): S=['!a*b*!d'] phi=['!d', '2', 'a*c*b'] phi_simples=['2'] inv_simples=[['4']]
- case 1218 (v=4, v4|0>1,0>2,1>0,3>2|allow=2.1): S=['!a*b*!d'] phi=['!d', '2', 'b'] phi_simples=['2'] inv_simples=[['4']]
- case 1221 (v=4, v4|0>1,0>2,1>2,1>3|allow=0.3): S=['b*!c*d'] phi=['4', 'b', 'c'] phi_simples=['4'] inv_simples=[['1']]
- case 1258 (v=4, v4|0>1,0>2,1>3,3>2|allow=): S=['!a*b*!d'] phi=['!d', '2', 'b'] phi_simples=['2'] inv_simples=[['4']]

## 4. P2 mirror check (rank multiset per support class symmetric about |F|/2)

| n | support classes checked | violations |
|---|---|---|
| 4 | 4395 | 0 |
| 5 | 2397 | 0 |

## 5. Simple partners of non-simple bricks

| n | #partners histogram | max | formula matches (= n - |top u soc|) | mismatches |
|---|---|---|---|---|
| 4 | {'0': 549, '1': 2417, '2': 4399} | 2 | 7365 | 0 |
| 5 | {'0': 64, '1': 391, '2': 1085, '3': 1702} | 3 | 3242 | 0 |

## 6. Sanity gates and anomalies

- n=4: anomaly counters {}; skipped cases 0
- n=5: anomaly counters {}; skipped cases 0
- wide-matching bijection failures: none
- semibrick-count vs corpus n_wides mismatches: none
- skipped cases: none

## 7. Independent cross-checks (companion script)

`experiments/wide-sperner/n4n5_law3_refutation_check.py` re-verifies (a) the first law-3 violation witness (case 1060) end-to-end through the applet HOM CALCULATOR instead of the semibrick list — brick, sincere, T1-stuck, and both phi(S) and phi^-1(S) containing a simple — and (b) the n=3 control: the identical pipeline on the 231 checked v=3 cases reproduces the verified n=3 law exactly (370 T1-stuck deviant cores, all rank 1, 0 law-3 violations).

Data: `data/wide-sperner/n4n5_deviant_core_census_v1.json`
