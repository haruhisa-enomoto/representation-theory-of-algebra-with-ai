# Kaufman's dissertation: verified results and limits of the coherence route

Date: 2026-09-16T17:15:55+09:00
Agent: codex

## Source and scope

Benjamin Kaufman, *On the Extension Conjecture for Koszul Algebras*,
Syracuse University PhD dissertation, June 2026, SURFACE dissertation 2358
(published in the repository in August 2026).
[Official record](https://surface.syr.edu/etd/2358/).
This note assumes familiarity with minimal resolutions, Yoneda products,
Koszul duality, and graded Cartan matrices.

The owner supplied the PDF at
`<local-download:On the Extension Conjecture for Koszul Algebras.pdf>`.
The preserved local copy is
`references/items/papers/kaufman-2026-extension-koszul/original/dissertation.pdf`,
catalogued as `paper:kaufman-2026-extension-koszul`. Its SHA256 is
`ee7db95456a9fc66dbdd067d2d9fe68274b813aac46176d1c4525576c1056c90`.
The 148-page PDF was prepared with `tools/prepare_reference.py`; the derivative
is `references/derived/text/kaufman-2026-extension-koszul.txt`. Numbered main-text
page p is PDF page p+7. Load-bearing displays were checked against rendered pages.
The PDF and derivatives are local reference material, not tracked evidence files.

The previous abstract-only report is now replaced by source-checked results.
No exact arXiv counterpart was located. The forward-citation lookup was
incomplete: Semantic Scholar returned HTTP 429 and OpenAlex returned no exact
matching work. This does not establish absence of citations or later results.

The dissertation uses right modules and
`E=Ext_A^*(A_0,A_0)^op`; `F(M)=Ext_A^*(M,A_0)` is a right E-module.
All assertions below are for finite-dimensional split basic algebras over an
arbitrary field, unless an infinite-dimensional Koszul dual is explicitly named.
Passing to opposite algebras transports the recurrence statements to the
thread's left-module convention. The general Extension Conjecture remains open.

## Two vertices and radical fourth power zero

**Proved/literature.** Theorem 4.25, printed pp. 68–72 (PDF 75–79), proves:
if `A=kQ/I` is standardly graded, Q has two vertices and a loop at vertex 1,
and `J^4=0`, then the (1,1)-entry of the inverse graded Cartan matrix is
not a polynomial. Consequently the marked simple has nonzero self-Ext in
infinitely many degrees. Koszulity is not assumed; standard grading is essential
to this statement. It is not an all-degree nonvanishing theorem.

For the source convention, `H_ij(t)=sum_d dim_k(e_j A_d e_i)t^d`.
Proposition 4.18, printed pp. 62–63, derives the implication from the
minimal graded-resolution Euler identity of Theorem 4.12. A fixed internal
degree receives only finitely many homological contributions because the
shifts in homological degree n are at least n. If marked self-Ext vanishes
eventually, only finitely many finite-dimensional graded terms can contribute
to the inverse diagonal. Hence that diagonal is polynomial. Without Koszulity
the converse need not hold, because Euler coefficients can cancel.

Here is a check of the coefficient argument, retaining the hypotheses that
make it work. Write `H=[[A,B],[C,D]]`, with coefficients `a_i,b_i,c_i,d_i`
in degrees i=1,2,3, and constant coefficients 1,0,0,1. Set `a=a_1>0`,
`d=d_1`, and `s=a+d`. If the inverse diagonal is polynomial, then
`D=X Y`, where `X=det H`. Comparison of low-degree coefficients excludes
`deg Y<=1`. Thus `X=1+s t` and

```text
Y=1-a t+(d_2+a s)t^2,
d_3=s(d_2+a s)>0.
```

Since `X` divides `BC`, transpose H if necessary to arrange `X|C`.
Then `c_3=s(c_2-s c_1)`. Standard generation in degree one implies
`c_2<=s c_1`; nonnegativity gives `c_3=0` and `c_2=s c_1`.
The degree-six determinant identity gives `a_3=0`. The degree-two and
-three identities, together with `d_3<=d d_2+b_2 c_1`, imply
`a(a_2+a d+d^2)<=0`, hence `a_2=d=0`.
Finally `d_3<=d d_2+b_1 c_2` implies `a^3<=0`, a contradiction.
The multiplication maps used for these inequalities are surjective onto
products of homogeneous components; no embedding into a tensor product is needed.

The numerical method has explicit limits. Example 4.19 (printed pp. 63–64)
is a two-vertex monomial algebra with `J^5=0` and inverse diagonal
`1-t+t^2`. Example 4.26 (printed pp. 72–73) has three vertices,
`J^3=0`, and inverse diagonal `1-t`. Both have a loop and satisfy Extension;
these are counterexamples to the converse numerical criterion, not to Extension.
They prevent extrapolation of this particular nonpolynomial-diagonal argument.

## Quadratic Gröbner bases

**Proved/literature.** Theorem 6.17, printed p. 125 (PDF 132), proves
`Ext_A^n(S,S)!=0` for every n>=1 when A has a homogeneous quadratic Gröbner
basis for an admissible path order and the vertex of S carries a loop.
Proposition 6.14 supplies a resolution generator with leading path equal to
the nth power of that loop, and Theorem 6.15 gives minimality in the quadratic
Gröbner-basis case.

The order must be held fixed. Let alpha be the loop and choose the order
realizing the quadratic Gröbner basis. Finite dimensionality and the positive
grading give `alpha^N in I` for some N. A quadratic leading monomial must
divide this pure path, so `alpha^2` is already a leading monomial for this same
order. There is no need to change the order to make alpha largest, which could
lose the quadratic-basis hypothesis. The proof's final occurrence of the tip
`alpha^2` is read as `alpha^n` in its nth resolution term.

This does not prove the assertion for every Koszul algebra. Section 6.4,
printed pp. 125–132, identifies a defect in a proposed modified algorithm:
joint tip reduction can move a relation generator outside the relation
submodule; rewriting it back can cancel the leading term one meant to preserve.
The alternative linear-algebra algorithm produces a linear resolution but
supplies no such control of tips. This is an obstruction reported and explained
by the author; the present note does not certify a new resolution algorithm.

## Coherence and eventual quasi-Koszul syzygies

Theorem 3.6 and Remark 3.7, printed p. 34 (PDF 41), support the coherent-dual
special case of existing Claim 31. The source states right coherence without
the graded qualifier. Its proof uses finite generation of resolutions of
homogeneous loop-power ideals, so the agent criterion also gives the graded
form. Literature status here attaches to the stated ungraded coherent special
case; the graded extension retains the existing agent proof.
The stronger local `FP_infinity` criterion and its August 8 agent proof retain
their original provenance. The dissertation is independent literature support
for the coherence corollary, not evidence that the whole existing claim is new.

**Proved/literature.** Theorems 5.14, 5.28, and 5.30, printed pp. 86,
102–104 (PDF 93,109–111), identify the following equivalent conditions:

1. E is graded right coherent.
2. Every finite right A-module M has a quasi-Koszul syzygy.
3. F(M) is finitely generated over E for every finite right A-module M.

Here quasi-Koszul means that F(M) is generated in cohomological degree zero.
The syzygy index can depend on M; the theorem concerns ungraded modules too.
This is not a uniform syzygy bound or a claim that every Koszul dual is coherent.

For the difficult implication toward coherence, the proof realizes any
same-degree finitely generated submodule of an indecomposable projective E-module
as the image of `F(T)->F(Omega^d S)` induced by a surjection
`Omega^d S -> T` onto a semisimple module. Theorem 5.17 identifies finite
presentation of that image with an eventual quasi-Koszul syzygy of its kernel.
Proposition 5.11 reduces coherence to these same-degree submodules. Conversely,
induction on Loewy length, applied to `0->MJ->M->M/MJ->0`, uses coherence
on the connecting image inside a finite projective E-module. This makes F(M)
finitely generated. Since E is generated in degree one, its sufficiently high
tail is generated in a single degree, giving the quasi-Koszul syzygy.

Theorem 5.18, printed pp. 90–93, gives a finer conditional translation.
For `0->K->B->T->0` with B weakly Koszul and T semisimple,
K has a weakly Koszul syzygy if and only if the image of `F(T)->F(B)`
is of graded type `FP_infinity`. Weakly Koszul means that F(B) has a
linear E-resolution. In particular, for a nonzero loop power u^i, the kernel
of the representing map `Omega^i S->S` translates the loop-power ideal
condition into a module-theoretic condition. It does not establish that condition.

## A loop ideal need not be finitely presented

**Proved/literature**, with the omitted normal-form argument supplied here:
Example 5.13, printed pp. 85–86 (PDF 92–93), already defeats a universal
loop-ideal finiteness assertion, not merely coherence for arbitrary ideals.
Use paths multiplied in traversal order and the quiver

```text
alpha:1->1, beta:1->2, gamma:2->1, delta:2->2, x:1->3,
R=kQ/(alpha beta-beta delta, delta gamma-gamma alpha, alpha x).
```

R is the Koszul dual of a finite-dimensional Koszul algebra with radical
cube zero, but the right loop ideal alpha R is not finitely presented.

To check the statement directly, use degree-lexicographic order with
`alpha>delta>beta>gamma>x`. The tips are `alpha beta`, `delta gamma`,
and `alpha x`; none overlaps another tip. Thus these three rules are a
quadratic Gröbner basis, with no higher overlap chains. The simples have
linear resolutions of length at most two (as displayed in the source), so
the quadratic dual is finite-dimensional and concentrated in degrees 0,1,2.

Put `w=beta gamma`. The normal paths starting at vertex 1 are exactly

```text
w^n alpha^m       (n,m>=0),
w^n beta delta^m  (n,m>=0),
w^n x            (n>=0).
```

Left multiplication by alpha sends the first two families, respectively, to
`w^n alpha^(m+1)` and `w^n beta delta^(m+1)`; it kills the third family.
The surviving images are distinct normal paths. Hence

```text
ann_(e_1 R)(alpha) = direct-sum_(n>=0) k w^n x.
```

Vertex 3 is a sink, so every summand is a simple projective right module
and right multiplication cannot generate a different w^n x. The annihilator
is not finitely generated; therefore alpha R is not finitely presented.
At the same time all alpha^n survive as normal paths. Thus the example
satisfies recurrence at this loop and is not an Extension counterexample.
This is an exact symbolic proof over every field, not a bounded computation.

The distinction matters for Claim 31. Its local finiteness hypothesis remains
sufficient but cannot be asserted for arbitrary loops in arbitrary finite
dimensional Koszul duals. Theorem 5.18 correspondingly excludes an eventual
weakly Koszul syzygy for the kernel associated with this loop direction.

## The doubling theorem needs an additional trace argument

Theorem 5.34, printed pp. 106–108 (PDF 113–115), claims that if the kernel
representing a nonzero u^i has a weakly Koszul syzygy, then u^(2i) is nonzero.
Its proof obtains a Hattori–Stallings trace equal to the class of u^i.
Under u^(2i)=0 the restricted endomorphism vanishes, so the proof concludes
that this contradicts u^i!=0.

The trace lives in `E/[E,E]`, the quotient by the linear span of ordinary
commutators, not in E. Nonzero u^i in E need not have a nonzero class there.
For degree one a loop is detected by this quotient, but this does not extend
automatically to higher powers. For example, in the connected quadratic algebra

```text
R=k<x,y,z>/(xy-yx-z^2),
```

the order `x>y>z` makes xy the leading word with no self-overlap.
Consequently R is Koszul, its dual is finite-dimensional with Hilbert series
`1+3t+t^2`, and z^2 is a nonzero normal word. Nevertheless
`z^2=xy-yx` has zero class in `R/[R,R]`. This directly disproves the
trace-detection inference even within the relevant class of dual algebras;
it does not refute Theorem 5.34, since z is nonnilpotent here.

Accordingly the general doubling statement is **unverified** in this integration.
The proof does give the implication when the extra condition
`[u^i]!=0 in E/[E,E]` is imposed. The i=1 case has that condition for a
nonzero loop. Neither the checked coherence theorem nor the independent
Claim 31 proof is withdrawn by this gap.

## Consequences for the resumed proof campaign

The owner resumed the Extension target on September 16 and requested this
literature integration first. Claims 92–94 record the two positive recurrence
theorems and the coherence characterization; Claim 95 records the loop-ideal
obstruction. Claim 31 gains the matching source citation without replacing
its stronger agent result. No claim of a full resolution or new literature
novelty follows from this checkpoint.

The obstruction is now precise. A general Koszul proof cannot assume coherence,
cannot assume finite presentation for every loop ideal, and cannot propagate
higher loop powers by identifying algebra elements with their trace classes.
A more focused possible statement would impose the hypothetical finite-return
condition `eEe` finite-dimensional before trying to prove finite-type resolutions
for the powers of a marked loop. Example 5.13 does not test that statement:
its alpha powers make eEe infinite-dimensional. Establishing the required
finite-type assertion under that extra hypothesis would allow Claim 31 to
exclude the hypothetical counterexample in the Koszul class. It is presently
open and is not a result supplied by the dissertation. Even success there
would leave the general non-Koszul Extension Conjecture open.

## Canonical implications

- Resume the existing Extension campaign at the owner's stated scope and
  synchronize its umbrella and thread-index status.
- Add Claims 92–95 at `proved/literature`; preserve the local proof and original
  provenance of Claim 31 while adding literature evidence for its corollary.
- Replace the abstract-only Kaufman opportunity by the checked source boundary.
  Do not use Theorem 5.34 beyond its extra trace-nonvanishing condition.
- No QPA computation was needed and no `data/` output was produced.
