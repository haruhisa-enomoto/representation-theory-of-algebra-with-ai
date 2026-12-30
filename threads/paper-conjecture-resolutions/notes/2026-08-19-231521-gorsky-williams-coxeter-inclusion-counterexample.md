# Gorsky--Williams Problem 8.4(ii) is false in type D4

Date: 2026-08-19T23:15:21+09:00
Agent: Codex (GPT-5)
Evidence status: proved/agent; exact finite computation independently audited

## Target and literature status

Gorsky and Williams, *Preorders on maximal chains: hyperplane arrangements,
Cambrian lattices, and maximal green sequences*, arXiv:2506.08858v1, Problem
8.4(ii), TeX lines 2337--2341, ask whether, for every finite Coxeter system
`(W,S)` and Coxeter element `c`, the partial order

```text
MC_tilde_{lambda^{w0(c)}}(W)
```

on square-equivalence classes of maximal chains coincides with inclusion of
their rank-two inversion sets.

The local source catalog contains arXiv:2506.08858v1 and no later local
version.  ArXiv still lists v1 as the sole version on 2026-08-19, and its
current HTML retains the question as Problem 8.4(ii).  Exact-title,
problem-phrase, `c`-sorting-word, inversion-set, and type-`D4` searches found
no paper claiming this resolution.  The result below is therefore not a
`proved/literature` closure.

## The type-D4 witness

Number the type-`D4` simple roots so that `alpha2` is central and is joined to
`alpha1`, `alpha3`, and `alpha4`.  Put

```text
c = s1 s2 s3 s4.
```

Here `w0=-1`, its length is 12, and the first 12 letters of `c^infinity`
already give a reduced word for `w0`.  Hence

```text
w0(c) = 1 2 3 4 1 2 3 4 1 2 3 4.
```

Consider the two reduced words

```text
u = 1 2 1 4 2 3 2 1 4 2 3 4,
v = 3 2 4 2 1 3 2 3 4 2 1 2.
```

They define maximal chains and therefore square-equivalence classes `[u]`
and `[v]`.

## Their inversion sets are nested

Write a positive root as its coordinate tuple in the ordered simple-root
basis.  Order the 16 positive-root systems of type `A2` lexicographically by
the sorted triple of their positive roots, and call them `P0,...,P15`:

| Packet | Positive roots |
|---|---|
| `P0` | `0001, 0100, 0101` |
| `P1` | `0001, 0110, 0111` |
| `P2` | `0001, 1100, 1101` |
| `P3` | `0001, 1110, 1111` |
| `P4` | `0010, 0100, 0110` |
| `P5` | `0010, 0101, 0111` |
| `P6` | `0010, 1100, 1110` |
| `P7` | `0010, 1101, 1111` |
| `P8` | `0100, 1000, 1100` |
| `P9` | `0100, 1111, 1211` |
| `P10` | `0101, 1000, 1101` |
| `P11` | `0101, 1110, 1211` |
| `P12` | `0110, 1000, 1110` |
| `P13` | `0110, 1101, 1211` |
| `P14` | `0111, 1000, 1111` |
| `P15` | `0111, 1100, 1211` |

Computing the root sequences of `u` and `v` and comparing the order on each
packet with the order induced by `w0(c)` gives

```text
Inv([u]) = {P11},
Inv([v]) = {P0,...,P15} minus {P1,P8}.
```

Equivalently, in the packet order above their bit masks are `2048` and
`65277`.  In particular,

```text
Inv([u]) proper-subset Inv([v]).
```

## There is no increasing-polygon path

In simply-laced type `D4`, commuting adjacent generators give exactly the
square moves, while the other polygon moves are the long braids
`i j i <-> j i j` for adjacent diagram vertices.  Matsumoto's theorem
therefore gives a finite exhaustive construction of the relevant graph:

1. start from `w0(c)`;
2. collapse all words related by adjacent commuting swaps;
3. join two resulting classes when representatives differ by a long braid;
4. orient a long-braid edge toward the class whose inversion set has gained
   the corresponding `A2` packet.

The exact census has 2,316 reduced words, 182 commutation classes, 16 packets,
and 324 directed long-braid covers.  Every computed braid edge changes one
packet, and every pair of realized inversion sets differing by one added
packet occurs as one of these covers, matching the source's cover criterion.

The forward reachability closure of `[u]` contains 90 classes.  Its complete
list of inversion masks is filed in the machine certificate.  It is closed
under every outgoing directed long-braid edge and does not contain the mask
`65277` of `[v]`.  Hence `[u]` is not below `[v]` in the polygon-move order.

The standalone verifier reconstructs the graph from the Cartan and Coxeter
matrices.  An independent SageMath 9.5 audit instead asks Sage for the full
`D4` reduced-word census and root lattice, forms commutation components by
union-find, and obtains the same 182 vertices, 324 covers, masks, and
90-element reachability cut.  See the
[`computation record`](../../../results/paper-conjecture-resolutions/gorsky-williams-coxeter-inclusion-counterexample.md),
[`verifier`](../../../experiments/paper-conjecture-resolutions/verify-gorsky-williams-coxeter-inclusion-counterexample.py),
and
[`Sage audit`](../../../experiments/paper-conjecture-resolutions/audit-gorsky-williams-coxeter-inclusion-counterexample.sage).

## Conclusion and scope guard

The two classes satisfy inversion-set inclusion but not the polygon-move
order.  Thus Gorsky--Williams Problem 8.4(ii) has a negative answer already in
type `D4`.

This witness does not refute Problem 8.4(i): the same complete census has one
source and one sink.  No claim about unique extrema for all finite Coxeter
systems is made here.

## Canonical implications

- Add the exact negative answer as claim 26.
- Add Problem 8.4(ii) to the umbrella's substantive-resolution exclusions.
- End the current campaign run: this is an agent-produced certified
  refutation, so it meets the strengthened return condition that a literature
  closure alone cannot meet.
