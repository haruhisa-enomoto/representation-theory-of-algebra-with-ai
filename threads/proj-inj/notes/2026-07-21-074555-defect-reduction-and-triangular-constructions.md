# Defect reduction and triangular constructions

Date: 2026-07-21T07:45:55+09:00
Agent: codex

## Scope

This checkpoint records two reductions for the universal Proj=Inj
conjecture (`PIC_all`). The first turns the equality problem into a one-sided
lower-bound problem. The second shows that a standard triangular-matrix
construction has additive rank defect and therefore cannot manufacture a
first counterexample from defect-zero components. Neither result resolves
`PIC_all`.

The default convention in Sections 1--2 is finitely generated right modules
over Artin algebras. Section 3 follows its source's left-module convention;
passing to opposite algebras returns to the thread convention.

## 1. Defect reversal under Wakamatsu duality

Let `T_A` be a basic Wakamatsu tilting module, put
`Gamma=End_A(T)`, and define

```text
d_A(T)=|T_A|-|A|.
```

Enomoto's Wakamatsu-duality lemma says that `_Gamma T` is Wakamatsu tilting
and gives the exact-category duality needed below. More specifically, the
proof of Enomoto's boundedness-to-Proj=Inj implication records the
restrictions

```text
proj A       <--> add(_Gamma T),
add(T_A)     <--> proj(Gamma^op).
```

The checkable locators are Haruhisa Enomoto, *Maximal self-orthogonal modules
and a new generalization of tilting modules*, arXiv:2301.13498v2, TeX lines
452--455 and 1073--1078. Krull--Schmidt decomposition therefore gives

```text
|_Gamma T|=|A|,             |Gamma^op|=|T_A|.
```

Regard `_Gamma T` as a right `Gamma^op`-module. Its defect is

```text
d_(Gamma^op)(T)
  = |_Gamma T|-|Gamma^op|
  = |A|-|T_A|
  = -d_A(T).                                      (1)
```

This also checks that applying the construction again returns the original
two rank counts, as required by the duality.

### Universal consequence

Consider the universal lower-bound assertion

```text
LB_all: d_A(T) >= 0 for every Artin A and every Wakamatsu tilting T_A.
```

Certainly `PIC_all` implies `LB_all`. Conversely, assume `LB_all`. Applying
it first to `T_A` and then to the dual Wakamatsu tilting module over
`Gamma^op`, equation (1) gives

```text
d_A(T) >= 0,                 -d_A(T) >= 0.
```

Thus `d_A(T)=0`, proving `PIC_all`. The identical argument with inequalities
reversed proves equivalence to the universal upper-bound assertion. Hence

```text
PIC_all <=> LB_all <=> UB_all.                    (2)
```

This is deliberately universal: the second inequality is imposed over
`Gamma^op`, not generally over `A`. It gives no fixed-algebra equivalence.
It also means that a counterexample of either sign can always be oriented as
a rank-deficient Wakamatsu tilting module.

Buan and Solberg had already isolated precisely the lower-bound direction in
their faithful-dimension language. They write `delta(M)` for the number of
indecomposable summands, identify self-orthogonal modules of infinite faithful
dimension with Wakamatsu tilting modules, observe the reversed inequality on
the endomorphism-ring side, and conjecture that
`delta(M)<delta(Lambda)` cannot occur. See Aslak Bakke Buan and Oeyvind
Solberg, *Relative cotilting theory and almost complete cotilting modules*,
CMS Conference Proceedings 24 (1998), 77--92, local page-delimited
derivative `references/derived/text/buan-solberg-relative-cotilting-1998.txt`,
pages 1 and 4. Equation (2), including its exact modern universal-PIC
formulation, is proved here rather than attributed to that source.

## 2. Semidualizing search orientation and a near miss

The duality packages a Wakamatsu tilting module as a faithfully balanced,
self-orthogonal bimodule on both sides (equivalently, in the usual Artin
setting, a semidualizing bimodule). Thus (2) gives a sharper counterexample
target:

```text
Find a semidualizing bimodule _Gamma T_A with |T_A|<|A|.
```

