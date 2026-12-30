Date: 2026-07-12 08:40 JST
Agent: codex
Type: computation

# Adjacent crossings require two-ended boundary memory

## Outcome

The isolated two-axis identity from
`2026-07-12-0816-codex-two-axis-crossing-identity.md` does not yet compose
across the first adjacent-crossing gentle tree.  The obstruction is concrete:
the two crossing neighborhoods share the arrow `e`, while the live string
running through both neighborhoods is a hereditary `A4` thread.  Its two
`A3` end restrictions overlap on the full oriented-`A2` triple

```text
S_v, S_w, M(e).
```

Thus the second crossing receives a **jointly marked two-ended fiber** of the
first thread, not the scalar one-axis response used in the proof of the
two-axis identity.  Summing either end first discards the correlation which
the other crossing tests.  The exact next local object is therefore the
`6 x 6` refined profile of a hereditary line with a marked arrow at both
ends (and its longer-line analogue).

Two fixed computations certify that this is a genuine positive specimen, not
a hidden counterexample.  The symmetric adjacent-crossing tree has 27
indecomposables and 99,120 quotient-closed and submodule-closed subcategories,
with matching graded profiles.  Extending one outgoing leaf breaks the
self-opposite symmetry; the resulting 34-indecomposable algebra still has
matching profiles and 865,440 closed subcategories on either side.

The asymmetric equality is strongly non-pointwise.  On the quotient side the
Horn-component sizes are

```text
1,1,1,2,4,25,
```

whereas on the submodule side they are

```text
1,1,1,4,27.
```

If `P_Q` and `P_S` denote the large-component polynomials, then exactly

```text
P_S(q) = [3]_q P_Q(q).
```

Nevertheless the 27-variable component is not the product of the
25-variable component with a three-element chain: exhaustive testing of all
ordered pairs of its variables finds no pair with the three constant fibers
`empty,{x},{x,y}`.  The factor `[3]_q` is an aggregate migration, of the same
kind already visible at the hereditary `A3` fork.

No OP or weak-OP counterexample was found, and no gentle-tree class theorem is
claimed.

## 1. The two specimens

Let the first bound quiver have arrows

```text
a:1->v, b:2->v, c:v->3, e:v->w,
f:4->w, g:w->5, h:w->6
```

and relations

```text
ae=0, bc=0, eh=0, fg=0.                              (1.1)
```

At `v` the live flows are `ac` and `be`; at `w` they are `eg` and
`fh`.  Both vertices are genuine degree-four gentle crossings, and they are
adjacent along `e`.  The underlying undirected graph is a tree, so this is a
gentle tree algebra and has no band.  The live path

```text
2 --b--> v --e--> w --g--> 5                         (1.2)
```

is the spanning hereditary `A4` thread.

For the asymmetric specimen add

```text
i:3->7                                                   (1.3)
```

and no new relation.  The unique extended leaf destroys the reflection which
identifies (1.1) with its opposite.

The string automaton certifies respectively 27 and 34 strings modulo
inversion and no band.  The full Hom-image Fac Horn system and an independent
joint-kernel Sub Horn system are then computed over `GF(2)`.  In particular,
all multi-source rules from quotients or embeddings involving direct sums are
retained.

## 2. Exact profiles

For (1.1), both sides have profile

```text
[1,8,35,113,298,671,1325,2336,3723,5412,7224,8900,10159,
 10773,10632,9774,8369,6667,4930,3371,2119,1214,626,285,
 111,35,8,1].                                           (2.1)
```

Its coefficient sum is 99,120.  Both dependency hypergraphs have component
sizes `1,1,1,4,20`.

For (1.1)--(1.3), both sides have profile

```text
[1,9,44,157,456,1135,2493,4925,8869,14704,22613,32448,
 43645,55231,65944,74451,79613,80726,77670,70925,61453,
 50484,39269,28864,19991,12995,7886,4435,2288,1067,440,
 155,44,9,1].                                           (2.2)
```

Its coefficient sum is 865,440.  The common four-variable component has
profile `[1,1,2,1,1]`, and the quotient two-variable component has profile
`[1,1,1]=[3]_q`.  Dividing the common total (2.2) by the singleton and
four-variable factors proves the displayed large-component identity
`P_S=[3]_q P_Q` coefficientwise.

For the non-product audit, enumerate all 18,030 closed sets in the
27-variable S component.  For every ordered pair `(x,y)`, project all closed
sets to the other 25 variables and record the fiber on `{x,y}`.  A product
with the three-chain `empty < {x} < {x,y}` would require every projected
state to have exactly those three fibers.  No ordered pair has this property.
This proves the stated coordinate-product obstruction in the exact finite
scope; it does not rule out a non-coordinate aggregate bijection.

## 3. Reproducibility

The paired artifacts are

```text
experiments/gentle-op/adjacent_crossing_tree_probe.py
data/gentle-op/adjacent_crossing_tree_probe.json
results/gentle-op/adjacent_crossing_tree_probe.md
```

with command

```text
bash tools/uv-run python experiments/gentle-op/adjacent_crossing_tree_probe.py
```

The script records the presentations, no-band/string certificates, complete
profiles, dependency components, component products, and the exhaustive
three-chain test.  Its field scope is exactly `GF(2)`; the structural
two-ended-overlap observation (1.2) is field-independent.

## 4. Exact remaining local problem

For a hereditary line containing (1.2), condition simultaneously on the six
quotient-closed states of its left end arrow and the six states of its right
end arrow.  The resulting two-ended tensor retains the repeated `A3/A2`
boundary data.  A valid adjacent-crossing induction must either:

1. prove a reversal identity for these jointly refined line tensors which is
   stable under their contraction at successive crossings; or
2. retain an equivalent larger forbidden-cover/forced-boundary state.

Replacing the two-ended tensor by the scalar `(Z,K)` response is not licensed
by the two-axis theorem: its constancy proof explicitly assumes the universal
one-axis ratios and states that an arbitrary attached boundary tensor enlarges
the state.  Proving equality after all enlarged contractions remains the
campaign-level gap.

## Proposed ledger changes

- Record the 27- and 34-indecomposable adjacent-crossing specimens as
  `verified-computationally` in exactly the paired `GF(2)` scope above.
- Add the aggregate component migration `P_S=[3]_q P_Q` for the asymmetric
  specimen, together with the exhaustive result that it is not a literal
  three-chain coordinate factor.
- Refine the frontier from scalar crossing response to the jointly refined
  two-ended hereditary-line tensor; no general adjacent-crossing theorem or
  counterexample is claimed.
