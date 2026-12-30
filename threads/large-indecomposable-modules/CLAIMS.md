# Durable claims: Large indecomposable modules

### 1. Large Kronecker embeddings and prescribed infinite dimensions

Status: proved/agent

Statement: Let k be algebraically closed and A a representation-infinite
finite-dimensional k-algebra. Let D be the full subcategory of arbitrary
Kronecker modules T=(V,W;a,b) with ker a intersect ker b=0, and let C
consist of those also satisfying a(V)+b(V)=W. There is a k-linear exact
functor F:D -> Mod A preserving arbitrary direct sums, filtered colimits,
indecomposability and infinite dimension, and reflecting isomorphism classes
of all objects. For T,U in C there are split surjections
Hom_A(F(T),F(U)) -> Hom_K(T,U), compatible with identities and composition
and split by F, whose kernels form an ideal of n_A-th power zero for
one integer 1<=n_A<=max(30, 3 dim_k A+3) independent of T,U. For
every infinite cardinal κ there are 2^κ pairwise non-isomorphic left
A-modules M with dim_k M = κ, End_A(M)/J(End_A(M)) ≅ k, and
J(End_A(M))^n_A = 0. These modules are indecomposable; when κ>=|k|,
2^κ is the largest possible number of isomorphism classes in dimension κ.
The same assertion holds for right modules. This proves
FDA23-002 at the algebraically closed field scope (published as [`arXiv:2611.06325v1`](https://arxiv.org/abs/2611.06325v1) / [`hexagon:2610.00179v2`](https://hexagonmath.org/2610.00179v2) and Lean-formalized as [`PALOMAR-2026-11-06-000009`](https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-06-000009&version=1); for arbitrary fields see Claim 15 / `hexagon:2612.04906v1`).

Evidence:

- Formalization audit and separately Lean-checked sharper bound (2026-11-04; full family conclusion and bound; not owner-checked)
- [Consolidated elementary proof from finite Hom control](notes/2026-09-22-102825-consolidated-large-embedding-from-finite-control.md)
- [Developing-agent mathematical audit and scope checks](notes/2026-09-22-102825-audit-of-finite-control-embedding-proof.md)
- [Short full proof by finite Hom control and one-relator covers](notes/2026-09-20-210312-large-embedding-by-finite-control-and-one-relator-covers.md)
- [Complete elementary alternative for the band and scope assessment](notes/2026-09-20-210312-embedding-simplification-results-and-alternatives.md)
- [Arbitrary-dimensional embedding, nilpotent Hom ideal, and cancellation of simple summands](notes/2026-09-13-101834-bongartz-embeddings-on-arbitrary-modules.md)
- [Frozen mathematical proof v2: complete argument with audit corrections and precise structural sources](notes/2026-09-12-103822-frozen-mathematical-proof-v2.md)
- [Original proof and source audit](notes/2026-09-06-095743-large-indecomposables-by-coverings.md)
- [Shorter proof by permutation covers](notes/2026-09-20-194020-prescribed-dimensions-by-permutation-covers.md) (prescribed dimensions and uniform radical bound only)

Dependencies: Claim 14 and the finite structural and large-brick literature
inputs specified in the consolidated proof. Earlier proofs alternatively use
Claims 2, 3, 10 and 11. The formal proof and sharper-bound experiment give
an alternative dependency route with the required inputs proved in Lean.

### 2. Direct winding through injective matching components

Status: proved/agent

Statement: Let k be any field, D and Q finite quivers, and p:D -> Q a
morphism injective separately on incoming and outgoing arrows at each
vertex. Let X be a nonzero, possibly infinite-dimensional representation
such that R=End_D(X) is local and J(R)^n=0 for an integer n>=1.
Delete its zero spaces and zero arrow maps to obtain D_X and
X_X. Form H=D_X times_Q D_X, with vertices the equally labelled vertex
pairs and arrows the equally labelled arrow pairs. Assume both coordinate
projections are injective on vertices of every connected component of H,
and X_X is not isomorphic to sigma^*X_X for any nonidentity quiver
automorphism sigma of D_X over Q; sigma^* denotes precomposition by sigma.
Connectivity is taken in underlying unoriented graphs. Define p_*X by
fibre sums and the corresponding arrow blocks, and put
m=max_q |{i:X(i)!=0 and p(i)=q}|. Then End_Q(p_*X)/J(End_Q(p_*X)) is
isomorphic to R/J(R), J(End_Q(p_*X))^(mn)=0, and dim_k(p_*X)=dim_k X. In particular
p_*X is indecomposable. Both hypotheses are automatic when the underlying
graph of D_X is a tree, including a single vertex. The projection hypothesis
is also automatic when that graph is a cycle on at least two vertices.
The radical exponent mn is attained for every pair of positive integers m,n.

Evidence:

- [Local endomorphism input, residue preservation and sharp exponent](notes/2026-09-10-221102-winding-preserves-local-endomorphism-algebras.md)
- [Finite matching-diagram criterion, tree case and covering application](notes/2026-09-10-212526-finite-matching-diagrams-and-tree-winding.md)
- [Cycle projections and deletion of zero data](notes/2026-09-10-203150-winding-bricks-after-deleting-zero-maps.md)

Dependencies: none.

### 3. Socle quotients as split nilpotent endomorphism extensions

Status: proved/agent

Statement: Let C be a split basic finite-dimensional k-algebra over any
field, J=rad C, and J^n=0. Fix primitive idempotents e_x,e_y in a complete
orthogonal set, and independent s,t in e_x J e_y with
Js=sJ=Jt=tJ=0. For a possibly infinite-dimensional Kronecker representation
T=(V,W;a,b), where a,b:V -> W, W is nonzero and ker a intersect ker b=0,
put S_x=Ce_x/J e_x and let v_x be the image of e_x. Define M_T as the
cokernel of the C-linear map S_x tensor_k V -> Ce_y tensor_k W sending
v_x tensor v to s tensor a(v)+t tensor b(v). There is a split surjective
k-algebra homomorphism End_C(M_T) -> End_K(T) whose kernel N consists
exactly of maps with image in JM_T and satisfies N^ell=0 whenever
(e_y J e_y)^ell=0, in particular N^n=0; here End_K denotes
Kronecker-representation endomorphisms. Its splitting sends (g,h) to the
map induced by 1 tensor h. M_T is indecomposable if and only if T is,
and dim_k M_T=dim_k W whenever the latter dimension is infinite.

Evidence:

- [Construction, functorial splitting and nilpotence proof](notes/2026-09-10-194126-socle-quotients-through-the-action-on-the-top.md)
- [Intrinsic recovery of the relation and proof without lifting](notes/2026-09-10-202439-recover-kronecker-relations-without-lifting.md)
- [Sharper bound from the radical of the top corner](notes/2026-09-10-225155-contract-invertible-arrows-to-a-socle-pair.md)

Dependencies: none.

### 4. Covering hypotheses do not imply a full exact Kronecker embedding

Status: proved/agent

Statement: For every field k there is an eight-dimensional split basic
distributive representation-infinite k-algebra B with a Galois Z-covering
R -> B and a finite full convex subcategory C of R admitting a k-linear
fully faithful exact functor Mod kK_2 -> Mod C, where K_2 is the Kronecker
quiver and Mod allows arbitrary-dimensional modules. Every finite-dimensional
B-module with endomorphism algebra k has dimension at most five. Consequently
there is no k-linear fully faithful exact functor mod kK_2 -> mod B, where
mod denotes finite-dimensional modules.

Evidence:

- [Explicit algebra, covering, brick bound and obstruction proof](notes/2026-09-10-211031-a-full-exact-embedding-cannot-replace-covering-transport.md)

Dependencies: none.

### 5. Winding with separated top or socle contributions

Status: proved/agent

Statement: Let p:D -> Q be a morphism of finite quivers over any field k,
injective separately on incoming and outgoing arrows at each vertex. Let
X be a nonzero, possibly infinite-dimensional representation with
R=End_D(X) local and J(R)^n=0 for n>=1. Suppose M=p_*X satisfies an
admissible ideal I, and put A=kQ/I with (rad A)^L=0 for L>=1. Define
T_i=X(i)/sum_(alpha:j -> i) im X(alpha) and
S_i=intersection_(alpha:i -> j) ker X(alpha), with empty intersection X(i).
If p is injective on {i:T_i!=0} or on {i:S_i!=0}, then
End_A(M)/J(End_A(M)) is isomorphic to R/J(R),
J(End_A(M))^(nL)=0, and dim_k M=dim_k X. In particular M is indecomposable.
No assumption on matching components or labelled automorphisms is required.

Evidence:

- [Top and socle decompositions, action-map proof and star application](notes/2026-09-10-223627-winding-detected-on-the-top-or-socle.md)
- [Band application through sources or sinks and its precise limitation](notes/2026-09-10-224131-band-transport-through-sources-or-sinks.md)

Dependencies: none.

### 6. No choice of band guarantees separated source or sink labels

Status: proved/agent

Statement: Over every field k there is an eleven-dimensional split basic
distributive representation-infinite monomial special-biserial algebra
B with (rad B)^3=0 having a monomial presentation B=kQ/I that admits a shortest
band of length eight, but every band has repeated source vertex labels
and repeated sink vertex labels. Here a band is a nonempty cyclically
reduced closed walk whose powers avoid I on directed segments; the
assertion also holds when bands are required to be primitive. Labels are
given by the natural map from the walk's cycle quiver to Q. Thus neither
source separation nor sink separation can be obtained by choosing a
different band in that presentation.

Evidence:

- [Explicit algebra and obstruction for every band](notes/2026-09-10-224615-no-band-has-separated-sources-or-sinks.md)
- [Alternative representation-infinite construction by arrow identification](notes/2026-09-10-225155-contract-invertible-arrows-to-a-socle-pair.md)

Dependencies: Claim 3 for the representation-infinite assertion.

### 7. Exact fully faithful transport by forest contraction

Status: proved/agent

Statement: Let Q be a finite nonempty quiver over k, B=kQ/<R>, with each
relation in R a finite linear combination of parallel paths, and T a set
of arrows whose underlying unoriented graph on Q_0 is a forest. Let Q_T
have its tree components as vertices and the arrows outside T as arrows.
For a path rho, obtain rho_T by deleting its T-arrows, using the identity
path if none remain; apply this linearly to relations. Put
C_T=kQ_T/<r_T:r in R>, with no finiteness or admissibility assumption on
C_T. Duplicating each component space at its original vertices and making
T-arrows identities gives a k-linear exact fully faithful functor
F_T:Mod C_T -> Mod B. Its essential image consists exactly of modules
where all T-arrows are invertible. For every Z,
dim Z <= dim F_T(Z) <= |Q_0| dim Z; in particular every infinite dimension
and every endomorphism algebra is preserved.

Evidence:

- [Presentation-level construction, proof, family and limitations](notes/2026-09-10-230540-forest-contraction-and-loop-ended-paths.md)

Dependencies: none.

### 8. Two-layer transport for radical-square-zero algebras

Status: proved/agent

Statement: Let Q be a finite quiver over any field k, B=kQ/(paths of
length two), and Q^s its separated quiver, with arrows i^+ -> j^-
corresponding to arrows i -> j. For a possibly infinite-dimensional
representation X=(U_i,V_i;f_alpha) with each V_i generated by incoming
images, set F(X)_i=U_i direct-sum V_i and let alpha send (u,v) to
(0,f_alpha(u)). There is a split surjection End_B(F(X)) -> End_(Q^s)(X)
whose kernel is direct-sum_i Hom_k(U_i,V_i), with square zero.
The functor F preserves dimension and induces a bijection on
isomorphism classes of indecomposables between such X and B-modules.
Every infinite-dimensional separated brick satisfies the generation
condition, so F gives an indecomposable of the same dimension with
residue endomorphism algebra k and square-zero radical. For
target-generated nonzero X, F(X) is a brick if and only if X is a
brick and U_i=0 or V_i=0 for every i. More generally, if End_(Q^s)(X)
is local with radical of n-th power zero, End_B(F(X)) is local with
the same residue algebra and radical of (2n)-th power zero.

Evidence:

- [Full morphism calculation, recovery of modules and star application](notes/2026-09-10-232410-two-layer-transport-for-radical-square-zero-algebras.md)

Dependencies: none.

### 9. Endomorphism transport through higher radical layers

Status: proved/agent

Statement: Let A be a finite-dimensional algebra over any field k,
J=rad A, and M a nonzero, possibly infinite-dimensional left module
with J^L M=0. The canonical map rho:End_A(M) -> End^0_(gr A)(gr M),
where degree zero means degree-preserving, has kernel N consisting of
maps M -> JM and satisfying N^L=0. If its target has a nilpotent ideal
I with I^n=0 and scalar quotient k, then End_A(M) is local with residue
k and radical of (nL)-th power zero. In particular, if its target is
k, then End_A(M)=k id direct-sum N. Dimension is preserved by gr.
If instead A is nonnegatively graded with semisimple A_0 and generated
by A_0,A_1, and X is a graded module supported in degrees 0,...,L-1
and generated by X_0, forgetting grading gives a split surjection
End_A(X) -> End^0_A(X), with kernel the positive-degree endomorphisms
and kernel of L-th power zero. This preserves indecomposability in
both directions between X in the graded category and its underlying
module. If End^0_A(X) is local with radical of n-th power zero, the
underlying module's endomorphism ring is local with the same residue
algebra and radical of (nL)-th power zero.

Evidence:

- [Filtered and graded proofs, lifting obstruction, and examples in every higher length](notes/2026-09-11-083921-transport-through-higher-radical-layers.md)

Dependencies: none.

### 10. Direct Kronecker embedding from bricks with disjoint support

Status: proved/agent

Statement: Let A=kQ/I be a finite-dimensional bound-quiver algebra over
any field k, and P,Q' nonzero finite-dimensional A-modules with
End_A(P)=End_A(Q')=k, disjoint vertex supports, and
dim_k Ext^1_A(P,Q')>=2. Choosing two independent extension classes
defines a k-linear fully faithful exact functor F:Mod kK_2 -> Mod A
on arbitrary-dimensional modules. For T=(V,W;a,b), F(T) has an exact
sequence 0 -> Q' tensor_k W -> F(T) -> P tensor_k V -> 0 and dimension
(dim Q') dim W + (dim P) dim V. On arrow matrices its off-diagonal
block is z_1,alpha tensor a + z_2,alpha tensor b, where z_1,z_2 are the
unique vertexwise split arrow tuples representing the chosen classes.
In particular End_A(F(T)) is isomorphic to End_K(T), and every infinite
total dimension is preserved. The construction requires no extension
of a functor from finite-dimensional modules.

Evidence:

- [Arrow construction, arbitrary-dimensional Hom proof and both distributive applications](notes/2026-09-11-090545-two-disjoint-bricks-replace-extension-of-functors.md)

Dependencies: none.

### 11. Transport when every vertex detects endomorphisms

Status: proved/agent

Statement: Over any field k, let p and a nonzero module X satisfy either:
(a) p is a Galois covering of locally bounded k-categories with torsion-free
group and X has finite support S; or (b) p:D -> Q is the cycle map of a
primitive cyclically reduced closed walk, D has a source, and X is nonzero
at every vertex of D, with S=D_0. Suppose every evaluation
End(X) -> End_k(X(i)), i in S, is injective. With m the largest fibre
cardinality of S, diagonal extraction gives a split algebra surjection
End(p_*X) -> End(X) whose kernel N satisfies N^m=0. Dimension is preserved,
and p_*X is indecomposable if and only if X is. No locality hypothesis on
End(X) is required. If End(X) is local with radical of n-th power zero,
End(p_*X) is local with the same residue division algebra and radical of
(mn)-th power zero.

Evidence:

- [Generalized matrix lemma and the two transport proofs, Sections 2–3](notes/2026-09-13-101834-bongartz-embeddings-on-arbitrary-modules.md)

Dependencies: none.

### 12. Uniform finite nilpotent control extends to arbitrary modules

Status: proved/agent

Statement: Let Λ,Γ be nonzero finite-dimensional algebras over any field k
and F:mod Λ -> mod Γ an exact k-linear functor on finite-dimensional left
modules. Suppose k-linear retractions Hom_Γ(FU,FV) -> Hom_Λ(U,V), split by F,
respect identities and composition, and their kernels form an ideal I with
I^n=0 for one fixed n>=1. Then the extension F̄:Mod Λ -> Mod Γ by directed
unions is exact and has such retractions with the same nilpotence bound.
It preserves indecomposability and every infinite k-dimension, and reflects
isomorphism classes of all objects. In particular this applies to a finitely
controlled representation embedding: if its control module C satisfies
(rad End_Γ(C))^l=0, the kernel bound may be taken to be n=l+1. Finitely
controlled means that maps factoring through direct summands of finite sums
of C form a complement to F Hom in each finite Hom space and lie in the
categorical radical.

Evidence:

- [Finite-stage construction, uniform control bound and exact scope](notes/2026-09-20-194020-finite-nilpotent-control-extends-to-arbitrary-modules.md)

Dependencies: none.

### 13. Nilpotence of maps through a fixed finite module

Status: proved/agent

Statement: Let A be a finite-dimensional algebra over any field k and P
a nonzero finite-dimensional A-module with (rad End_A(P))^ell=0 for an
integer ell>=1. Let U_P consist of arbitrary modules with no indecomposable
direct summand isomorphic to an indecomposable summand of P. On U_P,
the ideal of morphisms factoring through Add(P) has (ell+1)-st power zero,
where Add(P) consists of direct summands of arbitrary direct sums of P.
The bound is attained for every ell>=1 over every field.

Evidence:

- [Fixed finite summands: proof and sharpness](notes/2026-09-20-210312-finite-kronecker-control-and-cancellation.md#fixed-finite-summands)
- [Audit of the general finite-module case and sharpness](notes/2026-09-22-102825-audit-of-finite-control-embedding-proof.md#fixed-finite-summands-and-all-isomorphism-classes)

Dependencies: none.

### 14. Full large Kronecker embedding from finite Hom control

Status: proved/agent

Statement: Let k be any field, A a finite-dimensional k-algebra, D the
category of arbitrary Kronecker modules (V,W;a,b) with zero joint kernel,
and C its full subcategory satisfying a(V)+b(V)=W. Let D_fin,C_fin be their
finite-dimensional parts. Suppose F_fin:D_fin -> mod A is a faithful
exact k-linear functor preserving indecomposability and reflecting
isomorphism classes. Exactness uses sequences with all terms in D. Suppose
on C_fin its Hom maps have k-linear retractions respecting identities
and composition, whose kernel ideal I satisfies I^n=0 for one fixed n>=1.
Then its filtered-colimit extension F:D -> Mod A is faithful and exact,
preserves arbitrary sums, filtered colimits, indecomposability and every
infinite k-dimension, and reflects isomorphism classes of all objects.
On C it has the same compatible split Hom retractions and exponent n.

Evidence:

- [Extension, fixed-summand cancellation and dimension proof](notes/2026-09-20-210312-finite-kronecker-control-and-cancellation.md)
- [Consolidated proof with explicit finite-stage and cancellation checks, Section 2](notes/2026-09-22-102825-consolidated-large-embedding-from-finite-control.md#2-extending-finite-control)
- [Verification of the finite hypotheses for the chosen Bongartz constructions](notes/2026-09-20-210312-large-embedding-by-finite-control-and-one-relator-covers.md)

Dependencies: Claim 13.

### 15. Exact count over arbitrary fields and maps between arbitrary sums

Status: proved/literature

Statement: Let A be a finite-dimensional algebra of infinite representation
type over any field k. For each infinite κ exactly |k|^κ indecomposable
isoclasses have dimension κ, on either side. For a fixed side there are
a localization R=k[t,1/c] with c≠0, an R-order O in a finite-dimensional
division k(t)-algebra and a finite module W₀ as follows. For each κ and
nonzero unital k-algebra B of dimension ≤κ there are pairwise nonisomorphic
M_f of dimension κ indexed by functions f from κ to k. On arbitrary sums
of these objects the ideal of maps through Add W₀ has h-th power zero for
h=1+length_A W₀, bounded by a recursive function of dim_k A. Modulo this
ideal maps are exactly the labelwise column-finite rectangular matrices
over O⊗_k B with matrix composition. The action of 1⊗B lifts on each M_f.
For B=k the M_f are indecomposable with nonlocal endomorphism rings,
the ideal on every sum equals its endomorphism radical, and all
multiplicities are unique.

Evidence: [Hexagon 2612.04906v1, Theorems A and B and uniformity](notes/2026-12-21-092918-arbitrary-field-brauer-thrall-iii.md).

Dependencies: none.

### 16. Prescribed threshold and period of direct powers

Status: proved/literature

Statement: For A, k, κ and h as in Claim 15 and integers m≥2 and d≥1,
there are |k|^κ pairwise nonisomorphic indecomposables of dimension κ
with endomorphism radicals of h-th power zero. Two arbitrary sums of
these modules are isomorphic exactly when at every label the two
multiplicities are equal or both finite, at least m and congruent modulo d.

Evidence: [Hexagon 2612.04906v1, Theorem C](notes/2026-12-21-092918-arbitrary-field-brauer-thrall-iii.md#powers-and-locality).

Dependencies: Claim 15.

### 17. Local endomorphism rings with nonnilpotent radical

Status: proved/literature

Statement: For A, k and h as in Claim 15 and infinite κ≥|k| there are
|k|^κ pairwise nonisomorphic indecomposables of dimension κ with local
endomorphism rings and nonnilpotent radical. These rings surject onto
a common local algebra finite free over a discrete valuation ring with
kernels of h-th power zero. The common residue division algebra is
finite-dimensional over k and independent of κ.

Evidence: [Hexagon 2612.04906v1, Theorem D](notes/2026-12-21-092918-arbitrary-field-brauer-thrall-iii.md#powers-and-locality).

Dependencies: Claim 15.

### 18. Local endomorphism rings over perfect fields in every infinite dimension

Status: proved/literature

Statement: Let A be a representation-infinite finite-dimensional algebra
over a perfect field k. There is a finite Galois extension L/k of degree d
such that in each infinite dimension κ there are |k|^κ pairwise
nonisomorphic indecomposables with local endomorphism rings whose
residue division algebras have k-dimension ≤d² and split over L.
The endomorphism radical of every finite sum from this family, allowing
repetitions, has power d max(30,4 dim_k A) zero. The degree d is bounded
by a recursive function of dim_k A.

Evidence: [Hexagon 2612.04906v1, perfect fields and uniformity](notes/2026-12-21-092918-arbitrary-field-brauer-thrall-iii.md#powers-and-locality).

Dependencies: Claim 1.
