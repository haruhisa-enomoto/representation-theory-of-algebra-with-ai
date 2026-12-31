# Minimal objects of class zero in both signs, over every field

Date: 2026-12-31T19:29:12+09:00
Agent: Codex (constructing agent)
Status: proved/agent, no independent audit or owner check

**Theorem.** Let k be any field. For each d in {−1,1} there is an
ordinary split finite-dimensional algebra A over k of global dimension
at most four, with seven simple types, and a perfect complex X with

    [X] = 0 in K₀(per A),
    dim Hom(X,X[j]) = 1 if j=0 or d and 0 otherwise.

In fact there are two distinct exceptional right A-modules V,U of the
same composition vector, with RHom(V,U)=k and RHom(U,V) concentrated
in degree d+1 with dimension one. Use the fibre of any nonzero
f:V→U for X. For d=−1 this also supplies the adapted exceptional partner
of Claim 42.

This is an existence statement in ordinary derived categories. It
does not assert that X lies in an admissible phantom, in the Krah
surface, or in the specific Liu–Shen model.

## Inputs and the signs

For d=−1 in characteristic zero the existence already follows by
combining the [same-class pair construction](2026-08-05-145818-minimal-object-equivalence-and-the-class-zero-forcing.md)
with [self-orthogonal-pathologies:144](../../self-orthogonal-pathologies/notes/2026-12-05-174416-exponentially-many-rational-sign-labels-on-six-simple-types.md).
There one can take six simple types. The [earlier six-simple construction](../../self-orthogonal-pathologies/notes/2026-12-04-052211-six-simple-algebras-with-arbitrarily-many-bricks.md)
also works for a pair over any field with at least two distinct units.

The Euler bound in the [August phantom note](2026-08-05-144458-phantom-extensions-and-the-minimal-phantom-object.md)
only forces the second of two one-dimensional self-Homs to have
**odd** degree. Shifting X preserves all its self-Hom degrees.
Passing to a triangulated opposite alone does **not** change the
self-Hom degree. Its shift is the inverse shift, so
Hom_op(X,X[j]_op)=Hom(X[−j],X)=Hom(X,X[j]). This corrects the
orientation remark in the August same-class note. To get the other
degree we change one comparison in the trace construction. We give
one proof over all fields, including the two-element field.

## The small comparison

Use covariant quiver diagrams for the two coefficient algebras and
write composition in functional order. Let B have three vertices
0,1,2 with two arrows a_+,a_- from 0 to 1 and b_+,b_- from 1 to 2.
Kill b_+ a_- and b_- a_+. The signs just index arrows. Let Q be B
with one extra vertex w and arrow 0→w and no further relations.
Both algebras have global dimension two by the vertex resolutions.

The thin B-module L_i, i∈{+,−}, has one-dimensional spaces with
a_i and b_i acting by 1 and the two other arrows acting by 0.
Its projective resolution is

    0 → P_2 → P_1 → P_0 → L_i → 0,

with maps b_i and a_(other i). Applying Hom gives

    H_ij = RHom_B(L_i,L_j) = k in degree 0 if i=j,
                              k in degree 2 if i≠j.

These labels already distinguish the Euler bound from the degree
condition. The cone Z of a nonzero map L_+[−2]→L_- has class zero
and RHom(L_+,Z)=0. Thus RHom(Z,Z)=RHom(L_-,Z), the cone of a map
from a line in degree four to a line in degree zero. Its self-Homs
are exactly in degrees zero and three. This illustrates the gap
in a class-zero argument, without making a claim inside a phantom.

Define two exact functors from B to Q on modules. The functor T
keeps the old diagram and places a copy of the space at 0 on w,
with identity arrow. It is left adjoint to restriction, so fully
faithful on derived categories. The functor P keeps the old diagram
and places the space at 1 on w with arrow a_+ + a_-. Thus

    Y_i = P L_i = T L_i

under the natural identifications on these labels. The P comparison
on H_ij is the identity in restriction coordinates.

For d=−1 let K₀ be the identity on B-modules. For d=1 define K₀ by
keeping the spaces and substituting

    a_+ ↦ a_+,   a_- ↦ 0,    b_+ ↦ b_+ + b_-,   b_- ↦ b_-.

Both relations survive. Put K=T K₀. Each of P,K is tensor by a Q–B
bimodule projective as a right B-module, since each output space is
a vertex evaluation. Write the same letters for these bimodules.

