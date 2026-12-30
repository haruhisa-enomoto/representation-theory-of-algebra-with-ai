# Audit of arXiv:2607.28011v1: the filtration corollary is false

Date: 2026-07-31T13:04:59+09:00
Agent: codex
Type: literature and proof audit

## Verdict

Weiqing Li, *On a proof of the Gorenstein Symmetry Conjecture*,
[arXiv:2607.28011v1](https://arxiv.org/abs/2607.28011v1), does not prove the
Gorenstein Symmetry Conjecture. Its Corollary 2.5 is false, and this corollary
is the sole step used to prove that every simple module has finite
Gorenstein-injective dimension in Theorem 3.5(2). Theorem 3.8 explicitly
depends on Theorem 3.5(2), and Theorem 3.9 merely applies Theorem 3.8.

This audit refutes the argument, not the Gorenstein Symmetry Conjecture.

The exact source audited is the version submitted on 2026-07-30. The local
arXiv source has SHA-256
`5c6a29893e9c70ede8688ae7ca98454075778157dfb81459606de4b86f2d9e12`;
TeX locators below refer to
`references/items/arxiv/2607.28011v1/source/2026-2.tex`.

## Dependency chain of the claimed proof

The load-bearing chain in v1 is:

```text
Corollary 2.5
    |
    v
Theorem 3.5(2): every simple S has Gid(S) < infinity
    |
    v
Theorem 3.8: all six one-sided/global dimensions agree
    |
    v
Theorem 3.9: Gorenstein symmetry for every Artin algebra
```

- Corollary 2.5 is stated at TeX lines 239--240 and proved at lines 242--257.
- Theorem 3.5(2) invokes it at lines 460--462.
- Theorem 3.8 invokes Theorem 3.5(2) at lines 505--515, especially line 508.
- Theorem 3.9 invokes Theorem 3.8 at lines 525--537.

The source labels these results `cor1`, `thm2`, `thm3`, and `thm4`,
respectively; the numbers above are their printed numbers under the shared
section theorem counter.

Thus a failure of Corollary 2.5 removes the only proof given for the simple
modules having finite Gorenstein-injective dimension.

## The false corollary

Corollary 2.5 asserts:

> If `X` is a set of modules containing `R`, every simple module in
> `^perp(X^perp)` is a direct summand of a member of `X`.

Here perpendiculars are defined using `Ext^1`. This assertion is false even
for a commutative finite-dimensional algebra.

Let

```text
R = k[t]/(t^3),    N = R/(t^2),    S = R/(t),    X = {R, N}.
```

The modules `R`, `N`, and `S` are the indecomposable uniserial modules of
lengths `3`, `2`, and `1`, respectively. Define

```text
i : N -> R direct-sum S,      i(r mod t^2) = (tr, r mod t),
j : S -> N,                   j(1 mod t) = t mod t^2,
p : R direct-sum S -> N,      p(a,s) = a mod t^2 - j(s).
```

These maps give a short exact sequence

```text
0 -> N --i--> R direct-sum S --p--> N -> 0.          (*)
```

Indeed, writing `r = a + bt mod t^2` shows that `i` is injective,
`p i = 0`, and every element of `ker(p)` has the form
`(at + bt^2, a mod t) = i(a + bt mod t^2)`.

Now let `Y` belong to `X^perp`. Then `Ext^1_R(N,Y)=0` (and
`Ext^1_R(R,Y)=0` automatically). Applying `Hom_R(-,Y)` to `(*)` gives

```text
Ext^1_R(N,Y) -> Ext^1_R(R direct-sum S,Y) -> Ext^1_R(N,Y),
```

so `Ext^1_R(R direct-sum S,Y)=0`, hence `Ext^1_R(S,Y)=0`. Therefore

```text
S belongs to ^perp(X^perp).
```

But `S` is not a direct summand of either member of `X`: both `R` and `N`
are indecomposable and have length greater than `1`. This refutes Corollary
2.5 exactly as stated.

Equivalently, `R direct-sum S` is `X`-filtered by

```text
0 < i(N) < R direct-sum S
```

with both consecutive factors isomorphic to `N`, and `S` is a direct
summand of the filtered module but not of either filtration factor.

## Exact failure in the printed proof

At TeX lines 255--257, the proof has a filtration stage
`M_lambda < M_{lambda+1}` and knows:

1. `S` is a direct summand of `M_{lambda+1}`; and
2. `S intersection M_lambda = 0`.

It then concludes that the image of `S` is a direct summand of
`M_{lambda+1}/M_lambda`. That implication is false. In the example above,
take

```text
M_lambda = i(N),    M_{lambda+1} = R direct-sum S.
```

Then `(0 direct-sum S) intersection i(N)=0`, but the quotient is the
indecomposable module `N`; the image of `S` is its simple socle and is not
a direct summand.

This is not an omitted citation or an indexing typo. The proposed formal
principle is false, and no special property of the set
`overline(U)` in Theorem 3.5 is supplied that would replace it.

## Consequence for Theorems 3.5, 3.8, and 3.9

Theorem 3.5(1) says that every module is a direct summand of an
`overline(U)`-filtered module. Even if Theorem 3.5(1) is granted, the false
Corollary 2.5 does not allow one to replace that filtered module by a single
factor from `overline(U)`.

Theorem 3.5(2) needs exactly that replacement: at lines 460--462 it claims
that a simple `S` is a direct summand of one `Y` in `overline(U)`, then
uses finite `Gid(Y)` to infer finite `Gid(S)`. With this step removed, the
paper has not proved finite Gorenstein-injective dimension for the simple
modules.

Theorem 3.8 then has no finite number

```text
n = sup{Gid(S) : S simple}
```

available at lines 507--512. Its uniform bound on all modules and the
resulting comparison of the two self-injective dimensions do not follow.
Theorem 3.9 consequently does not prove Gorenstein symmetry.

## Targeted reference checks

The fatal issue is internal, not a failure of the final Beligiannis
hypothesis.

1. Apostolos Beligiannis, *Cohen--Macaulay modules, (co)torsion pairs and
   virtually Gorenstein algebras*, J. Algebra 288 (2005), 137--211,
   Proposition 3.8(i), says that `CM(P_Lambda)` and `CoCM(I_Lambda)` are
   definable; the paper defines definable to include closure under pure
   submodules. See the local published derivative at lines 763--768 and
   the proof at lines 860--871. Under the standard Artin-algebra
   identification, `CoCM(I_Lambda)` is the class of Gorenstein-injective
   modules. Thus v1 cites part `(iii)` at TeX line 536, but part `(i)`
   supplies the intended closure. This is a repairable citation-number
   error and does not repair Corollary 2.5.

2. Jan Šaroch and Jan Šťovíček, *Singular compactness and definability for
   Sigma-cotorsion and Gorenstein modules*,
   [arXiv:1804.09080v2](https://arxiv.org/abs/1804.09080v2), TeX lines
   1082--1096, proves that `(^perp GI, GI)` is a hereditary perfect
   cotorsion pair. This matches the substance of v1 Proposition 1.

3. Driss Bennis and Najib Mahdou, *Global Gorenstein dimensions*,
   [arXiv:math/0611358v4](https://arxiv.org/abs/math/0611358v4), TeX lines
   170--176, proves equality of the global Gorenstein projective and
   injective dimensions. That downstream input is correctly stated in v1.

## Additional defects not needed for the verdict

These do not replace the fatal counterexample above, but they matter in any
revision.

1. **Lemma 2.6 is false as printed.** At v1 TeX lines 261--263, the
   successive-factor hypothesis is imposed only when
   `alpha + 1 < kappa`. Take `kappa=1`, `M_0=0`,
   `M_1=k` over `k[t]/(t^2)`, `N=k`, and `n=1`. There is no successive
   factor covered by the printed hypothesis, while
   `Ext^1_R(k,k) != 0`. The usual Eklof-type statement uses every
   `alpha < kappa` (equivalently `alpha+1 <= kappa` in this indexing).
   This looks repairable, but the printed lemma does not justify lines
   298--300 or 449--451.

2. **Lemma 3.7 does not construct the displayed direct system.** At TeX
   lines 475--487, arbitrary injective resolutions are selected separately
   for the modules `M_i`, after which their direct limits are written down.
   Direct-limit terms and an exact direct-limit complex require compatible
   chain maps. A functorial injective resolution may repair this point, but
   the proof as written omits it.

3. **The Bennis--Mahdou locator is insufficient for one inference.** At
   v1 TeX lines 512--514, Lemma 2.1 is cited for
   `r.Ggldim(Lambda)=id_Lambda(Lambda)` once the left side is finite.
   The cited lemma, arXiv:math/0611358v4 TeX lines 199--205, instead
   characterizes a global bound by the injective dimensions of *all*
   modules of finite projective dimension. The desired equality can likely
   be recovered from the `silp` formula already cited at v1 lines 363--369
   plus the Noetherian hypothesis, but it does not follow from the named
   lemma alone.

## Canonical implications

- Record the claimed resolution in arXiv:2607.28011v1 as invalid.
- Keep the Gorenstein Symmetry Conjecture open in the proof and
  counterexample threads.
- A future revision must replace the false filtration-to-factor assertion,
  not merely correct the Beligiannis proposition number.
