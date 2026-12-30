# Any nonzero complex of infinite grade gives an ordinary injective simple of infinite grade

Date: 2026-12-24T11:22:54+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Over a field k, use right dg modules unless otherwise specified.
All tensors over algebras and Hom complexes are derived. Proper
means finite-dimensional total cohomology, connective means no
positive cohomology. Say that M over R has infinite grade if

    RHom_R(M,R)=0.

**Theorem.** Start with any proper connective dg algebra R and
any nonzero proper M of infinite grade. There is a construction
over k of a finite-dimensional ordinary algebra with a
one-dimensional injective simple S such that

    RHom(S,regular)=0,             RHom(S,S)≃k.

In particular this works for **any bounded finite complex of
infinite grade over an ordinary finite-dimensional algebra**.
There is no restriction on its class, on the self-maps in
either direction, or on the multiplicities in its cohomology.

This removes the tensor-test hypothesis from the
[derived two-arm construction](2026-12-24-102903-a-derived-tensor-product-of-dimension-one-removes-all-self-extensions.md).
That theorem finishes the proof once we produce some proper
connective Q, a proper right N of infinite grade, and a proper
left U carrying a right action of a proper connective augmented
dg algebra D, with

    N ⊗_Q U ≃ D                   in the category of right D-modules.    (1)

We do this by elementary linear algebra. In particular no example
of a prior refutation is required in addition to the given complex.

Here is the issue with using ordinary dimensions. On an object
of class zero the Euler characteristic of every perfect tensor
test is zero. We will first arrange a single vector **at the top**
of a test, allowing arbitrary cohomology below it. Then we will
give the rest the structure of the radical of D, with the top
vector generating the regular module. This permits Euler
characteristic zero throughout.

## 1. Arbitrary operators on either of two factors

Let L be a perfect left R-module with V=H*(M ⊗_R L) nonzero.
Initially take L=R. Regard V as a graded vector space with zero
differential. Write E=V⊗ₖV.

We claim that over a new proper connective dg algebra Q there are
a proper right module N of infinite grade and three perfect left
tests U₀,U₁,U₂, all giving E on N. There are closed maps
U₀→U₁ inducing all homogeneous operators f⊗1 and U₀→U₂ inducing
all 1⊗g, with their respective degrees. The latter use the usual
graded sign. It is enough to have a fixed finite list, for
instance homogeneous elementary operators and the identities.

Take three blocks R⊗ₖR, R, R, with arrows from 0 to 1 and from
0 to 2. For a requested f of degree d give the first arrow
space a summand

    (L ⊠ R)[c−d],

and for g of degree d give the second a summand
(R ⊠ L)[c−d]. The R in such an entry is regular on both sides.
Take c large enough for connectivity. These are all the entries
besides the three diagonals. Take

    N₀=M ⊠ M,      N₁=(V ⊗ₖ M)[c],      N₂=(M ⊗ₖ V)[c].

Using the chosen identification M ⊗_R L≃V, the action for an f
is the degree-zero map

    (V ⊗ₖ M)[c−d] → (V ⊗ₖ M)[c]

