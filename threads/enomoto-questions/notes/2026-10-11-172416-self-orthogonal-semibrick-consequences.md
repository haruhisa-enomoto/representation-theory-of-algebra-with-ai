# Homological embeddings and further consequences of the infinite self-orthogonal semibrick

Date: 2026-10-11T17:24:16+09:00
Agent: OpenAI coding agent
Status: proved/agent; deductions from the constructing-agent input, not an independent audit of that input

## Subsequent enough-injectives update

The [later finite-support proof](2026-10-11-182338-enough-injectives-finite-support-obstruction.md)
settles the old resolving category res{L_n} negatively: it does not have
enough injectives. The [subsequent surjective-arrow proof](2026-10-11-185853-perpendicular-injectives-surjective-arrow-obstruction.md)
also settles the larger full perpendicular {}^perp{L_n} negatively.
References below to the earlier unproved condition are the state at
this note's original checkpoint.

## Scope and starting point

The owner cleared the exact ENO-004 goal and requested a directed exploration
of consequences of the infinite self-orthogonal semibrick, without restricting
the investigation to ENO-004 or ARC. This note serves that request. No new
thread, manuscript, independent audit, or exact-resolution campaign is begun.

Assume standard finite-dimensional representation theory and bounded derived
categories. All modules are finite left modules unless a side is specified.
Let k be a characteristic-zero field and let C, L_n, and e be the scalar
extensions of the rational construction in
[the input proof](2026-10-11-164622-eno004-nonsplit-third-ext-cancellation.md).
Write D=Hom_k(-,k), P=Ce, d_n=4(n+1), and

    v=(1,1,1,1,0),              c=(35,15,5,1,1).

The input has dim C=3249, five simple modules, dimvec L_n=(n+1)v,
dimvec P=c, and Cartan matrix c^t c. Its relevant Hom/Ext formulas are

    Hom_C(L_m,L_n)=delta_(m,n) k,
    Ext_C^a(L_m,L_n)=0                         (a>0),
    Hom_C(L_n,C)=(eC)^{d_n},
    Ext_C^a(L_n,C)=D L_n                       (a=2),
                  0                           (a>0, a!=2).       (1)

The added projective has End_C(P)=k, Hom_C(P,L_n)=0, and
Hom_C(L_n,P)=k^{d_n}. The original construction identifies these last
maps with Hom_B(M_n,DB), where B is the four-vertex quotient and L_n
is the inflation of M_n. These are dependencies, not re-audited assertions.

Field extension preserves (1): use degreewise finite projective resolutions
and flatness of field extension. All arguments below are algebraic proofs;
no new computation or data output was produced.

A local literature check found the standard homological-embedding/ring-
epimorphism correspondence in Marks, arXiv:1512.02442v1, source lines
144--188, and the unbounded derived formulation in Marks--Vitoria,
arXiv:1207.4669v1, source lines 230--295. The former assumes an algebraically
closed field; our particular ring epimorphisms are proved directly below
over k. These sources are background, not novelty certificates. No claim
that every consequence below is new to the literature is made.

## 1. A homological semisimple wide category, and its approximation boundary

For I contained in N={0,1,...}, put W_I=add{L_i:i in I}. Objects involve
only finitely many indices. The Hom formula identifies W_I with finite-
support families of finite-dimensional k-vector spaces indexed by I.
Kernels and cokernels are computed separately by scalar matrices at each
index. All extensions split by (1). Thus W_I is semisimple wide.

More strongly, its inclusion is homological: it preserves every Yoneda
Ext group, not just Hom and Ext-one. Both intrinsic and ambient positive
Ext groups between its objects are zero. For infinite I it has enough
projectives and injectives (every object is both), but no finite generator
or cogenerator, and in particular no additive generator.

