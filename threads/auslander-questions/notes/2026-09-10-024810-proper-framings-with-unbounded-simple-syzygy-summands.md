# Proper framings with unbounded simple syzygy summands

Date: 2026-09-10T02:48:10+09:00
Agent: /root
Last updated: 2026-09-10T08:43:24+09:00

Status: proved/agent over every field. The five designated F₅ matrix
checks below are separate finite evidence. AUS-047 remains unresolved.

Use the 28-dimensional algebra A=B[N], right modules, vertex order
(o,a,b,c), and traversal-order path products from the
[construction note](2026-09-10-014446-three-graded-brick-attachment-and-controlled-framings.md).
An arrow matrix acts on row vectors on the right.

## An exact copy of the two-operator module category

For a finite row-vector space W and endomorphisms X,Y of W, define
F(W,X,Y) by placing W at each of the four vertices and taking

    u=1,  w=X,  x_(0,2)=1,  x_(2,2)=1,  x_(1,2)=Y,

with all other arrow actions zero. Every defining relation of A holds.
A morphism between two such modules has the same matrix at all four
vertices, because u, x_(0,2), and x_(2,2) are identities. Its remaining
conditions are exactly that it intertwines X and Y. Consequently F is
an exact fully faithful functor from finite-dimensional right modules
over k⟨x,y⟩ to mod A. It preserves and reflects indecomposability.

Its essential image is precisely the full subcategory where those three
arrows are invertible. To check this, identify the vertex spaces using
them. The square relations for x₀ and x₂ force their other positions
to be zero. The mixed x₀,x₁ relations then force x_(1,0)=x_(1,1)=0.
Only w and x_(1,2) remain free. Invertibility of specified arrows is
preserved by kernels, cokernels, and extensions, so this image is a
wide subcategory (a full abelian extension-closed subcategory).

If r=dim W, then Hom_B(N,F(W,X,Y)|_B) has dimension 2r: a map can
send the a- and b-bases of N arbitrarily into the corresponding spaces,
and must send its c-basis to zero. The framing is (1,X):W→W⊕W.
It is injective and proper when r>0. These modules have old restriction
outside Filt(N). For an indecomposable nonzero image the framing-defect
formula in the construction note gives

    dim (τ_A⁻¹F(W,X,Y))_o = r.

Thus this entire embedded category starts inside the remaining proper
framing class. This does not assert that its later translates avoid
every controlled orbit, or that its own almost split sequences remain
almost split in mod A.

For comparison, the first syzygy of every A-module is old. Indeed the
multiplicity of P_o in a minimal projective cover is exactly the
new-vertex dimension, and the cover is an isomorphism at o. Its kernel
therefore has zero o-space. This observation alone places no bound on
the number of summands of that kernel.

## Both translates leave this wide subcategory

For two finite two-operator modules L,K of dimensions ℓ,d respectively,
the elementary description of extensions by pairs of off-diagonal
operator blocks gives

    dim Ext¹_(k⟨x,y⟩)(L,K) = ℓd + dim Hom_(k⟨x,y⟩)(L,K).

Indeed the space of pairs of blocks has dimension 2ℓd, and changing a
vector-space splitting gives the image of a linear map from Hom_k(L,K)
whose kernel is the module Hom space. There are no defining relations
on the two operators, so every pair is a valid extension. Since the
image of F is wide and F is exact and fully faithful, these Ext-one
groups agree with the ambient Ext-one groups over A.

The finite two-operator module category has infinitely many pairwise
nonisomorphic finite-dimensional simples. If k is infinite, use the
one-dimensional modules x=a, y=0 as a varies. If k is finite, use
k[x]/(f), y=0 for its infinitely many monic irreducible polynomials f.
Any one finite-dimensional module has only finitely many simple
composition factors.

Let M=F(L) be nonzero and indecomposable. The formula shows that M is
neither projective nor injective over A, so both translates exist.
If τ_A M=F(K), choose a simple two-operator module Q not among K's
composition factors. Then Hom_A(F(Q),τ_A M)=0. Auslander–Reiten
duality forces Ext¹_A(M,F(Q))=0, contradicting the strictly positive
formula above. Similarly, if τ_A⁻¹M=F(K), choose such a Q and use
Hom_A(τ_A⁻¹M,F(Q))=0 to contradict Ext¹_A(F(Q),M)>0. Hence

    τ_A M and τ_A⁻¹M both lie outside the image of F.

The conclusion holds over every field. It rules out treating this wide
subcategory itself as a union of ambient Auslander–Reiten components;
it does not identify the components containing its modules.

## An exact formula for simple summands of the first syzygy

Let M=F(W,X,Y), let r=dim W, and write WX for the image of the row
operator X. Set

    m(X,Y) = dim W / (W(1+X)+WXY).

Then

    dim Ω_A M = (0,3r,2r,3r),
    top Ω_A M = S_a^(2r) ⊕ S_b^r ⊕ S_c^m(X,Y),

and the multiplicity of S_c as a direct summand of Ω_A M is exactly
m(X,Y). The product in this formula is XY in that order. If X is
invertible, WXY=WY, but replacing WXY by WY without that hypothesis
is incorrect.