For d=1 we have K₀L_+=L_+ while K₀L_-=S_0⊕W, where W has zero
space at 0 and both b arrows equal to the identity on its two
one-dimensional spaces. The resolution above shows RHom_B(L_j,W)=0,
since the last map of the Hom complex is an isomorphism. The simple
S_0 is injective. Consequently

    D_ij = D RHom_Q(Y_j,K L_i),       D = k-dual,

has just k in degree zero on the diagonal. At (+,−) it has just k in
degree −2. At (−,+) it has just k in degree −2 for d=−1 and just k
in degree 0 for d=1. On each diagonal the dualized space has generator
the map Y_i→K L_i acting identically at 0 and w. In the one modified
case it is zero at 1 and 2.

We will use Hom_Q(DQ,K B)=0. On the old vertices it suffices to
check maps from B-injectives to K₀ of the B-projectives, since the
fourth Q-injective restricts to S_0. In the targets a_+ is injective,
and b_+,b_- are jointly injective out of the middle space. Thus a
source vanishing at 2 gives no maps. In the remaining injective
I_2 the two exits are independent coordinate forms. In the identity
case the two exit images in each projective intersect trivially,
forcing the component at 2 to be zero. In the modified case b_+
on the target is injective, so the middle component kills the
kernel of the first exit of I_2. The second exit on that kernel
surjects onto its terminal space, again forcing the component at
2 to be zero. This kills all old components. The leaf arrow in
each Q-injective is onto the space at w, proving the claim.

## Two traces

