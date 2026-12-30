# Two evaluations replace a bimodule lift

Date: 2026-12-25T13:04:20+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Use finite left modules over finite-dimensional algebras over a
field k. Write [U,V] for all ordinary Ext groups including Hom,
and h_A(U)≤b for vanishing of Extⁱ_A(U,A) for i>b.

Suppose X over A satisfies, for d≥2,

    [X,X] = k·1 ⊕ k·c,      |c|=d,              h_A(X)≤d−1.              (1)

Suppose also that we have an A-module I with

    [X,I] = k·u,            |u|=0.                                     (2)

For example if e is an idempotent with dim eX=1, take the
dual of eA. Then (2) is just reading a line at a vertex.

**If k has a unit of infinite order, these data give an ordinary
algebra Γ and a module Z such that Ω^{d+1} Z violates ARC.**
There is no hypothesis that c lifts to Hochschild cohomology.
The same is true of the two first extensions when (1) arises
from a join.

First use (2) to remove the identity from [X,X], leaving
just c. Then compare two copies of a periodic resolution,
requiring agreement at the constant term. The single class c
specifies an extension at this common constant. In all other
degrees the comparison reduces to the columns (1,1) and
(1,q^m) for m>0. Choose the period longer than the few
syzygies that occur in the regular test. This permits a proof
using just ordinary Ext.

