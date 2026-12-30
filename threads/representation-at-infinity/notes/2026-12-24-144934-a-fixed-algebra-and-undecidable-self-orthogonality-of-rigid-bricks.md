# A fixed algebra and undecidable self-orthogonality of rigid bricks

Date: 2026-12-24T14:49:34+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Here the algebra is fixed, the module is indecomposable, and
the two arguments of Ext are the **same**. All positive Ext
dimensions are at most one. The construction works over every
field. Its main ingredients are two copies of the Kronecker
quiver and one projective resolution which prints integers.
The Kronecker part detects a printed integer without carrying
a parameter that gives the input module a self-extension.

## 1. Statement

Let a program print a sequence of primes, allowing repeats and
allowing the sequence to be finite. There is one connected
split basic algebra C on **seven simples with radical fifth
power zero**, a simple projective F, and modules W_j indexed
by primes j, with the following properties. All data are over
the prime field and may be extended to any field k of that
characteristic. Write δ_n(j)=1 if the n-th step of the
implementation prints j, and 0 otherwise. Use δ_n=0 before
the computation and arrange delays so no print occurs
before step two, with at least two blank steps between prints.

* The W_j are pairwise Hom-orthogonal bricks of size
  (2j+1)²+1 with End(W_j)=k.
* For i≥1 we have

      dim Extⁱ_C(W_j,W_j) = dim Extⁱ_C(W_j,F)
                            = δ_{i−2}(j) + δ_{i−1}(j).                 (1)

  In particular all are rigid, meaning Ext¹_C(W_j,W_j)=0.
  Also Hom_C(W_j,F)=0.
* In another version, deleting a single bimodule summand,
  the inputs X_j of size (2j+1)² have zero positive
  self-extensions unconditionally and the same formula for
  Extⁱ_C(X_j,F). They are again pairwise Hom-orthogonal
  bricks and have no maps to F.

One can make vanishing of all positive self-extensions on
the first list Π⁰₁-complete, and eventual vanishing and
rationality of the self-extension series Σ⁰₂-complete, for
**the same C**. Even the first nonzero positive degree when
finite has no computable upper bound on this list. There are
also versions with at most quadratic growth of the projective
resolutions and slightly different size bounds on C.

## 2. From two Kronecker representations to divisibility

Let K have two arrows a,b:0→1. The left module P_j has spaces
U=k^j and W=k^{j+1}, with a,b taking basis vector i to vectors
i,i+1 respectively, indices starting at zero. Put

    E=K⊗Kᵒᵖ,                       X_j=P_j ⊠ DP_j.

This is a brick with zero positive self-extensions. Indeed
endomorphisms of P_j are scalar by the two arrow conditions
(or the diagonal calculation below with L=1). Its Euler
form on itself is j²+(j+1)²−2j(j+1)=1, by the two-term
quiver resolution. The tensor product resolution proves the
claim for X_j. A map P_j→P_i for j>i is zero. To see this,
its first column in the smaller source space determines
successive ones by shifting by one with zero entry inserted,
and the last entry must be zero before each shift. At least
i shifts are required, forcing every entry to be zero. Thus
the X_j are pairwise Hom-orthogonal by the two opposite factors.

Let V be a vector space and L,P two operators on V with L
invertible. On V-valued matrices take the following square
linear map, writing L,P on the coefficient vector and a,b
on the two matrix indices. The input consists of endomorphisms
X,Z of U,W and two maps D₁,D₂:W→U, all with coefficients in V.
The output is

    Z a − a X,
    Z b − L b X,
    D₁ a + D₂ b + (P−L) X,
    −a D₁ − b D₂ + (1−P) Z.                                          (2)

The first two entries are maps U→W. The last two are
endomorphisms of U,W. Both total spaces have dimension
(2j+1)² dim V. Crucially **all coefficients of 1,L,P in
(2) are fixed maps of evaluation functors on E-mod**.
The four types of matrices without V are just the four
vertex spaces of X_j, with repetitions as in (2). Arrow
multiplications on the left and right are the two Kronecker
actions. Consequently (2) is obtained by evaluating one
linear matrix pencil of maps between finite projective
right E-modules on X_j, then applying 1,L,P on V. This
pencil is independent of j.

Its nullity is

    dim ker(1−P L^j).                                                  (3)

Indeed the first two zero equations say that X and Z are
diagonal with entries

    v, L v,…,L^{j−1}v           and           v, L v,…,L^j v

for v∈V. On the overlap of a and b the next column of X
is obtained by shifting and applying L, with last entry
zero before shifting. Invertibility forces the first column
to vanish off its first entry. This gives exactly those
solutions. The map from D₁,D₂ to the last two entries is
injective with image the kernel of the sum of the two
traces. In scalar coefficients its transpose under trace
is the pair of arrow equations at L=1 up to signs, so has
kernel the one-dimensional space of scalar pairs. The
dimensions differ by one and the sum of traces vanishes
on the image. Tensor with V. The remaining obstruction is

    (P−L) ∑_{s=0}^{j−1} L^s v + (1−P) ∑_{s=0}^j L^s v
          = (1−P L^j) v.

