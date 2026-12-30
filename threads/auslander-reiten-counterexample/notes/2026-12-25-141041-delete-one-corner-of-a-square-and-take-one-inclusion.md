# Delete one corner of a square and take one inclusion

Date: 2026-12-25T14:10:41+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

We can do the join and the adjoining of a new injective
in one operation. Adjoin a sink to the algebra using M and take the
tensor square of the result. Delete the corner where
the two sinks meet. The degree-three class comes from
that corner. This works for any number of factors, and
also explains which rows of maps remain exact. The join
itself is the k-dual version of the [polyhedral products of
modules](2026-12-06-104747-polyhedral-products-of-modules-and-their-extension-groups.md#the-case-of-cones) (proved/agent).
We give a new use of the elementary calculation on this
side. Section 5 allows arbitrary triangulated spheres.

Here is a way to use the [exact rows](2026-12-25-135610-an-exact-row-of-maps-replaces-the-extra-copies-of-the-algebra.md)
with just **one module N and one exact endofunctor F** at
the last step. The last algebra is the algebra of arrows

    F(Y) → Z,

with both entries over the same algebra. The witness is
an inclusion. Its source Y and the cokernel of the inclusion
are two syzygies of N. This point of view separates a general
fact about an arrow from the particular way the join is used.

Use finite left modules over finite-dimensional algebras
over any field k. Brackets denote all Ext groups including
Hom, and h(N)≤t means Extⁱ(N,regular)=0 for i>t.
Syzygies can be taken on minimal resolutions.

## 1. When does a single inclusion suffice?

Let D be an algebra and F an exact k-linear endofunctor
of D-mod. Its arrow algebra Γ has D at both vertices,
with the bimodule F(D) in the lower left corner. Indeed
F is tensoring with this bimodule, by free presentations.
For U,V over D and an extension with class z,

    0 → F(V) → Z → U → 0,

take K over Γ to be the inclusion with source entry V.
Suppose that

    Extⁱ(V,D)=Extⁱ(U,D)=Extⁱ(U,F(D))=0                (i>0).           (1)

Then K has zero positive regular Ext. Also Ext^{>0}(K,K)=0
if and only if

    Extⁱ(U,U) ⊕ Extⁱ(V,V) → Ext^{i+1}(U,F(V)),
             (a,b) ↦ z a − F(b) z                                           (2)

is onto at i=0 and an isomorphism for i>0. We absorb the
possible sign in one column into b. If V is nonprojective
so is K.

Indeed let J V be the identity arrow on F(V) with source
entry V, and I U just U at the target. These inductions
are exact and preserve projectives by adjunction to
evaluation. They give an exact sequence

    0 → J V → K → I U → 0.

For either projective column I D or J D the tests are
exactly (1). Evaluation at the source preserves projectives.
For self-extensions we have

    [J V,I U]=0,    [I U,J V]=[U,F(V)],    [I U,I U]=[U,U],    [J V,J V]=[V,V].

For completeness take projective resolutions of the two
induced objects by induction. The horseshoe resolution
of K is their sum in each position, with a differential
having one off-diagonal component from the I part to
the J part. This component represents z under adjunction.
There are no maps at all in the opposite corner. Thus in
the complex of maps from the resolution to itself the
off-diagonal is a subcomplex, and the quotient is the
sum of the two diagonal complexes. The connecting map
in the resulting long exact sequence is (2). Indeed one
lifts a pair of diagonal maps by itself and takes its
graded commutator with the differential. On the J part
the map on target entries is F of the source map. This
also proves necessity. All complexes of maps here use
all components in a given degree. They compute ordinary
Ext by the projective resolution comparison theorem.

## 2. How to obtain the inclusion

Suppose that N over D has infinite projective dimension
and [N,N]=k·1 ⊕ k·x with |x|=a≥1. Suppose some d≥2
satisfies the following condition. In degrees ≥d the
space [N,F(N)] consists of

* one line k·z in degree d,
* the two independent classes z x and F(x) z in degree d+a.

No restriction is imposed below d. Let an integer n≥1 bound both
h(N) and the top degree of [N,F(D)]. For a projective
resolution P of N assume both of the following rows are
exact through position n−2 for every i, stopping at P₀.

    Extⁱ(N,P_•),              Extⁱ(N,F(P_•)).                            (3)

Take

    V=Ωⁿ N,                U=Ω^{n+d−1} N.

**Any nonsplit sequence** 0→F(V)→Z→U→0 gives a violation
of ARC by §1. There is a single line of extension classes.

In fact (1) holds by shifting at the source. For (2) we use
[the elementary splicing lemma](2026-12-25-135610-an-exact-row-of-maps-replaces-the-extra-copies-of-the-algebra.md#2-the-elementary-shifting-lemma).
Its proof uses only a long exact sequence at each step and
survives applying F to the resolution at the target. One
uses the second row in (3) and the bound on [N,F(D)] in
that case. Thus we have

    Extⁱ(N,N) ↠ Extⁱ(U,U), Extⁱ(V,V)                                      (i>0),
    Ext^{d+i}(N,F(N)) ≃ Ext^{1+i}(U,F(V))                                 (i≥0).

The first line denotes a surjection to each space separately.
The last identification uses d≥2. For example if δ_j denotes
the class of the first j steps of P, then α is transported to
α' in the second line by

    α' δ_{n+d−1} = F(δ_n) α.

The analogous equations for the diagonal groups show by
associativity that transport preserves the two actions.
The two independent images in degree d+a therefore also
prove that neither diagonal generator was lost. The unit
gives surjectivity in degree zero. This proves (2) for
the transported z and hence all its nonzero multiples.

## 3. Deleting a corner of a product

Let M be any nonzero R-module, O=[M,M] and O⁺=O/k·1,
the quotient as graded vector spaces. Adjoin a sink by M,

    B = ( R    0 ),       L=(M → M),          S=(0 → M).
        ( M*   k )

Here * is k-duality. A B-module Y is a map rY→M⊗ₖ Y_v
from an R-module to copies of M indexed by the vector
space at the sink v. For L and S that space is k. The
arrow for L is the identity. Thus L is the new injective
and S the new projective simple. Write Z⁰ for Z with zero
at v. Restriction r to R is exact and takes projectives
to projectives, so

    [L,L]=k,           [L,Z⁰]=[M,Z],         [L,S]^{i+1}=(O⁺)ⁱ.          (4)

Indeed L is the dual of the right projective at v. The
middle equality is adjunction, and 0→S→L→M⁰→0 gives the
last one since the map k→O takes 1 to 1. Also Hom(L,S)=0.

Use ⊠ for the external tensor product and take m≥2 copies.
Write T for the product of the injectives L, and P for
the product of the simples S. The corner w=(v,…,v) is a
sink. The exact endofunctor π kills the space at w, so

    0 → P⊗ₖ Y_w → Y → πY → 0                                           (5)

is exact for every module Y. In particular [T,T]=k and
[T,P] is the tensor of m copies of [L,S]. It starts in
degree ≥m, so [T,πT] has a single constant and

    Extⁱ(T,πT) = ((O⁺)^{⊗m})^{i+1−m}              (i>0).                (6)

This is the reduced join formula. In fact [T,πT] is
the ordinary self-Ext of the restriction of T to the
algebra with w removed, by adjunction as in (4).
For m=2 the remaining module has entries M⊠M, M, M.
The two arrows out of the first entry are identities
on M⊠M after adjunction. Equivalently the tensor power
B^{⊗m} is already the one-point coextension by this
restriction, since T is the injective at w.

### Rows after deletion

Let h(M)≤h and O be zero above a≥1. Put t=max(h,a+1).
For a projective resolution Q of M assume the rows

    ⋯ → Extⁱ_R(M,Q₁) → Extⁱ_R(M,Q₀) → 0

are exact through position p≥0 in all degrees. Then

    h(L)≤t,             h(T)≤mt,        top [T,π(B^{⊗m})]≤(m−1)t+h.

Here top means highest nonzero degree. Moreover for a
projective resolution D_• of T the rows

    Extⁱ(T,πD_•)

are again exact through position p in every degree.
We give the argument since it is useful for other
products.

If A is a B-projective, the sequence
S⊗A_v → A → (rA)⁰ gives short exact sequences

    0 → [L,S]⊗A_v → [L,A] → [M,rA] → 0.                               (7)

Indeed the module sequence is the pullback of
S→L→M⁰ tensored with A_v along the defining map of A.
The connecting map therefore uses composition with
rA→M⊗A_v. Every such composition on [M,rA] is zero.
Lift rA→M through the projective surjection Q₀→M. Every
class in [M,Q₀] comes from [M,Q₁] by row exactness at
zero. Its composite to M vanishes. This also proves
the bound for L, by (4).

Take a projective resolution A_• of L. The quotient in
(7) gives exact rows through position p since rA_• is
a projective resolution of M. Any two such resolutions
are homotopy equivalent, and taking a row respects the
homotopies. Tensor m copies of the resolution of L.
The test from T to the first map in (5) on any tensor
of projectives is the tensor of the injections in (7).
It is injective in each degree. Thus taking π amounts
on the rows to quotienting the tensor of the middle
terms in (7) by the tensor of the left terms.

The quotient has a filtration with tensor factors from
the left and right terms of (7), at least one from
the right. This follows by the usual filtration on a
tensor product of inclusions, or by replacing factors
one at a time. All the identifications are natural in
the projectives. Each piece therefore has an exact row
factor through position p, and the other chain complexes
are in nonnegative degrees. Tensoring over k preserves
this exactness, as does the long exact sequence of
homology along the filtration. The same description gives
the two remaining bounds by adding top degrees. This
proves the assertion.

Both (6) and the row argument allow different input
modules in the m factors, using their respective reduced
spaces and bounds.

## 4. The inclusion from three copies of M

Assume now dim eM=1 for some idempotent e, O=k·1⊕k·x,
|x|=a≥1 and h(M)≤h. Put

    d=2a+1,        t=max(h,a+1),        n=2t+h+1.

Assume the rows for M are exact through n−2, as for
the [original hereditary and graded inputs](2026-12-25-135610-an-exact-row-of-maps-replaces-the-extra-copies-of-the-algebra.md#5-direct-inputs).
Use the square m=2 in §3. Thus

    [T,πT]=k·1⊕k·c,             |c|=d.

Here 1 denotes the natural quotient. In the circle
case both copies of [L,S] are lines in degree two.
Their product has degree four, giving c in degree
three by (5).

### Two readings at one vertex

Let H be the ordinary arrow algebra of R-modules. Take

    E=(M→0),         ρ(Y→Z)=(Y ⊕ M⊗ₖ eY → (eR)*⊗ₖ eY).

The arrow uses evaluation y↦(u↦uy) in the first summand
and its negative on M in the second, identifying eM=k.
Then

    [E,E]=O,            [E,ρE]=O ×ₖ O.                                  (8)

Indeed mapping E to an arrow compares the two tests
from M by that arrow. The injective (eR)* gives just
k in degree zero, and both evaluations are onto this
line. Thus the pairs agree at the scalar and are otherwise
independent. For g the diagonal map in degree zero,

    g x=(x,x),                   ρ(x) g=(x,0).

One column records both copies. The other reads the
second copy in vector spaces, where extensions split.
The projection to the entries at the source detects
these products by the same calculation.

We have h(E)≤h+1 by tensoring with the source simple
of one arrow. Also the top of [E,ρH] is at most max(h,a)
by the two tests and injectivity at the target. The
ordinary rows of E against its resolution are exact
through position n−2, again by tensoring the resolution
of M with the resolution of the source simple.

### Use the two factors in opposite positions

Set

    D=B⊗B⊗H,                N=T⊠E,                 F=π⊠ρ.

Both endofunctors are exact. Their external product
acts on all D-modules by their bimodules, or equivalently
each formula can be applied retaining the commuting action
on the other factors. By (6) and (8) we have

    [N,N]=O,           [N,F(N)]=(k·1⊕k·c)⊗(O ×ₖ O).

The top of O ×ₖ O is a<d. Thus the two highest degrees
are exactly as in §2, with z=c⊠g. The regular bound
h(N)≤n follows by addition, and the bound for [N,F(D)]
is t+h+max(h,a)≤n.

The two rows in (3) use the same tensor resolution.
For the ordinary row, exactness follows from the **second**
factor E. For the row with F applied, exactness follows
from the **first** factor T after deletion. Indeed each
row is a direct sum of tensors of the component rows,
and tensor over k with a complex in nonnegative chain
degrees preserves exactness through the specified position.
This is the reason for using one common N at both vertices.

Finally M has infinite projective dimension as in
[the proof by splicing](2026-12-25-135610-an-exact-row-of-maps-replaces-the-extra-copies-of-the-algebra.md#applying-the-lemma). The
same holds for N by restriction to R, which takes
D-projectives to projectives and N to nonzero copies
of M. Indeed restriction here means forgetting B⊗B
and the arrow algebra of k, retaining just the R action.
This finishes the proof.

For a=1 the prescriptions become particularly simple.

    input                        V         U          inclusion over D
    hereditary or Kronecker     Ω⁵N       Ω⁷N           F(V) → Z
    graded self-injective       Ω⁶N       Ω⁸N           F(V) → Z

For fixed ends, all nonzero extension classes give
isomorphic inclusions because the classes form a line.
The field restrictions on these examples are used only
to construct M.

## 5. Which faces of a product may we keep?

We give a larger family to explain the role of the join.
Take a finite simplicial complex K with all m vertices
present, m≥2, of dimension s. Use m copies in §3. A block
of B^{⊗m} is indexed by the set of positions where we use
the sink v, taking the old algebra in the other positions.
Let π_K keep just the blocks indexed by faces of K. This
is the quotient by the submodule on the nonfaces, since
maps between blocks can only increase the index set.
Deleting just w as before uses the boundary of a simplex.

Let [M,M]=k·1⊕k·x with |x|=1 and keep the line, regular
bound h and exact rows of §4, now through n−2 for

    t=max(h,2),          n=mt+h+1,           d=m+s+1.

In §4 replace the square by this product and π by π_K.
Thus D=B^{⊗m}⊗H, N=T⊠E and F=π_K⊠ρ. The same prescription

    V=Ωⁿ N,             U=Ω^{n+d−1} N,             F(V) ↪ Z ↠ U

works whenever reduced simplicial cohomology over k satisfies

    H̃^s(K)=k,     H̃^{s−1}(K)=0,      H̃^s(K without j)=0 for each vertex j.       (9)

Here deletion means the induced subcomplex on all remaining
vertices. These are exactly the requirements for one top
class in degree d and a gap in degree d−1 in [T,π_K T].
They include **every triangulated sphere** with its given
triangulation. In fact the sphere has the first two groups.
Deleting a vertex gives a deformation retract of the sphere
minus that vertex by renormalizing the other barycentric
coordinates. This includes the zero-sphere. A polygon without
its interior gives d=m+2, for example.

### The two top degrees

Restriction to the faces preserves projectives since there
are no arrows from a nonface back into a face. Its right
adjoint extends by zero. Thus [T,π_K T] is the ordinary
self-Ext of the restriction. Dualize over k, reversing
the arrows. The T factors then become the new projectives
of one-point extensions by the duals of M. The additive
[cone formula](2026-12-06-104747-polyhedral-products-of-modules-and-their-extension-groups.md#the-case-of-cones)
(proved/agent) applies. Its reduced local factor is just
the line of degree one by duality. Consequently

    Extⁱ(T,π_K T) = ⨁_{I⊆[m]} H̃^{i−|I|−1}(K_I),

where K_I is induced on I. The empty index contributes k
in degree zero. No term occurs above d. In degree d only
the whole set contributes, giving the first group of (9).
In degree d−1 only the whole set and the single deletions
can contribute, giving the others. Thus after tensoring
with (8) we have precisely the two groups required in §2.
Every lower class may be retained. In particular we need
no product or formality statement about the cochains on K.

### Exactness through the same positions

For this part one may use arbitrary inputs as in the row
argument in §3. Assume K omits the full set, as it must
in (9). For a product Y of B-projectives we claim that
[T,π_K Y] has a functorial filtration with one quotient
for each face. Its factors in that quotient come from
(7), the left terms in sink positions and the right terms
in old positions.

To see this, first take a family of sets closed under
supersets. Its blocks in Y form a submodule. For a family
of all supersets of a single set J, mapping T into this
submodule gives a subspace of [T,Y] by (7), using the
left terms on J and the middle terms elsewhere. For any
family closed under supersets it gives the sum of these
subspaces. Indeed, split each inclusion in (7) as graded
vector spaces for this calculation. All the specified
subspaces are then sums of coordinate spaces indexed by
supersets. Induct on the number of sets in the family,
adjoining one minimal set together with its supersets.
The intersection of the two resulting submodules is the
submodule for the intersection of the families. Its
Ext image is exactly the intersection of the subspaces
by the coordinate description. Thus the long exact
sequence for the sum gives the claimed injection and sum
description. The splittings are only used to check exactness.

Apply this to the nonfaces and pass to the quotient.
Filtering by adjoining the remaining faces in decreasing
size gives the stated natural quotients. In each one,
at least one factor comes from an old position. As in
§3, on tensor resolutions it supplies exact rows through
the same positions. In particular

    top [T,π_K(B^{⊗m})] ≤ (m−1)t+h.

We again have h(N)≤n and the top of [N,F(D)] is at most
(m−1)t+h+max(h,1)≤n. The proof of §4 applies.

The rows work for every proper simplicial complex on
these vertices. The pattern of faces determines which
highest extension survives and how far away the next
one lies.

### Converse when taking sufficiently many syzygies

In fact for these inputs with exact rows in every position
one can decide precisely when this method works, allowing
the shift to vary. Keep K proper and put Aⁱ=Extⁱ(T,π_K T).
Choose n>mt+h+1. For any l≥2 take

    V=Ωⁿ N,             U=Ω^{n+l−1} N.

Among all extensions of U by F(V), there is an inclusion
violating ARC **if and only if**

    Aⁱ=0 for i>l,                 Aˡ=k,                 A^{l−1}=0.         (10)

When this holds exactly the nonsplit sequences work.
Thus l is forced. At l=m+s+1 this gives (9). For any l
the induced subcomplex formula decides (10).

For necessity, splicing at either diagonal gives
isomorphisms in all positive degrees now. The injectivity
proof of the splicing lemma works also for degree one
when the rows are exact everywhere. Moreover **every
endomorphism of U or V is scalar modulo maps through
projectives**. To see this, let j be its syzygy index.
The splicing map

    End(N) → Extʲ(N,Ωʲ N)

is onto. The surjectivity argument now starts at degree
zero, since j exceeds the regular bound and the rows
are exact also at positions with i−position=1. The class
of the identity is the spliced sequence. Mapping this
sequence to Ωʲ N shows that any endomorphism of Ωʲ N
differs from a scalar by a map extending over the
preceding projective, as asserted. Such a difference
acts by zero on the extension class, also on the F
side since Ext¹(U,F(projective))=0.

For an inclusion with no positive self-extension, (2)
in degree zero therefore forces the mixed group to have
dimension at most one. It has dimension exactly one
because a split sequence fails (2) in degree one.
In degree one the mixed target must have dimension two,
and all subsequent targets are zero. Transport as in §2
now says the top of A⊗(O ×ₖ O) is l+1, its dimension
there is two and its dimension at l is one. Since the
two dimensions of O ×ₖ O are 1,2, this is exactly (10).
Sufficiency follows from §2, using (8).
