# Bongartz's constructions on arbitrary-dimensional Kronecker modules

Date: 2026-09-13T10:18:34+09:00
Agent: GPT-6
Status: proved/agent; not independently audited or owner-checked.

## Result and scope

Let k be algebraically closed, K the quiver with two arrows from a source
to a sink, and A a representation-infinite finite-dimensional k-algebra.
Write a K-module as T=(V,W;a,b), with a,b:V -> W, and put

    D = {T : ker a intersect ker b = 0},
    C = {T in D : a(V)+b(V)=W}.

Both are full subcategories of Mod kK, closed under extensions and arbitrary
direct sums. They carry the exact structures inherited from Mod kK.
D excludes direct summands isomorphic to the simple injective S_+=(k,0).
C excludes direct summands isomorphic to either simple. Zero belongs to both.

The constructions underlying Bongartz's representation embedding can be
chosen to give a k-linear exact functor

    F:D -> Mod A

which preserves arbitrary direct sums and filtered colimits, preserves
indecomposability, and reflects isomorphism classes of **all** objects of D.
Every infinite dimension is preserved. This is the large-category analogue
of the domain rep' K in Bongartz's finite-dimensional theorem, not an
embedding of the whole of Mod kK.

There is, moreover, an integer n_A>=1 such that on C there are surjections

    rho_(T,U): Hom_A(F(T),F(U)) -> Hom_K(T,U)

compatible with addition, identities and composition, with splitting given
by F. The kernels form an ideal whose n_A-th power is zero. In particular,

    End_A(F(T)) / ker rho_(T,T) = End_K(T),
    (ker rho_(T,T))^n_A = 0.                         (0.1)

Neither End_K(T)=k nor locality of End_K(T) is required.
Every infinite-dimensional indecomposable K-module belongs to C.
Applying (0.1) to the existing large Kronecker bricks recovers Claim 1's
prescribed dimensions and uniform radical bound.

The new ingredient is elementary: endomorphisms of T in C are determined
by their map at either vertex. This replaces the scalar-diagonal assumption
in the previous zero-column proof. Sections 5 and 6 below address the
separate issue of simple summands; reflecting only isomorphisms between
indecomposables would not suffice for the assertion above.

This is not a theorem about arbitrary representation embeddings. The
unrestricted exact-functor formulation of Iovanov's question has a negative
answer without a direct-limit hypothesis; see Section 9. No novelty claim
is made for either result, and no manuscript change is authorized by this note.

## 1. Two vertex maps detect a Kronecker morphism

For T,U in C let (g,h):T -> U be a morphism. If g=0, then
h a=h b=0; since a(V)+b(V)=W, we get h=0. If h=0, then
a_U g=b_U g=0; since U has zero joint kernel, we get g=0.
Thus either component determines the whole morphism. In particular both
vertex maps End_K(T) -> End_k(V), End_K(T) -> End_k(W) are injective
for nonzero T in C. The same applies to T direct-sum U.

The condition defining D is equivalent to exclusion of S_+: choose a vector
space complement to ker a intersect ker b in V to split that kernel as a
direct summand of T. Similarly choose a complement to a(V)+b(V) in W.
It follows that every T in D admits a decomposition

    T = T_0 direct-sum S_-^(I),     T_0 in C,       (1.1)

where S_-=(0,k) is the simple projective, and I is a set. This choice need
not be natural. Every infinite-dimensional indecomposable belongs to C,
because a nonzero simple summand in an indecomposable would be the whole
module. Also

    Hom_K(T_0,S_-^(I))=0.                           (1.2)

For completeness C is extension-closed. Zero joint kernel passes to an
extension by checking first the quotient and then the submodule. For the
generation condition, express a target vector in the quotient using the
two arrows, lift its source vectors, and express the remaining vector in
the submodule using its two arrows. D is extension-closed by the first
argument. Filtered colimits preserve both conditions because filtered
colimits of vector spaces are exact.

Every object of D is a filtered union of finite-dimensional subobjects
in D: choose finite source and target subspaces containing any specified
finite data and include the two arrow images in the target subspace.
The joint-kernel condition is inherited. For an object of C, the finite
subobjects (V_0,a(V_0)+b(V_0);a,b), as V_0 ranges over finite-dimensional
subspaces, belong to C and have union T. Thus a filtered-colimit-preserving
extension is determined by its finite-dimensional restriction. The functors
below are the direct-limit extensions of the chosen finite constructions.

## 2. A zero-column lemma with an arbitrary diagonal algebra

