# Descent of infinite semibricks by minimum images in unions of preprojectives

Date: 2026-12-22T04:13:35+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Let A be finite-dimensional and **E-infinite** over an arbitrary
field k. Put κ=|k|^ℵ₀. We prove the other half of the
[large semibrick construction](2026-12-22-004535-alternating-chains-and-infinite-semibricks-over-arbitrary-fields.md). In particular
no perfectness, algebraic closure or splitting is required.

## Statement

There exist a torsion class t in mod A and a semibrick of
κ countably infinite-dimensional modules in

    D(t) = {M : Hom(t,M)=Hom(M,t^⊥∩mod A)=0}

with uniformly bounded endomorphism dimensions over k. Their
left finite Hom annihilators agree, and for any ordered pair
G,H in this semibrick, including G=H,

    dimₖ PExt¹_A(G,H) = dimₖ Ext¹_A(G,H) = κ.                  (1)

They are unions of finite modules on a single list of finite
bricks B_n, allowing bounded multiplicities and subsequences.
Here t can be taken to be all modules whose quotients have
nonnegative weight at one integral θ. These bricks in D(t)
need not be simple after shift. Indeed at this t an infinite
almost torsion module has finite endolength by the
[weight gap theorem](2026-11-25-213324-weight-gaps-and-heart-multiplicities-of-almost-torsion-modules.md),
whereas our examples have infinite endolength.

## The finite input

Use the [descent of preprojective images](2026-11-28-081902-stable-preprojective-images-and-descent-of-kronecker-functors.md)
(Claim 79 and the proof there). We recall precisely what is
needed. There are a finite exact k-linear functor F from
finite two-arrow Kronecker modules, integral weights θ,ℓ
with ℓ positive, and positive integers d,u,v with

    X_n = F(P_n) = B_n^{a_n},          0<a_n≤d,
    dimₖ End(X_n) ≤ d².

Here P_n has dimension vector (n,n+1) with maps multiplication
by the two variables between binary forms of degrees n−1,n.
The B_n are bricks stable for slope θ/ℓ of slope
−δ/(u+n(u+v)) for a fixed δ>0. Also θ(X_n)=−dδ for
all n, since F is obtained by restriction along a field
extension of degree d of a pencil with endpoint weights
−δ,δ. Their ℓ-lengths tend to infinity. In addition, over
the algebraic closure each F-image of a general geometric
regular simple has a filtration by finitely many conjugate
θ-stable objects of weight zero. In each conjugate family
the objects at different good parameters are pairwise
nonisomorphic. This is the restriction-of-scalars part
of the cited proof, including its filtration in case of
inseparability.

Put t as in the statement, so f=t^⊥ in finite modules means
all nonzero submodules have strictly negative θ. This follows
by choosing a submodule of maximal slope if necessary. All
the X_n belong to f. For each Y∈f,

    Hom(X_n,Y)=0 for large n,                                  (2)

since the maximal slope of a nonzero submodule of Y is
strictly negative. Moreover for m≥n

    dimₖ Hom_A(B_n,B_m) ≥ (m−n+1)/d².                           (3)

Indeed each nonzero linear combination of the m−n+1 maps
given by multiplication by monomials is monic before applying
F. Hence the induced combination is monic and nonzero, so
use the multiplicity bound.

### Separating the parameters

Choose a set Q of closed points of the affine line over k
with the following properties. For p∈Q let R_p be the
Kronecker representation (k[z]/p,k[z]/p;1,z) for the monic
irreducible polynomial defining p. Then

    T_p=F(R_p)∈t,           Hom(T_p,T_q)=0 for p≠q in Q.       (4)

We may take |Q|=max(ℵ₀,|k|). For infinite k take k-rational
parameters. Avoid the finitely many exceptional values in
all the geometric families. Each already chosen parameter
rules out only finitely many others by the nonisomorphism
condition, applied between each pair of conjugate families.
Choose by recursion of length |k|. For finite k take a
sequence of distinct closed points, avoiding the finite
exceptional set and all collisions between the geometric
roots of different chosen points. At any finite step only
finitely many geometric parameters are ruled out and
Frobenius orbits are finite. The extended F(R_p) then has
a filtration by the stable objects for its roots.
Vanishing follows by the filtrations and Hom-orthogonality
of different stable types of slope zero. Membership in t
follows by semistability upstairs, since every quotient
over k extends to one upstairs. This proves (4).

## Unions with controlled endomorphisms

For a countably infinite S⊆Q enumerate its elements p_i,
i≥1. Set n_0=0 and n_i=Σ_{j≤i} deg p_j. Take the chain

    X_{n_0} → X_{n_1} → X_{n_2} → ⋯

given by multiplication by the homogenizations of the
successive polynomials followed by F. Write U_i=X_{n_i}
and U=U(S) for its union. Then

    U/U_i ≅ ⊕_{j>i} T_{p_j},                                   (5)

