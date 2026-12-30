# Successor-closed preprojectives need not be strongly preprojective

Date: 2026-09-09T22:39:57+09:00
Agent: /root

Status: proved/agent. This gives a negative answer to the converse question
in AUS-051, over C. It does not classify the algebras whose preprojectives
are all strongly preprojective. Publication novelty is not certified.

## Statement and conventions

All modules in this note are finite-dimensional right modules over C.
Write P for the indecomposables in the finite layers of the
Auslander–Smalø preprojective partition and P_∞ for the residual layer.
For a module L put t(L)=tr_{P_∞}(L), the sum of images of maps from
objects of P_∞. A partition-preprojective indecomposable L is strongly
preprojective if t(L)⊆rad L. The equality with the intersection-of-traces
definition in the question is Auslander–Smalø, Theorem 9.1.
For hereditary algebras, “hereditary preprojective” below means an
indecomposable τ^{-n}Q with Q projective and n≥0; this agrees with
the partition notion there. We prove the required partition assertions
for our nonhereditary algebra separately.

**Theorem.** There is a connected basic algebra A over C of dimension 15
and global dimension two such that:

1. No irreducible morphism has source in P and target in P_∞.
2. A module M of dimension vector (2,13,8) belongs to P_1 and is not
   strongly preprojective.

Consequently the implication asked after Theorem 10.8 of
Auslander–Smalø's *Preprojective modules over Artin algebras* is false.
For the catalog's left-module convention, take A^op.

The argument is analytic and covers all finite-dimensional A-modules.
The accompanying QPA certificate checks the finite presentation, tilting
object, almost split sequence and witness, over Q and F_5; it is not a
finite substitute for assertion 1.

## The algebra

Let B be the Kronecker path algebra with arrows a,b:1→2. Path products
are written in traversal order and matrices act on row vectors. Let I_n,
n≥0, be the representation with dimensions (n+1,n) and matrices

    (a_n)_{ij}=δ_{ij},       (b_n)_{ij}=δ_{i,j+1}
    (0≤i≤n, 0≤j<n).

These are the preinjectives; I_0 and I_1 are the two injectives. Solving
the two commutation equations, and then using the hereditary Euler form,
gives

    dim Hom_B(I_m,I_n)=max(m−n+1,0),
    dim Ext¹_B(I_m,I_n)=max(n−m−1,0).

In particular End_B(I_n)=C. Put X=I_2, N=X⊕X and let A=B[N] be
the one-point extension, with new vertex 0. An A-module is a triple
(V,W,f), where W is a B-module and f:V⊗_C N→W is B-linear.
Morphisms (α,β) satisfy βf=f'(α⊗1). An old B-module means (0,W,0).
The new indecomposable projective is P_0=(C,N,1), with dimension
vector (1,6,4). The other projectives are the old B-projectives.

Explicitly, A has six arrows u_{j,i}:0→1, with j=0,1 and i=0,1,2,
as well as a,b:1→2. Its defining relations, for each j, are

    u_{j,0}b=0,               u_{j,2}a=0,
    u_{j,1}b=u_{j,0}a,        u_{j,2}b=u_{j,1}a.

There are three primitive idempotents, eight arrows and four independent
paths of length two, so dim A=15. Old projective resolutions remain
projective over A. Thus old simples have projective dimension at most one,
whereas the new simple S_0 has syzygy N, of projective dimension one.
It follows that gl.dim A=2.

## A tilting equivalence and its split torsion pair

Set T=P_0⊕I_2⊕I_3. The formulas above give pd_A T≤1 and
Ext¹_A(T,T)=0: extensions between old modules are unchanged, and
Ext¹_A(I_j,P_0)=Ext¹_B(I_j,N)=0 for j=2,3. The three summands are
pairwise nonisomorphic indecomposables. Since A has three simples,
the tilting criterion of Bongartz, §2.1, makes T a classical tilting
module.

