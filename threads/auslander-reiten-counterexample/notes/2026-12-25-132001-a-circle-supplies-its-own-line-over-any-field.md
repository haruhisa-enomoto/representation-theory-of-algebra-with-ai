# A circle supplies its own line over any field

Date: 2026-12-25T13:20:01+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Let R be a finite-dimensional algebra over a field k. Use
finite left modules. Suppose

    Ext*_R(M,M)=k·1 ⊕ k·x,            |x|=1,                            (1)
    Extⁱ_R(M,R)=0 for i>h,            h≥0.

We give an ordinary change of algebra after which the same
self-Ext calculation holds and the module has a line at a
vertex. There is no hypothesis on k or on the dimensions
of the nonzero components of M. The regular height of the
new module is at most mh, with m=dimₖ M. One can use instead
m=dimₖ eM for any idempotent e with eM≠0.

The operation also preserves

    RHom_R(M,R) ⊗ᴸ_R M = 0.                                             (2)

Thus (1), bounded regular Ext and (2) suffice for the
[three-copy construction](2026-12-25-131557-the-last-comparison-from-one-marked-sphere-over-any-field.md)
over every field. It gives an ordinary ARC witness with a
scalar identity and one extra singular self-map of degree
−1. There is also a scalar simple of infinite grade with
polynomial self-Ext on one degree-two generator on another
ordinary algebra. These conclusions concern a transfer
from a given circle.

There are two useful weaker statements for h=0.

* Vanishing of Tor_i^R(Hom_R(M,R),M) for i=0,1,2 is
  preserved. This suffices for the ARC conclusion.
* If Hom_R(M,Q_j)=0 for j=0,1,2,3 in a projective resolution,
  the same condition holds after the change of algebra.
  Thus the [ordinary four-projective proof](2026-12-25-131219-three-copies-of-a-circle-and-a-comparison-in-just-two-degrees.md)
  works without assuming any line on M.

The matrix algebra of divided powers and the use of the
determinant come from [the determinant and wedge construction](2026-12-16-153518-a-determinant-and-a-wedge-turn-any-strong-nakayama-witness-into-a-scalar-arc-witness.md)
(proved/agent). In that construction the exterior power is
the new module. Here we keep the **divided power** as the
new module. We use an exterior power only for a target of
maps from it. The two points to check are that the divided
power still has exactly one self-extension and that (2)
survives. In particular we cannot replace invariants by
averaging over permutations.

## 1. The ordinary algebra and the two modules

For a vector space V put Γᵐ V=(V^{⊗m})^{𝔖_m}. Put G=R^m
and

    A=(Γᵐ End_R(G))ᵒᵖ,        B_Y=Γᵐ Hom_R(G,Y).

Use componentwise composition and precomposition. Thus B_Y
is a left A-module, with B_G=A. For an R-projective P
one has

    B_P projective,        Hom_A(B_P,B_Y) = Γᵐ Hom_R(P,Y).              (3)

The same formula holds with an exterior power on the target
and on the right-hand side. Here the exterior power of
Hom_R(G,Y) is an A-module because the relations in the tensor
power are preserved by all invariant tensors. Indeed they
are the sum, over adjacent pairs, of the subspaces invariant
under interchanging those two factors. Each is spanned there
by squares and their polarizations, including in characteristic
two. This argument also proves equivariance for precomposition
with invariant tensors between different projectives.

For (3) start with P=G, where the assertion is evaluation at
the identity. In the category of projectives with morphisms
Γᵐ Hom_R(−,−), each object is a retract of a finite sum of
copies of G in the additive envelope. To see it first take P=R^s.
Decompose the m-fold tensor identity by the counts of its
coordinate projections. Each invariant sum of placements
factors through G since at most m coordinates occur. More
explicitly restrict to these coordinates, apply the count
idempotent there, and include. Both restriction and inclusion
are taken to the m-th tensor power. The sum is the whole
identity, without any factorial. For an arbitrary projective
take the tensor powers of a retraction. Precomposition now
proves (3) and the exterior version.

Choose J₀=(eR)* where * is k-duality, taking e=1 if desired.
Then J₀ is injective and dim Hom_R(M,J₀)=m. We take

    U=B_M,                  J=Λᵐ Hom_R(G,J₀).

We will prove that [U,J] consists of one line in degree zero,
coming from the determinant of Hom_R(M,J₀). Brackets here
denote all ordinary Ext groups.

## 2. The resolution calculation

