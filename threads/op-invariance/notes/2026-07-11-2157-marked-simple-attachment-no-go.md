Date: 2026-07-11 21:57 JST
Agent: codex
Type: proof

# Marked simple-attachment compensation for legal rejection pairs

## 0. Outcome

Let `B` be split basic, let

```text
P=e_iB,                 I=D(Be_j),
rad P isomorphic to I/soc I.                         (0.1)
```

Thus `(P,I)` is a legal inverse-rejection pair in the sense of
`2026-07-11-2049-inverse-rejection-amplifier-cage.md`.  The most controlled
one-point attachments cannot create a rooted defect.

> **Marked simple-attachment theorem.**  Let `M` be a simple injective
> right `B`-module such that
>
> ```text
> End_B(M)=k,             Hom_B(M,I)=0,               (0.2)
> ```
>
> and form the source extension
>
> ```text
>              [ k  M ]
> T=B[M]  =    [ 0  B ].                              (0.3)
> ```
>
> Then the old modules `P,I`, inflated to `T`, are again a legal pair and
>
> ```text
> Phi_Q(T,P;q)=[3]_q Phi_Q(B,P;q),
> Phi_S(T,I;q)=[3]_q Phi_S(B,I;q),
> [3]_q=1+q+q^2.                                     (0.4)
> ```
>
> Moreover `T` is representation-finite exactly when `B` is.  Dually, the
> same conclusions hold for a one-point coextension by a split simple
> projective `N` satisfying `Hom_B(P,N)=0`.

Consequently these orthogonal simple attachments preserve the entire legal
rooted defect, up to multiplication by `[3]_q`.  At `q=1` they multiply both
rooted totals by `3`.  They can propagate a counterexample already present,
but they can never manufacture one from an equality case.

This is a marked strengthening of the unrooted simple-injective compensation
theorem in `2026-07-11-1648-one-point-extension-amplifier-wall.md`.  It gives
an infinite deeper-Loewy no-go family: start from any legal equality case and
iterate source/coextension steps satisfying the displayed orthogonality.
The resulting algebras need not remain serial, while the rooted identity is
still exact coefficientwise.

## 1. The two new indecomposables

A right `T`-module is a triple

```text
(V,X,phi),              phi:V tensor_k M -> X.        (1.1)
```

Write

```text
iX=(0,X,0),
S_*=(k,0,0),
P_*=(k,M,id_M).                                      (1.2)
```

Because `M` is simple injective, every nonzero map `M -> X` splits.  Hence

```text
X=M^r direct-sum X_0,          Hom_B(M,X_0)=0.        (1.3)
```

The split hypothesis `End_B(M)=k` makes `GL_r(k)` transitive on the
subspaces of a fixed dimension in `Hom_B(M,M^r)`.  The standard subspace
description of triples therefore splits every `T`-module as a direct sum of
old modules, copies of `S_*`, and copies of `P_*`.  Thus

```text
ind T = i(ind B) disjoint-union {S_*,P_*}.            (1.4)
```

In particular, `T` is representation-finite if and only if `B` is.  This is
an actual indecomposable classification, not a bounded knitting inference.

## 2. The legal pair survives

The old projective stays projective:

```text
e_iT=i(e_iB)=iP.                                     (2.1)
```

The orthogonality in (0.2) makes `iI` injective over `T`.  Here is a direct
check.  Let

```text
(V,X,phi) -> (W,Y,psi)                               (2.2)
```

be a monomorphism and let `(0,a):(V,X,phi)->iI` be a `T`-map.  Extend
`a:X->I` to a `B`-map `b:Y->I` using injectivity of `I`.  For every
`w in W`, the composite

```text
M -> Y -> I,        m |-> psi(w tensor m) |-> b(...) (2.3)
```

vanishes by `Hom_B(M,I)=0`.  Hence `b psi=0`, so `(0,b)` is a `T`-map
extending `(0,a)`.  Therefore `iI` is the old indecomposable injective at
`j`.

The radical of `iP` and the socle quotient of `iI` are simply the inflations
of the corresponding `B`-modules.  Equation (0.1) therefore gives

```text
rad_T(iP) isomorphic to i(I/soc I),                   (2.4)
```

which is precisely legality over `T`.

## 3. Marked quotient side

