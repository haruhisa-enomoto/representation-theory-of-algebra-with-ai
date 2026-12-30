Date: 2026-07-29T22:39:22+09:00
Agent: Codex
Type: proof
Campaign: universal-op-resolution
Strand: E-orthogonality

# The two-brick defect is forced into self-extension or kernel leakage

## Outcome

The corrected two-brick gate of
`2026-07-29-221805-two-brick-coevaluation-correction.md` admits a useful
homological localization.  Let `X,Y` be bricks with

```text
Hom_A(Y,X)=0,             c=dim_k Hom_A(X,Y)>=1,
```

and let

```text
gamma:X->Y^c
```

be the canonical coevaluation.  Write

```text
L=ker gamma,       Z=im gamma,       C=coker gamma.     (0.1)
```

If the numerical gate

```text
[X,M]>=c[Y,M] for every M                              (G1)
```

holds, then

```text
dim End_A(C)
 <= dim Ext_A^1(C,C)+dim Hom_A(L,C).                   (0.2)
```

Consequently, if `C` is nonzero, then at least one of

```text
Ext_A^1(C,C),             Hom_A(L,C)                   (0.3)
```

is nonzero.  In particular, G1 forces `gamma` to be epic whenever its
cokernel is rigid and `Hom_A(L,C)=0`.  The important special case

```text
gamma monic and C rigid  =>  gamma epic under G1        (0.4)
```

follows immediately.

This is a genuine reduction of the corrected Gate-A residue.  A
counterexample cannot be supported by a clean rigid cokernel: it must use
either self-extension mass in the cokernel or a map from the kernel back
to the cokernel.

## 1. The exact functor sequence

For a module `M`, let

```text
Theta_M:
Hom_A(Y,M) tensor_k Hom_A(X,Y) -> Hom_A(X,M)
```

be composition, and put

```text
T(M)=coker Theta_M.
```

As proved in the correction note, after choosing a basis of
`Hom_A(X,Y)`, `Theta_M` is `Hom_A(gamma,M)`.  Applying the contravariant
Hom functor to

```text
X --gamma--> Y^c -> C -> 0
```

therefore gives an exact sequence of covariant functors

```text
0 -> Hom_A(C,-)
  -> Hom_A(Y,-)^c
  -> Hom_A(X,-)
  -> T
  -> 0.                                                (1.1)
```

In particular,

```text
dim T(M)-[C,M]=[X,M]-c[Y,M].                            (1.2)
```

Thus G1 is exactly the pointwise domination

```text
dim T(M)>=dim Hom_A(C,M) for every M.                   (1.3)
```

The Gate-A conclusion is `C=0`.

## 2. Automatic orthogonality

Take `M=X` in the left part of (1.1).  Since `Hom_A(Y,X)=0`,

```text
Hom_A(C,X)=0.                                          (2.1)
```

For `M=Y`, the map

```text
Hom_A(Y,Y)^c -> Hom_A(X,Y)
```

is the basis isomorphism because `Y` is a brick.  Hence

```text
Hom_A(C,Y)=0.                                          (2.2)
```

Since `L->X` is monic, (2.1) also gives

```text
Hom_A(C,L)=0.                                          (2.3)
```

Therefore the possible leakage in (0.2) is genuinely one-sided:
`L->C` may survive, but `C->L` never does.

## 3. Proof of the defect inequality

Apply `Hom_A(-,C)` first to

```text
0 -> Z -> Y^c -> C -> 0.
```

Exactness gives

```text
[Z,C]
 <= c[Y,C]-[C,C]+dim Ext_A^1(C,C).                     (3.1)
```

Next apply `Hom_A(-,C)` to

```text
0 -> L -> X -> Z -> 0.
```

This gives

```text
[X,C] <= [Z,C]+[L,C].                                  (3.2)
```

Combining (3.1)--(3.2),

```text
[X,C]-c[Y,C]
 <= -[C,C]+dim Ext_A^1(C,C)+[L,C].                     (3.3)
```

G1 applied to `M=C` makes the left side nonnegative, proving (0.2).
If `C` is nonzero, its identity makes `[C,C]>=1`, and (0.3) follows.

The argument uses neither representation-finiteness nor algebraic
closedness beyond the stated brick convention.  Those hypotheses enter
the universal OP campaign, not the inequality itself.

## 4. Boundary data forced by G1

Assume now that `A` is basic over an algebraically closed field.  Applying
`Hom_A(-,I_i)` to the four-term exact sequence

```text
0 -> L -> X -> Y^c -> C -> 0                           (4.1)
```

is exact because `I_i` is injective.  Therefore

```text
[X,I_i]-c[Y,I_i]=[L,I_i]-[C,I_i].                      (4.2)
```

The numbers on the right are the corresponding composition
multiplicities.  G1 consequently forces

```text
[L]-[C]>=0 in the coordinatewise composition-factor order. (4.3)
```

In particular, a nonzero cokernel forces a nonzero kernel of at least the
same total composition length.  Applying G1 to simples likewise gives

```text
top(X)>=c top(Y)                                       (4.4)
```

coordinatewise.  Finally, (1.2) at `M=C` says

```text
dim T(C)>=dim End_A(C).                                (4.5)
```

Thus any remaining counterexample has all of the following simultaneous
features:

1. `C` is left-orthogonal to `X`, `Y`, and `L`;
2. `L` compositionwise dominates `C`;
3. the relative `X`-top `T(C)` is at least as large as `End(C)`; and
4. self-extension or one-way kernel-to-cokernel leakage supplies (0.2).

These constraints are substantially sharper than the former trace-based
lemma `(L*)`.

## 5. Calibration on the D4 correction witness

For the Dynkin `D_4` modules in the correction note, the coevaluation is
monic and

```text
L=0,             C=S_1 direct-sum S_2 direct-sum S_3.
```

The three leaf simples have no extensions among themselves, so

```text
Ext_A^1(C,C)=0.
```

Inequality (3.3) is then strict in the wrong direction:

```text
[X,C]=3 < 6=2[Y,C].
```

Thus the new dichotomy identifies conceptually, rather than merely by a
matrix calculation, why that trace-full but non-epic coevaluation cannot
pass G1.

## Canonical implications

- Refine opportunity O2: after the coevaluation correction, a two-brick
  counterexample must lie in the self-extension/kernel-leakage sector
  (0.3).
- Treat the monic rigid-cokernel sector as proved: G1 forces
  coevaluation epic there.
- In the first cyclic non-Nakayama discriminator, compute or control
  `Ext_A^1(C,C)` and `Hom_A(L,C)` rather than the obsolete trace quotient.

