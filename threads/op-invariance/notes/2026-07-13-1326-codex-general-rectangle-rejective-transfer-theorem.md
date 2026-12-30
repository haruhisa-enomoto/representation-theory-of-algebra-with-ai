Date: 2026-07-13 13:26 JST
Agent: codex
Type: proof

# General rectangle rejective transfer: exact Horn calculus, the factorial identity, and composable orthogonal arms

## 0. Outcome

The `2 x 2` packet of
`2026-07-13-1247-codex-first-four-point-rejective-packet-calculus.md`
extends to every rectangular interval packet.  There is also an exact
noncircular condition under which such packets compose through an iterated
two-sided rejective filtration.

Write finite **right** modules as representations of the displayed
sink-oriented line

```text
x_(n-1) -> ... -> x_1 -> c <- y_1 <- ... <- y_(m-1),    (0.1)
```

and let `A_(n,m)` be its split hereditary algebra.  Deleting `c` leaves the
two equioriented arms.  The indecomposable complement is the `n x m` packet

```text
P_(n,m)={M_(i,j):0<=i<n, 0<=j<m},                       (0.2)
```

where `M_(i,j)` is the interval extending `i` steps along the `x` arm and
`j` steps along the `y` arm.  This is the standard Artin interval
realization of Iyama's oriented rectangular translation-quiver shape.

Its exact internal closure systems are:

```text
Q: coordinatewise-join-closed subsets of C_n x C_m;
S: order ideals of C_n x C_m.                            (0.3)
```

The Q boundary is not a collection of free Boolean bits.  Selecting
`M_(i,j)` forces the endpoint-reaching residual arm intervals `U_i,V_j`.
For fixed `i>=1`, `U_i` is the last object in an independent quotient-prefix
row of length `i`; hence its two aggregate states have weights

```text
U_i absent: [i]_q,             U_i present: q^i.         (0.4)
```

The corresponding weighted join-closed rectangle identity is

```text
sum_(C join-closed in [0,r]x[0,s])
 q^(|C|+sum pi_1(C)+sum pi_2(C))
 product_(i notin pi_1(C))[i+1]_q
 product_(j notin pi_2(C))[j+1]_q
   =[r+s+2]!_q.                                         (0.5)
```

Here `pi_1,pi_2` are the coordinate projections.  A short top-row recurrence
below proves `(0.5)` without hereditary OP or a Coxeter formula.  Together
with `(0.3)--(0.4)` it gives

```text
R_Q(A_(n,m);q)=R_S(A_(n,m);q)=[n+m]!_q.                 (0.6)
```

More generally, define a **trace-orthogonal `(n,m)` rectangle extension** by
the exact Horn and boundary conditions in Section 5.  For any such ideal-
quotient extension `B subset A`, both profiles acquire the same Gaussian
multiplier:

```text
R_Q(A;q)=Gauss(n+m,n)_q R_Q(B;q),
R_S(A;q)=Gauss(n+m,n)_q R_S(B;q).                       (0.7)
```

Consequently any representation-finite algebra admitting an iterated
filtration by such rectangles (and their duals), terminating in a proved OP
base, satisfies OP.  The multiplier is the product of the local Gaussians.

This does **not** say that every abstract Iyama minimal `n x m` packet has
orthogonal arms.  Its marked translation quiver determines its internal
ladder, but not its ambient adjoint approximations or residual closure
moments.  Formula `(0.7)` is therefore a genuine sufficient class theorem,
not a disguised arbitrary-packet equality.

The argument works over every field in the displayed split interval model.
The abstract formulation is field-independent whenever its stated trace and
joint-kernel hypotheses hold.

## 1. The ideal quotient and its boundary objects

Let `I=Ae_cA` and put

```text
B=A/I=A_x times A_y,                                    (1.1)
```

where the two factors are the path algebras of the two arms.  Then
`mod B -> mod A` is an ideal-quotient inclusion and hence is two-sided
rejective.  Its indecomposable complement is exactly `(0.2)`.

For `i>=1`, let

```text
U_i=[x_i -> ... -> x_1],
V_j=[y_j -> ... -> y_1]                                 (1.2)
```

inside the residual arms; put `U_0=V_0=0`.  The epic left residual
approximation and monic right residual approximation of a packet interval
are

```text
M_(i,j)^+ = U_i direct_sum V_j,
M_(i,j)^- = 0.                                          (1.3)
```

Indeed, quotienting out the central vertex separates the two arm pieces,
while a nonzero submodule of `M_(i,j)` must contain its simple essential
socle at `c`.  Every map from a residual arm module into a packet interval is
zero: compatibility along the last arrow into `c` first kills the component
at `x_1` or `y_1` and then propagates outward.  Every map from a packet
interval to a residual object factors through `(1.3)`.

