Date: 2026-07-15T17:08:23+09:00
Agent: codex
Type: proof
Campaign: universal-op-algebraically-closed
Strand: full-colon-conservation
Related strands: common-core-pascal-current, signed-incidence

# Ordinary exact-product Dowker complexes are universally simplices

## Outcome

The unlabelled Dowker-complex route for fixed-sandwich shadows is universally
degenerate, for a reason stronger than the computed Hall failures.  On every
common core, exact-product compatibility has a universal vertex on each shore:
the two maximum shadows.  Hence both associated Dowker complexes are full
simplices and have zero reduced homology.

This does not make the fixed-sandwich reformulation useless.  It gives a
canonical cone reduction: any nontrivial signed index must remove the two
maximum shadows and retain information, such as the actual product subspace or
its defect inside the sandwich, which ordinary incidence forgets.

## 1. The two maximum shadows are universally compatible

Let `H` be the costable Auslander algebra, let `U,V` be the two boundary
idempotent ideals, and fix a common core `K`.  Put

```text
L_A=U J_A,       R_B=J_B V,       W=U J_K V
```

for `jA=jB=K`.  The maximum left and right shadows are

```text
L_top=U J_K,                 R_top=J_K V.
```

Coordinate ideals are order preserving and idempotent.  If `A subset K`, then
`J_A subset J_K`; because `J_A^2=J_A`, the ideal containments give

```text
J_A = J_A^2 subset J_A J_K subset J_A,
J_A = J_A^2 subset J_K J_A subset J_A.
```

Thus

```text
J_A J_K=J_A=J_K J_A.                              (1.1)
```

Every state in `j^-1(K)` is contained in `K`.  Applying (1.1) first to `B`
and then to `A` yields

```text
L_top R_B = U J_K J_B V = U J_B V = W,
L_A R_top = U J_A J_K V = U J_A V = W.             (1.2)
```

The last equalities are exactly `jA=jB=K`, by full sandwich-shadow recovery.
Therefore `L_top` is adjacent to every right shadow and `R_top` is adjacent to
every left shadow in the exact-product relation

```text
L_A ~ R_B    iff    L_A R_B=W.
```

No representation-finiteness, field, or special-control hypothesis enters
this argument beyond the established coordinate-ideal model.

## 2. Dowker degeneration

For a finite relation between sets `X` and `Y`, the left Dowker complex consists
of those subsets of `X` having a common neighbor in `Y`; the right complex is
defined symmetrically.  In the present relation, `R_top` is a common neighbor
of every subset of the left shore.  Hence the left Dowker complex is the full
simplex on all left shadows.  Similarly `L_top` makes the right Dowker complex
the full simplex on all right shadows.

Consequently both complexes are contractible and

```text
reduced H_i = 0
```

in every degree and with arbitrary coefficients.  Their ordinary Euler
characteristics are both `1`; equality of these two tautological numbers says
nothing about equality of the shore cardinalities.  Thus neither ordinary
Dowker homology nor an unlabelled common-neighbor Euler characteristic can be
the common-core conservation law.

## 3. What survives the no-go

The proof singles out rather than destroys the next construction.  Delete the
two cone points and decorate each remaining compatible pair by data not
determined by adjacency, for example

```text
L_A R_B subset W,
W/(L_A R_B),
```

or the actual position of `L_A R_B` in the subspace/ideal lattice below `W`.
One may then seek a relative, reduced, or defect-weighted bar/Dowker index.
Such an index is allowed to be OP-equivalent in strength if this extra
structure supplies an independent proof mechanism.  The present theorem only
rules out forgetting the labels and using the ordinary relation complex.

## Adversarial audit

- The statement concerns exact-product compatibility, not the already complete
  containment polarity.
- Universal vertices do not imply Hall's condition.  They coexist with the
  certified loop, D4, and mixed-D5 Hall failures.
- Contractibility of the relation complexes does not imply Q/S count balance;
  their Euler characteristics are `1` regardless of the two shore sizes.
- A cone-reduced, relative, signed, or product-defect-labelled construction is
  not refuted.
- The result is a tool boundary inside an OP-equivalent formulation, not a
  reason to abandon that formulation.

## Proposed ledger changes

1. Under O12, add `proved/agent`: exact-product compatibility always has the
   maximum left and right shadows as universal vertices.
2. Record that both ordinary Dowker complexes are therefore full simplices;
   unlabelled relation homology and Euler characteristic cannot prove shadow
   cardinality balance.
3. Refine the surviving route to a cone-reduced or relative construction which
   retains actual product-subspace/defect labels, rather than treating the
   fixed-sandwich relation as binary incidence.
