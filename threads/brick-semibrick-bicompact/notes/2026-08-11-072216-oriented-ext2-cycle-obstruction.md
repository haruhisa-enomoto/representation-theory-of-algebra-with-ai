# The second-order obstruction on a dependency cycle is torsion-to-torsion-free

Date: 2026-08-11T07:22:16+09:00
Agent: codex

## Result

Let `k` be algebraically closed, let `(T,F)` be a bicompact torsion pair in
`mod A`, and fix a directed cycle in one of the dependency graphs of claim
13.  Among the relative-simple factors on the cycle or in its attached
unused branches, there are

```text
C in simp(T),                    B in simp(F)
```

such that

```text
Ext^2_A(C,B) != 0.                                      (1)
```

Thus the unoriented `Ext^2` witness in claim 47 can be sharpened on every
finite dependency cycle: its source may be chosen on the torsion side and
its target on the torsion-free side.  Equivalently,

```text
Ext^1_H(C[-1],B) != 0
```

in the HRS heart `H=F*T[-1]`.

The proof does not sharpen the witness on a cycle-free infinite ray.  There,
the component intersection used in claim 47 may already occur inside the
variety of torsion-free endpoints, and a same-side second extension is not
excluded by the argument below.

## A deformation lemma for cross-extensions

Fix dimension vectors `f,t`.  Let `E(f,t)` be the scheme of short exact
sequences of `A`-modules

```text
0 -> F -> E -> T -> 0,
```

with the underlying vertex spaces identified with fixed spaces of dimensions
`f`, `f+t`, and `t`.  After choosing the evident vector-space splitting, a
point is a pair of representations `(F,T)` together with an off-diagonal
extension cocycle.  Hence the fiber of

```text
p:E(f,t) -> rep(A,f) x rep(A,t)                         (2)
```

over `(F,T)` is the vector space of extension cocycles `Z^1_A(T,F)`.

At a sequence `xi` with endpoints `(F,T)`, the obstruction to lifting `xi`
over a square-zero lifting of its two endpoints is the usual Yoneda
obstruction in `Ext^2_A(T,F)`.  Consequently

```text
Ext^2_A(T,F)=0  ==>  p is smooth at xi.                 (3)
```

This can also be checked directly from a bound-quiver presentation: lift the
two diagonal blocks and solve the linearized relation equations for the
off-diagonal blocks.  Their compatibility class is precisely the two-fold
extension obtained by splicing the endpoint deformation with `xi`; its
class lies in `Ext^2_A(T,F)`.  Vanishing of that group solves every
square-zero lifting problem.  Since (2) is of finite presentation, formal
smoothness gives smoothness.

We use the following component consequence.  Let `Z_F` and `Z_T` be
irreducible subvarieties of the two endpoint varieties.  The generic fiber
of the restriction of (2) to `Z_F x Z_T` is a vector space, so there is a
unique irreducible component dominating `Z_F x Z_T`.  By (3), every point
over `Z_F x Z_T` at which `Ext^2_A(T,F)` vanishes belongs to that dominating
component: smoothness excludes a vertical component at the point.  It
follows that any two such exact sequences have middle terms in one
irreducible subvariety whenever their endpoint pairs lie in the same product
`Z_F x Z_T`.

## Application to a dependency cycle

Use the notation of the cycle proof in claim 47.  Thus the chosen exact
sequences are

```text
0 -> B_i     -> U_i -> Q_i -> 0,
0 -> K_i     -> D_i -> C_i -> 0,
```

and the selected cycle is

```text
B_1 -> C_1 -> B_2 -> ... -> B_r -> C_r -> B_1.
```

Write `R_i` and `S_i` for the direct sums of the unused relative-simple
factors in `Q_i` and `K_i`, respectively, and put

```text
F_0 = direct-sum_i (B_i direct-sum S_i),
T_0 = direct-sum_i (C_i direct-sum R_i),
Q   = direct-sum_i Q_i,
K   = direct-sum_i K_i,

X   = direct-sum_i U_i direct-sum direct-sum_i S_i in F,
Y   = direct-sum_i D_i direct-sum direct-sum_i R_i in T.
```

There are cross-extension presentations

```text
0 -> F_0 -> X -> Q   -> 0,                              (4)
0 -> K   -> Y -> T_0 -> 0.                              (5)
```

The chosen filtrations give degenerations

```text
Q degenerates to T_0,                 K degenerates to F_0.              (6)
```

Choose an irreducible component `Z_F` through `K` and an irreducible
component `Z_T` through `Q`.  Since irreducible components are closed and
invariant under base change, (6) gives

```text
F_0,K in Z_F,                         T_0,Q in Z_T.       (7)
```

Suppose, contrary to (1), that

```text
Ext^2_A(C,B)=0                                        (8)
```

for every torsion relative-simple factor `C` and torsion-free
relative-simple factor `B` occurring in the cycle support.  Vanishing is
preserved under finite extensions in either variable: the long exact Ext
sequences inductively give

```text
Ext^2_A(Q,F_0)=0,                    Ext^2_A(T_0,K)=0.    (9)
```

The two points (4) and (5) therefore lie on the unique component of the
cross-extension scheme dominating `Z_F x Z_T`.  Forgetting the chosen
submodule and quotient is a morphism to the representation variety of the
middle dimension vector.  The closure of the image of that component is
irreducible and contains both `X` and `Y`.  Hence one irreducible component
of the representation variety meets both `F` and `T`.

This contradicts Asai's component-separation proposition for a bicompact
torsion pair.  Therefore (8) is impossible, proving (1).

## Consequences and next obstruction

Every bicompact counterexample whose dependency graph has a cycle carries a
nonzero arrow

```text
C[-1] -> B[1]
```

between relative-simple objects of the HRS heart.  In particular, if either
relative-simple collection is finite, claim 13 forces a cycle and hence
this oriented obstruction.  A proof that the canonical finite boundary
kills these particular torsion-to-torsion-free second extensions would
settle that entire branch.

The remaining cycle-free branch has both relative-simple collections
infinite.  Claim 48 then supplies fixed-label self-extending semibrick
families on both sides, coupled by an infinite dependency ray; the present
deformation argument does not remove that branch.

## Canonical implications

- A finite dependency cycle forces `Ext^2_A(C,B)!=0` for a torsion relative
  simple `C` and a torsion-free relative simple `B` on its finite support.
- If one relative-simple side is finite, every bicompact counterexample has
  such an oriented second-order witness.
- The only branch not covered by this orientation is a cycle-free infinite
  dependency ray with both relative-simple sides infinite.
