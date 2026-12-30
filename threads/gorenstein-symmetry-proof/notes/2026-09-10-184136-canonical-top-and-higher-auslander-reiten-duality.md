# The canonical top and higher Auslander--Reiten duality

Date: 2026-09-10T18:41:36+09:00
Agent: /root/fresh_arc_route
Status: proved/literature for the source-matched theorems in §1; proved/agent for the canonical deductions in §§2–3
Scope: finite-dimensional algebras over any field; only id(_A A)=2 is imposed on the canonical algebra

## 1. Source-matched results that really apply

Put T=DA and V=Ext_right-A^2(T,A), with its left action from the
regular target. The universal-representability note proves

    Hom_A(V,A)=Ext_A^1(V,A)=0,
    Ext_A^1(V,V)=0,
    Ext_A^2(V,V)=Hom_A(H^1 U,V),  U=RHom_right-A(T,A).

All Hom and Ext below are on finite LEFT modules unless marked otherwise.
For an arbitrary Artin algebra define

    X_1={X:Ext_A^1(X,A)=0},
    Y_1={Y:Ext_A^1(DA,Y)=0}.

Iyama's higher AR theorem gives mutually inverse equivalences

    tau_2= D Tr Omega : stable X_1 -> costable Y_1,
    tau_2^- = Tr Omega D : costable Y_1 -> stable X_1.      (1)

Here stable means modulo projectives and costable means modulo
injectives. Its higher AR dualities, for X in X_1, Y in Y_1 and
an arbitrary target/source Z, include

    Ext_A^1(X,Z)=D Ext_A^1(Z,tau_2 X),
    Hom_st-A(X,Z)=D Ext_A^2(Z,tau_2 X),
    Ext_A^1(Z,Y)=D Ext_A^1(tau_2^-Y,Z),
    Hom_cost-A(Z,Y)=D Ext_A^2(tau_2^-Y,Z).                 (2)

No cluster-tilting, dominant-dimension, global-dimension or two-sided
injective-dimension assumption is needed for these restricted formulas.

