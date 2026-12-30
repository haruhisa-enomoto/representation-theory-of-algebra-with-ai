Date: 2026-07-13 09:13 JST
Agent: codex
Type: proof

# The equioriented A4 three-branch packet: Euler heights telescope to a universal row transfer

## 0. Outcome

The ten-vertex AR quiver of equioriented hereditary `A_4` has three
branching meshes.  Its nonlinear core consists of two reciprocal two-fan
packets overlapping in a branching mesh, so the two already proved
reciprocal `2 x 2` kernels cannot simply be multiplied.  Their interface
selection bits do not determine the next packet: the Green/Euler coefficient
at the shared branch can be `1,2`, or `3`.

There is nevertheless an exact composable state.  It is the monotone vector
of Green heights on the preceding interval row.  If

```text
h_j=g_D([2,j]),                  2<=j<=4,                  (0.1)
```

and `G_j=g_D([1,j])`, the new row satisfies

```text
G_4=1+h_4,
G_j=G_(j+1)+h_j-h_(j+1)        when [1,j+1] is selected. (0.2)
```

Thus on a selected prefix the height difference telescopes and

```text
G_j=1+h_j>0.                                               (0.3)
```

If selection tries to restart after a missing row vertex, its value is
`h_j-h_(j+1)<=0`.  Consequently, over **every** good state of the inner
six-vertex `A_3` packet, the admissible subsets of the four new vertices are
exactly

```text
empty,
{[1,4]},
{[1,4],[1,3]},
{[1,4],[1,3],[1,2]},
{[1,4],[1,3],[1,2],[1,1]}.                              (0.4)
```

There is one completion in each deleted size `0,1,2,3,4`.  Hence the exact
deleted-set transfer is the scalar

```text
[5]_t=1+t+t^2+t^3+t^4,                                   (0.5)
```

independent of the incoming height vector.  Since the inner packet has
polynomial `[2]_t[3]_t[4]_t`, the A4 packet has

```text
F_Q(A_4;t)=[2]_t[3]_t[4]_t[5]_t                         (0.6)

 =[1,4,9,15,20,22,20,15,9,4,1].                         (0.7)
```

This is a factor-ladder proof from the local translation quiver; it does
not invoke the Dynkin/Weyl theorem.

The mechanism generalizes without change to the triangular AR quiver of
equioriented `A_n`.  Every good deleted set is specified by an independent
upper-end prefix in each fixed-left-end interval row.  In particular

```text
F_Q(A_n;t)=product_(m=2)^(n+1)[m]_t=[n+1]!_t.            (0.8)
```

There is also an exact multivariate row-prefix product, given in Section 5.
This is the honest parameter generalization of the three-branch packet.

## 1. Exact reconstruction of the A4 packet

For `1<=i<=j<=4`, write `X_(i,j)` for the interval vertex `[i,j]`.  The
arrows are

```text
X_(i,j) -> X_(i-1,j)       if i>1,
X_(i,j) -> X_(i,j-1)       if i<j,                        (1.1)
```

and

```text
tau X_(i,j)=X_(i+1,j+1)    if j<4.                        (1.2)
```

Thus the old projectives are `X_(i,4)` and the old injectives are
`X_(1,j)`.  Every translation-incidence square is exact and
multiplicity-free.

For reference, label

```text
A=X_(4,4),       B=X_(3,4),       C=X_(2,4),       D=X_(1,4),
E=X_(3,3),       F=X_(2,3),       G=X_(1,3),
H=X_(2,2),       I=X_(1,2),       J=X_(1,1).        (1.3)
```

The arrows are

```text
A->B->C->D,
B->E,        C->F,        E->F,
D->G,        F->G,        F->H,
G->I,        H->I,        I->J,                          (1.4)
```

and

```text
tau(E)=A,     tau(F)=B,     tau(G)=C,
tau(H)=E,     tau(I)=F,     tau(J)=H.                    (1.5)
```

The three branching meshes end at

```text
F: pred(F)={C,E},
G: pred(G)={D,F},
I: pred(I)={G,H}.                                        (1.6)
```

The pair `(F,G)` is reciprocal because `F in pred(G)` and
`tau(G)=C in pred(F)`.  The pair `(G,I)` is reciprocal because
`G in pred(I)` and `tau(I)=F in pred(G)`.  These two reciprocal cores
overlap in the entire segment

```text
C -> F -> G,                                             (1.7)
```

and in particular in the branching mesh at `G`.  This is why the
exactly-two-branch symmetric kernel is not an independently composable
factor here.

## 2. The acyclic Green/Euler recursion

