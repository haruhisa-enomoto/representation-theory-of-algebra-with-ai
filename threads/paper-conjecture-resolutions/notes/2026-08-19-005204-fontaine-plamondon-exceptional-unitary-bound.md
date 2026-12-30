# Fontaine--Plamondon's exceptional unitary-frieze bound

Date: 2026-08-19T00:52:04+09:00
Agent: Codex (GPT-5)
Status: proved/agent

## Target and exact scope

Fontaine--Plamondon, *Counting friezes in type D_n*,
arXiv:1409.3698v2, TeX lines 386--392, first says that the remaining cases are
the sporadic types `E6`, `E7`, `E8`, and `F4`, and then states a formal
conjecture whose complete sentence is:

> The value of a frieze at a node in a Dynkin diagram is less than the maximal
> value of the node over the set of unitary friezes, that is, friezes obtained
> by evaluating all cluster variables in a given cluster to `1`.

Paper URL: https://arxiv.org/abs/1409.3698v2

The following sentence says that the conjecture supplies a maximal upper
bound.  The only coherent reading is therefore `value <= maximal value`:
strict `<` already fails for a unitary frieze attaining the maximum.  The
result below proves that intended bound, without using the strictness typo as a
counterexample, throughout the exceptional scope fixed by the preceding
paragraph.

## Complete classification used

Gunawan--Muller, *Superunitary regions of cluster algebras*,
arXiv:2208.14521, TeX lines 2802--2837, prove that every positive integral
Dynkin frieze is the unitary extension of a unique frieze all of whose entries
are at least two.  Their elementary-core theorem lists all possible connected
cores, conditional only on the then-conjectural `E7` and `E8` counts.  Their
TeX lines 3728--3753 specialize the list in exceptional type.

Zhang, *Diophantine enumeration of Dynkin friezes*, arXiv:2503.08800v1,
TeX lines 400--427 and 1083--1476, proves those counts and identifies the four
interior `E8` friezes.  Thus the classification is now unconditional.  In the
four target types the nonempty cores and their numbers of extensions are

```text
E6:  D4 (35),
E7:  D4 (220), D6 (20),
E8:  D4 (1596), D6 (272), E8 (4),
F4:  B3 (7).
```

The repository source-catalog search for the conjecture's distinctive phrase
found only the original statement.  In particular, neither the later complete
enumeration nor the elementary-core paper states the nodewise unitary bound.

## Exact enumeration

The verifier enumerates every cluster seed by exchange-matrix mutation and
finite-type `d`-vectors.  For each cluster `C`, it specializes every variable
of `C` to one and reverses a shortest mutation path, giving the unitary point
`1_C` in the fixed initial chart.  The resulting unitary counts are exactly

```text
E6: 833,    E7: 4160,    E8: 25080,    F4: 105,
```

the known generalized-Catalan counts.

The non-unitary cores are generated independently in every cluster chart.  A
`D_m` core starts with the all-spoke cluster in the punctured `m`-gon, whose
quiver is an oriented `m`-cycle, and assigns the same proper divisor of `m` to
every spoke.  Exact mutation produces all charts of the `D4` and `D6` cores.
Folding the invariant `D4` core produces the `B3` core.  For `E8`, the four
interior tuples are Zhang's explicit list.  Each tuple was checked through all
25,080 `E8` clusters; every value is an integer at least two.

For every full seed and every subcluster whose deletion leaves one of these
cores, put one on the deleted subcluster and the core values on the complement,
then reverse the mutation path.  Deduplication gives exactly

| Type | Unitary points | All points | Core extensions |
|---|---:|---:|---|
| `E6` | 833 | 868 | 35 |
| `E7` | 4,160 | 4,400 | 240 |
| `E8` | 25,080 | 26,952 | 1,872 |
| `F4` | 105 | 112 | 7 |

These totals agree with the complete literature counts, and the
elementary-core theorem shows that no frieze lies outside the generated sets.

## Nodewise comparison

In the Fontaine--Plamondon/Zhang node numbering, the exact maxima are

| Type | unitary maximum at each node | maximum over all friezes |
|---|---|---|
| `E6` | `(26,13,69,307,69,13)` | `(26,13,69,307,69,13)` |
| `E7` | `(102,33,419,6425,816,142,19)` | `(102,33,419,6425,816,142,19)` |
| `E8` | `(2137,196,20163,2820839,134632,9341,599,40)` | `(2137,196,20163,2820839,134632,9341,599,40)` |
| `F4` | `(10,63,307,26)` | `(10,63,307,26)` |

Every entry of every exceptional frieze is therefore at most the corresponding
unitary maximum.  Conversely, each unitary maximum is itself attained by a
frieze, so equality of the two maxima is forced.  Horizontal translation
preserves the class of unitary friezes and the Dynkin node, hence checking a
fixed initial slice checks every position in the associated repetition-quiver
row.

The calculation is exact and exhaustive, not a bounded search.  Its durable
record is
[`fontaine-plamondon-exceptional-frieze-bound.md`](../../../results/paper-conjecture-resolutions/fontaine-plamondon-exceptional-frieze-bound.md),
and its verifier is
[`verify-fontaine-plamondon-exceptional-frieze-bound.py`](../../../experiments/paper-conjecture-resolutions/verify-fontaine-plamondon-exceptional-frieze-bound.py).

## Canonical implications

Fontaine--Plamondon's formal unitary-bound conjecture is `proved/agent` for
all four exceptional Dynkin types to which its surrounding paragraph applies.
The stronger exact conclusion is that the nodewise maxima over all positive
integral friezes equal the nodewise maxima over unitary friezes.
