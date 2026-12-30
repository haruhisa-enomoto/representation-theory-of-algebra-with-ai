Date: 2026-07-12 11:33 JST
Agent: codex
Type: handoff

# Tilted windows, Coxeter words, and the unresolved quotient boundary

## Outcome

There is a precise and useful tilted-algebra package, but the literature does
not currently close the incidence-OP argument.

For every connected representation-finite tilted algebra (B), the entire
Auslander--Reiten quiver is a finite **full translation subquiver** of
\(\mathbb ZQ\), containing the connecting section.  The standard sources do
not say that this finite subquiver is convex in the ambient \(\mathbb ZQ\), so
"finite full AR window" is the safe formulation.

Brenner--Butler theory separates the indecomposables into two finite hereditary
sectors.  Amiot--Iyama--Reiten--Todorov classify the relevant finite sector
classes by a co-(c)-sortable word and a (c)-sortable word.  These two words
have a natural reduced concatenation whose inversion roots are exactly the
Grothendieck classes of all indecomposable (B)-modules.  This gives a clean
root-level candidate for the Bruhat word.

The missing assertion is nevertheless the original categorical one: quotient
closure in the tilted heart is not the product of quotient closure in the two
sectors.  Maps across the wall are \(\operatorname{Ext}^1_H\)-maps and their
images contribute collectively to traces in one sector.  Neither AIRT nor the
heart/sorting results of Qiu control this mixed trace.  Moreover, the explicit
six-point incidence example from
`2026-07-12-1345-codex-n6-root-sorting-obstruction.md` proves that the canonical
inversion-root position labelling does **not** identify individual
quotient-closed states with Armstrong-sorted supports.  Thus the root-level
candidate cannot be promoted state by state.

Bautista's reflection chain for algebras satisfying condition \((*)\), which
includes incidence algebras, is a genuine incidence-specific alternative to an
arbitrary HRS wall.  It identifies all nonexceptional indecomposables at each
valid APR step.  But its theorem does not preserve quotient closure across the
exceptional simple.  The unproved boundary is exactly the exceptional-simple
extension condition used explicitly in the hereditary proof of
Oppermann--Reiten--Thomas.

There remains a narrower aggregate possibility: both a simple-projective
deletion on the algebra side and a left descent on the Bruhat side give a
factor \(1+q\).  The two residual half-polynomials have no known identification,
and I found no theorem supplying one.

## 1. Exact finite-window statement

Let \(H=kQ\) be hereditary, let \(T\) be a tilting (H)-module, and put
\(B=\operatorname{End}_H(T)\).  The connecting component of
\(\Gamma(\operatorname{mod}B)\) contains a section
\(\Sigma\cong Q^{\mathrm{op}}\).  A connected translation quiver containing a
section is isomorphic to a full translation subquiver of \(\mathbb Z\Sigma\).
If (B) is representation finite, its connecting component is the whole AR
quiver.  Consequently

\[
  \Gamma(\operatorname{mod}B)
  \quad\text{is a finite full translation subquiver of}\quad
  \mathbb Z Q^{\mathrm{op}}.
\]

This is obtained by combining Assem--Simson--Skowroński,
*Elements of the Representation Theory of Associative Algebras I*, local text
`references/derived/text/assem-simson-skowronski-elements-I.txt`, lines
22953--22970 (section embedding), 24092--24165 (the connecting section and its
convexity inside the connecting component), and 24167--24186 (the
representation-finite component is all of \(\Gamma(\operatorname{mod}B)\)).
The original Happel--Ringel source is consistent with this: local text
`references/derived/text/ringel-tilted-algebras.txt`, lines 2001--2070 and
2558--2562.

Two cautions matter.

1. The cited embedding is *full* as a translation subquiver.  The section is
   convex in the connecting component.  These statements do not imply, and the
   source does not assert, that the entire finite image is convex in the
   ambient \(\mathbb ZQ\).
2. The theorem itself does not require an a priori Dynkin assumption on the
   hereditary presentation.  The useful object is the finite window, not an
   identification of (Q) with a Dynkin diagram.

## 2. The two hereditary sectors and the exact mixed trace

The tilting module gives the torsion pair in \(\operatorname{mod}H\)

\[
  \mathcal T=\operatorname{Fac}T,
  \qquad
  \mathcal F=\{F:\operatorname{Hom}_H(T,F)=0\},
\]

and a split torsion pair \((\mathcal X,\mathcal Y)\) in
\(\operatorname{mod}B\).  Writing

\[
  Y(M)=\operatorname{Hom}_H(T,M)\quad(M\in\mathcal T),
  \qquad
  X(F)=\operatorname{Ext}^1_H(T,F)\quad(F\in\mathcal F),
\]

the Brenner--Butler equivalences give

\[
  \mathcal Y\simeq\mathcal T,
  \qquad
  \mathcal X\simeq\mathcal F,
  \qquad
  \operatorname{Hom}_B(\mathcal X,\mathcal Y)=0.
\]

Useful exact local references are
`references/derived/text/assem-simson-skowronski-elements-I.txt`, lines
15554--15569, 15642--15658, and 15765--15792, and the Happel--Ringel text at
lines 62--73, 100--107, 506--543, and 1879--1934.

