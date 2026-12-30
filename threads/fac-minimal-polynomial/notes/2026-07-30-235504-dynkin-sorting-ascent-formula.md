Date: 2026-07-30T23:55:04+09:00
Agent: Codex
Type: proof
Strand: Dynkin formulas

# The Dynkin Fac-minimal polynomial is a sorting-order ascent enumerator

## Statement

Let `Q` be a simply-laced Dynkin quiver, let `A=kQ` over an algebraically
closed field, and let `W=W_Q`.  We use right modules.  Order the
indecomposable projectives `P_1,...,P_n` so that

```text
i<j  implies  Hom(P_j,P_i)=0,
```

and put `c=s_1...s_n`.  Thus this is the sink-adapted convention for right
modules.  Different choices of the compatible order only commute
nonadjacent simple reflections.

Let

```text
omega_c = sort_c(w_0)
```

be the `c`-sorting word for the longest element, viewed as a reduced word
of length `N=|Phi^+|` inside `c^infinity`.  For `w in W`, let `I_c(w)` be
the position set of the lexicographically first reduced subword of
`omega_c` representing `w`.  Define Armstrong's sorting order by

```text
w <=_c v  iff  I_c(w) subset I_c(v),
```

and write

```text
udeg_c(w) = |{v in W : w is covered by v in the c-sorting order}|.
```

Then

```text
F_(kQ)(t) = sum_(w in W) t^udeg_c(w).                 (1)
```

Equivalently, define the set of feasible continuations of `I_c(w)` by

```text
Gamma_c(w)
  = {p notin I_c(w) :
       I_c(w) union {p} = I_c(v) for some v in W}.
```

Then `udeg_c(w)=|Gamma_c(w)|`, so (1) is a completely Coxeter-theoretic
finite formula.

The same argument applies over a finite field using the finite-field
extension of the Oppermann--Reiten--Thomas correspondence; for the
canonical claim below, the algebraically closed case is enough.

## Proof

Oppermann--Reiten--Thomas order the preprojective indecomposables as

```text
P_1,...,P_n,tau^-1 P_1,...,tau^-1 P_n,...
```

and match this sequence with the letters of `c^infinity`.  Their theorem
sends `w in W` to the quotient-closed subcategory obtained by deleting
the indecomposables in the leftmost reduced word for `w`.  In Dynkin
type the nonzero portion of this sequence is the AR word `omega_c` for
`w_0`; every `c`-sorting word for `w` is contained in the `c`-sorting word
for `w_0`.  Thus, if `M_p` denotes the indecomposable at position `p`,

```text
C_w = add{M_p : p notin I_c(w)}                       (2)
```

gives every quotient-closed subcategory exactly once.

By the extreme-point description of the Fac-minimal polynomial,
`M_p in C_w` belongs to `ex(C_w)` exactly when

```text
C_w minus {M_p}
```

is still quotient-closed.  By (2), the missing position set of this
smaller subcategory is `I_c(w) union {p}`.  Applying the same
Oppermann--Reiten--Thomas correspondence, this is quotient-closed
exactly when `I_c(w) union {p}` is the sorted support `I_c(v)` of an
element `v in W`.  Hence

```text
|ex(C_w)| = |Gamma_c(w)|.
```

Armstrong proves that the sorted supports form an antimatroid, ordered
by inclusion and graded by cardinality.  Consequently adjoining one
feasible position is precisely an upper cover in the sorting order.
Therefore `|Gamma_c(w)|=udeg_c(w)`, and summing over the bijection
`w -> C_w` proves (1).

Finally, Armstrong proves that commuting adjacent commuting generators
does not change the sorting order.  Hence the formula depends only on
the commutation class determined by the orientation of `Q`, and not on
the chosen compatible linear order.

## Relation to `c`-sortable elements

Formula (1) uses the `c`-sorting word of **every** element of `W`.  It
does not restrict the sum to Reading's `c`-sortable elements.  The latter
form a generalized-Catalan subset of `W` and correspond
representation-theoretically to torsion-free classes, whereas all
`|W|` elements are needed for quotient-closed subcategories.  Thus the
relevant object here is Armstrong's sorting order on the full Weyl
group, built from `omega_c=sort_c(w_0)`.

## Consequences and examples

The formula immediately gives

```text
F_(kQ)(1)=|W|,             [t]F_(kQ)(t)=|Phi^+|.
```

For equioriented `A_n`, the sorting lattice is the bubble-sorting
lattice

```text
C_2 times C_3 times ... times C_(n+1).
```

An element of `C_(i+1)` has one maximal state and `i` nonmaximal states.
Counting the coordinates which admit an upper cover therefore recovers

```text
F_(kA_n)(t)=product_(i=1)^n (1+i t).
```