Let S be a nonempty finite set partitioned into fibres S_q, and let V_i
be nonzero vector spaces. Let E be a unital subalgebra of
End_k(direct-sum_i V_i) preserving every fibre sum. Let delta be extraction
of the block diagonal. Assume

1. delta(E) is contained in E;
2. for R=delta(E), every coordinate map R -> End_k(V_i) is injective;
3. N=ker delta is spanned by matrices with at most one potentially nonzero
   block in each row and column and with a zero block column.

Then R is a unital subalgebra, delta:E -> R is a split algebra surjection,
N is an ideal, and

    N^m=0,              m=max_q |S_q|.             (2.1)

Proof. Products of the sparse spanning matrices remain sparse. Any nonempty
product P has a zero column inherited from its rightmost factor. Since
delta(P) belongs to R and has a zero coordinate, assumption 2 gives
delta(P)=0. This holds for every nonempty product of spanning matrices.

In particular N^2 is contained in N. For r in R,
delta(rf)=r delta(f) and delta(fr)=delta(f)r, so RN and NR are contained
in N. As E=R direct-sum N, N is a two-sided ideal and delta is multiplicative.

If a product of m sparse spanning matrices had a nonzero block, its unique
contributing block chain would visit m+1 indices in one fibre. Some index
would repeat. The intervening consecutive subproduct would then have a
nonzero diagonal block, contrary to the preceding paragraph. Expanding
linear combinations proves (2.1).

Consequently E has no nontrivial idempotents if and only if R has none:
one direction uses the inclusion R -> E; in the other, an idempotent maps
to 0 or 1 in R, and a nilpotent ideal contains no nonzero idempotent.
Also J(E) is the inverse image of J(R). If J(R)^s=0, then J(E)^(ms)=0.
In the special case R=k, N=J(E) and this is exactly the previous scalar
zero-column lemma. No finiteness, locality or algebraicity hypothesis on
the endomorphisms in R was used.

## 3. Coverings and primitive cycles

### 3.1. Finite-support covering transport

Let pi:Rcal -> Bcal be a Galois covering of locally bounded k-categories
with torsion-free group G. Let X have finite nonempty support S. Suppose
every evaluation map

    End_Rcal(X) -> End_k(X(x)),       x in S,       (3.1)

is injective. Then block-diagonal extraction gives a split surjection

    End_Bcal(pi_*X) -> End_Rcal(X)

with kernel of m-th power zero, where m is the largest support fibre.

Indeed the block equations give the finite decomposition E=direct-sum_g E_g,
where E_g has blocks from X(x) to X(gx), and E_1=End_Rcal(X) is exactly
the diagonal algebra. This decomposition and its verification do not use
brickness: see frozen proof v2's covering calculation, or the live source
Theorem labelled thm:pushdown. Each homogeneous component is sparse.
For g!=1, a full set of source columns would imply gS=S. Finiteness,
freeness on objects and torsion-freeness exclude this. Hence each such
component has a zero column, and Section 2 applies using (3.1).

The same block calculation applies to Hom spaces between two finite-support
modules: retaining one translation degree preserves the morphism equations.
The diagonal part is precisely the space of morphisms upstairs.

### 3.2. Primitive-cycle transport

Let p:Dcycle -> Q be the cycle associated with a primitive cyclically
reduced closed walk, with the cycle having a source. Let X have nonzero
space at every cycle vertex and suppose every evaluation
End_Dcycle(X) -> End_k(X(i)) is injective. Then

    End_Q(p_*X) -> End_Dcycle(X)

is likewise a split surjection with kernel of m-th power zero, where m
is the largest fibre of p.

Use the full matching quiver Dcycle times_Q Dcycle, independently of any
zero arrow maps in X. Its diagonal component gives End_Dcycle(X).
Every other component has injective coordinate projections and omits a
vertex in its second projection. These are purely combinatorial facts
proved in frozen proof v2 and in the live lemma labelled
lem:matching-components. Briefly, a full projection would give a spanning
path in both cycles and hence a rotation or reflection; a reflection is
incompatible with arrow orientation, while a nonidentity rotation forces
a proper power of the word. The two-vertex case has isolated off-diagonal
components. None of these facts depends on End(X) or on nonzero arrow maps.

The morphism equations separate by matching component, with at most one
term on each side of a block equation. Thus the off-diagonal components
are sparse and have zero columns. Section 2 applies. This separation also
works for rectangular Hom spaces and when one representation has zero
spaces. Only the application of the injectivity condition requires the
specified nonzero support.

