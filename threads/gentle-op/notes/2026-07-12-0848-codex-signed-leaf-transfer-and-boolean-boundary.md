Date: 2026-07-12 08:48 JST
Agent: codex
Type: proof

# Signed leaf transfer and the alternating-path Boolean boundary

## Outcome

The signed peak/valley expansion admits an exact **block leaf recurrence**.
After fixing the support of the leaf-containing strings, all but one marking
cancel by an explicit sign-reversing involution: at the first object whose
marking is not the distinguished singleton, toggle its first safe port.  The
surviving positive leaf response is given in Theorem 1 below.

This recurrence does not prove gentle-tree OP.  Its quotient and submodule
responses are already different on the hereditary `A3` fork.  More
decisively, the state is not local to the attaching arrow and is not a
nested cutoff along one permitted thread.

1. On the minimal two-adjacent-crossing gentle tree, two old simple marks
   force two different leaf-containing strings.  With the old support empty,
   their quotient leaf responses are respectively

   ```text
   1+q,                    1+q+q^2+q^3.                 (0.1)
   ```

   Thus even singleton forced sets of the same cardinality cannot be merged.
2. On the hereditary alternating line

   ```text
   x_0 -> y_1 <- x_1 -> y_2 <- ... -> y_r <- x_r,
   ```

   the long leaf-containing string has valley ports `p_1,...,p_r`.  For
   every `j>=2`, the old three-vertex string

   ```text
   U_j = M(x_{j-1} -> y_j <- x_j)
   ```

   detects `p_j` and no other `p_i`.  Hence the leaf/old incidence boundary
   contains a Boolean lattice of rank `r-1`: arbitrary subsets of the remote
   valley ports impose pairwise distinct old-support requirements, separated
   by the private coordinates `U_j`.

This is an unbounded obstruction inside hereditary type `A`, hence inside
gentle trees, despite planarity, unique vertex supports, and
`dim Hom(X,Y)<=1`.  It rules out bounded-state and nested-cutoff leaf
recurrences which must decide port admissibility locally.  It does **not**
rule out a cancellation-first nonlocal compression or a global planar
sign-reversing involution retaining the exact remote marked-valley data.

No OP or weak-OP counterexample is produced.

## 1. Exact signed leaf elimination

Fix one of the two sides `epsilon in {Q,S}`.  For an indecomposable `W`, let
`P_W^epsilon` be its peak ports on the quotient side and its valley ports on
the submodule side.  If `p` is such a port, let

```text
N_epsilon(p) subset ind A minus {W}
```

be the proper indecomposable isomorphism classes whose aggregate graph maps
hit that port.  Thus the signed formula of
`2026-07-11-1523-horn-witness-mobius-transfer.md` is

```text
R_epsilon(A;q)
 = sum_M (-1)^(|M|+|supp M|) q^(|ind A|-|supp M|),       (1.1)
```

where `M` is a set of ports, every object in `supp M` carries at least one
port, and

```text
N_epsilon(M) subset supp M.                              (1.2)
```

Here `R_Q` is the quotient profile and `R_S` the submodule profile.

Let `ell` be a leaf of a gentle tree and put

```text
B=(1-e_ell)A(1-e_ell),
E_0=ind B,
E_1={strings whose support contains ell}.                (1.3)
```

The underlying graph is a tree, so every string has simple vertex support.
The sets in (1.3) partition `ind A`.  Maps between modules supported away
from `ell` are the same as `B`-module maps; equivalently, their graph maps
never see the deleted coordinate.  Hence the old ports and the old-to-old
parts of their neighborhoods are exactly those of `B`.

For an old marking `M_0`, put

```text
S_0=supp M_0,
R_epsilon(M_0)=N_epsilon(M_0) intersect E_1.              (1.4)
```

We only retain old markings satisfying

```text
N_epsilon(M_0) intersect E_0 subset S_0;                 (1.5)
```

these are precisely the signed configurations of `B`.  For
`S_1 subset E_1` and `W in E_1`, define the safe leaf ports

```text
Safe_W(S_0,S_1)
 = {p in P_W^epsilon :
      N_epsilon(p) intersect E_0 subset S_0,
      N_epsilon(p) intersect E_1 subset S_1}.             (1.6)
```

Finally set

```text
F_epsilon,ell(S_0,R;q)
 = sum_(R subset S_1 subset E_1) q^(|E_1|-|S_1|)
     product_(W in S_1) 1[Safe_W(S_0,S_1) nonempty].      (1.7)
```

### Theorem 1 (signed block leaf recurrence)

One has the exact identity

```text
R_epsilon(A;q)
 = sum_(old signed configurations M_0)
     (-1)^(|M_0|+|S_0|) q^(|E_0|-|S_0|)
     F_epsilon,ell(S_0,R_epsilon(M_0);q).                 (1.8)
```

