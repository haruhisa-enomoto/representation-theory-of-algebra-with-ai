# Large indecomposables over algebraically closed fields

Date: 2026-09-06T09:57:43+09:00
Agent: codex
Status: proved/agent, with the literature inputs specified below

## Statement and conventions

Let k be an algebraically closed field and A a representation-infinite
finite-dimensional k-algebra. There is an integer n_A >= 1 such that, for
every infinite cardinal κ, there is a left A-module M with

    dim_k M = κ,
    End_A(M)/J(End_A(M)) ≅ k,
    J(End_A(M))^n_A = 0.

In particular M is indecomposable. This proves the algebraically closed
field scope of FDA23-002, Atlas Conjecture 1.5, with no restriction on A
beyond finite dimension and infinite representation type. Applying the
result to A^op gives the right-module assertion as well.

Modules in Mod A may have arbitrary dimension; mod A denotes the finite-
dimensional ones. A brick here means a nonzero module whose endomorphism
ring is k. All direct sums and vector-space dimensions are algebraic.
Cardinals and choices of bases use the usual axiom of choice.

The proof uses large Kronecker bricks and the structural case distinction
in Bongartz's proof of his distributive-algebra embedding theorem. It
does not infer preservation of infinite indecomposables from preservation
of finite indecomposables.

## 1. The literature inputs

**Large Kronecker bricks.** Göbel--Simson, Corollary 1.3, p. 296, applied
to the k-algebra k itself, gives, for every infinite cardinal κ, a
representation

    U = (V, W; a,b : V -> W)

of the two-arrow Kronecker quiver with dim V = dim W = κ, End(U) = k,
both a and b injective, and W = a(V) + b(V). This statement holds over
every field. Neither a nor b is an isomorphism: if a were invertible,
identify V with W using a. The operator a^{-1}b is an endomorphism of
U, hence scalar. Every linear endomorphism of V would then be an
endomorphism of U, contradicting End(U) = k and dim V infinite. The
argument for b is the same.

**Structural reduction.** Over an algebraically closed field, pass from
A to a basic algebra and then to a minimal representation-infinite
quotient B. The proof in Bongartz, arXiv:1611.02017v5, gives the following
alternatives.

1. If B is not distributive, a further quotient has two independent
   elements s,t in e_x soc(B)e_y ∩ J(B), annihilated on both sides by
   J(B). Here and below we rename that further quotient B.
2. In the distributive case B is the linearization of a ray category P
   with a universal Galois cover R -> P whose group G is free and whose
   object fibers are G-orbits. If R contains a finite convex tame
   concealed subcategory C, there is a fully faithful exact functor
   mod kK_2 -> mod kC.
3. If no such C exists, B is a special biserial zero-relation algebra
   and has a periodic line, hence a cyclically reduced band walk in
   its bound quiver. No oriented subwalk of a power of this walk is
   a zero relation.

The non-distributive quotient construction is at source lines 291--300.
The distributive case distinction and covering hypotheses are at
855--860; the full exact tame concealed embedding is at 862--866
(using the preceding orthogonal-brick lemma); the periodic-line and
special-biserial alternative is at 883--896. These are structural and
finite-module inputs. The infinite-module transport is proved below.

For the case distinction one can use all finite convex tame concealed
subcategories, without Bongartz's numerical bound on their types. If
none exists, the first alternative in his initial covering dichotomy
applies, and his periodic-line argument supplies case 3.

If the finite tame concealed construction is given after duality,
compose with the finite-dimensional dualities on its source and target
first. This gives a covariant full exact embedding in the desired module
side. Infinite-dimensional vector-space duality is never used as an
equivalence.

## 2. A push-down lemma for bricks with finite support

Let π:R -> R/G be a Galois covering of locally bounded k-categories,
with G acting freely on objects. Let X be a brick with finite nonempty
support S, allowing arbitrary-dimensional spaces at these objects.
Assume

    gX ≅ X implies g = 1.

Put E = {g in G : Hom_R(X,gX) != 0}. This set is finite: a nonzero map
requires S ∩ gS nonempty, and the free action gives at most |S|^2
elements with that property. It contains 1.

Then End(π_*X) is local, its residue algebra is k, and its radical has
nilpotence exponent at most |E|.

**Proof.** The covering adjunction gives the usual decomposition

    End(π_*X) = ⊕_{g in G} Hom_R(X,gX).

This remains valid for the present infinite-dimensional X. Indeed,
π^*π_*X = ⊕_g gX, and on the finite support of X only finitely many
of these summands are nonzero. Thus no finite-generation assumption is
needed to replace Hom into this sum by the sum of the Hom spaces.
Composition, including the appropriate translates, makes this a
G-graded ring. Its identity-degree part is End_R(X) = k.

