Date: 2026-07-17T11:21:46+09:00
Agent: codex
Type: theory
Strand: representation-directed Coxeter sorting
Related strands: Hom--Schur criterion, Tits roots, ORT subword sliding

# A nonhereditary representation-directed closure pair is exactly one Coxeter sorting model

## Outcome

The unique genuinely binomial five-simple, fifteen-indecomposable algebra from
claim 86 has a complete Coxeter sorting-order model.  This is not just a match
of the two rank polynomials.

After an explicit integral change from its symmetrized Tits form to a `D5`
simple-root basis:

1. its fifteen indecomposable dimension vectors are exactly the inversion set
   of a length-fifteen element `w_A in W(D5)`;
2. the root sequences of the adapted reduced expressions of `w_A` are exactly
   the linear extensions of the nonzero-Hom order on `ind A`;
3. complements of leftmost reduced subwords are exactly the quotient-closed
   subsets of `ind A`;
4. complements of rightmost reduced subwords are exactly the submodule-closed
   subsets.

Thus, on this genuinely nonhereditary and genuinely binomial control, the
graded OP bijection is explicit: take the Weyl element represented by the
leftmost deleted subword and slide it to its rightmost embedding in the same
ambient reduced word.  Cardinality is preserved because both embeddings are
reduced expressions of the same element.

This is the first evidence in the record that the hereditary ORT mechanism
extends literally, rather than metaphorically, beyond hereditary algebras.
It replaces the provisional mesh-groupoid language by an ordinary finite Weyl
group in a control where the original quiver and relations do not display that
Weyl group directly.

## 1. The algebra and its roots

The presentation is

```text
0 -> 1 <- 2 <- 3 -> 0 <- 4,

(3->0->1)=(3->2->1),       (4->0->1)=0.
```

In the original simple coordinates `0,1,2,3,4`, twice its Tits form is

```text
B = [ 2 -1  0 -1 -1
     -1  2 -1  1  1
      0 -1  2 -1  0
     -1  1 -1  2  0
     -1  1  0  0  2 ].
```

The fifteen nonnegative roots `x` with `x^T B x=2` are the dimension vectors
of all indecomposable modules, by the already proved classification.  The new
certificate enumerates all forty roots of this positive-definite form,
constructs an integral simple-root basis with Cartan matrix of type `D5`, and
exhausts all `1920` Weyl-group elements and all Weyl chambers in which the
fifteen module roots are positive.

Exactly two chamber-element pairs make the module roots an inversion set.  In
each case the element has length `15` and `31,376` reduced expressions.  The
projective/injective coatom boundary eliminates one chamber completely.  In
the other chamber `582` expressions have the correct first-occurrence
projective roots and last-occurrence injective roots.

## 2. Exact family identification

The symbolic thin-module Hom calculation reconstructs all subsets, not only
their profile:

```text
|L_Q(A)|=840=|L_S(A)|.
```

For each of the `582` boundary-adapted reduced expressions, the script forms
the lexicographically leftmost and rightmost reduced subword for every element
of the Bruhat interval `[e,w_A]`.  Exactly `492` expressions satisfy

```text
L_Q(A)
 = { complement of leftmost(v) : v <= w_A },

L_S(A)
 = { complement of rightmost(v) : v <= w_A }.          (1)
```

Independently, the nonzero-Hom DAG has exactly `492` linear extensions.  The
sets of root orders coincide exactly: every Hom-compatible order gives `(1)`,
and no other tested reduced-expression order gives `(1)`.

One canonical model uses

```text
word = 3 2 4 3 2 1 4 5 3 2 1 4 3 2 4,

module-root indices
 = 4,5,12,13,6,7,2,14,10,11,3,8,9,1,0,
```

where module indices are the lexicographic order of the fifteen binary
dimension vectors listed in the data certificate.  This root order is convex:
whenever roots `alpha,beta,alpha+beta` all occur and `alpha<beta`, the sum lies
strictly between them.  It is also Hom-compatible, and on its upper triangle

```text
dim Hom_A(X_i,X_j)=<dim X_i,dim X_j>_A.                 (2)
```

The Bruhat interval's deleted-length profile is

```text
[1,5,14,30,53,80,105,121,123,110,86,58,33,15,5,1],
```

