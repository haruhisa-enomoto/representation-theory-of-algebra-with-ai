Date: 2026-07-13 07:32 JST
Agent: codex
Type: proof

# A reciprocal double-fan packet identity with shared and exclusive PI arms

## 0. Outcome

The first genuinely interacting two-branch packet has an exact aggregate
identity.  It includes both the five-vertex shared-arm control and the chiral
six-vertex control on which conditioning only on the two interface selection
bits does **not** give transposed tensors.

Let `Omega(C,L,R)` be the marked multiplicity-free translation quiver with
four distinguished vertices

```text
a, u, b, d,                 tau(b)=a,       tau(d)=u,
```

and three disjoint sets `C,L,R` of projective-injective vertices.  Its arrows
are exactly

```text
a -> u -> b -> d,

a -> c -> b and u -> c -> d,          c in C,
a -> l -> b,                           l in L,
u -> r -> d,                           r in R.                (0.1)
```

Thus

```text
pred(b)={u} union C union L,
pred(d)={b} union C union R,                             (0.2)
P={a,u} union C union L union R,
I={b,d} union C union L union R.                         (0.3)
```

Assume

```text
|C|+|L|>=1,                    |C|+|R|>=1,                (0.4)
```

so both nonprojective meshes branch and the full set is covered on both
sides.  Then the deleted-set ladder polynomial of `Omega(C,L,R)` equals that
of its reversal.  Equivalently, its factor-ladder profile is reversal
invariant.

The statement is multivariate in the PI arms.  Consequently any independent
rooted-star decoration already absorbed into the selection weight of a PI
arm is retained by the identity.  The proof is a two-fan rejected-packet
cancellation, not a pointwise map of subsets.

This is a pure marked-translation-quiver theorem.  No claim is made that
every member of the family is an AR quiver of an algebra.  The clean subfamily
`C=empty`, `L,R` nonempty has no shared-arm transitive triangles and is the
most plausible actual-AR local model.  The tau-adjacent double fan occurring
in hereditary `D_4` is a different packet and is not covered here.

## 1. Exact Q and S coverage clauses

Fix a deleted set.  Write the same lower-case letter for the indicator that
one of `a,u,b,d` is selected, and write

```text
c=[some member of C is selected],
l=[some member of L is selected],
r=[some member of R is selected].                         (1.1)
```

On the Q side all vertices except `b,d` are old projectives, hence already
covered when selected.  The first branching endpoint satisfies

```text
b selected  =>  u or c or l.                              (Q1)
```

For `d`, a selected `C`- or `R`-arm hits the wall immediately.  If its only
selected arm is `b`, the next ladder layer is

```text
theta_D(b)-tau_D(d)
  =(selected u+C+L)-selected u
  =selected C+L.                                          (1.2)
```

Therefore

```text
d selected  =>  c or r or [b and (c or l)].               (Q2)
```

Clauses `(Q1)` and `(Q2)` are jointly necessary and sufficient: once they
hold, every nonzero remaining layer contains an old projective.

In the reversed quiver the old projectives are the old injectives.  The
nonprojective endpoints are `u,a`.  The mesh at `u` has the old-projective
arms `{b} union C union R`, so

```text
u selected  =>  b or c or r.                              (S1)
```

At `a`, a selected `C`- or `L`-arm is immediate wall contact.  If only its
nonprojective arm `u` is selected, the next layer is

```text
theta_op,D(u)-tau_op,D(a)=selected C+R.                   (1.3)
```

Thus

```text
a selected  =>  c or l or [u and (c or r)].               (S2)
```

Again `(S1)` and `(S2)` are jointly necessary and sufficient.  Notice that
the two pairs are not obtained by a fixed permutation of selected subsets.

## 2. The weighted aggregate identity

Give every distinguished endpoint selection weight `t`.  Give the PI arms
arbitrary commuting selection weights `w_x`, allowing an already-summed
independent rooted-star decoration.  Put

```text
r=1+t,
X=product_(c in C)(1+w_c),
Y=product_(l in L)(1+w_l),
Z=product_(r in R)(1+w_r),
H=1+t+t^2.                                                 (2.1)
```

The activation weights of the three arm groups are respectively
`X-1,Y-1,Z-1`.