Under the derived equivalence, (Y(M)) corresponds to (M), whereas (X(F))
corresponds to (F[1]).  Hence

\[
\begin{aligned}
 \operatorname{Hom}_B(Y(M),Y(N))&\cong\operatorname{Hom}_H(M,N),\\
 \operatorname{Hom}_B(X(F),X(G))&\cong\operatorname{Hom}_H(F,G),\\
 \operatorname{Hom}_B(Y(M),X(F))&\cong\operatorname{Ext}^1_H(M,F),\\
 \operatorname{Hom}_B(X(F),Y(M))&=0.
\end{aligned}
\]

Now split any chosen additive subcategory as
\(\mathcal C=\mathcal C_X\sqcup\mathcal C_Y\).  For an unchosen
indecomposable target the trace is therefore

\[
  \operatorname{Tr}_{\mathcal C}(Y)
    =\operatorname{Tr}_{\mathcal C_Y}(Y),
  \qquad
  \operatorname{Tr}_{\mathcal C}(X)
    =\operatorname{Tr}_{\mathcal C_X}(X)
      +\operatorname{Tr}_{\mathcal C_Y}(X).
\]

The second summand in the second formula is the collective evaluation of all
the spaces \(\operatorname{Ext}^1_H(M,F)\) represented by the chosen
\(Y(M)\)'s.  This is the exact splice obstruction: sectorwise classification
does not decide whether that sum fills an excluded (X).

## 3. What the sortable-word theorems do give

Amiot--Iyama--Reiten--Todorov, *Preprojective algebras and c-sortable words*,
local source `references/items/arxiv/1002.4131/source/csortable5.tex`, proves:

- the layer/root formula at lines 442--487, especially 464--473;
- the (c)-sortable construction and classification of finite torsionfree
  classes at lines 866--874 and 1012--1056;
- the dual co-(c)-sortable construction and classification of finite
  torsion classes at lines 1060--1130;
- the corresponding sector AR quivers as full subquivers of \(\mathbb ZQ\) at
  lines 977--1008 and 1060--1130.

Qiu's HRS-heart interpretation supplies compatible context but no stronger
quotient theorem: Yu Qiu, *c-sortable words as green mutation sequences*, local
source `references/items/arxiv/1205.0034/source/Qiu.PLMS.tex`, lines 520--545,
843--897, 1253--1320, and 1345--1360.

Here is the resulting root-level splice.  Let (a) be the co-(c)-sortable
word encoding \(\mathcal T\) and (b) the (c)-sortable word encoding
\(\mathcal F\), with the AIRT conventions.  Then

\[
  \Omega=b^{-1}a^{-1}
       =\operatorname{reverse}(b)\operatorname{reverse}(a)
\]

is reduced.  Indeed, the root sequence for the (b^{-1}) block is obtained by
applying (b^{-1}) to the negatives of the roots of the shifted objects
\(F[1]\).  The roots for the second block are (b^{-1}\beta), where \(\beta\)
runs over the roots of \(\mathcal T\).  Since no \(\beta\) is an inversion root
of (b), all these latter roots are positive, which is precisely the reduced
concatenation test.  After the HRS sign and the common (b^{-1}) basis change,
the complete root sequence of \(\Omega\) is the set of classes of all
indecomposable (B)-modules.

This is a root enumeration only.  AIRT classifies \(\mathcal T\) and
\(\mathcal F\) themselves; it does not classify arbitrary quotient-closed
subsets of the tilted heart, and it does not evaluate the mixed trace above.

The six-point correction is decisive here.  In the hard affine-(D_5)
certificate, inversion position 2 is the root
\(s_1(\alpha_2)=\alpha_1+\alpha_2\), hence the thin indecomposable on
\(1<4\).  The singleton support \(\{2\}\) is Armstrong-sorted, but deleting
that module from the full category is impossible: the thin fork on
\(1<4,1<5\) surjects onto it.  Thus even when the root word is numerically
correct, its canonical positions do not model quotient-closed states.

Armstrong's theorem is one-way: sorted supports form a supersolvable
antimatroid whose underlying elements lie in a lower Bruhat interval.  It does
not say that every supersolvable antimatroid is a sorting antimatroid.  See
Drew Armstrong, *The Sorting Order on a Coxeter Group*, local source
`references/items/papers/armstrong-the-sorting-order-on-a-coxeter-group/source/sorting_JCTA.tex`,
lines 302 and 572--647.

## 4. Bautista's incidence-specific reflection chain

R. Bautista, *On algebras close to hereditary Artin algebras*,
An. Inst. Mat. Univ. Nac. Autónoma México 21 (1981), 21--104, studies the
condition

\[
  (*)\qquad\text{every nonzero map between indecomposable projectives is
  monic}.
\]

The paper explicitly notes that incidence algebras satisfy \((*)\); see local
OCR `references/derived/text/bautista-algebras-close-hereditary.txt`, lines
1--16.  Its Theorem A (lines 31--46) characterizes finite type by eventual
projectivity under (D\operatorname{Tr}).

