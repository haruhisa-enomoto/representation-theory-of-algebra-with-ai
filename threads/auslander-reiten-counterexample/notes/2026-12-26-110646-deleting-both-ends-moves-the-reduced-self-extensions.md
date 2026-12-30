# Deleting both ends moves the reduced self-extensions

Date: 2026-12-26T11:06:46+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Here is an ordinary algebra construction of a derived object Z with

    ordinary self-maps       k,
    singular self-maps       k in degrees 0 and −1,
    bounded derived dual.

Its high syzygy violates Auslander–Reiten (ARC) and induction to the
symmetric trivial extension works on the same syzygy. The input can be
the Kronecker pair of arrows with an infinite-order rescaling, including
2 in characteristic zero. The proof involves neither covers of posets
nor lifts of classes to bimodules.

The new operation is to delete **both** extremal positions of a product
in the [tensor cube](2026-12-25-153639-a-tensor-cube-with-a-source-and-a-sink.md).
This separates two effects. The ordinary comparison cancels all
nonscalar self-maps. The terms factoring through the regular module
restore a shifted copy. The amount of shift is additive in a parameter
of the input. This gives a second explanation of degree three, independent
of the [lower bound for line systems](2026-12-26-104633-one-graded-object-a-symmetric-algebra-and-an-infinite-family.md#3-why-degree-three-and-which-groups-must-be-removed).
All internal references are proved/agent.

Use finite left modules over finite-dimensional k-algebras, cochain
complexes and external products ⊠ over the field k. Write

    O(X,Y) = RHom(X,Y),         [X,Y] = H*O(X,Y),
    I(X,Y) = O(X,regular) ⊗ᴸ Y.

The tensor in I is over the algebra. Use the
comparison triangle
I→O→S→ with H*S the maps in the singularity category, the bounded
derived category modulo perfect complexes. A bounded dual means that
[X,regular] is bounded. A line in degree p is k[−p].

## 1. Two independent inputs

**What will be moved.** Over R take a module M with a line at a scalar
source s, meaning sR=k s and sM=k. Suppose

    E=[M,M] is bounded,     M has bounded dual,     I(M,M)=0.

Write E′ for the kernel of E→k on taking the source space. This is
the reduced part, including any nonscalar part in degree zero. We
allow these hypotheses over any k.

**How far to move it.** Over A use a scalar source u and a scalar sink
v (Av=k v) with u≠v, dim vAu=1. Put L=D(vA), the injective at v,
and P=Av, the projective simple there. Require L to have bounded dual
and, for an integer p≥2,

    [L,P]=k in degree p only,         I(L,P) → I(L,L) invertible.      (1)

The map comes from the inclusion P→L. Notice [L,L]=k and I(L,P)=O(L,P).
The tensor product of any such inputs again satisfies (1), with the
sum of their p's. Use the product source, sink, injective and projective.
Indeed O on external products factors by tensor resolutions and I factors
by the same calculation for the bounded duals followed by derived tensor.
The new map in (1) is the external product of the given maps.

**Conclusion.** On an ordinary finite-dimensional algebra Γ we obtain
a bounded object Z of bounded dual with

    [Z,Z]=k,        H*S(Z,Z) = k ⊕ E′[p−2]                              (2)

as graded vector spaces. In particular Z is nonzero at infinity and
is presilting there exactly when E′ has no degrees above p−2. For
E′ a line in degree one, p=2 leaves the positive class where it was
and p=4 puts it in degree −1. Section 5 supplies all inputs for this
example from one circle. Thus two copies in (1) are forced if one
uses powers of the p=2 input and wants just degrees −1,0.

## 2. Two operations on modules

For any exact k-linear endofunctor F on modules over B write

    O_F(X)=O_B(X,F X),       I_F(X)=O_B(X,F B) ⊗ᴸ_B X.

The right B-action uses right multiplication on B. These expressions
are natural in F and exact sequences of such functors give triangles
of both expressions. Indeed evaluate the sequence first on X or B.
The two expressions also factor on external products of functors and
objects whenever the Hom complexes in use are bounded. To take a
product of functors use the external product of their bimodules F B.
These are projective on the right, since F is tensor by F B by
presentations and is exact.

**Double along the source.** For R put S_s=D(sR), the injective
simple at s, and define

    W(Y) = Y ×_{S_s ⊗ sY} (M ⊗ sY).

Both maps to the source quotient are surjective. Thus this is an
exact functor, by taking the kernel of their difference. For the
diagonal g:M→W(M) the following identities hold, with ε:E→k
the augmentation,

    H*O_W(M) = E ×ₖ E,             H*I_W(M)=E′,
    g a=(a,a),                     W(b)g=(b,ε(b)1).                    (3)

In fact mapping from M into the defining sequence compares E⊕E
with k by subtracting the augmentations. On I the comparison is
0⊕E→k by I(M,M)=0 and sR⊗ᴸ_R M=k. This proves the formulas, including
the actions by projection to the two copies. Also [M,W(R)] is bounded
since the three terms use R,M,S_s. The point of doubling is the exact
sequence in graded vector spaces

    0 → k → E⊕E → E ×ₖ E → 0,      (a,b) ↦ g a − W(b)g.                 (4)

Indeed the kernel is the common scalar. For a pair (c,d) with equal
augmentations take a=d and b=d−c.

**Delete both ends.** On A let Π first delete the sink and then the
source, by exact sequences of exact functors

    0 → P ⊗ vY → Y → Π₊Y → 0,
    0 → ΠY → Π₊Y → S_u ⊗ uY → 0,       S_u=D(uA).

The first sequence kills I entirely at L, by (1) and
vA⊗ᴸ_A L=k. On O the same sequence gives one line in degree zero
and one in degree p−1. The map in degree zero to [L,S_u]=k in the
second sequence is an isomorphism, induced by the source quotient.
On I the term S_u ⊗ u(−) contributes k also, by uA⊗ᴸ_A L=k.
Consequently

    H*O_Π(L)=k in degree p−1,        H*I_Π(L)=k in degree 1.            (5)

The comparison I_Π→O_Π is zero on cohomology even at p=2, since the
connecting map out of [L,S_u] in the ordinary sequence is zero.
The same two sequences show [L,Π(A)] bounded. Thus the sink makes
the ordinary class depend on p while the source gives a correction
in a fixed degree.

## 3. An ordinary algebra and one cone

Put B=A⊗R, N=L⊠M and F=Π⊠W. Form the algebra Γ of arrows F(Y)→Y′
of B-modules. Thus Γ has two diagonal copies of B and one off-diagonal
block F(B), with no further choices. Let

    U=(0→N),          V=(F(N)→F(N)) with source entry N and map 1.

These are induced from the target and source respectively. Both
inductions are exact left adjoints of evaluation, so preserve projectives.
Using adjunction on their projective resolutions gives the entries

    pair            ordinary maps                   I
    U,U and V,V     E                               0
    V,U             0                               0
    U,V             (E ×ₖ E)[1−p]                    E′[−1].

The table gives cohomology. For the last line one computes precisely
O_F(N) and I_F(N) of §2. To see the tensor assertion, evaluate
O_Γ(U,Γ) on the source column. It is O_B(N,F B) as a right B-complex,
and tensoring with the induction V then tensors this column with N
over B. The reverse column is zero and the diagonal calculation uses
I_B(N,N)=0 by the M factor. Both U and V have bounded dual since the
only regular tests are against B and F B at N. All these calculations
use ordinary induction, with no assumption that F descends to the
singularity category.

Set d=p−1. Choose a generator z of the first line in (5) and put

    Z = cone( U[−d] ──z⊠g──→ V ).

The group containing the map is understood by the last line of the
table. Since reverse maps vanish, the self-map complex is the fibre
of the difference of actions

    O(U,U) ⊕ O(V,V) → O(U[−d],V).

Indeed write the cone on induced projective resolutions. The reverse
matrix entry vanishes termwise. The upper triangular entry is a
subcomplex and the connecting map from the diagonal is composition
with the cone map with opposite signs. On cohomology this is (4)
up to harmless shift signs, proving [Z,Z]=k. The cone has bounded
dual by the triangle.

For I the same triangle gives simply

    I(Z,Z) ≃ I(U[1−d],V) ≃ I_F(N)[d−1],

since the other three entries vanish. The map on cohomology to O(Z,Z)
is zero. Indeed the isomorphism comes by precomposing with Z→U[1−d]
and postcomposing with V→Z. Naturality factors the comparison through
the mixed comparison, zero by (5). Thus H*I(Z,Z)=E′[p−3], and the
comparison triangle gives (2).

## 4. From the cone to actual modules

For a bounded object Z with bounded dual take the cokernel X of
P^{−n−1}→P^{−n} on a bounded-above projective representative P for n
large. Then Ext^{>0}(X,Γ)=0 by truncation and X represents Z[−n]
modulo perfects. In the comparison triangle for X the first term is
Hom(X,Γ)⊗ᴸ_Γ X, supported in nonpositive degrees. Thus positive Ext
is exactly positive singular Hom and a nonzero singular identity
rules out finite pd. This proves the ARC assertion.

If H*S is concentrated in degrees −1,0 use T=Γ⋉DΓ with the symmetric
trace (a,f)↦f(1). The ordinary induction Y=T⊗_Γ X is derived induction
since Tor_{>0}(DΓ,X) is dual to the vanishing regular Ext. Restriction
gives X⊕(DΓ⊗ᴸ_Γ X). By adjunction and duality, for i>0,

    Extⁱ_T(Y,Y) = Extⁱ_Γ(X,X) ⊕ D H^{−i}I(X,X)
                = Hⁱ S(Z,Z) ⊕ D H^{−i−1} S(Z,Z) = 0.

For the second equality use the comparison triangle and vanishing
of negative ordinary maps for modules. Reducing a projective along
T→Γ gives a projective, whereas reducing Y gives X. This supplies the
symmetric example directly. See also the
[two tests](2026-12-26-104633-one-graded-object-a-symmetric-algebra-and-an-infinite-family.md#1-two-tests-on-the-same-object).

## 5. Supplying the two inputs from one module

First let M already be over R with the chosen source s. Suppose E′ is
one line in degree a≥1. Form the one-point coextension C whose modules
are pairs (Y,W) with Y over R, W a vector space and a map

    Y → M ⊗ W.

The extra vertex t is a sink, the new row is DM, and s is still a
source. We have dim tCs=1. Put L₀=(M,k,1), P₀=(0,k) and M⁰=(M,0).
They are respectively the new injective, the projective simple, and
the inflation, with exact sequence P₀→L₀→M⁰. Restriction r to R
preserves projectives and has exact right adjoint Y↦Y⁰. Hence

    [L₀,M⁰]=E,           [L₀,L₀]=k,           [L₀,P₀]=E′[−1].

Testing against a projective reduces to these sink tests and maps
to the inflation of an R-projective, by taking its quotient by the
entry at t. Thus the dual of L₀ is bounded. Also

    I_C(L₀,M⁰)=I_R(M,M)=0.

Indeed take a projective resolution of M⁰ and quotient each term
by its sink submodule. The removed complex is P₀ tensored with an
acyclic complex of vector spaces, hence contractible. The remaining
terms are inflations of the restricted resolution. On each such
term the calculation reduces to R by adjunction. Equivalently compute
I by finite-support maps between projective resolutions, using
termwise evaluation. The degreewise short exact sequence stays exact
on those maps by projectivity and direct sums. This proves (1) for C
with p=a+1. We take A=C^{⊗m}, so (2) becomes

    H*S(Z,Z) = k ⊕ k in degrees 0 and a+2−m(a+1).

In particular m=2 reflects the original degree a to −a for every a.
The unmodified tensor cube left two such lines and one in degree −2a.
The present Z is exceptional in the ordinary derived category.

If the starting module H over R₀ only has a line eH=k at an idempotent,
adjoin a source with outgoing column R₀e. Modules over R then have a
map V→eY. Take M=(k→eH) with the identity. The exact restriction r to
R₀ has right adjoint Y↦(eY→eY) in this notation, and exact left adjoint
j:Y↦(0→eY). Hence [M,M]=[H,H]. Its submodule jH has quotient the source
simple S_s of pd at most one, since its projective cover has kernel j(R₀e).
Consequently I(S_s,M)=O(S_s,M)=0 by the right adjunction. Also
I(jH,M)=I(H,H) by the left adjunction, since restriction preserves
projectives. Thus I(M,M)=0 if I(H,H)=0. The dual is bounded if the
original one is, by the same short exact sequence and adjunction.

## 6. The two Kronecker arrows

Take k with a unit q of infinite multiplicative order. Over the Kronecker
quiver let X_t be the pair of arrows (1,t) between two lines. The usual
two-term presentation gives [X_t,X_u]=0 for t≠u and k in degrees 0,1
for t=u. Indeed the equations have coefficient rows (1,−1) and (t,−u)
up to changing sign and order. Let B be the path algebra and σ the exact
symmetry multiplying the second arrow by q. Take R₀=B⋉N with N the
invertible bimodule for σ, and H the inflation of X=X₁. This is the
algebra of a twisted square-zero differential.

For completeness here is the entire regular and singular comparison.
Write J for inflation, and use the exact sequences

    0 → JσY → R₀⊗_B Y → JY → 0.

The kernel is N⊗_B Y. By adjunction the middle terms for Y=σⁱX with
i≥1 have no maps to H in any degree. Repeated shifting then gives
[JσX,H]=0 and [H,H]=[X,X]. The projection onto N after multiplication
identifies R₀ with Hom_B(R₀,N) as a left R₀, right B bimodule, since
End_B(N) consists of the right multiplications. This is coinduction,
so the regular dual D₀=O_{R₀}(H,R₀) restricts to O_B(X,N), bounded
since B is hereditary. For i≥0,

    D₀ ⊗ᴸ_{R₀} (R₀⊗_B σⁱX) ≃ O_B(X,σ^{i+1}X) = 0

by the two-term resolution of X. The same short exact sequences now
give I(H,H)≃(D₀⊗ᴸ_{R₀} JσⁱX)[i] for every i. Before shifting all the
complexes are bounded above by one, so I(H,H)=0. Either vertex gives a
line. This also works on every finite connected acyclic quiver with a
single undirected cycle by the spanning tree calculation in the
[cycle guide](../CUBE.md#1-one-undirected-cycle-supplies-the-representations).

For this input the object of §3 can be given by one exact sequence.
Choose the class z⊠g in Ext³(U,V), shift twice at the source and
take the corresponding extension of Ω²U by V. This module represents Z
modulo perfects by the two syzygy triangles. Six syzygies of it suffice.
Indeed the regular bound on M is one and on L₀ is two. The two deletion
sequences give four as bound on [L,Π(A)] for m=2, since [L,P] is in
degree four. The pullback sequence gives two as a bound on [M,W(R)].
Hence both induced modules have regular bound at most six, and so does
the extension. The class is specified by the two connecting maps and
the diagonal even if the extension space has extra directions for a
different input. For the Kronecker input the space is a line.
