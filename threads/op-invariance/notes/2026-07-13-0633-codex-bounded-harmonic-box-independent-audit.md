Date: 2026-07-13 06:33 JST
Agent: codex
Type: proof

# Independent audit of the bounded-harmonic box theorem and the A3 branching obstruction

## 0. Verdict

**PASS WITH MINOR CLARIFICATIONS** for a basic representation-finite
finite-dimensional algebra over an algebraically closed field, with right
modules.  I independently reconstructed the two bijections claimed in
`2026-07-13-0623-codex-bounded-harmonic-box-and-a3-toggle-obstruction.md`:

```text
L_Q(A) <-> {delta in product_X {0,...,h_X} :
            delta_X<h_X => (Phi^T delta)_X=0},

L_S(A) <-> {epsilon in product_X {0,...,h_X} :
            epsilon_X<h_X => (Phi epsilon)_X=0}.
```

The ceiling support is exactly the closed subcategory, every fixed support
has at most one box state, and no acyclicity hypothesis is used.  The
acyclic two-choice automata and the two A3 obstructions are also correct.

Three clarifications should accompany future citations.

1. The identification
   `X/t_K(X) = (mod A)/[add K](A,X)` is an identification of
   finite-dimensional `k`-vector spaces (via evaluation at `1`), which is
   all the dimension argument needs.
2. A positive box deficit does not imply nonsingularity by elementary
   linear algebra.  It gives a positive integer-valued right additive
   function on the actual factor tau-category; Iyama's strictness theorem
   and then the strict Green theorem imply nonsingularity.
3. In comparing the strict Green row with `k`-dimension, one uses the
   algebraically closed hypothesis: each surviving factor-projective has
   local endomorphism ring with residue field `k`, so its module length is
   its `k`-dimension.  Equivalently, the exact representable mesh has defect
   one at that projective.

These are expository clarifications, not gaps or scope corrections.

## 1. The direct-sum-safe trace and joint-kernel tests

Let `K subset E=ind A` and let

```text
t_K(X)=sum_(Y in add K, f:Y->X) im f,
g_X=dim_k X/t_K(X).
```

If `X in K`, the identity contributes and `g_X=0`.  If `X notin K`, then

```text
g_X=0
iff X=t_K(X)
iff some finite direct sum of objects of K surjects onto X.
```

The last equivalence is important: choose finitely many maps whose images
span the finite-dimensional trace.  Consequently `K` is quotient-closed
if and only if `g_X>0` for every `X notin K`.  Moreover evaluation at `1`
identifies

```text
Hom_A(A,X)/[add K](A,X)  ~=  X/t_K(X)                         (1.1)
```

as `k`-vector spaces.  This proves that the proposed deficit is the genuine
direct-sum-safe factor-Hom deficit, not a single-source quotient test.

Dually put

```text
U_K(X)=intersection_(Y in add K, f:X->Y) ker f,
z_X=dim_k U_K(X).
```

Only finitely many basis maps are needed to form this intersection.  Their
diagonal map embeds `X` into a finite direct sum of objects of `K` exactly
when `U_K(X)=0`.  Hence `K` is submodule-closed if and only if `z_X>0` for
every `X notin K`.  This is the correct direct-sum-safe dual test.

## 2. Q-side reconstruction in arbitrary AR-quiver shape

Write

```text
Phi=I-Theta^++Tau^+,
h_X=dim_k X,
alpha=1_(projective vertices).
```

Exact almost-split sequences and the projective radical boundary give

```text
Phi^T h=alpha.                                                (2.1)
```

Let first `K` be quotient-closed and put `D=E-K`.  Quotient closure makes
`add K` right rejective.  The already source-audited Iyama chain makes the
finite factor

```text
C_D=(mod A)/[add K]
```

strict.  Factor-ladder coverage also excludes an internal zero-middle pair,
so the factor plus Euler matrix is the ambient principal block `Phi_D`.
Applying the exact representable meshes to the factor-Hom vector from
`(1.1)` gives

```text
Phi_D^T g_D=alpha_D.                                         (2.2)
```

Extend `g` by zero on `K` and set `delta=h-g`.  Equations `(2.1)`--`(2.2)`
give

```text
(Phi^T delta)_D=0.
```

Section 1 gives `delta_X=h_X` on `K` and
`0<=delta_X<h_X` on `D`.  This constructs the claimed box state with
ceiling support exactly `K`.

Conversely, take an integral box state `delta` and put

```text
D={X:delta_X<h_X},       g=h-delta.
```

Then `g_D` is a positive integer vector, is zero off `D`, and harmonicity
together with `(2.1)` gives

```text
Phi_D^T g_D=alpha_D.                                         (2.3)
```

If an internal zero-middle pair `X,tau X in D` existed, its ambient column
would be `e_X+e_(tau X)`.  Since ambient `X` is nonprojective, the `X`
equation in `(2.3)` would be

```text
g_X+g_(tau X)=0,
```

contrary to positivity.  Thus `Phi_D` is the actual factor mesh matrix.
Equation `(2.3)` says precisely that `g_D` is a positive integer-valued
right additive function: it has defect one at surviving old projectives and
defect zero at every other factor projective and at every factor
nonprojective.