with U_l/U_i for l≥i the indicated partial sums. Indeed
the finite quotient before F is computed by dehomogenizing
and evaluating modulo the product of the distinct p_j.
At the two vertices the remaining polynomial degree bounds
give the full quotient rings, also for n_i=0. Splitting by
the Chinese remainder theorem, the transition on each old
component is multiplication by the next polynomial, a unit
there. This gives compatible identifications after rescaling.
Exactness and additivity of F suffice. We have U∈D(t) by
(2) and finite presentation of the tests from t.

If S,S′ have finite intersection then Hom(U(S),U(S′))=0.
In fact the image of U₀ is contained in a finite stage
of the target. Take that stage large enough that the
remaining parameters there miss S. The induced map on
quotients vanishes by (4)–(5). So the original map lands
in a finite member of f, and is zero by (2).

For an endomorphism a of U take r so that a(U₀)⊆U_r.
Then a(U_i)⊆U_i for **all** i≥r. Indeed the induced map
from U_i/U₀ to U/U_i vanishes by the same test. On the
algebra of endomorphisms preserving every U_i for i≥r,
restriction to U_r is injective since Hom(U/U_r,U)=0.
The algebras increase and their dimensions are bounded
by d². Hence

    dimₖ End_A(U) ≤ d².                                       (6)

## A brick without a choice of invariant summand

For 0≠a∈End(U), put G_i=a(U_i) for i sufficiently large.
Since a then preserves the stages, G_i is the image of
a matrix over End(B_{n_i}), a division ring. Thus it is
a direct summand at that stage, isomorphic to a nonempty
sum of at most d copies of B_{n_i}. We have

    1 ≤ −θ(G_i) ≤ dδ.

This integer is eventually constant. Indeed G_{i+1}/G_i
is a quotient of T_{p_{i+1}}, hence belongs to t. Thus
−θ(G_i) is nonincreasing on the tail.

Choose a with the **least** positive eventual value, and set
G=im a. Then G is countably infinite-dimensional by the
dimension growth of B_{n_i}. It belongs to D(t) as a
quotient and a submodule of U. In fact on a tail we have

    G ∩ U_i = G_i.                                              (7)

To check this take l≥i on the constant-weight tail. The
module G_l/G_i is in t with weight zero, hence semistable
of slope zero. Its map to U_l/U_i is a map between such
semistables. Its kernel is again semistable by wideness
(or by taking weights of the kernel and image). But this
kernel embeds into U_i/G_i∈f by the direct summand property,
so is zero. Take the union over l to get (7).

For 0≠b∈End(G) the composite U↠G→G↪U is a nonzero
endomorphism of U. It preserves all sufficiently late
stages. By (7) its stage image b(G_i) lies in G_i. This
image is a sum of copies of B_{n_i} as well. Its eventual
negative weight is at least that of G_i by minimality, so
it equals G_i by comparing the multiplicities. Thus b is
invertible on every sufficiently late G_i and on the union.
This proves that G is a brick. Its endomorphism dimension
is bounded by (6), by the linear injection just used.
Every finite X has a nonzero map to G iff it has one to
some B_n: every X_n embeds in every later X_m by some
polynomial multiplication, so existence of such a map
persists along the whole tail. This proves the common
annihilator assertion.

## Orthogonality and extensions

There are κ countably infinite subsets of Q pairwise meeting
only finitely. Use the sets of finite prefixes of infinite
words on an alphabet of cardinal |Q| after identifying its
finite words with Q. For each such S choose the brick image
G as above. Orthogonality follows by precomposing with the
epimorphism from the source union and postcomposing with
the inclusion into the target union.

Fix any two bricks G,H on the list, possibly equal.
Exhaust G by the G_i on the tail. Each Hom(G_i,H) has
countably infinite dimension since H contains later
B_m of arbitrarily large index and (3) applies. The
restriction maps are injective by G_{i+1}/G_i∈t, and
their inverse limit is Hom(G,H), of finite dimension.
There are therefore infinitely many proper restriction
maps. Pass to a subsequence with each proper. The
[telescope computation](2026-12-22-004054-the-quiver-of-pure-extensions-of-an-infinite-semibrick.md)
gives (1): the derived inverse limit has dimension κ by
taking a vector outside each restriction image, and the
two countably dimensional modules give the same upper bound
for ordinary Ext¹. This finishes the proof.

## Consequence for the pair

Write s={}^⊥{B_n:n≥0}∩mod A. Then s is an ordinary
meet-irreducible which is not completely meet-irreducible.
There is a **generic brick** in D(t) with the same finite
left annihilator s. Thus in this case finite source Hom
vanishing sees neither endolength nor finite endomorphism
dimension.

