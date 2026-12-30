# JHP torsion classes force tau-tilting finiteness

Date: 2026-09-06T14:14:13+09:00
Agent: codex
Status: proved/agent; Gorsky--Williams Conjecture 3.26 remains open.

## Statement and conventions

Let A be a finite-dimensional algebra over an algebraically closed field k,
and use finite-dimensional right modules. Suppose every functorially finite
torsion class in mod A has the Jordan--Hölder property (JHP) for its inherited
exact structure. Then A is tau-tilting finite, every torsion class is
functorially finite and has JHP, and every brick has simple socle.

More generally, every relative simple in any JHP torsion class over an Artin
algebra is uniform. Independently of JHP, a finite-dimensional algebra over
an algebraically closed field has only finitely many uniform left-finite
bricks. Here left-finite means that the smallest torsion class T(B)
containing B is functorially finite; uniform means that any two nonzero
submodules intersect, equivalently that the socle is simple in finite length.

Consequently every tau-tilting infinite algebra over an algebraically closed
field has infinitely many nonuniform left-finite bricks. Each such brick
provides an explicit pair of incompatible relative composition series in
its functorially finite torsion class T(B).

## Proof

A torsion class is quotient- and extension-closed. Its inherited exact
category is a length category: induction on ambient module length gives
a finite composition series by relative simples. A nonzero object B is
relative simple precisely when it has no nonzero proper submodule belonging
to the torsion class (the quotient automatically belongs).

Suppose B is relative simple in a JHP torsion class T but is not uniform.
Choose nonzero submodules U,V of B with U intersect V=0. There is an exact
sequence

    0 -> B -> B/U direct-sum B/V -> B/(U+V) -> 0,

where the first map is diagonal and the last takes the difference of the
residue classes. All terms belong to T. Refining the quotient gives a
relative composition series of the middle term containing B. On the other
hand, concatenate relative composition series of B/U and B/V. Their factors
have ambient length strictly smaller than B, so this series contains no B.
This contradicts JHP. Notice that U and V need not themselves belong to T;
only their quotients are used in the exact category. This proves uniformity.

For every brick B, B is relative simple in T(B)=Filt(Fac B). Indeed every
nonzero object X of T(B) receives a nonzero map from B: take the first
nonzero term of a Fac B filtration of X and a nonzero component of an
epimorphism from a finite direct sum of copies of B onto it. If X is also a
submodule of B, composition gives a nonzero endomorphism of B, hence an
isomorphism, forcing X=B. Thus the hypothesis makes every left-finite brick
uniform.

Pass to a basic Morita-equivalent algebra for the finiteness argument;
exact equivalence preserves all properties at issue. Write I_1,...,I_n
for its indecomposable injectives and put d=max dim_k I_i. Any uniform
finite module embeds in the injective envelope of its simple socle, so
all uniform bricks have dimension at most d.

Cao's theorem says that left-finite multi-semibricks are determined up to
isomorphism by their Newton polytopes; in particular this holds for
left-finite bricks. His Newton polytope is the convex hull of the dimension
vectors of all quotient modules. For a module of dimension at most d,
these vectors lie in the finite set of nonnegative integral n-tuples with
coordinate sum at most d. There are only finitely many subsets, hence
finitely many possible Newton polytopes. Therefore there are only finitely
many uniform left-finite bricks. Cao uses left modules; apply his theorem
to the opposite algebra to obtain exactly our right-module assertion.

Under the hypothesis all left-finite bricks are uniform, so there are
finitely many left-finite bricks. The Demonet--Iyama--Jasso theorem now
implies tau-tilting finiteness. Their torsion-class characterization then
implies every torsion class is functorially finite. In particular every
brick is left-finite, and the preceding uniformity argument applies to
every brick. It also follows that every torsion class has JHP.

