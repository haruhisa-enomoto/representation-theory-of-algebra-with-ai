# A twisted-Kronecker GARC compiler and its materiality boundary

Date: 2026-08-05T02:32:17+09:00
Agent: codex

## Status and verdict

The construction and Ext calculation below are `proved/agent`.  They give an
explicit 26-simple selfinjective algebra and module violating numerical GARC
and Auslander's Condition.  They do **not** complete the campaign: deleting
the Krah factor leaves the already known two-vertex Double Nakayama
parameter-drift construction.  The phantom changes the finite Ext profile
but is not load-bearing for the counterexample.

## 1. The twisted trivial extension

Let `H=C(1 two-arrows-to 2)` have arrows `a,b`, choose `q in C^x` which is
not a root of unity, and define

```text
alpha(a)=a,       alpha(b)=q b.
```

For `lambda!=0`, let `R_lambda` be the regular simple Kronecker module with
arrow maps `(1,lambda)`.  With the left-module restriction convention,

```text
alpha^{*m} R_lambda ~= R_(q^m lambda).
```

A direct two-scalar morphism calculation and the Euler form give

```text
Hom_H(R_lambda,R_mu)=Ext_H^1(R_lambda,R_mu)=0
                                                if lambda!=mu. (1)
```

Equivalently, these modules lie in distinct homogeneous tubes.  Since
`tau R_lambda=R_lambda` and `nu_H=tau[1]`, all derived Homs from
`R_lambda` to `alpha^{*m}nu_H^mR_lambda` vanish when `m!=0`, including for
negative `m`.

Let `Gamma` be the 13-simple Krah tilting algebra, set

```text
Lambda=Gamma tensor H,       beta=id_Gamma tensor alpha,
B=Lambda semidirect {}_beta D Lambda,                    (2)
```

where, in left-module conventions,

```text
(x,f)(y,g)=(xy,beta(x)g+fy).
```

The functional `(x,f) |-> f(1)` is Frobenius, with Nakayama automorphism
`(x,f) |-> (beta(x),f after beta^{-1})`.  Hence `B` is a connected basic
selfinjective algebra with 26 simples and

```text
dim_C B = 8 dim_C Gamma.                                 (3)
```

The generalized Happel equivalence identifies its grading shift with
`F=beta^*nu_Lambda[1]`.  If `Y_E` is the graded image of
`E in D^b(Lambda)` and `M_E` its underlying ungraded module, homogeneous
decomposition of stable maps gives, for `n>0`,

```text
Ext_B^n(M_E,M_E)
 ~= direct-sum_(m in Z) Hom_D^b(Lambda)(E,F^mE[n]).       (4)
```

Minamoto--Yamaura's generalized Happel functor and shift formula are in
arXiv:1812.03746v2, `arxiv-source.tex` lines 1185--1210, 2632--2653, and
2679--2690.  Compatible twisted-trivial-extension conventions are in
arXiv:2012.11927v4, source lines 390--404, 422--430, and 497--520.

## 2. Exact GARC witness

Take Mattoo's projected skyscraper `G_x` in the Krah phantom and

```text
E=G_x external-tensor R_lambda.
```

Every `m!=0` summand of (4) vanishes by (1).  The `m=0` term is the tensor
product of the self-Ext algebras of `G_x` and `R_lambda`.  From

```text
(dim Ext_Gamma^j(G_x,G_x))_(j=0,...,4)
    =(1,14,92,139,60)
```

and the Kronecker vector `(1,1)`, one gets exactly

```text
(dim Ext_B^n(M_E,M_E))_(n=1,...,5)
    =(15,106,231,199,60),
Ext_B^n(M_E,M_E)=0                 for every n>5.         (5)
```

Because `B` is selfinjective, `Ext_B^{>0}(M_E,B)=0`.
The module `M_E` is nonprojective by its nonzero first self-extension and
therefore has infinite projective dimension.  Thus

```text
Ext_B^n(M_E,M_E direct-sum B)=0 for n>5,
pd_B(M_E)=infinity,                                      (6)
```

which violates numerical GARC with cutoff five.  Duality gives the
right-module version.  Since Auslander's Condition implies the corresponding
GARC conclusion for finite-dimensional algebras, `B` also violates left and
right AC, hence UAC.  It does not violate ARC, since the low positive
self-extensions in (5) are nonzero.

The self-Ext vector for `G_x` is in Mattoo,
arXiv:2510.26107v1, `Arxiv-10.29.25-Submission.tex` lines 364--406.  The AC
implication is in Christensen--Holm, arXiv:0801.0401v2, `ac.tex` lines
795--803.  Homogeneous Kronecker tubes and the Serre/AR relation can be
checked at arXiv:1912.02081v6 lines 3228--3232,
arXiv:1909.04440v1 lines 179--184, and arXiv:0811.1328v1 lines 535--552.

## 3. Why this is not campaign completion

Set `Gamma=C` and replace `G_x` by the exceptional object `C`.  Then (2) is
already an eight-dimensional, two-simple twisted trivial extension of the
Kronecker algebra, and the corresponding module satisfies

```text
Ext_B^1(M,M)=C,       Ext_B^n(M,M)=0 for n>=2,
pd_B(M)=infinity.                                      (7)
```

This small algebra is weakly symmetric with radical cube zero and is the
two-vertex Double Nakayama family, up to the harmless inversion/relabeling of
the deformation parameter.  Its ext-finite modules are the standard
non-root-of-unity parameter-drift construction.  Erdmann's classification
of weakly symmetric radical-cube-zero algebras with ext-finite
nonprojectives is at arXiv:1511.01418v1, source lines 133--165; the Double
Nakayama presentation and its ext-finite modules are at lines 826 onward and
957 onward.

Consequently the Krah factor in (5) merely convolves a known cutoff-one
example with the finite vector `(1,14,92,139,60)`.  The resulting dimensions
are new bookkeeping, but the reason for eventual vanishing is entirely the
Kronecker orbit, not phantom invisibility.  It should not be advertised as a
new GARC counterexample or used to close the campaign.

## Canonical implications

- Retain (2)--(6) as a reusable exact moving-support orbit compiler.
- Require a future claimed KLS-derived counterexample to fail after deleting
  the phantom factor, or to acquire a genuinely new property that cannot be
  obtained from the Double Nakayama factor alone.
- Do not count formal tensor decoration of a known counterexample as campaign
  completion.
