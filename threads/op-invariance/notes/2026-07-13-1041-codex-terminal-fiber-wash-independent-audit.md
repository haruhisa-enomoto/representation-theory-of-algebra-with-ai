Date: 2026-07-13 10:41 JST
Agent: codex
Type: proof

# Independent audit: the terminal full-fiber wash and mixed-arm two-walk extension pass

## Verdict

I independently audited
`2026-07-13-1032-codex-full-terminal-fiber-wash-and-mixed-arm-op.md`,
including the orientation identification of the preprojective algebra, the
same-`w` ORT convention, detection of summands supported on the terminal
subpath, the grading, the two-walk Gluing Lemma, the opposite algebra, and
the claim of new coverage.

The proof passes.  In fact, the load-bearing summand statement has a shorter
split-map proof which does not require type-A interval decompositions.  The
Gluing Lemma is also independently reproved below for this exact two-walk
class, so the new theorem is not conditional on merely trusting ledger row 8.
The only external proved input after these two checks is the already audited
equioriented reference formula (Q-transfer and S-side socle-poset proof) in
`2026-07-13-1001-codex-graded-two-walk-scope-audit-and-socle-repair.md`.

All statements here use an algebraically closed field, the exact Dynkin ORT
scope used by the terminal wash.

## 1. Exact orientation change for the preprojective algebra

It is useful to make the sign in the standard orientation-independence
argument explicit.  Suppose an arrow `a:i->j` of `Q` is reversed in `Q'`;
write the chosen `Q'` arrow as `b:j->i`.  On doubled quivers define

```text
b  |-> a*,             b* |-> -a,
```

and use the identity on the two arrows over every edge which was not
reversed.  Then

```text
b b* - b* b |-> a*(-a)-(-a)a* = aa* - a*a.
```

Thus this gives an idempotent-preserving isomorphism
`Pi_(Q') -> Pi_Q`; in characteristic two the same formula is harmless.
For several reversed edges, take the product of these independent arrow
changes.  If no edge internal to `J` or on the boundary of `J` is reversed,
the isomorphism is literally the identity on all doubled arrows over those
edges.

Since `I_i=Pi(1-e_i)Pi`, the isomorphism preserves every `I_i` and hence the
oppositely ordered product `I_w` used by ORT.  Therefore, after this
identification, there is one common right `Pi`-module `I_w`, and its
restrictions to `Q` and `Q'` have identical vertex spaces and arrow maps on
`J` and on every edge incident with `J`.

## 2. Supported summands are detected by split maps

Let `N` be any module supported on `J`, extended by zero outside `J`.  Then

```text
N is a summand of (I_w)|_(kQ)
```

if and only if there are `kQ`-maps

```text
N --i--> (I_w)|_(kQ) --p--> N,       p i = 1_N.       (2.1)
```

For every vertex outside `J`, the component of `i` or `p` which has source
or target `N` is zero.  Hence the morphism equations on an arrow whose two
ends are outside `J` are automatic.  The only nontrivial equations are on
arrows internal to `J` and arrows incident with `J`, and those arrows and
their maps are identical for `Q` and `Q'` by Section 1.  Consequently the
same component maps `i,p` satisfy (2.1) for `Q` if and only if they satisfy
it for `Q'`.

It follows, for every indecomposable `N` on `J`, that

```text
N in C_Q(I_w)  iff  N in C_(Q')(I_w).                (2.2)
```

This proves the pointwise full-restriction identity directly.  It also
validates the `J^+`/Krull--Schmidt proof in the 10:32 note: in type A, a
global interval which meets `J` but is not supported in `J` contains the
unique boundary vertex, and its restriction to `J^+` remains an
indecomposable interval containing that vertex.  Thus no summand avoiding
the boundary can be created by restricting a crossing interval.  The
split-map proof shows that terminality and the interval classification are
more than are needed for (2.2); agreement on all edges incident with `J` is
the intrinsic hypothesis.

ORT Theorem 2.3 identifies the category indexed by `w` with
`C_Q(I_w)`.  This is the same `w`, not `w^{-1}` or `ww_0`: the leftmost word
removes `ell(w)` modules from the projective/AR reading, as stated in ORT
Theorem 2.2.  For type `A_n`, therefore,

```text
|C_w(Q)| = n(n+1)/2 - ell(w) = |C_w(Q')|.            (2.3)
```

The bijections `w |-> C_w(Q)` and `w |-> C_w(Q')`, together with (2.2) and
(2.3), match the labels in each exact restriction fiber without changing
the exponent `|C|-|E|`.  This proves the graded full-fiber wash, not merely
an equality of total hereditary profiles or of a marked marginal.