For finite I, W_I is functorially finite. It even has both abelian adjoints:

    R_I(X)=direct_sum_(i in I) L_i tensor_k Hom_C(L_i,X),
    A_I(X)=direct_sum_(i in I) L_i tensor_k D Hom_C(X,L_i).

The first is right adjoint and the second left adjoint to inclusion.
For infinite I, C has no left W_I-approximation: its proposed target uses
a finite support J, so maps from that target to L_r vanish for r in I\J,
whereas Hom_C(C,L_r)!=0. Dually, DC has no right W_I-approximation.
Thus W_I is neither covariantly nor contravariantly finite for infinite I.

Every wide subcategory contained in W_N is W_I for a unique I. Consequently
[0,W_N] in the wide lattice is the complete Boolean lattice P(N).
The associated torsion closures T_I give a join-preserving order embedding
of P(N): if r is not in I, T_I lies in {X:Hom_C(X,L_r)=0}, whereas
L_r belongs to T_I precisely when r belongs to I. Infinite-index T_I
are not generated as torsion classes by one finite module, since T_I is
the directed union of the T_J for finite J contained in I. These formal
approximation/torsion consequences already hold for the older rigid
semibrick; the new feature is preservation of all higher Ext groups.

## 2. Fully faithful bounded derived embeddings and numerical collapse

Let S_I=thick{L_i:i in I} inside D^b(mod C). Every object of S_I is a
finite direct sum of shifts of the L_i. Indeed the full subcategory of
such objects is closed under shifts, summands, and cones: maps are scalar
matrices between copies of the same L_i in the same shift, and elementary
linear algebra decomposes their cones into shifts of kernels and cokernels.

Every bounded complex over W_I splits into its cohomology objects.
Formula (1), together with vanishing negative Hom between modules, now
shows directly that the natural functor

    D^b(W_I) -> D^b(mod C)

is fully faithful with essential image S_I. For finite I of size r,
S_I is equivalent to D^b(mod k^r). Arbitrarily long completely orthogonal
exceptional collections therefore occur over the same five-simple C.
Here exceptional means End=k and Hom(X,X[t])=0 for every t!=0; no
perfectness hypothesis is built into this terminology.

The Grothendieck-group map is

    K_0(S_I)=direct_sum_(i in I) Z[L_i] -> K_0(mod C)=Z^5,
    [L_i] |-> (i+1)v.                                            (2)

Its image has rank one for every nonempty I. For I=N its kernel is free
on [L_n]-(n+1)[L_0], n>=1. For finite I of size r it has kernel rank r-1.
Thus a fully faithful, t-exact, homological bounded derived embedding
need not induce an injective K_0 map.

There is a particularly concrete zero-class object:

    Z=L_0 direct_sum L_1 direct_sum L_2[1].                       (3)

It is nonzero and basic, End(Z)=k^3, Hom(Z,Z[t])=0 for t!=0, but
[Z]=(1+2-3)v=0 in K_0(mod C). Thus even a nonzero presilting object in
the bounded derived category can have zero Grothendieck class. This is
not a statement about K^b(proj C), where the standard silting results
apply. Nor is S_I a phantom category: its intrinsic K_0 is nonzero.

Every thick subcategory contained in S_N is S_I for a unique I, by
splitting into the indecomposable shifts. Hence [0,S_N] in the thick
subcategory lattice is also P(N). For infinite I, S_I has no classical
generator: the thick closure of one object uses only its finite index
support. The ambient D^b(mod C), in contrast, is classically generated
by the sum of its five simple modules.

## 3. None of these derived embeddings is admissible

The Cartan matrix in the input is symmetric of rank one. Every module
of finite injective dimension has dimension vector in its rational row
span, just as finite projective dimension forces the column-span condition.
Since (n+1)v is in neither span, every L_n has both infinite projective
and infinite injective dimension. It follows at once that

    S_I intersect K^b(proj C)=0,
    S_I intersect K^b(inj C)=0.                                 (4)

