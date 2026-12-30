# A tensor cube with a source and a sink

Date: 2026-12-25T15:36:39+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Here is a single ordinary construction. In the examples
coming from a quiver with one undirected cycle even the
injective below is the constant diagram, with the extra
differential zero. All algebras and left
modules are finite-dimensional over a field k. We use
tensor products over k unless indicated otherwise.

## 1. The recipe

Start with an algebra B with two distinct vertices s,t.
Use the same letters for their idempotents. Suppose
s is a source and t a sink with

    sB=k s,         Bt=k t,         dimₖ tBs=1.

Write S for the simple at s and P for the simple at t.
Thus S is injective and P is projective. Let L be the
injective at t, the dual of tB. Put E=L/P. There is
a natural quotient E→S after choosing the coordinate
sE=k. The choice will not affect isoclasses.

Take the **cube** D=B⊗B⊗B and the module

    N = L ⊠ L ⊠ E.

Here ⊠ denotes external tensor product. Equivalently
take the injective at (t,t,t) and set its whole last
face at t to zero. We use a functor F on D-modules
consisting of the following two operations.

1. On the first two coordinates **delete the corner**
   (t,t). This is the quotient by the submodule there,
   since it is a sink. Call this operation π.
2. On the third coordinate **glue along the source**.
   For a B-module Y take the pullback

       ρY = Y ×_{S⊗sY} (E⊗sY).

   The two maps are the quotient onto the source
   and E→S tensored with sY. Thus keep the source
   space sY, and off it add copies of E indexed by sY,
   using their given structure maps out of s.

In these operations retain the actions on all other
coordinates. Both are exact. For ρ use the short exact
sequence defining the pullback and the fact that the
two quotient maps are surjective. Thus F=π⊠ρ is exact.
The last algebra Γ is the algebra of arrows

    F(Y) → Z,           Y,Z in D-mod.

In blocks Γ has D twice on the diagonal and F(D) in
the lower left, with the right action from right
multiplication on D. No presentation of a bimodule
by generators and relations is needed.

### The hypothesis and conclusion

Write [U,V] for the graded Ext space including Hom,
and h(U)≤b when Extⁱ(U,regular)=0 for i>b. Use one
additional test I(U,V). Given projective resolutions
of U,V, take the complex of maps between them with
only finitely many nonzero components in each map.
Write I(U,V)=0 when this complex is acyclic. Equivalently

    I(U,V) = RHom(U,regular) ⊗ᴸ V

is zero, with the tensor over the algebra. The ideal
of finite-component maps is explained below.

**Theorem.** Suppose for some a≥1 and b≥a+1 we have

    [L,P]=k in degree a+1 only,       h(L)≤b,          I(E,E)=0.         (1)

Put n=3b and take

    V = Ωⁿ N,                U = Ω^{n+2a} N.

There is a single line of extensions of U by F(V).
For any nonsplit one

    0 → F(V) → Z → U → 0

the inclusion with source entry V is a nonprojective
Γ-module K with

    Extⁱ_Γ(K,Γ)=Extⁱ_Γ(K,K)=0           for every i>0.

Thus K violates the Auslander–Reiten conjecture. In
particular a=1, b=2 gives the two indices **6 and 8**.
There is no hypothesis on the field in the theorem.

One can take any larger common shift n as well. A
second description of the witness uses a single
ordinary extension of Ω^{2a} N by F(N), followed
by n syzygies over Γ. We prove this in §4.

## 2. The two ends of the third coordinate

The proof uses only complexes of maps between projective
resolutions. Take resolutions in nonpositive cochain
degrees. Write O for all maps, I for maps with finite
support in the sequence of components, and Q for the
quotient complex O/I. The differential is the graded
commutator with the resolution differentials. Thus
H*O(U,V)=[U,V]. For an exact endofunctor G we also
use O_G,I_G,Q_G with G applied to the **target
resolution**, so H*O_G(U,V)=[U,G(V)]. This last
resolution after applying G need not be projective.

A homogeneous map of complexes in this calculation
has a fixed degree, so composing a map of finite
support with any map on either side keeps finite
support. Thus the two actions, also on Q_G with G
applied on one side, are defined. Termwise evaluation
on finite projectives identifies I_G with the tensor
of Hom into G(regular) and the target resolution,
totalized with direct sums. This gives the formula
above for I and shows that if Ext^{>b}(U,G(regular))=0,
then H^{>b}I_G(U,V)=0. Indeed truncate the target
resolution to its first l projectives and pass to
the union, using the finite column filtration at
each stage.