Let I be the sum of its nonidentity-degree parts. A product of
homogeneous nonidentity-degree maps that starts and ends at the same
translate of X is zero. Otherwise its composite is an invertible
endomorphism of that brick. The first map is then a split monomorphism
into another translate of X. That translate is indecomposable, so the
split monomorphism is an isomorphism. This contradicts the assumption
on the isomorphism stabilizer.

In particular a product of two nonidentity-degree elements cannot
have a nonzero identity-degree component. Hence I is a two-sided
ideal, and End(π_*X)/I = k.

Consider a product of m homogeneous elements of I. If it is nonzero,
all its initial partial products are nonzero. The m+1 partial group
degrees, including the initial identity, belong to E. No two are
equal: a repetition would give a nonzero closed subchain of the kind
just excluded. Therefore m < |E|. Expanding products of sums now gives
I^|E| = 0. A nilpotent ideal with field quotient is the Jacobson
radical, proving the assertion. ∎

There are two useful ways to verify the stabilizer assumption. If G
is torsion-free, invariance of the finite nonempty support under g
forces a positive power of g to fix an object, hence g = 1. If G is
finite, one may instead distinguish one vertex intrinsically by the
arrow maps of X. A deck transformation preserving X must then fix
that vertex and is the identity. Section 4 uses the second method.

## 3. The non-distributive construction on arbitrary modules

Keep B,s,t,x,y from case 1, and choose U=(V,W;a,b) from section 1.
Let S_x be the simple left module at x, with chosen basis vector v_x.
Set P = Be_y ⊗_k W and define the B-linear map

    f : S_x ⊗_k V -> P,
    f(v_x ⊗ v) = s ⊗ a(v) + t ⊗ b(v).

It is injective, since s,t are independent and (a,b) is jointly
injective. Its image lies in JP. Set M = coker f. The projection
P -> M is a projective cover, also for infinite W: P is projective,
and JP is superfluous because J is nilpotent.

Every endomorphism ρ of M lifts to σ:P -> P. Modulo J, the lift
induces a uniquely determined linear map h:W -> W. Since e_yBe_y
has residue field k, write

    σ = 1 ⊗ h + σ',   σ'(P) ⊆ JP.

Moreover σ' annihilates the subspace spanned by s ⊗ W and t ⊗ W.
To check this for arbitrary W, choose a finite basis of e_yBe_y:
σ' is a finite sum of right multiplications by radical elements
tensored with linear maps W -> W. Both s and t annihilate those
radical elements on the right. Since σ preserves im f, its action
there induces a map h_+:V -> V satisfying

    h a = a h_+,    h b = b h_+.

The map h_+ is uniquely determined by h, because (a,b) is jointly
injective. Consequently ρ determines an element of End(U), independently
of the lift, and this gives an algebra homomorphism

    End_B(M) -> End(U).

It is onto: a morphism of U gives the lift 1 ⊗ h. Its kernel consists
exactly of endomorphisms of M with image in JM. The r-fold product
of such endomorphisms has image in J^r M, because they are B-linear.
Thus the kernel is nilpotent with exponent at most the Loewy length
of B. The quotient is k. Finally top(M) = S_y ⊗ W, so
dim M = κ: the top gives the lower bound and dim P = κ gives the
upper bound.

All these formulas also cover x=y. Inflating through B's quotient map
does not alter its module's endomorphism ring or vector-space dimension.

## 4. A band and a finite regular cover

Here let B=kQ/I be a finite-dimensional monomial algebra having a band
walk w; this argument needs no algebraic-closure assumption. Associate
to w a finite cycle quiver D whose edge directions and labels follow
w. Its map D -> Q is locally injective on incoming arrows and on
outgoing arrows, because the cyclic word has no cancellation. D has
a source and a sink, since otherwise a power of w would be an
oriented path of arbitrarily large length avoiding I. Thus kD is a
finite-dimensional hereditary algebra of affine A type. Parallel-edge
cycles of length two are allowed.

**Completing the winding to a finite cover.** Embed D as a full
subquiver of a finite covering quiver Q' -> Q as follows. Choose an
integer N at least twice the largest number of D-vertices over any
one Q-vertex (and at least one), and add dummy vertices to make each
fiber have N elements. For each arrow c:i -> j of Q, the prescribed
D-arrows labelled c form a partial matching between these two fibers.
Complete it to a bijection. This can be done without adding an arrow
between two D-vertices: match unused D-sources to dummy targets,
unused D-targets to dummy sources, and then match the remaining dummy
vertices. The inequalities N >= |D_i|+|D_j| guarantee enough dummies.
The construction also works when i=j. Local injectivity is exactly
what makes the initial partial matching well-defined.

