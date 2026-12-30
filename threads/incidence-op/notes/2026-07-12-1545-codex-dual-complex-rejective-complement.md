Date: 2026-07-12 13:49 JST
Agent: codex
Type: proof

# The full dual coordinate complex has a rejective complement, but not the OP grade

## Outcome

Use right `A`-modules and the side convention of
`2026-07-12-1500-codex-iyama-coordinate-ideal-reformulation.md`:

```text
G = direct-sum_(X in ind A) X,
Gamma = End_A(G),
I_C = Gamma e_C Gamma,
B_C = Gamma/I_C.
```

For a quotient-closed `C`, the ideal `(I_C)_Gamma` is projective.  The
coordinate sequence

```text
0 -> I_C -> Gamma -> B_C -> 0                           (0.1)
```

is therefore a projective resolution, but it is **not minimal** unless
`C` is empty.  Cancelling its canonical coordinate identity summand and
dualizing gives a precise description of all the information in the full
two-term complex.

There is a positive structural result.  Put

```text
t_C(X) = Tr_(add C)(X),
Q_C = direct-sum_(X in ind A) X/t_C(X),
D_C = ind(add Q_C).                                      (0.2)
```

Then

```text
ker[Gamma -> Hom_Gamma(I_C,Gamma)]
    = Hom_Gamma(B_C,Gamma)
    isomorphic to Hom_A(Q_C,G),                           (0.3)
```

and `D_C` is submodule closed.  Thus the projective-type support of the
kernel really does give a canonical target coordinate state.  Equivalently,
the trace of the left projective kernel in the left regular module is the
left-projective coordinate ideal `Gamma e_(D_C) Gamma`.

But this transform does **not** preserve coordinate rank and is not
injective.  More strongly, on the hereditary incidence algebra

```text
A = k(1 -> 2 <- 3)
```

the quotient-closed state `C={S_1,M_12}` gives the following complete list of
the natural projective/support/annihilator shadows of the dual complex:

| shadow | coordinate set | submodule closed? | size |
|---|---|---:|---:|
| retained projective types of `I_C^*` | `{S_1,M_12}` | no | 2 |
| projective types of the kernel | `{S_2,S_3,M_23}` | yes | 3 |
| vertex support of the kernel | `{S_2,S_3,M_12,M_23,M_123}` | yes | 5 |
| kernel-annihilator coordinate | `{S_1}` | yes | 1 |
| support of `Tr_Gamma B_C` | `{M_12}` | no | 1 |
| transpose-annihilator coordinate | all except `M_12` | no | 5 |

Hence none of the canonical term support, kernel support/annihilator, or
cokernel support/annihilator is a submodule-closed coordinate set of the
required size two.  This is an exact first counterexample to the natural
claim that retaining the **full** transpose complex repairs the coordinate
shadow.  It lies inside hereditary Dynkin incidence algebras, hence inside
the representation-directed and l-hereditary classes.

This is only a counterexample to the proposed mechanism.  It is not a
counterexample to OP or weak OP.

## 1. The canonical minimal cancellation

Write `e=e_C` and `K_C=(1-e)I_C`.  As right modules,

```text
Gamma = e Gamma direct-sum (1-e)Gamma,
I_C   = e Gamma direct-sum K_C.                            (1.1)
```

Indeed `eI_C=eGamma`, because `e` belongs to `I_C`.  Under (1.1), the
inclusion in (0.1) is

```text
id_(e Gamma) direct-sum [K_C -> (1-e)Gamma].               (1.2)
```

For every primitive `e_X` outside `C`, the proper submodule `e_XI_C` of the
indecomposable projective `e_XGamma` is contained in its radical; otherwise
Nakayama would give `e_XI_C=e_XGamma`, hence `e_X in I_C`, contrary to
`X notin C`.  Consequently

```text
0 -> K_C -> (1-e)Gamma -> B_C -> 0                         (1.3)
```

is the minimal projective presentation.  Quotient closure makes `I_C`
right projective, so its direct summand `K_C` is projective.

Let

```text
(-)^* = Hom_Gamma(-,Gamma),
```

which takes right projectives to left projectives.  Dualizing (0.1) gives

```text
0 -> B_C^* -> Gamma -> I_C^* -> Ext^1_Gamma(B_C,Gamma) -> 0.   (1.4)
```

Using (1.1), its two-term middle complex splits exactly as

```text
[Gamma -> I_C^*]
 = [Gamma e --id--> Gamma e]
   direct-sum [Gamma(1-e) -> K_C^*].                       (1.5)
```

Thus the full complex retains the original coordinate `C` only in a
contractible identity summand.  The minimal transpose deletes that summand.
Conversely, if one refuses the cancellation, the projective-type support of
`I_C^*` is exactly `C`: projectivity and generation by `eGamma` show that no
other projective type occurs, while the direct summand `eGamma` supplies
every type in `C`.  Hence the retained term simply returns `C`, which need
not be submodule closed.

