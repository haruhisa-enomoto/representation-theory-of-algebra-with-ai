# A folded site has one exact two-by-two correction matrix

Date: 2026-08-25T23:17:08+09:00
Agent: codex
Status: proved/agent

## Result

Let `P=ray(A)` for a basic finite-dimensional representation-finite algebra
over an algebraically closed field.  On a completed folded carrier, use the
notation

```text
u=βu′δ=ρ²,              δβ=0,              ρ³≠0,  ρ⁴=0,       (137.1)
```

from claims 32 and 35.  Here `ρ` is the unique loop at the base, `u` is the
oriented cycle, and `δβ` is its seam.  Define the **inserted seam ray**

```text
s=δρβ.                                                        (137.2)
```

Then the following are equivalent.

1. The zero path `δβ` is critical: some choices of representatives of its
   two arrow rays have nonzero product.
2. The ray `s` is nonzero.

Thus the exceptional sites among completed folded carriers are intrinsic in
the ray category: they are exactly those for which `δρβ≠0`.

For the global zero-detecting lift from claim 36, normalize the ordinary
cycle return to

```text
ũ=r²+b r³,              r⁴=0,                              (137.3)
```

where `r` represents `ρ`.  There are two elementary same-ray changes,

```text
r_c=r+c r²,             β_d=β+d rβ.                         (137.4)
```

Modulo the harmless initial scalar normalization, their effects are exactly

```text
new return coefficient = b+d−2c,
new seam product        = d·δrβ.                            (137.5)
```

There are no omitted higher terms.  Consequently:

- if `δρβ=0`, the cycle-arrow change `d=−b` clears the cubic return in every
  characteristic while retaining the zero seam;
- if `δρβ≠0`, retaining the zero seam forces `d=0`, so the only remaining
  gauge is `b↦b−2c`; it clears in characteristic different from two and has
  the two orbits `b=0` and `b≠0` in characteristic two.

This is the exact local correction complex.  It does not yet assert that the
displayed changes preserve every zero path outside the folded carrier, or
that changes at ordinary contours can be performed simultaneously.  Those
are global neighborhood/compatibility obligations.

## Proof that the site is intrinsic

Take the zero-detecting lift of claim 36.  The paths `δβ` and
`δρⁿβ` for `n≥2` are zero in `P`: for `n=2`, replace `ρ²` by the cycle
`u=βu′δ` and expose the seam, and higher powers have the same zero factor.
Their ordinary products are therefore literally zero.

Every unit in the base corner is a polynomial in `r` with nonzero constant
term.  Hence, if `δrβ=0`, inserting an arbitrary base-corner unit between
ordinary representatives of `δ` and `β` still gives zero.  Units at the two
outer endpoints only multiply this zero.  Thus every representative product
of the two rays is zero, and `δβ` is not critical.

Conversely, if `δrβ≠0`, then `(1+r)β` is another representative of the ray
of `β`, since `1+r` is a unit, and

```text
δ(1+r)β=δrβ≠0.
```

Therefore `δβ` is critical.  Claim 36 identifies `δrβ≠0` with
`δρβ≠0` in `P`, proving the equivalence.

## Exact correction calculation

The changes in `(137.4)` stay in the same rays because `1+cr` and `1+dr`
are units.  Since `r⁴=0`,

```text
r_c²=r²+2c r³.                                             (137.6)
```

Changing the first cycle arrow gives

```text
β_d u′δ
  =ũ+d rũ
  =r²+(b+d)r³,                                             (137.7)
```

again because `r⁴=0`.  Its seam is

```text
δβ_d=δβ+dδrβ=dδrβ.                                        (137.8)
```

Comparing `(137.6)` with `(137.7)` gives `(137.5)`.  If the inserted seam
is nonzero, its ordinary value spans a one-dimensional ray line, so
`dδrβ=0` forces `d=0`.  The stated alternatives follow immediately.

The two variables have a useful integral interpretation.  The cycle-arrow
variable occurs once in the return equation and once in the seam equation;
the loop variable occurs twice in the return and not in the seam.  Killing
the seam therefore contracts the local incidence matrix to multiplication
by `2` exactly at a critical seam.  This derives the characteristic-two
coefficient from the zero-path constraint rather than inserting it into the
classification by hand.

## Canonical implications

- On the completed-carrier locus, define the intrinsic exceptional-site set
  by `δρβ≠0`, equivalently by criticality of the folded seam.
- At each completed fold, replace the informal square obstruction by the
  exact two-variable return/seam correction matrix `(137.5)`.
- Keep external zero-path preservation and global simultaneous correction
  open.
