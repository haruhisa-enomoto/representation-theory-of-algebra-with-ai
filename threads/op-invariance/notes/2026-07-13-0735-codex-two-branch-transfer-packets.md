Date: 2026-07-13 07:35 JST
Agent: codex
Type: proof

# Two branching meshes: connector tensors and the alternating-fan theorem

## 0. Outcome

This note advances the one-branch theorem of
`2026-07-13-0711-codex-normalized-one-branch-tensor-identity.md` in three
directions.

1. It classifies the first ways in which two branching packets can meet.
   A branch endpoint occurring as an arm of the other branch automatically
   produces a reciprocal two-vertex interface.  Under the CBHR no-transitive-
   triangle condition, that interface cannot have an additional shared arm.
2. For the resulting clean reciprocal-arm packet, retaining the two interface
   selections gives an explicit `2 by 2` transfer tensor.  Reversal swaps the
   two side fans and transposes the tensor.  After summing its entries, the
   answer is a symmetric bilinear form.  Thus the scalar one-branch affine
   form does have a matrix-valued continuation in this first interaction.
3. A second theorem handles the serial alternating double fan on any number
   of parallel sigma rails.  Its three-rail member is exactly the AR quiver
   of hereditary `D_4`.  This supplies a factor-ladder proof of the compulsory
   `D_4` control, not an appeal to hereditary OP.

The scalar affine form `X K+tR` from the one-branch theorem is not itself
closed under arbitrary packet composition.  A six-vertex exact control below
shows that two raw endpoint-selection bits are also not a universal state.
The next general gate is therefore a connector state which retains the
positive ladder flux, not only support.

Throughout, `t` grades the deleted set, `r=1+t`, and all marked translation
quivers are finite, acyclic, exact, and multiplicity-free.

## 1. How two branch packets can meet

Let the only branching meshes end at `b_1,b_2`, put

```text
a_j=tau(b_j),             N_j=pred(b_j).
```

All other nonprojective meshes are singleton and nonempty.

### 1.1 Shared arms are projective-injective

If `y in N_1 cap N_2`, exact translation incidence gives four arrows

```text
a_1 -> y -> b_1,          a_2 -> y -> b_2.                 (1.1)
```

If `y` were nonprojective, its incoming arrows from the distinct vertices
`a_1,a_2` would make the mesh ending at `y` a third branching mesh.  The two
vertices are distinct because `tau` is injective.  Dually, if `y` were
noninjective, its two outgoing arrows to `b_1,b_2` would make the reverse mesh
at `tau^{-1}y` a third branch.  Hence

```text
N_1 cap N_2 is contained in P cap I.                        (1.2)
```

Thus shared arms are PI variables.  They can still couple the two Boolean
branch clauses, but they carry no further ladder flux.

### 1.2 A branch-as-arm incidence is reciprocal

Suppose `b_1 in N_2`.  The arrow `b_1->b_2` translates to
`a_2->b_1`; exact incidence in the first mesh then translates that arrow to
`a_1->a_2`.  Equivalently,

```text
b_1 in N_2       implies       a_2 in N_1,                 (1.3)
```

and the common sigma rail contains

```text
a_1 -> a_2 -> b_1 -> b_2.                                  (1.4)
```

If there were also `y in N_1 cap N_2`, then `(1.1)` and `(1.3)` would contain
the transitive triangle

```text
a_2 -> y -> b_1,          a_2 -> b_1.                      (1.5)
```

Consequently the CBHR no-transitive-triangle condition forces

```text
b_1 in N_2       implies       N_1 cap N_2 is empty.       (1.6)
```

This explains the smallest exact scopes.  Through six vertices, the first
CBHR-compatible two-branch interaction is the reciprocal rail `(1.4)` with
one distinct PI arm on each side.  Two branches with the same two arms have
both arms in `P cap I` by `(1.2)` and are already covered by the HSP theorem.

There is a second interaction type: one branch endpoint can equal the
translation source of the other, say `b_1=a_2`.  The hereditary `D_4` packet
has exactly this form.  Several sigma rails can then pass serially through
both branches without sharing a middle vertex.

## 2. The reciprocal-arm `2 by 2` tensor

For integers `c,d>=1`, define `Gamma_(c,d)` as follows.  Its non-PI vertices
are

```text
a_1 -> a_2 -> b_1 -> b_2,
tau(b_1)=a_1,             tau(b_2)=a_2.                    (2.1)
```

There are disjoint PI sets `C_1,C_2`, of sizes `c,d`, and the two branch
meshes are

