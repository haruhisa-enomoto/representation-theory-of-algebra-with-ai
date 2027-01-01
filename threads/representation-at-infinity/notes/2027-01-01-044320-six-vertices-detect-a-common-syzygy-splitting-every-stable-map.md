# Six vertices detect a common syzygy splitting every stable map

Date: 2027-01-01T04:43:20+09:00
Agent: OpenAI Codex /root/singularity
Status: proved/agent. No independent audit or owner check.

Let A be a finite-dimensional algebra over any field k, C_A
the stable category of finite right modules modulo projectives,
Ω syzygy and T_A the ordinary singularity category. Call a
map f **regular** if it admits g with fgf=f. In an additive
category with split idempotents this means that after
decomposing source and target it is the sum of an isomorphism
and a zero map. Use the term syzygy-finite to mean that
all Ω^b M belong to add G for one b and one finite module G.

Write L₆ for the linearly oriented quiver on six vertices.
For a finite acyclic quiver Q put

    q_Q(d) = ∑_i d_i² − ∑_{α:i→j} d_i d_j.

**Theorem.** The following are equivalent.

1. A⊗_k kL₆ is syzygy-finite.
2. There is a common b≥0 such that Ω^b f is regular in C_A
   for every stable map f.
3. A⊗_k kQ is syzygy-finite for every finite acyclic Q for
   which q_Q is positive definite.

In these cases A is syzygy-finite, every map in T_A is
regular, and 1–3 hold also for Aᵒᵖ. Moreover, if A has
infinite global dimension, syzygy-finiteness of A⊗_k kQ
for any finite acyclic Q forces q_Q positive definite.

The theorem therefore detects, by one triangular matrix
algebra, a common syzygy order for splitting all stable maps
on both sides. By the
[additive comparison](2027-01-01-043730-syzygy-finiteness-under-fully-faithful-additive-functors-with-no-linearity-hypothesis.md)
the existence of such an order passes to algebras B for
which T_B embeds fully faithfully and additively into a
Verdier quotient of T_A or its idempotent completion.
When the ordinary singularity categories are k-linearly
triangle equivalent, the
[one-arrow result](2027-01-01-041544-syzygy-finiteness-after-tensoring-with-a-quiver-and-triangle-equivalence-on-the-opposite-side.md)
also gives triangle equivalence on the opposite side under
these conditions.

## 1. Four intervals and a nonregular map

