# The Gorsky–Williams JHP conjecture over Artin algebras

Date: 2026-09-08T08:15:41+09:00
Agent: codex

Status: proved/agent. This closes the remaining Artin scope of union
target eleven, rather than counting the same conjecture a second time.

## Theorem

Let A be an Artin algebra. Suppose every functorially finite torsion
class of finite right A-modules has the Jordan–Hölder property (JHP)
for its inherited exact structure. Then:

1. A is tau-tilting finite, and every torsion class is functorially
   finite and has JHP.
2. Every brick B has simple socle S with [B:S]=1. Every nonzero
   submodule of B is a brick.
3. Two maximal green sequences have the same set of brick labels
   if and only if they are related by finitely many deformations
   across squares.

If A is a finite-dimensional split algebra over any field, every brick
is additionally uniserial. Uniseriality is not asserted for arbitrary
Artin algebras: the five-dimensional real algebra in Section 7 below
satisfies the hypothesis and has a nonuniserial brick.

Part 3 proves Conjecture 3.26 in Mikhail Gorsky and Nicholas J. Williams,
*A structural view of maximal green sequences*,
[arXiv:2301.08681v3](https://arxiv.org/abs/2301.08681v3), source
`references/items/arxiv/2301.08681v3/source/2023-04-25.tex`, lines
1144–1148. The conjecture explicitly says Artin algebra, although the
paper's general notation at line 331 fixes a finite-dimensional algebra
over a field. Sections 1–4 below prove the arbitrary-field case;
Sections 5–6 justify the further Artin-base transport explicitly.

Write T(X)=Filt(Fac X), v(X) for the vector of ordinary simple
composition multiplicities, and add X for summands of finite sums.
A relative simple of a torsion class T is a nonzero object with no
nonzero proper submodule in T. Every object of T has a finite relative
composition series. A brick is a nonzero module whose endomorphism
ring is a division ring. All perpendiculars used for torsion pairs
in this note are Hom perpendiculars, not Ext perpendiculars.

## 1. A numerical finiteness argument over arbitrary fields

In this section A is finite-dimensional over an arbitrary field k.
No splitting or separability assumption is made. For a module X let
N(X) be the convex hull of v(Q) for all quotient modules Q of X,
including the zero quotient. There are only finitely many such vectors
for any fixed X.

We first show that membership in a functorially finite torsion class T
is determined by N(X). Choose its support tau-tilting pair (M,P),
so T=Fac M and P is projective, and choose a minimal projective presentation
P_1→P_0→M→0. Define the additive numerical functional

    theta(X) = dim_k Hom(P_0,X) - dim_k Hom(P_1,X)
               - dim_k Hom(P,X).

Additivity means this is a linear function of v(X), even when simples
have nonscalar division endomorphism rings. The transpose-duality
exact sequence gives

    theta(X) = dim_k Hom(M,X) - dim_k Hom(X,tau M)
               - dim_k Hom(P,X).

The support tau-tilting identities give
T={X:Hom(X,tau M)=0=Hom(P,X)}. Consequently

    X in T  iff  theta(Q)>0 for every nonzero quotient Q of X.       (1)

For the forward direction, Q belongs to Fac M, so receives a nonzero
map from M. For the converse, if X is not in T, take its nonzero
quotient F in the torsion-free class T^perp. Then Hom(M,F)=0. At
least one of Hom(F,tau M) and Hom(P,F) is nonzero, since otherwise F
would also belong to T. Hence theta(F)<0. This proves (1).

Because all quotient vectors have nonnegative coordinates, (1) is
equivalent to strict positivity of theta on N(X) except at the origin.
Thus equal quotient polytopes give the same membership in every
functorially finite torsion class.

A brick B is relative simple in T(B): any nonzero object X of T(B)
receives a nonzero map from B, using the first nonzero term of a
Fac B filtration. If X embeds into B, this gives an invertible
endomorphism of B and forces X=B.

If B,C are left-finite bricks, meaning T(B),T(C) are functorially
finite, and N(B)=N(C), (1) gives B in T(C) and C in T(B), hence
T(B)=T(C). Nonzero maps between B,C now have image in this common
class, so relative simplicity makes them surjective in both
directions. Finite length gives B≅C. This proves the arbitrary-field
brick special case of Cao's quotient-polytope detection theorem by a
numerical argument; no orbit geometry is used.

Every uniform module embeds in an indecomposable injective. Therefore
uniform modules have uniformly bounded ordinary composition length.
Only finitely many quotient polytopes occur at this bound, so there
are only finitely many uniform left-finite bricks over A.

Now impose the global JHP hypothesis. Every relative simple B in a
JHP torsion class is uniform. Otherwise choose disjoint nonzero
submodules U,V of B and use

    0 → B → B/U ⊕ B/V → B/(U+V) → 0.

All terms lie in the torsion class. One relative composition series
of the middle term contains B; a series obtained separately from its
two summands cannot contain B, by ordinary length. This contradicts
JHP. Applying this to B in T(B) shows that all left-finite bricks
are uniform. There are finitely many of them, so the arbitrary-field
Demonet–Iyama–Jasso theorem makes A tau-tilting finite and all its
torsion classes functorially finite. Hence all torsion classes have
JHP, and every brick is relative simple in a functorially finite
JHP torsion class.

## 2. Relative simples and their socles

The following argument works for an arbitrary Artin algebra whenever
the torsion class under discussion is functorially finite and has JHP.
Let J be its ordinary support. Enomoto's criterion says that there
are exactly |J| relative simples. Their vectors span Q^J: all object
vectors are sums of relative-simple vectors; for an ordinary
composition series of X, differences of vectors of consecutive
quotients of X give the coordinate vectors of its ordinary simples.
All these quotients belong to the torsion class. Hence the |J|
relative-simple vectors form a basis of Q^J.

For a relative simple B, let f_B be its coordinate functional in this
basis. Every proper quotient Q of B has f_B(v(Q))=0: all its relative
composition factors have smaller ordinary length than B. Choose an
ordinary composition series of B starting at a simple submodule S.
Then f_B(v(S))=1, while f_B vanishes on every subsequent ordinary
composition factor, by taking differences of consecutive proper
quotients. Thus [B:S]=1. If a second simple submodule S' were disjoint
from S, a series starting at S' would give f_B(v(S'))=1, whereas S'
occurs in B/S, a contradiction. Therefore soc B=S is simple and
occurs exactly once.