Let `D` be a deleted set and put `g_D(x)=0` for `x notin D`.  The acyclic
linear Green criterion processes vertices in topological order.  For a
selected old projective `P`,

```text
g_D(P)=1+sum_(y->P, y in D)g_D(y).                        (2.1)
```

For a selected nonprojective `x` with a nonzero internal predecessor layer,

```text
g_D(x)=sum_(y->x, y in D)g_D(y)-g_D(tau x);              (2.2)
```

if its internal predecessor layer is zero, the factor translation is
removed and `g_D(x)=0`.  Then

```text
D is Q-good  iff  g_D(x)>0 for every x in D.              (2.3)
```

Apply this to the first row of A4.  Put

```text
h_j=g_D(X_(2,j)),             G_j=g_D(X_(1,j)),
h_1=0.                                                       (2.4)
```

If `X_(1,4)` is selected, `(2.1)` gives

```text
G_4=1+h_4.                                                (2.5)
```

For `j<4`, the two possible predecessors of `X_(1,j)` are
`X_(1,j+1)` and `X_(2,j)`, while its translate is `X_(2,j+1)`.  If
`X_(1,j+1)` is selected, `(2.2)` gives exactly

```text
G_j=G_(j+1)+h_j-h_(j+1).                                 (2.6)
```

Equations `(2.5)`--`(2.6)` are the Euler transfer `(0.2)`.

The key input from the inner good set is

```text
0=h_1<=h_2<=h_3<=h_4.                                    (2.7)
```

Section 3 proves this simultaneously with the prefix theorem.  Notice that
`(2.7)` is numerical information absent from the old connector-selection
tensor.  For example, the two good partial states

```text
{C,F},                       {B,C,E,F}                    (2.8)
```

both select `F` and omit `G`, but have `g_D(F)=1` and `2`, respectively.
Similarly a selected `G` can have height `1`, `2`, or `3`.  Hence the height
is a genuinely necessary pointwise composition state even though it will
cancel from the aggregate row transfer.

Explicitly, the good states

```text
{D,G},                 {C,D,F,G},
{B,C,D,E,F,G}                                             (2.9)
```

give `g_D(G)=1,2,3`, respectively.

## 3. Prefix theorem for the triangular packet

We prove the stronger statement for every `n`.

> **Row-prefix theorem.**  In the triangular TQ `Delta_n` defined by
> `(1.1)`--`(1.2)` with `4` replaced by `n`, a set `D` is Q-good if and
> only if for each fixed `i` there is a cutoff
>
> ```text
> k_i in {i,i+1,...,n,n+1}
> ```
>
> such that
>
> ```text
> D cap {X_(i,i),...,X_(i,n)}
>   ={X_(i,k_i),X_(i,k_i+1),...,X_(i,n)}.                (3.1)
> ```
>
> For every selected `X_(i,j)` one moreover has
>
> ```text
> g_D(X_(i,j))=1+g_D(X_(i+1,j)),                          (3.2)
> ```
>
> where a vertex outside the triangle has Green value zero.  In particular,
> along every row the Green heights are weakly increasing with `j`.

### Proof

Proceed by downward induction on `i`.  The last row consists only of the
projective `X_(n,n)`, so both assertions are immediate.

Assume the theorem for rows strictly below `i`.  Restricting a good set to
those lower rows leaves their Green values unchanged: every arrow and every
translate used by a lower vertex is again lower.  Hence the lower restriction
is good and satisfies the induction hypothesis.

If the projective `X_(i,n)` is selected, `(2.1)` gives

```text
g_D(X_(i,n))=1+g_D(X_(i+1,n))>0.                         (3.3)
```

Suppose now that `X_(i,j+1)` is selected and the row has remained selected
down to `X_(i,j)`.  Equation `(2.2)` and the induction formula give

```text
g_D(X_(i,j))
 =g_D(X_(i,j+1))+g_D(X_(i+1,j))-g_D(X_(i+1,j+1))
 =1+g_D(X_(i+1,j))>0.                                   (3.4)
```

Thus every upper-end prefix is sufficient, and `(3.2)` holds on it.

Conversely, suppose selection restarts: `X_(i,j)` is selected but
`X_(i,j+1)` is not.  If `X_(i+1,j)` is absent, the internal predecessor
layer at `X_(i,j)` is zero, so its Green value is zero.  If
`X_(i+1,j)` is present, the lower-row prefix property also selects
`X_(i+1,j+1)`, and `(2.2)` gives

```text
g_D(X_(i,j))
 =g_D(X_(i+1,j))-g_D(X_(i+1,j+1))<=0,                   (3.5)
```

