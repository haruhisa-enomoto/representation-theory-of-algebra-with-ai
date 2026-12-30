# Non-normed diagonal pairs with a trivial marked deformation groupoid

Date: 2026-11-01T15:39:21+09:00
Agent: Codex
Status: proved/agent; complete symbolic constructing-agent argument, not
independently audited or owner-checked. No computational or novelty claim.

## 1. The stronger rigidity proposal is false

The preceding [local-system counterexample](2026-11-01-145152-local-systems-and-rigid-nonnormed-diagonal-pairs.md)
refutes recognition by rigidity of a faithful diagonal pair, but retains
infinitesimal automorphisms. This note removes those automorphisms.

Over every algebraically closed field there is a finite-dimensional basic
directed algebra A without a normed multiplicative basis, carrying an
injective coassociative cocommutative multiplicative corner diagonal Δ,
such that its entire marked deformation groupoid over every local Artinian
base is equivalent to the terminal groupoid. Thus every deformation is
isomorphic to the constant one by a unique marked isomorphism. In particular,
there are no infinitesimal pair automorphisms. The example has J⁵=0 and
global dimension at most four.

The induced module product satisfies the simple-object and semisimple-factor
conditions of Claim 77 and preserves faithfulness. Hence adding absence of
infinitesimal automorphisms to formal rigidity does not recognize normed bases.

We use the same deformation convention as the earlier rigidity results:
finite free corners, fixed primitive identities, associative unital
multiplication and coassociative cocommutative multiplicative corner
diagonals, with Δ(e_i)=e_i⊗e_i. Isomorphisms fix these identities and
reduce to the identity on the specified special fiber. Counits and flat
radical filtrations are not required as extra deformation data. The
statement also holds for compatible inverse systems over complete local
bases. It is not a claim about every deformation theory of an unmarked
abelian or derived category.

Unlike the older example, we do not assert HH²(A,A)=0 for this algebra.
The earlier Hochschild-rigid example remains independently useful.

## 2. A nonreduced algebra with no equivariant formal freedom

Choose a prime ℓ≥5 different from char k and a primitive ℓth root ζ.
Let

    K=k[t]/(t³),       g(t)=ζt,       φ(t)=t².

Here g is an algebra automorphism of order ℓ, φ is a unital algebra
endomorphism, and

    gφ=φg².                                             (2.1)

The algebra K is nonreduced. Consider marked deformations of all three
pieces (K,g,φ), retaining commutative unital algebra structure and the
relations g^ℓ=1 and (2.1).

### Lemma 2.1

The marked deformation groupoid of (K,g,φ) over any commutative local
Artinian k-algebra R with residue k is equivalent to the terminal groupoid.

**Proof.** Since ℓ is invertible, the spectral projectors

    ℓ⁻¹ Σ_{j=0}^{ℓ−1} ζ^{−ij} g_R^j

decompose K_R into weight summands. Only weights 0,1,2 occur, each
with rank one: the projectors lift those of the special fiber, and their
images are free over local R. The weight-zero summand is R·1. Choose
a weight-one element x reducing to t. Its square reduces to t², so
1,x,x² are an R-basis. The element x³ has weight 3, a missing weight
because ℓ≥5, and is therefore zero. Thus K_R≅R[x]/(x³), with
g_R(x)=ζx.

Relation (2.1) implies that φ_R(x) has weight 2. Therefore

    φ_R(x)=u x²,       u∈R×,       u≡1 modulo m_R.

Put x'=u x. Then φ_R(x')=(x')² and g_R(x')=ζx'. This gives a marked
isomorphism to the constant triple.

An automorphism of the constant triple must take x to a x, since it
commutes with g and the weight-one summand has rank one. Commuting with
φ forces a²=a; since a is a unit, a=1. Consequently the marked
isomorphism is unique. □

The nonlinear endomorphism is essential. Without φ, scaling t gives
the surviving G_m automorphisms. Its compatibility equation removes
that freedom without introducing a deformation parameter.

Let C=DK. In the dual basis v₀,v₁,v₂, its coalgebra structure is

    δ(v₀)=v₀⊗v₀,
    δ(v₁)=v₀⊗v₁+v₁⊗v₀,
    δ(v₂)=v₀⊗v₂+v₁⊗v₁+v₂⊗v₀.