The relevant reflection mechanism is real:

- Theorem 4.1, lines 2141--2166, gives an APR equivalence between the full
  subcategories excluding a simple projective (S) and excluding the new
  simple injective (S'\), under
  \(\operatorname{Hom}(\operatorname{Tr}DS,A)=0\).
- Proposition 4.7, lines 2242--2335, selects an allowed (S), preserves
  \((*)\), and controls the projective poset.
- Proposition 4.12, lines 2355--2371, iterates these steps through a finite
  chain of finite-type algebras satisfying \((*)\).
- Lines 2414--2450 and 2541--2565 use the chain to prove the eventual
  preprojectivity statement.

Thus a valid Bautista step has no unidentified "mixed" nonexceptional
indecomposable: all indecomposables other than the two exceptional simples are
matched.  This makes the route sharper for incidence algebras than a generic
heart tilt.

It still does not give the desired invariant.  The equivalence is between
proper full subcategories, not an exact equivalence of the ambient abelian
categories.  It does not state that a matched set is quotient closed.  The
missing data are extensions through the exceptional simple, of the form

\[
  0\longrightarrow Y'\longrightarrow Z'
   \longrightarrow (S')^r\longrightarrow0.
\]

This is not merely a possible technicality.  Oppermann--Reiten--Thomas,
*Quotient closed subcategories of quiver representations*, local source
`references/items/papers/oppermann-reiten-thomas-quotient-closed-subcategories-of-quiver-representations/source/arxiv_2014-01-10.tex`,
uses exactly this extra condition in the hereditary reflection induction at
lines 1752--1800, especially Lemma 8.1(2), after stating the hereditary
cofinite theorem at lines 417--420 and 1729--1748.  Its reducedness argument
also uses containment of preprojective ideals at lines 1833--1844.  Bautista's
projective-poset induction contains neither an exceptional-extension
quotient-closure theorem nor an analogue of that ideal argument.

Accordingly, Bautista supplies the right reflection skeleton but not the
categorical boundary lemma needed to transport quotient-closed subcategories.

## 5. The aggregate factor and the exact remaining identity

There is a small exact match which survives the statewise obstruction.

Let (S) be a simple projective (A)-module.  Membership of (S) is a free
coordinate in the set of additive quotient-closed subcategories:

- an epimorphism onto (S) splits, so modules not containing (S) as a
  summand cannot acquire (S) as a quotient;
- after adjoining (S), if an excluded indecomposable (X\ne S) were newly
  generated, then (X/\operatorname{Tr}_{\mathcal C}(X)) would be generated
  by (S), giving a split quotient (X\twoheadrightarrow S), impossible for
  indecomposable (X\ne S).

Therefore, if rank means the number of selected indecomposable isoclasses,

\[
 R_Q(A;q)=(1+q)
   \sum_{\substack{\mathcal C\text{ quotient closed}\\S\notin\mathcal C}}
     q^{|\mathcal C|}.
\]

On the Coxeter side, if (s) is a left descent of (w), the lifting property
pairs every (u\le w) with (su\le w), with lengths differing by one.  Hence

\[
 P_w(t)=\sum_{u\le w}t^{\ell(u)}
       =(1+t)
         \sum_{\substack{u\le w\\\ell(su)=\ell(u)+1}}t^{\ell(u)}.
\]

The residual sum is generally not (P_{sw}(t)).  For example, for the longest
element (w_0\in S_3),

\[
 P_{w_0}(t)=(1+t)(1+t+t^2),
 \qquad
 P_{sw_0}(t)=(1+t)^2.
\]

Thus a Bautista induction would need a new theorem identifying

\[
 \sum_{\substack{\mathcal C\text{ quotient closed}\\S\notin\mathcal C}}
 q^{|\mathcal C|}
 \quad\text{with the appropriate reversed Bruhat ascent-half polynomial.}
\]

No checked source among Bautista, Happel--Ringel, AIRT, Qiu, Armstrong, or ORT
states this aggregate identity.  A targeted literature search located general
results on Bruhat lifting, parabolic decompositions, and special matchings, but
no representation-theoretic theorem identifying this half-polynomial with
quotient-closed subcategories under APR reflection.

## Recommended next use of this route

Do not pursue a statewise root-position/sorting bijection; the (n=6) fork is
an explicit counterexample.  A continued tilted/Bautista attack should be
formulated as the following strictly narrower lemma:

> For a valid Bautista APR step at a simple projective, prove a recurrence for
> the **rank generating polynomial** of quotient-closed subcategories, without
> requiring a bijection of individual states, and identify its residual half
> with the Bruhat ascent half under the root word.

This is independent enough to evade the (n=6) label obstruction, but it is a
new theorem rather than a consequence already present in the cited
literature.

## Proposed ledger changes

None without owner instruction.  If this route is later recorded, the finite
full-AR-window theorem and the two-sector/root-word construction can be listed
as proved ingredients.  The ambient-convex-window claim, the statewise
root-sorting identification, and quotient-closure invariance under Bautista
reflection must not be listed as proved.  The remaining aggregate
half-polynomial identity is open.
