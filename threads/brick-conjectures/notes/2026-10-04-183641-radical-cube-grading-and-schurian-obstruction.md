# Radical-cube-zero grading and the Schurian obstruction

Date: 2026-10-04T18:36:41+09:00
Agent: /root/brick_nogap_sources (construction and source verification); Codex /root (integration)
Status: proved/agent for the reductions and examples, with proved/literature inputs identified below; not independently audited or owner-checked

## Exact literature inputs

Robert Gordon and Edward L. Green, Representation Theory of Graded Artin
Algebras, J. Algebra 76 (1982), 138-152, Theorem 4.3, printed p150:
every module over a representation-finite graded Artin algebra is gradable.
The paper's mod category is finitely generated modules (intro, printed p138).
Local primary derivative:
references/derived/text/gordon-green-representation-theory-graded-artin-algebras.txt
lines887-891; page13/15. DOI 10.1016/0021-8693(82)90241-1.

Alex Dugas, Gradable modules over artinian rings, arXiv:1808.01375v1,
references/items/arxiv/1808.01375v1/source/arxiv-source.tex:
* lines154-168 define right modules, gradability and graded length; theorem
  label thm:FiniteG includes finite representation type => all finitely
  generated right modules gradable. No algebraically closed field hypothesis.
* lines242-245, coro:isomorphicGradable: gradings of a strongly
  indecomposable module are unique up to shift.
* lines250-251, thm:CF (Camillo-Fuller): for a finite graded module satisfying
  chain conditions, graded indecomposability equals ordinary
  indecomposability. Its ordinary endomorphism ring is graded, with every
  nonzero-degree component in the radical.
* line259 explicitly identifies the component S_j with
  Hom_Gr(M,M[j]); lines273-281 specialize these facts to right artinian rings.
These establish the statements below over arbitrary fields once the algebra
is split basic and representation-finite. The Schurian conclusion additionally
uses the distributivity conditions specified in Section2.

M.C.R. Butler and C.M. Ringel, Auslander-Reiten sequences with few middle
terms and applications to string algebras, Comm. Algebra15 (1987),145-179:
Section3, pp156-157 gives the string-algebra conditions; p161 gives the
complete classification by string modules and band modules. The band data
are arbitrary indecomposable automorphisms of k-vector spaces (equivalently
indecomposable k[T,T^-1]-modules), not only scalar eigenvalue parameters;
the formulation therefore covers arbitrary k. Local primary derivative:
references/derived/text/butler-ringel-string-algebras.txt, lines532-601
and816-830. The original uses opposite-quiver/left-module notation; all words
below are expressly in traversal order for right representations.
An explicit contemporary arbitrary-field formulation is also in Raphael
Bennett-Tennenhaus and William Crawley-Boevey, Sigma-pure-injective modules
for string algebras and linear relations, arXiv:1705.10145v1, local source
lines62-80 (K is any field and the finite-dimensional string/band
classification is recalled), and lines102-108 (their stronger classification
theorem). This is a field-scope corroboration, not a different finiteness
argument for the example.

Bongartz, Degenerations and extensions of finite dimensional modules,
Lemma6.8, printed p281, local derivative
references/derived/text/bongartz-degenerations-extensions.txt lines1831-1843:
every indecomposable projective embeds into a faithful module over a
Schurian algebra. The proof uses that k is infinite. This supplies
embeddings, not representation-directedness. Section4 gives an explicit
finite-type counterexample even when the faithful module is a brick.

## Path-length grading and the Schurian Z-cover

Assume first that A is split basic, finite-dimensional, J^3=0. Choose an
admissible presentation A=kQ/I. Since (rad kQ)^3 is contained in I and
I is contained in (rad kQ)^2, every relation is the sum of a quadratic
relation and an element of (rad kQ)^3, both separately in I. Thus I is
homogeneous, and A=A_0+ A_1+ A_2 has the path-length grading.
This is an elementary argument and does not assume finite type or a
faithful module.

Now assume A has a faithful brick M and is representation-finite over an
algebraically closed field. Use the established distributivity
inputs and radical-cube Cartan argument in
[the Cartan-bound note](2026-10-04-181405-weighted-brick-cut-tests-and-faithfulness-obstructions.md):
(a) Z(A)=k and e_i J^2 e_i=0;
(b) every local corner is a truncated polynomial algebra, here of dimension
    at most2, with its possible radical generator represented by a loop;
(c) e_i A e_j for i!=j is cyclic over one endpoint corner.

These imply the sharper homogeneous-piece statement

    dim_k e_i A_r e_j <= 1 for every i,j,r.

