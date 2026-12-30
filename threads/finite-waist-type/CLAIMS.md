# Durable claims: finite waist type

### 1. A finite criterion for finiteness of modules with proper waists

Status: proved/agent

Statement: An Artin algebra has finite waist type iff each infinite block passes the following finite test. In each simple-pair Ext¹ space at least one division-ring dimension is at most one. The radical-layer extension recursion for the simple-top and simple-socle modules must pass the linear orbit test at each step. For N a radical from the first list and U a quotient by the socle from the second, when the restriction to soc U and projection to top N admit everywhere nonzero simple contractions, require End N ⊕ End U → Ext¹(U,N), (a,b)↦ah−hb, onto for one such class h. Then each admissible pair gives one class with marked waist per infinite block. Failure gives a family of residue-field cardinality.

For a finite-dimensional algebra A over an algebraically
closed field k, finiteness of the isomorphism classes of modules with
proper waists is decidable by finite polynomial operations on a
structure-constant presentation. A proper waist is a nonzero proper
submodule comparable with every submodule. More precisely, put
B=2 dim_k A-2 for A nonzero. Let Y_(n,r,s) parametrize n-dimensional
left A-modules with a framed r-dimensional proper waist and an
s-dimensional endomorphism space. These constructible sets are explicitly
computable, and the finiteness property is equivalent to
dim Y_(n,r,s)<=n^2+r^2-s for all 2<=n<=B, 1<=r<n, and 1<=s<=n^2.
Exact execution assumes field arithmetic and equality for the coefficients.

Evidence:
- [Artin criterion, two recursions and proof](notes/2026-12-23-115452-finite-waist-type-over-artin-algebras.md)
- [Criterion, elimination procedure, and proof](notes/2026-09-06-064825-proper-waist-finiteness-criterion.md)
- [Symbolic examples and QPA verification](../../results/finite-waist-type/proper-waist-finiteness.md)

Dependencies: [Linear orbit test, ARS Claim 13](../auslander-reiten-smalo-book-problems/CLAIMS.md#13-a-linear-test-for-transitivity-on-lifts) for the Artin criterion

### 2. A structural classification and count in radical square zero

Status: proved/agent

Statement: Let k be an infinite field, Q a finite quiver, J its arrow
ideal, and A=kQ/J^2. There are finitely many isomorphism classes of
finite-dimensional modules with proper waists if and only if the
separated quiver of Q has neither parallel arrows nor an undirected
four-cycle. The separated quiver replaces each vertex i by i+,i- and
each arrow i->j by i+->j-. In the finite case the waist modules are
exactly the inward and outward stars with one-dimensional nonzero top
and radical vertex spaces and all chosen arrow maps normalized to 1.
Their number is sum_i(2^outdegree(i)-1)+sum_i(2^indegree(i)-1)-|Q_1|.
By Morita equivalence this classifies all radical-square-zero
finite-dimensional algebras over algebraically closed fields.

Evidence:
- [Classification, count, wild examples, and higher-path limitation](notes/2026-09-06-070527-radical-square-zero-waist-classification.md)

Dependencies: none

### 3. Finite waist type and module normal forms for path algebras

Status: proved/agent

Statement: Let Q be a finite acyclic quiver and k an infinite field.
The path algebra kQ has finitely many isomorphism classes of modules
with proper waists if and only if there is at most one directed path
between any ordered pair of vertices and Q contains no four-arrow
rectangle a->c, a->d, b->c, b->d on four distinct vertices. In that
case its waist modules are exactly the representations with k at each
vertex of a subset S, zero elsewhere, and identity maps on every arrow
of Q[S], where |S|>=2, the underlying graph of Q[S] is a tree, and
some c in S is comparable by directed reachability in Q[S] with every
vertex of S. Each qualifying S gives exactly one isomorphism class.
In particular every orientation of a finite forest has finite waist type.

Evidence:
- [Quiver criterion, module classification, and proof](notes/2026-09-06-071948-path-algebra-waist-classification.md)
- [Finite graph and QPA checks](../../results/finite-waist-type/path-algebra-waists.md)

Dependencies: none

### 4. Schurian waist finiteness is detected by a four-arrow rectangle

Status: proved/agent (short corollary of known thin-module theory;
not independently audited or a publication-novelty claim)

Statement: Let k be an infinite field and A a finite-dimensional split
basic algebra with dim_k(e_i A e_j)<=1 for all primitive vertices i,j,
including i=j. Then A has finite waist type if and only if its ordinary
quiver has no four DISTINCT vertices s_1,s_2,t_1,t_2 with arrows
s_i->t_j for all i,j in {1,2}. This rectangle need not be induced.
No triangularity or algebraic-closedness assumption is needed.
A proper waist is a nonzero proper submodule comparable with every
submodule; finite waist type counts isomorphism classes of modules
admitting one.

In the rectangle-free case every waist module is thin and its annihilator
determines its isomorphism class. There are finitely many annihilator
ideals. The proof specializes Iovanov--Koffi's known incidence-quotient
and thin-module classification; the exact corollary was not located as
a stated published theorem.

Evidence:
- [Definitions, proof, primary-source comparison, hypothesis checks, and stopping decision](notes/2026-10-03-031604-schurian-waist-hypotheses-and-known-corollary.md)
- [Earlier bounded discovery and finite calibration](notes/2026-10-03-030450-phenomenon-first-schurian-waist-dossier.md); its triangularity restriction is unnecessary and its GF(3) calculation is not the general proof.

Dependencies: Iovanov--Koffi, arXiv:1702.03356v5, thin annihilator-quotient
theorem and scalar classification, at the exact locators in the proof note.