```text
a_1 -> (a_2 direct_sum C_1) -> b_1,
a_2 -> (b_1 direct_sum C_2) -> b_2.                         (2.2)
```

The arrows in `(2.1)` which occur in `(2.2)` are counted once.  This is an
exact acyclic multiplicity-free marked TQ.  Its projective and injective
walls are

```text
P={a_1,a_2} union C_1 union C_2,
I={b_1,b_2} union C_1 union C_2.                            (2.3)
```

> **Theorem RA.**  The deleted-size Q and S ladder polynomials of
> `Gamma_(c,d)` agree.  With `A=r^c` and `B=r^d`, their common value is
>
> ```text
> F_(c,d)(t)=r [ r^3 A B - t r(A+B) - t^3 ].               (2.4)
> ```
>
> More strongly, the complete Q enumerator conditioned on the selections
> of `(a_2,b_1)` is the matrix
>
> ```text
> T_Q(c,d)=r [ A C                  t r B(A-1)
>              t A C               t^2(C+rB(A-1)) ],       (2.5)
>
> C=rB-t.
> ```
>
> Under the natural reversal identification,
>
> ```text
> T_S(c,d)=T_Q(d,c)^T.                                     (2.6)
> ```

Here the row bit is `1_(a_2 selected)` and the column bit is
`1_(b_1 selected)`; the displayed entries include the weights of those two
vertices.

### Proof

All wall variables are free.  The two nonwall clauses are

```text
b_1 selectable iff a_2 or some member of C_1 is selected,

b_2 selectable iff some member of C_2 is selected,
                    or b_1 and some member of C_1 are selected. (2.7)
```

The first clause is first-layer wall hitting.  For the second, a selected
member of `C_2` hits the wall immediately.  If the only first-layer term is
`b_1`, the next layer is the selected part of `C_1`: the `a_2` term cancels
`tau(b_2)=a_2`.  This proves `(2.7)`.

The variable `a_1` contributes a free factor `r`.  Put `C=rB-t`; this is the
sum over `C_2` with an optional `b_2` exactly when `C_2` is nonempty.  If
`b_1` is absent, the two rows of `(2.5)` are therefore `rAC` and `trAC`.
If `b_1` is present and `a_2` is absent, `C_1` must be nonempty and then
`b_2` is free, giving `tr^2B(A-1)`.  If both interface vertices are present,
the empty `C_1` state contributes `C`, while every nonempty `C_1` state
contributes `rB`; this gives the bottom-right entry.  Formula `(2.5)` follows.

Formal reversal of `Gamma_(c,d)` is `Gamma_(d,c)`: reverse the four-vertex
rail, interchange `C_1,C_2`, and interchange the two interface bits.  This
proves `(2.6)` without a pointwise arm-state assertion.

Finally, summing the four entries of `(2.5)` gives

```text
r[(rB-t)(rA+t^2)+tr^2B(A-1)]
 =r[r^3AB-tr(A+B)-t^3],                                    (2.8)
```

which is symmetric in `A,B`.  This proves `(2.4)` and Theorem RA.  In transfer
language, if `u_c=(r^c,1)^T`, then

```text
F_(c,d)/r = u_c^T [ r^3   -tr
                    -tr   -t^3 ] u_d.                      (2.9)
```

The kernel is symmetric.  Equivalently `(2.9)` is the trace of a product of
two rank-one `2 by 2` boundary matrices, and reversal transposes the factors
and reverses their order.  This is the promised finite connector tensor.

## 3. Why selection bits are not the final state

The vertex-minimal reciprocal-arm object has five vertices: its two branches
share one additional PI arm.  It violates CBHR by `(1.5)`, but is a useful
tensor control.  Put `s=1+t+t^2`.  Its exact interface-conditioned matrices
are

```text
T_Q=[ r s       t^2 r^2
      t r s     t^2 r s ],             T_S=T_Q^T.           (3.1)
```

Thus the transpose phenomenon survives this smallest shared-arm object.
It is not universal, however.  Consider the six-vertex exact TQ

```text
tau(3)=0, tau(5)=1,

0->1->3->5,       0->2->3,       1->2->5,       1->4->5.   (3.2)
```

For the same interface bits `(1,3)`, put

```text
H=t^3+3t^2+2t+1,             s=1+t+t^2.
```

Direct application of the two branch ladder clauses gives

```text
T_Q=[ rH              t^2 r^3
      trH             t^2 rH ],

T_S=[ r^2 s           tr^2 s
      t^2r^2(t+2)     t^2 rH ].                            (3.3)
```

