# Local module properties need not pass to smaller composition factors

Date: 2026-09-12T12:44:39+09:00
Agent: /root

Status: proved/agent corollary using standard Kronecker modules.
Publication novelty is not claimed. QPA checks are supplementary.

## Original question and scope

Auslander–Reiten, *Modules determined by their composition factors*,
Illinois Journal of Mathematics 29 (1985), 280–301,
[DOI 10.1215/ijm/1256045730](https://doi.org/10.1215/ijm/1256045730),
ends §4 on printed p. 296 with a question about inheritance of the
preceding local properties by indecomposable modules whose composition
factors occur among those of the given module. The question explicitly
adds the property of not lying on a cycle of irreducible maps.

This passage was already retained under AUS-F037 in READING-AUDIT.md;
it is now normalized as AUS-072. The preceding paragraphs and §4's
opening impose no standing finite-representation-type hypothesis.
The definition of [M] in the introduction counts multiplicities.
The example below has an actual proper quotient N of M, with
[N:S]≤[M:S] for every simple S. Thus it answers both the support-only
and the multiplicity-bounded readings of the question.

The nine properties considered here are the local properties explicitly
discussed on pp. 295–296, including Example 4.2(e)–(g). For an
indecomposable module U they are:

1. U starts no short chain U→X→τU.
2. U is not the middle of a short chain X→U→τX.
3. Hom(U,τU)=0.
4. Stable Hom(U,τU)=0, with maps through projectives factored out.
5. U is determined by its composition factors among indecomposables.
6. End(U) is a division ring.
7. U is determined among indecomposables by g(U)=[P₀(U)]−[P₁(U)],
   using a minimal projective presentation and formal projective classes.
8. The function X↦length Hom(U,X) on indecomposables depends only on [X].
9. U lies on no cycle of irreducible maps.

In a short chain both maps are nonzero and X is indecomposable.
Cycles of irreducible maps do not require a nonzero composite.
We give one pair M,N for which M satisfies all nine properties and N
satisfies none. This is an inheritance question, distinct from the
equal-composition-factor uniqueness questions AUS-041–044.

## A proper quotient over the Kronecker algebra

Let k be any algebraically closed field and Λ=kQ, where Q has two
arrows a,b:1→2 and no relations. This algebra has dimension four.
Use left modules with composition-order products; equivalently use
vector spaces and linear maps in the arrow directions. Write P_i for
the indecomposable projective at vertex i. Then

    dim P₁=(1,2),    P₂=S₂,    dim P₂=(0,1).

Define M with dimension vector (2,3) by

    a_M(x,y)=(x,y,0),    b_M(x,y)=(0,x,y).

This is the standard preprojective Q₂. It has End(M)=k and
τM=P₂=S₂. These facts also follow by direct calculation; its minimal
projective resolution is

    0 → P₂ → P₁² → M → 0.

Let J:k²→k² be J(x,y)=(0,x). Define N and N′ with dimension vector
(2,2) by

    a_N=a_N′=1,    b_N=J,    b_N′=1+J.

Both endomorphism rings are k[J]≅k[t]/(t²), so N and N′ are
indecomposable. The map q:M→N whose component at vertex 1 is the
identity and whose component at vertex 2 is (x,y,z)↦(x,y) is an
epimorphism. Its kernel is the last coordinate at vertex 2, so

    0 → S₂ → M → N → 0.

In particular, N is a proper quotient and its composition
multiplicities (2,2) are bounded by those (2,3) of M.
All of M,N,N′ are nonprojective and noninjective: the projective
dimension vectors are (1,2),(0,1), and the injective vectors are
(1,0),(2,1), while each of our modules is indecomposable.

## Properties of M

The preprojective modules over a hereditary algebra are directing:
every cycle of nonzero maps through such a module consists entirely
of isomorphisms [ARS, VIII.1, Proposition 1.5]. Thus M lies on no
cycle of irreducible maps. It also cannot be the middle of a short
chain. Indeed, if X→M→τX were such a chain, an indecomposable summand
E of the middle term of the almost split sequence ending at X would
give a cycle

    X → M → τX → E → X

of nonzero maps, containing nonisomorphisms.

Since τM=S₂ is simple projective, a nonzero map X→τM from an
indecomposable is an isomorphism: it is a split epimorphism. But
Hom(M,S₂)=0, because the images of a_M and b_M span M₂. Hence M
starts no short chain. In particular Hom(M,τM)=0 and its stable
version vanishes too.

Preprojective modules over hereditary algebras are determined among
indecomposables by their composition factors [ARS, VIII.2,
Corollary 2.3(d)]. Equality of g-vectors implies equality of composition
classes, by taking the Euler characteristic of the projective
resolution, so M is also determined by g(M). End(M)=k was noted
above.

Finally, the Auslander–Reiten formula and the displayed projective
presentation give, for an indecomposable X of dimension vector (x₁,x₂),

    dim Hom(M,X) − dim Hom(X,S₂) = 2x₁−x₂.

The second Hom space is zero unless X=S₂. For X=S₂ the first Hom
space is zero; for all other X it is the displayed nonnegative Euler
value. Therefore

    dim Hom(M,X)=max(0,2x₁−x₂).

The formula proves the required dependence on composition factors
for every indecomposable X, without a bounded enumeration.

## Failures for N

N is the regular module of quasi-length two in the homogeneous tube
at parameter zero. Standard Kronecker theory gives τN≅N. Consequently
N starts a short chain and is its middle, using isomorphisms N→N→τN.
Ordinary Hom(N,τN) is nonzero. Stable Hom is nonzero as well:
over a hereditary algebra every map from an indecomposable
nonprojective into a projective is zero. To see this, its image is
projective as a submodule of a projective, so the epimorphism onto
the image would split. Thus here stable Hom(N,τN)=Hom(N,τN).

End(N)≅k[t]/(t²) is not a division ring. Also N and N′ are
nonisomorphic and have the same composition factors. In fact
Hom(N,N′)=0: the identity a-maps force a morphism to use the same
linear map at both vertices, intertwining the nilpotent J with the
invertible 1+J. Squaring the intertwining equation forces that map
to be zero. Both minimal projective resolutions have terms P₁² and
P₂², so g(N)=g(N′)=2[P₁]−2[P₂]. This refutes both uniqueness
properties for N.

Taking X=N and X=N′ shows that the Hom-length function of N does
not depend only on composition factors:

    [N]=[N′],    dim Hom(N,N)=2,    dim Hom(N,N′)=0.

Finally, let L have dimension vector (1,1) with a_L=1 and b_L=0.
The almost split sequence ending at L is

    0 → L → N → L → 0.

This is the first sequence in its homogeneous tube [ARS, VIII.7,
printed p. 305]. Its two maps are irreducible, so N lies on the
cycle N→L→N. This establishes the failure of the ninth property.

Thus none of the nine inheritance assertions holds, even when the
smaller module is a proper quotient and both modules are neither
projective nor injective.

## Checked literature and computation

The original question, definition and surrounding hypotheses were
checked in the imported paper's reusable text and on the rendered
PDF p. 17, printed p. 296. PDF p. 16, printed p. 295, supplies the
preceding property list. The local source is
`references/items/papers/benson-auslander-reiten-modules-determined-by-their-composition-factors/original/modules-determined-by-their-composition-factors.pdf`.

[ARS] is Auslander, Reiten and Smalø, *Representation Theory of Artin
Algebras*, Cambridge Studies in Advanced Mathematics 36 (1995).
The exact ingredients are VIII.1, Proposition 1.5, pp. 261–262;
VIII.2, Corollary 2.3(d), p. 271; VIII.7's modules Q_n, p. 303;
and the homogeneous-tube sequences and Proposition 7.2, p. 305.
The full classification and Hom formulas are Theorem 7.5, pp. 308–309.
The Benson copy has PDF page numbers ten larger. The relevant pages
were visually checked through the repository rendering tool.
Reusable derivatives include `ars-hereditary-preprojective-component.ocr.txt`,
`ars-kronecker-normal-forms.ocr.txt` and `ars-kronecker-formulas.ocr.txt`
under `references/derived/text/`. The proof uses the book's
algebraically closed field scope and its matching arrow convention.

The source paper's DOI-based forward-citation query completed both
providers: 100 Semantic Scholar records and 102 OpenAlex records,
113 after deduplication. Titles and targeted public leads were
screened; no exact prior settlement was identified in that reading.
This is not a complete reading of all citing works. The Kronecker
modules and their structural properties are classical, and no novelty
claim is made for this deduction. The citation output is
`data/auslander-questions/support-inheritance-citations.json`.

The [QPA verification program](../../../experiments/auslander-questions/verify_support_inheritance_counterexample.py)
checks the matrices, quotient, translates, endomorphisms, projective
resolutions and separating Hom values over Q and F₂. It checks the
irreducible two-cycle over F₂; that QPA operation requires a finite
field. Global directingness and uniqueness are established by the
proof and cited theorems, not by a finite census. See the
[computation record](../../../results/auslander-questions/support-inheritance-counterexample.md).

## Canonical implications

AUS-072 records the original inheritance question and its negative
answer for all nine listed properties. Claim 55 records the
simultaneous proper-quotient counterexample over every algebraically
closed field. This answers a different original question from
AUS-071 and completes the fresh free-choice goal requested after that
resolution. No previously resolved question is counted again.