With sources indexing rows and targets indexing columns in the order
(P_0,I_2,I_3), the dimensions of Hom spaces are

    1  0  0
    2  1  0
    4  2  1.

Every map I_3→P_0 is a composite through I_2, and the four composites
of bases of Hom(I_3,I_2) and Hom(I_2,P_0) are independent. This follows
also by writing rad P_0=I_2² and projecting onto its two copies.
Consequently H=End_A(T), with ordinary composition, is the hereditary
path algebra

    0 ⇉ 1 ⇉ 2.

Here a map T_j→T_i belongs to e_i H e_j. This fixes the orientation:
Hom_A(T,−) takes values in right H-modules, and takes P_0 to e_0H,
whose dimension vector is (1,2,4).

The derived tilting theorem gives inverse equivalences

    F=RHom_A(T,−):D^b(mod A)→D^b(mod H),
    G=−⊗^L_H T:D^b(mod H)→D^b(mod A).

For an indecomposable A-module L, F(L) is indecomposable and has
cohomology only in degrees 0 and 1. Every bounded complex over a
hereditary algebra is isomorphic to the direct sum of its shifted
cohomology modules: the truncation triangles split because Ext²=0.
Therefore precisely one of Hom_A(T,L), Ext¹_A(T,L) is nonzero.
Define full subcategories

    C_A={L:Ext¹_A(T,L)=0},       D_A={L:Hom_A(T,L)=0}.

Every A-module is a direct sum of objects in these two classes.
Moreover Hom_A(C_A,D_A)=0: under F these morphisms become negative
Ext groups from H-modules to H-modules shifted by −1. Every object
of D_A has zero space at vertex 0, since P_0 is a summand of T.

Let U=Hom_A(T,DA)=DT, regarded as a right H-module. Each indecomposable
injective A-module lies in C_A. Its image under F is therefore an
indecomposable H-module. The three dimension vectors of these images
are obtained by evaluating the summands of T at vertices 0,1,2:

    (1,0,0),       (6,3,4),       (4,2,3).                 (1)

The image Y=F(C_A) consists exactly of the H-modules V satisfying
Ext¹_H(V,U)=0. Indeed D Tor¹_H(V,T)≅Ext¹_H(V,DT). As H is hereditary,
G(V) has cohomology only in degrees −1 and 0, so this Tor vanishing
is equivalent to G(V) being a module. Then F(G(V))=V places that
module in C_A. The converse follows from G(F(L))=L. Restricted to
Y and C_A, F and G are exact mutually inverse equivalences. Exactness
follows from Ext¹_A(T,L)=0 and Tor¹_H(V,T)=0 in short exact sequences
whose terms belong to the respective classes.

## All hereditary preprojectives lie in Y

Write A_n=τ_H^{-n}e_0H, B_n=τ_H^{-n}e_1H and C_n=τ_H^{-n}e_2H.
The algebra H is connected and representation-infinite: the Kronecker
representations supported at 1,2 already give infinitely many
indecomposables. Its preprojective component is therefore the full
repetition of its projective subquiver, with no injectives. Concretely
its arrows are, all with multiplicity two,

    C_n→B_n,  B_n→A_n,  B_n→C_{n+1},  A_n→B_{n+1}   (n≥0).

There are no other arrows incident with this component. See ARS,
VIII.1, Lemma 1.8 and Propositions 1.14–1.16. The almost split sequences
starting at C_n, B_n and A_n give, for any linear functional on dimension
vectors, the recurrences

    c_{n+1}=2b_n−c_n,
    b_{n+1}=2a_n+2c_{n+1}−b_n,
    a_{n+1}=2b_{n+1}−a_n.                                (2)