The general packet theorem in
`2026-07-13-1255-codex-general-rejective-packet-trace-horn-theorem.md`
therefore says that the complete Q boundary condition over a residual
Q-closed base `D` is

```text
M_(i,j) selected => U_i,V_j belong to D,                 (1.4)
```

with zero terms omitted.  On the S side there is no residual boundary and
residual targets cannot remove the central socle from a joint kernel.

## 2. Exact internal Q trace: coordinatewise joins

There is a nonzero map between two packet intervals precisely in the
coordinatewise order:

```text
Hom(M_(a,b),M_(i,j)) != 0
 iff a<=i and b<=j.                                     (2.1)
```

It is then a scalar multiple of the natural interval inclusion.  In
particular its image reaches `i` steps on the left exactly when `a=i`, and
reaches `j` steps on the right exactly when `b=j`.

For a set `T` of packet sources, the sum of all images in `M_(i,j)` is the
whole target exactly when the first coordinates of sources mapping to the
target have maximum `i` and their second coordinates have maximum `j`.
Two sources attaining these two maxima suffice.  Equivalently, for every
pair of selected cells one must select their coordinatewise join:

```text
M_(a,b) AND M_(c,d)
   -> M_(max(a,c),max(b,d)).                            (2.2)
```

Comparable pairs give tautologies; incomparable pairs give the genuine
two-source epimorphisms.  Repeated copies of one source have the same image
and introduce no extra support.  Conversely, the image of a map from an
arbitrary finite direct sum is the sum of its component images, so `(2.2)`
is complete for direct sums, not merely for individual factors.

Thus, after imposing the boundary availability `(1.4)`, the Q packet fiber
is exactly the family of coordinatewise-join-closed subsets of the allowed
grid.

## 3. Exact internal S closure: grid ideals

Every `M_(i,j)` has the same simple essential socle `S_c`.  If it embeds into
a finite direct sum, one component map is monic: otherwise every component
kernel is nonzero and hence contains `S_c`, so their intersection is
nonzero.  Therefore arbitrary direct sums add no S relation beyond
individual embeddings.

By `(2.1)`, `M_(a,b)` embeds in `M_(i,j)` exactly when

```text
(a,b)<=(i,j) coordinatewise.                            (3.1)
```

Consequently a packet subset is S-closed exactly when it is an order ideal
of `C_n x C_m`.  Residual maps kill the central vertex and cannot complete a
monomorphism, while residual modules do not embed into packet intervals.
Hence the packet is S-orthogonal to the residual category and

```text
L_S(A_(n,m)) isomorphic to
 L_S(B) times J(C_n x C_m).                             (3.2)
```

The ordinary boundary-path bijection for ideals of a rectangle gives

```text
sum_(J in J(C_n x C_m))q^|J|
 =Gauss(n+m,n)_q.                                      (3.3)
```

The two equioriented residual arms have profiles `[n]!_q` and `[m]!_q` by
the elementary fixed-socle prefix decomposition.  Thus `(3.2)--(3.3)` give

```text
R_S(A_(n,m);q)
 =[n]!_q[m]!_q Gauss(n+m,n)_q
 =[n+m]!_q.                                            (3.4)
```

## 4. The weighted join-closed rectangle identity

This section gives a self-contained proof of `(0.5)`.  It is the same
polynomial identity called `Claim 2` in

```text
archive/2026-07-11-structural-reset/agents/codex/
  2026-07-11-0000-claim2-proved.md,                      (4.1)
```

but the proof below records the short two-case induction for its constant
top-fiber response and fixes its role as the rectangle packet transfer.

For a join-closed `C subset [0,r]x[0,s]`, put

```text
w(C)=q^(|C|+sum pi_1(C)+sum pi_2(C))
     product_(i notin pi_1(C))[i+1]_q
     product_(j notin pi_2(C))[j+1]_q,                  (4.2)

F_(r,s)=sum_C w(C).                                     (4.3)
```

### 4.1 Top-fiber decomposition

Split according to whether row `r` occurs.  If it does not, the missing row
contributes `[r+1]_q`, so this part is

```text
[r+1]_q F_(r-1,s).                                     (4.4)
```

Now fix a join-closed lower part

```text
C' subset [0,r-1]x[0,s],       Q=pi_2(C').             (4.5)
```

If the top row is nonempty and `a` is the smallest column in its fiber,
join closure forces every column of `Q intersect (a,s]` into that fiber.
Conversely, after those forced points one may add an arbitrary subset

```text
E subset (a,s] minus Q,                                 (4.6)
```