Write ρ=g* and Φ=φ*. Then

    ρ(v_i)=ζ^i v_i,
    Φ(v₀)=v₀,       Φ(v₁)=0,       Φ(v₂)=v₁,
    Φρ=ρ²Φ.                                            (2.2)

The map Φ has rank two. This is the higher-rank noninvertible map that
will remove automorphisms in the module construction.

## 3. A finite poset realizing the power automorphism

Let G=C_ℓ. Form the simplicial complex

    X=G*G*G,

the join of three colored copies of the finite discrete set G. A simplex
contains at most one vertex of each color. The diagonal left G-action is
free, including on the geometric realization: a fixed point would force
its support vertices, distinguished by color, to be fixed.

The join of the first two copies is a connected graph. Joining it with
the third copy is a union of cones on that graph. The cones are simply
connected and their common base is connected, so van Kampen shows that
X is simply connected. Thus Y=X/G has fundamental group G.

Every closed simplex maps injectively to Y. If two of its points were
G-translates, the action would preserve their color supports and hence
fix each support vertex, forcing the group element to be the identity.
Consequently Y is a finite regular cell complex with triangular cells.
Let Q be its face poset. Its order complex is the barycentric subdivision
of Y, so π₁(|Q|)=G. The three vertex cells, 3ℓ edge cells, and ℓ²
triangle cells give

    |Q|=ℓ²+3ℓ+3.                                      (3.1)

Squaring every group coordinate is a color-preserving simplicial
automorphism of X, equivariant for σ:G→G, σ(h)=h². It descends to
an automorphism f of Q. Each vertex cell of Y is fixed, so we may choose
a fixed basepoint q₀. On the fundamental group, f induces σ.

This is a finite instance of Milnor's join construction; the elementary
proof above supplies the exact finite case needed here.

### Explicit local-system transports

The rank-three coalgebra local system L on Q associated to ρ may be
written without a choice of spanning tree. Represent each cell orbit by
the unique colored simplex whose lowest-color coordinate equals 1. For
q≤r, there is a unique h_qr∈G taking this representative of q to the
corresponding face of the representative of r. These labels satisfy

    h_qs=h_rs h_qr,       h_f(q),f(r)=h_qr².

Put L_q=C and T_qr=ρ(h_qr). These are coalgebra isomorphisms and obey
the functor identities. Their monodromy has image ρ(G); with the
corresponding choice of generator it is ρ. Since f squares the labels,
the constant maps Φ_q=Φ define a natural transformation

    Φ:L→f*L,       T_f(q),f(r) Φ_q=Φ_r T_qr.            (3.2)

Equation (3.2) is exactly (2.2). In particular this construction is a
finite algebraic specification of every transport, not an appeal to an
unspecified realization of a group presentation.

## 4. A finite category encoding both bridges

Define a category D_f with objects (0,q),(1,q), q∈Q. Each level is
a copy of the poset category Q. There are no morphisms from level 1
to level 0. Its cross-level morphisms have two separate labels:

    a_qr:(0,q)→(1,r)       when q≤r,
    b_qr:(0,q)→(1,r)       when f(q)≤r.

When both conditions hold these are distinct morphisms. Composition
with a within-level comparison preserves the label a or b. For example,
precomposing b_qr with p≤q gives b_pr, using f(p)≤f(q)≤r;
postcomposing with r≤s gives b_qs. These rules are associative and
describe every composition, since two cross-level morphisms cannot compose.

Let B=kD_f. Its category-morphism basis is multiplicative and normed.
Indeed all nonidentity morphisms strictly increase

    height(ε,q)=ε+dim(q),

and products of the radical basis vectors span every radical power.
Every endomorphism corner is k. The same category basis provides the
diagonal Δ_B(b)=b⊗b.

Define a right B-module M by putting L on each level, using T_qr
within each copy, and setting

    M(a_qr)=T_qr,
    M(b_qr)=T_f(q),r Φ_q.

Naturality (3.2) is precisely the compatibility with precomposition in
the b-family. The other associativity identities are the local-system
ones. Thus this is a well-defined B-module whose structure maps are
counital coalgebra maps. The maps M(a_qq) are identities.

Form

    A = [ k  M ]
        [ 0  B ].

On A use Δ_B, Δ(e_*)=e_*⊗e_*, and the transported δ on every
corner e_*Ae_(ε,q)=C. This is a coassociative cocommutative multiplicative
corner diagonal. Multiplicativity on an M-corner is exactly that its
module structure maps are coalgebra maps.

