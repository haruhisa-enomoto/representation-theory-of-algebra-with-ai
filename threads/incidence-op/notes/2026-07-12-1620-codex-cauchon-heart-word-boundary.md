Date: 2026-07-12 14:23 JST
Agent: codex
Type: handoff

# Cauchon diagrams stop after deleting derivations: a good-order containment and the two heart obstructions

## Outcome

The Cauchon route gives a genuine theorem, but not the desired incidence-heart
theorem.

Let `i_1...i_p` be a reduced word which is a prefix of a reduced expression
for `w_0` arising from a Lusztig good order.  For its raw PBW variables
`X_1,...,X_p` and `D subset [1,p]`, let

```text
J_D = span{X_1^(a_1)...X_p^(a_p) : a_d>0 for some d in D}.
```

Then:

```text
J_D is a right ideal  =>  D is positive/PDS.                (0.1)
```

If, in addition, every nonzero Levendorskii--Soibelman correction relevant
to this prefix is one PBW monomial, then the converse holds.  More generally,
the converse holds under the exact weaker condition that every individual
LS-support clause follows from the admissible-plane implications.  Call this
**plane-support completeness**.

The extra hypothesis cannot presently be removed by citing Cauchon theory:
Cauchon diagrams are coordinate diagrams in the *deleted* quantum affine
space, not coordinate right ideals in the original PBW variables.

The criteria behave as follows on the first nonhereditary hearts.

1. The tilted `A3` heart `k(x->y->z)/(xy)` has AIRT word `23212`.  It is a
   prefix of a good-order word and has monomial straightening.  Raw right
   diagrams and PDS diagrams coincide: 18 sets with profile
   `[1,3,5,5,3,1]`.
2. The four-point diamond incidence algebra already has Hom-forward heart
   words which are not, even up to commutations, prefixes of any Lusztig
   good order.  Nevertheless all six Hom-compatible `D4` embeddings tested
   have raw right = PDS statewise on all 168 sets.
3. The five-point incidence heart with covers
   `01,02,03,04,13,23` has genuine two-dimensional `Ext^1` spaces whose
   three nonzero classes give three different PBW supports.  Thus
   heart straightening is not generally monomial.  Nevertheless its known
   word still has raw right = PDS statewise on all 1,536 sets.

Thus neither `heart word => good-order prefix` nor `heart => monomial LS`
can prove the incidence theorem.  No heart-realizable counterexample to
raw-right = PDS was found.  The trace--sorting circuit lemma remains the
exact gap.

## 1. The three objects which must not be identified

For a reduced word of length `t`, Cauchon--Mériaux use the deleting-derivation
chain

```text
R=R^(t+1), R^t, ..., R^2=bar R
```

with original PBW variables `X_i=X_i^(t+1)` and deleted variables
`Z_i=X_i^(2)`.  Their definition says that `Delta` is admissible when the
canonical image `P^(2)` of an `H`-prime `P subset R` satisfies

```text
P^(2) intersect {Z_1,...,Z_t} = {Z_i : i in Delta}.
```

This is explicit in

```text
references/items/arxiv/0902.0754/source/Diagram.tex:857-883.
```

Consequently the following are different objects:

```text
(a) the raw PBW coordinate right ideal candidate J_D in the X_i;
(b) the H-prime P_D in the original algebra R;
(c) the coordinate prime (Z_i : i in D) in the deleted algebra R^2.
```

Theorem 5.3 of Cauchon--Mériaux proves, for every reduced word, that positive
diagrams coincide with admissible/Cauchon diagrams:

```text
references/items/arxiv/0902.0754/source/Diagram.tex:1956-1973.
```

It therefore identifies PDS supports with `(b)/(c)`, not with `(a)`.

Mériaux's earlier paper works with a full reduced expression for `w_0`
arising from a good numbering and Lusztig order.  The scope is stated at

```text
references/items/arxiv/0807.1012/source/english.tex:111-137.
```