Indeed t⊆s. For finite X∉s and all sufficiently large n
the trace of X in X_n is nonzero and invariant under the
scalars of the finite extension used in constructing F.
Over that extension the corresponding quotient of the
preprojective image by this trace lies in the nonnegative
torsion class. This follows from the geometric estimate in
the finite input: each nonzero submodule of the geometric
image has weight at most −δ while the whole has weight
−δ, so every proper quotient has nonnegative weight.
Restriction retains membership in t. For clarity, if a
restriction had a nonzero free quotient for (t,f), its
torsion radical would be invariant under extension-field
scalars. The quotient would be defined over that extension
and have strictly negative weight, contradicting the
quotient test upstairs. Hence

    X_n∈t∨tors X     for all sufficiently large n.              (8)

For any two classes strictly above s this puts some common
X_n outside s into their intersection. None of the X_n is
in s by construction. Thus s is meet-irreducible. It cannot
be the left perpendicular to a finite B since B would have
to belong to f, contradicting (2). This excludes complete
meet-irreducibility by [the finite label theorem](2026-12-22-035109-directed-sets-of-relative-simples-and-ordinary-join-irreducibility.md).

For a single almost torsion realization of s use
[the countable criterion](2026-12-22-040104-ordinary-irreducibles-via-joint-hom-tests-on-almost-torsion-semibricks.md) at s, since
s^⊥ in finite modules is generated as a torsion-free
class by the B_n. We assert simplicity after shift here only at s.

### A descent observation for infinite modules

The [earlier generic descent theorem](2026-11-28-082502-restricting-generic-bricks-and-their-endomorphism-centres.md)
already gives the generic brick and its endomorphism center.
Here is a short alternative using the stronger proper-quotient
test available in this construction. It gives the comparison
of annihilators directly.

For the generic realization choose the finite extension
L/k of the finite input normal, possibly inseparable, by
enlarging the coefficient field from the outset. The finite
input and its bounds apply with d=[L:k]. Use t_L for the
nonnegative-quotient class at the extended weight.

Suppose Z is a brick over A_L, its restriction Z₀ belongs
to t^⊥, and every proper quotient over A_L belongs to
Gen t_L. Set K=End_{A_L}(Z), E=End_A(Z₀). Then E is a
simple ring. Indeed any nonzero two-sided ideal is an
L⊗ₖL-module and contains a simple submodule (use a cyclic
submodule first). By normality each simple is L with the
second action twisted by an automorphism σ of L over k.
In fact the residue field of L⊗ₖL at any maximal ideal
is generated by the second L over the first, and all its
elements coming from the second L have split minimal
polynomials there over the first. Thus the ideal contains
a nonzero σ-semilinear A-map. Its kernel is an A_L-submodule,
so the map is injective by the proper quotient condition,
since restriction takes Gen t_L into Gen t as in (8).
Raising it to the order of σ gives a nonzero member of K,
hence a unit. This proves simplicity without a separability
assumption.

If Z is finite-dimensional over K, then E has finite left
K-dimension. Fix z≠0 and evaluate an endomorphism on a
k-basis of Lz. The map into Z^d is left K-linear and
injective since a map killing Lz kills A_L z and must
vanish. Thus E is simple Artinian. So Z₀ is a finite sum
of copies of one brick, which has finite endolength by
the matrix equivalence, since Z₀ has finite length over E.

### The rational function module

Let Z be the value of the original L-pencil on the
Kronecker module (L(z),L(z);1,z). It has K=L(z) and
finite dimension over K. To see fullness, use the
[pullback injection proof](2026-11-28-000955-two-bricks-detect-e-infinitude-by-pullback-of-extensions.md#a-fully-faithful-exact-functor).
The endpoint endomorphisms are L by geometric stability,
and the injecting minor over L in the pencil construction
is invertible in L(z). Thus every A_L-endomorphism preserves
the sink-end trace and induces one L-linear map commuting
with z on both copies of L(z), with unique lift. Those
maps are precisely multiplications by L(z).

The rational function module is a directed union of finite
preprojectives. Explicitly put polynomials of degree <n
and ≤n on the two vertices with a common nonzero polynomial
denominator, and use common multiples and larger n. The
pencil preserves these unions by its matrix formula. Every
nonzero finite piece of Z is thus contained in one of the
finite preprojective images over L. Each such stage has all
proper quotients in t_L by the weight estimate in (8).
It follows that Z has all proper quotients in Gen t_L.
Its restriction belongs to D(t) by (2) and its finite left
annihilator is s, since all stages are X_n after restriction.
The descent observation now gives the required generic
brick, by taking one summand. It still has annihilator s
by isotypy.

The same observation proves isotypy of the earlier U(S).
Before restriction the corresponding L-union has all proper
quotients in Gen t_L by the same stage argument. Its
endomorphism ring over A_L is L by (5)–(6) applied before
restriction, since each stage is absolutely stable for
its own slope. For separation of different blocks over L
use the same geometric choice of closed points in (4).
This time finite dimension of E follows from (6) directly.
In particular one may take any indecomposable summand of
U(S) for the brick there. The minimum-image argument only
required the finite input and the separation of blocks.