The sums of the four entries agree, but the matrices are not transposes.
The object `(3.2)` again has a shared arm and therefore a transitive triangle;
it is not an AR candidate.  It nevertheless proves that a universal
two-branch transfer cannot remember only the two support bits.  The missing
state is the positive coefficient, or flux, arriving along the common sigma
rail.  The scalar one-branch normal form `XK+tR` had already summed out this
flux, so it cannot simply be multiplied packet by packet.

## 4. Alternating double fans

Let `Delta_h`, `h>=1`, have vertices

```text
p_j -> a -> u_j -> m -> v_j -> z,          1<=j<=h,        (4.1)
```

with all displayed arrows, and translation

```text
tau(u_j)=p_j,       tau(m)=a,
tau(v_j)=u_j,       tau(z)=m.                              (4.2)
```

Thus

```text
P={a,p_1,...,p_h},              I={z,v_1,...,v_h},         (4.3)
```

and the only branching meshes end at `m,z`.  The common vertex `m` is the
first branch endpoint and the translation source of the second.  Every one
of the `h` sigma rails passes through both packets.

> **Theorem AF.**  For every `h>=1`, the Q and S factor-ladder polynomials of
> `Delta_h` agree.  The full deleted set is good on both sides exactly when
> `h>=3`.  In particular `Delta_3` is the hereditary `D_4` AR quiver and
> proves its ladder OP identity.

### 4.1 Exact clauses

For a deleted set write

```text
U={j:u_j selected},       V={j:v_j selected},
k=|U|,                    ell=|V|,       q=|U cap V|.
```

The Q clauses are

```text
u_j  => a,
m    => a and k>=2,
v_j  => m and |U-{j}|>=2,
z    => a,m, ell>=2, and (k-1)(ell-1)>q.                  (4.4)
```

For example, the ladder starting at `z` has successive nonwall coefficients

```text
sum_(j in V) v_j,
(ell-1)m,
sum_(j in U) (ell-1-1_(j in V)) u_j.
```

The coefficient reaching the projective wall `a` is

```text
k(ell-1)-q-(ell-1)=(k-1)(ell-1)-q,                         (4.5)
```

which proves the last clause.  The other clauses are the same calculation
one or two layers earlier.

On the S side, `v_j,z` are free wall roots.  If now `k=|V|`, a selected `m`
requires `k>=1`; a selected `u_j` requires `m` and `V-{j}` nonempty.  For a
selected set `U` of the `u`-vertices, put

```text
h(U,V)=1  iff  |U|>=3,
                  or [|U|=2 and |V|>|U cap V|].            (4.6)
```

Then

```text
a selectable iff m is selected and h(U,V)=1,
p_j selectable iff a is selected and h(U-{j},V)=1.         (4.7)
```

Equations `(4.4)` and `(4.7)` are complete on the two sides.

### 4.2 The aggregate identity

Set

```text
A=r^h,       c_2=binom(h,2),       c_3=binom(h,3),
E=A-1-ht-c_2 t^2-c_3 t^3.                                  (4.8)
```

For Q define

```text
J_2=r^(h-2)+t(r^(h-2)-1-(h-2)t),
J_3=A+t(A-1-ht-3t^2),
J_4=A+t(A-1-ht).                                           (4.9)
```

Conditioning first on `k=|U|` in `(4.4)` gives

```text
F_Q=A[1+tA+t^2(c_2 t^2 J_2+c_3 t^3 J_3+E J_4)].           (4.10)
```

Indeed, for `k=2` only the `h-2` indices outside `U` can occur in `V`, and
`z` requires at least two of them.  For `k=3`, every `v_j` is available, but
the three two-subsets of `U` are exactly the exceptional `z` states.  For
`k>=4`, `z` is available exactly when `|V|>=2`.  These are the three sums in
`(4.9)`.

For S put `c'_2=binom(h-1,2)` and define

```text
K_1=r^(h-1)
    +t[c'_2 t^2 r^(h-2)
       +(r^(h-1)-1-(h-1)t-c'_2 t^2)A],

K_2=A+t[(c_2-1)t^2 r^(h-2)
         +(h-2)t^3 r^(h-1)
         +(c_3-h+2)t^3 A+EA],

K_3=A+t[c_2 t^2 r^(h-2)+(c_3t^3+E)A].                     (4.11)
```

