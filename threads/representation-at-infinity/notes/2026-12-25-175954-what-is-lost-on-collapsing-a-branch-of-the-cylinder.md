# What is lost on collapsing a branch of the cylinder?

Date: 2026-12-25T17:59:54+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

There is a tempting construction of an ARC counterexample.
Use just a circle at each end and the two branches in
the middle. Use opposite projections, without the two
cones in [the double mapping cylinder](../../auslander-reiten-counterexample/notes/2026-12-25-171449-a-double-mapping-cylinder-and-two-complementary-constant-diagrams.md).
Put the constant module on the entire diagram. The map
on first extensions is still the two-by-two identity.
The resulting module Z has **no positive self-extensions**,
and has bounded Ext to the regular module.

This construction fails. In the hereditary example every
syzygy from the second on has **two independent first
self-extensions**. In fact the algebra satisfies ARC.
We give two structural reasons.

1. In any finite triangular diagram with exact connecting
   functors the growth of all resolutions is already
   controlled by the diagonal algebras. For example one
   cannot get an ARC counterexample by assembling any
   number of twisted complexes over algebras of finite
   global dimension in this way. We give the precise
   rule for minimal resolutions below.
2. On the part of a resolution arbitrarily far from
   its beginning, certain arrows can be removed from
   the algebra completely, **even when the image of a
   projective has infinite projective dimension**.
   The module has to be changed at the same time.
   This explains exactly where the two extensions occur,
   and also applies to the growing input over finite
   fields where the first reason would not suffice.

Use finite left modules over finite-dimensional algebras
over any field k. The results cited from this repository
have status proved/agent.

## 1. The growth of all resolutions in a triangular diagram

Write A in lower triangular blocks with diagonal A_i,
i=1,…,s, and denote the block idempotents by e_i. Put

    A_{ji}=e_j A e_i,           D=∏ A_i.

The multiplication on the strict blocks can have
arbitrary relations. Suppose that each A_{ji} has
finite projective dimension on the **right** over A_i.
Let b be the maximum of these dimensions including
the diagonal, and take c=(s−1)(b+1).

This includes any diagram in which each connecting
functor A_{ji}⊗_{A_i}− is exact. For example it may
be tensoring with an arbitrary module in a new
coordinate, taking a vertex space, forgetting some
coordinates, or a composite of such operations.

**The rule for minimal resolutions.** If P is a
minimal resolution over A of a finite module U,
apply D⊗_A− to each term, keeping the indices.
From position c on this is a minimal resolution
over D of a finite D-module, starting with its
cover in position c. At **every** position there
are precisely the same projective multiplicities,
with the corresponding labels. In the other
direction every minimal resolution over one A_i,
from position b on, occurs with its multiplicities
unchanged in a resolution over A, starting at
position zero there.

Here are the details. The strictly triangular ideal
is nilpotent, and A has radical equal to the inverse
image of rad D. Thus applying D⊗_A− to a projective
complex preserves minimality and all multiplicities.
The only question is where the resulting complex
becomes exact.

The projective dimension of D over A on the right
is at most c. Indeed, project e_j A onto its diagonal
block. The kernel has a filtration by the positions
i<j, starting from the leftmost column and successively
including the next column. The subquotients are
A_{ji} inflated from A_i. Inductively the inflated
right A_i has projective dimension at most
(i−1)(b+1) over A. Resolving those blocks over A_i
therefore gives bound b+(i−1)(b+1), and the result
follows by the kernel sequence. The higher Tor
vanishing proves the first assertion, taking the
cokernel of the differential into position c.

Conversely induce the resolution of a given A_i-module
V by A e_i⊗_{A_i}−. All its terms are projective and
its differentials are radical, since the diagonal acts
by the given maps between the corresponding projectives.
By hypothesis it is exact at all positions >b. Take
the cokernel at b as before. This proves the converse.
In particular a sum of such cokernels realizes the
tails from all blocks at once.

The finiteness condition in this proof is exact.
If D on the right has finite projective dimension
over A then all A_{ji} have finite right projective
dimension over A_i. To see this use induction on j.
The kernel of e_j A→A_j is perfect and supported
strictly before j, so its projective resolution
uses just the earlier right projectives. Restricting
such projectives to the i-th component gives modules
of finite projective dimension by induction. Apply
this to the finite resolution of the kernel.
Alternatively, if discarding all strict blocks sends
each projective resolution to a complex exact far
enough out, test the finite list of left simples.
The higher Tor vanishings against these simples
imply finite projective dimension of D on the right
by a minimal resolution.

### Consequences

In particular a polynomial or exponential upper
bound, up to constants depending on the module and
bounded shifts of the index, applies to all Betti
numbers over A exactly when it does over every A_i.
This includes boundedness. Dimensions of the
syzygies are then bounded as well, since they are
quotients of the corresponding projectives.

