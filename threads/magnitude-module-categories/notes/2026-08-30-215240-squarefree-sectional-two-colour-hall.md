# Squarefree sectional lift and the two-colour Hall core

Date: 2026-08-30T21:52:40+09:00

Agent: Codex (GPT-5.6)

## Scope and status

Continue with Claim 58's alternating-component Hall graph in the terminal
representation-finite category.  This note proves three things without
covering theory:

1. almost-split middle terms are squarefree in the campaign's algebraically
   closed, representation-finite scope;
2. every opposed mono or epi path from Claim 57 has an intrinsic sectional
   centre path in the original finite Auslander--Reiten quiver; and
3. two explicit colour-separation properties imply the required Hall
   condition by a degree count.

The first item is `proved/literature`; the second and third are
`proved/agent`.  The two colour-separation properties themselves remain
open.  They hold in the corrected exact 749-state diagnostic, but that is
finite evidence only.

## 1. Squarefree almost-split middle terms

Let `A` be representation-finite over an algebraically closed field.  For
indecomposables `M,N`, Assem--Simson--Skowroński prove

```text
dim_k Irr(M,N)<=1.                                      (1)
```

Their proof assumes two independent irreducible maps and iterates almost
split sequences to obtain indecomposables of strictly increasing dimensions,
contradicting representation-finiteness.  It is a direct finite
module-category argument and uses no covering theory.

Their description of a minimal right almost-split map says that the
multiplicity of `M` in its middle term ending at `N` is
`dim_k Irr(M,N)`.  Thus `(1)` gives

```text
no indecomposable occurs twice in an almost-split middle term.  (2)
```

In particular, when a three-middle sequence is written

```text
0 -> tau X -> B_1 direct_sum B_2 direct_sum B_3 -> X -> 0,
```

the modules `B_1,B_2,B_3` are pairwise nonisomorphic.  Distinct port indices
therefore mean distinct vertices of the Auslander--Reiten quiver.

Source: Ibrahim Assem, Daniel Simson, Andrzej Skowroński, *Elements of the
Representation Theory of Associative Algebras*, Volume 1 (Cambridge, 2006),
Proposition IV.4.2 on printed page 126 and Proposition IV.4.9 on printed page
132.  Local derivative:
`references/derived/text/assem-simson-skowronski-elements-i-iv4.txt`, PDF
pages 137 and 143.  The standing algebraically closed convention is stated
on printed page 1, locally in
`references/derived/text/assem-simson-skowronski-elements-i-toc.txt`.

## 2. Opposed passages lift to sectional paths

At a mesh ending at `X`, index its component arrows as

```text
a_i:tau X -> B_i,                 b_i:B_i -> X.
```

Suppose a selected Claim 57 passage pairs the upper port `a_i` with the
lower port `b_j`, where `i!=j`.  The unique polarization and inverse arrow
translation give, whenever the second arrow is not at the injective
boundary, the two-step path

```text
B_i -> X -> tau^(-1)B_j.                              (3)
```

The first arrow is `b_i`; the second is the inverse translate of `b_j`.
By `(2)`, `B_i` and `B_j` are distinct vertices.  Hence

```text
B_i != tau(tau^(-1)B_j),
```

which is exactly the sectional condition at the centre `X`.  At an
injective or projective endpoint, `(3)` is simply truncated.

Successive passages on one Claim 57 path share their intervening arrow
occurrence.  Their two-step centre paths therefore concatenate.  The same
argument applies to the mono and epi decompositions: mono/epi type is not
used in the sectionality check, only the opposed-index condition.  Thus
every selected mono path and every selected epi path has a genuine
sectional lift inside the original finite Auslander--Reiten quiver.

The mono and epi local matchings can moreover be coordinated so that the
ordinary unmatched switch at every nonmonochromatic three-mesh is sectional.
If `d=q_X-p_X>=2`, both unmatched sets have at least two elements, so choose
ends with distinct indices.  If `d=1`, the only types are

```text
(0,1), (1,2), (2,3).
```

For `(0,1)`, leave an upper epic index different from the sole lower monic
index.  For `(1,2)`, match the sole upper monic to one lower monic and the
sole lower epic to the other upper epic, leaving the two other indices.  For
`(2,3)`, choose the monic derangement to leave an index in `P`, while the
sole unmatched upper epic index lies outside `P`.  Thus in every case the
unmatched lower monic `b_j` and unmatched upper epic `a_i` can be chosen
with `i!=j`.  The two sectional centre lifts then concatenate through

