# Local fold detectors prove global independence

Date: 2026-08-26T13:22:02+09:00
Agent: codex
Status: open; the submitted proof failed independent audit

## Audit correction

The local identity for `κ_x` remains correct, but the argument below does not
compute it on every global correction generator or exclude cross-site seam
terms.  The claimed Kronecker property is therefore unproved.  See
[the independent whole-proof audit](2026-08-26-140613-independent-whole-proof-audit.md).

## Result

Fix characteristic two.  For every critical square fold with base `x`, the
exact local coordinates of Claim 12 define a linear detector

```text
κ_x(b_x,z_x)=b_x−z_x.                                  (1.1)
```

Here `b_x` is the cubic return defect and `z_x` is the inserted-seam defect.
After passing to the primitive-relation quotient, the detector annihilates
every global representative-correction column.  On the normalized fold-cycle residues it has
the Kronecker values

```text
κ_x(q_y)=1 if x=y, and 0 otherwise.                    (1.2)
```

Consequently no mesh consequence kills a critical fold line or identifies
two such lines.  If `R(P)` is the finite set of critical fold bases in the ray
category `P`, then the characteristic-two zero-preserving correction
cokernel is canonically

```text
⨁_{x∈R(P)} k·q_x.                                      (1.3)
```

Thus the geometric fold sites, not merely a chosen cokernel basis, are the
intrinsic independent normalization coordinates.  The proof uses only the
two-coordinate fold matrix, endpoint-port transport, and the primitive
relation/bar-boundary interface.  It does not require vertex-disjoint folded
supports.

## 1. The local invariant

At a critical fold, use the notation of Claim 12:

```text
u=βu′δ,       u=r²+b r³,       δβ=z·δrβ,
δrβ≠0,        r⁴=0.                                      (2.1)
```

At the current correction order, the base-port change and the first-cycle
port change are

```text
r ↦ r+c r²,              β ↦ β+d rβ.                    (2.2)
```

Claim 12 computes their complete action, with no higher remainder:

```text
(b,z) ↦ (b+d−2c,z+d).                                    (2.3)
```

Therefore

```text
κ_x(b+d−2c,z+d)=κ_x(b,z)−2c.                             (2.4)
```

In characteristic two, `κ_x` kills both local correction columns.  Notice
that this is stronger than saying that the return coefficient is invariant:
the cycle-arrow column moves the return and seam together, so their
difference is the invariant which survives arbitrary cut choices.

## 2. Every reduced global column is locally one of these two columns

First eliminate the ordinary unit-pivot rows of Claim 19.  Equivalently,
combine a proposed representative change with the unique tree corrections
which restore all earlier collision and zero rows.  Claim 13 transports the
remaining controlling endpoint port through every bitransit interval.  On
reaching the fold, there are only two possible current-layer ports:

- the repeated base port `r`, giving the `c`-column in (2.3);
- a port on the other return side, which transports to the selected first
  cycle port `β` and gives a scalar multiple of the `d`-column.

The transported scalar is irrelevant: in the reduced matrix the two entries
contributed to `(b,z)` are equal.  A third independent current-layer port
would give, after contracting the transport path, a support-minimal
distinct-port rotation carrier attached to the fold.  Claim 18 excludes it.
Corrections not meeting the primitive fold relation contribute zero to both
coordinates.

It follows from (2.4) that, in characteristic two,

```text
κ_x D=0                                                   (3.1)
```

for the reduced global zero-preserving correction map `D`.  Pulling `κ_x`
back through the invertible tree row operations gives the corresponding
detector on the unreduced system.  The assertion is not that an isolated
interior-arrow change already has two visible entries; its compensating tree
propagation creates the seam entry before the fold block is read.

## 3. Pass to primitive relations before applying the detector

The coordinate `b_x` is not taken on the free space of literal defect paths.
It is the coefficient of the primitive closed relation

```text
ξ_x=u−r²
```

after all ordinary collision rows have been removed.  Claim 14 identifies
the primitive binary relation space modulo changes of binary cut with

```text
H₂(bar(P)) ≅ I/(Q⁺I+IQ⁺).                               (4.1)
```

Thus mesh consequences and changes of binary cut have already been divided
out before `b_x` is read.  The class of `ξ_x` lies in the endpoint summand

```text
e_x I/(Q⁺I+IQ⁺) e_x,                                    (4.2)
```

and is nonzero because the fold carrier is support-minimal and primitive.
Different base objects give different semisimple bimodule summands.

The seam coordinate `z_x`, in contrast, is the literal constraint attached
to the distinguished zero pair `(δ,β)`.  Moving the binary cut or changing a
cycle-arrow representative can alter the chosen lift of `ξ_x`, but Claim 13
transports that alteration to the `d`-column `(d,d)` of (2.3).  Radical
whiskers vanish in the primitive top by Claim 14.  Hence (3.1) is independent
of every literal-path and cut choice.  In other words, `κ_x` is defined on the
actual primitive-relation/zero-row correction quotient, not first on the free
path presentation.

This is the promised local two-sided-socle projection: the primitive cubic
and seam rows may acquire arbitrary common transported corrections, but their
difference sees only the order-two residue.

## 4. Kronecker detection

Claim 15 identifies possible residues with balanced-cycle lines, and Claim 18
discards all distinct-port cycles and identifies every support-minimal line
with a square fold.  Ordinary row propagation concentrates the fold residue
at its repeated-return row.  For the fold at `y`, normalize

```text
(b_y,z_y)=(1,0),                                         (5.1)
```

with every other fold coordinate zero.  This representative is `q_y`.

Claim 19 proves that distinct fold relation classes have distinct bases.  The
return part of `q_y` lies in the endpoint summand at `y`, and its normal
representative has no seam defect at another site.  Equations (1.1) and (5.1)
therefore give the Kronecker formula (1.2).

Suppose global corrections or primitive-relation consequences killed or
related critical fold lines:

```text
Σ_y a_y q_y =0                                            (5.2)
```

Apply `κ_x`.  The primitive-relation construction of Section 3, equation
(3.1), and (1.2) give `a_x=0`.  As this holds for every `x`, all coefficients
in (5.2) vanish.  Thus every local critical line survives the global quotient
and the surviving lines are independent.

Conversely, Claim 19 says that support-minimal fold classes span the actual
cokernel.  A noncritical fold has `ε=0` in Claim 12, so its `d`-column clears
the return coefficient in every characteristic.  Therefore only the critical
sites occur, proving (1.3).

## 5. Intrinsic site set

For a square fold at `x`, criticality is the ray-category condition

```text
δrβ≠0.                                                   (6.1)
```

Claim 12 proves that (6.1) is independent of all chosen representatives, and
Claim 19 proves that there is at most one fold relation class at a base.
Hence

```text
R(P)={x : P has the critical square-fold relation at x}  (6.2)
```

is an intrinsic finite set.  Formula (1.3) proves that every one of these
sites supplies its own characteristic-two coordinate and that there are no
additional coordinates.

## Canonical implications

- The isolation problem needed by form theory is closed without proving that
  the full folded quiver supports are vertex-disjoint.
- Characteristic-two filtered normal forms are indexed by genuine subsets of
  the intrinsic set `R(P)`, not by a noncanonical basis of a cokernel.
- The next task is constructive: define the partial-stem multiplication for
  every subset and reduce any associativity failure to one detected fold
  block.
