# Correction: internal-gap and outer-piece one-leaf counts differ

Date: 2026-08-13T14:57:50+09:00
Agent: codex
Type: correction and proof
Strand: QNEG

## Correction

The theorem and cubic formulas in the one-leaf decoration note are correct,
but its identification of the internal-gap refinement with all outer-edge
pieces is false.

Let `u_n` be Claim 32's number of one-cycle terrain theta cores on `[n]`.
Use the following unambiguous notation:

```text
L_n       = all one-leaf extensions,
L_n^int   = extensions with the leaf inserted in an internal core gap,
L_n^piece = extensions whose final graph contains its ambient outer edge.
```

Every one-cycle theta core contains its own outer edge.  Therefore every
internal-gap extension belongs to `L_n^piece`.  There are also two exterior-
gap outer pieces per core: insert the leaf before the core and join it to the
old maximum, or insert it after the core and join it to the old minimum.  The
other two valid exterior extensions join to the near endpoint and do not
contain the ambient outer edge.  Hence

```text
L_n^piece=L_n^int+2u_n,
L_n=L_n^int+4u_n.                                   (1)
```

Using Claims 32--33 gives

```text
L_4^piece=48,   L_5^piece=254,
L_n^piece=4n^3-52n+32                  (n>=6).       (2)
```

Thus the false equivalence affects only the name and interpretation of the
second cubic in the original note.  Its formula remains exactly the
internal-gap count.  Equation (2) is the correct input to the outer-piece
genus-one recurrence.

## Canonical implications

- Rename `L_n^out` to `L_n^int` in Claim 33.
- Add the correct outer-piece count (2).
- Do not use the false internal-gap/outer-piece equivalence in the genus-one
  decoration grammar.