Both homothety maps and self-orthogonality on both sides are load-bearing.
Faithful balance and one-sided self-orthogonality are not enough.

The distinction rules out a tempting near miss in Biao Ma and Julia Sauter,
*On faithfully balanced modules, F-cotilting and F-Auslander algebras*,
arXiv:1901.07855v2. For the path algebra of `1 -> 2 -> 3`, their module
`M=P2 direct-sum P1 direct-sum S2 direct-sum I2` has four summands, while
`Gamma=End(M)` has four simples; on the other side `_Gamma M` has only three
summands and is faithfully balanced, self-orthogonal, and of injective
dimension one (TeX lines 1317--1328). This is rank-deficient but not a
Wakamatsu/semidualizing witness. Indeed, the original algebra is hereditary,
so both-sided self-orthogonality together with the displayed finite
injective dimensions would trigger the Wakamatsu theorem quoted at lines
845--855 and force equality of the two ranks, contradicting the explicit
counts. Therefore self-orthogonality must fail on the other side. No
unrecorded Ext computation is needed for this exclusion.

## 3. Triangular-matrix defect is additive

Let `A` and `B` be Artin algebras, let `_B U_A` be a finitely generated
bimodule, and put

```text
R = [ A  0 ] .
    [ U  B ]
```

Following Driss Bennis, Rachid El Maaouy, J. R. Garcia Rozas, and Luis
Oyonarte, *Relative Gorenstein dimensions over triangular matrix rings*,
arXiv:2106.10780v1, a pair of left modules `(C1,C2)` determines

```text
p(C1,C2)=(C1, (U tensor_A C1) direct-sum C2).
```

The triangular-module description and the functor `p` are at TeX lines
286--314 and 385--395. Additivity gives a direct-sum decomposition

```text
p(C1,C2)=p(C1,0) direct-sum p(0,C2).              (3)
```

For `A`-modules `X,Y`, the defining commutative square shows

```text
Hom_R(p(X,0),p(Y,0)) = Hom_A(X,Y).
```

Thus `p(-,0)` preserves and reflects indecomposability and isomorphism.
Likewise `p(0,-)` does so for `B`-modules. No nonzero summand of the first
kind is isomorphic to one of the second kind, since their first components
are respectively nonzero and zero. Decomposing `C1` and `C2` into basic
indecomposables in (3) therefore proves

```text
|p(C1,C2)|=|C1|+|C2|.                            (4)
```

The diagonal primitive idempotents give `|R|=|A|+|B|`. Subtracting this
from (4) yields

```text
d_R(p(C1,C2))=d_A(C1)+d_B(C2).                   (5)
```

The source proves that if `C1` and `C2` are Wakamatsu tilting and `U` is
weakly compatible with `p(C1,C2)`, then `p(C1,C2)` is Wakamatsu tilting
(TeX lines 743--765; its additive-category control also appears at lines
555--625). Equation (5) now shows:

- defect-zero components give defect-zero output;
- a rank-deficient output has a rank-deficient component; and
- this gluing construction cannot create a primitive PIC counterexample.

The conclusion concerns this `p`-construction under the cited compatibility
hypothesis, not arbitrary Wakamatsu tilting modules over triangular algebras.

## Established boundary

The first reduction replaces equality by the historically recognized
one-sided lower-bound conjecture; it does not prove that bound. The triangular
calculation eliminates a broad counterexample factory but does not classify
all semidualizing bimodules over triangular algebras. The exact-category
Grothendieck-group route and a search for genuinely indecomposable
rank-deficient semidualizing bimodules remain open.

## Canonical implications

- Add the defect-reversal and one-sided-equivalence result as
  `proj-inj:1`, status `proved/agent`.
- Add triangular defect additivity as `proj-inj:2`, status `proved/agent`.
- Reorient the active counterexample search toward negative-defect
  semidualizing bimodules and record both-sided self-orthogonality as a
  mandatory discriminator.
- Treat compatible triangular `p`-gluing as non-primitive: any negative
  defect already occurs in a component.