Retain the connected component containing D. Every connected finite
quiver cover is dominated by a connected finite regular cover
Q'' -> Q: the subgroup corresponding to Q' has finite index in the
fundamental group of the underlying graph, and its normal core still
has finite index. Equivalently, take the kernel of the finite
monodromy permutation action on the fiber. Denote the finite deck
group of Q'' -> Q by G.

Lift the monomial relations I to Q''. The resulting algebra B'' is
finite-dimensional, since all sufficiently long paths already belong
to I and every lift of such a path is a relation. This is a Galois
cover B'' -> B with deck group G. A connected component C of the
preimage of D is a finite covering cycle of D and is a full subquiver
of Q''. None of the lifted zero relations lies in C, by the band
condition. Extension by zero therefore gives a fully faithful exact
functor Mod kC -> Mod B''. Relations that leave C act by zero;
relations entirely in C do not occur.

**Marking a source.** Fix a source u of C. Put V at u and W at every
other vertex of C. On its two outgoing arrows put a and b, and on
all other arrows put identities of W. This defines a kC-module X
from U=(V,W;a,b). Deleting u leaves a connected path, so commuting
with its identity arrows forces every morphism to have one common
map on W. The two remaining equations are precisely the Kronecker
morphism equations. Hence End_C(X)=End(U)=k, and extension by zero
preserves this equality. The support is C and dim X=κ.

Within the full support subquiver C, u is the unique vertex with two
outgoing arrows represented by nonisomorphisms. The two maps a,b
are nonisomorphisms by section 1; every other arrow internal to C is
an isomorphism. If gX≅X, the deck transformation g preserves the
support and this unique vertex, and so g=1. The lemma in section 2
now proves that π_*X is indecomposable with radical quotient k and
nilpotent endomorphism radical of exponent at most |G|. Push-down
preserves total vector-space dimension, so dim π_*X=κ.

The covers, the chosen cycle and |G| depend on the band and B, not
on κ. This proves the required uniformity in the monomial-band case.

## 5. The tame concealed covering case

Let C be the finite convex tame concealed subcategory from case 2.
Write Λ=kK_2 and Γ=kC. The finite fully faithful exact embedding
L:mod Λ -> mod Γ extends to a fully faithful exact functor
L:Mod Λ -> Mod Γ commuting with direct limits. For completeness,
Eilenberg--Watts identifies its finite restriction with tensoring by
the finite-dimensional bimodule L(Λ), projective on the Λ side.
The same tensor functor is exact on all modules.

Here is the necessary full-faithfulness check. Write arbitrary
modules X=colim_i X_i and Y=colim_j Y_j as directed unions of
finite-dimensional submodules. Both X_i and L(X_i) are finitely
presented over their finite-dimensional algebras. Therefore

    Hom_Γ(LX,LY)
      = lim_i colim_j Hom_Γ(LX_i,LY_j)
      = lim_i colim_j Hom_Λ(X_i,Y_j)
      = Hom_Λ(X,Y).

The isomorphism is the one induced by L. If U is the large Kronecker
brick from section 1, then L(U) is a brick. Its dimension is κ:
apply L to the canonical short exact sequence consisting of the
κ copies of the target simple inside U and the κ copies of the
source simple in its quotient. The two simple images are finite-
dimensional and nonzero.

Extend L(U) by zero to R. Convexity makes this a fully faithful
exact extension, and its support is contained in the fixed finite
set of vertices of C. Since the covering group G is free, it is
torsion-free; every nonidentity translate has a different support
whenever it could be isomorphic. The lemma in section 2 applies.
It gives a B-module of dimension κ with residue endomorphism
algebra k and nilpotent radical of exponent at most |C_0|^2,
uniformly in κ.

## 6. Assembly and audit

Choose the basic algebra and minimal representation-infinite quotient
once, independently of κ. If the quotient is non-distributive, use
section 3. Otherwise use section 5 when its universal cover contains
a finite convex tame concealed subcategory, and section 4 for the
periodic-line alternative. These alternatives exhaust the structural
reduction in section 1. Inflate the resulting module through the
quotient and transport it through the Morita equivalence back to A.
Both operations preserve its endomorphism algebra.

Morita equivalence between finite-dimensional algebras preserves an
infinite vector-space dimension κ. The functor and its inverse are
given by finite-dimensional bimodules, so each dimension is bounded
by a finite multiple of the other. Thus the constructed A-module
has dimension exactly κ. Choosing the corresponding fixed radical
exponent in the applicable case proves the statement.

The authoring-agent audit checked the following load-bearing points:

- The large input is a brick of infinite dimension, not a generic
  module of bounded cardinality and not merely a large finite module.