Finally, if A is tau-tilting infinite, the same DIJ theorem gives infinitely
many left-finite bricks. Only finitely many are uniform by the argument
above. For every remaining B, choose disjoint nonzero U,V in its socle.
The displayed sequence and the two refinements give the asserted JHP
failure inside the functorially finite class T(B).

## Exact source audit

- Mikhail Gorsky and Nicholas J. Williams, *A structural view of maximal
  green sequences*, arXiv:2301.08681v3, local
  `references/items/arxiv/2301.08681v3/source/2023-04-25.tex`, lines
  1144--1148: Conjecture 3.26, under the JHP hypothesis, equal brick sets
  characterize square-equivalence of maximal green sequences. The paper
  has Artin scope; the attack here uses all finite-dimensional algebras over
  algebraically closed fields. Lines 1150 onward describe the incoming-fork
  JHP failure. Public landing: https://arxiv.org/abs/2301.08681v3 .
- Peigen Cao, *Newton polytopes in cluster algebras and tau-tilting theory*,
  arXiv:2602.07929v2, local
  `references/items/arxiv/2602.07929v2/source/main.tex`: algebra and field
  assumptions at line 274, quotient-polytope definition at line 280,
  left-module convention at line 697, left-finite definition at line 1444,
  detection theorem at lines 1534--1536 and proof through 1560. The brick
  special case already follows from the preceding lemma at lines 1523--1531.
  Public landing: https://arxiv.org/abs/2602.07929v2 .
- Laurent Demonet, Osamu Iyama, and Gustavo Jasso, *Tau-tilting finite
  algebras, bricks, and g-vectors*, arXiv:1503.00285v6, local
  `references/items/arxiv/1503.00285v6/source/content.tex`: lines 1014--1019
  define precisely the left-finite brick set; lines 1034--1049 give its
  finiteness equivalence with tau-tilting finiteness; lines 876--889 give
  the equivalence with all torsion classes being functorially finite and
  finiteness of the torsion lattice.

The local catalog was checked before source discovery. On 2026-09-06T14:14:13+09:00 the public
arXiv histories still ended at GW v3 and Cao v2. The command
`uv run python tools/reference_citations.py 2301.08681 --json` completed
Semantic Scholar's two citing results, on affine Tamari lattices and type-A
oriented matroids; OpenAlex failed exact-title matching. A retry with the
correct full title and `--provider openalex --json` also failed. Focused
public searches and the local GW sequel did not identify a general
resolution. These checks do not establish publication novelty of the present
theorem or certify completeness of the search.

## Remaining obstruction

This is a necessary-condition theorem, not a resolution of Conjecture 3.26.
It removes the possible failure of left-finiteness for an extension brick:
under the premise every brick now generates a functorially finite torsion
class. It does not show that a nonsplit extension of Hom-orthogonal bricks
is uniserial, or provide another argument for square-equivalence.

Uniformity alone cannot fill that gap. For the hereditary incoming fork
1 -> 3 <- 2, all six indecomposables (and therefore all bricks) have simple
socle, but the dimension-(1,1,1) brick is not uniserial. This algebra is
tau-tilting finite and is precisely the sort of same-brick-set obstruction
in GW. It fails the full JHP hypothesis: in the torsion class generated by
the two source projectives, that brick has relative series with factors
(P_1,S_2) and (P_2,S_1). Thus tau-tilting finiteness plus uniformity of all
bricks is strictly weaker than the hypothesis and cannot replace it.

The current proof route needs further use of global JHP to control these
nonuniserial extension bricks. No such implication or counterexample
satisfying global JHP was established. The authoring-agent audit checked
the diagonal exact sequence, the relative-simplicity argument, the field
and module-side transport, and the precise literature finiteness inputs.
There was no new durable algebra computation.

## Canonical implications

Add the theorem to the paper-conjecture claim catalog and cite it from the
brick status map. The eleventh union target remains unresolved; the campaign
still has ten resolved targets. Claims 13 and 27 retain independent value:
they give positive cases and an exact transition rule, respectively, which
are not subsumed by this necessary condition.
