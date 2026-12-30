Date: 2026-07-17T16:36:58+09:00
Agent: codex
Type: proof
Strand: Coxeter/mesh injectivity

# Interval-word reducedness is equivalent to mesh positivity

## Outcome

The converse to
`2026-07-17-162632-interval-alternating-mesh-positivity-theorem.md` also
holds.

> **Theorem.**  Let `Q` be an interval-alternating word in a finite
> simply-laced Coxeter graph, and let `K_Q(t)` be its graded local word-mesh
> matrix.  The following are equivalent:
>
> ```text
> (i)   Q is Coxeter-reduced;
> (ii)  K_Q(1)^(-1) is entrywise nonnegative;
> (iii) K_Q(t)^(-1) is coefficientwise nonnegative.
> ```

Moreover, if `Q` is not reduced and `q` is its first cancellation position,
then the column `q` of `K_Q(1)^(-1)` has a negative entry in a row which is
the first occurrence of its letter.  Thus nonreducedness has a canonical
negative projective-boundary witness at the first bad prefix.

The implications `(i)=>(iii)=>(ii)` are the previous theorem and evaluation
at `t=1`.  The new content is `(ii)=>(i)`.

## 1. The first-cancellation column

Suppose that `q` is the first position at which reducedness fails.  Write
`R=(i_1,...,i_(q-1))`.  Then `R` is reduced.  Put

```text
beta_r = s_(i_1)...s_(i_(r-1))(alpha_(i_r))       (r<q).
```

All these inversion roots are positive.  The cancellation root

```text
beta_q=s_(i_1)...s_(i_(q-1))(alpha_(i_q))
```

is a negative real root.

The letter `i=i_q` has occurred before.  Indeed, if it had not, the prefix
element would lie in the standard parabolic omitting `i`; its action on
`alpha_i` preserves the coefficient of `alpha_i`, which is one.  The real
root `beta_q` would then be positive, a contradiction.  Let `p` be the
preceding occurrence of `i`, and let `A` be the local mesh middle between
`p,q`.  Interval alternation means that `A` consists of all intervening
neighbor occurrences, with at most one occurrence of each neighbor.  The
inversion-root telescope from the previous note gives

```text
beta_q = sum_(a in A) beta_a - beta_p.                       (1.1)
```

Write

```text
K_Q(1) = [ K_R  k ],       k=e_p-sum_(a in A)e_a,
           [  0   1 ]
G_R=K_R^(-1).
```

The part of the new inverse column above its diagonal is therefore

```text
h = -G_R k
  = G_R(sum_(a in A)e_a-e_p),                               (1.2)
```

or equivalently

```text
K_R h = sum_(a in A)e_a-e_p.                                (1.3)
```

## 2. Pairing against the projective-boundary defect

For `r<q`, put `l_r=ht(beta_r)>0` and regard `l` as a row vector.  Define

```text
b^T = l^T K_R.                                               (2.1)
```

The root calculations in the previous note give the exact signs of `b`:

- at a repeated occurrence, the inversion-root mesh identity makes the
  corresponding entry of `b` zero;
- at a first occurrence of a letter, the entry is the height of

  ```text
  alpha_i + sum_(earlier nonlast neighbor occurrences r) beta_r,
  ```

  and hence is strictly positive.

Consequently `b>=0`, and its support is exactly the first/projective
occurrences of `R`.

Pair (1.3) with `l`.  Using (1.1) gives

```text
b^T h
 = l^T K_R h
 = sum_(a in A) ht(beta_a)-ht(beta_p)
 = ht(beta_q)
 < 0.                                                        (2.2)
```

Since `b` is nonnegative, (2.2) is impossible if `h` is nonnegative.  More
precisely, because `b` is supported on the first occurrences, some
first-occurrence row of `h` is negative.  This proves that the leading
principal inverse at the first bad prefix has a negative entry.

Appending further positions to an upper unitriangular matrix does not change
the inverse of its leading principal block.  Hence the negative entry remains
in `K_Q(1)^(-1)` for the full word.  This proves `(ii)=>(i)` and the stated
witness refinement.  It also shows directly that a nonreduced word has a
negative coefficient somewhere in the graded inverse, since an entry whose
value at `t=1` is negative cannot have all coefficients nonnegative.

## 3. Consequences for the directed OP route

For a selected set `D` in a finite full interval translation subquiver, let
`Q_D^split` be the split-component word of
`2026-07-17-160743-split-orbit-reduction-interval-alternating-frontier.md`.
That note proves

```text
K(Q_D^split)=K_DD
```

and that `Q_D^split` is interval-alternating.  The present equivalence gives
the exact characterization

```text
K_DD^(-1) >= 0
  <=> Q_D^split is Coxeter-reduced.                           (3.1)
```

Thus the inverse-positive family `F` is not merely known to contain every
selection whose old orbit word is reduced: it is precisely the reduced-word
family for the actual split component graph.

This has the following honest effect on the gamma endgame.

1. `gamma1` is closed, in its coefficientwise graded form.
2. The proved collapse theorem G4.7 in the parallel route reduces
   `gamma2`-backward to nonnegativity of first rows for reduced embeddings.
   The graded theorem supplies the stronger all-row statement directly, so
   the ladder residue used to attack both statements is no longer needed.
3. The converse does not by itself replace `gamma2`-forward or `gamma3`:
   those compare the original orbit-label word and unused-position matrix
   `N_D`, whereas (3.1) detects reducedness after splitting orbit components.
   It does, however, isolate every `D in F` with a nonreduced old word as a
   pure folding phenomenon: its split word is reduced and loses length only
   after the split labels are identified in the old Coxeter graph.  The
   existing independent proofs of `gamma2`-forward and `gamma3` may therefore
   be retained without the W0 ladder machinery.

Subject to the already stated hypotheses and source pin in the parallel
dictionary package, the previous conditional OP endgame now has all of its
mesh-positivity and `gamma2`-backward input; only the separately audited
word/dictionary and realizability inputs should be used to claim the final
representation-directed OP theorem.

## Proposed ledger changes

- Strengthen the interval-alternating mesh theorem to the equivalence
  `Q reduced <=> K_Q(1)^(-1)>=0 <=> K_Q(t)^(-1)` coefficientwise
  nonnegative.
- Record the first-cancellation certificate: a nonreduced interval word has
  a negative inverse entry from a first/projective occurrence to its first
  cancellation position.
- Record the split-word characterization
  `D in F <=> Q_D^split reduced`, and close the W0 ladder residue for
  `gamma1` and, through the independently proved G4.7 collapse, for
  `gamma2`-backward.