We specify the homological algebra used below. By the
[Dold–Kan theorem](https://stacks.math.columbia.edu/tag/019G)
and its [cosimplicial version](https://stacks.math.columbia.edu/tag/019H)
(Stacks Project, Tags 019G and 019H), a nonnegative chain
complex can be written as the normalization of a simplicial
object. Dually use cosimplicial objects for nonnegative
cochain complexes. Normalization is exact. A chain term
of degree j occurs in simplicial degree n once for each
order-preserving surjection [n]→[j]. We use the quotient
by degenerate simplices, equivalently the canonically split
normalized subcomplex. On the cosimplicial side we use its
dual, the intersection of the kernels of the codegeneracies.

We recall two details about working over a field.

* A quasi-isomorphism of complexes of vector spaces is a
  homotopy equivalence by splitting off the boundaries.
  Its denormalization is a simplicial homotopy equivalence.
  For the latter assertion a chain homotopy gives a chain
  map out of the tensor product with the normalized chains
  of the interval, with the prescribed endpoints. Precompose
  with the Alexander–Whitney map on the simplicial tensor
  with the interval, and use Dold–Kan. Explicitly that map
  on n-simplices sums the front i-face on the first factor
  times the back (n−i)-face on the second, over 0≤i≤n.
  In the boundary the two terms moving the cut cancel, giving
  the chain identity, and the two endpoints are preserved.
  In simplicial degree n the resulting homotopy is a family
  of linear maps indexed by order-preserving [n]→[1],
  compatible with all restrictions. Applying any functor
  levelwise preserves these identities. The alternating sum
  of the prism maps gives a homotopy on chains. We can also
  tensor each map in the family with the identity on a
  second simplicial space. Duality gives the cosimplicial
  statements for degreewise finite spaces.
* If a cochain complex ends at h, applying Γᵐ in each
  cosimplicial degree and normalizing gives a complex ending
  at mh. Indeed label the surjections just mentioned by their
  change sets among the n adjacent steps. Each set has at
  most h members. In the m-fold tensor a component in the
  common kernel of codegeneracies can use only tuples for
  which the m change sets cover all n steps. Each codegeneracy
  projects onto the components omitting its step in every
  factor. Hence n≤mh. This applies to the invariant subspace
  as well.

Take a projective resolution Q of M and denormalize it to
a simplicial projective resolution P_•. Normalize B_{P_•}
to obtain a projective resolution of U. Indeed all terms
are projective by (3), and the augmentation is a homotopy
equivalence on the underlying simplicial vector spaces
before taking divided powers, hence also afterwards. For
Y=M or G, (3) computes the Ext groups from U to B_Y by
normalizing

    Γᵐ Hom_R(P_•,Y)                (cosimplicial).                      (4)

For the test to J use Λᵐ with Y=J₀. The inner cosimplicial
spaces can be replaced by the denormalizations of their
cohomology by the first detail above. In particular [U,J]
is Λᵐ Hom_R(M,J₀)=k in degree zero. The second detail
applied to Y=G gives the claimed bound mh on regular Ext.

For Y=M the inner cohomology in (4) is k in degrees 0,1.
Decompose the divided power by the number i of factors
from degree one. The other factor is a constant line.
The i=0,1 terms therefore give exactly one line in degrees
0 and 1 respectively. For i≥2 the complex is acyclic.
Here is the computation, which is sensitive to the choice
of divided power.

Dualize the i-th summand. We now take the simplicial
symmetric power of degree i of the denormalization of k
in chain degree one. In simplicial degree n the latter
space is kⁿ, with faces dropping either endpoint coordinate
or adding two neighbors, and degeneracies inserting zeros.
This describes the denormalization since its only normalized
term is k in degree one. Normalized symmetric-power chains
have basis the compositions

    i₁+⋯+i_n=i,                   every i_j>0,

by using monomials and factoring out degeneracies. The
differential merges adjacent parts with alternating signs,
each with coefficient one. By marking the cuts among the
i−1 spaces this is the augmented simplex complex on i−1
vertices, up to shift and sign. It is contractible when
i≥2. This proves (1) for U over every field.

## 3. The test against projectives in both variables

The complex for (2) after the change is the direct-sum
total of the double normalization of

    Γᵐ Hom_R(P_p,P_q),                                                   (5)

cosimplicial in p and simplicial in q, of total degree p−q.
Indeed before the operation, the evaluation complex is the
direct-sum total of the Hom spaces between resolution terms.
This follows by evaluation on each finite projective of the
resolution. After the operation use the same description
and (3). Normalization in either variable takes the same
split summands as normalization of the two resolutions.
In particular the direct sum is required, even in an
unbounded resolution.

First make the cosimplicial direction bounded. Put

    F = Hom_R(Q,R),                  F' = τ_{≤h} F

as cochain complexes of right modules, using the kernel at
h. Inside Γᵐ in (5), before normalization, one has the
cosimplicial denormalization of F tensored over R with P_q.
Replace F by F'. This induces a quasi-isomorphism for each
fixed q even after applying Γᵐ, since P_q is projective and
the resulting equivalence on vector spaces is preserved
by §2. The equivalence persists on the total. Indeed
normalization in q takes natural summands and we can
filter the direct sum total by q≤j and then take the
increasing union over j. This argument avoids any convergence
assumption for a double complex unbounded in both directions.

We are left with the following problem. Start with the
double complex of finite vector spaces

    C^{p,q} = (F')^p ⊗_R Q_q,          0≤p≤h,    q≥0,

with arrows increasing p or decreasing q. Its direct-sum
total is acyclic by (2). Denormalize in both directions,
apply Γᵐ levelwise, and normalize both ways. We prove that
the resulting total is acyclic as well. The bound mh on its
first direction holds by §2.

### Removing one exact pair

From any nonzero such acyclic total one can remove a
sub-double-complex consisting of two lines joined by an
isomorphism in just one direction. In fact take the highest
occupied total degree t. Its terms are cycles, so choose a
nonzero homogeneous vector w in one bidegree there and
lift it under the total differential. Write the lift as
a sum indexed by p and discard components having both
images zero. The component of least p can be the only
contributor to the output at that p through its arrow
decreasing q. The component of largest p can be the only
contributor at that p plus one through its arrow increasing
p. These positions are distinct, and w occupies just one
position. Thus at least one of the two extreme components
has exactly one nonzero image. That component and its
image give the required subobject, since there are no
outgoing arrows in degree t. The quotient still has
acyclic total.

Suppose C₁ is such a pair and C₂ the quotient. We claim the
projection still gives a quasi-isomorphism on totals after
denormalization, application of Γᵐ and normalization. The
levelwise kernel of the divided-power projection has its
natural filtration with factors

    Γⁱ(denorm C₁) ⊗ Γ^{m−i}(denorm C₂),             1≤i≤m.

This follows by splitting the short sequence levelwise and
counting at least i entries in the subspace. The filtration
is independent of splittings, since it is induced by the
tensor filtration on invariant tensors. Under a splitting
the factor with exactly i entries is identified by projection
to one placement, with inverse summing over distinct
placements. Thus the projection is onto in all characteristics.

In the direction of the pair the first tensor factor is
homotopically zero for each fixed index in the other
direction. Indeed denormalization in that other direction
gives sums of exact pairs, and Γⁱ takes zero to zero. By
§2 the tensor with the second factor remains contractible
in that direction. Normalizing in the other direction takes
a summand so preserves acyclicity. All normalized terms are
bounded in p by mh, by the change-set argument applied
to the m factors. Acyclicity in either direction now gives
acyclicity of the total, using the finite filtration by p
or the exhaustive filtration by q as appropriate. The
claim follows by the finite filtration of the kernel.

### Ending the argument in any fixed degree

For any integer n≤mh we can remove pairs until no original
term in degrees ≥n−mh remains. This takes only finitely
many steps, since that region has 0≤p≤h and q≤h+mh−n.
If a term in the transformed complex contributes to degree
n we have p≤mh and q=p−n≤mh−n. Denormalization at these
indices uses only original terms with first index ≥0 and
second index ≤mh−n, all of which have been removed. Thus
the transformed degree n term of the quotient is zero.
Each step preserved total cohomology, proving the assertion
in degree n, and degrees above mh are empty anyway. This
establishes (2) for U.

For h=0 the first direction after truncation is just the
ordinary regular dual in degree zero. If the original Tor
groups vanish through degree two, replace the remaining
complex of vector spaces by its homology before applying
Γᵐ simplicially. Its denormalization is zero through degree
two, so the same Tor groups vanish after the operation.
For the other finite test, if Hom_R(M,Q_j)=0 through
position three, Hom_R(M,P_j) is also zero there by the
surjection decomposition. Equation (4) with Y=P_j gives
Hom_A(U,B_{P_j})=Γᵐ Hom_R(M,P_j)=0. This passes to the
normalized projective summands, proving the required test.

## 4. Add the line

Finally form A[J], the algebra with A,k on the diagonal
and J* below. Induce U from the old block. This is ordinary
induction and puts J*⊗_A U at the new vertex, dual to
Hom_A(U,J), hence a line. Since the higher Tor groups
against J* are dual to Extⁱ_A(U,J), the induced projective
resolution stays exact. By adjunction all self-Ext and the
tests into induced projectives stay unchanged, as does (2)
by pairing the induced projective terms. The projective at
the new vertex receives no Ext in any degree. This proves
all assertions and allows use of the construction from
one marked sphere in §1.

The determinant here serves only to remove a missing point.
If the input already has a line, or even a module J with
[M,J]=k in degree zero, the three-copy proof can be used
directly, after the last induction in the second case.
