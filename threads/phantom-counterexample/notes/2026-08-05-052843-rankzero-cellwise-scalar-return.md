# Rank-zero cellwise scalar return in the exceptional block

Date: 2026-08-05T05:28:43+09:00
Agent: codex

## Status and conclusion

The statements below are `proved/agent`.  They close the rank-zero internal-
helix opening left by P28.  If

```text
B=<O(-2F),O(-F),O(-D_1),...,O(-D_10),O>
```

is Mattoo's nonfull exceptional block, then every `0!=X in B` has

```text
Ext_X^1(X,X tensor omega_X^(-2)) != 0.                    (1)
```

Its ungraded Happel lift therefore returns in degree seven.  This includes
every genuinely derived rank-zero object obtained by mutations or internal
Serre iteration inside `B`.

The mechanism is different from P28's ordinary trace: a minimal twisted
complex retains the scalar class separately on each line-bundle cell.  Rank
cancellation cannot kill it because all differential arrows have raw Ext
degree two.

The concrete seed

```text
E_j=L_(O(-D_j))(O)
```

is a genuinely derived rank-zero exceptional object, but its exact first
return is already `phi(E_j)=4`.

## 1. Cellwise scalar-action lemma

Let `Y` be a smooth projective surface and let `(L_1,...,L_N)` be an
exceptional collection of line bundles such that the only degree-zero maps
are scalar identities and every off-diagonal Hom is concentrated in raw Ext
degree two.  Put `C=<L_1,...,L_N>`.

For every line bundle `M`, every nonzero `alpha in H^1(Y,M)`, and every
`0!=X in C`, the scalar morphism

```text
id_X tensor alpha:X -> X tensor M[1]                     (2)
```

is nonzero.  In particular scalar action injects

```text
H^1(Y,M) -> Ext_Y^1(X,X tensor M).                       (3)
```

To prove this, use a strictly unital minimal `A_infinity` enhancement of the
full subcategory on the `L_i` and `L_i tensor M`.  Every `X` has a finite
twisted-complex model.  Gaussian elimination removes scalar identity blocks;
the resulting nonempty minimal model has differential entries only in raw
Ext degree two.

Place `alpha` diagonally on its line-bundle cells.  A term in the twisted-
complex differential containing `r>=1` degree-two differential entries has
raw output degree

```text
1+2r+2-(r+1)=r+2>=3.                                    (4)
```

It vanishes because line bundles on a surface have no Ext above degree two.
The term with no differential entry is `m_1(alpha)=0`, so (2) is closed.

No boundary can hit a nonzero diagonal raw-degree-one component.  A term
using at least one degree-two differential entry would require a homotopy
component of negative raw Ext degree after accounting for the corresponding
shift increases; such a line-bundle Hom is zero.  With no differential entry
the only term is again `m_1=0`.  This proves (3).

The same degree count shows that the original exceptional-block category is
formal: a reduced `m_n` on `n>=2` raw degree-two arrows would have output
degree `n+2>2`.

## 2. Uniform return on the Krah surface

Mattoo proves that his thirteen line bundles satisfy the hypotheses above;
the `O(-D_i)` are mutually orthogonal.  On the ten-point blowup,

```text
H^1(X,omega_X^(-2))=C^2,                                (5)
```

because `|-2K_X|` is empty, `H^2(-2K_X)=H^0(3K_X)^*=0`,
and `chi(O_X(-2K_X))=-2`.  Applying (3) with
`M=omega_X^(-2)` proves (1).

For `R=T(Gamma)`, the exact ungraded Happel formula is

```text
Ext_R^n(X_bar,X_bar)
 = direct-sum_m Hom_X(X,X tensor omega_X^m[n+3m]).       (6)
```

The class in (1) is the `m=-2,n=7` summand.  Hence

```text
phi(X)<=7                                                (7)
```

for every nonzero `X in B`, independently of rank, amplitude, exceptionality,
or its position in an internal Serre helix.

## 3. Exact rank-zero boundary object

Fix `j`, write `D=D_j`, and use

```text
D^2=-1,       D.K_X=-1,       2K_X-D=E_j^(curve).       (8)
```

Krah's vanishings give

```text
RHom(O(-D),O)=C[-2],       RHom(O,O(-D))=0.             (9)
```

Thus the mutation triangle

```text
O(-D)[-2] -> O -> E_j ->                                (10)
```

makes `E_j` exceptional, with

```text
H^0(E_j)=O,       H^1(E_j)=O(-D),
rank(E_j)=0,      c_1(E_j)=D.                            (11)
```

It is not a shifted coherent sheaf.  The divisorial first Chern class of a
nonzero rank-zero sheaf is effective up to the sign contributed by a shift,
whereas `D` has negative plane degree and Krah proves `|-D|` empty.

For the anticanonical twist, the permanent hyper-Ext corner

```text
Ext^2(O(-D),O(-K_X))
 =H^2(O(D-K_X))
 =H^0(O(2K_X-D))^*
 =H^0(O(E_j^(curve)))^*=C                               (12)
```

contributes to `Ext_X^1(E_j,E_j tensor omega_X^(-1))`.
The diagonal groups `H^*(O(-K_X))` vanish, and the opposite cross term has
no cohomology in degrees zero or one.  The width-one support bound excludes
all orbit returns in degrees one through three; (12) occurs for
`m=-1,n=4`.  Therefore

```text
phi(E_j)=4.                                              (13)
```

This is a useful genuinely derived rank-zero test object, but it points in
the opposite direction from a Yamagata counterexample.

## Sources

- Mattoo, arXiv:2510.26107v1,
  `Arxiv-10.29.25-Submission.tex` lines 101--150 for the divisors,
  collection, and degree-two Hom statement; lines 205--215 for the
  homogeneous-system emptiness input.
- Krah, arXiv:2304.01269v2, `phantom_on_rat_surface.tex` lines 440--487 for
  `K_X^2=-1`, the reflected exceptional classes, and `|-D_j|=empty`.
- Chan--Darpö--Iyama--Marczinzik, arXiv:2012.11927v4,
  `arxiv-source.tex` lines 497--520 for the Serre/Nakayama and graded Happel
  conventions behind (6).

## Canonical implications

- Close every internal-Serre and mutation family contained in `B`, including
  the genuinely derived rank-zero family, as a Yamagata route.
- Retain P28's ordinary twisted trace for arbitrary nonzero-rank ambient
  complexes; use the stronger cellwise lemma when the object lies in `B`.
- Any remaining Yamagata candidate must be a genuinely derived rank-zero
  object outside this whole exceptional block, not merely a new mutation of
  its collection.
