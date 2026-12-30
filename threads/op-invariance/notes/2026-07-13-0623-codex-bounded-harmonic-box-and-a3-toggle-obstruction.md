Date: 2026-07-13 06:23 JST
Agent: codex
Type: proof

# The bounded-harmonic box model, triangular toppling, and the first branching obstruction

## 0. Outcome

Let `A` be a basic representation-finite finite-dimensional algebra over an
algebraically closed field, let `E=ind A`, and use right modules.  Put

```text
Phi=I-Theta^++Tau^+,
alpha=1_(projective vertices),
beta =1_(injective vertices),
h_X=dim_k X.
```

Thus

```text
Phi^T h=alpha,                    Phi h=beta.                 (0.1)
```

The ambient principal-cone theorem can be made inverse-free and finite.
Write

```text
B_h=product_(X in E) {0,1,...,h_X}.
```

> **Theorem BH (bounded-harmonic box criterion).**  There are
> grade-preserving bijections
>
> ```text
> {quotient-closed K subset E}
>   <-> H_Q={delta in B_h :
>          delta_X<h_X implies (Phi^T delta)_X=0},             (BH-Q)
>
> {submodule-closed K subset E}
>   <-> H_S={epsilon in B_h :
>          epsilon_X<h_X implies (Phi epsilon)_X=0}.           (BH-S)
> ```
>
> In both cases
>
> ```text
> K={X:delta_X=h_X}                 or
> K={X:epsilon_X=h_X}.                                      (0.2)
> ```
>
> In particular,
>
> ```text
> R_Q(A;q)=sum_(delta in H_Q) q^#{X:delta_X=h_X},
> R_S(A;q)=sum_(epsilon in H_S) q^#{X:epsilon_X=h_X}.          (0.3)
> ```

For a fixed support `D=E-K`, the bounded harmonic vector is unique.  On the
Q side its deficit is the direct-sum-safe quotient hole

```text
g_X=h_X-delta_X=dim_k(X/t_K(X));                              (0.4)
```

on the S side it is the dual joint kernel

```text
z_X=h_X-epsilon_X
   =dim_k intersection_(Y in add K, f:X->Y) ker f.            (0.5)
```

When the AR quiver is acyclic, `(BH-Q)` is generated in topological order
by a two-choice triangular rule: put `delta_X=h_X`, or put

```text
delta_X=sum_(Y->X) m_(Y,X) delta_Y-delta_(tau X)              (0.6)
```

when the displayed value lies in `[0,h_X-1]`.  The S system is the reversed
rule.  This is a finite toppling automaton, not a positivity test involving
an inverse or an unbounded ladder.

The gain is structural but does not prove OP.  Equidistribution of the two
stable-configuration sets in `(0.3)` is exactly the remaining OP theorem.
Moreover the most natural local conjugacies already fail on hereditary A3:
the within-`tau`-component endpoint rotation sends the Q-good set `{0,4}`
to the S-bad set `{1,5}`, and no fixed permutation of the three
`tau`-components can preserve the componentwise activity profile.  Thus a
successful toggle map must move activity between components in a
state-dependent branching packet.

## 1. From quotient holes to bounded harmonic vectors

Let `K` be quotient-closed and put `D=E-K`.  For every indecomposable `X`
define the full trace

```text
t_K(X)=sum_(Y in add K, f:Y->X) im f
```

and set

```text
g_X=dim_k(X/t_K(X)),                delta=h-g.                 (1.1)
```

If `X in K`, the identity map occurs in the trace, so `g_X=0` and
`delta_X=h_X`.  If `X in D`, quotient closure says exactly that
`X/t_K(X)!=0`; hence

```text
0<=delta_X<h_X.                                             (1.2)
```

The direct-sum-safe factor-Hom identity gives

```text
X/t_K(X) isomorphic to (mod A)/[add K](A,X).                  (1.3)
```

Quotient closure makes the factor strict.  Its Green formula, with the old
projective wall, therefore gives

```text
Phi_D^T g_D=alpha_D.                                        (1.4)
```

Extend `g_D` by zero on `K`.  Equations `(0.1)` and `(1.4)` imply

```text
(Phi^T delta)_D=0.                                          (1.5)
```

Thus `delta in H_Q`, its below-ceiling support is exactly `D`, and `(1.1)`
is `(0.4)`.

Conversely, let `delta in H_Q`, put

```text
D={X:delta_X<h_X},             g=h-delta.                     (1.6)
```

Then `g_D>0`, `g_K=0`, and