The two values of a twist and the need to identify the
constants come from [the two twists on a Hochschild sphere](2026-12-16-141306-from-a-hochschild-sphere-to-one-polynomial-generator-by-two-twists.md).
The new injective and a mixed group between different images
are related to [the two polynomial ends](2026-12-12-101932-two-polynomial-extension-rings-give-a-type-ii-witness-over-every-field.md#keeping-the-two-variables-independent).
Both references have status proved/agent. Here two evaluations
give the mixed group without any extension of bimodules.

## 1. Remove the identity

Write U* for k-duality. Use the one-point coextension

    A[I] = ( A   0 )
           ( I*  k ).

A module N consists of an old module N_o, a space N_v and a
map I*⊗_A N_o → N_v, equivalently a map N_o→I⊗ₖ N_v.
Put X⁰=(X,0). For maps out of X⁰ one has the long exact
sequence with terms

    Extⁿ(X⁰,N) → Extⁿ_A(X,N_o) → Extⁿ_A(X,I)⊗ₖ N_v → Extⁿ⁺¹(X⁰,N).    (3)

In degree zero the middle map is composition with the map
N_o→I⊗N_v. Indeed take an A-projective resolution Q of X.
In each position there is an exact sequence

    0 → (0,I*⊗_A Q_j) → (Q_j,I*⊗_A Q_j,1) → (Q_j,0) → 0.

The first two entries are projective. The cone of their map
resolves X⁰. Mapping to N gives (3) by duality. No flatness of
I* is assumed. Projection to the old part identifies [X⁰,X⁰]
with [X,X], with products.

Set B=A[X], C=A[I]. The map u:X→I induces an algebra map C→B
by its dual on the lower left corner. Write R for restriction.
In B take the new injective

    L=(X,k,ev).

This is the dual of the new right projective. Thus [L,L]=k.
Moreover h_B(L)≤d+1. Indeed first test (X,0) against B by
(3) with I replaced by X, using (1). The exact sequence
(0,k)→L→(X,0) has projective first term, proving the bound.

In C put P=X⁰. Now (3), (1) and (2) give

    [P,RL]=k·c'   in degree d,           [P,P]=[X,X],
    h_C(P)≤d−1,                          Extⁱ_C(P,RB)=0  (i≥d).       (4)

For the first formula the map on Hom is k→k sending 1 to u.
Projection to the old part identifies c' with c. For the two
bounds the old parts of C and RB are both A and the other
test has only degree zero. This is where d≥2 is used.

## 2. Require equality at the constant term

Choose q of infinite order. Let D be the radical-square-zero
algebra of an oriented cycle of length l≥d+2, labelled 0,…,l−1 in
the direction of the arrows. Write S for the simple at 0, e for
its idempotent, P_j^D for the projective at j modulo l. The
resolution of S has P_j^D in position j. We have

    [S,S]=k[t],       |t|=l,            Hom_D(S,P_j^D)=0  (0≤j≤d).

Indeed Ω^l S=S, splicing by this period gives every power and
the socle of P_j^D is the next simple. All projectives are
injective. Let σ twist the action by scaling the arrow l−1→0
by q and fixing all other arrows and vertices. With this convention
its action θ on [S,S] scales t by q.
In fact in the l short exact sequences of the period, the
return arrow is rescaled just once. On the corresponding
extension between successive simples its off-diagonal entry
is multiplied by q under precomposition. Thus θ−1 is
invertible in every positive degree.

Use the algebra H of arrows of D-modules, namely D tensored
with the path algebra of 0→1. Let I₀=(eD)* be the injective
with socle S. Evaluation at e has a natural adjoint map

    u_N : N → I₀⊗ₖ eN.

It takes x to the function on eD given by a↦ax. As eσN=eN,
we can take the difference of the adjoint maps. Put

    E=(S→0),        Ψ(N)=(N⊕σN → I₀⊗ₖ eN),       arrow (u_N,−u_{σN}).

Using the whole arrow category keeps a D-projective at both
positions of every projective diagram. We use this in §4.
Tensor the resolution of S with the length-one resolution of
the source simple of the arrow. Thus mapping E into a diagram
(J→K) compares [S,J] with [S,K] by the arrow, with kernel in
the same degree and cokernel one degree later. We get

    [E,E]=k[t],        h_H(E)≤1,         Extⁱ_H(E,ΨD)=0  (i>1),
    [E,ΨS] = { (a,b) in k[t]² with a(0)=b(0) }.                        (5)

Indeed all D factors in H and ΨD are injective. For the last
calculation the map on the two degree-zero lines subtracts
their values and is onto. Its target has no higher Ext. This
is again a single evaluation, now at the vertex 0.

Denote the diagonal map E→ΨS by g. On the identification in
(5), precomposition on g by a∈[E,E] gives (a,a), and
postcomposition by Ψ(a) gives (a,θa). This follows by
projecting extensions to the sources of the arrows, since that
projection is injective on (5). The two readings span the
constant line and are independent in every positive degree
where there are classes.

## 3. The algebra and the extension

Write ⊠ for external tensor products over k. Use the blocks

    A₁=D,           A₂=B⊗D,           A₀=C⊗H.

The functors to A₀ are

    F₁(N) = P ⊠ (N→0),                 F₂ = R ⊠ Ψ.

Both are given by tensor with bimodules projective on the
input side, since restriction, twisting, evaluation at e and
tensor over k are exact. The external product of functors
means tensor product of the bimodules. Put

    Γ = ( A₁       0       0  )
        (  0      A₂       0  )
        ( F₁ A₁  F₂ A₂    A₀ ).

A diagram has two arrows F_i U_i→U₀. Let J_i be left adjoint
to evaluation at i. At an end this adds its image under F_i
with identity arrow, and J₀ puts a module just in the middle.
These functors are exact and preserve projectives.

Put U=L⊠S over A₂. Use the two Γ-modules

    T=(S,0,0),       V=J₂ U,         W₁=F₁ S=P⊠E,     W₂=F₂ U=RL⊠ΨS.

There is a short exact sequence

    0 → J₀ W₁ → J₁ S → T → 0.                                         (6)

Adjunction gives

    [T,T]=k[t],        [V,V]=k[t],       [V,T]=0,
    Ext^{n+1}_Γ(T,V) = Extⁿ_{A₀}(W₁,W₂) = (k c' ⊗ [E,ΨS])ⁿ     (n≥0). (7)

The product calculation uses tensor products of projective
resolutions. The first two identifications are projection to
the respective ends. The actions on the mixed group are
the two in (5), up to the usual signs. Indeed precomposition
uses (6) applied to extensions at the first end.
Postcomposition restricts the maps of J₂ to the middle.
Moving a degree past c' or the connecting map only introduces
a common sign on that column.

Put T'=Ωᵈ T. The class c'⊗g in the middle defines an extension

    0 → V → Z → T' → 0                                                   (8)

by (7) and dimension shifting. One may take any nonzero
class in this one-dimensional Ext¹. This completes the
instructions for Γ and Z.

## 4. Why the extension has no positive self-Ext

Resolve the two induced terms of (6) by induction, lift the
injection to a chain map and take the cone. The projective
Q_j in position j for T is a sum of

* J₁ P_j^D and
* J₀ of the projective in position j−1 for W₁, omitted if j=0.

For W₁ use the tensor of projective resolutions over C and H.
For E take the resolution in §2. Both components of its
projective diagrams in position b are sums of P_a^D with a≤b.
It follows that

    [T,Q_j]=0              (0≤j<d).                                    (9)

Indeed apply (6). For J₁ P_j^D both [S,P_j^D] and
[E,(P_j^D→0)] vanish since the socle is the wrong simple.
For the terms induced by J₀ one tests W₁ against the early
projectives of its resolution. Again [S,P_a^D]=0 on the
components of their H diagrams. One can use the minimal
resolution instead, since it is a direct summand. We take
T' on the indicated resolution, or on the minimal one.

It follows by shifting in both variables that in positive
degrees the self-Ext of T' is that of T. For precision,
let δ:T→T'[d] denote splicing the first d projectives,
writing a map into a shift for an Ext class. For n>0
both maps

    Extⁿ(T',T') → Ext^{n+d}(T,T') ← Extⁿ(T,T)

are isomorphisms by splicing with δ. The first uses projectivity
and the second uses (9). Thus under the resulting identification
precomposition on (8) becomes precomposition on the class in (7),
by associativity. Also [V,T']=0 by evaluation at the second
end, since T and all Q_j are zero there.

Let z denote the class of (8). By (5) and (7) the two columns of

    Extⁿ(T',T') ⊕ Extⁿ(V,V) → Ext^{n+1}(T',V),     (a,b) ↦ z a − b z    (10)

give an isomorphism for n>0. In degrees ml>0 this is the
independence of (1,1) and (1,q^m) up to signs. In other positive degrees both sides vanish. At n=0
the identity of V already spans the target.

Here are the long exact sequences proving the assertion.
Mapping (8) into T' identifies [Z,T'] with [T',T'].
Mapping (8) into V gives, for n≥0,

    Ext^{n+1}(Z,V) = Ext^{n+1}(T',V) / (Extⁿ(V,V) z),

since the map b↦b z is injective in degree n+1. Finally map
Z into (8). The connecting map from Extⁿ(Z,T') to
Ext^{n+1}(Z,V) is the other column of (10) modulo the
displayed subspace. Thus it is an isomorphism for n>0
and onto at n=0. This proves Extⁱ(Z,Z)=0 for all i>0.

## 5. The regular test

We first have

    h_Γ(T)≤d+1,                h_Γ(V)≤d+1.

For V this follows by adjunction from h_B(L)≤d+1 and
injectivity of D. For T use (6). The term J₁ S tests S
against D. The term J₀ W₁ tests W₁=P⊠E against

    C⊗H,          P⊠(D→0),           RB⊠ΨD.

The respective bounds are (d−1)+1, d+0 and (d−1)+1,
by (4), (5) and tensoring projective resolutions. This
proves the bounds. Hence h_Γ(T')≤1 and h_Γ(Z)≤d+1.

Take a projective resolution of V by applying J₂ to tensor
resolutions of L and S. For its projective R_j in position j,

    [V,R_j]=0                 (0≤j≤d).

Indeed the D components tested at the second end are again
P_a^D with a≤j, so the socle test applies. Every projective
of the chosen resolution of T' is zero at that end, hence
also receives zero Ext from V. By the horseshoe lemma use
the sums of these projectives for Z. Its first d+1 terms
G_j now satisfy

    Extⁱ(Z,G_j)=0            (i≥2, 0≤j≤d)

by (8) and h_Γ(T')≤1. The same holds for minimal projectives.

Consequently Extⁱ(Z,Ωʲ Z)=0 for i>j, successively for
0≤j≤d+1. Start with §4 and apply Hom from Z to each
projective kernel sequence. Shifting the first argument
now gives for N=Ω^{d+1} Z

    Extⁱ_Γ(N,N)=Extⁱ_Γ(N,Γ)=0            (i>0).

Projection to the second end and then restriction to D
preserves projectives. On Z this gives copies of S, since
T' has zero second end. Thus Z has infinite projective
dimension and N is nonprojective.

## 6. How to meet the hypotheses

Take any two modules M_i over R_i with End(M_i)=k, one first
self-extension, no higher self-Ext and no positive Ext to R_i.
Take the ordinary join X, with the two M_i at the ends, their
external product in the middle and both maps identities. The
algebra A of this diagram has the same triangular shape as Γ,
using insertion of the missing factor as the two functors.

The short exact sequence with difference inclusion in the
middle compares the two self-Ext lists 1,x and 1,y inside
1,x,y,xy. Hence (1) holds with d=3. Indeed the only kernel
is the common scalar, and the missing product contributes
one degree later. The regular bound is at most two. At the
ends one tests M_i into R_i. In the middle one tests the
tensor product into the regular module or one of the two
modules with one regular factor and one M_i. These tests
vanish above degree one and the sequence adds one degree.
See also [the join calculation](2026-12-13-230745-one-diagram-computes-the-ordinary-and-singular-endomorphism-algebras-of-a-join.md)
(proved/agent).

For (2) it suffices that **one** M_i has a target I_i with
[M_i,I_i]=k in degree zero. Just put this target at that
end with the other entries zero. The same sequence computes
[X,I]=[M_i,I_i]. A line at a vertex suffices. The two inputs
can coincide. Thus even an unlifted first extension on
each side gives the construction, with N=Ω⁴ Z. This differs
from the shorter [change of period](2026-12-25-123731-a-commuting-square-adds-a-yoneda-product-to-a-period.md)
which uses one lift and requires characteristic zero.

### A tree alone supplies both inputs

Use the [Kronecker subcategory on a tree](2026-12-25-121630-moving-the-kronecker-pair-inside-a-hereditary-algebra.md#3-where-the-exceptional-pair-comes-from-on-a-tree)
with its [ordinary transpose construction](2026-12-25-123234-two-syzygies-and-an-elementary-regular-test-for-the-change-of-period.md#4-the-second-circle-on-a-non-dynkin-tree).
Here H₀ denotes the ambient hereditary algebra, p is
the extending leaf, j the final embedding, Y_i=jX_i and
M_i the inflations over H₀⋉N. Here i denotes time, with
the parameter multiplied by q. Take the same M₀ twice.
The transpose calculation there gives the four Ext and End
hypotheses. We give the line test explicitly.

* Without a full turn of reflections, Y₀ has a line at p.
* If a full turn of source reflections is used, write j₀ for
  the embedding before this turn. One can use the projective
  at p as test. In fact, using the notation of the transpose
  construction and Q=Ext¹_{H₀}(P,H₀) there,

      Hom(M₀,H₀⋉N) = Hom_{H₀}(Y₀,N)
                    = Hom_K(X₀,σQ)
                    = Ext¹_{H₀}(Y_{−1},H₀)

  as right H₀-modules, with K the Kronecker algebra. The first
  equality uses Hom(Y₀,H₀)=0, the second full faithfulness,
  the third the pullback formula of that calculation. Its
  dimension at p equals the dimension at p of τ Y_{−1},
  by the transpose formula. This is one, since the turn of
  sink reflections undoes the source turn on j₀ X_{−1}.

  For the dimension assertion alone let E₀ have entries δ_{ij}
  minus the number of arrows i→j. If y is the dimension vector
  of Y_{−1}, that of τ Y_{−1} is −E₀⁻¹ E₀ᵗ y. Indeed the
  projective vectors are the columns of E₀^{−t}, and Hom from
  Y_{−1} to any projective vanishes. The Euler formula gives
  exactly this column of Ext dimensions. The same vector
  results from a sink turn, since at the step changing i the
  new coordinate is minus y_i plus the old coordinates on
  incoming neighbors and the new ones on outgoing neighbors
  in the original orientation. These equations read
  E₀ z=−E₀ᵗ y. Thus the test at p follows directly from
  the inverse kernel and cokernel operations. Higher Ext
  to that projective is zero by the cited regular test.

This uses only the chosen tree on both sides, including when
the tree has no automorphism moving its Kronecker points.

## 7. A wider choice of periodic factor

Periodicity of S itself can be dropped. It suffices to take
a finite-dimensional self-injective D, a module S and an
idempotent e satisfying

    End_D(S)=k,        dim eS=1,        pd_D S=∞,
    Hom_D(S,Q_j)=0     for 0≤j≤d

on a projective resolution Q of S. Use a twisting automorphism
fixing e, with σS≃S, such that the resulting θ−1 is invertible
on every positive Extⁱ(S,S). Normalize the isomorphism to be
the identity on eS. All assertions above then hold with the
graded ring [S,S] instead of k[t] in §§2–5. Indeed (5) keeps just the
pair of equal constants and the full two copies in each
positive degree. The matrix in (10) now has columns (1,1)
and (1,θ). The regular tests use just the indicated Hom
vanishings. This version has no further field assumption.

For instance take any finite-dimensional nonnegatively graded
self-injective algebra D' with degree-zero part k and nonzero
radical. Grade modules modulo l, where l>(d+1)b and b is the
highest nonzero internal degree of D'. This is an ordinary
algebra D with l vertices. Its blocks from i to j are the
components of D' in degrees congruent to j−i and multiplication
is that of D'. Use S the residue field in degree zero and e
its idempotent.

Here are the verifications. The positive ideal is the radical
by nilpotence and the degree-zero quotient. The graded free
modules on one generator in each residue are the indecomposable
projectives. They are injective since for a graded inclusion
one may extend after forgetting the grading and then take the
degree-zero component of the extension map. The simple S is
nonprojective and thus has infinite projective dimension.
The socle of D' has only positive degrees, since a nonzero
element of degree zero is a unit. In an integer-graded minimal
resolution of S, the generators in position j have degrees
between j and jb. Indeed they lift a basis of the top of
a kernel in the radical of the preceding projective. Reducing
degrees modulo l gives a resolution over D. The socles through
position d still avoid residue zero, as required.

Finally scale the homogeneous elements of degree r of D'
by q^r. This acts on each matrix block and fixes S. On
positive self-Ext the eigenvalues are q^m or q^{−m} for
positive generator degrees m. To see it, untwist the graded
resolution by multiplying homogeneous vectors by the inverse
scaling in their degree. Maps to S read just the generators
of residue zero, in strictly positive integer degrees in every
positive position. Thus no eigenvalue is one. This proves the
claim over any field with an infinite-order unit, including
positive characteristic. The oriented cycle used throughout
is the case of the graded dual numbers.
