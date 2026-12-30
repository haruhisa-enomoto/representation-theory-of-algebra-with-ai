# Auslander Ext reformulation and the regular counterexample

Date: 2026-08-31T03:11:17+09:00

Agent: Codex (GPT-5.6)

## Scope and status

Let `Lambda` be a basic representation-finite algebra over an algebraically
closed field, let `M` be the direct sum of its indecomposable modules, and put

```text
Gamma=End_Lambda(M),             S=direct_sum_X S_X,
```

where `S_X` is the simple `Gamma`-module indexed by the indecomposable
`Lambda`-module `X`.  This note rewrites the magnitude inequality as one
global Ext inequality for the classical Auslander algebra.  It then shows
that Auslander-regularity, even in its diagonal form, does not imply that Ext
inequality.

The reformulation and counterexample are `proved/agent`.  They do not prove
the magnitude conjecture.  Their purpose is to mark the exact limit of the
recent Auslander-regular structure theorems.

## 1. The exact Ext inequality

Let `N`, `A`, and `E=N-n` be the numbers of indecomposables, AR arrows, and
nonprojective indecomposables of `Lambda`, respectively.  The standard
minimal projective resolutions of the simple functors are

```text
0 -> Hom(M,tau X) -> Hom(M,E_X) -> Hom(M,X) -> S_X -> 0
```

when `X` is nonprojective, where `E_X` is the almost-split middle term, and

```text
0 -> Hom(M,rad X) -> Hom(M,X) -> S_X -> 0
```

when `X` is projective.  Consequently

```text
dim Hom_Gamma(S,S)=N,
dim Ext^1_Gamma(S,S)=A,
dim Ext^2_Gamma(S,S)=E=N-n.                            (1)
```

Here the second equality counts irreducible-arrow occurrences and the third
uses the single indecomposable last projective at each nonprojective mesh.
Thus

```text
chi(Lambda-mod)
 =N-A+E
 =dim Hom_Gamma(S,S)-dim Ext^1_Gamma(S,S)
    +dim Ext^2_Gamma(S,S).                             (2)
```

Since `N-n=E`, the desired inequality is exactly

```text
dim Ext^1_Gamma(S,S) <= 2 dim Ext^2_Gamma(S,S).         (3)
```

Equality in magnitude is equality in `(3)`.  This is not a weaker estimate:
it is the original arrow--mesh inequality `A<=2E` in the classical Auslander
algebra.

The revised Auslander--Gorenstein theorem identifies the permutation of the
one-dimensional terminal `Ext^2` slots with the classical AR translate and
proves endpoint multiplicity one.  The Coxeter--Bruhat theorem organizes the
same slots by the grade permutation.  Neither theorem bounds the total first
Ext dimension in `(3)`.

## 2. Diagonal Auslander-regularity is insufficient

The survey of Klász--Marczinzik gives the following right diagonal
Auslander-regular algebra of global dimension at most two.  Its quiver is

```text
        4
       / \
      2   3
       \ /
        1
```

with arrows `1->2`, `1->3`, `2->4`, `3->4` and the single commutativity
relation

```text
ab-cd=0.                                                (4)
```

It is obtained as `End_B(M)` for `B=k(1->2<-3)` and `M` the direct sum of
the four indecomposable `B`-modules with projective socle.  Iyama's
classification quoted in the survey makes `(4)` right diagonal
Auslander-regular; it is not the classical Auslander algebra obtained from
the additive generator of all six indecomposable `B`-modules.

For the sum `T` of the four simple modules of `(4)`, the Gabriel quiver and
the unique minimal relation give

```text
dim Ext^1(T,T)=4,                 dim Ext^2(T,T)=1.
```

Therefore

```text
dim Ext^1(T,T)=4 > 2=2 dim Ext^2(T,T).                 (5)
```

