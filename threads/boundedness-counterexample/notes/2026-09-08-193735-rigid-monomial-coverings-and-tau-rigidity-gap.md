# Rigid monomial coverings and the tau-rigidity gap

Date: 2026-09-08T19:37:35+09:00
Agent: codex /root/boundedness_construction; the load-bearing covering source and tree counterexample independently checked by /root
Status: proved/agent for the tree counterexample; proved/literature for the specified source statements

## Result of the bounded check

The targeted local-catalog and primary-source search did not identify a
theorem establishing Boundedness for all finite-dimensional monomial
algebras, even when the self-orthogonal module has finite projective
dimension. This is a report of the checked scope, not an assertion that
no such theorem exists or a certificate of publication novelty.

There is an exact theorem lifting every rigid monomial-algebra module
to the universal covering. Its ensuing tau-tilting theory requires
ordinary Hom-to-tau vanishing, which self-orthogonality does not supply.
A three-vertex tree example below disproves the proposed missing
implication, even for finite-pd self-orthogonal modules and even with
all covering-translate Ext conditions present.

## Checked primary sources

1. Charles Paquette, Deepanshu Prasad, David Wehlau, *Galois Coverings,
   tau-Rigidity and Mutations*, [arXiv:2410.21592v1](https://arxiv.org/abs/2410.21592v1),
   submitted October 2024. The arXiv record still listed v1 as its only
   version on this check. Fetched with `tools/fetch_arxiv.py`.
   Local source: `references/items/arxiv/2410.21592v1/source/arxiv-source.tex`.

   Under its standing algebraically closed field hypothesis, the theorem
   at lines 1177--1187 lifts rigid modules through Galois coverings with
   finitely generated free group. The monomial consequence at 1194--1200
   applies this to the universal covering and then to every covering.
   Its precise grading predecessor appears at 1096--1113. The orbitwise
   tau-rigidity criterion is at 569--605; the required vanishing is
   Hom(M,tau N^g)=0 for every deck transformation g, not Ext^1(M,N^g)=0.
   The paper works with left modules; applying its statements to the
   opposite algebra gives the right-module convention used here.

2. Claire Amiot, Steffen Oppermann, *The Image of the Derived Category in
   the Cluster Category*, [arXiv:1010.1129v1](https://arxiv.org/abs/1010.1129v1),
   published in IMRN 2013, no. 4, 733--760. Fetched versioned source:
   `references/items/arxiv/1010.1129v1/source/arxiv-source.tex`.

   The standing algebraically closed field hypothesis is at line 264.
   Lines 435--496 prove the twist-family/gradability alternative, then
   that an open orbit, and in particular Ext^1(M,M)=0, gives a grading
   for any specified Z-grading of the algebra. This validates the
   one-parameter arrow-rescaling argument. The newer covering result
   above supplies the stronger simultaneous universal-cover lift; no
   unsupported simultaneous-linearization assumption is needed.

3. Rene Marczinzik, *On self-orthogonal modules in Iwanaga--Gorenstein
   rings*, [arXiv:2303.10433v1](https://arxiv.org/abs/2303.10433v1),
   Annals of Representation Theory 1 (2024), 67--70,
   [DOI 10.5802/art.4](https://www.numdam.org/articles/10.5802/art.4/).
   Already-local source:
   `references/items/arxiv/2303.10433v1/source/arxiv-source.tex`.

   Lines 247--253 establish that for monomial Iwanaga--Gorenstein
   algebras a self-orthogonal module has finite projective dimension.
   This is the finite-pd conclusion, with the Iwanaga--Gorenstein
   assumption retained. It is not a summand-count theorem. In particular
   it does not settle the finite-pd Boundedness question being checked.

4. Haruhisa Enomoto, *Maximal self-orthogonal modules and a new
   generalization of tilting modules*, arXiv:2301.13498v2, already local.
   Source `references/items/arxiv/2301.13498v2/source/arxiv-source.tex`,
   lines 999--1005 formulate Boundedness and Proj=Inj, and 1043--1054
   give the summand bound when the perpendicular category has finitely
   many indecomposables. That extra finiteness condition has not been
   obtained for arbitrary monomial algebras by the covering argument.

## What a lift actually supplies

For a covering F:B->A, write F_lambda for push-down. A lift U=F_lambda M
of a finite module satisfies

```text
Ext_A^i(U,U) is isomorphic to
direct-sum_(g in G) Ext_B^i(M,M^g).                       (1)
```

This follows directly by taking a resolution of M by finitely generated
projectives. Push-down is exact and preserves projectives. Its adjunction
with pull-up identifies the Hom complexes using
F_bullet F_lambda M=direct-sum_g M^g. Finite generation in each resolution
degree commutes Hom with this sum, and direct sums are exact over a field.

Thus a self-orthogonal U does give positive-Ext orthogonality of the
entire family of translates. It does not merely give rigidity of one
chosen lift. Nevertheless, (1) is weaker than the ordinary Hom-to-tau
conditions in the checked covering theorem: Auslander--Reiten duality
identifies Ext^1 with Hom-to-tau modulo maps factoring through injectives.
Those factoring maps can be nonzero.

The universal bound quiver of a monomial algebra has an underlying tree,
but the lifted zero relations remain. It need not be hereditary.

## A self-orthogonal module over a tree which is not tau-rigid

Over any field take right modules for

```text
A=k(1 --a--> 2 --b--> 3)/(ab),
```

with traversal-order multiplication. The projectives are

```text
P_1=(1,1,0),     P_2=(0,1,1),     P_3=S_3,
```

with the displayed surviving arrow maps identities. The injectives are
I_1=S_1, I_2=P_1, I_3=P_2. Consequently

```text
U=DA=S_1 direct-sum P_1 direct-sum P_2
```

is self-orthogonal in every positive degree. Its only nonprojective
summand has the minimal projective resolution

```text
0 -> P_3 --b--> P_2 --a--> P_1 -> S_1 -> 0,
```

so pd U=2.

The almost-split sequence ending in S_1 is

```text
0 -> S_2 -> P_1 -> S_1 -> 0.
```

For example this can be checked from the five indecomposable modules
S_1,S_2,S_3,P_1,P_2: every non-retraction from an indecomposable to S_1
factors through P_1, and the displayed kernel is S_2. Hence tau S_1=S_2,
while tau P_1=tau P_2=0. The top quotient P_2->S_2 is nonzero, so

```text
Hom_A(U,tau U) is nonzero.                               (2)
```

This map factors through the injective module P_2 (itself), explaining
why its nonvanishing is consistent with all the Ext groups vanishing.
Every individual indecomposable summand in this example is tau-rigid;
the obstruction is a cross-Hom. Thus proving tau-rigidity only for
individual lifts would still not establish the required family condition.

The bound quiver is already a tree and its universal covering group is
trivial. Therefore the translate-wise self-orthogonality in (1) is fully
satisfied here, but orbitwise tau-rigidity fails. The example refutes the
specific proposed bridge, not Boundedness: |U|=3=n(A), as expected.

## Limits of this check

The sources above establish grading and covering access to the rigid
modules. They do not supply a bound by the number of base vertices for
arbitrary self-orthogonal lifted families. Even a hypothetical bound by
the size of a finite support upstairs would not immediately bound the
number of deck orbits by the number of vertices downstairs.

No inference here uses finiteness of the finitistic dimension, monomial
syzygy-finiteness, or the Wakamatsu tilting conjecture to infer Boundedness.
Nor is arbitrary finite-pd self-orthogonality identified with a completable
partial-silting object. A different orbitwise rank or completion theorem
would still be needed for that conclusion.

The check added two versioned arXiv items under references/ and refreshed
their metadata through the fetch helper. It produced no data/ files.

## Canonical implications

The universal-cover lift is available for further work, but the tree
example refutes the proposed tau-rigidity implication. No all-monomial
Boundedness conclusion follows from the checked sources or this example.