For i=j, the only possible pieces are degree0=k and degree1=kx_i, since
the degree2 piece is zero. For i!=j, a one-dimensional corner presents no
issue. If its dimension is2, it is a cyclic module over k[x]/(x^2) at
one endpoint. Multiplication by x has one-dimensional image. A nonzero
image must come from a degree1 element: elements of this off-diagonal
corner have positive degree, and degree2 multiplied by x is zero.
Consequently the degree1 and degree2 parts are both one-dimensional.
In particular there are no parallel arrows, even when the full corner
has dimension2.

Form the degree cover C with objects (i,m), m in Z, and

    C((i,m),(j,n)) = e_i A_{n-m} e_j.

Composition is induced by A. Its quiver has arrows (i,m)->(j,m+1).
It is Schurian, locally bounded, has radical cube zero, and has no oriented
quiver cycle. Every quadratic relation space has a basis consisting of
zero paths and scalar differences of nonzero parallel quadratic paths;
all paths of length3 vanish. This follows just from the dimension bound
on each degree2 corner. No simultaneous normalization of all scalars to1
is asserted.

Graded finite-dimensional A-modules are finite-support C-modules. Write
q for forgetting the grading and [r] for grading shift. Gordon-Green
ensures every A-module lifts, and Camillo-Fuller ensures indecomposables
lift to indecomposables and remain indecomposable after q. Unique grading
up to shift shows that only finitely many indecomposable C-modules can be
nonzero at any fixed object: for each of the finitely many indecomposable
A-modules only finitely many shifts of a lift meet that object.
Thus C is locally representation-finite. Each finite interval of grades
is convex and its finite full subcategory is representation-finite.

For a finite-support lift X,

    End_A(qX) = direct sum over r in Z of Hom_C(X,X[r])

as graded vector spaces. Hence qX is a brick exactly when

    End_C(X)=k and Hom_C(X,X[r])=0 for every r!=0.                 (*)

The sums are finite on Hom because X has finite support. This is the
precise extra condition required of an upstairs dimension-(d-1) module.
Ordinary accessibility of X, or even brick accessibility upstairs, does
not by itself preserve (*). Faithfulness of qX says that the whole
shift orbit of X jointly detects every morphism in C; it need not make
X faithful on every full support subcategory. Passing to the finite
support quotient by ann_C(X) gives a faithful brick over a finite
Schurian, acyclic-quiver, representation-finite algebra. Section4 shows
that this quotient still need not be representation-directed.

Scope: the grading and gradability statements hold for arbitrary fields.
The homogeneous-piece conclusion holds whenever (a)-(c) hold; these are
available here in the algebraically closed finite-type faithful-brick
setting. No unsupported extension of distributivity to all finite-field
forms is being made.

## Two elementary restrictions on a three-layer argument

A radical-cube module is not necessarily graded in three consecutive
degrees. Take the hereditary path algebra on the Dynkin A6 quiver

    1 -> 2 -> 3 <- 4 -> 5 -> 6.

There is no directed path of length3, so J^3=0. The thin module with all
vertex spaces k and all arrow maps1 is a faithful brick. Every compatible
grading has degrees, up to common translation,

    (0,1,2,1,2,3).

Indeed each nonzero arrow raises degree by1, and the underlying graph is
connected. Its associated graded for the radical filtration is different:
the arrow4->3 is killed because vertex4 lies in top M while vertex3 is
already in rad^2 M. The resulting representation is disconnected and
decomposes. Repeating the orientation pattern ++- along a Dynkin A path
gives arbitrarily large grading width while retaining J^3=0. Thus neither
a uniform three-grade support nor replacement by gr_rad M is valid.

A faithful nonsimple brick also rules out a node having both incoming
and outgoing arrows. Here node means every length-two path through that
vertex is zero. If i is such a node, a nonzero incoming action gives a
nonzero subspace of soc(M)e_i. A nonzero outgoing action vanishes on the
sum of incoming images, so (top M)e_i is nonzero. Faithfulness guarantees
both actions are nonzero. But then a nonzero composite M->S_i->M is a
nonscalar nonzero endomorphism, impossible for a nonsimple brick. This
last argument works over any field with End(M)=k. It is only a necessary
pruning rule, not a no-gap theorem.

## Faithful graded Schurian bricks do not force directedness

All assertions in this section hold over EVERY field k.
Use vertices1,2,3,4,5 and arrows

    a:1->2, b:2->4, c:1->3, d:3->4, e:2->5,

with the single traversal relation ab=0. Let A=kQ/(ab).
There are no paths of length3. A basis consists of the five idempotents,
the five arrows, and the two nonzero length-two paths ae and cd.
Thus dim A=12 and J^3=0. Every nonzero corner has dimension1, so A is
Schurian. The height function

    h(1)=0, h(2)=h(3)=1, h(4)=h(5)=2

makes the degree cover a disjoint union of copies of A: m-h(i) is constant
on each connected component. In particular the degree cover cannot cure
any failure of representation-directedness in A itself.