and every top fiber arises uniquely this way.  The sum of the weights
relative to `w(C')`, after the row-projection factor `q^r` is removed, is

```text
T_s(Q)=sum_(a=0)^s
 q^(1+|Q intersect (a,s]|) chi_Q(a)
 product_(j in (a,s] minus Q) [j+2]_q/[j+1]_q,          (4.7)

chi_Q(a)=1                    if a in Q,
         =q^a/[a+1]_q         if a notin Q.             (4.8)
```

Explanation of the factors: the point `(r,a)` contributes one cell; if
column `a` is new it also contributes `q^a/[a+1]`.  Every already active
column above `a` contributes one forced cell.  For a previously inactive
column `j>a`, summing its absence and its optional new top cell gives

```text
1+q^(j+1)/[j+1]_q=[j+2]_q/[j+1]_q.                     (4.9)
```

### 4.2 Constant top-fiber response

For every `Q subset [0,s]`,

```text
T_s(Q)=q[s+1]_q.                                       (4.10)
```

Proof is by induction on `s`.  The assertion is immediate at `s=0`.  If
`s in Q`, the term `a=s` is `q`, while every term with `a<s` is `q` times
the corresponding term for `Q-{s}`.  Hence

```text
T_s(Q)=q(T_(s-1)(Q-{s})+1)
      =q(q[s]_q+1)=q[s+1]_q.                           (4.11)
```

If `s notin Q`, every term with `a<s` acquires the common factor
`[s+2]/[s+1]`, and the term `a=s` is `q^(s+1)/[s+1]`.  Thus

```text
T_s(Q)=([s+2]_q/[s+1]_q)q[s]_q
       +q^(s+1)/[s+1]_q
      =q[s+1]_q.                                       (4.12)
```

The last equality follows from

```text
[s+2]_q q[s]_q+q^(s+1)=q[s+1]_q^2,                    (4.13)
```

itself immediate from `[s+1]=[s]+q^s`.  This proves `(4.10)`.

### 4.3 Recurrence and base

Equations `(4.4),(4.7),(4.10)` give

```text
F_(r,s)
 =([r+1]_q+q^(r+1)[s+1]_q)F_(r-1,s)
 =[r+s+2]_q F_(r-1,s).                                 (4.14)
```

For `r=0`, every subset of the single row is join-closed.  Column `j`
contributes either `[j+1]` when absent or `q^(j+1)` when present, so

```text
F_(0,s)=product_(j=0)^s([j+1]_q+q^(j+1))
        =product_(j=0)^s[j+2]_q=[s+2]!_q.              (4.15)
```

Induction in `(4.14)` proves `(0.5)`.

## 5. Why `(0.5)` is exactly the Q packet assembly

The left residual arm is Nakayama.  Its indecomposables with top `S_(x_i)`
form an independent quotient-prefix row of length `i`.  Its longest member
is exactly `U_i`.  Conditional on packet state `C`:

* if row coordinate `i` lies in `pi_1(C)`, boundary rule `(1.4)` forces the
  full prefix row, of weight `q^i`;
* if it does not lie in `pi_1(C)`, that row may have any prefix length
  `0,...,i`, of total weight `[i+1]_q`.

The same statement holds on the right.  Therefore summing the residual base
over a fixed join-closed packet subset `C` gives precisely `w(C)` in `(4.2)`.
Equation `(0.5)` now proves

```text
R_Q(A_(n,m);q)=F_(n-1,m-1)=[n+m]!_q.                   (5.1)
```

This is an all-direct-sums packet proof of `(0.6)`, independent of ORT and
of hereditary OP.  At `n=m=2`, `(2.2)` is the indispensable implication
`{x,y}->i`, `(3.3)` is `Gauss(4,2)`, and `(0.5)` specializes to the exact
four-state compensation in the 1247 note.

## 6. Abstract trace-orthogonal rectangle extension theorem

The concrete proof separates the hypotheses needed for composition.

Let `B=mod(A/I)` be a two-sided rejective ideal quotient inside a finite
module category `Amod`.  Call its complement a **trace-orthogonal `(n,m)`
rectangle over `B`** when the following independently checkable conditions
hold.

1. The packet is labelled `X_(i,j)`, `0<=i<n`, `0<=j<m`, and its exact Q
   trace hypergraph is coordinatewise join closure.
2. `Hom(B,X_(i,j))=0`, and the epic left approximations are

   ```text
   X_(i,j)^+=U_i direct_sum V_j,       U_0=V_0=0.       (6.1)
   ```