```text
Phi_D^T g_D=alpha_D.                                        (1.7)
```

This positive integer solution also supplies the nonsingularity which is
not assumed in `(BH-Q)`.  First, an internal zero-middle pair

```text
X,tau X in D,                  Theta_D^+ X=0
```

would make the `X` equation in `(1.7)` read

```text
g_X+g_(tau X)=alpha_X=0,
```

which is impossible.  Hence the ambient principal block is the actual
factor Euler matrix.  Equation `(1.7)` is now a positive integer-valued
right additive function on the finite factor `tau`-category, with defect
supported on the old projective wall.  Iyama's positive-additive-function
theorem makes the factor strict.  Its Green formula makes `Phi_D`
invertible, and decomposes `g` as the old-projective Hom-length vector.
Since every coordinate is positive, every factor object is reached from the
old wall.  The factor-ladder/trace criterion then says that `K` is
quotient-closed.

The same Green formula identifies this `g` with `(1.1)`.  Therefore two
vectors in `H_Q` cannot have the same below-ceiling support, and the two
constructions are inverse bijections.  This proves `(BH-Q)`, including
uniqueness and grade `(0.2)`.

## 2. Exact S handedness

For a submodule-closed `K`, put

```text
k_K(X)=intersection_(Y in add K, f:X->Y) ker f,
z_X=dim_k k_K(X),                    epsilon=h-z.               (2.1)
```

Again `z_X=0` on `K`, while submodule closure says `z_X>0` on `D`.
The dual factor-Hom/Green formula is

```text
Phi_D z_D=beta_D.                                             (2.2)
```

Consequently

```text
(Phi epsilon)_D=0.                                           (2.3)
```

The converse is the opposite-algebra version of Section 1: if
`epsilon in H_S`, then `z=h-epsilon` is a positive left additive function
on its support, rules out internal zero-middle pairs, forces strictness and
nonsingularity, and gives submodule closure.  This proves `(BH-S)` and
`(0.5)`.

Thus the handedness is load-bearing:

```text
Q: column/mesh harmonicity       Phi^T delta=0 on active sites;
S: row/reversed harmonicity      Phi epsilon=0 on active sites. (2.4)
```

## 3. The acyclic triangular automaton

Assume the AR quiver is acyclic and choose a topological order
`X_1,...,X_n`.  Then `Phi` is upper unitriangular.  At step `j`, the Q
harmonic equation determines the only possible active value:

```text
a_j=-sum_(i<j) Phi_(i,j) delta_(X_i)
   = sum_(Y->X_j) m_(Y,X_j) delta_Y-delta_(tau X_j).           (3.1)
```

The translation term is omitted at a projective.  The complete Q rule is

```text
delta_(X_j)=h_(X_j),                         always allowed;
delta_(X_j)=a_j,                             allowed iff
                                             0<=a_j<h_(X_j).  (3.2)
```

Every choice sequence gives one element of `H_Q`, and every element of
`H_Q` is obtained uniquely.  Dually, process the vertices in reverse order
and put

```text
b_i=-sum_(j>i) Phi_(i,j) epsilon_(X_j)
   = sum_(X_i->Y) m_(X_i,Y) epsilon_Y-epsilon_(tau^-1 X_i).    (3.3)
```

Then `epsilon_(X_i)` is either its ceiling or the in-range value `b_i`.
This proves the claimed inverse-free toppling description.

The six-vertex sectional diamond from
`2026-07-13-0625-codex-acyclic-tq-linear-green-and-e1-audit.md` illustrates
why the state must be the integer value, not path reachability.  Its matrix
and positive additive vector are

```text
Phi=[ 1 -1 -1  1  0  0 ]        h=(1,2,2,3,1,1),
    [ 0  1  0 -1  1  0 ]
    [ 0  0  1 -1  0  1 ]
    [ 0  0  0  1 -1 -1 ]
    [ 0  0  0  0  1  0 ]
    [ 0  0  0  0  0  1 ].                                   (3.4)
```

Two nonsectional paths minus one mesh relation leave value one.  Direct
application of `(3.2)` and `(3.3)` gives the common active-support profile

```text
[1,3,5,6,5,3,1].                                             (3.5)
```

This last statement is a diagnostic for that synthetic TQ, not an extension
of Theorem BH beyond AR-realizable categories.

## 4. The A3 branching obstruction to component-local toggles

For hereditary A3 with orientation `1->2<-3`, use the established labels
in the principal-cone battery.  Then