This includes quotients/submodules of direct sums because each neighborhood
is the aggregate graph-map neighborhood from the proved signed-port formula.

### Proof and explicit involution

Write a full marking as `M=M_0 disjoint union M_1` and put
`S_1=supp M_1`.  Condition (1.2) splits into

```text
N(M_0) intersect E_0 subset S_0,
R(M_0) subset S_1,
N(M_1) intersect E_0 subset S_0,
N(M_1) intersect E_1 subset S_1.                         (1.9)
```

Fix `M_0` and `S_1`.  For each `W in S_1`, its marked set `T_W` must be a
nonempty subset of `Safe_W(S_0,S_1)`.  Conversely, arbitrary such choices
satisfy the last two conditions in (1.9).  Their sign is

```text
(-1)^(|M_1|+|S_1|)
 = product_(W in S_1) (-1)^(|T_W|+1).                   (1.10)
```

Fix once and for all an order of the leaf objects and an order of the ports
on every object.  A planar boundary order may be used, but is not needed.
When every safe set is nonempty, let `p_W` be its first port.  Unless

```text
T_W={p_W} for every W in S_1,                            (1.11)
```

take the first `W` for which (1.11) fails and toggle `p_W` in `T_W`.

- If `p_W` was absent, adding it keeps `T_W` nonempty.
- If it was present, failure of (1.11) says that another port remains after
  removing it.
- The support `S_1` and all four inclusions in (1.9) are unchanged, because
  every port being toggled is safe.
- Exactly one port is toggled, so (1.10) changes sign.

This is an involution.  Its unique survivor is (1.11), of weight `+1`.  If
some safe set is empty there is no marking with support `S_1`.  The sum over
`M_1` therefore equals the indicator product in (1.7).  Restoring its
`q^(|E_1|-|S_1|)` weight and summing over `S_1,M_0` proves (1.8).

The involution is useful but deliberately modest: it removes redundant
inclusion-exclusion marks **after** `S_0,S_1` are fixed.  It supplies no
identification between the quotient and submodule responses.

## 2. First tests

### 2.1 Hereditary `A3` fork

Take

```text
x --a--> v <--b-- y
```

and delete the source leaf `x`.  The leaf-containing objects are

```text
S_x,       A=M(a),       T=M(ab^(-1)).                  (2.1)
```

On the quotient side an old mark on the peak of `S_y` forces `T` into the
leaf support.  The far peak of `T` has the old coverer `M(b)`.  At empty old
support, direct use of (1.6)--(1.7) gives

```text
F_Q(empty,empty) = 1+q+q^2+q^3,
F_Q(empty,{T})   = 1+q.                                 (2.2)
```

On the submodule side, no leaf port has an old coverer, but the possible
old-to-leaf forced sets are `{T}` and `{A,T}`.  The three responses are

```text
F_S(empty,empty) = 1+2q+2q^2+q^3,
F_S(empty,{T})   = 1+2q+q^2,
F_S(empty,{A,T}) = 1+q.                                 (2.3)
```

Thus the leaf responses are not pointwise equal even in the first fork.
Contracting them against the old `A2` signed configurations gives the known
common profile

```text
1+3q+5q^2+6q^3+5q^4+3q^5+q^6.
```

This independently passes the mandatory `A3` test and excludes a pointwise
leaf replacement.

### 2.2 The one-crossing family

For the crossing family of the 08:16 note, write

```text
x --a--> v <--b-- y,
v --c_1--> ... --c_m,
v --d_1--> ... --d_n,
ad_1=bc_1=0.                                             (2.4)
```

At the source leaf `x`, the quotient leaf objects are `S_x`, the `m+1`
successive prefixes along `ac_1...c_m`, and the incoming-turn string
`T=M(ab^(-1))`.  With empty old support their safe-support implications form
one chain.  Consequently

```text
F_Q(empty,empty)=[m+4],
F_Q(empty,{T})=[2].                                     (2.5)
```

For `m=n=1`, the submodule unforced response is instead

```text
F_S(empty,empty)=1+3q+4q^2+3q^3+q^4.                   (2.6)
```

The different local expressions combine only after the two-axis weighted
identity and all old states are summed.  Thus Theorem 1 is compatible with
the proved one-crossing family, but does not replace that identity.

## 3. Adjacent crossings: equal-size forced sets have unequal responses

Use the minimal adjacent-crossing tree of
`2026-07-12-0840-codex-adjacent-crossing-repeated-boundary.md`:

```text
1 --a--> v <--b-- 2,       v --c--> 3,       v --e--> w,
4 --f--> w,                w --g--> 5,       w --h--> 6,

ae=bc=eh=fg=0.                                             (3.1)
```