The LS relations are

```text
X_j X_i - lambda_(j,i) X_i X_j =
  sum_k c_k X_(i+1)^(k_(i+1))...X_(j-1)^(k_(j-1));          (1.1)
```

see lines `1030-1092`.  Proposition 4.4.3 says that if the *entire right
side* of (1.1) is one nonzero monomial and `j` belongs to a Cauchon diagram,
then at least one variable in that monomial belongs to the diagram:

```text
references/items/arxiv/0807.1012/source/english.tex:1290-1342.
```

It does not say that every summand of a multi-term correction meets the
diagram.  Its proof uses complete primeness only after the correction has
become a single product.

Mériaux defines the admissible-plane implications and proves both directions

```text
Cauchon => all plane implications,
all plane implications => Cauchon
```

at lines `1418-1477`.  The converse proof then works through the changed
variables `X_i^(r)` and two-sided prime ideals `P^(r)`, not raw coordinate
spans; see especially lines `1511-1657`.  That two-sidedness is essential:
when a derivation is expanded on a product, a correction already known to
lie in `P^(r)` is multiplied on both sides.  A raw coordinate *right* ideal
does not permit the left multiplication.  This is exactly where an attempted
proof of the missing reverse implication breaks.

## 2. What good order does prove for raw coordinates

Write the raw LS correction support for `k<l` as

```text
Supp(l,k) = {support sets of nonzero PBW monomials in P_(l,k)}.
```

The Boolean Hall/PBW criterion from
`2026-07-12-1430-codex-hall-pbw-bridge-audit.md` is

```text
J_D is a right ideal
iff
l in D, k<l, S in Supp(l,k)  =>  S intersects D.            (2.1)
```

### Proposition 2.1 (good-order containment)

If the word is a prefix of a full Lusztig-good-order expression, then

```text
raw right diagrams subset positive/PDS diagrams.             (2.2)
```

### Proof

First take the full word.  Every admissible-plane implication in Mériaux's
Section 5.1 is obtained from one of the controlled monomial commutation
relations and Proposition 4.4.  Hence (2.1) forces every plane implication.
The converse theorem at lines `1473-1477` makes `D` Cauchon, and
Cauchon--Mériaux Theorem 5.3 makes it positive/PDS.

For a prefix, extend `D` by leaving every later position unselected.  The
raw clauses (2.1) for selected positions are unchanged, because every
relevant index is `<l<=p`.  Positivity for a prefix is equivalent to
positivity for this empty extension; this is Cauchon--Mériaux Proposition
2.3(2), proved at

```text
references/items/arxiv/0902.0754/source/Diagram.tex:687-704.
```

This proves (2.2).  QED

### Proposition 2.2 (monomial/support-complete equality criterion)

Under the hypotheses of Proposition 2.1, either of the following extra
conditions implies equality in (2.2).

1. Every nonzero `P_(l,k)` with `k<l<=p` is a single PBW monomial.
2. More generally, for every such pair and every
   `S in Supp(l,k)`, the implication

   ```text
   l in D => S intersects D
   ```

   is a logical consequence of the admissible-plane implications.

### Proof

Let `D` be PDS and extend it empty to the full good-order word.  It is a
Cauchon diagram by Theorem 5.3 and the prefix proposition.  In case 1,
Mériaux Proposition 4.4.3 applies separately to every nonzero correction
and gives (2.1).  Case 2 gives (2.1) by its definition.  Thus `J_D` is a
right ideal.  QED

Case 2 is the exact non-tautological target for a good-order attack: prove
that the finite plane Horn theory entails every individual LS-support Horn
clause.  Neither cited paper states this for multi-term corrections.

## 3. The smallest nonhereditary tilted heart passes exactly

Let

```text
B = k(x -> y -> z)/(the length-two path).
```

In Hom-forward order its indecomposables and AIRT letters are

