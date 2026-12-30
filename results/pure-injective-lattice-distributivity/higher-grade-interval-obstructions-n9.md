# Computation: higher-grade interval obstructions through nine vertices

Date: 2026-08-06T10:40:23+09:00
Agent: Codex (GPT-5)
Status: verified-computationally

## Result

Over `GF(2)`, every bounded poset `P` with at most nine elements satisfies
the following implication for its incidence algebra `A=KP`:

```text
if all simple right A-modules are perfect and A is not Auslander regular,
then some interval J[a,x] inside I(x) has grade J[a,x] > pd S(x).
```

The exact stratum contains 2,452 bounded posets. Of these, 1,426 have all
simples perfect; 1,361 of those are not Auslander regular. The computation
checked 12,406 indecomposable injectives and 47,098 principal interval
submodules over the simple-perfect algebras. Every one of the 1,361
non-Auslander-regular algebras has a higher-grade interval obstruction.

The witnesses have a sharp degree stratification. In 1,360 algebras the
least possible socle-simple projective dimension of a witness is one, and a
grade-two interval supplies the obstruction. Exactly one algebra requires
the next degree: the nine-element poset at index 826 has
`pd S(1)=2` and `grade J[0,1]=3`. In every one of the 1,361 algebras, the
maximum observed difference `grade J[a,x]-pd S(x)` is exactly one.

The exceptional index-826 poset has Hasse covers

```text
(0,1), (0,2), (0,3), (1,4), (1,5), (2,4), (2,6), (3,5),
(3,6), (4,7), (5,7), (6,8), (7,8).
```

Consequently, over `GF(2)`, a poset with at most nine elements whose incidence
algebra has a pure minimal injective coresolution has an Auslander regular
incidence algebra. Unbounded components are excluded by the degree-zero
purity theorem (thread claim 4).

## First failure of the stronger local assertion

The stronger assertion checked through eight vertices—every individual
injective contains an interval of grade equal to its projective dimension—has
exactly two failures at the nine-vertex boundary:

- poset index 1290 at size nine, `x=7`, with `pd I(7)=2`, while every
  `J[a,7]` has grade one;
- poset index 1326 at size nine, `x=6`, with `pd I(6)=2`, while every
  `J[a,6]` has grade one.

Neither algebra is a counterexample to the purity conjecture. In index 1290,
the injectives at `x=5,6` have grade-two interval obstructions in their
degree-one coresolution summands. In index 1326, `J[0,5]` is such an
obstruction. Thus the obstruction relays to a different injective when the
local terminal-grade interval is absent.

In the enumeration's vertex labels, their Hasse covers are respectively

```text
1290: (0,1), (0,2), (1,3), (1,5), (1,6), (2,4), (2,5), (2,6),
      (3,7), (4,7), (5,8), (6,8), (7,8)
1326: (0,1), (0,2), (1,3), (1,5), (2,4), (2,5), (3,6), (4,6),
      (5,8), (6,7), (7,8)
```

Each exceptional injective has exactly ten nonzero submodules. QPA computed
grade one for all ten, so neither contains any grade-two submodule, principal
or otherwise. The machine record includes the cover relations and these full
submodule-audit counts.

## Method and conventions

- Engine: `qpa-rust` Python binding version `0.1.0`, after the repository QPA
  preflight passed.
- Field: `GF(2)`; finitely generated right modules.
- Presentation: Hasse quiver with all parallel-path commutativity relations.
- For every simple-perfect algebra, QPA computed `pd I(x)` and the grade of
  every principal interval `J[a,x]`. Auslander regularity was decided by the
  Klász--Marczinzik--Thomas criterion
  `grade S(x)=pd I(x)` (arXiv:2501.09447v1, TeX lines 398--416).

## Reproduction

```bash
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/pure-injective-lattice-distributivity/poset-purity-census.py \
  terminal-intervals --nmax 9 \
  --out data/pure-injective-lattice-distributivity/terminal-grade-intervals-n9.json
```

Machine-readable data:
`data/pure-injective-lattice-distributivity/terminal-grade-intervals-n9.json`
(ignored by Git; 2,452 rows, schema version 3).

## Scope boundary

This is an exact finite `GF(2)` implication. It neither proves the global
poset conjecture nor establishes field independence. The two local failures
show that a universal proof cannot require a terminal-grade principal
interval inside every indecomposable injective.