If all diagonal blocks have bounded Betti numbers
for every module, A satisfies ARC. Indeed the
[rigidity and growth argument](../../auslander-reiten-counterexample/notes/2026-12-08-165907-geometric-rigidity-bounds-the-number-of-small-syzygies-of-an-auslander-reiten-witness-over-any-field.md)
shows that the dimensions of the syzygies of a
counterexample must tend to infinity. In brief, its
syzygies remain rigid and stably distinct even over
an algebraic closure by shifting and the regular Ext
vanishing. In each fixed dimension there are only
finitely many rigid modules there, by their open
orbits.

For example take each diagonal block to be a twisted
differential on C for some algebra C of finite global
dimension, allowing a cyclic list of layers. A module
is a C-module U with d:σU→U and d σ(d)=0, with σ an
exact symmetry. For layers use the product of copies
of C with a cyclic permutation and the final twist.
A high syzygy is projective over C, by restricting
the resolution. From then on the free surjection
on (U,d) has kernel (σU,−σd) by the graph of −d.
It gives a resolution by induced projectives. The
multiplicities stay bounded since σ permutes the
indecomposable projectives. The minimal resolution
has the same bound. So the conclusion applies also
to arbitrary triangular combinations of these
algebras with right-perfect connecting blocks.

This shows why the tensor product in the successful
construction has a different role from putting more
copies into a directed diagram. For a pair of modules
with bounded positive Betti numbers bounded away
from zero, a tensor product resolution already has
linearly growing multiplicities. The diagram of the
unsuccessful construction uses only single copies
and vector spaces on its diagonal.


## 2. Removing arrows in the singularity category

Use the same A. Let A→B be a quotient with identical
diagonal blocks, and let K_{ji} be the kernel on the
block from i to j. In addition to the finite right
dimensions in §1, suppose for each finite A_i-module
V and its projective resolution P that

    K_{ji} ⊗_{A_i} P is homotopy equivalent over A_j
    to a bounded complex of modules.                                     (1)

The modules in the bounded complex need not be
projective. This condition holds in particular for
sums of bimodules

    L ⊗ₖ N,              L a left A_j-module,
                          N a right A_i-module of finite pd.              (2)

Indeed N⊗_{A_i} P splits over k into bounded homology
and contractible pairs. The same argument applies
to a functor factoring by tensor products through
a finite-global-dimension algebra, with the first
tensor bimodule of finite right pd and projective
over that intermediate algebra on the left. In that
case its value on P is a bounded-above complex of
projectives with bounded cohomology over the
intermediate algebra, so is homotopy equivalent to
a bounded projective complex there.

**Deletion theorem.** Derived extension of scalars
along A→B gives an equivalence of the enhanced
singularity categories. On ordinary modules the
operation must be performed on a resolution, even
when all the connecting functors are exact.

