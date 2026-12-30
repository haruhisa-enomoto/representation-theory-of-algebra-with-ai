# Computation: one round of universal extensions in the four-term window over the sixteen rank-two finite-global-dimension orbits

Date: 2026-09-02T09:01:57+09:00
Agent: claude
Status: verified-computationally

## Question and scope

Grow the rigid pool of `boundedness-counterexample:48` by the cocones that
silting mutation produces, and test the enlarged pool for an oversized
presilting object.  Hosts: the sixteen finite-global-dimension orbit
representatives of `boundedness-counterexample:37` over `GF(2)`, in the
window `[0,3]` (tensor algebra `B=A (x) R_3`, `dim B=84`).

Exact scope, per orbit, under a 1,500-second internal budget (30-minute
external cap):

- seeds: every rigid indecomposable minimal complex with at most three
  indecomposable projective summands (the six types of claim 48), placed at
  every offset in `[0,3]`: 20 objects;
- one extension round over the ordered pairs `(X,Y)` of placed seeds with
  `0<dim Ext_B^1(X,Y)<=4`, processed in increasing Ext dimension: for each
  pair the universal extension `0->Y^e->E->X->0` was formed with the engine,
  `E` decomposed, contractible disks discarded, and every summand not
  isomorphic to a known type tested for rigidity (`Ext_B^{1,2,3}`); every
  rigid one became a new type placed at every offset.  In every orbit all
  pairs with Ext dimension at most three were processed (77 to 81 pairs) and
  between one and five of the 28 to 30 pairs of Ext dimension four; 1,307
  pairs in total;
- the exact positive-Ext compatibility graph on the whole enlarged pool
  (30 or 32 objects per orbit), completed in every orbit.

Pairs of Ext dimension above four (36 per orbit) and the unprocessed
dimension-four pairs are outside the scope.  Non-rigid summands (588 in
total) were not explored further.

## Conventions and encoding

As in [presilting-window-rank2-gf2-w2-b4.md](presilting-window-rank2-gf2-w2-b4.md).
A universal extension along `Ext_B^1(X,Y)=Hom_K(X,Y[1])` is the cocone of
the universal map `X->Y[1]^e`; its indecomposable summands other than
contractible disks are the objects silting mutation would produce.  Each new
type is recorded with the term dimension vectors, arrow matrices, and
differential matrices needed to rebuild it, and with its projective
multiplicities, obtained from the term dimension vectors through the
unimodular Cartan matrix.

## Implementation

- Program: `experiments/boundedness-counterexample/presilting-window-universal-extensions-python-qpa.py`
  on `lib/presilting_window_qpa.py`
- Backend and version: `qpa` Python binding of the Rust QPA port, package
  `qpa-rust` 0.1.0, port commit `d4ffd709c8bbe9e82be2413cd05c5d20c85aaf99`
- Exact command from repository root (one process per orbit, run in
  parallel):

```bash
uv run python tools/research_preflight.py --profile qpa
for k in 4 5 6 7 12 13 14 15 21 22 24 25 44 46 51 52; do
  timeout 1800 uv run python experiments/boundedness-counterexample/presilting-window-universal-extensions-python-qpa.py \
    --orbits $k --window 3 --seed-bound 3 --ext-cap 4 --budget-seconds 1500 \
    --output data/boundedness-counterexample/presilting-window/ue-w3-c4-orbit$k.json
done
```

- Deterministic apart from the budget cut-off, which only decides how many
  dimension-four pairs are processed; the checkpoint records the last pair.
  Wall time 900--1,075 s per orbit.

## Output

- Machine-readable artifacts: `data/boundedness-counterexample/presilting-window/ue-w3-c4-orbit<k>.json`
  (checkpoints with the round-zero Ext table, every type with rebuild data,
  extension counters, placed objects with Grothendieck classes, edges, and
  maximum cliques) and the merged file
  `data/boundedness-counterexample/presilting-window-rank2-gf2-ue-w3-c4.json`.
- Decisive invariants: per orbit 4 or 5 new rigid types (75 in total),
  30 or 32 placed objects, 26 or 28 compatible edges, maximum clique 2 on
  the complete enlarged pool, `counterexample: false`.

## Result

The extension round produces, in every orbit, two new two-term types with
five projective summands (`P_1^2->P_0^3` and `P_0^2->P_1^3`) and two or three
genuine three-term rigid indecomposables, with projective multiplicities
among

```text
P_1 -> P_1^4 -> P_0^2   (dimension 39),   P_1 -> P_0^2 -> P_0^2   (33),
P_1 -> P_1^8 -> P_0^4   (83),             and their vertex-swapped forms,
```

each arising from a stalk or a two-term object extended by a two-term object
at the next offset.  These are the first rigid indecomposables of support
length three found over these algebras.  Every new object is compatible with
exactly the object it was built from (the mutation pair) and with nothing
else, so the enlarged compatibility graphs have clique number 2 and no
oversized presilting object appears.  The 1,888 known and 1,072 contractible
summands show that most extensions reproduce the pool.