Choose the source leaf `2`.  The six leaf-containing strings are

```text
A=S_2,             B=M(b),             C=M(be),
D=M(a^(-1)b),      E=M(beg),           F=M(be f^(-1)).    (3.2)
```

With empty old support, their quotient leaf-peak safety conditions are the
following implications on `S_1`:

```text
A -> B,C,D,E,F,
B -> C,E,F,
C -> E,
D -> B,C,E,F,
E -> empty,
F -> C,E.                                                 (3.3)
```

These follow directly from the factor/image substrings at the leaf peak.
For example, all proper strings in the right side of `D -> B,C,E,F` map to
`D` and hit its leaf peak; hence marking that peak requires all four
coverers to be omitted.

An old peak mark on `S_1` has the new coverer `D`, while an old peak mark on
`S_4` has the new coverer `F`.  Thus the old side can force either singleton
`R={D}` or `R={F}`.  From (3.3):

- `D` forces the five-object support `{B,C,D,E,F}`, after which `A` is the
  only optional object;
- `F` forces `{C,E,F}`, and the admissible supports form the four-step chain

  ```text
  {C,E,F} subset {B,C,E,F}
          subset {B,C,D,E,F}
          subset {A,B,C,D,E,F}.
  ```

Therefore

```text
F_Q(empty,{D}) = 1+q,
F_Q(empty,{F}) = 1+q+q^2+q^3.                           (3.4)
```

This is the signed-port form of the repeated-boundary obstruction: the state
must remember which spanning string was forced, not merely that one leaf
object was forced.  The exact full computation in the cited 08:40 note finds
graded Q/S agreement for this 27-indecomposable algebra, so (3.4) is not a
counterexample.

## 4. Minimal remote feedback: an asymmetric hereditary `A5` extension

Take the hereditary gentle tree

```text
0 --a--> 1 <--b-- 2 --c--> 3 <--d-- 4                 (4.1)
```

and delete the source leaf `0`.  This is the smallest alternating path for
which one new string has two valley ports.  Put

```text
W=M(a b^(-1) c d^(-1)),
U=M(c d^(-1)) = M(2 -> 3 <- 4).                         (4.2)
```

The source overlap `c d^(-1)` in `W` is a factor substring, and the same
word is the whole image substring in `U`.  The resulting graph map

```text
W -> U                                                   (4.3)
```

detects the remote valley at vertex `3`.  Hence the submodule port of `W`
at `3` is safe only if `U` belongs to the old support.  This is two turns
away from the deleted leaf.

The difference survives the cancellation in Theorem 1 on actual old signed
configurations.  Force `R={W}`.  The singleton old supports

```text
S_0={S_4},                    S'_0={U}                   (4.4)
```

are both valid: mark the unique valley of the displayed old object, whose
proper old detector neighborhood is empty.  They have the same size.  A
direct enumeration of the five leaf objects using (1.6) gives

```text
F_S({S_4},{W}) = 1+2q+2q^2+q^3,
F_S({U},{W})   = 1+2q+2q^2+2q^3+q^4.                   (4.5)
```

For completeness, (4.5) can be checked without a machine.  The five new
objects are the prefixes ending at `0,1,2,3,4`.  Write them as

```text
L_0, L_1, P_1, L_2, W
```

in that order.  If `U` is absent from `S_0`, forcing `W` also forces `P_1`;
`L_2` is then optional, `L_1` is allowed only after `L_2`, and `L_0` is
independent.  The six supports have weights

```text
q^3, q^2, q^2, q, q, 1.
```

If `U` is present, `W` may use its remote valley and stand alone.  The
remaining admissible leaf supports form a four-step chain, independently
with or without `L_0`, giving

```text
q^4+2q^3+2q^2+2q+1.
```

This proves (4.5).  The leaf response therefore depends on the identity of
a remote old object, not only on the rank of the old support or the state at
the incident arrow.

The asymmetric 34-indecomposable extension in the 08:40 note shows the same
phenomenon across the adjacent-crossing specimen itself.  After adding
`i:3->7` and deleting the new leaf `7`, the new string

```text
M(f e^(-1) c i)
```

has a quotient peak at the far vertex `4` whose old coverers include
`M(f)` and `M(fh)`.  Thus a mark at the new leaf block exports support data
through the first crossing and into the other one.  The recorded exact
profile still matches its opposite.

## 5. Arbitrarily large Boolean port boundary

For `r>=2`, let `H_r` be the hereditary path

```text
x_0 --alpha_1--> y_1 <--beta_1-- x_1
    --alpha_2--> y_2 <--beta_2-- x_2
    ...
    --alpha_r--> y_r <--beta_r-- x_r.                    (5.1)
```

This notation means