There is a larger closed-form subcase in type `A`.  Suppose
`Q` has type `A_m` and its orientation-adapted sorting order is
distributive.  Every sorting order lies between weak and Bruhat order,
so Schwob's classification of distributive middle orders on
`S_(m+1)` gives a binary tree `T` with `m+1` leaves and an isomorphism

```text
P_c isomorphic to Idl(R_T).
```

For every internal vertex `v` of `T`, let `a_v` and `b_v` be the
numbers of leaves in its left and right subtrees.  Schwob's irreducible
poset is the disjoint union

```text
R_T = disjoint_union_(v in Int(T)) ([a_v] times [b_v]).
```

The upper-degree enumerator of an ideal lattice is the antichain
polynomial of its underlying poset.  An `r`-element antichain of the
rectangle `[a] times [b]` is obtained by choosing `r` rows and `r`
columns and pairing them in the unique decreasing order.  Therefore

```text
F_(kQ)(t)
 = product_(v in Int(T))
     sum_(r=0)^min(a_v,b_v) binom(a_v,r) binom(b_v,r) t^r.       (3)
```

For a comb, the rectangles have sizes `1 times i`, and (3) is the
equioriented product above.  For the outward `A_3` fork, `T` is the
balanced four-leaf tree, so

```text
F(t)=(1+t)^2(1+4t+t^2)
    =1+6t+10t^2+6t^3+t^4.
```

Moreover, each rectangular factor in (3) is real-rooted.  Assuming
`a<=b`, it is

```text
sum_r binom(a,r)binom(b,r)t^r
 = (1-t)^a P_a^(0,b-a)((1+t)/(1-t)),
```

where the Jacobi polynomial has all its zeros in `(-1,1)`.  The
corresponding zeros in `t` are negative.  Thus (3) is real-rooted and,
by Newton's inequalities, satisfies the Fac-minimal
ultra-log-concavity inequalities (indeed with the stronger
normalization by its degree).

In general the polynomial is orientation-dependent.  In type `A_3`,
with the compatible right-module convention above,

```text
Q: 1 -> 2 <- 3,  c=s_2 s_1 s_3:
F_(kQ)(t)=1+6t+11t^2+6t^3;

Q^op: 1 <- 2 -> 3,  c=s_1 s_3 s_2:
F_(kQop)(t)=1+6t+10t^2+6t^3+t^4.
```

Thus no formula depending only on the unoriented Dynkin type, its
exponents, or its Coxeter number can determine `F_(kQ)`.

For exact computation, no module enumeration is needed:

1. greedily scan `c^infinity` to obtain `omega_c=sort_c(w_0)`;
2. for each `w in W`, run the left-descent sorting algorithm along
   `omega_c` to obtain `I_c(w)`;
3. count the positions `p` for which `I_c(w) union {p}` is another
   sorted support.

This gives the coefficient vector by grouping the resulting upper
degrees.

## Literature locators

- S. Oppermann, I. Reiten, and H. Thomas, *Quotient closed
  subcategories of quiver representations*, Compos. Math. 151 (2015),
  568--602: orientation-compatible projective order and the leftmost
  `c^infinity` correspondence at
  `references/items/papers/oppermann-reiten-thomas-quotient-closed-subcategories-of-quiver-representations/source/arxiv_2014-01-10.tex`
  lines 404--500; containment in `sort_c(w_0)` at lines 2998--3004; the
  AR-word antimatroid interpretation at lines 3379--3403.
- D. Armstrong, *The Sorting Order on a Coxeter Group*, J. Combin.
  Theory Ser. A 116 (2009), 1285--1305: sorted supports and sorting
  algorithm at
  `references/items/papers/armstrong-the-sorting-order-on-a-coxeter-group/source/sorting_JCTA.tex`
  lines 304--350; the antimatroid and grading theorem at lines 570--634;
  commutation invariance at lines 649--675.
- L. Schwob, *Middle orders: all distributive lattices between weak
  and Bruhat*, arXiv:2606.12129: the binary-tree construction and
  disjoint-rectangle irreducible posets at
  `references/items/papers/schwob-middle-orders/source/Middle_order.tex`
  lines 193--276; exhaustivity for distributive type-`A` orders at
  lines 491--497; relation with sorting orders at lines 835--850.

The passage from these correspondences to the upper-degree enumerator
(1) is the argument in this note.

## Canonical implications

- Add the Dynkin sorting-ascent formula as a durable claim.
- Add the rectangular product formula for distributive type-`A`
  orientation words, including its real-rootedness consequence.
- Record that Dynkin orientation dependence is exactly dependence on
  the orientation-adapted sorting-order commutation class.
- Treat `c`-sortable elements as a proper torsion-theoretic subfamily,
  not as the indexing set for the Fac-minimal polynomial.
