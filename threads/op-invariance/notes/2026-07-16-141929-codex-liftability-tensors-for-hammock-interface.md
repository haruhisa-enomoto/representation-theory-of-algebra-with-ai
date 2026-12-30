Date: 2026-07-16T14:19:29+09:00
Agent: codex
Type: theory
Campaign: representation-directed-op
Strand: framed-tau-transport
Related strands: hammocks, one-point-extension, mesh-ladders

# Base-dependent hammock closure is controlled exactly by Yoneda liftability tensors

## Outcome

The state-dependent trace datum forced by
`2026-07-16-141634-codex-a3-hammock-shadow-gluing-no-go.md` has a canonical
linear description.  Fix the simple-source deletion

```text
mod B -> mod A,       B=A/Ae_iA,
```

and a selected set `T` of objects in the full simple hammock.  For a target
hammock object `Y`, the Q-side old base can complete the trace from `T`
exactly through the kernel of the connecting homomorphism

```text
Hom_B(X,C_T(Y)) -> Ext_A^1(X,W_T(Y)),                  (0.1Q)
```

where

```text
W_T(Y)=tr_T(Y),       C_T(Y)=Y/W_T(Y).                 (0.2Q)
```

This formula applies when `C_T(Y)` is old; if it is not old, no old base can
complete the trace.  Dually, put

```text
K_T(Y)=intersection_(f:Y->T) ker f,
Z_T(Y)=Y/K_T(Y).                                       (0.2S)
```

When `K_T(Y)` is old, the S-side old base kills this residual kernel exactly
through the kernels of

```text
Hom_B(K_T(Y),X) -> Ext_A^1(Z_T(Y),X).                  (0.1S)
```

Thus the complete old/hammock interface is not a support relation but a
finite family of subspaces of Hom, functorial in the old object `X`.  I call
these the **Q- and S-liftability tensors** of `(T,Y)`.  They are defined by
the actual extension classes in (0.2), so they retain exactly the map-level
information lost by the additive hammock quotient.

This is a genuine sharpening of the full-hammock frame, not a proof of OP.
AR duality transposes the connecting maps into stable composition maps, and
Scheuer supplies their canonical pullback representative at every crossed
wall.  The open problem is to propagate these tensors through Iyama's finite
mesh ladders and prove their aggregate graded balance.

## 1. Q-side liftability

Let `D subset ind B` be quotient-closed and let `T` be any set of hammock
objects.  For a hammock target `Y`, put

```text
W=tr_(add T)(Y),       C=Y/W,                           (1.1)
```

and denote the extension class of

```text
xi: 0 -> W -> Y -> C -> 0                              (1.2)
```

by `[xi] in Ext_A^1(C,W)` whenever `C` is old.  Applying `Hom_A(X,-)` for an
old indecomposable `X` gives

```text
Hom_A(X,Y) -> Hom_B(X,C)
  ->[delta_X^xi] Ext_A^1(X,W).                         (1.3)
```

The image of the first arrow is precisely

```text
L_Q^(T,Y)(X):=ker delta_X^xi.                          (1.4)
```

Equivalently, it consists of the maps `X -> C` whose pullback of (1.2)
splits, hence which lift to `Y`.

Let

```text
ev_D^Q:
direct_sum_(X in D) X tensor_k L_Q^(T,Y)(X) -> C       (1.5)
```

be the evaluation map.  Repetitions are built into the tensor factors.  The
old trace and the hammock trace fill `Y` exactly when

```text
tr_D(Y)+W=Y
iff ev_D^Q is epic.                                    (1.6)
```

Indeed the image in `C` of `tr_D(Y)` is the sum of the images of precisely
the liftable maps (1.4).

If `C` is not old, then applying the exact functor `Hom_A(P_i,-)` to
`W -> Y -> C` shows that `Hom(P_i,W) -> Hom(P_i,Y)` is not surjective.  Every
map from an old object has zero `P_i`-component, so no choice of `D` can make
`tr_D(Y)+W=Y`.  Therefore (1.4)--(1.6), together with this zero case, give a
complete and direct-sum-safe description of every base-dependent Q Horn
clause.

The unary old quotient `q(Y)` is only the special case `T=empty` after taking
the maximal old quotient.  The inward-`A_3` witness has the same unary
shadows for both bases but different values of (1.5), which is why the unary
LDU factor cannot see it.

## 2. S-side liftability

Let `D subset ind B` now be submodule-closed.  For a hammock target `Y`, put