```text
alpha_j:x_(j-1)->y_j,       beta_j:x_j->y_j.
```

It is a gentle tree, and every Hom-space between indecomposables has
dimension at most one.  Delete the source leaf `x_0`.  The long new string is

```text
W_r=M(alpha_1 beta_1^(-1) alpha_2 beta_2^(-1)
      ... alpha_r beta_r^(-1)).                          (5.2)
```

Its valleys are the occurrences

```text
p_j=y_j,          1<=j<=r.                               (5.3)
```

For every `j>=2`, define the old indecomposable

```text
U_j=M(alpha_j beta_j^(-1)),
supp U_j={x_(j-1),y_j,x_j}.                               (5.4)
```

### Lemma 2 (private remote detector)

For `j>=2`,

```text
U_j in N_S(W_r,p_j),
U_j notin N_S(W_r,p_i) for i!=j.                         (5.5)
```

### Proof

The occurrence `alpha_j beta_j^(-1)` in `W_r` runs from the peak
`x_(j-1)` through the valley `y_j` to the peak `x_j`.  It is therefore a
factor substring of the source `W_r`.  The whole string of `U_j` is an image
substring of the target.  The coordinate identity on this common substring
is a graph map `W_r->U_j`, and it is nonzero on the socle coordinate at
`p_j`.  This proves the first assertion.

If `i!=j`, the vertex occurrence `y_i` is not in `supp U_j`.  Every graph
map is a coordinate partial identity on a common connected support.  Hence
no graph map to `U_j` can contain, and therefore none can detect, the
coordinate at `p_i`.  This proves the second assertion.

### Boolean lower bound

For `T subset {2,...,r}`, mark on `W_r` the port set

```text
{p_1} union {p_j:j in T}.                                (5.6)
```

Its old boundary requirement is

```text
B_T = N_S({p_1} union {p_j:j in T}) intersect E_0.        (5.7)
```

By (5.5),

```text
U_j in B_T  <=>  j in T.                                 (5.8)
```

Thus all `2^(r-1)` sets `B_T` are distinct.  More strongly, they are
independently testable.  Put

```text
S_0(T)=E_0 minus {U_j:j notin T}.                         (5.9)
```

No `U_i` with `i!=j` detects `p_j`; all other old coverers have been retained
in (5.9).  Therefore the remote port `p_j` is safe against the old side
exactly when `j in T`.  In particular, two remote-port traces identified by
a proposed local state are separated by an old support assignment of the
form (5.9).

This is an exact Boolean lower bound on an **admissibility-complete port
interface**: before summation, it must distinguish which remote ports are
marked/safe, and these data have unbounded rank.  Adding one private detector
can also change the positive response after the involution: the leaf support
consisting of the peak-ending prefixes from `x_j` through `x_r` becomes
admissible using `p_j`, whereas it is not admissible when `U_j` is removed.
The `A5` calculation (4.5) is the first such change on two actual old signed
states.

There is one important logical limit.  The Boolean lower bound applies to
local transfers that preserve port admissibility (or safe-port data) before
the old and new sums are contracted.  The involution of Theorem 1 itself is
a cancellation-first operation, and a still more global identity could in
principle compress the Boolean data after summing many supports.  Therefore
Lemma 2 does not refute all planar signed involutions.  It says exactly what
any surviving global mechanism must overcome: remote valleys along one disk
arc are independently coupled to old strings arbitrarily far from the
deleted leaf.

## 6. Consequence for the campaign route

The signed formula has produced a clean, reusable recurrence, but not an OP
proof for gentle trees.

- The correct leaf state is at least `(S_0,R)` together with the safe-port
  tests (1.6); a scalar rank, one forced-object count, or nested attaching-
  thread cutoff is insufficient.
- Planarity and `dim Hom<=1` eliminate multiplicity and self-overlap, but do
  not eliminate multi-valley strings or their independent remote detectors.
- A viable signed proof would have to perform a genuinely global
  cancellation on the disk, or exhibit an aggregate Q/S identity after
  retaining these remote marked-valley coordinates.  Pairing at the first
  unsafe leaf port cannot be decided from bounded local data.

## Proposed ledger changes

- Add Theorem 1 as a `proved/agent` exact signed block leaf recurrence, with
  the explicit safe-port sign-reversing involution.  State that it is a
  recurrence/normal form, not OP.
- Record the adjacent-crossing diagnostic (3.4): two singleton forced leaf
  strings have responses `1+q` and `1+q+q^2+q^3`.
- Add the bounded/nested signed-leaf route to Dead ends in its exact scope:
  alternating hereditary `A_{2r+1}` has `r-1` private remote valley
  detectors and hence an unbounded Boolean admissibility boundary.
- Keep global cancellation-first planar involutions open; the Boolean lower
  bound does not refute them.