```text
position:  1     2     3     4     5
module:   S_z   P_y   S_y   P_x   S_x
letter:    2     3     2     1     2.
```

The word `23212` is the prefix of `232123`.  The full inversion-root order is

```text
010, 011, 001, 111, 110, 100,
```

which is the Lusztig order for the simple-root numbering
`(alpha_2,alpha_3,alpha_1)`.

There are only two nonsplit indecomposable extension supports:

```text
0 -> S_z -> P_y -> S_y -> 0,
0 -> S_y -> P_x -> S_x -> 0.
```

Thus (2.1) is exactly

```text
3 in D => 2 in D,
5 in D => 4 in D.                                          (3.1)
```

The suffix left-descent/PDS test for `23212` gives the same two clauses.
Hence both families have generating polynomial

```text
(1+q)(1+q+q^2)^2
 = 1+3q+5q^2+5q^3+3q^4+q^5,                               (3.2)
```

so there are 18 diagrams.  In particular, the bad full `A3` word
`123212` from the earlier PBW counterexample is not hiding an obstruction
in the first nonhereditary `A3` heart.

## 4. Good-order heart realizability already fails for the diamond

Take the incidence algebra of the diamond

```text
0 -> 1 -> 3,
0 -> 2 -> 3,
```

with the two length-two paths identified.  This is the first nonhereditary
incidence specimen: on at most three points there cannot be two different
saturated paths with common endpoints.

QPA over `GF(2)` gives 11 indecomposables, 33 nonisomorphism Hom edges, 24
Hom-forward total orders, and 168 quotient-deletion sets.  In the canonical
zero-based QPA indexing, one Hom order is

```text
(3,1,2,9,0,7,8,10,5,6,4).                                 (4.1)
```

Using the compatible `D4` Tits embeddings in

```text
data/incidence-op/finite_d_bruhat_interval_battery.json
```

recovers the following six Hom-compatible reduced words:

```text
23421432342   24321342432
24123142412   21423412142
23124132312   21324312132.                                 (4.2)
```

For each word, the PDS supports transported through (4.1) equal the 168
quotient-deletion masks statewise; the symmetric difference is zero.  The
calculation recomputes factor-closure from all QPA morphism images, enumerates
all 24 Hom orders, recovers the simple letter at each root position, and
uses the suffix Coxeter test for the PDS supports.  Exact scratch code is

```text
.research-scratch/incidence-op/cauchon-heart-word-20260712/
  diamond_hom_word_probe.py
```

The first word in (4.2) is already a certificate that heart words need not
be good-order prefixes.  In standard `D4` epsilon coordinates its root order
is

```text
(0,1,-1,0), (0,1,0,-1), (0,1,0,1), (0,1,1,0),
(1,1,0,0),  (0,0,1,-1), (0,0,1,1), (1,0,1,0),
(1,0,0,-1), (1,0,0,1),  (1,0,-1,0).                       (4.3)
```

It omits the simple root `(1,-1,0,0)=alpha_1`.  A length-11 prefix of a
`D4` Lusztig order must omit the last-numbered simple root, so only the six
numberings ending in `1` are possible.  Applying the column/height definition
from

```text
references/items/arxiv/0807.1012/source/english.tex:181-190,240-257
```

gives the following unavoidable reversed pairs in (4.3):

| numbering | reversed position pair |
|---|---:|
| `2341` | `(3,4)` |
| `2431` | `(2,4)` |
| `3241` | `(1,2)` |
| `3421` | `(1,2)` |
| `4231` | `(1,3)` |
| `4321` | `(1,2)` |

Each displayed root pair has inner product `1`, so its order cannot be
changed by commuting orthogonal roots.  This excludes every good numbering,
even up to commutations.  The other five words give the same `6 tested, 0
compatible` result.  Thus the good-order criterion proves a real subclass,
but it does not cover the canonical class of incidence hearts.

## 5. Heart straightening is genuinely multi-term at five points