because the lower-row heights are weakly increasing.  In either case the
selected vertex is not good.  Hence a good row cannot restart after its
first omission; it is exactly a prefix `(3.1)`.

Finally `(3.2)` shows that the heights on row `i` inherit weak increase from
row `i+1`, with zero values before the selected prefix.  This closes the
induction and proves the theorem.  Notice that necessity and sufficiency
both used the factor rule at a zero internal middle; no ordinary reachability
shortcut was substituted.

## 4. Transfer factorization and the A4 profile

Fix a good deleted set on the inner subpacket

```text
{X_(i,j):2<=i<=j<=4},                                    (4.1)
```

which is `Delta_3` after shifting indices.  By the row-prefix theorem, its
Green heights satisfy `(2.7)`.  Equations `(2.5)`--`(3.5)` say that the five
outer completions are exactly `(0.4)`.  Giving each deleted vertex weight
`t`, those completions have weights

```text
1,t,t^2,t^3,t^4.                                         (4.2)
```

Therefore the fiber over **every** inner good state is `[5]_t`, with no
degree shift.  This proves the deleted-size recurrence

```text
F_Q(Delta_4;t)=[5]_t F_Q(Delta_3;t).                     (4.3)
```

The elementary two-state automaton form of the row transfer is also useful.
Process the row from `j=4` down to `j=1`, with states `active` (the selected
prefix may continue) and `stopped`.  Its matrix is

```text
T(t)=[ t  1
       0  1 ].                                           (4.4)
```

The selected transition has weight `t`; once stopped, restarting is
forbidden by `(3.5)`.  Hence

```text
[1,0] T(t)^4 [1,1]^T=[5]_t.                              (4.5)
```

The incoming height vector is the certificate that the zero entry in
`(4.4)` is correct, but it disappears from the contracted scalar.

Starting from `Delta_1`, equations `(4.3)` and its lower-rank instances give

```text
F_Q(Delta_4;t)
 =(1+t)(1+t+t^2)(1+t+t^2+t^3)(1+t+t^2+t^3+t^4).         (4.6)
```

Expanding gives the deleted-size coefficients

```text
[1,4,9,15,20,22,20,15,9,4,1],                           (4.7)
```

the required control.

The formal reversal of `Delta_n` is isomorphic to `Delta_n` under the
half-turn

```text
X_(i,j) |-> X_(n+1-j,n+1-i).                             (4.8)
```

This reverses every arrow and intertwines `tau^(-1)` with `tau`.  Therefore
the S deleted-size polynomial is the same.  The polynomial `(4.6)` is also
palindromic of degree `10`, so passing from deleted size to kept size leaves
the same coefficient list.  Thus `(4.7)` is simultaneously the deleted
factor-ladder profile and the quotient-/submodule-closed kept-size profile.

## 5. Honest parameter and multivariate generalization

The proof of Section 3 applies to every `Delta_n`; it does not use a bounded
enumeration or a Dynkin theorem.  Row `i` has `n-i+1` vertices and admits one
prefix of every size from `0` through `n-i+1`.  The cutoffs for distinct
rows are independent.  Consequently

```text
F_Q(Delta_n;t)
 =product_(i=1)^n (1+t+...+t^(n-i+1))
 =product_(m=2)^(n+1)[m]_t.                              (5.1)
```

More strongly, give every interval vertex its own commuting weight
`z_(i,j)`.  The exact Q-good enumerator is

```text
F_Q(Delta_n;z)
 =product_(i=1)^n [
      1
      +z_(i,n)
      +z_(i,n)z_(i,n-1)
      +...
      +product_(j=i)^n z_(i,j)
   ].                                                     (5.2)
```

This multivariate formula records the independent row cutoffs.  It is not
claimed to be invariant under formal reversal with the labels fixed;
reversal transports the weights by the half-turn `(4.8)`.  Specializing all
weights to `t` gives `(5.1)`.

For `n>4` the number of branching meshes grows, so `(5.1)` is an honest
beyond-three-branch class result.  Conceptually it identifies the first
three-branch coupling state: not another arm-selection moment, but a
monotone Euler-height boundary.  In this triangular/Nakayama packet the
height enters only through a discrete coboundary and telescopes.  A future
multi-branch transfer theorem should seek precisely this kind of height
state; multiplying the existing two-fan kernels without it is not valid.

## Proposed ledger changes

None without owner instruction.  If later recorded, the A4 three-branch
row-transfer identity and the all-`n` equioriented triangular formula are
`proved/agent`.  General three-branch OP and general OP remain open.
