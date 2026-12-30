Date: 2026-07-16T06:54:30+09:00
Agent: codex
Type: proof
Campaign: representation-directed-op-algebraically-closed
Strand: realizable-first-contact
Related strands: Tits-roots, low-size-sieve, counterexample-search

# Graded OP for representation-directed algebras with eleven indecomposables

## Outcome

> **Theorem.** Let `k` be algebraically closed and let `A` be a basic
> representation-directed finite-dimensional `k`-algebra with exactly eleven
> isomorphism classes of indecomposable modules.  Then
>
> ```text
> R_Q(A;q)=R_S(A;q).
> ```

Combined with the campaign sieve, graded OP now holds for every
representation-directed algebra with at most eleven indecomposables.  Thus a
representation-directed counterexample has at least twelve indecomposables.

The proof is not a census.  It uses the dimension-vector/Tits-root theorem for
representation-directed algebras, an elementary count of arrow and
same-handed-wedge modules, and the already proved Dynkin-quotient and
radical-square-zero OP theorems.  At four simples the only non-Dynkin survivor
is the commutative diamond.

## 1. Three elementary restrictions

Assume first that `A` is connected.  Let `r` be the number of simple modules,
let `Q` be the ordinary quiver, and let `m` be its number of arrows.

We use the checked theorem of Bongartz as quoted in Peter Dräxler,
*Representation-Directed Diamonds*, LMS J. Comput. Math. **4** (2001),
14--21: for a representation-directed algebra over an algebraically closed
field, dimension vector is a bijection between indecomposable modules and the
nonnegative `1`-roots of the Tits form.  A permanent check is in

```text
references/derived/text/draexler-representation-directed-diamonds.txt,
lines 77--101.
```

We need the following consequences.

### Lemma 1.1 (simple triangular quiver)

The quiver `Q` is acyclic and has no parallel arrows.  Moreover its underlying
undirected graph is triangle-free.

### Proof

An oriented cycle of arrows gives a cycle of nonzero nonisomorphisms between
indecomposable projectives, contrary to representation-directedness.  Two
parallel arrows give the two-arrow Kronecker category on the corresponding
two-vertex support, contrary to representation-finiteness.

Suppose the underlying graph contains a triangle.  Its acyclic orientation has
a source and a sink.  On the three vertices, take first the thin module whose
two nonzero arrow maps are the two arrows out of the source, and then the thin
module whose two nonzero maps are the two arrows into the sink.  Set the third
arrow and every arrow outside the triangle equal to zero.  Both modules satisfy
all admissible relations: every path of length at least two contains a zero
map.  Their nonzero-arrow graphs are connected, so both are indecomposable.
They are nonisomorphic but have the same dimension vector `(1,1,1)`,
contradicting dimension-vector injectivity.  QED

### Lemma 1.2 (wedge lower bound)

For a vertex `v`, every unordered pair of arrows both entering `v`, or both
leaving `v`, gives an indecomposable thin module on the resulting three-vertex
wedge.  Put

```text
W(Q)=sum_v [ C(indeg(v),2)+C(outdeg(v),2) ].
```

Then all these wedge modules have distinct dimension vectors and

```text
|ind A| >= r+m+W(Q).                                      (1.1)
```

### Proof

For a same-handed pair, put `k` on its three vertices, use the identity on the
two selected arrows, and put every other arrow map equal to zero.  Again every
length-at-least-two relation acts by zero, and the nonzero-arrow graph is
connected.  Thus the module is indecomposable.

The triangle-free conclusion of Lemma 1.1 ensures that two different wedges
cannot have the same three-vertex support.  Their dimension vectors are
therefore distinct.  They are also distinct from the `r` simple modules and
the `m` two-vertex arrow modules, which always exist.  This proves (1.1).
QED

### Lemma 1.3 (a cycle contributes two wedges)

If the underlying graph contains a cycle, then `W(Q)>=2`.

### Proof

Restrict the acyclic orientation to a shortest undirected cycle.  It has a
source and a sink on that cycle.  Each supplies a same-handed wedge.  The
cycle has length at least four by Lemma 1.1, so the two wedge supports are
distinct.  QED

Since `Q` is connected, `m>=r-1`.  Even without wedges,

```text
11=|ind A| >= r+m >= 2r-1,
```

so `r<=6`.

## 2. Six and five simples

### Six simples

Here `m>=5`, while (1.1) and `|ind A|=11` force

```text
m=5,                    W(Q)=0.                          (2.1)
```

Thus the underlying graph is a tree.  The equality `W=0` says that every
vertex has at most one incoming and at most one outgoing arrow, so its total
degree is at most two.  Connectedness makes the graph a path, and the
one-in/one-out condition at every internal vertex makes the orientation
linear.

Every consecutive length-two path must be zero in `A`; otherwise the thin
module on that path is a twelfth indecomposable.  Hence

```text
A ~= k A_6 / rad^2.
```

This is radical-square-zero (and Nakayama), so graded OP follows from the
proved radical-square-zero theorem.

### Five simples

If `m>=5`, Lemma 1.3 gives

```text
|ind A| >= 5+5+2=12,
```

a contradiction.  Hence `m=4` and the underlying graph is a tree.  The three
tree types on five vertices are `A_5`, `D_5`, and the four-arm star
`K_(1,4)`.