Here is a path-basis proof, valid for arbitrary X,Y without commutation
assumptions. The projective cover is P_o⊗W ⊕ P_c⊗W, with generators
n(v),z(v) indexed linearly by v∈W. It sends those generators to v at
o and c respectively. Write z_i(v)=z(v)x_(i,2),
z_ij(v)=z(v)x_i x_j and h(v)=z(v)x₀x₁x₂; later arrow positions are
determined by traversal. Put s(v)=n(v)u x_(2,0). A basis of its kernel
is given by the following copies of W:

    at a: p(v)=n(v)u−z₀(v),
          q(v)=z₁(v)−n(vY)u,  h(v);
    at b: ρ(v)=n(v)w−z₂(vX),  d(v)=−z₀₁(v);
    at c: s(v), z₀₂(v), z₁₂(v).

Independence follows from the coefficients
of n, z₀, z₁ and z₂ in the first radical layers, and from the exterior
path basis in the remaining layers. These are 8r independent kernel
vectors, which fill the kernel because the cover has dimension 12r
and M has dimension 4r.

The nonzero actions on this basis are

    p(v)x₁=d(v),             p(v)x₂=s(v)−z₀₂(v),
    q(v)x₀=d(v),             q(v)x₂=z₁₂(v)−s(vY),
    ρ(v)x₀=s(v)+z₀₂(vX),    ρ(v)x₁=z₁₂(vX),
    d(v)x₂=−h(v),
    z₀₂(v)x₁=−h(v),         z₁₂(v)x₀=h(v).

Every unlisted action is zero. These formulas follow directly from
anticommutativity of the old exterior generators and the relations
at the new vertex. In particular no expression interchanges X and Y.

The radical at a is h(W), and the radical at b is d(W). At c, quotienting
by the radical first identifies z₀₂(v) with s(v) and z₁₂(v) with s(vY).
The remaining two relations are s(v(1+X))=0 and s(vXY)=0. This proves
the top formula.

The c-part of the socle is exactly s(W): applying x₁ detects every
z₀₂ coefficient and applying x₀ detects every z₁₂ coefficient. Its
image in the top is therefore the whole S_c-isotypic top. Choose a
complement in s(W) to the kernel of this projection. It gives a section
of the quotient onto that S_c-isotypic top and hence splits off
S_c^m(X,Y). Conversely every S_c direct summand contributes a distinct
copy to that top, so no additional S_c summand is possible.

## Indecomposables with arbitrarily many such summands

For each m≥1 put W=T⊕U, where T has basis t₁,…,t_m and U has basis
u₁,…,u_(m−1). Define operators f,g which kill U by

    f(t_i)=u_i for i<m,       f(t_m)=0,
    g(t₁)=0,                 g(t_i)=u_(i−1) for i>1.

Set X=−1+f and Y=g, and let M_m=F(W,X,Y). Then M_m is absolutely
indecomposable over every field and

    dim M_m=(2m−1,2m−1,2m−1,2m−1),
    End_A(M_m) = k ⊕ Hom_k(T,U),

where the second summand is a square-zero ideal. In particular its
endomorphism residue field is k.

For m=1 this is immediate. For m≥2, the common kernel of f and g is
U. An endomorphism commuting with f,g therefore preserves U and has
blocks A:T→T, D:U→U and an arbitrary block T→U. The remaining equations
are AF=FD and AG=GD, where

    F=[1_(m−1);0],    G=[0;1_(m−1)].

The first equation describes the first m−1 columns of A, with last row
zero there. The second describes its last m−1 columns, with first row
zero there. Their overlap gives A_(i,j)=A_(i+1,j+1). The two boundary
rows kill all off-diagonals, so A and D are the same scalar identity.
The arbitrary T→U blocks multiply to zero. This proves the stated
endomorphism algebra and absolute indecomposability.

Since f²=0, X is invertible, also in characteristic two. Both f and g
have image U (with U=0 if m=1). Consequently

    W(1+X)+WXY = U,

so Ω_A M_m has exactly m copies of S_c as direct summands. Thus the
number of simple summands in first syzygies of indecomposable modules
is unbounded for this one fixed 28-dimensional algebra.

## Finite verification and canonical implications

The [verification record](../../../results/auslander-questions/three-graded-two-middle-candidate.md)
uses the new `--exceptional-tops` mode of the existing verifier. Over F₅
it checks m=1,2,3 and two additional two-dimensional operator pairs.
For every pair it compares the computed first syzygy to the complete
path-basis arrow model above, checks the top and S_c direct-summand
multiplicity, and replays the saved decomposition up to isomorphism.
The singular-X pair specifically checks the order-sensitive WXY term.
Generation and replay both passed; the earlier four-parameter syzygy
certificate also replays after the command-line extension.

The new output is
`data/auslander-questions/three-graded-two-middle-candidate/exceptional-tops.json`.
Its scope is those five matrix pairs. The argument above supplies the
unbounded and all-field conclusions.

The remaining proper framing class contains an exact copy of the full
two-operator module category, and its indecomposables have unbounded
simple syzygy multiplicities. A proof of the global α bound cannot use
a uniform bound on those multiplicities for this candidate. Neither
strict wildness nor the syzygy splitting itself proves α(A)>2. The
almost split bound, AUS-047, and allocation 43 remain unresolved.