For comparison [Qin, Theorem I](https://arxiv.org/abs/2303.14091v1)
gives a splitting for a two-block algebra over
an Artin base when the connecting bimodule is
semisimple on the left and projective on the right
(arxiv-source.tex, lines 151–155 and 427–454).
In the present finite-dimensional setting that
hypothesis implies (1) by splitting the complex
of semisimple modules. Formula (2) allows arbitrary
L. The statement here also keeps some arrows while
removing others.

### Proof

Condition (1) implies finite right projective
dimension for each kernel block, by testing on the
finitely many simples. Thus the blocks of B have
finite right dimensions too. Also B has finite right
projective dimension over A by the column filtration
and §1. Consequently B⊗_A− on bounded-above projective
complexes with bounded cohomology takes values in the
same class over B.

Recall [the model by maps on tails](2026-12-24-062320-quasi-functors-to-a-singularity-category-are-represented-by-bimodules.md#1-maps-on-tails-of-projective-resolutions).
For two such complexes use the ordinary Hom complex,
with products along each diagonal, modulo the maps
having only finitely many nonzero components in each
degree. Write Q for this quotient Hom complex, including
when a target complex is not projective. With both
arguments projective it computes the graded maps
in the singularity category. The differential and
composition descend to the quotients. Extension of
scalars therefore gives the functor in the statement.

Induce projective resolutions P,R of arbitrary finite
modules at i,j respectively. These induced complexes
have bounded cohomology by hypothesis, and they go
to the corresponding induced complexes over B.
The comparison of Q from the j induction to the i
induction becomes the map

    Q_{A_j}(R, A_{ji} ⊗_{A_i} P)
         → Q_{A_j}(R, B_{ji} ⊗_{A_i} P).

This is just adjunction in each component. It is onto
with kernel Q_{A_j}(R, K_{ji}⊗_{A_i} P), by projectivity
of the terms on both sides and exactness of products
and sums over k. That kernel is acyclic by (1), since
a homotopy equivalence of targets still acts on Q,
and all maps to a bounded target have finite support
in each degree.

The induced complexes generate on both sides, using
finite triangles. Indeed induction from i has the
given module at i and its remaining cohomology is
strictly later. Project to the given module supported
just at i and induct downwards from the last block,
using truncations and the filtration by blocks of
each module. Thus the comparison is a quasi-isomorphism
on all mapping complexes. The image on the homotopy
categories contains the generators and is closed
under triangles by full faithfulness, proving the
equivalence.

## 3. A formula for arbitrary diagrams of copies of M

Let R be any finite-dimensional algebra with a module
M and an idempotent e such that eM=k, fixing the
identification. Use a finite directed category 𝒞,
meaning that nonidentity arrows strictly increase a
fixed order on the objects. Mark each arrow 1 or 0,
multiplicatively under composition and with identities
marked 1. For instance use a poset with some of its
comparisons marked 0. Denote by 𝒟 the subcategory
of arrows marked 1.

At each vertex put an R-module. For an arrow i→j
take an R-map to the j-th module from the result
of applying to the i-th module

    mark 1        U ↦ U,
    mark 0        U ↦ M ⊗ₖ eU.

Impose composition, using eM=k on repeated applications.
These rules are associative because all ways of removing
the intermediate line factors agree. They define a
finite-dimensional algebra A with diagonal blocks R
and strict blocks sums of R and M⊗ₖ eR, according to
the parallel arrows. The latter summands form an
ideal by multiplicativity. By §2 there is a singular
equivalence with

    B=R ⊗ₖ k𝒟.

Let π:k𝒞→k𝒟 send each arrow of mark 0 to zero.
For any diagram V of vector spaces let M(V) put
M⊗V_i at i, with the given maps on the V factor.
Use the canonical identifications on M. The same
notation works for bounded complexes of diagrams.
Write π_! V=k𝒟⊗ᴸ_{k𝒞} V. Then

    B⊗ᴸ_A M(V) ≃ M ⊠ π_! V.                                             (3)

Indeed M(−) is exact and takes the vertex projective
at i to A e_i⊗_R M. These objects have no higher Tor
against B, since both A e_i and B e_i are projective
on the right over R. After taking B⊗_A−, their maps
are just the maps of vertex projectives on applying
π, tensored with M. The assertion follows on a finite
projective resolution over k𝒞, available by the
directed order.

Consequently for bounded complexes V,W we have a
natural calculation compatible with products,

    H*Q_A(M(V),M(W)) ≃ H*Q_R(M,M) ⊗ₖ [π_!V,π_!W]_{k𝒟}.                 (4)

Here brackets are all derived maps and total degrees
add. Indeed use the exterior tensor of a resolution
of M and bounded projective representatives over k𝒟
in (3). In Hom the latter positions have finite range.
Thus tensoring with their Hom complex commutes with
both the products and the sums in Q. Take cohomology
over the field.

For example if M has a nonzero singular first
self-extension, it survives in M(V) whenever π_!V
is nonzero, by tensoring with the identity. Every
nonzero bounded complex V in the derived category
has this property. Indeed π takes a minimal bounded
complex of projectives to one still minimal and with
every label unchanged. A nonzero such complex cannot
be acyclic. If M(V) is a module with bounded regular
Ext, all sufficiently high syzygies therefore have
a first self-extension. As in [the shift calculation](../../auslander-reiten-counterexample/notes/2026-12-25-171449-a-double-mapping-cylinder-and-two-complementary-constant-diagrams.md#5-the-single-comparison)
Q is unchanged by shifting both variables, and for
a module with zero positive regular Ext the positive
ordinary groups agree with its positive Q groups.
In fact the finite-component subcomplex has no
positive cohomology by taking finite truncations of
the target resolution followed by their union.
This proof applies to cases such as [the growing
Kronecker pair](../../auslander-reiten-counterexample/notes/2026-12-25-174132-multiplication-of-binary-forms-gives-the-ordinary-algebra-over-every-field.md#the-ordinary-algebra-at-the-bottom)
where §1 does not imply bounded resolutions.


## 4. The calculation with no boundary factor

Use a module M with a line eM=k and, for some h≥0,

    [M,M]=k in degrees 0,1 only,        Ext^{>h}_R(M,R)=0,
    HⁱQ_R(M,M)=Extⁱ_R(M,M) for i>0 via the natural map.                  (5)

For instance the last assertion follows from
top (RHom_R(M,R)⊗ᴸ_R M)≤0 by the finite-component
subcomplex. Both the hereditary and growing inputs
of [the cylinder theorem](../../auslander-reiten-counterexample/notes/2026-12-25-171449-a-double-mapping-cylinder-and-two-complementary-constant-diagrams.md#2-algebraic-form-and-the-exact-test-for-the-maps)
satisfy this.

Use two copies of R with a common sink o and arrows
from the e spaces to o, obtaining W. Write

    P=(M,M,k),                  G₁ U=(U,M⊗eU,eU),
                                 G₂ U=(M⊗eU,U,eU),

with all structure maps on the marked spaces identities.
Take A with representations

    G₁ U → T ← G₂ V

where U,V are over R and T over W. Thus unlike
the full cylinder we have no factor consisting of
a product of cones or its boundary. Use Z with U=V=M,
T=P and identity arrows. Write J₁,J₂,J₀ for induction
from the ends and the middle, and K₁,K₂,K_o for
induction to W from the two branches and the sink.
These are exact and preserve projectives.

We claim

    [Z,Z]=k in degree zero only,       Ext^{>1+max(h,1)}_A(Z,A)=0,
    H*Q_A(Z,Z) = H*Q_R(M,M) × H*Q_R(M,M)                              (6)

with direct product of graded algebras on the second line. In particular
the positive self-extensions of Ωⁿ Z for n≥1+max(h,1)
are k² in degree one and zero in every higher degree.

There are exact sequences

    0 → K_o k → K₁ M ⊕ K₂ M → P → 0,
    0 → J₀ P → J₁ M ⊕ J₂ M → Z → 0.                                    (7)

Both start by inclusion with opposite signs and
end by addition on the overlap. By the first sequence
[P,P] has k in degree zero and k² in degree one,
read on the two branches.
Indeed the degree-zero map k²→k is subtraction
and higher groups at o vanish. On first extensions
the two actions are the two coordinate inclusions,
since the other branch factors through vector spaces.
Apply Hom(−,Z) to the second sequence. In degree zero
one gets subtraction, in degree one an invertible
two-by-two matrix and above it zero groups. This is
the first assertion of (6). Against projectives the
end tests stop at h. At J₀P the branch targets of
the restricted projectives are projective or sums of
copies of M, and the sink test stops at zero. Thus
the bound there is max(h,1) by the first sequence,
proving the regular bound.

To compute Q, give the algebra five blocks, the two
ends, two branches and the scalar o. Keep just the
two arrows going from an end to its own branch.
Kill the other two and all strict blocks ending
at o. This is a quotient with the same diagonal
and its kernel blocks have form (2), using also
k⊗eR to o. Indeed between an end and o the block
is exactly eR by the definition of G_i, with both
composites into o given by the prescribed identities.
The quotient B is the product of k and two copies
of R tensored with the path algebra of one arrow.

Apply B⊗ᴸ_A− to the second sequence of (7), resolving
its J₀P term by the first sequence. On every induced
term the operation gives ordinary induction at the
corresponding label over B as in §3. In the isolated
scalar factor one has k in degree −2. On each arrow
factor the result is the two-term complex in degrees
−1,0

    (0→M) → (M→M),

the natural inclusion up to sign. Indeed exactly
one end still reaches that branch, and the surviving
component of (7) is its identity. This computation
can also be made with the length-two resolution by
inductions in (7), since the terms are acyclic for
extension of scalars. Each arrow component therefore
gives (M→0), the tensor of M with the source simple.
That simple has just its scalar identity among all
derived self-maps. The isolated k is perfect. By §2
and the exterior tensor calculation of §3 we obtain
the product in (6).

More generally let each end keep a specified subset of
the branches. On every branch with just one end left
the same inclusion occurs. If both ends remain there,
the map from M is the signed diagonal to two copies,
and if neither remains the branch has a shifted M.
Thus the surviving object is M tensored with the
following complex over the retained bipartite quiver,

    ⊕_{branches j} P_j → P_{end 1} ⊕ P_{end 2},

with the signed arrows as entries. Here P_i denotes
a vertex projective, and again there is only a perfect
summand at o. This nonzero minimal complex always has
its identity. Hence a singular first extension of M
survives for **all** choices of branches.

With the two cones restored, every mixed test has
another tensor factor. In that factor the restriction
of a projective resolution to the boundary is still
projective termwise. Its finite-component comparison
has strictly negative top, or is zero, by [the corner
calculation](../../auslander-reiten-counterexample/notes/2026-12-25-171449-a-double-mapping-cylinder-and-two-complementary-constant-diagrams.md#3-the-two-factors-of-the-middle).
Consequently the maps which ignore a branch still see
the boundary in the singularity category. This is the
part that supplies the class in degree three and allows
the two independent products to kill both extensions.
The argument does not give a lower bound of three
tensor coordinates for all constructions of ARC
counterexamples.