We use §1 of the [stable diagram comparison](2027-01-01-041544-syzygy-finiteness-after-tensoring-with-a-quiver-and-triangle-equivalence-on-the-opposite-side.md#1-restriction-to-stable-diagrams).
For any Q in the theorem, A⊗_k kQ is syzygy-finite if and
only if after a common number of pointwise syzygies every
Q-diagram in C_A belongs to the additive closure of a fixed
finite list of diagrams. The diagram category is Krull–Schmidt
by finite-dimensionality of Hom and splitting of idempotents
at the vertices.

Take b given by this criterion for L₆ under assumption 1,
and write G for the sum of the resulting list. Suppose
some Ω^b f is not regular. By removing isomorphism summands
using row and column operations we get a nonzero radical
map h:X→Y as a summand. Indeed any invertible entry between
indecomposables can be isolated, and once no such entry
remains all entries are radical.

For the line 1→2→⋯→6 write [a,d] for the interval with
identities from a to d and zero elsewhere. Tensoring an
interval by a stable object means using this object and
its identities on that interval. Take

    U₁=[1,4],     U₂=[2,3],       V₁=[3,6],     V₂=[4,5].

Write U_i=[a_i,b_i], V_j=[c_j,d_j]. Note that

    a_i < c_j ≤ b_i+1 ≤ d_j                   for every i,j.

For n≥1 build a diagram D_n(h) on the vertex objects of
the sum of V_j⊗Y^n and U_i⊗X^n. Use arrow matrices with
the ordinary interval arrows on the diagonal, zero lower
left block and an upper right block C_t on t→t+1. In
position (j,i) of C_t put h times the scalar matrix M_{ji}
when t=b_i and zero otherwise, where

    M_{11}=M_{12}=M_{21}=1_n,           M_{22}=J_n,

and J_n is one nilpotent Jordan block of size n. The diagram
construction is additive on the input arrow, respects its
isomorphisms and commutes with syzygies. Thus D_n(h) is
a summand of Ω^b D_n(f), so belongs to add G for every n.

We show this is impossible. Let R be the radical ideal of
add(X⊕Y) and choose s≥1 with h∈R^s∖R^{s+1}, possible by
nilpotence of the radical of the finite endomorphism algebra.
Use a bar for the semisimple quotient by R and put

    D=End(X)/R(X,X),
    F=[h] ∈ R^s(X,Y)/R^{s+1}(X,Y),         L=F D ≠ 0.

The radical layer carries the indicated left and right actions
by the semisimple endomorphism algebras.

## 2. A lower bound on an indecomposable summand

Let e be an endomorphism of D_n(h), in blocks

    e_t = ( A_t  B_t )
          ( C'_t D_t ).

Modulo R the diagram is a sum of the four intervals with
their respective multiplicities and stable coefficients.
There are no maps from any U_i to any V_j and no maps
between distinct U's or distinct V's in either direction.
Indeed for maps [a,b]→[c,d] the necessary condition for
a nonzero map is c≤a≤d≤b, by commutation along the line.
This works with arbitrary additive coefficients. Thus the
reduced upper right blocks vanish and the two diagonal
blocks reduce to matrices A_j and D_i on the respective
intervals, constant along them. These diagonal matrices
are additive and multiplicative in e.

In the radical layer we have

    A_j (F M_{ji}) = (F M_{ji}) D_i.                                   (1)

To see this, the upper right commutation equation on t→t+1
is

    A_{t+1} C_t − C_t D_t = V_t B_t − B_{t+1} U_t,

where V_t,U_t denote the block diagonal interval arrows.
Work modulo R^{s+1} so on the left the diagonal blocks
can be reduced modulo R. In block (j,i) sum these equations
from t=c_j−1 through t=b_i. The right side telescopes to
zero, including when the two indices coincide. The only
left contribution is at t=b_i, giving (1).

Let the matrices D_i act on columns in D^n, and A_j on
columns in the radical layer. The first three equations
of (1), with M_{ji}=1_n, give the same induced operator on
L^n, viewed as the image of the map D^n→L^n given by
componentwise multiplication by F. The fourth says that
this operator commutes with J_n. This gives a unital
additive and multiplicative action of End(D_n(h)) on L^n
by endomorphisms over k[t]/(t^n), with t acting by J_n.

Decompose the identity into the projections onto the
indecomposable summands of D_n(h). At least one projection
acts nontrivially on L^n. Its rank there is at least n,
since the image is a nonzero summand of a free module over
the local ring k[t]/(t^n), hence free. On the other hand
this rank is at most the rank of D₁ acting on D^n.
At vertex 1 only U₁ is present, so that rank is the
dimension of Hom from X to the vertex-1 summand in the
semisimple quotient. If all D_n(h) belong to add G this
is at most dim_k Hom_{C_A}(X,G_1), independent of n.
This contradiction proves 1⇒2.

## 3. Finite syzygy type and reflection at sinks

Assume 2. First A is syzygy-finite. Fix D,E in C_A and
a map g:D^u→E^v. The canonical stable kernel object K(g),
formed by adjoining a cover to g and taking the kernel,
commutes with Ω up to isomorphism and is invariant under
stable isomorphism of the arrow. A regular map has kernel
object a sum of a source summand and the syzygy of a target
summand by splitting it into its isomorphism and zero parts.
Consequently

    Ω^b K(g) ∈ add(Ω^b D ⊕ Ω^{b+1} E).

This for all D,E gives syzygy-finiteness by the radical
filtration argument of §§2,6 of the
[ordinary invariance proof](2027-01-01-040400-ordinary-singular-equivalence-preserves-finite-syzygy-type.md).
Explicitly a first syzygy of an extension of V by W is
stably K(f) for the map ΩV→W giving the extension. Thus
extensions between arbitrary sums of two fixed modules, or
their summands, have a uniformly high syzygy in a fixed
additive closure. Apply this successively to the radical
sequence after taking the common syzygies supplied by the
previous Loewy length, using horseshoe.

For Q with q_Q positive definite, take syzygies first
so all vertices belong to add H for a fixed finite H,
chosen with add H closed under Ω. We recall reflection in
an additive category when the incoming arrow at a sink i

    p: ⊕_{α:j→i} X_j → X_i

is regular. After splitting off the summand supported at
i given by a complement to the image, p is a split
epimorphism. Reverse the arrows at i and replace X_i by
the kernel of p, using the components of the inclusion
as the new arrows. This gives a diagram whose outgoing
column at i is split monic. Reversing back using its
cokernel recovers the diagram after removal of that
sink summand. These operations are inverse on the
subcategories with the stated split epimorphism and
split monomorphism conditions, by the natural maps on
kernels and cokernels of split maps. In particular
indecomposable diagrams with incoming map regular either
are supported at the sink and disappear, or stay
indecomposable under reflection. The construction is
additive and commutes up to isomorphism with applying any
additive functor to these split diagrams. A summand of a
regular map is regular by restricting an inner inverse
to the summand.

Fix a topological ordering starting at sinks, numbered
1,…,m so every arrow goes from a larger to a smaller
number. Reflect successively at these sinks, after which
the orientation has returned to the original one. Repeat.
For any fixed finite number of steps we can perform all
the reflections after a uniform initial number of syzygies.
Indeed apply b further syzygies before each step to make
the respective incoming map regular. Since the previous
splittings are preserved by subsequent syzygies this is
the reflection calculation on the original diagram after
all those syzygies. All intermediate vertices stay in
add H by the split kernels.

## 4. A uniform number of reflections

On integer vectors let s_i keep all coordinates other than i,
replacing d_i by

    ∑_{j} m_{ij} d_j − d_i,

where m_{ij} is the number of edges between i and j.
These maps preserve q_Q by direct substitution. The product
C=s_m⋯s₁ has finite order h since an integral isometry
of a positive definite form has only finitely many choices
of images of a basis. It has no nonzero fixed vector.
Indeed each coordinate changes only once in the product,
so a fixed vector is fixed by each s_i. The resulting
equations say the vector is in the kernel of the symmetric
matrix of 2q_Q. Thus

    1+C+⋯+C^{h−1}=0.

Prepare hm reflections as in §3 and take an indecomposable
summand of the diagram at that final syzygy order before
the reflections. If it survives, use the nonnegative vector
with entries dim_k Hom_{C_A}(H,X_i) at each stage. This
vector is nonzero for any nonzero diagram with vertices
in add H. Each reflection before disappearance applies
exactly s_i to the vector by the split kernel description.
Hence all vectors C^j d for j=0,…,h−1 are nonnegative,
contradicting the sum formula. Every summand therefore
disappears at some step. Just before that step it is a
single indecomposable of add H at the sink. There are
only finitely many possibilities for this datum and the
step. Each determines the original summand up to isomorphism
by reversing the previous reflections. This proves the
finite-list criterion, hence 2⇒3. Since q_{L₆} is positive
definite, as seen by taking first differences with zero
at both ends, 3⇒1.

All maps in T_A are now regular by representing each
after a common shift in C_A and using 2. The symmetry
assertion follows from 1 and syzygy-finiteness being
left-right symmetric. For the latter, Σ^b X is a retract
of Σ^b Ω^b Σ^b X by the adjunction, so a finite list for
Ω^b gives one for Σ^b and hence for opposite syzygies
by transpose. Apply this to A⊗_k kL₆ and reverse the line.

## 5. Necessity of positive definiteness

Suppose A has infinite global dimension and A⊗_k kQ is
syzygy-finite. Choose b by the diagram criterion and X
with Y=Ω^b X nonzero stably. For each finite-dimensional
k-representation U of Q take the stable diagram U⊗X,
using scalar matrices. After b syzygies apply Hom_{C_A}(Y,−)
at each vertex. This gives a positive number of copies of
U. Thus every U belongs to the additive closure of a
fixed finite list and kQ has finite representation type.

Here is the elementary necessity argument for the quadratic
form. We may extend to an algebraic closure if k is finite.
Every representation there descends to a finite extension
k' of k. It is a summand after restricting to k and extending
back to k', since k'/k is separable. For example use the
diagonal factor of k'⊗_k k' as a product of fields. Thus
the finite-list property persists over the algebraic
closure. We may consequently work over an infinite field.

If q_Q is not positive definite, there is a nonzero
nonnegative integer vector d with q_Q(d)≤0. In the
indefinite case take a rational vector of negative value,
in the positive semidefinite singular case take one in
the rational nullspace, and in either case clear denominators
and take absolute values. The affine space of representations
of dimension vector d has dimension ∑_α d_i d_j ≥ ∑_i d_i².
Each base-change orbit lies in a proper algebraic subset.
Indeed the common scalar acts trivially, so one can
normalize a nonzero matrix entry of the base-change tuple
to one. In each of the finitely many such charts the orbit
coordinates are rational functions of at most ∑_i d_i²−1
parameters and hence algebraically dependent. Over an
infinite field finitely many proper polynomial zero sets
cannot cover the affine space. This contradicts finite
representation type, which gives finitely many orbits
of any fixed dimension vector. The proof is complete.
