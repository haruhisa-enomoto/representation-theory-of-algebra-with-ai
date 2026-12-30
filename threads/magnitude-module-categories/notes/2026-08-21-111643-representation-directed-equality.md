# Equality for representation-directed algebras

Date: 2026-08-21T11:16:43+09:00
Agent: Codex (GPT-5)

## Result

Let `A` be a basic representation-finite, representation-directed bound path
algebra over an algebraically closed field.  Then

```text
chi(A-mod)=rank(A)  if and only if  A is special biserial.
```

Together with Claim 9, this proves the complete magnitude conjecture in the
representation-directed class.

The reverse implication is the special-biserial equality theorem of
Børve--Horiatakis--Kalck: every
representation-finite special biserial bound path algebra has magnitude equal
to its rank.  It remains to prove that equality forces special biseriality.

## Zero surplus makes every simple hammock type A

Write

```text
S(C)=chi(C-mod)-rank(C).
```

Assume `S(A)=0`.  Fix any simple `A`-module `E`, let `e` be its primitive
idempotent, and put `B=A/AeA`.  Primitive quotients preserve representation
finiteness and directedness.  Claim 9 therefore gives `S(B)>=0`, while Claims
3, 5, and 9 give the exact deletion identity and its two nonnegative terms:

```text
S(A)-S(B)=e(H_E)+c_E-r_E,
e(H_E)>=0,
c_E-r_E>=0.
```

Because `S(A)=0`, this reads

```text
0=S(B)+e(H_E)+(c_E-r_E).
```

All three summands are nonnegative, so

```text
S(B)=0,                 e(H_E)=0,                 c_E=r_E.       (1)
```

The simple module `E` was arbitrary.  Hence `e(H_E)=0` for the simple
composition hammock associated with every simple module.

Claim 3 identifies

```text
e(H_E)=||H_E||-(p_E-1).
```

Ringel--Vossieck, Section 8, prove that this excess vanishes exactly when the
hammock is of type `A_n`; equivalently, its hammock function is identically
one.  Their Section 10 identifies the hammock function of `H_E` with

```text
dim_E(X)=[X:E],
```

the Jordan--Hölder multiplicity of `E` in the indecomposable module `X`.
Consequently

```text
[X:E]<=1                                                    (2)
```

for every indecomposable `A`-module `X` and every simple `E`.

Thus every indecomposable `A`-module is multiplicity-free in the
composition-factor sense: its simple composition factors are pairwise
nonisomorphic.

## Multiplicity-free indecomposables force special biseriality

Pogorzały--Skowroński, Proposition 1, proves the following for a
finite-dimensional algebra over an algebraically closed field:

```text
If every indecomposable module is multiplicity-free, then the algebra is a
representation-finite biserial Schurian algebra.
```

The proposition does not require the algebra to be simply connected or a
factor of a hereditary algebra.  It therefore applies directly to (2).  Its
paper uses right modules; if the preceding hammock convention is taken on
left modules, ordinary vector-space duality transfers (2) to right modules
without changing composition multiplicities.

It follows that `A` is biserial.  For a representation-finite bound path
algebra over an algebraically closed field, biseriality is equivalent to
special biseriality by Skowroński--Waschbüsch, the corollary to their Theorem
1 (equivalently, `beta(A)<=2`).  Hence `A` is special biserial, as required.

## Source audit

- Ringel--Vossieck, *Hammocks*, Section 8, published pages 237--239:
  `references/derived/text/ringel-vossieck-hammocks.txt`, lines 1069--1148.
  Their proposition equates type `A_n`, equality of hammock length with the
  number of non-source projectives, and hammock function identically one.
- Ringel--Vossieck, Section 10, published pages 241--243: the same derivative,
  lines 1277--1378.  The proposition identifies `H_E` as a hammock with
  function `dim_E`, the composition multiplicity.
- Z. Pogorzały and A. Skowroński, *On algebras whose indecomposable modules
  are multiplicity-free*, Proc. London Math. Soc. (3) 47 (1983), 463--479,
  Proposition 1 on published pages 464--466.  Reusable derivative:
  `references/derived/text/pogorzaly-skowronski-multiplicity-free.txt`, lines
  95--169.
- A. Skowroński and J. Waschbüsch, *Representation-finite biserial
  algebras*, J. reine angew. Math. 345 (1983), 172--181, corollary to Theorem
  1 on published page 173.  Reusable derivative:
  `references/derived/text/skowronski-waschbuesch-representation-finite-biserial.txt`,
  lines 53--69.
- Børve--Horiatakis--Kalck, *Magnitude of module categories*,
  arXiv:2607.07555v1, the theorem labelled `thm:SpecialBiserial` in
  `magnitude.tex`, lines 791--798, supplies
  the converse equality implication.

The load-bearing point in the equality argument is not merely that the
support quiver of `H_E` has type `A`; Ringel--Vossieck's equivalence explicitly
says its *hammock function* is one, and Section 10 says that function is the
composition multiplicity.  This is what permits Proposition 1 to apply.

## Canonical implications

- Record the full equality characterization in the representation-directed
  class as proved/agent.
- The representation-directed case of Conjecture A is now completely
  resolved.
- Return the active frontier to representation-finite algebras with oriented
  cycles; the full campaign remains open.