There is at most one relative-simple isomorphism class with a given
socle type in this torsion class. Indeed, if B,C have socle S, then
C/S has no S composition factor and hence no relative factor B.
Thus f_B(v(C/S))=0 and f_B(v(C))=f_B(v(S))=1, forcing C≅B.

By Section 1 this applies to every brick over an arbitrary field
under the global premise. If B has socle S once, every nonzero
submodule U is also a brick. A nonzero endomorphism of U cannot kill
S: its nonzero image would contain S but would be a quotient of U/S,
which has no S factor. It is therefore injective on S, hence on U
by essentiality of S, and hence invertible by finite length. This
argument does not identify End(U) with the base field.

## 3. The submodule property needed for insertion

Continue over an arbitrary field with the global JHP hypothesis.
Let C_1,...,C_r be a maximal backwards Hom-orthogonal brick sequence,
so Hom(C_j,C_i)=0 for j>i. Its tail torsion classes
T_i=T(C_i,...,C_r) are functorially finite. The first label C_i is
relative simple in T_i: any nonzero subobject in T_i receives a
nonzero map from a tail label; only C_i can map nontrivially to C_i,
and that map is invertible.

Suppose i<k, L=C_i and N=C_k are Hom-orthogonal in both directions,
and

    0 → L → E → N → 0                                             (2)

is nonsplit. The Gorsky–Williams extension lemma makes E a brick.
By Sections 1–2 it has simple socle S occurring once; L has the same
socle. We claim that every nonzero T_i-submodule W of E contains
the displayed copy of L.

Take a first relative composition factor X⊆W in T_i. Since X is a
nonzero submodule of E, its socle is S. Section 2 gives X≅L, because
L is relative simple in T_i. The composite X→E→N is zero by
Hom(L,N)=0, so X lies in the displayed L. Their lengths are equal,
hence X is that copy of L. This proves the claim.

The claim replaces the comparison of arbitrary submodules used in the
previous uniserial proof. It concerns images of maps from tail labels,
which are in T_i by quotient closure.

## 4. Insertion and square equivalence over arbitrary fields