For finite nonempty I, suppose inclusion S_I -> D^b(mod C) has a right
adjoint R. For each ambient simple X, R(X) is a finite sum of shifts of
L_i. The adjunction forces Hom(L_i,X[t]) to vanish for all sufficiently
large t. There are finitely many ambient simples and finitely many i,
so a common bound exists. A minimal projective resolution then gives
finite pd for each L_i, a contradiction. A left adjoint analogously
forces finite id, using Hom(X,L_i[t]).

For infinite I the failure is visible already in degree zero. A left
adjoint evaluated at C would have finite index support, but
Hom(C,L_i)!=0 for all i. A right adjoint evaluated at DC would have
finite support, but Hom(L_i,DC)!=0 for all i. Neither adjoint exists.

Thus every nonempty S_I is neither left nor right admissible. Even the
finite W_I have both abelian adjoints, while their bounded derived
inclusions have neither. There is no contradiction with unbounded
derived adjunctions: those adjoints need not preserve bounded objects.

## 4. Homological ring epimorphisms with unbounded semisimple rank

For a finite nonempty I, define the finite-dimensional semisimple algebra

    R_I=product_(i in I) End_k(L_i)
       ~=product_(i in I) M_(d_i)(k).

Let rho_I:C->R_I be simultaneous action on these vector spaces. The
restriction of the natural simple module of the i-th matrix factor is
L_i. Every R_I-module, including an infinite-dimensional one, is a direct
sum of these simple modules. Since L_i is finitely presented and the
family is Hom-orthogonal with scalar endomorphisms, every C-linear map
between such sums is an R_I-linear map. Restriction on all modules is
fully faithful, so rho_I is a ring epimorphism.

For completeness, the usual ring-epimorphism criterion here says that
full faithfulness makes the adjunction counit
R_I tensor_C R_I -> R_I an isomorphism. Equivalently, this multiplication
map is an isomorphism, which is the ring-epimorphism condition.

The algebra R_I is symmetric. As left C-modules, both R_I and D R_I are
finite direct sums of L_i, with multiplicities d_i. Thus, for a>0,

    D Tor_a^C(R_I,R_I) ~= Ext_C^a(R_I,D R_I)=0.

Hence rho_I is a homological ring epimorphism in every positive degree.
For I={0,...,r-1}, its target has r simple modules and dimension

    16 sum_(j=1)^r j^2 = (8/3)r(r+1)(2r+1).                     (5)

In particular there is no finite C-dependent bound on the number of
simples, or the dimension, of finite-dimensional semisimple targets of
homological ring epimorphisms from this fixed C. They are categorical
epimorphisms, not asserted to be surjective algebra maps.

The target, regarded as a C-module on either side, has infinite projective
dimension. On the left this follows from the L_i summands; on the right,
symmetry of R_I and infinite id_C L_i give the assertion by k-duality.
Thus no finite-Tor-dimension hypothesis may be silently added.

The induced map on projective K_0 has rank one too: each of the first
four primitive projectives of C is sent by R_I tensor_C - to the
projective R_I-module with multiplicity vector (i+1)_(i in I), and Ce
is sent to zero. This follows by taking ranks of the five vertex
idempotents on L_i. No general surjectivity on projective K_0 follows
from being a homological ring epimorphism.

These maps induce fully faithful functors on unbounded derived categories
by the homological-ring-epimorphism criterion. Their bounded restrictions
are the embeddings of Section 2 up to Morita equivalence. We do not infer
a bounded recollement, a complement which is an ordinary module category,
or a telescope-conjecture conclusion.

## 5. A second, sincere self-orthogonal semibrick with pure grade three

Choose a basis of Hom_C(L_n,P) and let

    u_n:L_n -> P^{d_n}

be the simultaneous evaluation map. It is injective: on inflated
B-modules these maps are all maps M_n->DB, and DB is a B-injective
cogenerator. Define K_n by

    0 -> L_n --u_n--> P^{d_n} -> K_n -> 0.                       (6)

