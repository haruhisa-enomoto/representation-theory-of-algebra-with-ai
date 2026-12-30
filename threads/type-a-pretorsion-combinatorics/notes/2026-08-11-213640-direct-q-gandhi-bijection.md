Date: 2026-08-11T21:36:40+09:00
Agent: codex
Type: theory

# Direct q-Gandhi bijection

## Statement

Let `A_n=k(1->...->n)` over an arbitrary field.  Let `IC_n` be the
intersection-closed families of intervals in `[n]`, equivalently
`L_I(A_n)` by `image-closed:49`.  Let `EF_n` be the pretorsion theories
`(T,F)` whose event statistic `e(T,F)` from claim 1 is zero.

There is an explicit recursively defined bijection

```text
Phi_n: IC_n -> EF_n                                      (GQ-BIJ)
```

such that, for `Phi_n(C)=(T,F)`, one has

```text
|C| = |T intersect F|,
#{a:[a,n] in C} = #{a:M[a,n] in T}.                    (1)
```

Thus the common second-kind q-Gandhi polynomial in claims 1--2 is realized
by a direct statistic-preserving bijection, not only by two recurrence
proofs.  The bijection is field-independent conditional on the proved/agent
alpha/beta pair criterion `pretorsion-partner:46` and interval-image
criterion `image-closed:49`.

The bijection does not generally send an image-closed family to a
pretorsion theory having that family as its middle.  It does, however,
restrict on quotient-closed families to the tautological top-partner section

```text
T |-> (T,mod A_n).                                      (2)
```

## 1. Common labels

For a nonnegative integer `k`, define the label set

```text
L_k={(r,U): 0<=r<=k,
               U subseteq {r+1,...,k,k+1}}.            (3)
```

The last slot `k+1` is the newborn slot.  A label has q-increment `|U|`
and new boundary state

```text
k'=r+|U|.                                               (4)
```

Consequently its weighted succession polynomial is

```text
sum_((r,U) in L_k) q^|U| x^(r+|U|)
 =sum_(r=0)^k x^r(1+qx)^(k-r+1)
 =(1+qx) Delta_q(x^(k+1)).                              (5)
```

Equation (5) is the monomial form of the second-kind q-Gandhi recurrence.
The point of the theorem is that the same individual labels, not just the
same polynomial, act bijectively on both representation-theoretic classes.

## 2. Image-closed transition

Let `C in IC_(n-1)`.  Write its terminal boundary as

```text
A={a_1<...<a_k : [a_i,n-1] in C}
```

and remove that boundary to obtain

```text
D=C minus {[a_i,n-1]:1<=i<=k}.
```

For `(r,U) in L_k`, put

```text
B={a_(r+1),...,a_k},

E={a_1,...,a_r}
  union {a_i : i in U, i<=k}
  union ({n} if k+1 in U).                             (6)
```

Define

```text
C' = D
     union {[b,n-1]:b in B}
     union {[e,n]:e in E}.                             (7)
```

For `n=1`, the middle union in (7) is absent and `A` is empty.

### Validity

The safe-start extension lemma in claim 2 says `A subseteq S(D)`.  Since
`B` is the tail of `A`, it too lies in `S(D)`, so

```text
D_B=D union {[b,n-1]:b in B}
```

is intersection-closed.  If `B` is nonempty, its least element is
`a_(r+1)`.  The safe-set update formula shows that `S(D_B)` contains the
removed prefix `a_1,...,a_r`, every retained element of `B`, and the newborn
start `n`.  If `B` is empty, all of `S(D)` and `n` are safe.  Thus
`E subseteq S(D_B)` in either case, and (7) is intersection-closed.

The old size is `|D|+k`, while the new size is

```text
|D|+(k-r)+(r+|U|)=|C|+|U|.                            (8)
```

The new terminal boundary has size `|E|=r+|U|`, as required by (4).

### Inverse

Given `C' in IC_n`, let `D` contain its intervals ending before `n-1`, let
`B` be the starts of intervals ending at `n-1`, and let `E` be the starts of
intervals ending at `n`.  Put

```text
P=E minus (B union {n}),
A=B union P,
r=|P|.                                                 (9)
```

The safe-set update formula implies that every element of `P` precedes every
element of `B`; hence, when `A={a_1<...<a_k}`, one has
`P={a_1,...,a_r}` and `B={a_(r+1),...,a_k}`.  Recover `U` by selecting the
slots `i>r` for which `a_i in E`, together with slot `k+1` exactly when
`n in E`.  The parent is

```text
D union {[a,n-1]:a in A}.
```

This proves that (7) makes the intersection-closed families into a rooted
generating tree with the label sets (3).

## 3. Event-free pretorsion transition

Let `(T_beta,F_alpha) in EF_(n-1)`.  Its old alive rows are

```text
P={p_1<...<p_k : beta_(p_i)=n-1}.                    (10)
```