which is the reverse of claim 86's kept-set profile, exactly as required by
the ORT convention `|kept|=15-length`.

## 3. Certificate

The permanent triplet is

```text
experiments/op-invariance/representation_directed_d5_bruhat_control.py
data/op-invariance/representation_directed_d5_bruhat_control.json
results/op-invariance/representation_directed_d5_bruhat_control.md
```

with command

```text
bash tools/uv-run python experiments/op-invariance/representation_directed_d5_bruhat_control.py
```

It verifies the Tits roots, integral `D5` basis, Weyl-group order and longest
length, inversion sets, every reduced expression of the two candidate
elements, all `2^15` quotient/submodule closure states, every leftmost and
rightmost subword family, the Hom linear extensions, convexity, and `(2)`.
The exact set of `492` models is fingerprinted in the data file.

## 4. Literature placement and the new proof target

ORT's theorem identifies quotient-closed subcategories of a hereditary
preprojective component with complements of leftmost reduced subwords; see
`references/items/papers/oppermann-reiten-thomas-quotient-closed-subcategories-of-quiver-representations/source/arxiv_2014-01-10.tex`
lines 453--500 for the explicit correspondence.  Its proof uses
preprojective-algebra ideals, so it does not itself cover the present algebra.

Armstrong's sorting order starts from an arbitrary Coxeter word `omega` and
takes the lexicographically first reduced subword for every element occurring
in `omega`; these supports form a supersolvable antimatroid.  See
`references/items/papers/armstrong-the-sorting-order-on-a-coxeter-group/source/sorting_JCTA.tex`
lines 56--81.  ORT explicitly identifies its hereditary closure system with
this sorting antimatroid at lines 3376--3400 of the source above.

The useful new conjecture is therefore precise.

> **Representation-directed sorting conjecture.**  For a representation-
> directed algebra over an algebraically closed field, there is a Coxeter
> system, an element `w_A`, and a reduced expression whose root sequence is
> any Hom-compatible order of `ind A`, such that the two closure systems are
> the left and right sorting antimatroids in `(1)`.

Three lemmas would prove graded OP in this scope:

1. **Inversion-set lemma.**  The nonnegative Tits roots realized by
   indecomposables are the inversion set of a finite-length Weyl/Coxeter
   element after an admissible root-basis change.
2. **Hom-reflection-order lemma.**  Every Hom-compatible order of the roots is
   a convex reflection order, hence the root sequence of a reduced expression
   of that element.
3. **Sorting-closure lemma.**  In such an order, quotient closure is the left
   sorting antimatroid and submodule closure is the right sorting antimatroid.

Lemma 3 is the load-bearing step.  Root/profile coincidence alone would not
be enough: an arbitrary reduced expression in the first valid chamber failed
the closure-family comparison, and `90` of the `582` boundary-adapted words
also failed.  Hom compatibility is exactly what removes those false models.

For positive-definite Tits forms, the inversion-set and reflection-order
lemmas now look approachable through Gabrielov root-basis transformations and
standardness.  For merely weakly positive forms, an ordinary finite Weyl group
may not suffice; the later extension may require the Weyl groupoid of the unit
form.  This distinction should be settled before claiming the route handles
every representation-directed algebra.

## 5. Route decision

This result changes the recommended primary route.  The canonical Shapley
current remains a useful weak-OP boundary discriminator, but an unspecified
branch decomposition can be OP-equivalent.  The sorting model instead gives a
state-level, graded, configuration-dependent bijection and already works on a
nonhereditary binomial algebra.  The next proof effort should attack the three
lemmas above, beginning with the positive-definite Tits-form stratum and with
the sorting-closure lemma on a single Hom-compatible root order.

No general weak OP or graded OP theorem is claimed in this note.

## Proposed ledger changes

- Record the exact nonhereditary `D5` sorting-order model and its `492=492`
  identification with Hom-order linear extensions as verified computationally.
- Promote the representation-directed sorting conjecture, with the three
  stated lemmas, as the leading graded mechanism; it strictly subsumes the
  hereditary leftmost/rightmost subword slide and has passed a genuinely
  binomial nonhereditary control.
- Retain the warning that inversion-set or profile coincidence alone is
  insufficient; the Hom-compatible reflection order is load-bearing.
- Keep representation-directed graded OP and weak OP open.