### Orthogonality

The induced map Hom(P^{d_n},P)->Hom(L_n,P) is an isomorphism by the
choice of basis and End(P)=k. Since Ext^{>0}(L_n,P)=0, the long exact
sequence gives

    Hom_C(K_n,P)=0,       Ext_C^{>0}(K_n,P)=0.                  (7)

Applying Hom(-,L_j) to (6), and using Hom(P,L_j)=0 and projectivity
of P, gives

    Hom_C(K_i,L_j)=0,
    Ext_C^1(K_i,L_j)=delta_(i,j) k,
    Ext_C^a(K_i,L_j)=0                                (a>=2).  (8)

Apply Hom(K_i,-) to the sequence for K_j. Equations (7)--(8) imply

    Hom_C(K_i,K_j)=delta_(i,j) k,
    Ext_C^a(K_i,K_j)=0                                 (a>0).  (9)

Thus the K_n are another infinite all-degree self-orthogonal semibrick,
over the very same C. Their dimension vectors are

    dimvec K_n=(n+1)(4c-v)=(n+1)(139,59,19,3,4).                 (10)

In particular they are sincere bricks, of dimension 224(n+1). The row
and column span argument gives infinite injective and projective dimension.
Sincere does not mean faithful; no faithfulness is asserted.

### The regular defect is now concentrated in one degree, including Hom

The map Hom(P^{d_n},C)->Hom(L_n,C) is an isomorphism of right C-modules.
Indeed both belong to add(eC), by (1), and their e-components are the
basis isomorphism used above. The functor (-)e is fully faithful on
add(eC), since eCe=k. Applying Hom(-,C) to (6) therefore gives

    Ext_C^a(K_n,C)=D L_n       if a=3,
                    0         for every a>=0, a!=3.            (11)

Here degree zero denotes Hom. Unlike the original family, this family
has no regular Hom term at all; its grade is exactly three. It still
fails regular-module orthogonality, and (11) is D L_n, not D K_n. This
distinction prevents treating it as a Serre eigenfamily.

The ring epimorphisms of Section 4 can equally be formed using finite
subsets of K_n, now with targets product M_(224(n+1))(k). Their simple
modules restrict to sincere C-modules. Hence unbounded semisimple rank
persists even when none of the five primitive vertex idempotents is killed.

## 6. Hereditary derived categories of unbounded rank and arrow number

For finite I put T_I^+=P direct_sum (direct_sum_(i in I) L_i).
Projectivity of P, (1), and Ext^{>0}(L_i,P)=0 show that T_I^+ is
self-orthogonal. Its endomorphism algebra has scalar diagonal entries,
Hom(L_i,P)=k^{d_i}, and all other off-diagonal blocks zero. Therefore

    H_I=End_C(T_I^+)^op

is a hereditary path algebra of a star with |I|+1 vertices, with d_i
parallel arrows on the i-th arm, all arms oriented the same way.
There are no composable pairs of arrows. The tensor functor gives

    D^b(mod H_I)=K^b(proj H_I) -> D^b(mod C),
    X |-> T_I^+ tensor_(H_I)^L X,                              (12)

fully faithfully. To prove this without a perfectness assumption on
T_I^+ over C, first identify K^b(proj H_I) with K^b(add T_I^+).
The latter maps fully faithfully to D^b(mod C) because its generators
have no nonzero-shift Hom between them; use finite stupid filtrations
of source and target complexes. Its image is thick(T_I^+).

For singleton I={n}, H_I is the generalized Kronecker algebra with
4(n+1) arrows. Thus a single five-simple algebra has fully faithful
bounded derived embeddings of hereditary algebras with unbounded
numbers of simples, and of two-simple hereditary algebras with unbounded
arrow numbers. For the star embedding the K_0 image is spanned by c
and v and has rank two. This does not assert an exact embedding of
the corresponding hereditary module category into the standard heart:
the tensor functor in (12) need not be t-exact.