The quotient-closed classes over `T` have the exact independent description

```text
D,
D union {S_*},
D union {S_*,P_*},             D in L_Q(B).           (3.1)
```

Indeed `P_*` has the unique proper indecomposable quotient `S_*`, and it has
no nonzero old quotient: a map `P_* -> iZ` has old component annihilating
`id_M`, hence is zero.  The complete decomposition (1.4) rules out any
unlisted mixed object, including objects generated only from direct sums.

Membership of the old anchor `iP` depends only on `D`.  Summing the three
new-coordinate weights in (3.1) proves

```text
Phi_Q(T,iP;q)=(1+q+q^2)Phi_Q(B,P;q).                 (3.2)
```

## 4. Marked submodule side

On the submodule side, `S_*` is an independent toggle.  The object `P_*`
may be selected exactly when the old class contains `M`, because

```text
iM subset P_*                                         (4.1)
```

is its unique nonzero proper old submodule.  The direct-sum closure check is
the splitting argument from
`2026-07-11-1648-one-point-extension-amplifier-wall.md`: a submodule of a
sum of old objects and copies of `P_*` splits off its homogeneous injective
`M`-part, leaving an old submodule.

Let

```text
Phi_S(B;I,M;q)
 = sum_{D in L_S(B), I,M in D} q^|D|.                 (4.2)
```

The exact choices of the two new objects give

```text
Phi_S(T,iI;q)
 =(1+q)(Phi_S(B,I;q)+q Phi_S(B;I,M;q)).               (4.3)
```

A split simple injective is a free coordinate of `L_S(B)`: adjoining or
removing it preserves submodule closure, including against submodules of
arbitrary finite direct sums.  Since `Hom_B(M,I)=0`, we have `M` not
isomorphic to `I`; the free toggle preserves the condition `I in D`.
Therefore

```text
Phi_S(B;I,M;q)=q/(1+q) Phi_S(B,I;q).                  (4.4)
```

Substitution in (4.3) gives

```text
Phi_S(T,iI;q)=(1+q+q^2)Phi_S(B,I;q),                 (4.5)
```

proving (0.4).

## 5. Dual statement and counterexample consequence

Apply the theorem to `B^op`.  Vector-space duality sends a split simple
projective `N` over `B` to a split simple injective over `B^op`, and

```text
Hom_(B^op)(DN,DP) isomorphic to Hom_B(P,N).           (5.1)
```

This proves the coextension statement with the orthogonality
`Hom_B(P,N)=0`.

For either attachment, the inverse singleton-rejection theorem constructs a
representation-finite projective-injective insertion over the new legal
base.  Its OP boundary defect is multiplied by

```text
q[3]_q,                                               (5.2)
```

relative to the old rooted defect.  Thus the attachment is a faithful
amplifier only after a defect exists; it is a rigorous no-go for creating the
first OP or weak-OP counterexample.

## 6. Adversarial audit

1. **Direct sums.**  The indecomposable classification (1.4) is obtained
   from the full subspace-category model.  The Q and S closure arguments use
   arbitrary sums; no single-module quotient or submodule oracle is used.
2. **Legality, not only counts.**  Section 2 verifies that the old projective
   and injective remain projective/injective and that the module isomorphism
   (0.1) survives.  The Hom-orthogonality is load-bearing.
3. **Marked freeness.**  Equation (4.4) uses `M not isomorphic to I`; this
   follows from (0.2).  If `M=I`, the factor in (4.3) is `(1+q)^2`, not
   `[3]_q`, so that case is deliberately excluded.
4. **Field scope.**  The proof is over an arbitrary field for split basic
   algebras, with the explicit split condition `End(M)=k` (and dually for
   `N`).
5. **No global claim.**  General one-point attachments have an entire
   subspace category of mixed indecomposables and are not covered.  The
   theorem is a controlled no-go family, not a proof of OP or weak OP.

## Proposed ledger changes

1. Record the marked simple-attachment theorem as `proved/agent`: an
   orthogonal split simple-injective source extension, or its simple-
   projective coextension dual, preserves legality and multiplies both rooted
   polynomials by `[3]_q`.
2. Record the counterexample-search consequence: these representation-finite
   attachments cannot create a first legal rooted defect; at `q=1` they
   multiply both rooted totals by `3`.
