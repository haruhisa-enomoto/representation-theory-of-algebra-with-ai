# Rigid morphism pencils produce infinite semibricks

Date: 2026-08-11T02:33:45+09:00
Agent: codex

## Result

Let `A` be a finite-dimensional algebra over an algebraically closed field
`k`, and let
`X,Y` be bricks with

```text
Hom_A(Y,X)=0,       Ext^1_A(Y,X)=0.                         (1)
```

There are two dual pencil criteria.

1. Suppose `Ext^1_A(X,X)=0`, `dim_k Hom_A(X,Y)>=2`, and every nonzero
   map `X -> Y` is a monomorphism.  For a two-dimensional subspace
   `V subset Hom_A(X,Y)` and `[f] in P(V)`, put `Z_f=coker f`.  Then

   ```text
   {Z_f | [f] in P(V)}
   ```

   is an infinite semibrick.

2. Suppose `Ext^1_A(Y,Y)=0`, `dim_k Hom_A(X,Y)>=2`, and every nonzero
   map `X -> Y` is an epimorphism.  For `[f] in P(V)`, put `K_f=ker f`.
   Then

   ```text
   {K_f | [f] in P(V)}
   ```

   is an infinite semibrick.

In particular, these configurations cannot occur over an algebra satisfying
the negation of Enomoto's conjecture.

Apply this to the strict minimum-rank contraction in claims 33--34.  Let

```text
T --p--> B --u--> I --i--> T
```

factor a minimum-rank endomorphism of `T`, where `B` and `I` are bricks,
`u` is a proper epimorphism, and `Hom_A(I,B)=0`.  Every nonzero map
`h:B -> I` is automatically an epimorphism.  Consequently, in a
counterexample to Enomoto's conjecture one must have

```text
dim_k Hom_A(B,I)=1
or Ext^1_A(I,B) != 0
or Ext^1_A(I,I) != 0.                                      (2)
```

Thus every strict contraction with a multidimensional quotient space must
pay for it by a backward extension or a self-extension.

## Proof

For the monomorphism criterion, fix nonzero `g in V` and write
`H=Hom_A(X,Y)`.  Then

```text
0 -> X --g--> Y --q_g--> Z_g -> 0.                          (3)
```

Applying `Hom_A(Y,-)` and using (1) gives

```text
Hom_A(Y,Z_g)=k q_g.                                        (4)
```

Applying `Hom_A(X,-)` and using `Ext^1_A(X,X)=0` gives

```text
Hom_A(X,Z_g)=H/k g.                                        (5)
```

Now apply `Hom_A(-,Z_g)` to the analogous sequence for `f`.  By (4)--(5),
the beginning of the resulting exact sequence is

```text
0 -> Hom_A(Z_f,Z_g) -> k --delta_(f,g)--> H/k g,
```

where `delta_(f,g)(1)` is the class of `f`.  If `[f]!=[g]`, this map is
injective and `Hom_A(Z_f,Z_g)=0`.  If `[f]=[g]`, it is zero and
`End_A(Z_f)=k`.  Hence the cokernels are pairwise Hom-orthogonal bricks.
The projective line `P(V)` is infinite because `k` is infinite.

The epimorphism criterion is the dual statement, applied to the
monomorphisms `D(Y) -> D(X)`; the cokernel of `D(f)` is `D(K_f)`.

For the contraction consequence, let `s=dim_k I`, the minimum nonzero rank
in `End_A(T)`.  If `0!=h:B -> I`, then

```text
i h p in End_A(T)
```

is nonzero and has rank at most `s`.  Minimum rank forces equality, so `h`
is epic.  If all three alternatives in (2) failed, the epimorphism pencil
criterion with `X=B` and `Y=I` would produce an infinite semibrick, contrary
to the counterexample assumption.

## Canonical implications

- A two-dimensional rigid mono- or epimorphism pencil is a direct local
  mechanism for producing the infinite semibrick sought by Enomoto's
  conjecture.
- In the strict centralizer-contraction branch, it is enough to prove that
  one contracted brick is rigid, has no extension by its DIJ source, and
  admits two independent quotient maps.  The repaired campaign no longer
  needs a dimension lower bound for the DIJ source to use this mechanism.