Adjoin a newborn potential row in slot `k+1`.  For `(r,U) in L_k`, declare
the surviving slots to be

```text
{1,...,r} union U.                                    (11)
```

Thus an old row `p_i` receives new endpoint `beta_(p_i)=n` precisely when
its slot survives, and otherwise keeps endpoint `n-1`; the newborn row has
`beta_n=n` when slot `k+1` survives and `beta_n=n-1` otherwise.  All other
beta coordinates stay unchanged.  Define the new alpha coordinate by

```text
alpha_n = 1             if r=0,
          p_r+1         if r>0.                       (12)
```

### Validity

For `r=0`, `alpha_n=1` is always allowed by the alpha/beta criterion.  For
`r>0`, the first `r` potential rows survive.  Hence no dying row precedes
`p_r`, the row `p_r` itself is alive, and the stopper condition allows
`alpha_n=p_r+1`.

The new event cannot occur.  For `r=0`, the alpha value is `1`; for `r>0`,
the chosen pivot is an old row `p_r<n`, whereas the forbidden event would
choose the newborn row and `alpha_n=n+1` after no old death.  Thus the child
lies in `EF_n`.

If `r=0`, the new middle column contains every surviving row, namely `|U|`
rows.  If `r>0`, the first `r` survivors lie weakly before the pivot and the
middle column contains exactly the surviving tail slots `U`.  In either
case,

```text
new middle size - old middle size = |U|,              (13)
```

and the new alive-row count is `r+|U|`.

### Inverse

Given an event-free pair in rank `n`, truncate every old beta endpoint at
`n-1`, delete `beta_n`, and delete `alpha_n`.  This recovers the parent.
The old potential rows are precisely the old rows whose child endpoint is
`n-1` or `n`.

If `alpha_n=1`, set `r=0`.  Otherwise its pivot
`p=alpha_n-1` is an old potential row.  The stopper condition forces every
potential row weakly before `p` to survive, and its rank among the potential
rows is `r`.  Event-freeness excludes the newborn pivot, so `r<=k`.
Recover `U` from the surviving potential rows after the pivot and include
slot `k+1` precisely when the newborn survives.  This is inverse to
(11)--(12).

Hence the event-free pretorsion theories form the same labelled generating
tree (3).

## 4. The bijection

Both trees have one empty root in rank zero.  Define `Phi_n` recursively by
carrying the same label `(r,U)` across the two transitions.  The inverse
algorithms above show inductively that this is a bijection in every rank.
Equations (8), (13), and (4) prove the two statistic identities (1).

This categorifies the identity

```text
sum_(C in IC_n) x^b_n(C)q^|C|
 =sum_((T,F) in EF_n) x^b_n(T)q^|T intersect F|
 =C_(n+1)(x,q).
```

### Quotient-closed boundary

In the event-free tree, all alpha coordinates equal `1` exactly when every
recursive label has `r=0`; these are the top partners `(T,mod A_n)`.  On the
image side, an `r=0` transition retains the entire old terminal boundary and
optionally extends each row by one interval.  Starting from the empty root,
these are exactly the row-prefix, hence quotient-closed, interval families.
For such a family the beta coordinates agree row by row, proving (2).

There are `(n+1)!` quotient-closed families.  The finite audit finds exactly
`(n+1)!` cases in which `Phi_n(C)` has middle literally equal to `C` through
`n<=5`, and all are the top section above.  The top-section inclusion is
proved; the assertion that these are the only literal middle matches is not
needed for GQ-BIJ and is retained only at its verified scope.

## 5. Computational audit

The paired verifier is

```text
experiments/type-a-pretorsion-combinatorics/q_gandhi_direct_bijection.py
data/type-a-pretorsion-combinatorics/q_gandhi_direct_bijection_v1.json
results/type-a-pretorsion-combinatorics/q_gandhi_direct_bijection_v1.md
```

For every recursively generated object through `n<=6`, it checks:

- intersection closure of the image family;
- the exact alpha/beta pretorsion criterion and event-freeness;
- both explicit inverse algorithms and injectivity on both sides;
- preservation of terminal boundary/alive-row count and family/middle size;
- agreement with independently exhaustive enumeration of every member of
  both classes.

Direct exhaustive coverage is independently checked through `n<=5`.  The
recursive closed counts through `n<=6` are
`2,8,56,608,9440,198272`.  The numbers of literal middle matches are
`2,6,24,120,720,5040=(n+1)!`, with one distinct first half each.  The
unrestricted result rests on the two inverse constructions, not on the finite
computation.

## Canonical implications

1. Promote GQ-BIJ as the third durable theorem of the program.
2. Mark the direct image-closed/event-free bridge opportunity resolved;
   recurrence equality is now categorified.
3. Record the quotient-closed/top-partner restriction as a structural
   boundary condition for the bijection.
4. Move the live numerical focus to rank shape, q=-1 cancellation, and
   orientation dependence; retain a direct bijection to Han--Zeng pistols as
   a separate open problem.