```text
K=intersection_(f:Y->add T) ker f,       Z=Y/K.         (2.1)
```

If old maps `Y -> add D` together with maps to `add T` have zero joint
kernel, then their restrictions embed `K` into an old module.  Exactness of
`Hom_A(P_i,-)` forces `K` itself to be old.  Thus `K in mod B` is necessary.

Assume it.  The sequence

```text
zeta: 0 -> K -> Y -> Z -> 0                            (2.2)
```

gives, after applying `Hom_A(-,X)` for `X in ind B`,

```text
Hom_A(Y,X) -> Hom_B(K,X)
  ->[partial_X^zeta] Ext_A^1(Z,X).                     (2.3)
```

Define

```text
L_S^(T,Y)(X):=ker partial_X^zeta.                      (2.4)
```

These are exactly the maps `K -> X` which extend across the monomorphism
`K -> Y`.  The restriction evaluation

```text
ev_D^S:
K -> direct_sum_(X in D) X tensor_k D L_S^(T,Y)(X)    (2.5)
```

is monic exactly when

```text
K intersection intersection_(f:Y->add D) ker f=0.     (2.6)
```

Hence (2.4)--(2.6), with the necessary oldness of `K`, give the exact
base-dependent S Horn clauses.

Equations (1.4) and (2.4) are the two orientations of the same kind of
extension boundary: Q asks which maps to an old cokernel lift, while S asks
which maps from an old kernel extend.

## 3. AR interpretation of the tensors

For a nonprojective old `X`, AR duality identifies

```text
D Ext_A^1(X,W) = stableHom_A(W,tau X).                 (3.1)
```

Thus the transpose of the Q connecting map in (1.3) is a stable composition
map out of `W` toward the translate `tau X`.  If `tau X` remains old, this is
an interior old-ladder term.  If `tau X` crosses into the hammock, it is
exactly a crossed-wall term of the mesh identity

```text
K e_X=K^T e_(tau X).                                   (3.2)
```

The dual statement applies to (2.3).  Consequently the distinction between
interior and crossed translations in the positive-LDU note is exactly the
distinction between representable old terms and stable Hom terms in the
liftability tensors.

For a crossed projective-boundary hammock object, Scheuer's Theorem 5.1
realizes the relevant extension by the pullback

```text
0 -> tau X -> middle -> X -> 0
       ||          |      |
0 -> tau X -> g(tau X) -> S_i -> 0.                   (3.3)
```

Therefore the wall value of (1.3) is not merely existential: (3.3) gives a
canonical map representative.  Iyama's radical-layer/essential-ladder
calculus resolves the stable composition in (3.1) into finitely many mesh
steps.  This supplies an exact construction route for transporting
`L_Q^(T,Y)` to an S-oriented annihilator tensor.

What is not proved is that the transported annihilator tensor is realized by
the coordinate kernel data (2.4) with the same selected-set grading.  That
is the interior coordinate-realization gate already identified in the
campaign, now stated directly in the source-deletion variables.

## 4. Exact remaining comparison

For each packet state `(T,Y)`, a successful number-free comparison must:

1. factor the extension classes (1.2) through the crossed-wall pullbacks
   (3.3) and the finite interior AR ladder;
2. transpose every connecting map using (3.1), without replacing its kernel
   by its dimension or support;
3. identify the resulting stable-composition annihilator with the extendable
   map space (2.4) of a coordinate S state;
4. prove that the assembly preserves the number of selected indecomposable
   coordinates, even though it may move contributions between old bases as
   in inward `A_3`.

The hammock mark bound `[X:S_i]<=6` bounds the local vector-space rank at
each wall, while Iyama's ladder handles unbounded length.  Hence this target
does not introduce an induction or census by the total number of
indecomposables.

Correctness status:

- the liftability-kernel descriptions (1.3)--(1.6) and (2.3)--(2.6) are
  `proved/agent`;
- the AR-duality and Scheuer pullback inputs are literature results already
  pinned in the campaign;
- the coordinate realization and aggregate graded comparison remain open.

## Proposed ledger changes

1. Replace the vague phrase ``retain the base trace map'' by the exact Q/S
   liftability tensors, kernels of the connecting maps (0.1Q)--(0.1S).
2. Record their AR interpretation: their transposes are stable composition
   maps, with crossed terms canonically represented by Scheuer pullbacks and
   interior terms resolved by Iyama ladders.
3. State the remaining theorem as coordinate realization of the transported
   liftability tensors with grading preservation; dimensions, supports, and
   unary shadows are insufficient.