Exact original primary source: Osamu Iyama, *Higher-dimensional
Auslander--Reiten theory on maximal orthogonal subcategories*,
Advances in Mathematics 210 (2007), 22--50,
[arXiv:math/0407052v3](https://arxiv.org/abs/math/0407052v3),
DOI 10.1016/j.aim.2006.06.002. Local source
`references/items/arxiv/math-0407052v3/source/arxiv-source.tex`:
lines 314--341 define the categories and prove the syzygy/transpose
equivalences; 366--399 specify the Artin-algebra case and prove
Theorem 1.4.1; 409--420 state and prove Theorem 1.5. These passages
were read directly. The order-theoretic special case with d=n+1
at lines 401--407 is not being applied to a finite-dimensional algebra.

The same statements and an additional proof are in Osamu Iyama and
Oyvind Solberg, *Auslander-Gorenstein algebras and precluster tilting*,
Advances in Mathematics 326 (2018), 200--240,
[arXiv:1608.04179v2](https://arxiv.org/abs/1608.04179v2), local
`references/items/arxiv/1608.04179v2/source/arxiv-source.tex`,
lines 851--905. This source explicitly uses left modules at lines
362--377. The exact versions and local line locators specify the sources
used here.

## 2. The actual V is the inverse higher translate of the regular module

Take a minimal finite RIGHT projective resolution

    0 -> P_2 -> P_1 -> P_0 -> T -> 0.

The minimal presentation of Omega T is P_2 -> P_1 -> Omega T -> 0.
Hence its transpose is precisely

    Tr_right(Omega T)=coker(P_1* -> P_2*)=V.

In the left-module notation of (1), this is the actual identification

    V=tau_2^-(_A A).                                    (3)

This calculation does not assume A belongs to Y_1. The functor
tau_2^- exists outside Y_1, whereas its inverse-equivalence property
is restricted to Y_1. Thus one cannot cancel tau_2 and tau_2^- on
the regular module using (3) unless the additional condition

    Ext_A^1(DA,A)=0                                     (4)

has been proved. By finite duality, (4) is the corresponding
vanishing of H^1 U with the source/target actions exchanged. This
is exactly a group still present in the canonical second-self-Ext
formula. No side of (3) changes the module action on V.

## 3. An applicable rigid partner and two-fold almost-split extensions

Let Z=tau_2 V, choosing the actual translate from minimal resolutions.
Since V belongs to X_1 and has no projective summand, (1) gives

    Z in Y_1,    tau_2^- Z is stably isomorphic to V.

The translate Z has no injective summand. Every indecomposable
summand V_i of V has a corresponding indecomposable noninjective
Z_i=tau_2 V_i. The chosen inverse translate has no projective
summands, so stable cancellation gives tau_2^-Z_i isomorphic to
V_i as an ordinary module.

The rigidity already proved for V propagates to this one partner.
Indeed (2), first with X=V and target V, and then with Y=Z and
source Z, gives

    Ext_A^1(V,Z)=0,
    Ext_A^1(Z,Z)=D Ext_A^1(tau_2^-Z,Z)=0.                 (5)

Adding or removing projective summands from the first Ext argument
does not change the second equality. This proves Z rigid, not
fully self-orthogonal. The other mixed group Ext_A^1(Z,V) has
not been shown zero.

More generally, for any finite N the available first-Ext vanishing
Ext_A^1(V,N)=0 implies Ext_A^1(N,Z)=0. Thus this applies to every
semi-GP N and to every N of regular grade at least two by the
universal-representability note. This does not put Z in either
of those classes.

For each V_i, (2) gives the nonzero group

    Ext_A^2(V_i,Z_i)=D End_st-A(V_i).                    (6)

The right side is nonzero because V_i is nonprojective. In fact
Hom_A(V_i,A)=0 makes its projective-factor ideal zero, so it is
the dual of the ordinary endomorphism algebra.

There is a genuine two-fold almost-split EXTENSION in (6), by
Iyama--Solberg's theorem at source lines 1857--1894: for an
indecomposable X, such an extension exists if and only if
tau_n X is indecomposable and tau_n^-tau_n X is isomorphic to X.
Both hypotheses hold here. The definition at lines 1672--1690
is an ordinary Yoneda class with the prescribed universal
factorization properties. It does not claim a unique long exact
sequence or put its middle modules in a cluster-tilting subcategory.
The proof at lines 1692--1894 was also read.

The result supplies actual partners and nonzero second extensions,
but not an identification of Z_i with any V_j. In particular (6)
does not force a nonzero second SELF-extension of V or contradict
its newly proved rigidity. Neither a finite tau_2 orbit nor a
closure of add(V) under tau_2 follows from (1).

## 4. Stronger category theorems require missing hypotheses

Iyama--Solberg's definition of an n-precluster-tilting subcategory,
source lines 913--923, requires all of the following: it is a
generator-cogenerator; it is closed under both higher translations;
its Ext in degrees 1 through n-1 vanishes; and it is functorially
finite. The grade-two category has not been supplied with these
properties. In particular its projective object V is not thereby
a generator or an approximation source for every grade-two module.

The further grade/torsion-category statements examined in Zhenhui
Ding, Mohammad Hossein Keshavarz and Guodong Zhou,
*Characterizing higher Auslander(-Gorenstein) Algebras*, local
`references/items/arxiv/2402.17293v2/source/Main2.tex`, use an
n-minimal Auslander--Gorenstein hypothesis, namely

    id(_Gamma Gamma)<=n+1<=domdim Gamma.

See source lines 319--323, 860--882 and 909--958. The Ext-projective
characterization at lines 933--947 is stated for an n-Auslander
algebra and is stronger still. These hypotheses cannot be replaced
by the one-sided condition id(_A A)=2. They supply no unconditional
enough-projectives, torsion-pair or tilting conclusion here.

Likewise Tiago Cruz and Rene Marczinzik's *Higher torsion-free
Auslander-Reiten sequences and the dominant dimension of algebras*,
local `references/items/arxiv/2404.02274v1/source/Higher_torsionfree_AR_sequences.tex`,
introductory theorem at lines 242--248, requires dominant-dimension
bounds on both A and End_A(A direct-sum DA). Those conditions
are absent. No reflexive or higher-torsion-free AR sequence is
deduced from the present injective-dimension assumption.

## 5. Bounded conclusion and provenance

The general restricted higher AR duality applies, identifies the
actual V as tau_2^-A, and gives the rigid partner and two-fold
almost-split extensions above. The stronger cluster-tilting and
grade-category conclusions do not apply under the sole hypothesis
currently available. No source in this bounded comparison supplies universal full
self-orthogonality of V. The [six-dimensional canonical example](2026-09-10-184136-canonical-rigidity-does-not-imply-full-self-orthogonality.md)
in fact disproves that strengthening. It leaves the nonzero-
localization branch unresolved.

The local catalog was checked before discovery. The original
Iyama source was fetched with

    uv run python tools/fetch_arxiv.py math/0407052v3 --source-only

The helper completed and refreshed/audited its selected metadata.
The other sources were already local. Publication novelty was
not investigated.

## Canonical implications

The source-matched higher AR theorem supplies the actual partner Z
and two-fold almost-split extensions used in claim 112. It gives no
closure of add(V) under the higher translation. The GSC agent and
the lead independently checked the deductions in §§2–3 and the
original Iyama and Iyama–Solberg passages cited there.