Finiteness from the complete string classification.
The presentation satisfies the Butler-Ringel string-algebra conditions.
For example a has just the one nonzero continuation e; its continuation
b is forbidden. All other continuation conditions are immediate.
The underlying graph is a four-cycle with the leaf5 attached at2.
A string is a reduced walk avoiding ab and its inverse. At vertex2,
the only forbidden turn between distinct graph edges is the turn joining
edge a to edge b. Every string is, up to inversion, a contiguous subword
of

    W = e^-1 b d^-1 c^-1 a e,

whose vertex walk is 5,2,4,3,1,2,5. To see this, a walk reaching leaf5
stops; away from vertex2 a nonbacktracking continuation is forced; at2
the a-b turn is forbidden, so a walk cannot go around the four-cycle
twice. Maximal allowed continuations in both directions therefore give
W or its inverse. There is consequently no band and only finitely many
strings. The classification proves representation-finiteness over any k.
If a count is wanted: W has28 contiguous vertex intervals. The repeated
single-vertex strings2 and5 and the repeated one-edge string e contribute
exactly three duplicate isomorphism classes; no longer subwords repeat
up to inversion. Therefore A has25 indecomposable modules over every k.
The count is ancillary; finiteness does not depend on it.

Faithful brick M.
Use right-module row matrices and dimension vector (1,2,1,1,1):

    a=[1 0], b=[0;1], c=[1], d=[1], e=[1;0].

These satisfy ab=0, and both ae and cd act nontrivially. Every nonzero
corner of A is one-dimensional and its basis element acts nontrivially;
since the annihilator is an ideal decomposed by the vertex idempotents,
ann_A(M)=0.

Let an endomorphism have scalars lambda_i at vertices i!=2 and matrix F
at vertex2. The c,d equations give lambda_1=lambda_3=lambda_4=lambda.
The a,b equations give F=[[lambda,0],[p,lambda]]. The e equation then
gives p=0 and lambda_5=lambda. Thus End_A(M)=k.
Top M is S1+S2, and soc M is S4+S5. This also passes the node pruning
rule: vertex2 is not a node, because ae is nonzero.

Non-directedness.
Let N have dimension vector (1,2,1,1,0), with the same a,b,c,d matrices
and zero action along e. Its endomorphisms are precisely

    F2=[[lambda,0],[p,lambda]],

and scalar lambda at the other nonzero vertices. Therefore
End_A(N)=k[t]/(t^2): N is indecomposable but has a nonzero nilpotent
endomorphism. It is not a directing indecomposable, so A is not
representation-directed. This is an explicit counterexample to

    finite type + Schurian + faithful brick => representation-directed,

even with acyclic quiver, J^3=0, a path-length grading, and a faithful
brick homogeneous on its entire support quotient. The annihilator of M
is zero, so passing to that quotient changes nothing.

This is NOT a counterexample to brick no-gap. M gives dimension6. The
subword e^-1 b d^-1 c^-1 is a thin connected string of dimension5, and
its shorter contiguous subwords give bricks of every dimension1 through4.
The only dimension7 string is W, which has a nonzero nilpotent map from
its first (2->5) branch to its final (2->5) branch, so is not a brick.
The brick spectrum is exactly {1,2,3,4,5,6}.

One direct QPA discovery check over F5, qpa-rust0.1.0, agrees:
dimA12, End(M)1, ann(M)0; AR knitting exhausted at25 indecomposables;
every End/rad End has dimension1; brick dimensions1..6. For M it also
returned Ext1(M,M)=0 and both tau defects zero. Those homological values
are not used in the all-field proof or the bridge refutation, and no
new durable AR computation package is required for this analytic argument.

## Remaining boundary for the campaign

The J^3 hypothesis gives a concrete Schurian graded matrix problem with
quadratic zero/commutativity relations and the finite shift-Hom test (*).
It does not reduce all faithful brick support algebras to Dynkin
hereditary or representation-directed algebras. The five-vertex example
above gives a precise obstruction to that attempted simplification.

The missing conclusion for this reduction is global existence of some brick
of dimension d-1. Neither the grading argument nor its Schurian support
quotient establishes this conclusion.

The bounded literature search did not locate a general classification
theorem solving this remaining problem for all representation-finite
J^3 algebras. The readily retrieved Dynkin/separated-quiver classifications
concern self-injective or weakly symmetric J^3 algebras; they do not apply
to the general faithful-brick support quotient. Papers about the cube of
the infinite radical of mod A concern a different radical and are also
not a classification of J^3=0 algebras.

## Canonical implications

The radical-cube-zero branch has a Schurian graded-cover reduction, with the
shifted-Hom condition retained. Its support quotient need not be
representation-directed even when its defining module is a faithful brick.
The no-gap conjecture is unresolved in this entire algebra class.