3. The residual Q closure system has a ranked product

   ```text
   L_Q(B) isomorphic to L_Q(B_0)
      times product_(i=1)^(n-1) C_(i+1)
      times product_(j=1)^(m-1) C_(j+1),               (6.2)
   ```

   and `U_i,V_j` are the terminal elements of the indicated prefix-chain
   factors.  This is the semantic factor-orthogonality condition, not merely
   the existence of a rejective chain.
4. The exact S joint-kernel hypergraph on the packet is the downset system
   of `C_n x C_m`, every `X_(i,j)^-=0`, and residual maps cannot complete an
   embedding of a packet object.  Equivalently, restriction gives

   ```text
   L_S(Amod) isomorphic to L_S(B) times J(C_n x C_m).   (6.3)
   ```

> **Theorem 6.1 (rectangle multiplier).**  Under conditions 1--4,
>
> ```text
> R_Q(Amod;q)=Gauss(n+m,n)_q R_Q(B;q),
> R_S(Amod;q)=Gauss(n+m,n)_q R_S(B;q).                  (6.4)
> ```

### Proof

From `(6.2)`,

```text
R_Q(B;q)=R_Q(B_0;q)[n]!_q[m]!_q.                       (6.5)
```

Conditions 1--3 and the packet Horn theorem reduce the Q sum over each fixed
core state to `(0.5)`, so

```text
R_Q(Amod;q)=R_Q(B_0;q)[n+m]!_q.                        (6.6)
```

Dividing `(6.6)` by `(6.5)` gives the first formula in `(6.4)`.  Condition 4
and `(3.3)` give the second directly.  No Q/S equality is used.  QED.

The literal opposite theorem exchanges Q and S and uses cotrace-orthogonal
socle rows.

### Corollary 6.2 (iterated rectangle filtration)

Suppose

```text
mod A_0 subset mod A_1 subset ... subset mod A_t         (6.7)
```

is a chain of ideal-quotient inclusions, and every step is a trace-orthogonal
rectangle extension of parameters `(n_l,m_l)` or its opposite.  Then

```text
R_Q(A_t;q)=R_Q(A_0;q)
 product_(l=1)^t Gauss(n_l+m_l,n_l)_q,

R_S(A_t;q)=R_S(A_0;q)
 product_(l=1)^t Gauss(n_l+m_l,n_l)_q.                 (6.8)
```

In particular OP for `A_0` implies OP for `A_t`.  This is the promised
noncircular class of composable iterated rejective packets.

## 7. Scope, provenance, and adversarial audit

1. **Direct sums.**  Section 2 uses traces of every component and proves that
   two coordinate maxima characterize an epic evaluation.  Section 3 uses
   the common essential socle to reduce an embedding into an arbitrary sum
   to a monic component.  No single-summand closure oracle is used.
2. **Circularity.**  The two multipliers in `(6.4)` are proved separately.
   The weighted Q identity `(0.5)` is purely combinatorial, and the S factor
   is the grid-ideal Gaussian.  Ordinary OP for the residual is used only
   after both recurrences are established.
3. **Rejective chains.**  Condition `(6.2)` is stronger than a total or
   cosemisimple rejective chain.  The `k[x]/(x^2)` and `kA_2` fiber failures
   in the 0930/1325 notes show why this strength is necessary.
4. **Arbitrary Iyama rectangles.**  The oriented marked grid alone does not
   imply `(6.1)--(6.3)`.  In particular it does not determine the ambient
   approximation boundary or its closure moments.  The theorem must not be
   cited as an all-minimal-packet result.
5. **Prior identity.**  Equation `(0.5)` was already proved as the branch
   identity underlying the in-degree-one string theorem; it is not a new
   polynomial discovery.  The new contribution here is its exact general
   rejective-packet Horn interpretation and the abstract composability
   theorem `(6.4)--(6.8)`.
6. **Nearby existing class.**  The semisimple-injective `A2/A3/D4` star
   multiplier was already proved in
   `2026-07-11-2310-semisimple-star-bridge-and-legal-circularity.md`.  It is
   not re-claimed here.  The `D4` rank-two support packet is a star analogue,
   not another rectangular interval packet.

The theorem gives a precise pivot criterion for the Iyama campaign.  When a
packet's boundary rows are orthogonal, the Eulerian/Gaussian transfer closes
and composes.  When they are not, one must retain their full boundary moments
as in the 1255 theorem; replacing those moments by `(6.2)` would be the exact
unjustified step.

## Proposed ledger changes

None without owner instruction.  If later recorded, the exact rectangular
Horn calculus `(1.3)--(3.3)`, weighted identity proof `(4.2)--(4.15)`, and
trace-orthogonal multiplier/iteration theorem `(6.4)--(6.8)` are
`proved/agent`.  Keep the assertion that every abstract Iyama rectangle has
such an orthogonal boundary open.