## 7. Tensor replication of arbitrary module categories

There is a general transfer principle which does not require the regular-
module calculations. Let A be any finite-dimensional k-algebra and put

    Lambda=C tensor_k A,
    F_n:mod A -> mod Lambda,     X |-> L_n tensor_k X.

Tensor products of degreewise finite projective resolutions over the field
give the natural Kunneth formula

    Ext_Lambda^t(F_m X,F_n Y)
      ~= direct_sum_(a+b=t) Ext_C^a(L_m,L_n) tensor_k Ext_A^b(X,Y)
      ~= Ext_A^t(X,Y) if m=n, and 0 otherwise.                  (13)

All complexes used to compute a fixed nonnegative degree have finitely
many contributing bidegrees, so no infinite-totalization issue occurs.
The maps in (13) on the diagonal are those induced by F_n, since the
C factor is the scalar identity of L_n. Thus each F_n is exact, fully
faithful, and homological. The different copies are mutually orthogonal
in Hom and every positive Ext degree.

Taking finite sums across the indices gives a homological wide embedding

    direct_sum_(n>=0) mod A -> mod(C tensor_k A),               (14)

where the source denotes finite-support families of A-modules, not a
category of infinite-dimensional modules. Kernels and cokernels stay in
the image by full faithfulness and exactness; (13) shows that every
ambient extension of two image objects is represented within the image.
The same formula and bounded truncations give a fully faithful bounded
derived functor, whose image consists of finite sums of objects from the
mutually orthogonal copies of D^b(mod A).

Consequently the infinite semisimple example is a mechanism for placing
infinitely many copies of an arbitrary finite-dimensional module category
inside one finite-dimensional module category, with *all* higher Ext
preserved. For each fixed A the ambient algebra Lambda is fixed, of
dimension 3249 dim A. This does not mean one fixed C contains all module
categories homologically. The image in (14) has enough internal projectives
and injectives, but no finite generator or cogenerator: each object has
finite index support, while every index contains nonzero objects.

## 8. Explicit unbounded eventual Ext and a regular-orthogonal syzygy family

There is also a consequence for eventual-Ext conditions which uses the
precise right-module identification in (1), not merely self-orthogonality.
Choose projective resolutions of the L_n and write Omega^r L_n for their
r-th syzygies. For every m,n and r>=2,

    Ext_C^(r+1)(L_m,Omega^r L_n)=delta_(m,n) k,
    Ext_C^a(L_m,Omega^r L_n)=0                     (a>r+1).     (15)

Here and below equalities mean natural vector-space isomorphisms; no
claim about the lower positive groups omitted in (15) is made.

To prove the base r=2, write P_1->P_0->L_n->0. The sequence
0->Omega L_n->P_0->L_n->0 gives

    Ext_C^2(L_m,Omega L_n) ~= Ext_C^2(L_m,P_0),
    Ext_C^a(L_m,Omega L_n)=0                       (a>=3).

Apply Hom(L_m,-) to 0->Omega^2 L_n->P_1->Omega L_n->0. Since the
only positive Ext from L_m into projectives is in degree two, one gets

    Ext_C^3(L_m,Omega^2 L_n)
      ~= coker[Ext_C^2(L_m,P_1)->Ext_C^2(L_m,P_0)]
      ~= coker[D L_m tensor_C P_1 -> D L_m tensor_C P_0]
      ~= D L_m tensor_C L_n ~= D Hom_C(L_n,L_m).

All groups in degrees at least four vanish. The tensor identification
on projectives is natural because Ext_C^2(L_m,C)=D L_m as a right
C-module. Further target dimension shifting in degrees at least three
proves (15).