No dominant-dimension inference is being used here.  Although `Gamma` is an
Auslander algebra (up to the harmless opposite convention), dominant
dimension at least two does not turn the differential in (1.5) into a
coordinate-ideal inclusion on the other side.

## 2. The kernel is a canonical submodule-closed coordinate shadow

Identify `B_C^*` in (1.4) with the left annihilator

```text
J_C = {u in Gamma : u I_C = 0}.                            (2.1)
```

Regard `u` as a matrix of maps `u_(Y,X):X->Y` between summands of `G`.
An endomorphism in `I_C` has all its component images in the corresponding
traces `t_C(X)`.  Conversely, every map from an object of `add C` into `X`
occurs as a component of an endomorphism of `G` factoring through `add C`.
It follows that (2.1) is equivalent to

```text
u_(Y,X) t_C(X)=0 for every X,Y.                            (2.2)
```

Every component in (2.2) factors uniquely through `X/t_C(X)`, proving the
left-module isomorphism (0.3).  Since `A` is representation finite,
`Q_C belongs to add G`; under the contravariant Yoneda equivalence

```text
Hom_A(-,G):(add G)^op -> Gamma-proj,
```

the kernel `J_C` is therefore left projective.  If

```text
Q_C isomorphic to direct-sum_Y Y^(m_Y),
```

then

```text
J_C isomorphic to direct-sum_Y (Gamma e_Y)^(m_Y),           (2.3)
```

so its indecomposable projective-type support is exactly `D_C`.

We now prove that `D_C` is submodule closed.  Quotient closure of `C` implies
that `t_C(G)` belongs to `add C`: it is the image, hence a quotient, of a
finite direct sum of objects of `C`.  Let `q:G->Q_C` be the quotient.  For
an arbitrary `m`, let `U` be any submodule of `Q_C^m` and form the pullback
`E=(q^m)^(-1)(U)` inside `G^m`.  One has

```text
t_C(E)=t_C(G^m).                                           (2.4)
```

The inclusion from right to left holds because `t_C(G^m)` lies in `add C`
and is contained in `E`.  The reverse inclusion holds because every map from
`add C` to `E`, composed with `E->G^m`, has image in `t_C(G^m)`.  Hence

```text
U isomorphic to E/t_C(E).                                  (2.5)
```

Decompose `E=direct-sum_i E_i` into indecomposables.  Trace is additive, so

```text
E/t_C(E) isomorphic to direct-sum_i E_i/t_C(E_i),           (2.6)
```

and every summand on the right occurs in the defining direct sum `Q_C`.
Thus every submodule of an object of `add Q_C` again belongs to `add Q_C`.
This proves `D_C in L_S(A)`.

The trace of `J_C` in the left regular module is also explicit.  Through
Yoneda, a map

```text
Hom_A(Q_C,G) -> Hom_A(G,G)
```

is induced by precomposition with a map `G->Q_C`; its image consists of maps
`G->G` factoring through `add Q_C`.  Summing all such images gives

```text
Tr_(J_C)(_Gamma Gamma)=Gamma e_(D_C) Gamma.                (2.7)
```

This shows that `D_C` is not an ad hoc closure: it is the intrinsic
trace-coordinate of the kernel in the full dual complex.

There is a second intrinsic submodule-closed shadow.  Its killed-coordinate
set is

```text
A_C = {Y : e_Y J_C=0}
    = {Y : Hom_A(Q_C,Y)=0}.                                (2.8)
```

If `Y'` embeds in `Y`, then `Hom_A(Q_C,Y')` embeds in
`Hom_A(Q_C,Y)`.  Hence (2.8) is submodule closed.  It is precisely the
coordinate obtained from the annihilator of the vertex support of the
kernel.  Neither `D_C` nor `A_C` has the required OP grade in general.

## 3. Exact hereditary-fork counterexample

For `A=k(1->2<-3)`, write

```text
a=S_1,  b=S_2,  c=S_3,
x=M_12, y=M_23, t=M_123.
```

Take

```text
C={a,x}.                                                   (3.1)
```

This is quotient closed: the only nonzero proper indecomposable quotient of
`x` is `a`.  It is not submodule closed because `b` embeds in `x`.

The traces in the four outside indecomposables are

```text
t_C(b)=t_C(c)=t_C(y)=0,
t_C(t)=x,                                                  (3.2)
```

where `x->t` is the evident inclusion.  Consequently

```text
K_C isomorphic to e_x Gamma,
Q_C isomorphic to b direct-sum y direct-sum c^2,
D_C={b,y,c}.                                               (3.3)
```

