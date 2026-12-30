Date: 2026-07-11 15:10 JST
Agent: codex
Type: proof

# Q7 audit: pretorsion residual rigidity

## Verdict

**Pass.**  Over a representation-finite finite-dimensional algebra, either
one of the residual equalities

```text
partial(T) = F,                 nabla(F) = T
```

for a pretorsion theory `(T,F)` forces `T intersect F=0`, hence forces an
ordinary torsion pair.  Both strict-length arguments independently
reconstruct.  The torsion-locus characterization, exclusion of nonclassical
stable residual pairs, nested-torsion endpoint recovery, and the scoped
minimal-partner corollary follow.

The representation-finite hypothesis is genuinely used: it supplies a
maximum composition length among indecomposables.  The proof works under the
slightly weaker bounded-indec-length hypothesis, but finite length alone does
not give the required contradiction.

## Inputs from Q6

For a pretorsion theory, Q6 established

```text
r(X) = r(t(X)),
nabla(F)   = add{r(T_0) : T_0 in T},
partial(T) = add{F_0/t(F_0) : F_0 in F}.
```

Trace and reject preserve finite direct sums.  Therefore an indecomposable
summand in either residual support can be traced back to an indecomposable
object in the indicated half.

## The `nabla(F)=T` direction

Assume `nabla(F)=T` and choose a nonzero indecomposable `Z_0 in Z=T intersect
F`.  Since `Z_0 in F`, its identity is one of the maps used in the reject,
so `r(Z_0)=0`.

The residual-support identity and `T=nabla(F)` give an indecomposable
`T_1 in T` such that `Z_0` is a summand of `r(T_1)`.  The reject is proper.
Indeed, if `r(T_1)=T_1`, indecomposability would give `T_1 isomorphic to Z_0`,
contradicting `r(Z_0)=0`.  Hence

```text
length(Z_0) <= length(r(T_1)) < length(T_1).
```

Apply the same argument to `T_1`.  There is an indecomposable `T_2 in T`
with `T_1` a summand of `r(T_2)`.  If `r(T_2)=T_2`, then `T_2 isomorphic to
T_1`, which would imply `r(T_1)=T_1`, contradicting the preceding properness.
Thus

```text
length(Z_0) < length(T_1) < length(T_2) < ... .
```

Representation-finiteness makes this impossible.

## The dual `partial(T)=F` direction

Assume `partial(T)=F` and again choose nonzero indecomposable `Z_0 in Z`.
Now `t(Z_0)=Z_0`.  The dual residual-support identity gives an
indecomposable `F_1 in F` such that `Z_0` is a summand of
`F_1/t(F_1)`.

Here `t(F_1)` is nonzero.  Otherwise indecomposability would give
`F_1 isomorphic to Z_0`, contradicting `t(Z_0)=Z_0`.  Consequently

```text
length(Z_0) <= length(F_1/t(F_1)) < length(F_1).
```

Iterating, choose indecomposable `F_{i+1}` with `F_i` a summand of
`F_{i+1}/t(F_{i+1})`.  If `t(F_{i+1})=0`, then `F_{i+1} isomorphic to F_i`,
contradicting the already established `t(F_i) != 0`.  This produces the
same impossible strictly increasing length sequence.

Thus either residual equality forces `Z=0`.  With `Z=0`, relative kernels,
cokernels, and trivial morphisms are ordinary kernels, cokernels, and zero
morphisms, so the pretorsion theory is an ordinary torsion pair.  Conversely,
for an ordinary torsion pair `(T,F)`, the standard decomposition gives
`partial(T)=F` and `nabla(F)=T`.  All four conditions are therefore
equivalent.

## Corollary: the residual partner is pretorsion only on the torsion locus

For quotient-closed additive `T`, `partial(T)` is submodule-closed: a
submodule of `X/t(X)` is `X'/t(X')`, where `X'` is its inverse image and
`t(X')=t(X)`.  Thus `(T,partial(T))` is eligible for the theorem.  If it is
pretorsion, rigidity makes it an ordinary torsion pair and `T` a torsion
class.  Conversely, when `T` is a torsion class,

```text
partial(T) = T^perp,
```

and `(T,T^perp)` is its ordinary torsion pair.  Dually,
`(nabla(F),F)` is pretorsion exactly when `F` is torsion-free.

## Corollary: nonclassical stable residual pairs

A stable residual pair satisfies both residual equalities.  In the
representation-finite scope, if it were pretorsion, rigidity would make it
ordinary.  Hence every nonclassical stable residual pair is excluded.

The named examples are consistent with, but are not inputs to, this proof:

- the radical-square-zero head-tail construction independently reconstructs:
  radical layers are supported on arrow heads, residual tops on arrow tails,
  and the overlap consists exactly of internal vertices; an oriented
  length-two walk makes it nonclassical;
- the stored QPA certificate records stable/pretorsion counts `13/12` for
  radical-square-zero `A_3`, `9/5` for the lollipop, and `52/46` for the
  commutative square, with zero nonzero-overlap stable pretorsion pairs in
  each case;
- the experiment forms stable pairs by the literal two equalities and tests
  pretorsion by Q6's two conditions.  These finite computations calibrate the
  theorem; they do not replace the length proof.

## Corollary: nested torsion pairs

Let `(T_i,F_i)` be ordinary torsion pairs with `T_2 <= T_1`.  Order reversal
gives `F_1 <= F_2`.  For the pair `(T_1,F_2)`, the reject for `F_2` is the
torsion radical `t_2`, while its trace is `t_1`.  Hence

```text
r(t_1(X)) = t_2(t_1(X)) = t_2(X) = r(X),
f_2(t_1(X)) = t_1(X)/t_2(X) = t_1(X/t_2(X)).
```

Q6 therefore proves directly that `(T_1,F_2)` is pretorsion, without using
the CF construction theorem as a black box.  Its canonical flag is

```text
0 <= t_2(X) <= t_1(X) <= X,
```

and ordinary torsion theory gives

```text
partial(T_1)=F_1,              nabla(F_2)=T_2.
```

The advertised criterion

```text
nabla(F_2) <= T_1    iff    partial(T_1) <= F_2
```

is therefore just the standard equivalence `T_2<=T_1` iff `F_1<=F_2`.

## Corollary concerning the experimental minimal partner

Where a least pretorsion partner `phi(T)` is defined,

```text
phi(T)=partial(T)    iff    T is a torsion class.
```

The forward implication is rigidity.  For the reverse implication, if `T`
is torsion then `partial(T)=T^perp` is a partner.  Moreover every pretorsion
partner `F` contains `T^perp`: for `X in T^perp`, one has `t(X)=0`, and Q6
then gives `r(X)=r(t(X))=0`, so `X=f(X) in F`.  Thus `T^perp` is the least
partner and `phi(T)=T^perp=partial(T)`.  This argument does not assume the
open general intersection-closure conjecture.

## Scope and literature

No new literature theorem is needed beyond the Q6 definitions already
source-audited.  The nested-pair assertion and the necessary containment
`T^perp<=F` were rederived from Q6 rather than imported from CF/CFY.  The
computational scope quoted above is exactly the scope stored in
`data/pretorsion_residual_qpa.json` and summarized in
`results/pretorsion_residual_qpa.md`.

## Proposed ledger changes

- Record Q7 as **pass** in `result-audit` and advance to Q8.
- Add independent Q7 verification provenance to `pretorsion-partner` rows
  4--7 and 15.
- Add the same provenance to the cross-reference in `residual-cambrian` row
  21; do not alter that thread's parked research status.