These complexes respect triangles of resolutions.
For short exact sequences use the horseshoe resolution,
which is split in each position. If either resolution
is bounded then O_G=I_G. Thus replacing either argument
by its j-th syzygy gives the usual shift on Q_G with
the two actions, since the cone of the map from the
module to the j-th syzygy shifted by j is perfect
(a bounded complex of projectives up to isomorphism).
We may equivalently use arbitrary projective resolutions
here since their comparison homotopies also preserve
finite support. For external products the I complexes
factor as tensor products of the corresponding
complexes, by the direct-sum convention. For O use
ordinary Ext into the target module and the usual
tensor resolutions, with finite diagonals. See also
[the resolution calculation for a marked sphere](2026-12-25-131557-the-last-comparison-from-one-marked-sphere-over-any-field.md#3-the-part-of-the-comparison-carried-by-projectives).

### The two lists

Since L is the indicated injective, [L,L]=k. Using
0→P→L→E→0 we have

    [E,E]=[L,E]=k·1 ⊕ k·x,                  |x|=a.

Indeed [P,E]=0 and the remaining nonidentity class
comes from [L,P]. Also h(E)≤b since P is projective.
For T=L⊠L the same calculation on the first two
coordinates, this time with kernel P⊠P, gives

    [T,T]=k,      [T,πT]=k·p ⊕ k·c,       |c|=2a+1.

Here p is the quotient. The degree of c comes from
two copies of the line [L,P] and one connecting map.
This is the ordinary join calculation.

On the last coordinate gluing along the source gives

    [E,ρE] = [E,E] ×ₖ [E,E].

Indeed [E,S]=k in degree zero by injectivity and
sE=k. Applying [E,−] to the pullback subtracts the
two scalars and imposes no other condition. On the
diagonal g:E→ρE the two actions are

    g x = (x,x),                ρ(x) g = (x,0).                          (2)

Projecting to the two terms of the pullback detects
both products. The second component of ρ uses sY,
and positive extensions of vector spaces split.

Consequently the complete ordinary lists are

    [N,N] = k·1 ⊕ k·x,
    [N,F(N)] = (k·p ⊕ k·c) ⊗ ([E,E] ×ₖ [E,E]).                         (3)

The two highest nonzero degrees d=2a+1 and d+a have
bases given respectively by z=c⊠g, and by z x,F(x) z,
up to signs. All other terms have degrees 0,a.

## 3. Why the same lists apply after shifting

From (1) we have I(N,N)=0 by the E factor. We claim
that also I_F(N,N)=0, **by the other two factors**.

Since P is projective and [P,E]=0 we have I(P,E)=0,
so I(L,E)=0 by the triangle and I(E,E)=0. It follows
that the map from I(L,P) to I(L,L) induced by the
inclusion P→L is a quasi-isomorphism. As P is perfect,
I(L,P)=O(L,P). Thus in the square

    I(T,P⊠P) → I(T,T)

is a quasi-isomorphism, by tensoring the preceding
one with itself. To apply this to π, take a projective
resolution A of T. In each position there is a short
exact sequence

    0 → (P⊠P)⊗ A_{(t,t)} → A → πA → 0.

Here A_{(t,t)} is a resolution of k by vector spaces,
so the first complex consists of projectives and
is a resolution of P⊠P. The map lifts the inclusion
just used. Applying finite-support Hom from A is
termwise exact by projectivity and direct sums. Hence
I_π(T,T)=0 and tensoring with the last coordinate gives
I_F(N,N)=0.

The regular bounds are as short. We have h(N)≤3b.
Testing T against π of a projective gives a bound
2b using the preceding sequence and [T,P⊠P] in
degree 2a+2≤2b. Testing E against ρ of a projective
gives a bound b by the pullback since h(E)≤b, [E,E]
ends in degree a and S is injective. Hence

    Ext^{>3b}(N,D⊕F(D))=0.

In particular positive Ext from V to D and from U to
D⊕F(D) vanishes by shifting. The upper bound on I_G
now gives H^{>0}I(V,V)=H^{>0}I(U,U)=H^{>0}I_F(U,V)=0.
The quotient Q therefore computes positive Ext here.
Shifting inside Q, and using the vanishing of the two
I complexes before shifting, gives exactly

    Extⁱ(V,V) ≃ Extⁱ(U,U) ≃ Extⁱ(N,N)                     (i>0),
    Ext^{1+i}(U,F(V)) ≃ Ext^{d+i}(N,F(N))                  (i≥0).         (4)

All operations are compatible with the left and right
actions, up to the usual signs for shifts. This proves
in particular the assertion on the line of extensions.

## 4. One inclusion

For an arrow F(V)↪Z with quotient U there is a short
exact sequence of Γ-modules

    0 → (V,F(V),1) → K → (0,U,0) → 0.

The two ends are projective-preserving exact inductions
of V and U. By adjunction the regular Ext vanishes
in positive degrees by §3. The [comparison for an
inclusion](2026-12-25-141041-delete-one-corner-of-a-square-and-take-one-inclusion.md#1-when-does-a-single-inclusion-suffice)
says that positive self-Ext vanishes exactly when
the two actions on the extension class

    Extⁱ(U,U) ⊕ Extⁱ(V,V) → Ext^{i+1}(U,F(V))

give, by subtraction, a surjection at i=0 and
isomorphisms at i>0. Indeed in a horseshoe resolution
the off-diagonal maps form a subcomplex with quotient
the two end complexes, and the connecting map is the
difference of the actions.

At zero the identity on U suffices. For i>0, equations
(2)–(4) leave just the comparison at a, with columns
(1,1) and (1,0) up to sign and overall scalar. This
is invertible over any field. The module N cannot
have finite pd since O(N,N) is nonzero in cohomology
and I(N,N)=0. Hence V is nonprojective, and so is K
by evaluation at the first vertex.

For the second description, take any nonsplit
0→F(N)→Z₀→Ω^{2a} N→0. Its line of classes is given
by source shifting in ordinary Ext, namely k·z.
Form the same inclusion over Γ. The horseshoe
resolution of that inclusion gives an inclusion
on its n-th syzygy with source V and quotient U,
using induced resolutions of the two ends. Its class
is the shifted class of the original extension in
Q_F. Indeed the off-diagonal component of the
horseshoe differential represents the class. Taking
the two tails of the resolutions keeps this component
on the tails, which is shift in Q_F. The class stays
nonzero by (4). Hence the n-th syzygy works, also
after removal of projective summands.

### The remaining negative degrees

For precision, the entire algebra of self-maps of K
modulo the finite-support complex has cohomology

    H*Q(K,K)= k ⊕ k[2a] ⊕ k[a]²,

with products of any two elements of the last two
summands zero. Our shifts put k[j] in degree −j.
In fact the same horseshoe argument in Q has diagonal
terms [N,N] twice. The off-diagonal has the mixed
list (3) shifted down by 2a. The two top groups are
hit as above, leaving the common scalar and the two
low groups of (3) in degrees −2a and −a. Representatives
of the latter groups are strictly off-diagonal, so
their products are zero. This calculation is not
needed for the two ARC tests.

## 5. Making B from a module with a line

Let M be a module over R with a chosen idempotent e
such that eM is a line. Assume

    [M,M]=k·1 ⊕ k·x,       |x|=a≥1,       h(M)≤h,       I(M,M)=0.         (5)

Choose eM=k. Form an algebra with one new source s,
the original R, and one new sink t, in this order,

        ( k    0    0 )
    B = ( Re   R    0 ).
        ( k    M*   k )

Here * denotes k-duality. Composition M*⊗_R Re→k
is the natural identification with the dual of eM
followed by the chosen coordinate. Equivalently a
module is

    V → eY,             Y → M⊗W,

where Y is an R-module and V,W are vector spaces at
s,t. The two maps are linear and R-linear respectively.
The composite into W at e is the remaining action.
The injective L is given by the two identities for
V=W=k,Y=M. Its quotient E just has W=0. Then (1)
holds with

    b=max(h,a+1).

Here is the verification. First leave out t, writing
A for the resulting algebra and X for the module
(k,M,1) over A. Restriction r to R preserves
projectives. Its right adjoint sends Y to (eY,Y,1),
so [X,X]=[M,M]. Write iY=(0,Y) for its exact left
adjoint, also preserving projectives. The quotient
of X by iM is the simple at s of projective dimension
at most one, by its projective cover with kernel i(Re).
Since that simple is zero on restriction, it has no
Ext including Hom to X by the right adjunction.
Consequently I_A(X,X)=I_A(iM,X)=I_R(M,M)=0, the last
equality by adjunction on projective resolutions.
Also h(X)≤max(h,1) from the same short exact sequence,
since rA is projective.

Adding t is the one-point coextension by X. Indeed
the new row is X*. Restriction r′ back to A preserves
projectives and has extension by zero as exact right
adjoint. Thus [L,E]=[X,X]. Applying [L,−] to P→L→E
gives [L,P]=k in degree a+1, since [L,L]=k maps onto
the scalar in [X,X]. For a B-projective J there is a
short exact sequence from copies of P into J with
quotient r′J extended by zero. This gives h(L)≤b
by the bound on X.

Finally I_B(E,E)=I_A(X,X). To see this, in the target
resolution of E pass to r′ and extend back by zero.
The discarded complex is P tensored with the complex
at t, which is contractible since E has zero there.
This does not change finite-support Hom. The remaining
calculation is precisely over A, by adjunction and since
r′ preserves projectives. This proves the claim.

In particular the [one twisted differential](../../representation-at-infinity/notes/2026-12-25-151939-one-twisted-differential-also-on-a-hereditary-subcategory.md#2-both-tests-from-one-projective-resolution)
supplies (5) from the hereditary inputs, with h=1.
The [graded family](2026-12-25-135610-an-exact-row-of-maps-replaces-the-extra-copies-of-the-algebra.md#5-direct-inputs)
works with the same bound, by the exact rows there.
All the cited repository results are proved/agent.