We show that E in (2) occurs between L and N in the brick sequence.
If it occurs, the injection and projection force that position.
Otherwise let I be the indices j for which Hom(C_j,E)≠0, and O the
indices h for which Hom(E,C_h)≠0. Then i in I and k in O.
Every j in I is <k. For j>k a nonzero map C_j→E has zero composite
to N and gives a forbidden map to L; for j=k, a nonzero composite
to N would split (2), while a zero composite gives Hom(N,L)≠0.
Dually every h in O is >i.

If max I<min O, insert E at a cut between them, contradicting
maximality. Otherwise choose j in I and h in O with h≤j, and maps
l:C_j→E and n:E→C_h. We have i<h≤j<k. The image of l is a nonzero
T_i-submodule of E, so it contains L by Section 3. The map n does
not kill L, since otherwise it would factor through a forbidden
nonzero map N→C_h. Hence nl≠0. For h<j this contradicts backwards
Hom-orthogonality. For h=j, nl is an invertible endomorphism of the
brick C_j, splitting C_j off E and forcing E≅C_j. This is again a
contradiction. The insertion assertion follows.

Take two maximal green sequences with the same brick set. Choose an
adjacent pair X,Y in the first whose order is reversed in the second.
Both Hom directions vanish. If Ext¹(X,Y)≠0, a nonsplit extension
0→Y→E→X→0 must occur in the second sequence by insertion. It then
occurs in the first, where its injection and projection would force
Y before E before X, contradicting X before Y. Therefore
Ext¹(X,Y)=0. The Gorsky–Williams square criterion allows swapping
this adjacent pair. Each swap reduces the inversion count relative
to the second sequence, so finitely many swaps give that sequence.
The converse, preservation of brick sets under squares, is the
source's brick-label theorem. This proves the arbitrary-field case.

## 5. Lifting from the residue algebra of an Artin base

We give the additional argument rather than citing an algebraically
closed-field reduction theorem outside its scope. Let R be the
commutative Artin base, m=rad R, and B=A/mA. The ring R/m is a finite
product of fields, and B is correspondingly a product of algebras
finite-dimensional over those fields.

Every two-term silting complex over B lifts to one over A. Here are
the details needed for existence. Decompose a basic such complex into
its indecomposable minimal two-term complexes, lift their projective
terms, and lift each differential. The lifts can be chosen minimal,
since rad A maps onto rad B. For two lifted complexes P,Q, the
positive-degree homotopy Hom group is the cokernel of

    Hom_A(P^(-1),Q^(-1)) ⊕ Hom_A(P^0,Q^0)
        → Hom_A(P^(-1),Q^0).

Reducing this cokernel modulo m gives the corresponding cokernel for
B. This follows from the projective-corner identities
Hom_A(U,V)/m Hom_A(U,V)=Hom_B(U/mU,V/mV) and right exactness of tensor.
Consequently its vanishing over B implies its vanishing over A by
Nakayama's lemma. Higher positive Hom groups vanish for degree reasons.
Thus the sum of the lifts is presilting.

A nonzero minimal bounded projective complex remains nonzero and
minimal after reduction. A decomposition of a lifted minimal complex
would therefore give a nontrivial decomposition of its indecomposable
reduction. Thus each lifted summand is indecomposable, and distinct
ones stay distinct. There are exactly as many as there are simple
A-modules, since A and B have the same simple modules. The standard
Artin-algebra two-term completion and summand-count criterion now
makes the lifted complex silting. These facts can be obtained by the
usual left add(P)-approximation triangle of A: it gives a two-term
Bongartz completion, whose indecomposable classes form a basis of
K_0(proj A); a presilting object already having the full number of
summands is that completion.

For a functorially finite B-torsion class U, lift a corresponding
two-term silting complex and put T=Fac_A H^0(P). Then T is
functorially finite and

    T ∩ mod B = Fac_B(H^0(P)/mH^0(P)) = U.                         (3)

No uniqueness of the lift is needed. This is the part of the central-
reduction argument used here. Its cokernel mechanism is the same as
Eisele–Janssens–Raedschelders; their cited paper works over an
algebraically closed field, whereas the argument above explicitly
uses the Artin-base Nakayama lemma.

## 6. Passing JHP and maximal green sequences through reduction