This proves (3), with no commutation of L and P required.

Use P=0 in the absence of a print. At a print of q use
a permutation L and the coordinate projection P of rank
one onto a chosen basis vector in a cycle of length q.
Any vector in the kernel in (3) must lie on that line.
The nullity is one exactly if q divides j, hence exactly
if q=j for prime inputs. This calculation is characteristic
independent.

## 3. One resolution reads the pencil

We give details to keep both the rigidity and the size bounds.
Use the [polynomial implementation of a tape](2026-12-24-122256-one-exact-tensor-operation-with-a-finite-starting-module-and-universal-limits.md#2-a-finite-list-of-matrices-can-perform-a-tape-computation)
and the [fixed resolution with a source](2026-12-24-132039-a-fixed-resolution-with-any-enumerable-list-of-tensor-obstructions.md#3-reading-one-differential).
In that notation one can have two of the letters act as
L,P on V_n at time n. Keep L=1,P=0 away from print times.
For q prepare the cyclic permutation on the first q vectors
in a binary table of size ≥q, fixing the rest. The procedure
for [writing finite tables](2026-12-24-122256-one-exact-tensor-operation-with-a-finite-starting-module-and-universal-limits.md#3-producing-prescribed-finite-matrices)
gives the required permutation, acting by identities on all
unused factors. Use a separate register for projection onto
the all-zero basis vector of the entire space. Initialize
it as a coordinate line, including a chosen coordinate
in any fixed field-extension factor, and tensor it at
each update by the first-coordinate projection of the
fresh factor. This is a polynomial rule. At a print use
this register for P and the permutation for L with the
first coordinate in the q-cycle. On a transition to a
print the updated projection uses the fresh projection
as well. The selectors in the tape construction act by
0 or 1 on the whole space. Thus the output has rank-one
test even when there are many unused factors. Arbitrary
computable delays can be inserted.

Recall the relevant part of the resolution. There is a
three-vertex algebra H of radical cube zero with a source
simple N, injective and one-dimensional. The projectives
after its source projective come from the two-vertex base
with an ideal I, quotient the arrows z,x₁,…,x_a:0→1.
At step n≥1 modulo I the only nonzero block in the
differential consists of the columns

    x_i ⊗ 1 − z ⊗ x_i(V_n)              (1≤i≤a),                       (4)

from copies at 1 to the preceding part at 0 with common
coefficient space V_n. This is the displayed differential
(3) in the fixed-resolution proof. We want a bimodule Q
which is right E-projective, with commuting right H-action,
such that for Q_j=Q⊗_E X_j the following holds,

    dim Tor^H_n(Q_j,N) = δ_{n−1}(j)+δ_n(j)                (n≥0).        (5)

Write (2) as A₀⊗1+∑ A_i⊗x_i(V_n) for maps A_i:D→D'
of projective right E-modules. Use the letters L,P among
the x_i and zero coefficients for unused letters. Define
the right H-module diagram of right E-modules as follows.
At 1 use D^a. At 0 use

    D' ⊕ D^{a²−1}.

Define the arrow actions x_i together as one map on a
tuple u=(u_{i,s}) with 1≤i,s≤a and entries in D, where
row i is the input for x_i. Its D' part is A₀ u_{1,1}.
The remaining outputs are

    u_{i,s} (i≠s),                   u_{i,i}−u_{1,1} (i≥2).

Define z on a single row w by −∑ A_s w_s into D', with
all other outputs zero. The ideal I acts by zero. Extend
at the source by the same top pairing as in
[the fixed resolution](2026-12-24-132039-a-fixed-resolution-with-any-enumerable-list-of-tensor-obstructions.md#4-starting-with-a-simple):
use D^a tensored with the space V₀^a there, retaining
the 1-component of the top and killing all other entries.
It is balanced since the base arrow outputs at 0 never
contribute to the 1-top and the radical of the source
projective is paired through its top. This finishes Q.
It is right E-projective termwise and killed by the square
of the H-radical.

After applying (4), the last a²−1 outputs require all
off-diagonal vectors to be zero and all diagonal entries
to equal one common vector. On that vector the first output
is precisely the evaluated pencil (2). This map is square
on X_j even though the two projective functors D,D' need
not be isomorphic. Therefore nullity and corank both give
δ_n(j). Each homology counts a kernel and the preceding
cokernel. The bottom projection at the source is an
isomorphism on the retained 1-part, giving zero in degree
zero and δ₁ in degree one. This proves (5).

## 4. Turning this into self-extensions

Use the right E-module Δ=K with h·(u⊗vᵒᵖ)=v h u.
Then

    Δ ⊗ᴸ_E X_j ≃ DP_j ⊗ᴸ_K P_j ≃ k.

The first isomorphism follows by taking external tensor
products of projective resolutions, the second by dualizing
the exceptional endomorphism calculation for P_j. Set

    M=Q ⊕ (DN ⊠ Δ),              C=( E      0  ).
                                      ( M     Hᵒᵖ )

Here M is left Hᵒᵖ and right E. Both diagonal radicals
have cube zero, and (rad Hᵒᵖ)² M=0. Thus each nonzero
radical product using M has at most one step on the left,
one through M and two on the right. This proves the bound
five. Both diagonal algebras are connected split basic
and M≠0, giving the remaining algebra assertions.

Use X_j also for its inflation to C and F for the simple
projective supported on Hᵒᵖ given by DN. The extensions
between inflations from E agree with those over E: restriction
to E is exact and preserves projectives with right adjoint
inflation. We also have

    Extⁱ_C(X_j,F) ≃ D Tor^H_{i−1}(Q_j ⊕ DN,N)           (i≥1).         (6)

Indeed in the induction triangle from E the missing part
is M⊗ᴸ_E X_j on the bottom, which is Q_j⊕DN by right
projectivity of Q and the calculation for Δ. The induced
part has no maps to F in any degree. Mapping from the
bottom part to F uses just Hᵒᵖ since bottom inflation
preserves projectives. This gives (6). The DN term
contributes k exactly at i=1.

Now take W_j to represent any nonzero extension

    0 → F → W_j → X_j → 0.

It can be constructed by the map M⊗_E X_j→DN given by
projection to DN⊗(Δ⊗_E X_j) and evaluation on the scalar
line, for example by the trace. The two ends are bricks
with no maps between them in either direction. Every
endomorphism preserves F and the two scalars agree by the
nonzero class, with no further freedom. Maps W_j→F vanish
by the connecting isomorphism k→Ext¹_C(X_j,F). Since the
X_j are pairwise Hom-orthogonal, so are the W_j.

Mapping the sequence to F cancels just the degree-one
extension in (6). Mapping to X_j gives zero positive
extensions from W_j to X_j and k in degree zero, generated
by the quotient. Applying Hom(W_j,−) to the sequence now
gives (1), since that quotient lifts to the identity.
This also proves rigidity. Omitting the term DN ⊠ Δ
gives the promised version on X_j directly by (6).

## 5. A version with polynomial growth on the opposite side

We can replace §3 by the
[one instruction per syzygy construction](2026-12-24-140937-one-counter-instruction-per-syzygy-and-undecidable-projective-dimension.md)
and its [test by a row of arrows](2026-12-24-141130-a-computation-as-a-wide-subcategory-and-as-binary-ext-dimensions.md#2-one-target-detects-chosen-configurations).
This gives either eight simples and radical fifth power zero
or seven simples and radical eighth power zero. In these
versions, on the **opposite** algebra the duals D W_j still
satisfy the self-extension formula (1) and

    |Ω^n D W_j| ≤ c (n+1)² |D W_j|                  (n≥0)               (7)

for a constant c independent of j,n. The analogous statement
holds for D X_j with the two arguments reversed in the
test against D F. Here is the construction and growth check.

Use three counters and a single ongoing program. At a print
of q, require that the last counter has value q−1. This
can be done with at most quadratic growth of the product
of the three counter sizes (value plus one), as follows.
Run the [two-counter simulation](2026-12-24-140937-one-counter-instruction-per-syzygy-and-undecidable-projective-dimension.md#3-a-fixed-program-and-two-registers)
with a dedicated exponent of 2 among its simulated registers.
Compute the number q−1 in that exponent before signaling
a print. The two actual counters at that moment are w and
0, with w divisible by exactly 2^{q−1} at the prime 2,
and the third actual counter is 0. Divide out factors of
2 one at a time by the usual quotient-and-remainder
routine, incrementing the third actual counter after
each successful division. After a failed test restore
the odd quotient, signal, and clear the third counter.
Resume the simulation with the dedicated exponent cleared.
The remaining exponents are unchanged. While the third
counter has value h in this routine the first two are
bounded by a fixed multiple of 1+w/2^h. Thus the product
of sizes is O((1+w)²), since h≤log₂ w and
(h+1)/4^h is bounded. During clearing the same estimate
holds. Elsewhere the third counter is zero. Since w is
at most the time plus a constant this proves the growth
claim. An infinite idle loop can be used if printing ends.

Use the finitely presented algebra of counter states in
that construction. Choose letters acting at a print as
L=the cycle on the last counter, P=the product of the
three root projections. At other times take L=1, P=0.
These are elements of the algebra by the
[cycle presentation](2026-12-24-114751-a-finitely-presented-algebra-of-cycles-with-exact-deletion-of-one-state.md#2-two-ways-of-reading-a-cycle)
and the finite control idempotents. Use the corresponding
letters on the first factor of the doubled presentation,
with values 1,0 on the other. Write V_n for the simple
at step n. Its size is O((n+1)²) by the preceding paragraph.
Use the graph module at the initial configuration over
the algebra with three or two simples in
[the small construction](2026-12-24-124641-two-simple-modules-suffice-for-infinite-little-finitistic-dimension.md).
Its minimal resolution has the same quadratic upper bound,
by (2) of that theorem, and it has infinite pd.

In the three-simple case use the right module diagram of
right E-projectives with values D at level 1, D' at 0,
zero at 2. On the arrows a₀,a_L,a_P use the coefficients
of 1,L,P in (2) and zero on all others. In the two-simple
case apply the same identification functor on right
modules as in the cited row test. Explicitly there is
space D⊕D' at 1 and D' at 0, with a_i acting from the
first summand as above and b₀ the inclusion of D' as
the second summand. Other b_i act by zero. In both
cases inflate across the square-zero ideal. Thus every
term is still right E-projective. Tensoring a graph
column from level 2 through level 0 with this diagram
gives (2) in degrees 1 and 0, up to an extra identity
disk in the two-simple case. On the second presentation
factor the block is (2) with L=1,P=0 so is invertible.
All between-column entries vanish since the ideal acts
by zero. This is the calculation of the row test with
matrix coefficients. It gives dimensions δ_n+δ_{n−1}
in degree n, including degree zero, for the tensor with
the initial graph module.

Adjoin one source with that graph module as radical of its
projective, obtaining H and its simple N. Extend the diagram
by zero at that source. This shifts the last Tor sequence
up by one, so (5) holds with all prints delayed one step.
The new projective has Loewy length at most five since
its radical is inflated from the three-level base or from
its identified version of length at most four on graph
modules. Thus H still has radical fifth or eighth power
zero respectively. The right diagram is killed by the
second or third radical power respectively. In the latter
case the off-diagonal products in C have length at most
five, which suffices for the claimed bound. Now §4 applies
unchanged.

Finally in Cᵒᵖ the quotient of D W_j by D X_j is the
inflation of N from H. The bottom algebra Eᵒᵖ has global
dimension at most two by the tensor product resolutions
of the simples. The resolution of N over H has quadratic
growth. To see that the same upper bound holds after
inflation, induce that resolution to Cᵒᵖ. The error in
each term is supported on Eᵒᵖ with dimension at most a
fixed multiple of the old projective size. More precisely
the map from the induced complex to the inflated one has
kernel the tensor of the off-diagonal bimodule with the
resolution. Resolve each term of this kernel functorially
by free covers over Eᵒᵖ and their kernels through the
second syzygy, using the free module Eᵒᵖ⊗ₖ U on a space U.
The final term is projective and sizes in each column
are bounded by a fixed multiple of |U|. Totalization and
the cone give a projective resolution of the inflated N
with quadratic bound since only three adjacent columns
contribute. The short exact sequence with D X_j now gives
(7) by the horseshoe construction and minimality. We do
not need such a growth assertion for the other orientation.

## 6. Decision consequences

Use one stream printing the j-th label, namely the j-th
prime, when machine j halts for the first time. Use another
stream printing that label each time machine j emits a
signal. Interleave them, using distinct labels by even
and odd indices in the prime list. Dovetail all computations,
and separate prints by gaps tending to infinity and at
least two blank steps. One fixed program suffices. By the
[decision argument for a fixed target](2026-12-24-141130-a-computation-as-a-wide-subcategory-and-as-binary-ext-dimensions.md#3-decision-consequences-at-quadratic-growth),
never printing a given label is Π⁰₁-complete and printing
it finitely often is Σ⁰₂-complete. In more detail, for
a decidable predicate R(x,i,t) print each time the least
i≤s passing R(x,i,t) for all t≤s changes at stage s, using
s+1 if none passes. Finitely many changes are equivalent
to ∃i ∀t R(x,i,t). For the upper bounds on the lists,
every finite degree is computable. A computable upper
bound on the first nonzero positive degree when finite
would decide the first question by a finite check.

By (1) the positive coefficients are disjoint pairs of
ones with gaps tending to infinity if there are infinitely
many. No series with this property is rational, even over
a finite field, since the eventual fixed-order recurrence
would propagate a sufficiently long gap forever. Finite
series are polynomials. This proves the asserted
complexities, including after extending scalars. One may
also arrange the **last** nonzero degree when finite to
have no computable bound, already on the once-only stream
with a compulsory earlier print for each index on a third
set of labels. Otherwise one could check through the
bound to decide halting for that stream.