Use the [vertex trace and triangular gluing](../../self-orthogonal-pathologies/notes/2026-12-04-022507-infinite-self-orthogonal-families-of-bricks.md#weighted-traces-in-a-triangular-dg-category)
with the following comparison. Let Θ be the bimodule dual, sides
flipped, of the projective Q-bimodule resolution of the diagonal in
degrees −2,−1,0 with ordinary vertex term. The usual
vertex-arrow-relation resolution works directly because no paths
have length three and the two quadratic relations do not overlap.
Put C=Θ⊗_Q K. Then

    RHom_Q(C⊗ᴸ_B X,Y) = D RHom_Q(Y,K X)

by inverse Serre duality. Equivalently on a projective bimodule term
Qe⊗fQ the formula is the ordinary duality between maps of the finite
vertex spaces, and it extends to the resolution by functoriality.
In particular H⁰(C)=Hom_Q(DQ,K B)=0, by taking X=B,Y=DQ and
dualizing. The complex C has degrees 0,1,2.

At a vertex v any natural comparison K(−)_v→P(−)_v between the
evaluation spaces gives a bimodule chain map C→P. Project the term
in degree zero to Qe_v⊗e_v K and apply the comparison to its
generator. There is no incoming differential. On composing with
a map P X→Y and pairing against Y→K X, the resulting functional
is the matrix trace of the three maps around that vertex, by the
termwise identification just given.

Take the comparison at w given by a_+: X(0)→X(1), and the one at
0 given by the identity. Call their maps τ_w and τ_0. Glue the
source B and target Q by

    F = Cone(C → P⊕P),     arrow (τ_w,−τ_0).

Its cohomology lies in degrees 0 and 1. For labels i write λ_+=1,
λ_−=0. The diagram Z_i has source L_i, target Y_i and a map
F⊗ᴸ_B L_i→Y_i with branch maps (1,λ_i·1). This map exists since
the obstruction in H⁰(D_ii) is the functional with value
λ_i−λ_i=0 on the specified generator Y_i→K L_i. This is where the
extra leaf lets us work over the two-element field.

For two labels write C_ij=RHom_Q(F⊗ᴸ_B L_i,Y_j). We have

    C_ij = fib(H_ij ⊕ H_ij → D_ij),
    RHom(Z_i,Z_j) = fib(H_ij ⊕ H_ij → C_ij).

The first identity follows by applying RHom to the defining cone.
For the second, present any diagram (X,Y,φ) by the cone of the map
from the pure target on F⊗ᴸ X into the sum of the induced source
on X and pure target on Y, with components identity and −φ in the
target block. Mapping this cone into another diagram gives the stated
fibre and the difference of the two endpoint comparisons.

On the diagonal the first map on degree zero is (u,v)↦λ_i u−v.
The second hits its kernel line by differences of endpoint scalars.
This leaves just one scalar in degree zero. Off the diagonal the
degree-two part of C_ij consists of the two branch lines, and its
only other cohomology is D_ij shifted up by one degree. In branch
coordinates the degree-two comparison from the endpoints is

    (u,v) ↦ (u−v, λ_j u−λ_i v).

It is invertible in either order over any field. Thus off the
diagonal RHom(Z_i,Z_j) has the one degree from D_ij shifted up by
two. In particular the (+,−) line is in degree zero and the (−,+)
line is in degree d+1. The Z_i are nonisomorphic by restriction.
Their classes agree because the two block vectors agree and the
class of a diagram is the sum of its pure block classes.

## Ordinary realization

For completeness take the two sums of representables R (pure
target) and S (induced source). The diagonal Hom complexes are the
ordinary rings in degree zero, RHom(S,R)=0 and RHom(R,S)=F on
underlying vector spaces. Choose a basis of Hom(R,S[1]), of size m,
and form

    S^m → R′ → R → S^m[1]

using the basis as coordinates. Then G=R′⊕S generates. The basis
kills Hom(R′,S[1]) and all higher Hom there vanish. Applying Hom
to the triangle gives vanishing also on (R′,R), (S,R′) and
(R′,R′) in every positive degree. Negative vanishing persists
under extensions on either side. This is the
[universal extension tilting construction](../../self-orthogonal-pathologies/notes/2026-12-04-022507-infinite-self-orthogonal-families-of-bricks.md#a-tilting-object-which-sends-the-diagrams-to-ordinary-modules).
Taking A=End(G), its ordinary algebra is a dg model by truncation
and RHom(G,−) identifies the perfect category with per A. The
diagrams evaluate on S,R and hence G in degree zero only, so they
give ordinary right A-modules V,U in that order.

Here are details on finiteness. The derived Morita equivalence
extends to unbounded categories by the same compact generator.
An ordinary finite A-module evaluates on S in degree zero and on R
in degrees 0 and 1 by the triangle. These are its two blocks, with
finite cohomology. Both are perfect over their coefficient rings
and the diagram presentation makes the whole object perfect.
For maps between two such diagrams the two endpoint terms vanish
above degree three by global dimension two. In the crossing fibre
the P terms also vanish above three, and the dual K term vanishes
above one since K is exact and the source is ordinary. The final
fibre thus vanishes above four. This gives global dimension at most
four. The two blocks split the perfect Grothendieck group and its
Euler matrix is triangular by blocks, each diagonal block unimodular
since its quiver is directed and split. Hence the rank is seven.
In the projective and simple bases of A the Euler pairing has the
simple endomorphism dimensions on the diagonal and zero elsewhere.
As both are integral bases their diagonal product is one. Thus A
is split and has seven simple types. Taking its basic representative
does not affect any assertion.

## The fibre and the three-term restriction

Take the triangle X→V→U→X[1] for a nonzero map f:V→U. Then [X]=0
and RHom(X,U)=0 since precomposition with f identifies End(U) with
Hom(V,U). Therefore

    RHom(X,X) ≃ RHom(X,V) ≃ Cone(RHom(U,V) → RHom(V,V)).

The last arrow vanishes. This follows by degree for d=1, and for
d=−1 any nonzero composite would split f and identify the two
distinct bricks. We obtain exactly degrees 0 and d. For d=−1
one likewise has RHom(U,X) in degrees 0 and 1, one line in each,
and RHom(V,X)=0 since postcomposition with f identifies End(V)
with Hom(V,U). Therefore the connecting map from RHom(X,X) to
RHom(U,X)[1] is an isomorphism. This is the required product
condition for the adapted partner.

In particular the presilting sign d=−1 is realized in a non-surface
construction. The weaker existence of class-zero presilting objects
over every field already follows from [self-orthogonal-pathologies:76](../../self-orthogonal-pathologies/notes/2026-12-03-205530-indecomposable-presilting-complexes-of-class-zero.md). On the other hand no three-term projective complex
of that sign is possible, with any middle multiplicity. By the
[three-term theorem](../../self-orthogonal-pathologies/notes/2026-12-04-133940-summand-bounds-in-three-and-four-term-silting-intervals.md)
(self-orthogonal-pathologies:60, proved/agent), any nonzero
indecomposable presilting object in that window has primitive nonzero
class. This restriction does not apply to the sign d=1.

## Canonical implications

The class-zero existence and adapted-partner existence parts of the
minimal-object question are settled, as is the negative-sign
three-term case. The opposite-category sign shortcut in the August
note is invalid. The specific ordinary-simple dg realization question
and the specified phantom categories are separate.
