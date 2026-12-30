Date: 2026-07-20T17:38:56+09:00
Agent: codex
Type: theorem + certified computation + correction
Strand: three-geometry interaction / SH-1

# Stem-transversal leakage and the hereditary shuffle boundary through rank five

This package gives a local obstruction to decomposing an image-closure word
as a shuffle of a quotient-closure word and a submodule-closure word. It
shortens the equioriented `A_4` certificate in claim 45, resolves every
orientation of hereditary `A_4` and `D_4`, and establishes the next negative
boundary at every orientation of `A_5`.

## 1. The frontier automaton

Let `q,s,h=q meet s` be finite convex geometries on `E`, and regard complements
of closed sets as feasible (open) word supports. Fix an `h`-feasible word
prefix `w` with support `P`. Its **Q-frontier** `F(w)` is the set of subsets
`A subset P` such that coloring the letters in `A` by Q and those in
`P minus A` by S makes the two colored subwords feasible in the `q`- and
`s`-geometries, respectively. A subset determines the coloring because a
basic word has no repeated letters.

The transition on a new `h`-feasible letter `r` is deterministic. For each
`A in F(w)`, retain `A union r` if the Q-subword can append `r`, and retain
`A` if the S-subword can append `r`. Thus a state is `(P,F(w))`; an empty
frontier is exactly a non-shuffle prefix. Breadth-first exploration is exact:
exhaustion without an empty frontier proves the shuffle property for every
full `h`-word, while the first empty state gives a shortest bad prefix.

## 2. Stem-transversal leakage

For a closure `c`, a `c`-feasible support `O` can append a letter `r` if and
only if `O` meets every `c`-stem rooted at `r`: in the complementary closed
set, this is exactly the condition that deleting `r` remains closed.

**Lemma STL (stem-transversal leakage).** Let `w` be `h`-feasible with
support `P`, and let `r notin P`. Suppose:

1. `P` meets every `q`-stem rooted at `r`;
2. every `A in F(w)` is disjoint from at least one `q`-stem rooted at `r`;
3. some `s`-stem rooted at `r` is disjoint from `P`.

Then `wr` is `h`-feasible but has empty frontier, so it is not a shuffle.

Proof. The complement of `P` is `h`-closed. Condition 1 prevents `q`, hence
`h`, from restoring `r` after it is deleted from that complement, so the
smaller complement is `h`-closed and `wr` is `h`-feasible. If `r` is colored
Q, condition 2 supplies an untouched q-stem for every surviving Q-history,
so `q` restores `r`. If `r` is colored S, the stem in condition 3 is
untouched by every S-history, since every such history lies in `P`; hence
`s` restores `r`. Neither color survives. This is **stem-transversal
leakage**: the combined history hits all one-sided blockers, but no admissible
one-color history inherits that transversal. ∎

## 3. The minimal equioriented A4 obstruction

For `1 -> 2 -> 3 -> 4`, write

    p=M[1,4], a=M[1,3], b=M[2,3], c=M[2,4],
    r=M[2,2], t=M[1,2].

The prefix

    a, b, c, r                                                    (1)

is `h`-feasible, extends to a full word, and is not a shuffle. Its frontier
is forced through

    S  ->  SS  ->  SSQ  ->  empty.

The relevant singleton stems are

    q: a <- {p},  b <- {c},  r <- {b}, {c};
    s: b <- {a},  c <- {p},  r <- {t}.

Thus `a,b` are forced S and `c` is forced Q. At `r`, the combined prefix
hits both q-stems, but its only Q-history `{c}` misses `{b}`, while the
s-stem `{t}` is disjoint from the entire prefix. Lemma STL applies.

Exact breadth-first search proves that no bad prefix of this algebra has
length at most three, so (1) is shortest for equioriented `A_4`. One full
completion is

    M[1,1], M[1,2], M[1,4], M[3,3], M[3,4], M[4,4].

This corrects claim 45's five-letter displayed prefix: that prefix remains a
valid certificate, but its fourth letter `M[4,4]` is unnecessary.

## 4. Exact hereditary orientation census over GF(2)

The durable probe recomputes `q,s,h` from first-principles Hom/trace/reject
data and exhausts the frontier states. Its exact scope and conclusions are:

- all 8 labeled orientations of `A_4`: the shuffle property holds exactly for
  the two alternating orientations `><>` and `<><`; each positive case
  exhausts 3,096 states and 10,788 transitions; every other orientation has
  a shortest bad prefix of length 4;
- all 8 labeled orientations of `D_4` (`I` means leaf to hub): the property
  holds exactly for the sink and source stars `III`, `OOO`; each positive
  case exhausts 9,540 states and 38,800 transitions; every mixed orientation
  has a shortest bad prefix of length 4;
- all 16 labeled orientations of `A_5`: every orientation fails. Twelve
  first fail at length 4, while `>><<`, `><><`, `<><>`, and `<<>>` first fail
  at length 5; for example `><><` has

      M[1,2], M[1,4], M[1,5], M[3,5], M[2,5].

A representative mixed-`D_4` (`IIO`) prefix is

    M123, H2, M13, M1.

At its terminal root `M1`, the q-stems `{M13}` and `{H2}` are both hit by the
combined prefix, but `H2` is forced S, while the s-stem `{M12}` persists.
This is again Lemma STL.

Consequently “every vertex is a source or sink” is the exact criterion only
for the connected rank-four hereditary trees; alternating `A_5` disproves it
as a general hereditary characterization. The natural next question is
whether leakage propagates to all connected hereditary algebras of rank at
least five, and what local module pattern replaces the rank-four orientation
label.

## 5. Computation record

Script:
`experiments/image-closed/li_shuffle_orientation_frontier.py`

Command:

    bash tools/uv-run python experiments/image-closed/li_shuffle_orientation_frontier.py

Machine-readable certificate:
`data/image-closed/li_shuffle_orientation_frontier.json`

Human-readable summary:
`results/image-closed/li_shuffle_orientation_frontier.md`

The script records the conventions, all orientation-level state counts,
shortest witnesses and completions, and asserts every scope statement above.

## Canonical implications

- Strengthen claim 45 with the shortest equioriented `A_4` prefix and remove
  the capped-inconclusive status for alternating `A_4` and subspace `D_4`.
- Add Lemma STL and the exact `A_4/D_4/A_5` orientation census.
- Update SH-1: rank-four heredity is decided; `A_5` shows that its source--sink
  criterion is not the general class boundary.