## 3. Independent specialized proof of the Gluing Lemma

Consider the mixed-arm algebra of the 10:32 note.  Its two maximal strings
`W_1,W_2` are type-A lines and their common indecomposables are exactly the
intervals on the overlap `J`.  Every indecomposable of the algebra is an
interval on at least one of these two strings.

First, if `C` is quotient-closed in the algebra, then
`C_i=C intersect ind(W_i)` is quotient-closed in the hereditary line
`W_i`: the line representations form a full subcategory here, so a line
epimorphism from a sum of members of `C_i` is also an epimorphism in the
ambient algebra.

Conversely, take quotient-closed line systems `C_1,C_2` which agree on `J`,
and put `C=C_1 union C_2`.  Let an indecomposable `Y` on `W_1` be generated
by a finite sum of members of `C`.  For a component map

```text
f:M -> Y,             M in C_2,
```

with `M` on the other line, `im f` is supported on `W_1 intersect W_2=J`.
It is a quotient of `M`; after decomposing it into overlap intervals, all
its indecomposable summands lie in `C_2`, hence in `C_1` by agreement.
Thus every cross-line component map factors through an object of
`add C_1`.  Replacing all cross-line components in the generating map this
way shows that `Y` is already generated by `add C_1`, so `Y in C_1`.
The same argument with the lines interchanged handles targets on `W_2`.
This proves that `C` is closed under quotients of **direct sums**, not only
under quotients of one interval.

Restriction and union are inverse, establishing the exact fiber product

```text
L_Q(A) = L_Q(W_1) times_(L_Q(J)) L_Q(W_2).           (3.1)
```

If `G_i(E;q)=sum q^(|C_i|-|E|)` is the normalized line fiber, then (3.1)
gives

```text
R_Q(A;q)=sum_E q^|E| G_1(E;q)G_2(E;q).              (3.2)
```

This independently verifies the restriction-closure, cross-walk trace,
maximal-walk, direct-sum, and grading points used from ledger row 8.  The
same proof applies verbatim to `A^op`.

## 4. Transport to the algebra and its opposite

On the original algebra, apply the terminal wash to `W_1` and `W_2`
separately, always fixing the uniform overlap and the attachment arrow.
It replaces only the internal exterior-arm arrows, and it preserves every
normalized fiber `G_i(E;q)`.  Equation (3.2) therefore identifies its
Q-profile with that of the equioriented reference algebra.

For `A^op`, the overlap and both attachment arrows reverse.  They must not
be compared with the original reference orientation.  Instead, hold those
reversed local arrows fixed and wash only the reversed internal arm arrows.
This identifies the two fibers with the two line fibers of the literal
reference opposite `A_(k,e,m)^op`.  Hence

```text
R_Q(A;q)    = R_Q(A_(k,e,m);q),
R_Q(A^op;q) = R_Q(A_(k,e,m)^op;q)=R_S(A_(k,e,m);q).  (4.1)
```

The audited Q-transfer and the independent simple-socle embedding-poset
calculation for the reference algebra give the same factorial ratio on the
two terms in (4.1).  Thus the conclusion of the 10:32 note is valid:

```text
R_Q(A;q)=R_S(A;q)
 = [e+k+1]!_q [e+m+1]!_q / [e+1]!_q.                (4.2)
```

No false isomorphism `A_(k,e,m)^op ~= A_(m,e,k)` is used.

## 5. Scope audit

The theorem contains genuinely new logical coverage, although some of its
special orientations were already covered.  Choose `e>=3` and an internal
arm orientation with an interior source, for example

```text
y_3 <- y_2 -> y_1 -> z_1 <- z_2 <- z_3,
                         z_1 -> w_1.
```

Then `A` has indegree two at `z_1`, while `A^op` has indegree two at `y_2`,
so neither side lies in the in-degree-one theorem.  The surviving path
`z_2->z_1->w_1` violates branch separation, and an overlap with `e>=3`
contains at least two arrows, outside the exactly-one-shared-arrow theorem.
Taking, for example, all three underlying arm lengths at least three also
makes the underlying trivalent tree non-Dynkin, so this is not merely a
quotient of a Dynkin path algebra.  The new class remains far short of all
string algebras: a mixed-sense overlap and higher/crossed thread nerves are
not covered.

## Proposed ledger changes

None without owner instruction.  This note supports recording the terminal
full-fiber wash and the uniform-overlap, arbitrary-internal-arm graded-OP
class as `proved/agent`, citing the ORT TeX, the equioriented audit, the
10:32 proof, and this independent audit.