For the incidence algebra with covers

```text
01, 02, 03, 04, 13, 23
```

and commutativity relation `013=023`, the durable AIRT certificate gives

```text
word  = 134532154325435423,
order = (4,3,1,2,13,0,8,10,11,17,12,15,16,14,6,7,9,5),     (5.1)
```

where the module order is zero-based.  See

```text
data/incidence-op/n5_apr_boundary_braid_certificate.json
results/incidence-op/n5_apr_boundary_braid_certificate.md.
```

An exact QPA pushout calculation over `GF(2)` finds

```text
dim Ext^1(X_14,X_5)  = 2,
dim Ext^1(X_18,X_10) = 2.                                  (5.2)
```

All three nonzero classes in each space have distinct middle-term supports
in the order (5.1):

| `(l,k)` | supports of nonsplit middle terms |
|---|---|
| `(14,5)` | `{7,8,12}`, `{7,9,13}`, `{6,11}` |
| `(18,10)` | `{12,15}`, `{13,16}`, `{11,17}` |

In one-based QPA module indices, the same decompositions are

```text
(15,14):  {9,11,16}, {9,12,17}, {1,13};
(6,18):   {7,16},    {8,17},    {10,13}.                   (5.3)
```

The calculation forms the two QPA basis maps in `ExtOverAlgebra`, takes all
three nonzero `GF(2)` combinations, constructs their pushouts, decomposes
the middle module, and identifies every summand among `ind B`.  Exact scratch
code is

```text
.research-scratch/incidence-op/cauchon-heart-word-20260712/
  n5_multiterm_ext_probe.py.
```

Since a representation-directed algebra has Hall polynomials, a middle term
whose Hall number is nonzero at `q=2` has a nonzero generic Hall polynomial.
Thus (5.3) gives genuine multi-support generic Hall/PBW corrections, not a
field artifact.  It refutes the proposed blanket condition that AIRT heart
straightening is monomial.

This is not a target counterexample.  The durable certificate cited above
checks PDS = quotient deletion statewise for all 1,536 masks, and quotient
deletion = raw right by the Boolean Hall criterion.  Multi-term support is
therefore compatible with the desired equality; the missing mechanism must
control the collection of supports jointly.

## 6. Verdict for the trace-sorting campaign

The strongest safe Cauchon statement is

```text
good-order prefix + raw right        => PDS,
good-order prefix + plane-support completeness => raw right = PDS.
```

Monomial LS is a convenient sufficient form of plane-support completeness,
not a necessary one.  The diamond refutes universal good-order
heart-realizability, while the five-point example refutes universal
monomiality.  Neither refutes the target equality.

The remaining class-level statement is still the trace--sorting circuit
lemma from `2026-07-12-1425-codex-hom-forward-root-word-theorem.md`: for a
Hom-forward heart word, every individual Hall-support clause must be
equivalent, collectively, to the suffix-descent/PDS closure.  Cauchon
deletion supplies no raw-coordinate replacement for that statement.

## Proposed ledger changes

- Add `proved/agent`: for a prefix of a Lusztig-good-order word, every raw
  PBW coordinate right-ideal diagram is positive/PDS.
- Add `proved/agent`: plane-support completeness implies equality; in
  particular equality holds when every relevant nonzero LS correction is a
  single monomial.
- Add `verified-computationally`: the four-point diamond has six
  Hom-compatible `D4` words, each statewise `raw right = PDS` on 168 masks,
  while the displayed word `23421432342` is not commutation-equivalent to a
  prefix of any Lusztig good order.
- Add `refuted route`: AIRT/Hom-forward heart words are always good-order
  prefixes, already false for the four-point diamond.
- Add `refuted route`: AIRT/incidence Hall straightening is always monomial,
  by the two explicit `Ext^1` pairs in the five-point incidence algebra.
- Keep the trace--sorting circuit lemma `open`; no heart-realizable raw/PDS
  counterexample was found.
