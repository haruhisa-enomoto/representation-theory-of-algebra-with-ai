# Polarized routing is not a consequence of joint two-colour Hall

Date: 2026-08-31T15:13:08+09:00

Agent: Codex (GPT-5.6)

## Scope and status

Claim 82 remains a valid cover-free sufficient reduction and passes the exact
748-state corpus.  This note shows, however, that it is not a formal
consequence of the two-polarity base matchings and Claim 80's joint strict
leaf routing.  The counterexample is an explicit finite bipartite system and
is `proved/agent`.  It is not asserted to be realizable by a module category.

The consequence is strategic: the joint two-colour Hall inequality again
becomes the preferred target because Claim 77 controls the two escape defects
together, whereas polarized routing requires an additional
representation-specific exclusion of crossed tight closures.

## 1. Abstract counterexample

Take demands `X,A,B`.  In the monic network use resources `m0,m1,m2,m3` and
neighborhoods

```text
X : {m0,m1},       A : {m0},       B : {m2,m3}.
```

In the epic network use resources `e0,e1,e2,e3` and

```text
X : {e0,e1},       A : {e2,e3},    B : {e0}.
```

Each network matches one copy of all three demands.  Neither network can
match a further copy of `X`: `{X,A}` is tight on the monic side and `{X,B}`
is tight on the epic side.

Nevertheless the joint Claim 80 demand system, with two copies of every
demand and two additional copies of `X`, has a perfect matching into all
eight resources:

```text
four copies of X -> m0,m1,e0,e1,
two copies of A  -> e2,e3,
two copies of B  -> m2,m3.
```

Thus

```text
base Hall in both polarities + joint (SLR)
does not imply polarized (PLR).                              (1)
```

The two failed polarized closures in this example are nontrivial rooted
trees of Claim 83's exceptional form.  Excluding that crossed configuration
would require genuine representation theory.

## 2. Occurrence-level evidence from the exact closures

The refined verifier records the actual arrow occurrences witnessing each
edge of the eleven one-sided tight closures, their positions along the
selected path, and Claim 78's defect excess `g`.

Every non-singleton exact closure contains a selected switch along which `g`
strictly drops.  Around the abstract incidence cycle, that drop is balanced
by a positive reset at a demand jump.  Depending on the example, the reset
occurs either between two occurrences of one finite arrow orbit or between
two ports of one three-mesh.  Hence the bare statement “a tight incidence
cycle contradicts `g`-descent” is false even in the verified corpus.

For the same tight demand set, the opposite polarity has slack three in all
seven non-singleton closures and slack two in the two singleton closures.
This is exactly the direction predicted by Claim 80's joint strict cut:

```text
|N_m(T)|+|N_e(T)| >= 2|T|+2       when T contains a three-mesh.  (JH)
```

The two escape defects appear jointly in `(JH)`; splitting them between two
different tight sets is the extra problem introduced by `(PLR)`.

Evidence commands:

```text
uv run python experiments/magnitude-module-categories/verify_factor_order_escape_leaf_routing.py \
  --algebra-filter incidence_5_6,incidence_5_14,incidence_5_18 \
  --polarity-probe --polarity-closure-probe --all-defects \
  > .research-scratch/magnitude-module-categories/polarity-closure-incidence5-witnesses.out

uv run python experiments/magnitude-module-categories/verify_factor_order_escape_leaf_routing.py \
  --algebra-filter incidence_6_42,incidence_6_55,incidence_6_60,incidence_6_74,incidence_6_75,incidence_6_87 \
  --polarity-probe --polarity-closure-probe --all-defects \
  > .research-scratch/magnitude-module-categories/polarity-closure-incidence6-witnesses.out
```

## 3. Campaign consequence

Retain Claims 82--83 as a sharper optional route and as diagnostics for the
shape of tight closures.  Do not use `(1)` as an inference.  The preferred
universal target returns to `(JH)`, equivalently Claim 80's two-copy strict
leaf routing.  Its advantages are structural:

- it keeps both complementary Claim 75 escapes in the same cut;
- the two units of strict mesh reserve agree with Claim 77's two escape
  defects; and
- the two boundary ends of each complete finite orbit are counted together,
  making cancellation of hook resets plausible without selecting a globally
  successful polarity.

The missing theorem remains the joint cut inequality `(JH)`.  The next proof
step should express its cut slack as boundary flux in the two defect-ranked
forests and show that finite-orbit resets cancel in the sum.

## Canonical implications

- Restore Claim 80's joint strict leaf routing as the preferred terminal
  target.
- Keep polarized routing as an optional stronger distribution theorem, not a
  prerequisite.
- Use occurrence-level reset cancellation jointly across the two forests;
  one-colour cycle descent alone is insufficient.