The no-relation condition on the walk ensures that p_*X satisfies the
monomial algebra's relations for every X: a nonzero path block would
require a directed lift of that relation along the cycle. This is the
same relation check as in frozen proof v2 and does not depend on dimensions.

## 4. The two-extension construction on C

Take the disjoint finite bricks P,Q' of Claim 10. Its functor L has

    L(T)(i) = Q'(i) tensor W direct-sum P(i) tensor V,

and is fully faithful and exact on arbitrary Kronecker modules.
Let S=supp(P) union supp(Q'). If T is nonzero in C, both V and W are
nonzero and supp L(T)=S. At each i in S, the endomorphism induced by
(g,h) is either 1 tensor g or 1 tensor h. Section 1 therefore shows that
every vertex evaluation on End(L(T)) is injective. The finite nonzero
tensor factor does not change whether the other factor is zero.

For the tame concealed branch, extend L(T) by zero to the covering and
apply Section 3.1. For the cycle branch, take P simple at a source u and
Q' constant of dimension one on the path Dcycle minus {u}. Then L(T)
has V at u, W elsewhere, a,b on the two arrows out of u, and identities
elsewhere. Apply Section 3.2.

In either case write F for the resulting functor. For T,U in C, apply
the endomorphism result to T direct-sum U. Extracting its off-diagonal
object corner gives a surjection

    Hom(F(T),F(U)) -> Hom_K(T,U)

whose splitting is F. The extraction is the same vertex-diagonal operation
for every pair, so it is compatible with composition. Alternatively use
T direct-sum U direct-sum Z to check composition in one endomorphism algebra.
Taking the direct sum of any finite list of objects proves that the kernels
form an ideal with the same uniform bound m on products of composable maps.

It follows that F preserves indecomposability on C and reflects isomorphisms
between arbitrary objects of C. For the latter, apply rho to an isomorphism
and its inverse. No Krull-Schmidt decomposition of an infinite module is
being assumed.

The functors L, extension by zero and fibre sums preserve short exact
sequences, arbitrary direct sums and filtered colimits. They also preserve
infinite total dimension: the spaces are fixed nonzero finite multiples of
V and W before the fibre sums.

## 5. Maps through the omitted simple part

To pass from C to D, put S_-= (0,k), P_*=F(S_-). In both distributive
constructions P_* is nonzero and finite-dimensional. It is indecomposable.
In the covering branch this follows by applying the existing finite-support
brick transport to Q', whose endomorphism algebra is k. In the cycle branch
Q' is the identity representation of the remaining finite path; the finite
tree winding theorem (Claim 2 with n=1) applies. This includes the path
consisting of a single vertex.

For T_0 in C nonzero put X=F(T_0) and N_X=ker rho_(T_0,T_0). We prove

    X --u--> P_*^(I) --v--> X   implies   vu in N_X   (5.1)

for every set I and arbitrary A-module morphisms u,v.
This will permit cancellation without assuming End(X) local.

In the covering case, use F(S_-^(I))=P_*^(I). Upstairs this module is
Q' tensor k^(I), whose support U=supp(Q') is a proper subset of
S=supp(P) union supp(Q') (if I is empty the assertion is immediate).
Decompose u by translation degree. A homogeneous piece has blocks
from a source x in S to at most one target gx in U. Since |U|<|S|,
it has a zero source column. The composite of this piece with v is
an endomorphism of X with a zero column. Its diagonal belongs to
End(L(T_0)); evaluation at that column is zero, so Section 1 and
Section 4 force the entire diagonal to be zero. Summing the finitely
many degrees proves (5.1). There are finitely many degrees even when
I is infinite, since all supports lie in fixed finite sets.

In the cycle case, decompose u by components of the full matching quiver.
Its diagonal component is a morphism L(T_0) -> L(S_-^(I)), and is zero
by full faithfulness of L and (1.2). Every off-diagonal component has
a zero source column by primitivity. Composing each with v and applying
injectivity of vertex evaluation proves (5.1) as before. Possible zero
maps a or b cause no problem: the component decomposition used the full
cycle and its labels, not deletion of zero arrow maps.

In particular every endomorphism of X that factors through P_*^(I) lies
in the fixed nilpotent ideal N_X, and hence in J(End(X)).

## 6. Reflection of all isomorphism classes on D

Take decompositions T=T_0 direct-sum S_-^(I) and
U=U_0 direct-sum S_-^(J) as in (1.1), and write X=F(T_0), Y=F(U_0).
Suppose there is an isomorphism

    f: X direct-sum P_*^(I) -> Y direct-sum P_*^(J)

with inverse f'. Write their blocks as

    f  = [a b; c d],       f' = [a' b'; c' d'].

The two diagonal equations are

    a'a = 1_X - b'c,       aa' = 1_Y - bc'.          (6.1)

By (5.1), b'c lies in N_X and bc' lies in N_Y. Thus both right-hand
sides are units, and a has both a left and a right inverse; these agree.
Consequently a:X -> Y is an isomorphism. Reflection on C gives T_0≅U_0.
If one of T_0,U_0 is zero, the same argument on the other says its identity
factors through copies of P_* and lies in a nilpotent ideal, forcing it
to be zero as well. Thus the zero cases are included.

Elementary block elimination using a now shows that
d-ca^(-1)b:P_*^(I) -> P_*^(J) is an isomorphism. Since P_* has positive
finite dimension, equality of these dimensions implies |I|=|J|, for finite
as well as infinite cardinals. Therefore T≅U.

Every indecomposable object of D is either a nonzero indecomposable of C
or S_-. Section 4 handles the first case and Section 5 the second. Hence
F preserves every indecomposable in D. It also reflects indecomposability,
because it is additive and sends every nonzero object to a nonzero object.
This proves both representation-embedding properties on the whole D,
not merely on its indecomposables.

## 7. Non-distributive algebras and the general target

The non-distributive construction already works on D. After taking the
socle-pair quotient C_0, it sends T to

    (C_0 e_y tensor W) /
       {s tensor a(v) + t tensor b(v) : v in V}.

The joint-kernel condition makes the relation map injective. The natural
map on tops recovers the Kronecker morphism, giving split surjections on
all Hom spaces in D with kernel consisting of maps into the module
radical. Any L such maps compose to zero when (rad C_0)^L=0.
This is the complete arbitrary-dimensional statement of Claim 3; see the
2026-09-10 intrinsic-relation note. It immediately gives preservation of
indecomposability and reflection of isomorphisms on all D.

Exactness follows by applying the snake lemma to the injective relation
maps in a short exact sequence in D. Tensor products and cokernels commute
with sums and filtered colimits. For infinite T in D, joint injectivity
gives dim V <= 2 dim W, so dim T=dim W. The top of the constructed module
has dimension dim W and the ambient projective tensor has the same infinite
dimension. Thus infinite dimension is preserved.

For a general A, first pass to a basic algebra and a connected minimal
representation-infinite quotient as in frozen proof v2. The same structural
alternatives supply the non-distributive socle pair, the tame concealed
subcategory of a torsion-free covering, or the primitive cycle. Sections
3--6 prove the desired properties for each distributive construction.
Inflation along a quotient preserves Hom spaces exactly. Morita equivalence
does so as well, and both operations preserve exactness, sums, filtered
colimits and infinite dimension. Composing gives the functor stated in
Section 0. The bounds in (0.1) depend on the fixed finite algebra or finite
support, never on T.

## 8. Source and proof dependencies; effect on the paper

The finite source is Klaus Bongartz, *Representation embeddings and the
second Brauer--Thrall conjecture*, arXiv:1611.02017v5 (2023), local
`references/items/arxiv/1611.02017v5/source/arxiv-source.tex`:

- lines 749--761, Theorem 6: the finite-dimensional rep' K embedding;
- lines 193--244: the socle-quotient construction and its finite proof;
- lines 797--826, Lemma 4: the finite pair of bricks;
- lines 845--905, Theorem 7 and proof: covering and cycle constructions.

The general structural alternatives and their source qualifications remain
those of [frozen proof v2](2026-09-12-103822-frozen-mathematical-proof-v2.md).
This note neither removes nor strengthens the imported covering/classification
theorems. Duality is applied only to the finite pair and extension classes,
as in Claim 10; no infinite double dual is substituted into the construction.

The needed arbitrary-dimensional two-extension calculation is
[Claim 10's proof](2026-09-11-090545-two-disjoint-bricks-replace-extension-of-functors.md).
The non-distributive calculation is
[Claim 3's intrinsic proof](2026-09-10-202439-recover-kronecker-relations-without-lifting.md).
The finite path case for P_* uses
[the tree winding proof](2026-09-10-212526-finite-matching-diagrams-and-tree-winding.md).
The full primitive matching geometry is recorded in frozen proof v2 and
[the zero-column simplification](2026-09-11-091518-the-full-proof-needs-only-zero-column-transport.md).

This is an affirmative extension result for the specified Bongartz-type
constructions. It is not a universal theorem extending every finite
representation embedding, nor an embedding from all of Mod kK. The
excluded simple injective remains excluded. On C the stronger nilpotent
Hom-ideal statement is proved; it is not asserted on the whole D.

The main large-indecomposable theorem can now be stated as a corollary of a
large Kronecker representation-embedding theorem with (0.1). This improves
the mathematical organization and the strength of the result. It does not
by itself remove the three structural cases or their geometry. The new
matrix lemma is essentially the same length as the scalar lemma, whereas
Sections 5--6 add an argument if reflection for all objects of D is included.
Thus a substantially shorter manuscript has not yet been demonstrated.

A concrete test outside the previous locality hypotheses is
T=(k[t],k[t];1,t). Both conditions defining C hold. Its endomorphisms
are multiplications by polynomials, so End_K(T)=k[t], a nonlocal ring
with no nontrivial idempotents. The present theorem gives an indecomposable
F(T) of countably infinite dimension with End_A(F(T))/N=k[t] and N^n_A=0.
Its endomorphism ring is necessarily nonlocal. This illustrates that the
new result is not merely the earlier local-endomorphism extension with
a different bound.

Writer checks in this session covered: arbitrary, nonlocal endomorphism
algebras; source and target evaluation separately; rectangular Hom spaces;
uniformity of the ideal bound on sums of objects; infinite simple
multiplicities; cancellation without Krull-Schmidt; both zero-complement
cases; vanishing Kronecker arrow maps; the two-vertex cycle; and the
orientation reversal of the finite concealed pair. These are agent checks,
not independent review. No computation or proof audit by another agent
was run.

## 9. Why exactness alone cannot answer the unrestricted question positively

The displayed question in M. C. Iovanov, *On the infinite tame-wild
dichotomy conjecture and related problemns*, arXiv:1803.00173v2, local
`references/items/arxiv/1803.00173v2/source/arxiv-source.tex` lines 790--795,
asks whether an exact functor on all comodules is a representation embedding
if its restriction to finite-dimensional comodules is one. The following
refutes that formulation when no direct-limit condition is imposed.

For a finite-dimensional algebra A, let M*=Hom_k(M,k), and let
ev_M:M -> M** be evaluation, an injective natural A-homomorphism. Define

    Q(M)=coker(ev_M),          H(M)=M direct-sum Q(M).

Double dualization is an exact covariant k-linear functor: vector-space
duality is exact and reverses the module side twice. For any short exact
sequence the diagram of evaluation maps has exact rows and injective
vertical maps. The snake lemma makes its sequence of cokernels exact.
Thus Q and H are exact. On finite-dimensional modules H is naturally
the identity.

For every infinite-dimensional vector space M, evaluation is not onto.
To see this without a cardinal-dimension formula, first take a countably
infinite-dimensional space U. Its dual is k^N; choose a nonzero linear
functional on k^N/k^(N) and pull it back to k^N. It vanishes on all
finitely supported sequences but is nonzero, so it cannot be evaluation
at a vector of U (such evaluation is a finite coordinate combination).
Every infinite-dimensional M contains U as a vector-space direct summand.
The finite direct-sum decomposition M=U direct-sum U' and its double dual
then show that ev_M is not onto either. Hence Q(M)!=0.

Take A=kK and M=(k(t),k(t);1,t). Its endomorphisms are the k[t]-linear
endomorphisms of k(t), precisely multiplications by elements of k(t):
commutation with every nonzero polynomial implies commutation with its
inverse. Thus M is infinite-dimensional and indecomposable, while H(M)
is decomposable. Using the finite dual coalgebra A* expresses this as an
example between full comodule categories, with the appropriate module side.

H does not preserve filtered colimits. Indeed every A-module is the
filtered union of its finite-dimensional submodules. The canonical
comparison from the colimit of their H-images is the inclusion
M -> M direct-sum Q(M), which is not onto for infinite-dimensional M.
This counterexample therefore
does not address the tensor/direct-limit-preserving version, and it does
not obstruct Sections 1--7. Its purpose is to keep the two formulations
separate, correcting the earlier discussion's unqualified open-status
language. No priority or novelty assertion is intended.

## Canonical implications

Strengthen Claim 1 by the existence of F:D -> Mod A and the nilpotent
Hom-ideal statement on C; retain the prescribed-dimension conclusion as
its consequence. Add the general finite-support transport with injective
vertex evaluations as an independently reusable claim. Claims 2, 3 and 10
remain useful in their different scopes. The frozen proof v2 and manuscript
r17b remain unchanged. A separate independent mathematical audit is needed
before treating this stronger proof as checked by anyone other than its author.
