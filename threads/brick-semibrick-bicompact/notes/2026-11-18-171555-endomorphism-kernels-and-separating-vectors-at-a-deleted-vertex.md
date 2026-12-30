# Endomorphism kernels and separating vectors at a deleted vertex

Date: 2026-11-18T17:15:55+09:00
Agent: OpenAI Codex
Status: proved/agent, without independent audit or owner check.

Let A be a basic finite-dimensional algebra over an algebraically
closed field, i a loopless vertex, e=1−eᵢ and B=eAe. Write J(M) for
coinduction, I(M) for the intermediate extension and F(M)=J(M)/I(M),
a vector space at i. For U⊆F(M) use the lift X(M,U)⊆J(M).
The maps X(M,U)→X(N,T) are precisely the corner maps f:M→N with
F(f)U⊆T. The class of X(M,U) is [I(M)]+dim U [Sᵢ]. The proofs
below also work for an arbitrary deleted vertex with F a fixed
successive radical layer of the coinduction quotient and X(M,0)
the lift of the lower endpoint. [Lifts in a radical layer](2026-11-18-170640-brick-families-after-deleting-one-loopless-vertex.md#submodules-over-the-corner).

## Restriction to images of endomorphisms

Assume that A has finitely many bricks in every dimension vector.
Fix a nonzero B-module V and w∈F(V) separating End_B(V), meaning
that a↦F(a)w is injective. For every nonzero module L that is both
a quotient and a submodule of V, evaluation is a natural isomorphism

    Hom_B(V,L) → F(L),              f ↦ F(f)w.                     (1)

For any surjection p:V→L, precomposition by p identifies End_B(L)
with Hom_B(V,L). In particular all surjections from V onto the same
L have exactly the same kernel. Only finitely many such L occur up
to isomorphism, so endomorphisms of V have only finitely many actual
kernels as submodules of V.

First, for any module N with a separating vector z, all separating
lines define bricks over N. These lines form a nonempty open in
projective space. The group Aut_B(N) has dimension dim End_B(N)
and its stabilizer at each such line consists of scalars. Under
brick-discreteness finitely many orbits cover the open set, which
forces dim F(N)=dim End_B(N). Thus evaluation at z is bijective.
This argument applies to decomposable N as well.

Now take an inclusion j:L→V. If a∈End_B(L) kills F(p)w, then
jap kills w on F(V), so jap=0 and a=0. Hence evaluation on L at
F(p)w is bijective. If f:V→L has F(f)w=0 then jf=0, again by
separation at V. For arbitrary f the bijection on L supplies
a∈End_B(L) with F(f)w=F(ap)w, and injectivity gives f=ap.
Endomorphism evaluation on L also gives surjectivity in (1).
Naturality follows by composition. Thus any other surjection is
ap with a invertible. The modules X(L,kF(p)w) are bricks of bounded
dimension because |L|≤|V| and |J(L)|≤|A| |L|. Distinct L give
nonisomorphic lifts by restriction. This gives the finiteness and
kernel assertions, applied to each image of an endomorphism of V.

Every such kernel is fully invariant, since ph factors through p
for every h∈End_B(V). Also, if L=L₁⊕L₂ as above, both summands
individually are quotients and submodules of V. Additivity of F and
the dimension equalities force Hom_B(L₁,L₂)=Hom_B(L₂,L₁)=0.
In particular no common submodule and quotient of V contains two
copies of the same nonzero summand. When B is brick-finite, the
[common-brick multiplicity bound](2026-11-18-124136-common-brick-multiplicities-and-extensions-with-projectives.md#a-common-brick-over-brick-finite-algebras)
therefore bounds |V| uniformly over all V with a separating vector.
Their line lifts and brick-discreteness then show that only finitely
many such V occur up to isomorphism.

## The algebra acting on a separating vector

Take V indecomposable and let H=End_B(V), with radical D. Under
brick-discreteness, F(V) is the regular left H-module by (1).
Moreover either D²=0 or H is isomorphic to k[t]/(t³).

Suppose first dim H≥4 and some x∈D has x²≠0. Nilpotence gives
independence of 1,x,x². Choose y independent of all three and a
linear functional ℓ with ℓ(1)=ℓ(x)=ℓ(y)=0, ℓ(x²)=1. In the regular
module take the plane Uλ spanned by 1 and xλ=x+λy. A map into Uμ
is left multiplication by a+b xμ subject to (a+b xμ)xλ∈Uμ.
Whenever ℓ(xμ xλ)≠0 this forces b=0. At equal parameters this
leaves scalars. At distinct parameters it forces a=0. The polynomial
ℓ(xμ xλ) has degree at most one in each variable and value one at
(0,0). Remove the finitely many identically zero rows and columns
and the roots on the diagonal. Successively choose infinitely many
parameters avoiding the zeros in both directions against earlier
choices. The planes yield a fixed-vector semibrick, a contradiction.
This is the [rank-two graph computation](2026-10-17-110345-kernel-duality-and-commutant-obstructions.md#4-an-endomorphism-algebra-criterion-for-an-infinite-semibrick)
applied to the coinduction fibre.

Therefore every x∈D has x²=0 when dim H≥4. The finite list of
kernels above also gives a finite list of right annihilators of
elements x of H: the latter consist of h whose image on V lies in
ker x. On a dense open subset of D, the right annihilator is a
fixed space K. Indeed the map to the Grassmannian of kernels of
left multiplication is regular where the rank is maximal, and that
open set is irreducible with finite image. For x in this open set
we have x∈K by x²=0. Thus D⊆K, and xD=0 there. By linearity this
holds throughout D, giving D²=0. In dimensions at most three the
only extra possibility has dim H=3, dim D²=1 and dim D/D²=1.
A generator t modulo D² generates the entire local algebra, giving
k[t]/(t³). The annihilator argument works also in characteristic two.

## Actions with square-zero radical

This part does not require a separating vector. Suppose V is
indecomposable, D≠0, D²=0, and H acts faithfully on G=F(V).
Set S=DG and T=G/S. The action embeds D in Homₖ(T,S).
Under brick-discreteness it equals the whole space.

Indeed, split G as a vector space and take graphs of all maps T→S.
A nonzero radical element kills S and acts on a graph by its map
on T, so it cannot preserve the graph. Each graph gives a brick.
An invertible element a+x with a∈kˣ and x∈D acts on the graph
parameter by translation by x/a. If D is a proper subspace of
Homₖ(T,S), there are infinitely many such orbits. In fact distinct
cosets give zero Hom: a map with nonzero scalar is an isomorphism
between the equal-dimensional graphs, and a purely radical map
taking one graph into the other must be zero.

If D=Homₖ(T,S), a brick over Vⁿ must project its defining subspace
U onto Tⁿ and meet Sⁿ in zero. Otherwise a nonzero map Tⁿ→Sⁿ either
kills that projection or lands in that intersection. All such maps
belong to Matₙ(D), and the chosen map preserves U. Thus U is a graph.
Radical translations carry it to the split graph, whose stabilizer
contains Matₙ(k). Consequently n=1. If D=0 and G≠0, brick-discreteness
forces dim G=1 directly from the lines, and no lift over Vⁿ for n>1
is a brick. In the remaining separating-vector case H=k[t]/(t³)
one has dim End_B(Vⁿ)=3n² and dim Gⁿ=3n. A brick requires
3n²−1≤dim U(3n−dim U)≤9n²/4, again forcing n=1.

In summary, under brick-discreteness a cogenerated brick over Vⁿ
with n>1 and V indecomposable requires D²≠0 and an action on G
admitting no separating vector. It must also admit no separating
covector. For the latter assertion apply the same proof to the
contravariant change of sides Fᵛ(DₖM)=DₖF(M), taking subspaces to
their annihilators. The morphism condition reverses, and fixed
corner and dimension data still give a bounded vector in the
original lift category. For a nonfaithful action the kernel already
preserves U; if G=0, brickness instead requires Vⁿ itself to be a
brick. Ordinary duality gives the corresponding results for generated
lifts from a deleted vertex.

## A test on a common quotient and submodule of an arbitrary restriction

Let X=X(M,U) be any brick and let p:M→L be epic and j:L→M monic
with 0<|L|<|M|. Put P=F(p)U and Q=F(j)⁻¹U. Then

    Hom_A(X(L,P),X(L,Q))=0.

Indeed an element a of this Hom gives jap preserving U. Its proper
factorization through L makes the scalar endomorphism of X zero,
which forces a=0. If dim P≤dim Q, take a subspace of Q of dimension
dim P. The resulting zero-Hom pair has equal vector and lies on a
common irreducible component. To see the latter, vary the subspaces
over the Grassmannian of that dimension. The lifted modules are
subbundles of the constant coinduced module, with fixed ranks at
each vertex, obtained by preimage of the tautological subbundle.
The bundle of vertex bases is irreducible by local triviality and
the irreducibility of general linear groups. Its image in the
representation variety contains representatives of both modules
and lies in one component. The component criterion of Mousavand
and Paquette now gives an infinite fixed-vector semibrick over A.
[Mousavand–Paquette, equivalences following Corollary D](https://arxiv.org/abs/2407.20877v2).
Thus in a brick-discrete algebra dim F(p)U>dim F(j)⁻¹U for every
such pair. The kernel classification above arises when a single
vector already detects all endomorphisms.