The diagonal is injective, since the coalgebra counit splits it on
each M-corner and the old basis elements are group-like. It respects
all radical powers in the stronger form

    Δ(J^n)⊆J^n⊗J^n.

To check this, the old corners are coordinate in their category basis.
An M-corner of J^n is a sum of images of composites of module structure
maps. Each image is a subcoalgebra; a sum of subcoalgebras is again a
subcoalgebra. This proves the assertion without assuming flat radical
filtrations in deformations.

## 5. The algebra cannot have a normed basis

Take the corner consisting of * and the entire level-zero copy of Q.
It is the incidence one-point extension A(Q,L). Its local-system
monodromy has the three distinct characters 1,χ,χ² of C_ℓ, where
χ(g)=ζ.

Recall the direct local-system test. If A(Q,L) has a normed basis,
align its primitive identities with the displayed ones. Each old
incidence basis vector can only change by a scalar s_qr. Nonzero
compositions force s_qr s_rs=s_qs, so these scalars form a rank-one
local system ψ. Multiplication on the L-corners is invertible and
takes basis vectors to basis vectors; its monodromy ψ⊗ρ must therefore
be a permutation representation.

A group of prime order ℓ≥5 has only trivial actions on a three-element
set. Thus a three-dimensional permutation representation of C_ℓ is
three copies of the trivial character. Twisting 1,χ,χ² by a character
keeps them distinct, a contradiction.

Finally, normed-basis existence passes to a corner determined by a sum
of primitive identities: after aligning identities, retain the basis
vectors in that corner. They remain multiplicative, and the powers of
the corner radical are spanned by their products. Hence A itself has
no normed multiplicative basis.

## 6. Normalizing all deformations of the pair

We first record why a normed diagonal has a stronger property than
mere rigidity of isomorphism classes.

### Lemma 6.1

For a diagonal obtained from a normed basis, every marked compatible
pair deformation over a local Artinian R is uniquely isomorphic to the
constant pair.

**Proof.** In each corner, dualizing the deformed diagonal gives a
finite free commutative associative R-algebra whose special fiber is
a product of copies of k. A unit lifts automatically even if not
specified. Namely, lift the old unit to e; multiplication by e is
invertible, and u=L_e⁻¹(e) satisfies ux=x by associativity and
invertibility of L_e.

The primitive idempotents of the special commutative algebra lift
uniquely through the nilpotent ideal m_R. Their rank-one factors are
copies of R, so dualizing gives unique group-like lifts of all old
basis vectors. A group-like element reducing to zero is zero: its
coefficients in this basis are pairwise orthogonal idempotents of the
local ring R. A group-like element reducing to one specified basis
vector is that vector. Multiplicativity therefore forces each product
of lifted basis elements to be exactly its original basis product or
zero. These lifts give a unique marked pair isomorphism. □

This strengthens the uniqueness assertion of the earlier normed-pair
rigidity argument. In particular normed diagonals have no infinitesimal
pair automorphisms under the present convention.

Now deform the pair (A,Δ) from §4. Its B-subpair is canonically fixed
by Lemma 6.1, including both cross-level families a and b. Its marked
pair automorphisms restrict to the identity on B.

Every within-level M-transport remains invertible, because it is so
on the special fiber. The maps for a_qq also remain invertible. Use
them to identify the two deformed local systems. The remaining data
are exactly a coalgebra local system C_R on Q together with a natural
transformation C_R→f*C_R supplied by the b-family.

At the fixed basepoint q₀ these data are a coalgebra C_R, a group
action ρ_R:C_ℓ→Aut_coalg(C_R), and an endomorphism Φ_R satisfying

    Φ_R ρ_R(g)=ρ_R(g)² Φ_R.                           (6.1)

Conversely such data reconstruct all transports and both cross-level
families. To see that no data or gauge are lost, trivialize a local
system along a fixed spanning tree of |Q|. Its remaining maps are
the monodromy representation, subject exactly to edge-path homotopy
relations. A natural transformation is determined by its basepoint map;
path independence is exactly (6.1). This identifies isomorphisms as well
as objects of the two marked deformation groupoids.