This example already has the diagonal Auslander-regular property.  Hence
the grade bijection, the multiplicity-one endpoint theorem, perfect simples,
and Coxeter--Bruhat triangularity cannot imply `(3)` without using the
additional classical-Auslander condition `domdim Gamma>=2` or equivalent
module-category structure.

Source locator: Klász--Marczinzik, *Auslander-Gorenstein algebras: an
overview*, arXiv:2508.19079v1, `main.tex` lines 628--650 for Iyama's
classification and lines 651--673 for the example and its presentation.
The grade/Coxeter locator is Klász--Marczinzik--Thomas,
*Auslander regular algebras and Coxeter matrices*, arXiv:2501.09447v2,
`main_4_.tex` lines 570--594.  Endpoint multiplicity one is in
Klász--Kleinau--Marczinzik--Marquardt, *A new characterisation of
Auslander-Gorenstein algebras*, arXiv:2608.03856v2,
`mainfileversion2.tex` lines 405--466.

## 3. Koszul-dual form and its limit

When the classical Auslander algebra `Gamma` carries the standard Koszul
grading, its Yoneda algebra

```text
Y=Ext^*_Gamma(S,S)
```

has Loewy length three and Hilbert dimensions

```text
(dim Y_0,dim Y_1,dim Y_2)=(N,A,E).
```

Thus `(3)` becomes the Loewy-layer inequality

```text
dim Y_1 <= 2 dim Y_2.                                  (6)
```

The Koszul-duality discussion identifies such duals with a restrictive
dominant Auslander-regular/translation-algebra class, but it supplies no
inequality `(6)`.  In AR terms, multiplication in degree two merely records
the same-index mesh hooks along the finite arrow-translation orbits.  The
unproved estimate is still the assertion that the resulting middle layer
has at most two dimensions per degree-two socle slot.  Thus Koszul duality
retains the full boundary permutation, but does not remove the Hall/no-hook
bottleneck.

Version note: the Koszul-duality section occurs in arXiv:2210.06180v1 and was
removed from v3 for separate forthcoming work.  The 2025 survey states the
corresponding theorem but says its proof was deferred.  No removed or
forthcoming result is used as evidence for `(1)`--`(5)`.

There is also no local multiplication injection behind `(6)`.  A natural
attempt is to send `Y_1` into two copies of `Y_2` by generic left/right
multiplication.  The class of an AR arrow can then have support only in the
degree-two mesh slots immediately adjacent to that arrow.  In the terminal
hereditary `D5` example

```text
0->1->4<-2,                   3->4,
```

three projective-boundary arrows share one upper mesh and have no lower mesh
slot.  Even after giving that mesh two target copies, the three arrow classes
have only two available coordinates.  The exact structural matching rank is
therefore at most `27`, whereas this AR quiver has `28` arrows and `15`
meshes.  The desired global inequality `28<=30` is strict, but no arrowwise
map supported on two copies of the adjacent mesh slots can prove it.  This is
the same local deficit that the distant reserve and the finite-orbit boundary
permutation must compensate.

Claim 67 promotes the nonlocal replacement to a durable exact diagnostic:
when every arrow may use the two copies of every mesh along its complete
arrow-translation orbit, the resulting Hall graph saturates all arrows in
the established 748-state corpus.  Its verifier and precise scope are
recorded in
[`2026-08-31-033643-arrow-orbit-mesh-hall-reduction.md`](2026-08-31-033643-arrow-orbit-mesh-hall-reduction.md).

## Canonical implications

- Record `(3)` as the exact classical-Auslander Ext form of Conjecture A.
- Do not seek `(3)` from Auslander-regularity, diagonality, the grade
  permutation, or endpoint multiplicity one alone; example `(4)` rules this
  out.
- The only viable Auslander-algebra refinement must use `domdim>=2` in a way
  that controls the first Ext layer, or equivalently solve the same
  boundary-permutation-aware Hall problem in the Koszul dual.
- Do not seek an arrowwise injection into two local copies of the adjacent
  mesh slots; the hereditary `D5` boundary fork already forbids it.