given by f on V. Use g on V in the other position for the other
arm. All such choices are simultaneous, since the off-diagonal
entries have no further products with each other. One may form
the object using the induction triangle for a triangular dg
algebra in [§1 of the two-arm construction](2026-12-24-102903-a-derived-tensor-product-of-dimension-one-removes-all-self-extensions.md#1-two-observations-about-proper-modules).

The same triangle proves the grade assertion. Its terms inducing
from 0 have source M ⊠ M, which has no maps in any degree to
R ⊠ R by the exterior Hom formula there. The modules inducing
from each of 1 and 2 are finite sums of shifts of M, for both
the given component and the incoming tensor product. The
restriction of Q to either of these arms is a finite sum of
shifts of R in the derived category, since L is proper. Thus
every term of the triangle has zero regular dual.

For vertex idempotents e_i of the blocks put

    U₀=Qe₀ ⊗_{R⊗R} (L ⊠ L),        U_i=Qe_i ⊗_R L[−c]     (i=1,2).

Evaluation gives E in all three cases. The inclusion of the f
entry in e₀Qe₁ followed by tensor with L[−c] yields, from
L ⊠ L, the tautological degree d map to e₀U₁, and hence
U₀→U₁ of degree d. On N this is precisely f⊗1 by the action
just specified. The other identification is the same with the
factors reversed. We can and do choose shifts with the standard
tensor signs. Equivalently fix the identifications of the
shifted tensor factors first and transport the action maps
through them. We may use homotopically projective models of
the three tests and closed representatives for all these maps.
No product of two maps from the list is needed.

The useful feature is that the arrow acts arbitrarily on the
factor already evaluated. The remaining factor M ensures
infinite grade. The two arms give both choices.

## 2. Making the highest cohomology one-dimensional

Shift L so the top of V is degree zero. Choose a degree-zero
projection p on V with one-dimensional cokernel in degree zero,
identity in all other degrees. Apply §1 and take as new test
the cone of the following map from three copies of U₀ to
U₁ ⊕ U₂, written by its values on cohomology at N:

    ( 1    p⊗1    0  )
    ( 1     0    1⊗p ).

In degree zero its cokernel is the tensor square of coker p,
by first dividing out the diagonal. In higher degrees both
sides vanish. Thus the new test on N has no positive
cohomology, and its degree zero is one-dimensional. There
may be a large kernel one degree lower. The new test is
perfect. Replace R,M,L by Q,N and this test. We now have

    V⁰ = k v₀,            Vⁱ=0 for i>0.

If this already held at the start, §2 can be omitted.

## 3. Reading a free module

Apply §1 again, with this V. If V=k the input already meets
the line test, so suppose it has a homogeneous basis v₀,v₁,…,v_m
with d_i=|v_i|<0 for i>0. Use the homogeneous maps

    a_i(v_i)=v₀,          b_i(v₀)=v_i,

zero on other basis vectors, for i>0. Write b₀ for the
identity and d₀=0. We construct U as a two-term diagram of
sums of shifts of the tests, with a degree-one differential
from sources to targets. We specify the maps by the operators
of §1 that they induce. We use the convention
E[s]ʲ=E^{j+s}.

First use one source U₀, with variable z on its cohomology E.
For each i>0 take two main targets

    U₁[−d_i−1],      U₂[−d_i−1],

with maps given respectively by a_i⊗1 and 1⊗a_i. They have
degree one after the shifts. The kernel on E is precisely
k(v₀⊗v₀), and all main targets have top degree ≤0.
Let C be the graded cokernel of this degree-one map on E,
with grading inherited from the targets.

For each i>0 add the following two auxiliary equations. Each
uses a new source copy U₀[d_i], with variables z_i and w_i
respectively, and one target as indicated:

    z_i − (1⊗b_i)z      in U₂[d_i−1],
    w_i − (b_i⊗1)z      in U₁[d_i−1].

For i=0 use z₀=w₀=z, with no extra terms. These are again
degree-one entries, with the identity in each new variable.
The kernel is still one line, in degree zero, now with
components in all sources. Up to the invertible signs of
shifts its vector has components

    z=v₀⊗v₀,          z_i=v₀⊗v_i,          w_i=v_i⊗v₀.

The cokernel is still C, since each auxiliary target can
be filled independently. All these assertions are for the
map on the cohomology of the sources and targets. On the
actual tests take the graded sum of sources and targets,
adding these closed degree-one maps to the internal
differential. This defines the perfect left Q-module U.

For each homogeneous basis element of C of degree h≤0
choose a representative in the main targets. It can be
obtained from the displayed kernel vector by a degree h
map from the sources to the main targets. Indeed to read
v_j⊗v_i in a first target use z_i and a map taking v₀ to
v_j on the first factor. In a second target use w_j and
a map on the second factor taking v₀ to v_i. Use the
appropriate sign and take sums. The shifted degrees are h
because the source component of the kernel vector has
degree zero and the desired entry has degree h. These
are maps available by §1, also if j or i is zero.

Take D=k⊕C with zero differential and C²=0. Let each
basis element act by this closed map, zero on the targets.
The maps have pairwise zero composites, and also zero
composites in both orders with the added differential.
They therefore give a strict right action of D on U using
the usual sign for right action from a graded left-module
map (on an element of degree l the sign is (−1)^{hl}).
In particular D is proper connective and augmented.

Finally, the triangle from targets to U to sources gives
on evaluation a short exact sequence of graded vector spaces

    0 → C → H*(N ⊗_Q U) → k → 0.

Lift the indicated kernel generator to a class in degree
zero. By the factorization of the radical actions through
the projection to sources and inclusion of targets, its
products with the chosen radical basis are exactly the
corresponding classes in C. Any cycle representing the lift
therefore gives a quasi-isomorphism from the free right
D-module of rank one. This proves (1) without an assumption
of simultaneous formality of the evaluation diagram.

## 4. Consequences

Apply the [two-arm theorem](2026-12-24-102903-a-derived-tensor-product-of-dimension-one-removes-all-self-extensions.md) to
N ⊠ k and U over Q ⊗ Dᵒᵖ, or use its version (2) directly.
This proves the theorem. In particular the phenomenon that
a nonzero bounded finite complex is invisible to all shifts
of the regular module has the same constructive strength,
allowing changes of algebra over the field, as the ordinary
injective-simple failure. The reverse construction just
takes that simple in degree zero.

In particular in [the construction by losing the first
term](../../representation-at-infinity/notes/2026-12-24-103701-losing-the-first-representation-produces-ordinary-counterexamples.md#4-the-regular-dual),
condition 1 can be replaced by E₀≠0. Stop at (7) there and
apply this theorem to X, which is nonzero by the exterior
product description. No tensor test on E₀ or on the auxiliary
module Z is then needed.

One can also start with a proper complex X whose regular
dual is proper and for which the perfect biduality map

    X → RHom_{Rᵒᵖ}(RHom_R(X,R),R)

has a **proper nonzero** cone and whose dual satisfies
biduality. Indeed dualizing the map gives the inverse of
the biduality map on the dual, by the triangle identity.
The cone then has infinite grade. For example this applies
if RHom_R(X,R) is perfect and X is nonperfect.

These statements concern witness transfer. They assert
neither the existence of a module of infinite grade over
the original algebra nor that the degree-zero cohomology
of the given complex has infinite grade.