In particular `D_C` is submodule closed but has size three, whereas `C` has
size two.  Moreover

```text
J_C isomorphic to Gamma e_b direct-sum Gamma e_y
                   direct-sum (Gamma e_c)^2.               (3.4)
```

Its vertex support is all indecomposables except `a`, since these are exactly
the targets receiving a nonzero map from `b+y+c`; its support-annihilator
coordinate (2.8) is `{a}`.

The minimal dual differential is equally concrete.  Under Yoneda it is

```text
Hom_A(t,G) -> Hom_A(x,G),                                  (3.5)
```

given by restriction along `x->t`; the other projective summands of
`Gamma(1-e)` map to zero.  At a coordinate `Z`, its cokernel is

```text
coker[Hom_A(t,Z) -> Hom_A(x,Z)].                            (3.6)
```

The only nonzero cokernel in (3.6) occurs for `Z=x`:

```text
Hom_A(t,x)=0,               Hom_A(x,x)=k.
```

For `Z=a` and `Z=t`, restriction is a nonzero map between one-dimensional
spaces, and `Hom_A(x,Z)=0` for the remaining `Z`.  Therefore

```text
Tr_Gamma(B_C)=Ext^1_Gamma(B_C,Gamma) isomorphic to L_x,     (3.7)
```

the left simple at the Auslander coordinate `x`.  Its support `{x}` is not
submodule closed because it omits `b`; its support complement is also not
submodule closed because it contains `t` but omits the submodule `x`.

Finally, the full nonminimal dual complex is

```text
[Gamma e_a --id--> Gamma e_a]
 direct-sum [Gamma e_x --id--> Gamma e_x]
 direct-sum [Gamma e_b + Gamma e_c + Gamma e_y + Gamma e_t
              -> Gamma e_x],                              (3.8)
```

where the last map has only the component (3.5).  Thus (3.8) explicitly
contains both nonzero cohomologies (3.4) and (3.7).  It is not a projective
presentation of a coordinate quotient on the left, and all its natural
coordinate shadows are exactly those listed in the opening table.

## 4. A2 calibration

For `A=k(1->2)` with `x` having quotient `a` and submodule `b`, the Q-only
state `C={a,x}` has `K_C=0`, kernel `Gamma e_b`, and zero transpose.  The
vertex support of that kernel is `{b,x}`, accidentally an S-state of the
same size.  Thus A2 alone gives a false positive for the full-kernel-support
idea.

The bi-closed state `C={a}` already shows the rank defect: here

```text
Q_C=b direct-sum x,
D_C={b,x},
supp Hom_A(Q_C,G)={a,b,x},
A_C=emptyset,
Tr_Gamma(B_C)=0.
```

Every new kernel/cokernel shadow has size `0`, `2`, or `3`, not the input
size `1`.  The hereditary fork then removes the A2 accident by simultaneously
forcing the retained coordinate to fail S-closure and the new canonical
S-coordinate to fail the grade.

The same A2 calculation proves noninjectivity of the projective-type
transform itself.  The two distinct quotient-closed states satisfy

```text
C={b}:       Q_C isomorphic to a^2,   D_C={a},
C'={a,b}:    Q_(C') isomorphic to a,  D_(C')={a}.           (4.1)
```

The full kernels retain different multiplicities, but passing to a
coordinate **set** necessarily identifies them.

## Route verdict

The full two-term complex does contain more than the transpose cokernel, and
its kernel has a clean representation-theoretic meaning: it produces the
submodule-closed rejective complement `D_C`.  That is the positive theorem.
However, `D_C` is a support **set of a projective with multiplicities**, not
an OP-grade-preserving coordinate mutation.  The fork calculation proves
that none of the standard term, kernel, cokernel, support, or annihilator
coordinates has both required properties.

Any continuation would therefore need an additional operation that selects
a same-cardinality S-state from the differential using data beyond these
intrinsic supports.  Merely saying that the full complex remembers `C` does
not supply such an operation: it remembers `C` in the contractible identity
summand, and `C` itself is not S-closed in (3.1).

## Proposed ledger changes

- Add `proved/agent`: for quotient-closed `C`, the kernel of the full dual
  coordinate complex is `Hom_A(Q_C,G)` with `Q_C` as in (0.2); its
  projective-type support `D_C` is submodule closed, and its trace coordinate
  ideal is `Gamma e_(D_C) Gamma`.
- Add under Dead ends: the full transpose complex does not canonically repair
  the coordinate/rank shadow via its natural term, kernel, cokernel,
  support, or annihilator coordinates.  The hereditary incidence fork with
  `C={S_1,M_12}` is the exact hand counterexample summarized in the opening
  table.
- Keep Incidence OP and weak Incidence OP open; no OP counterexample is
  claimed.
