# Rank-two boundary mutation forces frequent self-extensions

Date: 2026-08-11T03:25:44+09:00
Agent: codex

## Setup and exact mutation sequence

Let `A` be a basic finite-dimensional algebra over an algebraically closed
field with two simple modules.  Suppose there is an infinite chain of
faithful indecomposable tau-rigid modules as in claim 37, indexed so that

```text
Fac(T_i) covers Fac(T_(i-1)),
P(Fac(T_i))=T_i direct-sum T_(i-1).
```

Let `B_i` be the DIJ brick of `T_i`.  The two-term simple-minded collection
corresponding to `T_i direct-sum T_(i-1)` is

```text
X_i={B_i, B_(i+1)[1]}.                                    (1)
```

Indeed, its unique positive object is `B_i` by claim 37.  Its negative
object is the label on the incoming mutation edge, which is `B_(i+1)`.

Left mutation of (1) at `B_i` gives
`X_(i-1)={B_(i-1),B_i[1]}`.  Asai's explicit simple-minded mutation formula
therefore supplies a monomorphism

```text
0 -> B_(i+1) --f_i--> E_i -> B_(i-1) -> 0,                (2)
```

where `E_i` belongs to `Filt(B_i)` and `f_i` is a minimal left
`Filt(B_i)`-approximation.  In particular,

```text
[B_(i+1)]+[B_(i-1)]=a_i[B_i]                              (3)
```

for the positive integer `a_i` equal to the `B_i`-composition length of
`E_i`.  This is the categorical realization of the rank-two unimodular-ray
recurrence.

The simple-minded orthogonality in (1) also gives

```text
Hom_A(B_i,B_(i+1))=0=Ext^1_A(B_i,B_(i+1)).                (4)
```

## Rigid consecutive labels create a pencil

Assume `Ext^1_A(B_i,B_i)=0`.  Then every `B_i`-filtered object is a direct
sum of copies of `B_i`, so (2) becomes

```text
0 -> B_(i+1) -> B_i^(a_i) -> B_(i-1) -> 0,
a_i=dim_k Hom_A(B_(i+1),B_i).                              (5)
```

Every nonzero map `B_(i+1) -> B_i` is monic or epic: this is the
monic-or-epic property of the two halves of the canonical maximal
semibrick pair.  Since the two bricks are nonisomorphic, their dimensions
are unequal whenever this Hom space is nonzero, so all its nonzero elements
have the same type.

If both `B_i` and `B_(i+1)` are self-extension-free and `a_i>=2`, claim 35
applies using (4): its monomorphism branch uses the rigidity of
`B_(i+1)`, and its epimorphism branch uses the rigidity of `B_i`.  Hence an
infinite semibrick exists.  Therefore, under the contrary assumption,

```text
B_i and B_(i+1) rigid  ==>  a_i=1.                         (6)
```

There cannot be three consecutive self-extension-free labels.  If
`B_(i-1),B_i,B_(i+1)` were all rigid, (6) at `i` and `i-1` and the total
dimensions in (3) would give simultaneously

```text
dim B_i=dim B_(i+1)+dim B_(i-1),
dim B_(i-1)=dim B_i+dim B_(i-2),
```

which is impossible.  Thus every three consecutive boundary labels contain
a brick with a self-extension.

## Finite-global-dimension corollary

If `A` itself is a two-simple minimal brick-infinite algebra of finite
global dimension, it satisfies Enomoto's conjecture.  Otherwise its assumed
counterexample chain above exists.  Each classical tilting module
`T_i direct-sum T_(i-1)` induces a derived equivalence with its endomorphism
algebra `Gamma_i`, which again has finite global dimension.  Under this
equivalence the two simple `Gamma_i`-modules correspond to the two objects
in (1).  The no-loop theorem for finite-global-dimension algebras gives zero
self-Ext for both simples, hence

```text
Ext^1_A(B_i,B_i)=0=Ext^1_A(B_(i+1),B_(i+1))
```

for every `i`.  This contradicts the preceding three-label obstruction.

More generally, the same conclusion holds whenever the simple modules of
all endomorphism algebras on the chain have finite projective dimension.
By derived equivalence this is equivalent to the boundary objects in (1)
being perfect.  Thus a surviving two-simple counterexample has a positive
density of nonperfect, self-extending cover bricks: at least one in every
three consecutive positions.

The exact source inputs are:

- Asai, *Semibricks*, arXiv:1610.05860v5, source lines 1158--1296 and
  2914--2960;
- Adachi--Iyama--Reiten, *tau-tilting theory*, arXiv:1210.1036v4,
  source lines 1018--1042 and 1408--1435;
- Igusa--Liu--Paquette, *A proof of the strong no loop conjecture*,
  arXiv:1103.5361, source lines 68--113.

## Canonical implications

- Consecutive cover bricks on the rank-two chain obey the exact mutation
  sequence (2), not merely the numerical Farey recurrence.
- Three consecutive rigid boundary bricks force a morphism pencil and hence
  an infinite semibrick.
- Enomoto's conjecture holds for two-simple minimal brick-infinite algebras
  of finite global dimension.
- The rank-two residual obstruction requires self-extending nonperfect
  cover bricks with lower density at least one third along the canonical
  chain.