Dualize C_R. Its commutative algebra K_R has a lifted unit by the
same unit-lifting argument. A dual map of any deformed module structure
map is unital: its value on 1 is an idempotent reducing to 1, hence
equals 1. Consequently (6.1) dualizes to the deformation problem of
(K,g,φ) in §2, with gφ=φg². No counit or rank restriction on Φ_R
was silently imposed.

Lemma 2.1 now proves that every marked deformation of (A,Δ) is
uniquely isomorphic to its constant deformation. In particular the
constant pair has no nonidentity marked automorphism over dual numbers
or any other local Artinian base. Uniqueness makes the isomorphisms
compatible under reduction, proving the same assertion for compatible
complete local deformations.

## 7. Size, homological bounds, and tensor consequences

The face poset Q has 6ℓ vertex-edge incidences, 3ℓ² edge-triangle
incidences and 3ℓ² vertex-triangle incidences. Therefore

    dim I(Q,k)=7ℓ²+9ℓ+3,
    dim B=4 dim I(Q,k),       dim M=6|Q|,
    dim A=34ℓ²+54ℓ+31.

The factor four counts two internal incidence copies and the two
cross-level families; f is an automorphism so their sizes agree.
Taking ℓ=5 works except in characteristic five, giving dimension 1151.
In characteristic five take ℓ=7, giving dimension 2075. These are
symbolic counts of the explicitly specified finite construction.

The four old heights 0,1,2,3 become heights 1,2,3,4 after adding * at
height zero. Every nonidentity corner strictly increases height. Hence
J⁵=0. Resolving a simple by its projective cover moves every composition
factor of its kernel to a strictly greater height. Induction on height
therefore bounds the projective dimensions of all simples by four, so
global dimension is at most four.

The induced product on right modules is

    X⊙Y = ⊕_i (Xe_i⊗_k Ye_i),

with action through Δ. It is k-bilinear, biexact, associative and
symmetric. Since Δ(J)⊆J⊗J, products with a semisimple factor are
semisimple and the simples satisfy S_i⊙S_j≅δ_ij S_i. Injectivity of
Δ supplies the faithful-object condition of Claim 100, equivalently
P embeds in P⊙P for the basic projective generator.

Thus all the proposed conditions hold together: compatible faithful
diagonal, Artinian rigidity, and absence of infinitesimal automorphisms.
The non-normed corner still excludes a normed multiplicative basis.
We make no assertion here that the unmarked derived deformation theory
is trivial, that every obstruction group vanishes, or that HH²(A,A)=0.

## 8. Literature and scope comparison

The local catalog was checked for the join construction before public
discovery. John Milnor, *Construction of Universal Bundles, II*,
Annals of Mathematics 63 (1956), 430–436, Lemmas 2.2–2.3 and Theorem 3.1,
gives the finite-join connectivity and principal-bundle construction.
The [original paper](https://uregina.ca/~franklam/Math527/Milnor_Universal2.pdf)
was inspected for these statements. Section 3 above specializes them
to a finite discrete group and gives the finite simplicial argument and
the induced power automorphism explicitly. No new topological construction
is claimed.

The two-bridge category in §4 is an explicit finite category formed from
the identity and f correspondences. Its category basis and its module
description are elementary; they are not a new general notion of category.
The formal normalization uses the classical lifting of commutative
idempotents and finite-group weight projectors. The earlier local-system
note already compares the surrounding equivariant deformation setting with
Donald Yau's module-algebra/module-coalgebra deformation bicomplex, including
the difference in allowed gauge transformations. No cohomological theorem
from that bicomplex is being used as a shortcut here.

Focused searches did not identify an exact prior version of the
automorphism-free counterexample. This is not a full priority audit and
does not establish novelty. Every needed algebraic argument is supplied
above; the current evidence level is proved/agent.

## Canonical implications

- Strengthen Claim 101: formal rigidity together with absence of
  infinitesimal pair automorphisms is also insufficient for normed-basis
  recognition, in every characteristic. The new example does not inherit
  the older example's HH²=0 assertion.
- Retain the older Hochschild-rigid construction and the independent
  two-channel incidence HH² formula in their own scopes.
- Remove the pending suggestion that adding absence of infinitesimal
  automorphisms might repair the rigidity criterion. The noninvertible
  twisted map supplies an explicit obstruction to that repair.
- Keep the full categorical characterization program active. This closes
  a proposed recognition route, not the original characterization goal.