For total dimension the initial triple (a_0,b_0,c_0) is (7,3,1).
If a>b>c>0, equations (2) give c'>b, b'>max(a,c') and a'>b'.
These inequalities also give a'>b'>c'>0, so induction proves them
for every n. Thus every arrow in this component increases total
dimension. An irreducible map between indecomposable finite modules
is monic or epic; all these maps are consequently monic. In particular
every successor of e_0H along irreducible arrows has positive
vertex-0 dimension.

Apply (2) instead to the functional d↦d_1−d_0. The initial triple
is (1,1,0). The cone a≥b≥c≥0 is invariant. To check this without
an asymptotic argument, write a=c+v+u and b=c+v with c,v,u≥0.
Then

    c'=c+2v,   b'=3c+5v+2u,   a'=5c+9v+3u,
    b'−c'=2c+3v+2u,           a'−b'=2c+4v+u.

Every hereditary preprojective therefore has d_1≥d_0. None of the
three indecomposable summands (1) of U is preprojective.

For a hereditary algebra, no nonpreprojective indecomposable maps
nontrivially to a preprojective, and the incoming Hom support of each
preprojective is finite (ARS VIII.1, Corollary 1.4). AR duality, or
VIII.1 Proposition 1.7, now gives Ext¹_H(V,U)=0 for every
preprojective V; the case where V is projective is immediate.
Thus the entire hereditary preprojective component lies in Y.

## Transport of source sequences

Every almost split sequence in H starting at a preprojective has all
three terms in Y. Its first map remains minimal left almost split
when the targets are restricted to Y. The exact equivalence with C_A
carries it to a minimal left almost split monomorphism in C_A.
It is also left almost split in all of mod A. In fact, every target
splits as L_C⊕L_D, and a morphism from its source to L_D is zero.
If a map to L_C⊕L_D is not split monic, its component into L_C is
not split monic and hence factors through the transported source map.
Minimality is unchanged because the subcategory is full.

Consequently these are the actual source sequences in mod A. In
particular the entire successor set of P_0 corresponds under F to
the hereditary preprojective successors of e_0H. Every such successor
has positive vertex-0 dimension. This argument uses source sequences
and the split torsion pair; it makes no identification of arbitrary
module almost split sequences with derived AR triangles.

## Partition membership and the global no-arrow assertion

We use the following exact criterion from Auslander–Smalø,
Theorem 5.1(v). An indecomposable module M is partition-preprojective
if and only if there is an epimorphism q:M→S with S simple for which
only finitely many indecomposable L have some h:L→M with qh≠0.
This is finite support of the image of Hom(−,M)→Hom(−,S), rather
than necessarily finite support of Hom(−,M) itself.

Let V be a hereditary preprojective H-module with dim V_0>0 and
M=G(V). Since M∈C_A and F(M)=Hom_A(T,M), one has dim M_0=dim V_0.
Vertex 0 is a source, so M has a simple quotient q:M→S_0. For an
indecomposable L∈D_A, Hom_A(L,S_0)=0 because L_0=0. For an
indecomposable L∈C_A, full faithfulness gives

    Hom_A(L,M)≅Hom_H(F(L),V).

Only finitely many indecomposable H-modules map to V, and F is fully
faithful on C_A. The quotient q therefore has finite incoming support.
The criterion shows M∈P. This proves partition-preprojectivity for
every irreducible successor of P_0, including P_0 itself.

It remains to account for the other projectives. Let L=(V,W,f) be a
new indecomposable A-module, meaning V≠0. Decompose W into its
B-preprojective summands and the remaining summands. There are no maps
from N=I_2² into B-preprojectives. The projection of f onto the
preprojective part is therefore zero, so that part splits off as an
old A-module. Indecomposability forces it to be zero. As no
nonpreprojective B-module maps to a B-preprojective, it follows that

    Hom_A(L,Q)=0

for every new indecomposable L and old B-preprojective Q.

Thus the old right almost split sequences ending at nonprojective
B-preprojectives remain right almost split in mod A: new
indecomposable sources supply no additional maps. Their minimality
and exactness are unchanged. Every B-preprojective Q has a source
sequence of this kind ending at τ_B^{-1}Q, because the Kronecker
preprojective component contains no injectives. Hence its source
sequence also remains an almost split sequence in mod A. The
successors of the two old projectives are exactly the old
B-preprojectives. Each has finite incoming Hom support even over A,
so is partition-preprojective by the same criterion.

Finally, Auslander–Smalø Proposition 8.3 says that every
partition-preprojective is reached by a finite irreducible path from
a projective. We have shown that the successor sets of all three
projectives consist of partition-preprojectives. Their union is
therefore exactly P and is closed under taking irreducible successors.
This proves assertion 1 of the theorem, without a bound on dimension,
partition layer or path length.

## A nonstrong module in P_1

The Kronecker almost split sequence starting at X=I_2 is

    0→X --i→ E=I_1² →I_0→0.

Let s_1,s_2:X→P_0 include X into the two copies of X in rad P_0.
We claim that

    a=(s_1,s_2,i):X→P_0²⊕E                              (3)

is minimal left almost split in mod A. First it is monic and not
split: Hom_A(P_0,X)=Hom_A(E,X)=0.

To prove factorization, let g:X→L=(V,W,f) be a morphism which is
not split monic in mod A. Decompose the B-module W as X^m⊕W',
where W' has no summand isomorphic to X. Since End_B X=C, the
X^m-components of f define a linear map

    φ:V⊕V→C^m.

The X^m-component of g is a vector c∈C^m. If c is outside Im φ,
a linear functional λ on C^m with λφ=0 and λ(c)=1, composed with
the projection W→X^m, gives a B-map W→X annihilating f. It defines
an A-retraction of g, a contradiction. Thus c=φ(v_1,v_2). The two
vectors v_1,v_2 specify A-maps P_0→L. Subtracting their composites
with s_1,s_2 leaves a map X→W' with zero X^m-component. It cannot
be a split monomorphism over B, since W' has no X summand, and
therefore factors through i. Any B-map E→W defines an A-map from
the old module E to L. This proves the desired factorization through (3).

For minimality, Hom_A(P_0,E)=Hom_A(E,P_0)=0; the latter equality
is Hom_B(I_1²,I_2²)=0. An endomorphism of P_0²⊕E fixing (3) is
therefore block diagonal. On P_0² its scalar 2-by-2 matrix must be
the identity because s_1,s_2 are independent in Hom_A(X,P_0).
Its E block is invertible by the left minimality of i. This proves
the claim.

Let M=coker a. It is the indecomposable end of the almost split
sequence (3); in particular P_0→M is irreducible. It is not
projective, and Auslander–Smalø Proposition 10.5(ii) gives M∈P_1.
Subtracting dimensions yields

    dim M=(2,13,8),       dim_C M=23.

After restriction to B, (s_1,s_2):X→N² is a split monomorphism.
Consequently the old restriction W of M is isomorphic to X³⊕I_1².
The image of the structural map N²→W has quotient

    W / Im(N²→W) ≅ E/iX ≅ I_0.

Therefore the old submodule (0,W,0) of M maps nontrivially to the
old simple S_1 in top M. Equivalently, top M has dimension vector
(2,1,0), and W is not contained in rad_A M.

Every old I_n belongs to P_∞ over A. Indeed its simple quotients
are copies of S_1. For every ℓ≥n there is an epimorphism I_ℓ→I_n:
project onto the first n+1 coordinates at vertex 1 and the first n
at vertex 2 in the matrices above. These old modules are pairwise
nonisomorphic over A. The composite with any simple quotient of I_n
is nonzero for every ℓ≥n, so the finite-support criterion excludes
I_n from P. Since W≅I_2³⊕I_1², its inclusion into M has image in
t(M). But W⊄rad M. Hence M is not strongly preprojective, proving
assertion 2 and the theorem. ∎

## Sources, provenance and verification

- M. Auslander and S. O. Smalø, *Preprojective modules over Artin
  algebras*, Journal of Algebra 66 (1980), 61–122,
  [AUS-F066](../CORPUS.md#aus-f066). Theorem 5.1(v), printed
  pp. 90–91, supplies the finite-image-support criterion;
  Proposition 8.3, p. 106, the irreducible path from a projective;
  Theorem 9.1(i)–(ii), p. 110, the residual-trace identification;
  Proposition 10.5(ii), pp. 118–119, the P_1 criterion. The target
  is the converse question after Theorem 10.8, p. 121. These
  load-bearing passages were checked against the source images.
- M. Auslander, I. Reiten and S. O. Smalø, *Representation Theory
  of Artin Algebras*, Cambridge Studies in Advanced Mathematics 36,
  Cambridge University Press, 1995. VIII.1 Corollary 1.4, p. 261,
  gives finite incoming Hom support and its containment among
  preprojectives. Proposition 1.7, p. 263, gives the Ext-support
  assertion. Lemma 1.8 and Propositions 1.14–1.16, pp. 263–269,
  give the hereditary component and its infinite repetition. The
  relevant original PDF pages 271,273,277,278 were inspected after
  preparation through the repository helper. Left/right conventions
  are transported through the opposite algebra.
- K. Bongartz, *Tilted algebras*, in *Representations of Algebras*,
  Lecture Notes in Mathematics 903, Springer, 1981, pp. 26–38,
  §2.1 theorem, p. 33 (PDF p. 8). Its right-module convention and
  algebraically closed field hypotheses match the use above. The
  criterion was checked against the original image.
- D. Happel, *Triangulated Categories in the Representation Theory
  of Finite Dimensional Algebras*, London Mathematical Society
  Lecture Note Series 119, Cambridge University Press, 1988.
  III.2.10, p. 109 (PDF p. 120), gives derived invariance under
  classical tilting; III.2.13, p. 110, identifies the RHom functor.
  Here both algebras have finite global dimension. The theorem was
  checked against its image.

The construction and global proof were developed in this campaign.
The [earlier boundary criterion](2026-09-09-215514-strong-preprojectivity-detected-at-irreducible-boundaries.md)
provided the motivation to examine source sequences from residual
modules. It is a separate general result, not a literature resolution
of this example. The
[Alperin source check](2026-09-09-213645-alperin-example-does-not-decide-the-irreducible-map-converse.md)
showed why that known nonstrong module does not answer the conditional
question. A single copy N=I_2 also has a forbidden outgoing arrow;
the doubled construction above is what the proof establishes.

The focused source-paper citation audit is preserved in
`data/auslander-questions/citations/preprojective-modules-over-artin-algebras.json`.
OpenAlex returned 475 records from its matched source (reported count
476); Semantic Scholar was rate-limited, so combined coverage is not
certified exhaustive. The checked Coelho results impose stronger
predecessor or component conditions. Assem–Iwanaga's *A remark on the
preprojective partitions for iterated tilted algebras*, Communications
in Algebra 13 (1985), 1131–1133, concerns finite Dynkin partition-length
bounds and does not decide this converse. No matching resolution was
found in these checks; that is not a publication-priority claim.

The [computation record](../../../results/auslander-questions/preprojective-boundary-counterexample.md)
gives exact commands and scope. The finite certificate is
`data/auslander-questions/preprojective-boundary/certificate.json`, with
an explicit presentation and rational/finite-field witness matrices.
Its [verification program](../../../experiments/auslander-questions/verify_preprojective_boundary_counterexample.py)
uses the QPA Python binding. All unrestricted component and partition
claims are established in the proof above.

## Canonical implications

AUS-051's yes/no converse is refuted at proved/agent status. Its broader
classification request remains unresolved. Add the exact counterexample
as Auslander Claim 15 and exclude the converse from future allocation.
This is union allocation 42 and resolution 31, bringing the recorded
union totals to 16 positive and 15 negative resolutions. It completes
the owner's current broad-pool campaign goal. The entire parallel
classical pool and other allocated work remain excluded; none of their
authority or mathematical claims is changed by this result.