Intersection with mod B gives a bijection between all torsion classes
of A and B, inverse U↦Filt_A U. To check the inverse, for X in an
A-torsion class, every m^jX is a finite sum of images of module
endomorphisms given by central coefficients in m^j, hence belongs
to that class. Its m-adic filtration has factors in mod B and in
the class. Conversely Filt_A U is quotient- and extension-closed;
if an object is killed by m, all filtration terms and factors are
B-modules and B-extension closure puts the object in U.

Every relative simple of a torsion class is a brick. Every brick is
annihilated by m: each element of m acts as a nilpotent central
endomorphism, hence as zero in its division endomorphism ring.
Therefore (3) identifies the relative simples of T and U exactly.
Their ordinary supports are also the same. Indeed any nonzero vertex
component of the generator H^0(P) stays nonzero modulo m by Nakayama;
support can equivalently be tested by its projective cover components.
Enomoto's Artin-scope relative-simple-count criterion now transfers
JHP from T to U. The global premise for A thus implies the global
premise for B.

Apply Sections 1–4 separately to the finitely many field-algebra
factors of B. All B-torsion classes are functorially finite, and B
has finitely many bricks. Inflation gives precisely the same finite
brick set for A. The torsion-class bijection and the lifting in
Section 5 show that every A-torsion class is functorially finite too.
In particular A is tau-tilting finite and all its torsion classes
have JHP. Brick socles and composition multiplicities are unchanged
by inflation, proving Parts 1–2 of the theorem.

The lattice bijection preserves covers, their brick labels, and
squares. It therefore transports maximal green sequences and square
equivalence. For a finite product of field-algebra factors, a maximal
green sequence is a shuffle of the factor sequences. Moves belonging
to different factors commute across squares; within each factor
Section 4 determines square equivalence from the brick set. Thus
Part 3 holds for B and consequently for A.

For a split finite-dimensional algebra, End(S)=k for every ordinary
simple S. The submodule-map and incomparable-submodule arguments in
Sections 3–4 of the September 6 proof now apply over this arbitrary
field: restriction embeds Hom(U,V) into k for submodules of a brick
with socle S occurring once, so incomparable submodules are
Hom-orthogonal. Their two sum/intersection sequences contradict JHP.
Thus all bricks are uniserial in this split-field scope.

## 7. Why uniseriality cannot be claimed in full Artin scope

Let k⊂K be a quadratic field extension, and take
A=[[k,K],[0,K]]. Right modules are maps f:V→W with V a k-vector
space, W a K-vector space, and f k-linear. The four indecomposables
are

    S_1=(k→0),  S_2=(0→K),  P=(k↪K),  I=(K→K,id),

where the domain of I is viewed over k. To see completeness, split
ker f and the K-complement of K im f. For U=im f⊆W, choose z in
K\k. The intersection U∩zU is a K-subspace. Split it off; the
remaining k-subspace U_0 has U_0∩zU_0=0, so a k-basis of U_0 is a
K-basis of its K-span. These pieces give copies of I and P,
respectively. This proves the four-module classification directly.

The torsion classes and their relative simples are

| Torsion class | Relative simples |
|---|---|
| 0 | none |
| add S_1 | S_1 |
| add S_2 | S_2 |
| add(S_1,I) | S_1,I |
| add(S_1,I,P) | S_1,P |
| mod A | S_1,S_2 |

For completeness, containing P forces S_1 by quotient closure and
then I by 0→P→I→S_1→0. Containing I forces S_1 by a quotient.
Containing both ordinary simples forces all modules. The displayed
classes are extension-closed: add(S_1,I,P)=Fac P; add(S_1,I) has
no nonsplit extensions among its indecomposables. Indeed
Hom_A((V→W),I)=Hom_K(W,K), so I is injective; and an extension
0→S_1→E→I→0 splits by choosing a k-linear complement to ker f.
Self-extensions of S_1 split at the isolated k-space.
The remaining closures are immediate. Each row has as many relative
simples as support vertices, so every torsion class has JHP.

Nevertheless I is a brick with End(I)=K and socle S_2 once, while
top I=S_1^2. It is not uniserial. For k=R and K=C this is a
five-dimensional real algebra. This example explains why the
arbitrary-field proof needs Section 3 instead of a blanket assertion
that global JHP makes every brick uniserial.