The finite additive factor is equivalent to `pr Gamma` for the endomorphism
algebra of its additive generator.  Iyama's Theorem XBA `(4)=>(3)` therefore
makes it strict.  Theorem XDC(1) then gives the inverse Green matrix and the
unique expansion

```text
g_X=sum_(p in P intersect D) dim_k C_D(p,X).                   (2.4)
```

Here the displayed `k`-dimension form uses the residue-field observation in
the verdict.  Since `g_X>0` for every `X in D`, every factor object is hit
from an old projective.  By `(1.1)`, or equivalently the audited factor
ladder criterion, no outsider lies in `Fac(add K)`.  Hence `K` is
quotient-closed.

Strictness also makes `Phi_D` invertible.  Thus `(2.3)` has a unique
solution for fixed `D`, proving both injectivity of the box construction and
the claimed uniqueness per below-ceiling support.  Notice that integrality
needed by Theorem XBA is automatic here; unlike the principal-cone
formulation, no rational scaling step is needed.

## 3. S handedness and joint kernels

Apply Section 2 to `A^op` under `k`-duality.  If

```text
U_K(X)=intersection_(Y in add K, f:X->Y) ker f,
```

then annihilator duality gives

```text
D U_K(X) ~= D X / t_(D K)(D X).                               (3.1)
```

Indeed, the annihilator of the joint kernel is the sum of the images of all
dual maps `D Y -> D X`.  Under the matched indecomposable labels,

```text
Phi_(A^op)=Phi_A^T.
```

Therefore the Q harmonicity equation for `A^op` becomes

```text
(Phi_A epsilon)_X=0
```

at every below-ceiling site, where

```text
epsilon_X=h_X-dim_k U_K(X).
```

This independently fixes the handedness:

```text
Q uses Phi^T,                 S uses Phi.                       (3.2)
```

The support, converse, strictness, and uniqueness statements follow from
the Q proof under duality.  This proves the full theorem for arbitrary
representation-finite AR-quiver shape, including oriented cycles.

## 4. Acyclic two-choice automata

Now assume only for this section that the AR quiver is acyclic.  Order its
vertices topologically so every irreducible arrow points from an earlier to
a later vertex.  If `X` is nonprojective, the almost-split sequence supplies
paths from `tau X` through the middle to `X`, so `tau X` is also earlier.
Consequently `Phi` is upper unitriangular.

At vertex `X_j`, the Q equation, when active, has the unique value

```text
delta_(X_j)
 = sum_(Y->X_j) m_(Y,X_j) delta_Y - delta_(tau X_j),           (4.1)
```

with the translation term omitted at projectives.  At a ceiling site there
is no equation.  Hence the exhaustive local rule is exactly:

```text
choose delta_(X_j)=h_(X_j), always;
or choose the value in (4.1), exactly when it lies in [0,h_(X_j)-1].
```

Induction along the topological order proves both generation and uniqueness.
For S, reverse the order and solve the row equation:

```text
epsilon_X=sum_(X->Y)m_(X,Y)epsilon_Y-epsilon_(tau^-1 X),       (4.2)
```

with the last term omitted at injectives.  Thus the automaton claim is
correct.  This argument enumerates the already proved box systems; it does
not assert a pure synthetic-TQ closure theorem.

## 5. Independent A3 check

For the displayed A3-fork matrix and box ceiling

```text
h=(2,1,2,1,3,1),
C_0={0,5}, C_1={1,4}, C_2={2,3},
```

I directly evaluated all

```text
3*2*3*2*4*2=288
```

box vectors on each side.  There are `24` Q states and `24` S states; on
each side every below-ceiling support occurs at most once.  Both ordinary
active-support profiles are

```text
[1,3,5,6,5,3,1].                                             (5.1)
```

The endpoint rotation obstruction is already hand-visible.  For
`D={0,4}`, the Q principal solve is `(1,1)>0`; rotation sends it to
`D'={1,5}`, whose S solve is `(0,1)`, so it is rejected.

The stronger fixed-component-permutation obstruction also reproduces
exactly.  The following three coefficients dispose of all six permutations:

| permutation of Q component coordinates | tested vector | permuted Q | S |
|---|---:|---:|---:|
| `(0,1,2)`, `(2,1,0)` | `(0,1,2)` | 0 | 1 |
| `(0,2,1)`, `(2,0,1)` | `(1,0,1)` | 2 | 1 |
| `(1,0,2)`, `(1,2,0)` | `(0,1,1)` | 1 | 2 |

Thus no fixed permutation of the three tau-component activity coordinates
turns the Q distribution into the S distribution.  Specializing all three
variables to the ordinary rank variable cancels these discrepancies, as
`(5.1)` shows.  This supports exactly the stated conclusion: any eventual
toggle proof must use state-dependent branching packets rather than a fixed
componentwise rotation.

## Proposed ledger changes

None.  The theorem and obstruction pass independently in their stated
scope; no ledger edit is authorized.