For `A_5` and `D_5`, graded OP follows from the Dynkin-quotient theorem for
arbitrary ideals.

For the star, let `p` arms enter the center and `4-p` leave.  Then

```text
W=C(p,2)+C(4-p,2).
```

The bound `5+4+W<=11` forces `p=2` and `W=2`.  These two wedges exhaust the
two indecomposables available beyond the simple and arrow modules.  Therefore
every one of the four composable in-arm/out-arm length-two paths is zero;
otherwise its thin path module would be an additional indecomposable.  Thus
`rad^2 A=0`, and the radical-square-zero theorem gives graded OP.

## 3. Four simples

If `m=3`, the underlying tree is `A_4` or `D_4`; the Dynkin-quotient theorem
applies.  Lemma 1.1 makes the graph triangle-free, so on four vertices one has
`m<=4`.  It remains to consider `m=4`, when the graph is the four-cycle.

An acyclic orientation of the four-cycle has either two sources and two sinks,
giving `W=4`, or one source and one sink, giving `W=2`.  The first case violates
`4+4+W<=11`.  In the second case the source and sink are either opposite or
adjacent.

### Opposite source and sink

The quiver is the diamond with two length-two paths `p,q` from the source to
the sink.  Since the unbound four-cycle is hereditary of affine type, the
admissible ideal `I` is nonzero.  Here `rad^3 kQ=0`, so `I` is a nonzero
subspace of `span_k{p,q}`.

- If `I=span{p,q}`, the Tits form has relation coefficient two between the
  source and sink.  Its nonnegative `1`-roots are the ten roots of the list in
  section 3 of
  `2026-07-16-064726-codex-faithful-diamond-first-contact-and-tits-screen.md`
  with `(1,1,1,1)` deleted.  Hence `|ind A|=10`, not eleven.
- If `I=span{alpha p+beta q}` and exactly one of `alpha,beta` is zero, there
  are two nonisomorphic sincere thin modules of dimension `(1,1,1,1)`: keep
  the unbound arm nonzero and kill either the first or the second arrow on the
  zero arm.  Both nonzero-arrow graphs are connected.  This contradicts
  dimension-vector injectivity.
- Therefore `alpha beta !=0`.  Rescaling an arrow gives `p=q`, so `A` is the
  commutative-diamond incidence algebra.  It is self-opposite and satisfies
  graded OP.

### Adjacent source and sink

Write the quiver as a direct arrow from `s` to `t` together with a length-three
path

```text
s -> a -> b -> t.
```

The only possible minimal relations not parallel to the direct arrow kill the
first or the second length-two subpath.

- With no relation, the hereditary four-cycle is representation-infinite.
- A minimal length-three relation from `s` to `t` is impossible: the
  two-vertex arrow module on `{s,t}` then has Tits value `2`, contradicting
  the dimension-vector theorem.
- If exactly one length-two subpath is killed, killing either of its two arrow
  maps gives two nonisomorphic connected sincere thin modules with dimension
  `(1,1,1,1)`, again contradicting dimension-vector injectivity.
- If both length-two subpaths are killed, the source-wedge module (or dually
  the sink-wedge module) has Tits value `2`, although it is indecomposable,
  the same contradiction.

Thus the adjacent case cannot be representation-directed.  The four-simple
classification is complete.

## 4. Three or fewer simples, and disconnected algebras

For `r<=3`, Lemma 1.1 forces the connected ordinary graph to be a Dynkin tree
of type `A_r`.  The Dynkin-quotient theorem gives graded OP for every ideal.

Finally suppose `A=A_1 x ... x A_c` is disconnected.  The indecomposable
counts add, and the quotient/submodule closure polynomials multiply:

```text
R_Q(A;q)=product_i R_Q(A_i;q),
R_S(A;q)=product_i R_S(A_i;q).
```

If the total count is eleven and `c>1`, every connected component has at most
ten indecomposables.  The previously proved general `n<=10` theorem applies
to each component, hence to their product.

This proves the theorem.

## 5. Adversarial checklist

- The field is algebraically closed exactly where dimension-vector
  injectivity and the Tits-root bijection are used.
- The proof counts actual modules (simples, arrow modules, wedge modules), not
  vertices of a synthetic translation quiver.
- Every wedge module satisfies arbitrary admissible relations because all
  products of two nonzero arrow maps vanish.
- Thin length-two path modules are used only in a tree, where no competing
  parallel path can occur in a relation.
- The commutative-square relation cases exhaust homogeneous admissible ideals
  because all nontrivial paths have the displayed common endpoints.
- Finite-field scratch candidates and their positive profiles are not used.
- The theorem proves only the `n=11` layer.  It does not supply an induction
  for arbitrary `n`.

## Proposed ledger changes

1. Add at `proved/agent`: every representation-directed algebra over an
   algebraically closed field with `|ind A|<=11` satisfies graded OP.
2. Refine the first-counterexample floor from `n>=11` to `n>=12` for the
   representation-directed campaign.  Retain the earlier requirement of at
   least three decomposable almost-split middles.
3. Record the structural `n=11` classification used here: connected survivors
   are Dynkin-quiver quotients, radical-square-zero `A_6`/balanced four-arm
   star cases, or the commutative diamond.
4. Keep all `n>=12` cases open; the argument is a saturated first-contact
   theorem, not campaign completion.