## Sources, audit, and provenance

The theorem extends the [September 6 agent proof](2026-09-06-154916-gorsky-williams-jhp-conjecture-over-algebraically-closed-fields.md); no publication-novelty claim is made. The source's algebraically closed case was already
settled in this repository, and the current attack was explicitly the
remaining field and Artin-base scope. Existing author exclusions and
the parked Asai–Enomoto campaign are unaffected.

- Gorsky–Williams, arXiv:2301.08681v3, `2023-04-25.tex`: general field
  convention at line 331; tails and maximal brick sequences at 481;
  brick extension lemma at 835–855; square criterion at 872–881;
  Conjecture 3.26 at 1144–1148. The public arXiv history remains v3.
- Enomoto, *The Jordan-Hölder property and Grothendieck monoids of exact
  categories*, Adv. Math. 396 (2022), 108167, arXiv:1908.05446v3,
  `arxiv-source.tex`, lines 1391–1400: the relative-simple-count
  criterion explicitly has Artin-algebra scope.
- Adachi–Iyama–Reiten, *Tau-tilting theory*, arXiv:1210.1036v4,
  `TAUTILTING5.tex`, lines 684–692: the exact transpose-duality
  sequence used in Section 1. The support tau-tilting torsion-class
  identities are also the standard correspondences recalled in
  Demonet–Iyama–Jasso's Section 2.
- Demonet–Iyama–Jasso, *Tau-tilting finite algebras, bricks, and
  g-vectors*, arXiv:1503.00285v6, `content.tex`, line 243 (arbitrary
  field), lines 1014–1049 (left-finite bricks and finiteness), and
  876–889 (all torsion classes functorially finite). This theorem is
  used over fields only; the Artin-base step is proved separately.
- Cao, *Newton polytopes in cluster algebras and tau-tilting theory*,
  arXiv:2602.07929v2, `main.tex`, lines 1510–1560: the existing
  quotient-polytope detection argument motivating Section 1. We
  prove the brick case over arbitrary fields rather than extending
  the source's hypotheses by citation alone.
- Eisele–Janssens–Raedschelders, *A reduction theorem for tau-rigid
  modules*, Math. Z. 290 (2018), 1377–1413,
  [arXiv:1603.04293v1](https://arxiv.org/abs/1603.04293v1), `master.tex`,
  line 398 (algebraically closed scope), lines 676–720 (central
  reduction and its homotopy-Hom cokernel proof). The versioned source
  was fetched through the repository helper and cataloged. Section 5
  gives the precise Artin-base lifting needed here, not an unchecked
  full-scope citation of that theorem.

The source catalog and settled index were checked before allocation.
Focused public searches did not identify an exact existing resolution.
The forward-citation query by arXiv identifier produced
`data/global-jordan-holder/jhp-artin/gorsky-williams-citations.json`;
it failed because metadata shortened the title to “A structural view of
green sequences.” The local bibliographic title was corrected against the
arXiv landing page and its metadata regenerated. A retry by the exact full title is preserved in
`data/global-jordan-holder/jhp-artin/gorsky-williams-title-citations.json`.
Its exact-title retry completed Semantic Scholar's two citing records but
OpenAlex again failed exact-title matching. Neither retrieved title
supplies a resolution: they concern affine Tamari lattices and type-A
oriented matroids. These checks do not certify publication novelty.

The authoring-agent audit checks the strict quotient-weight criterion,
the bounded-polytope argument, the socle coordinate functional, uniqueness
of the relative-simple socle type, the image containment in Section 3,
both insertion-obstruction cases, Artin-base lifting without g-vector
uniqueness, preservation of relative simples and support, and the
nonsplit example. The theorem and example are analytic proofs. A
scratch QPA calculation helped test a larger species but is not used
as evidence for any assertion in this note; no algebra computation is
promoted to a durable result.

## Canonical implications

Strengthen Claim 38 to the Artin-algebra theorem, retaining uniseriality
only for split finite-dimensional algebras and retaining the independently
useful local and left-finite statements at their justified scopes.
Mark Gorsky–Williams Conjecture 3.26 resolved in full stated scope in
the settled index and brick status map. The union remains at 34
allocations and 27 distinct resolved targets: this closes the remainder
of target eleven and is not a second count of that conjecture.