Fix even one n. Auslander's condition would require a finite bound b_n
such that eventual Ext_C^a(L_n,X)-vanishing forces vanishing above b_n
for every finite X. Taking X=Omega^r L_n in (15) disproves this:
the last nonzero degree is r+1 for every r>=2. Thus C fails AC and UAC,
with explicit witnesses rather than only an implication from another
failed condition.

Put Y_(n,r)=Omega^r L_n, r>=2. Source dimension shifting and (15) give

    Ext_C^{>0}(Y_(n,r),C)=0,
    Ext_C^1(Y_(m,r),Y_(n,r))=delta_(m,n) k,
    Ext_C^a(Y_(m,r),Y_(n,r))=0                     (a>=2).      (16)

Every Y_(n,r) has infinite pd. Thus the symmetric Auslander condition
(which would turn eventual self-Ext vanishing plus regular orthogonality
into all-positive self-Ext vanishing) fails on these modules. Numerical
GARC fails already at cutoff one. They are semi-Gorenstein-projective in
the sense of regular Ext vanishing; they are not claimed Gorenstein-
projective, bricks, or indecomposable. Their nonzero first self-Ext must
not be discarded to infer ARC.

Finally take X_r=L_0 direct_sum Omega^r L_0. Formula (15), (16), and
Ext_C^{>0}(Omega^r L_0,L_0)=0 show

    sup{a>=0:Ext_C^a(X_r,X_r)!=0}=r+1.                         (17)

Hence the finitistic extension degree fed(C), the supremum of finite
self-extension degrees, is infinite, witnessed by the explicit modules
X_r. This is not an assertion about finitistic *projective* dimension:
all the displayed X_r have infinite pd. AC, numerical GARC, and SAC
were already refuted in general; this section describes additional
properties of this particular algebra, not new global conjecture closures.
The repository definitions are in
[homological-implications:16,31,34](../../homological-implications/CLAIMS.md).

## What is strengthened, and what is not

- The previous rigid-semibrick answer is strengthened from Ext-one
  orthogonality to all-degree orthogonality; the sincere family strengthens
  its support properties too. The earlier 21-dimensional/global-dimension-
  two result remains useful in its different, sharper ambient scope.
- The old approximation, Boolean-wide, and torsion-closure consequences
  already followed from Ext-one. The genuinely additional conclusions are
  the homological/derived embeddings, homological rather than merely Tor-one
  ring epimorphisms, and the derived zero-class and replication phenomena.
- There is no finite-pd Boundedness refutation here. Infinite pd and id
  are responsible for the failure of bounded admissibility and of the
  usual Euler-rank argument.
- Neither family satisfies ARC's regular vanishing. The new family removes
  regular Hom but leaves a nonzero third regular Ext with dual L_n, not
  dual K_n. No WTC, Nakayama, bounded recollement, or maximal-completion
  conclusion is being smuggled into these deductions.
- This exploration does not finish ENO-004 and does not reactivate its
  cleared goal. Enough injectives for the earlier resolving category is
  still not proved.

## Further discriminating directions

The next nonformal issue is the derived complement of the homological
ring epimorphisms: can it be described by a controlled finite-dimensional
dg algebra, and when can an ordinary algebra realize it? Another is how
the mutation (6), with the precise dual profile (11), behaves under an
ordinary extension construction. A tensor replication theorem is already
proved; a faithful or selfinjective realization, preservation of a chosen
ambient heart under (12), and finite-module maximal self-orthogonal
completion are not consequences of it without additional arguments.

## Canonical implications

Record the homological derived structure, unbounded semisimple homological
ring epimorphisms, sincere grade-three family with hereditary derived
embeddings, tensor-replication principle, and explicit eventual-Ext/syzygy
formulas in the Enomoto claim catalog.
Cross-reference the stronger semibrick result from the brick overview;
do not delete its smaller/global-dimension-two construction. Record the
owner's cleared ENO-004 goal and the current directed consequences
investigation without changing the unresolved mathematical answer.
