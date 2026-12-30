Date: 2026-07-15T13:28:47+09:00
Agent: codex
Type: correction
Campaign: universal-op-algebraically-closed
Strand: weak-op-rank-free-full-hulls
Related strands: auslander-coordinates, matrix-image-closure

# Full-colon fixedness, hence coordinate commutation, is field-independent

## Scope correction

Section 2 of
`2026-07-15-132705-codex-coordinate-wall-cross-absorption-by-full-colons.md`
invokes the algebraically closed Auslander coordinate-socle theorem to pass
from coordinate closure to full-colon fixedness.  That invocation is valid but
unnecessary.  Direct trace and pullback arguments prove the two full-colon
fixedness equivalences over an arbitrary field.

Consequently the cross-absorption and commutation theorem of that note holds
for every basic finite-dimensional representation-finite algebra over any
field for which the ledger's ordinary module-category and AR-translation
conventions are in force:

```text
cR=R  implies  c(dR)=dR,
dR=R  implies  d(cR)=cR,
cd=dc=c join d.                                           (0.1)
```

Only the scope sentence in Section 2 and items depending on it are corrected;
the costable-colon construction and absorption proof are unchanged.

## 1. Quotient closure gives full left-colon fixedness directly

Retain

```text
Gamma=End_A(G)^op,
e_X Gamma e_Y=Hom_A(X,Y),
I_C=Gamma e_C Gamma,
P=add(Proj A).
```

Thus the `(U,V)` block of `I_C` consists exactly of maps `U -> V` which
factor through `add C`.  Let `p` be the projective-wall idempotent and assume
`add C` is quotient-closed.

Take a block element

```text
x:U -> V
```

of `(I_C :_l Gamma p Gamma)`.  Choose a projective epimorphism

```text
q:P_0 ->> U.
```

The colon condition says that `xq` factors through an object of `add C`.
Let `Tr_C(V)` be the trace in `V` of all maps from objects of `add C`.
Because `A` is representation-finite and all modules have finite length, this
trace is the image of one map from a finite direct sum of objects of `add C`.
It is therefore a quotient of an object of `add C`, so quotient closure gives

```text
Tr_C(V) in add C.                                        (1.1)
```

Since `q` is epic,

```text
im x=im(xq) subset Tr_C(V).
```

Hence `x` factors through `Tr_C(V)`, and (1.1) gives `x in I_C`.  The reverse
inclusion follows from extensivity of the colon.  Thus

```text
add C quotient-closed
 implies (I_C :_l Gamma p Gamma)=I_C.                   (1.2)
```

Conversely, equality in (1.2) implies equality of primitive-idempotent
support; the direct-sum evaluation criterion identifies that support with
`Fac(C)`.  Hence (1.2) is an equivalence over any field.

After quotienting by `Gamma i Gamma subset I_C`, the same preimage calculation
as in the primary note gives

```text
c(R)=R  iff  L(J_R)=J_R                                  (1.3)
```

without a field restriction.

## 2. Submodule closure gives full right-colon fixedness directly

Let `D` be submodule-closed and let `i` be the injective-wall idempotent.  Take
a block element

```text
x:U -> V
```

of `(I_D :_r Gamma i Gamma)`.  Choose an injective envelope

```text
j:V -> I^0.
```

The right-colon condition says that `jx` factors through some `D^0 in add D`:

```text
U -> D^0 -> I^0.
```

Form the pullback

```text
E=V x_(I^0) D^0.
```

The object `E` embeds in `D^0`; therefore submodule closure gives

```text
E in add D.                                              (2.1)
```

The equality of the two composites to `I^0` lifts `x` to a map `U -> E`, so
`x` factors as

```text
U -> E -> V.
```

Thus `x in I_D`.  Again extensivity gives equality, and primitive support plus
the joint-kernel criterion gives the converse:

```text
add D submodule-closed
 iff (I_D :_r Gamma i Gamma)=I_D.                       (2.2)
```

Descend through `Gamma/Gamma p Gamma` and transport by the covariant
stable--costable equivalence `tau`.  It sends `e_X` to `e_(tau X)`, the
coordinate ideal at `tau^-R` to `J_R`, and the surviving injective boundary
to the idempotent `b` of the primary note.  Therefore

```text
d(R)=R  iff  D(J_R)=J_R                                  (2.3)
```

over any field.

## 3. Consequence and exact limit

Equations (1.3) and (2.3) supply the only input in the primary proof that was
previously scoped to an algebraically closed field.  Lemma 3.1 there is
ring-theoretic, and the support-to-coordinate-ideal step uses only
monotonicity, idempotence, and the whole opposite closure.  Thus (0.1) has the
claimed arbitrary-field scope.

This stronger scope still does not compare the paired image-closed intervals
below a common coordinate core.  Common-core interval balance, weak OP, and
graded OP remain open.

## Proposed ledger changes

- Record the coordinate wall cross-absorption and commutation theorem over an
  arbitrary field, not only the campaign's algebraically closed proof-side
  field.
- Cite the direct trace/pullback full-colon fixedness arguments as the scope
  correction to the algebraically closed invocation in
  `2026-07-15-132705-codex-coordinate-wall-cross-absorption-by-full-colons.md`.
- Keep common-core interval balance and weak/graded OP open.
