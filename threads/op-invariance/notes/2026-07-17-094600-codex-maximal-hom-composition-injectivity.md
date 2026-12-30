Date: 2026-07-17T09:46:00+09:00
Agent: codex
Type: proof
Strand: representation-directed zero-flux
Related strands: E-orthogonality, Gate A

# The maximal Hom layer has no composition relations under the effective-Euler gate

## Outcome

Let `A` be a basic representation-directed finite-dimensional algebra over an
algebraically closed field.  Let `E={E_1,...,E_r}` be a set of
indecomposables, put

```text
H_E(i,j)=dim Hom_A(E_i,E_j),
h(M)_i=dim Hom_A(E_i,M),
u(M)=H_E^(-1)h(M),
```

and assume the effective-Euler gate

```text
u(M)>=0 for every M in mod A.                         (G1)
```

If `Y in E` is maximal in the nonzero-Hom order, so that
`Hom_A(Y,E_j)=0` for `E_j` not isomorphic to `Y`, then for every `X in E`
and every module `M` the composition map

```text
mu_(X,Y,M): Hom_A(Y,M) tensor Hom_A(X,Y) -> Hom_A(X,M) (1)
```

is injective.  Thus the entire terminal representable block
`Hom_A(-,Y)|_E tensor Hom_A(Y,M)` embeds in
`Hom_A(-,M)|_E`.

This strictly extends the two-object one-directional brick theorem of
`2026-07-17-020103-claude-eorth-stratum-theorems-and-lstar-reduction.md`:
other objects and arbitrary Hom multiplicity are allowed.  It is a genuine
piece of the open E-orthogonality theorem, not a reformulation of OP.  The
remaining induction problem is to control relations after quotienting by this
embedded terminal projective block.

## Proof

Representation-directedness implies that every indecomposable is a brick and
that the nonzero-Hom relation between distinct indecomposables is acyclic.
Order `E` compatibly and place `Y` last.  Then

```text
H_E = [ H'  b ],       b_i=dim Hom_A(E_i,Y),
      [  0  1 ]
```

so the last coordinate of `H_E u(M)=h(M)` is

```text
u_Y(M)=dim Hom_A(Y,M).
```

For every `X=E_i`, the `X` coordinate and (G1) therefore give

```text
dim Hom_A(X,M)
 = sum_(E_j!=Y) H_E(i,j)u_j(M)
   + dim Hom_A(X,Y) dim Hom_A(Y,M)
 >= dim Hom_A(X,Y) dim Hom_A(Y,M).                    (2)
```

Suppose (1) has a nonzero kernel.  Choose a nonzero kernel tensor of
minimal matrix rank and write it as

```text
sum_(a=1)^m phi_a tensor r_a,
```

where the `phi_a in Hom_A(Y,M)` and the
`r_a in Hom_A(X,Y)` are each linearly independent.  Assemble

```text
r=(r_1,...,r_m)^T: X -> Y^m,
Phi=(phi_1,...,phi_m): Y^m -> M.
```

Then `Phi r=0`.  Put `Z=im r` and `C=Y^m/Z`, giving

```text
0 -> Z -> Y^m -> C -> 0.                              (3)
```

First, `Hom_A(Y,Z)=0`.  Indeed, for `s:Y->Z`, the composite
`Y->Z->Y^m` is a scalar column `(lambda_1,...,lambda_m)^T`, because
`End_A(Y)=k`.  Its composite with `Phi` is zero, hence
`sum lambda_a phi_a=0`; independence of the `phi_a` forces every
`lambda_a=0`, and the inclusion `Z->Y^m` then forces `s=0`.

Applying `Hom_A(Y,-)` to (3) now embeds
`Hom_A(Y,Y^m)=k^m` into `Hom_A(Y,C)`.  Hence

```text
dim Hom_A(Y,C)>=m.                                    (4)
```

Write `c=dim Hom_A(X,Y)`.  Formula (2), applied to `C`, and (4) give

```text
dim Hom_A(X,C)>=c dim Hom_A(Y,C)>=cm.                  (5)
```

But `dim Hom_A(X,Y^m)=cm`, and the nonzero map `r` lies in the kernel
of `Hom_A(X,Y^m)->Hom_A(X,C)`.  The image of that map has dimension at
most `cm-1`; (5) and the long exact sequence of (3) therefore imply

```text
Ext_A^1(X,Z)!=0.                                      (6)
```

If `X` is projective, (6) is already impossible.  Otherwise AR duality
turns (6) into a nonzero stable map `Z->tau X`.  Composing with the
epimorphism `X->Z` induced by `r` remains nonzero, hence gives a nonzero
map `X->tau X`.  Together with the two nonzero radical maps through a
summand of the almost-split middle term

```text
tau X -> theta X -> X,
```

this is an oriented cycle of nonisomorphisms.  That contradicts
representation-directedness.  Thus (1) is injective.

Finally, after choosing a basis of `Hom_A(Y,M)`, (1) for all `X in E`
is exactly componentwise injectivity of the natural transformation

```text
Hom_A(-,Y)|_E tensor Hom_A(Y,M) -> Hom_A(-,M)|_E.
```

This proves the terminal-block statement.

## Scope and next gate

The proof uses all-module effectivity (G1), not the Schur gate.  It uses
abelian images and cokernels, AR duality, and the absence of cycles; the
statement is false for a merely acyclic linear category with zero-composition
relations.  It does not yet prove that the terminal projective block splits,
nor that the quotient functor is another restricted representable.  The next
lemma must show that terminal peeling preserves the same no-relation property
in the factor by the peeled block, or construct the full projective
isomorphism without taking that quotient.

## Proposed ledger changes

- Add the maximal-Hom composition-injectivity theorem at G1 strength in the
  representation-directed algebraically closed scope as `proved/agent`.
- Record it as a strict extension of the two-object one-directional brick
  stratum and as the current terminal-peeling input for E-orthogonality.
- Keep E-orthogonality, weak OP, and graded OP open.