Here `K_1` is the sum over `U` when exactly one `v`-wall root is selected.
For `|U|=2`, exactly `h-2` of the `p`-vertices are then available; for
`|U|>=3`, all are.  When two `v` roots are selected, the state `U=V` is the
unique forbidden two-subset.  Among the three-subsets, the `h-2` sets
containing `V` have `h-1` rather than `h` available `p`-vertices.  This gives
`K_2`.  With at least three selected `v` roots every two-subset is allowed,
which gives `K_3`.  Consequently

```text
F_S=r[A+t(htK_1+c_2t^2K_2+(A-1-ht-c_2t^2)K_3)].           (4.12)
```

Substitute `(4.9)` and `(4.11)` in `(4.10)` and `(4.12)`.  Using

```text
r=1+t,
A=1+ht+c_2t^2+c_3t^3+E,
binom(h,2)(h-2)=3binom(h,3),                               (4.13)
```

and collecting the terms gives `F_Q=F_S`.  More explicitly, if `r` is
temporarily treated as an independent symbol, direct subtraction of the two
displayed expressions factors as

```text
F_Q-F_S=(r-1-t) H_h(t,r)                                  (4.14)
```

for a Laurent polynomial `H_h`; the displayed factors `r^(h-2)` cancel in
the boundary values `h=1,2`, so both sides are ordinary polynomials.  Since
`r=1+t`, `(4.14)` proves the identity.  This is a finite binomial calculation,
not a computational verification.

Finally, the full Q clause at `z` is `(h-1)^2>h`, and the dual terminal clause
has the same threshold.  Both hold exactly for `h>=3`.  This proves Theorem AF.

## 5. The hereditary `D_4` packet

For the outward hereditary `D_4` control in the repository's right-module
conventions, the twelve AR vertices can be labelled

```text
p_j -> a -> u_j -> m -> v_j -> z,          j=1,2,3.        (5.1)
```

In the permanent mesh record these are

```text
a=0, m=8, z=4,
p=(1,2,3), u=(9,10,11), v=(5,6,7).                         (5.2)
```

Thus it is exactly `Delta_3`, not merely a similar packet.  An independent
reconstruction checked the clauses `(4.4)` and `(4.7)` on all `4096` deleted
sets.

There is also a short specialized aggregate calculation.  With

```text
B=t^3+2t^2+t+3,
C=t^3+4t^2+3t+3,
D=t^4+t^3+3t^2+3t+3,
```

the Q and S central-stratum sums are

```text
F_Q/r^3 = 1+tr^3+t^4rB+t^9,
F_S/r^3 = r+t^2C+t^5D.                                    (5.3)
```

Both sides expand to

```text
(1+t^2)^2 [6]_t,             [6]_t=1+t+...+t^5.           (5.4)
```

Therefore

```text
F_Q=F_S=r^3(1+t^2)^2[6]_t=[2]_t[4]_t^2[6]_t.              (5.5)
```

Its coefficient list, in either deleted or kept grading, is

```text
[1,4,9,16,23,28,30,28,23,16,9,4,1].                      (5.6)
```

The two individual branches have the complementary forbidden one-branch
boundary types

```text
(p,i,n;e,f)=(0,0,3;1,0),       (0,3,0;0,1).               (5.7)
```

Each packet supplies exactly the missing boundary exits of the other.  This
is why applying the one-branch normalized identity twice is illegal, while
the combined packet balances.

## 6. Remaining two-branch gate

The results above settle three first regions:

1. branches whose middles lie on the common PI wall are HSP;
2. the clean reciprocal-arm interaction has the exact tensor `(2.5)`;
3. equal parallel rails through adjacent branch endpoints have Theorem AF,
   including actual hereditary `D_4`.

What remains is not merely another Boolean arm sum.  A sigma string can meet
both branch packets after a nontrivial singleton segment, and several such
strings can carry unequal positive coefficients.  The six-vertex control
`(3.2)` proves that endpoint support does not determine the transfer even
before realizability is imposed.  A general two-branch state must therefore
record at least

```text
(endpoint selection, incoming positive ladder coefficient),              (6.1)
```

or an equivalent bounded-harmonic boundary value.  Theorem AF shows that
these flux states can still cancel after the complete cardinality sum; it
does not furnish a pointwise tensor symmetry.

No OP counterexample was found.  The new proved class containing the actual
`D_4` packet and the reciprocal connector tensor are genuine progress, while
all acyclic full-coverage two-branch TQs remain open.

## Proposed ledger changes

None without owner instruction.  If later recorded, Theorem RA and Theorem
AF are `proved/agent`; the bounded checks are audits only.  Do not record the
selection-only `2 by 2` tensor as a general mechanism: `(3.2)` refutes that
strengthening.