First suppose a `C`-arm is active.  It simultaneously covers both branching
meshes, so the three non-free distinguished endpoint bits on either side are
arbitrary.  This contributes

```text
(X-1) Y Z r^3.                                             (2.2)
```

Now suppose no `C`-arm is active.  Directly summing the endpoint bits allowed
by `(Q1)`--`(Q2)` gives four rows according to the `L,R` activity flags:

```text
(l,r)=(1,1):        r^3,
(l,r)=(1,0):        r H,
(l,r)=(0,1):        r H,
(l,r)=(0,0):        H.                                    (2.3)
```

The same four values follow from `(S1)`--`(S2)`.  Hence the common central
packet polynomial is

```text
Z_central =
    (X-1) Y Z r^3
  + (Y-1)(Z-1)r^3
  + ((Y-1)+(Z-1))rH
  + H.                                                     (2.4)
```

The remaining distinguished old wall vertex is `a` on Q and `d` on S; it is
a free degree-zero bit on the corresponding side.  Thus the complete
deleted-set polynomial is

```text
F_Omega(t;w)=r Z_central,                                  (2.5)
```

on both sides.  Equality coefficient by coefficient proves the theorem.

For ordinary univariate weights `w_x=t`, set

```text
X=r^|C|,             Y=r^|L|,             Z=r^|R|.          (2.6)
```

In the clean reciprocal packet `C=empty`, formula `(2.5)` simplifies to

```text
F_Omega
 =r [ r^3 YZ - t r(Y+Z) - t^3 ],                           (2.7)
```

which is visibly symmetric in the two exclusive fans.

## 3. Hostile controls

### 3.1 The five-vertex shared-arm packet

Take `|C|=1`, `L=R=empty`.  Then

```text
tau(3)=0,       tau(4)=1,
0->1, 0->2, 1->2, 1->3, 2->3, 2->4, 3->4.                 (3.1)
```

Formula `(2.5)` gives the deleted-size profile

```text
[1,3,6,7,4,1].                                            (3.2)
```

Here the Q table conditioned on the interface bits `(u,b)` happens to be
the transpose of the S table, but the theorem did not use that refinement.

### 3.2 The chiral six-vertex packet

Take `|C|=|R|=1`, `L=empty`.  One labeling is

```text
tau(3)=0,       tau(5)=1,
0->1, 1->3, 3->5,
0->2, 2->3, 1->2, 2->5,
1->4, 4->5.                                                (3.3)
```

The core is not isomorphic to its reversal.  Formula `(2.5)` gives

```text
[1,4,10,15,13,6,1]                                        (3.4)
```

in deleted size, or its reverse in subcategory size.

This time the interface-conditioned tables do not transpose.  With
`A=t^3+3t^2+2t+1`, the exact tables are

```text
Q = [ rA,                  t^2 r^3       ],
    [ trA,                 t^2 rA        ],

S = [ r^2(t^2+t+1),        tr^2(t^2+t+1) ],
    [ t^2r^2(t+2),         t^2rA         ].                 (3.5)
```

Their entrywise difference is nonzero, but contraction with the all-one
boundary vector vanishes.  Thus `(2.4)` is exactly the aggregate correction
needed beyond a selection-only `2 x 2` transpose ansatz.

## 4. Meaning for the Euler-fan program

The one-branch tensor closed because its rejected flux used only the first
two arm moments.  In `Omega(C,L,R)`, the reciprocal rail couples the two
fans, but PI activity compresses the interaction to the three Boolean
events `(c,l,r)`.  The four rows `(2.3)` are the complete mixed boundary
flux.  Reversal changes the conditional allocation of that flux, as `(3.5)`
shows, while preserving its total.

This proves that the Euler/fan method survives one genuine fan interaction.
It also identifies the next missing state: for non-PI external arms or a
tau-adjacent pair such as `D_4`, one must retain an integer endpoint-flux
state, not merely PI activation or the selected/unselected interface bit.

## Proposed ledger changes

None without owner instruction.  If later recorded, enter the reciprocal
double-fan marked-TQ theorem as `proved/agent`, explicitly in pure TQ scope;
do not promote it to an algebra class without an AR-realizability argument.