```text
B_i -> X -> tau^(-1)B_j.
```

This does **not** say that an entire alternating component is sectional.
At a one-mesh source the only upper and lower ports have the same index.  A
finite arrow-orbit boundary expands to a chain of these same-index turns.
Those source and boundary hook turns are precisely the remaining orientation
problem; no unfolding of repeated vertices has been used here.

## 3. A two-colour Hall lemma

Let `D=D_33 disjoint_union D_00` be the monochromatic demands and let `R`
be the open alternating components in Claim 58.  Consider the following two
properties.

```text
(CU) Every r in R is adjacent to at most one demand in D_33 and at most
     one demand in D_00.

(PI) If a demand d has exactly one neighbor r, then r is adjacent to no
     other demand.
```

Then the demand--resource graph satisfies Hall's condition.  Indeed, let
`S` be any set of demands.  Every degree-one demand in `S` contributes its
own private resource by `(PI)`; remove these isolated demand--resource
pairs.  Every remaining demand has degree at least two, so the number `e`
of incidences with its full neighborhood satisfies

```text
2|S|<=e.
```

Property `(CU)` gives resource degree at most two, hence

```text
e<=2|N(S)|.
```

Therefore `|S|<=|N(S)|`.  Restoring the disjoint private pairs proves Hall
for the original `S`.

There is an equivalent minimal-core picture.  In a connected component with
resource degrees at most two, let `p` be the number of degree-one resources
and `h` its cycle rank.  Direct Euler counting gives

```text
|R|-|D|=p+h-1.                                         (4)
```

Thus a deficient connected component is exactly a tree whose resource
vertices all have degree two.  Its leaves are demands of degree one, while
`(PI)` says that each such demand must instead form an isolated pair with a
degree-one resource.  So `(CU)` and `(PI)` exclude the exact deficient-tree
core, not an arbitrary incidence cycle.

Combining this Hall lemma with Claim 58 proves terminal nonnegativity
conditionally on `(CU)` and `(PI)`.

## 4. Exact finite diagnostic

The corrected verifier now tests `(CU)` and `(PI)` explicitly in addition
to Hall and the already-refuted two-mark shortcut.  Its scope is `GF(2)`,
right modules, uncapped QPA knitting, and the same 749 terminal states as the
Claim 58 correction.

There are 355 demands.  Their distinct-resource degrees are

```text
degree one: 26,       degree two: 155,       degree three: 174.
```

Among the 855 open resources which carry at least one demand, 852 meet one
distinct demand and three meet two distinct demands.  The three shared
resources form `K_(2,3)` between the unique `33` and `00` demands in
`incidence_6_21`; there is no same-colour collision.  Every one of the 26
degree-one demands has a private resource.  Thus there is no failure of
`(CU)` or `(PI)` in this exact finite scope.

Evidence:

- [`alternating-component-mark-diagnostics.md`](../../../results/magnitude-module-categories/alternating-component-mark-diagnostics.md)
- [`verify_alternating_component_mark_diagnostics.py`](../../../experiments/magnitude-module-categories/verify_alternating_component_mark_diagnostics.py)
- local machine-readable output
  `data/magnitude-module-categories/alternating-component-mark-diagnostics.json`

## 5. Remaining representation-theoretic statement

The terminal Hall problem is now reduced to proving `(CU)` and `(PI)` for a
suitable choice of opposed local matchings.  The sectional lift in Section 2
puts the problem in the form needed by Brenner's direct composition-length
no-hook propagation:

- `(CU)` asks that two distinct monochromatic forks of the same colour
  cannot survive on one alternating component; and
- `(PI)` asks that if all three passages of one monochromatic fork are
  trapped in one open component, no opposite-colour fork can occur there.

The hard point is not a repeated middle summand: Section 1 removes that
possibility.  Nor is it an ordinary unmatched switch, which Section 2 makes
sectional.  It is the same-index hook stitching at one-mesh sources and along
finite arrow-translation orbits.  A proof must propagate through those hooks
inside the finite Auslander--Reiten quiver.  Separating repeated visits in an
unfolded quiver would violate the campaign contract and is not part of this
reduction.

## Canonical implications

- Add the squarefree sectional lift and conditional two-colour Hall theorem
  as Claim 59.
- Replace the generic minimal-Hall-core target in active state by the two
  precise separation statements `(CU)` and `(PI)`.
- Treat source and boundary same-index hook propagation, rather than
  middle-term multiplicity, as the exact remaining terminal obstruction.