- The covering Hom decomposition uses finite support, not finite
  dimension. The nilpotence proof uses closed chains of translates,
  not the finite-length Harada--Sai lemma.
- A finite deck group is used only with a trivial isomorphism
  stabilizer. No assertion of arbitrary preservation by a finite
  cover, and no division by the group order, enters the proof.
- Completion of the band winding adds no arrows between its vertices.
  Passing to the normal core preserves the full-cycle property, and
  monomial relations give a valid extension by zero.
- The marked source remains distinguishable even though all nonzero
  vertex dimensions are the same infinite cardinal.
- The non-distributive kernel is killed by a fixed radical power of
  the algebra, including for infinite projective covers.
- Finite-dimensional duality is applied before extending the full
  functor to arbitrary modules; no duality claim is made for large
  vector spaces.

This is a proof audit, not a finite computation. No QPA run or data/
output is part of the evidence. Owner checking and independent proof
review have not taken place.

## 7. Sources and literature boundary

- Rüdiger Göbel and Daniel Simson, “Rigid families and endomorphism
  algebras of Kronecker modules,” Israel J. Math. 110 (1999), 293--315,
  DOI [10.1007/BF02808185](https://doi.org/10.1007/BF02808185).
  Theorem 1.2, pp. 295--296, and Corollary 1.3, p. 296, are the
  large-brick input. The p. 296 source image was checked against the
  extracted formula, including the quantifier over infinite cardinals.
  Local derivative: references/derived/text/goebel-simson-rigid-kronecker-1999.txt.
- Klaus Bongartz, “Representation embeddings and the second
  Brauer--Thrall conjecture,”
  [arXiv:1611.02017v5](https://arxiv.org/abs/1611.02017v5), 27 May 2023.
  Local source: references/items/arxiv/1611.02017v5/source/arxiv-source.tex.
  The source locators used in section 1 are supplemented by lines
  193--272 for the finite socle construction and 797--836 for the
  orthogonal-brick lemma. Its v5 remains current at the same-day check.
- Daniel Simson, “On large indecomposable modules, endo-wild
  representation type and right pure semisimple rings,” Algebra
  Discrete Math. 2003, no. 2, 93--118.
  [Journal record](https://admjournal.luguniv.edu.ua/index.php/adm/article/view/960).
  Theorem 2.8, pp. 101--104, gives earlier proper-class results.
  Local derivative: references/derived/text/simson-large-indecomposables-2003.txt.
- Daniel Simson, “On Corner type Endo-Wild algebras,” J. Pure Appl.
  Algebra 202 (2005), 118--132,
  DOI [10.1016/j.jpaa.2005.01.012](https://doi.org/10.1016/j.jpaa.2005.01.012).
  Conjecture 1∞ is on p. 121; Theorem 3.1 on p. 125 includes special
  biserial algebras. Those pages and its special-biserial construction
  on pp. 128--130 were read. Section 4 above supplies its own proof
  of the monomial-band case; the present theorem does not depend on
  Simson's corner-quotient criterion or his group-algebra argument.
  Local derivative: references/derived/text/simson-corner-endo-wild-2005-complete.txt.
- Miodrag Cristian Iovanov, “On the infinite tame-wild dichotomy
  conjecture and related problemns,”
  [arXiv:1803.00173v2](https://arxiv.org/abs/1803.00173v2), 11 May 2018.
  The TeX title is “The tame-wild dichotomy conjecture for infinite
  dimensional algebras.” Local source:
  references/items/arxiv/1803.00173v2/source/arxiv-source.tex,
  lines 775--795. This version leaves the large-module conjecture
  and general extension of representation embeddings open. Its
  earlier proposed wild-case resolution survives only in commented
  TeX and is not a theorem of v2. In particular, it cannot be used
  as a literature closure.

The local catalog was checked before discovery. The forward-citation
query for the 2003 paper was incomplete: Semantic Scholar returned
HTTP 429 and OpenAlex did not resolve its exact title. The 2005
paper's DOI query completed at both providers, retrieving 34 and
29 records respectively, merged into 38 records. The directly
relevant Iovanov follow-up was checked in its current version.
Bongartz's same-day completed eight-record citation audit from the
preceding campaign attack is reused. Exact-statement searches and
these citation checks located no full algebraically closed resolution.
This is a bounded novelty search, not certification of publication
novelty. The proof's provenance is proved/agent, using the two
identified literature inputs.

## Canonical implications

- FDA23-002 is proved/agent over every algebraically closed field.
  Its unrestricted arbitrary-field formulation remains open in the
  repository; the Atlas's exact-closure count does not change.
- The stronger uniform nilpotent-radical assertion is recorded as
  large-indecomposable-modules:1.
- This completes the seventh selected target of the authorized union
  campaign at its algebraically closed field scope.
