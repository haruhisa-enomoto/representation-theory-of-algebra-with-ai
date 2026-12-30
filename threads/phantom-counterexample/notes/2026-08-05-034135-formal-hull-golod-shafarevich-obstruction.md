# Formal-hull Golod--Shafarevich obstruction

Date: 2026-08-05T03:45:34+09:00
Agent: codex

## Status and conclusion

The calculations and deductions below are `proved/agent`.  They decide the
remaining formal-hull gate for Mattoo's projected exceptional line bundle

```text
K=O_X(E_i),       F_i=i^*K,       R_i=RHom_P(F_i,F_i).
```

Its exact self-Ext vector is

```text
(dim Ext^n(F_i,F_i))_(n=0,...,3)=(1,254,1735,1482),       (1)
Ext^n(F_i,F_i)=0 for n>3.
```

The completed Maurer--Cartan algebra `H^0(R_i^!)` is necessarily
infinite-dimensional, independently of all uncomputed higher
`A_infinity` products.  Therefore `F_i` cannot be the bounded-self-Ext
ordinary-simple witness needed to refute the Extension Conjecture.

## 1. Endpoint and internal Hom table

Order Mattoo's exceptional collection as

```text
A=O(-2F), B=O(-F), C_j=O(-D_j) (1<=j<=10), O=O_X.
```

All nonzero Homs from `K` to a nonterminal exceptional object and back
occur in degree one.  Their dimensions are

```text
                         A     B     C_i     C_j (j!=i)
dim Ext^1(K,-)          13     7       2              3
dim Ext^1(-,K)           6     3       0              1.            (2)
```

In addition,

```text
Hom^0(O,K)=C,       RHom(K,O)=0.                                  (3)
```

The only forward internal Homs are in degree two, with dimensions

```text
A->B:3, A->C_j:5, A->O:6,
B->C_j:2, B->O:3, C_j->O:1,                                    (4)
```

and there are no `C_j->C_k` Homs for `j<k`.

Tables (2)--(4) follow from Riemann--Roch and the following vanishing
checks.  The left endpoint systems are contained in Krah's empty systems
`|-2F|`, `|-F|`, and `|-D_j|`, and their Serre duals have negative plane
degree.  On the right, the only delicate system is

```text
|35H-12E_i-11 sum_(j!=i)E_j|.                                  (5)
```

If (5) were effective, symmetry of the ten very general points would make
all ten permutations effective.  Their sum would make

```text
|350H-111 sum_j E_j|
```

effective, contradicting the homogeneous-system emptiness criterion
`350/111<2280/721`.  The remaining right endpoint systems are either in
standard form, a cubic through ten general points, or reduce by one Cremona
move to conics through seven general points.  Finally,
`H^*(O(-E_i))=0` and `H^*(O(E_i))=C` in degree zero, giving (3).

Mattoo's divisor conventions, symmetry, Cremona, emptiness, and standard-
form lemmas are in arXiv:2510.26107v1,
`Arxiv-10.29.25-Submission.tex` lines 101--215.  Krah's input empty
systems are in arXiv:2304.01269v2, `phantom_on_rat_surface.tex` lines
440--487.  Mattoo's internal Euler-characteristic table is at source lines
354--362.

## 2. Degeneration and exact self-Ext count

Mattoo's projection spectral sequence is at arXiv:2510.26107v1, source
lines 251--297.  A chain of `p+1` nonterminal vertices occurs at bidegree

```text
(-p-1,2p+2)
```

and contributes to total degree `p+1`.  A chain of `p+1` vertices ending in
`O` occurs at

```text
(-p-1,2p+1)
```

and contributes to total degree `p`.

Every `d_1` vanishes: endpoint composition lands in a zero degree-two or
degree-three endpoint group, while composing two internal degree-two arrows
lands in degree four.  No `d_r`, `r>=2`, connects two of the displayed
bidegrees.  The spectral sequence therefore degenerates.

The degree-one terms are

```text
one nonterminal vertex:
  13*6 + 7*3 + 9*(3*1) = 126;

two vertices ending in O:
  13*6 + 7*3 + (2+9*3) = 128.
```

Thus `dim Ext^1=254`.  In degree two,

```text
two nonterminal vertices:
  13*3*3 + 13*5*9 + 7*2*9 = 828;

three vertices ending in O:
  13*3*3 + 13*5*10 + 7*2*10 = 907.
```

Thus `dim Ext^2=1735`.  The remaining length-three and terminal
length-four chains give

```text
dim Ext^3=13*3*2*9 + 13*3*2*10=1482.
```

There are no longer chains.  This proves (1), and

```text
1-254+1735-1482=0
```

provides the expected Euler check from `[F_i]=0`.

## 3. Complete Golod--Shafarevich obstruction

Let `E` be any proper augmented minimal positive `A_infinity` algebra with
finite-dimensional `E^1` and `E^2`, and put

```text
d=dim E^1,       r=dim E^2.
```

Booth's completed Maurer--Cartan presentation is

```text
H^0(E^!) = completed_Tensor(E^1*)
           / (m^*(E^2*)),                                      (6)
```

where `m=direct-sum_(n>=2)m_n`.  Consequently (6) has `d` minimal
generators and at most `r` power-series relations, all of order at least
two.  Booth's exact statement is in arXiv:2009.01590v2, `part1.tex`
lines 771--784.

The complete filtered Golod--Shafarevich inequality says that a finite-
dimensional algebra with a minimal `d`-generator presentation must have
strictly more than `d^2/4` relations.  See Ershov,
arXiv:1206.0490v1, `arxiv-source.tex` lines 827--888, especially the
proposition at lines 878--887.  Therefore the reusable necessary condition
is

```text
dim H^0(E^!)<infinity  =>  dim E^2 > (dim E^1)^2/4.              (7)
```

For `E=R_i`, equations (1) and (7) give

```text
1735 < 254^2/4 = 16129.                                       (8)
```

Hence `H^0(R_i^!)` is infinite-dimensional.  Equivalently, taking
`tau=2/254` makes the Golod--Shafarevich polynomial strictly negative:

```text
1-254*tau+1735*tau^2<0.
```

If the ideal in (6) is not already topologically closed, apply the complete
inequality to its closure.  The resulting separated quotient is still
infinite-dimensional, and it is a quotient of (6), so the conclusion is
unchanged.

## Canonical implications

- Replace the lower bound `dim Ext^1(F_i,F_i)>=21` by the exact self-Ext
  vector (1).
- Close the projected-exceptional-line-bundle Extension route before any
  idempotent-lift calculation: its degree-zero Koszul dual is infinite.
- Use (7) as the first numerical gate for every future unperiodized
  Extension candidate.  A plausible object needs unusually dense degree-two
  obstruction space, not merely bounded self-Ext and a loop.
- Do not spend effort computing the higher products of this `F_i`; no choice
  of them can overcome (8).