```text
Phi=[ 1  0  0  0 -1  1 ]       h=(2,1,2,1,3,1),
    [-1  1 -1  0  1  0 ]
    [ 0  0  1  1 -1  0 ]
    [ 0  0  0  1  0  0 ]
    [ 0  0  0 -1  1 -1 ]
    [ 0  0  0  0  0  1 ],                                   (4.1)

P={0,1,2},              I={3,4,5},
tau(3)=2, tau(4)=1, tau(5)=0.                                 (4.2)
```

The most direct mesh conjugacy rotates each two-vertex `tau`-component:

```text
0<->5,                 1<->4,                 2<->3.           (4.3)
```

It fails at active rank two.  For `D={0,4}`,

```text
Phi_D=[1 -1;0 1],       Phi_D^(-T) alpha_D=(1,1)>0,            (4.4)
```

so `D` is Q-good.  Rotation `(4.3)` gives `D'={1,5}`, but

```text
Phi_(D')=I_2,           Phi_(D')^(-1) beta_(D')=(0,1),         (4.5)
```

so `D'` is S-bad.  Therefore merely moving every harmonic trigger from the
right endpoint `X` of a mesh to its left endpoint `tau X` is not a
conjugacy.

There is a stronger aggregate obstruction.  Let

```text
C_0={0,5},              C_1={1,4},              C_2={2,3}
```

be the `tau`-components and refine the active grade by
`(|D cap C_0|,|D cap C_1|,|D cap C_2|)`.  No fixed permutation of the three
components turns the Q distribution into the S distribution.  The six
permutations are refuted by the following three coefficient checks:

| component reorderings of Q | activity vector | Q count | S count |
|---|---:|---:|---:|
| `(0,1,2)`, `(2,1,0)` | `(0,1,2)` | 0 | 1 |
| `(0,2,1)`, `(2,0,1)` | `(1,0,1)` | 2 | 1 |
| `(1,0,2)`, `(1,2,0)` | `(0,1,1)` | 1 | 2 |

After setting all three component variables equal, these discrepancies
cancel and both ordinary profiles are

```text
[1,3,5,6,5,3,1].                                             (4.6)
```

Thus even in the first real branching control, any bounded-harmonic
involution must exchange activity between `tau`-components in a
state-dependent way.  This is compatible with the packet rather than
pointwise philosophy of the signed-Eulerian notes.

## 5. Scope checks and next gate

The bounded box is finite enough to inspect literally.  The established
controls give the following active/deleted-size profiles from `(BH-Q/S)`:

| control | box vector `h` | Q/S states | common profile |
|---|---|---:|---|
| A3 fork | `(2,1,2,1,3,1)` | `24/24` | `[1,3,5,6,5,3,1]` |
| D4 star | `(4,1,1,1,1,2,2,2,5,3,3,3)` | `192/192` | `[1,4,9,16,23,28,30,28,23,16,9,4,1]` |
| lollipop | `(1,4,2,3,1,2,3)` | `20/20` | `[1,2,3,4,4,3,2,1]` |
| six-vertex sectional diamond | `(1,2,2,3,1,1)` | `24/24` | `[1,3,5,6,5,3,1]` |

For the lollipop the global Theorem BH applies, but the triangular algorithm
does not: its AR quiver has an oriented cycle.  For the sectional diamond the
last line is only the direct synthetic diagnostic explained in Section 3.
These controls rule out a hidden acyclicity assumption in Theorem BH and a
path-only interpretation of `(3.2)`.

In the acyclic single-middle class, the choices in `(3.2)` collapse to the
independent rooted-star blocks proved in
`2026-07-13-0612-codex-acyclic-single-middle-tq-op.md`.  The A3 matrix
`(4.1)` identifies the next gate: a decomposable middle couples several
component states, and its cancellation is invisible after refining by a
fixed `tau`-component permutation.

A general theorem asserting a grade-preserving bijection

```text
H_Q <-> H_S
```

is exactly OP in the stated algebraic scope.  It remains open and must not
be recorded as a reduced lemma.  The useful new target is narrower: construct
a local branching-packet move whose aggregate weight is invariant after all
component variables are specialized to the single rank variable `q`.

## Proposed ledger changes

None without owner instruction.  If recorded, enter Theorem BH as a
`proved/agent` inverse-free reformulation of the one-sided principal-cone
criteria, retain the exact Q=`Phi^T` and S=`Phi` handedness, and record the
A3 component-local toggle obstruction.  Do not record a general mesh-toggle
bijection; it remains OP-strength.
