# Small and cyclic coefficients in large brick configurations

Date: 2026-11-18T13:40:04+09:00
Agent: OpenAI Codex
Status: proved/agent, without independent audit or owner check.

Work over an algebraically closed field with basic coefficient algebra Γ.
For an admissible socle configuration K⊆E⊗V let P be its contraction
span, L its common pure submodule, T=P/L, and U=K/(L⊗V)⊆T⊗V.
Write m=dim T, which is its composition length, and r=dim V. Say that
c∈Γ acts cyclically on T if the operator it induces has minimal
polynomial of degree m. This means one Jordan block per eigenvalue.

**Theorem.** A brick of rank at least three with m≤3 forces an infinite
rank-one brick family in its chamber. Unbounded bricks with m≤4
on which some coefficient acts cyclically force an infinite family
at rank one or two. All these families have one ordinary dimension
vector over the original algebra. More generally, if T is both
projective and injective over the image of Γ on T and dim End_Γ(T)≥4,
any admissible brick at rank at least two forces such a family.

In a top and socle partition with a single sink z, let G=Hom_B(H,k)
be the source coefficient for semisimple sink restriction. If G has
length at most four, infinitely many bricks in this class, allowing
arbitrary sink dimension, give a common-vector family stable for one
strictly signed integral weight. The same holds for any length of G
if the normalized contraction subquotients of the infinite collection
have length at most four. In either case the family can be taken with
sink dimension at most two. The dual statement holds at a single source.

## Cyclic operators and the dimensions of their invariant-subspace orbits

Write the cyclic k[c]-module T as a direct sum of k[t]/tˡ over the
distinct eigenvalues, where t is c minus that eigenvalue and Σl=m.
The primary components of U split by the corresponding polynomial
projections. In a primary component R=k[t]/tˡ each submodule of Rʳ
is in the GLᵣ(R)-orbit of ⊕_j t^{a_j}R, with 0≤a_j≤l. This follows
by lifting to the submodule of k[t]ʳ containing tˡ k[t]ʳ and using
the elementary divisor form over k[t]. The stabilizer of the displayed
submodule is the invertible part of the matrix space with its ij entry
divisible by t^{max(0,a_i−a_j)}. Thus its orbit dimension is

    Σ_ij max(0,a_i−a_j) = Σ_{0≤s<l} d_s(r−d_s),

where d_s counts j with a_j≤s. Equivalently d_s is the dimension
of the coefficient subspace of V from U∩tˢRʳ modulo t^{s+1}.
These dimensions are invariant under the indicated matrix group.
Sum the orbit dimensions over the primary components. The orbit of
U under scalar GL(V) is contained in this product orbit. If U is
a brick, the scalar orbit has dimension r²−1. In particular

    r²−1 ≤ Σ_all layers d_s(r−d_s) ≤ m ⌊r²/4⌋.                       (1)

For m≤3 and r≥3 this is impossible. For m=4 formula (1) gives
Σ(d_s−r/2)²≤1. Let u=⌊r/2⌋. A generic projection V→kᵘ has rank
min(d_s,u) on each of the finitely many layer subspaces. The restriction
U→T⊗kᵘ is a filtered map, whose rank is at least the sum of these
graded ranks. The combined kernel and cokernel dimension is therefore
at most Σ|d_s−u|, bounded independently of r. The [scalar projection
theorem](2026-11-18-133318-coordinate-projections-and-generic-flags-of-large-socle-bricks.md) now gives the family for unbounded r. It also shows
that dim End_Γ(T)≥4 eventually along such a sequence, by comparing
dim Hom_Γ(U,(T⊗V)/U) with u(r−u)dim End_Γ(T). Since every endomorphism
commutes with a cyclic c, this endomorphism algebra is contained in
k[c] of dimension four. Equality then holds, and the whole image of Γ
must itself equal k[c], by commuting with End_Γ(T).

## Noncyclic coefficients of length at most three

Suppose rank one has only finitely many admissible submodules. Use the
[interval tests](2026-11-18-133134-split-inclusions-in-socle-chambers-give-bricks-at-rank-one-or-two.md#moving-submodules-in-the-interval): for any
varying irreducible family of submodules of T, either every member
contains the nonzero incoming endpoint I=(J+L)/L (when J⊆P), or every
member lies in the proper outgoing endpoint I′=(P∩J)/L (when L⊆J).
Repeated isomorphic indecomposable summands of T are already excluded.

If every nonzero vertex dimension is one, a sum of the vertex
idempotents with distinct scalar coefficients acts cyclically. For
dimensions 2,1 at vertices x,y respectively, a nonscalar local action
at x gives a nonzero square-zero radical element on the two-space.
Add different scalars at the two vertices to obtain a cyclic element.
Otherwise all local actions are scalar. Nonzero actions in both
directions between the vertices would compose on the two-space to
a rank-one endomorphism, which is impossible there. If there are
no cross actions the two copies at x are isomorphic simple summands.
If cross actions run only from x to y, arbitrary lines at x together
with the whole y-space give varying submodules spanning T and
intersecting in T_y. Hence the incoming test applies and I⊆T_y.
The contractions of U span T, so U has a nonzero component at y.
As T_y is one-dimensional, this gives I⊗v⊆U for some nonzero v,
contrary to admissibility. The reverse direction follows by dualizing
T and taking U-perpendicular, interchanging both tests.

It remains to consider just one vertex. In dimension two any nonzero
radical action gives a cyclic element, and scalar action alone repeats
a simple. In dimension three, without a cyclic element every radical
operator has rank at most one: a nilpotent of rank two has index three.
A linear space of rank-at-most-one operators has a common image line
or a common kernel hyperplane when it is nonzero. In fact two independent
rank-one tensors must share a factor, since their sum has rank at
most one; any third must then share that same factor with both. In
the common-image case all planes through the line are submodules.
They span T and meet in the image line, forcing I into that line.
Some nonzero radical operator acts nontrivially on U by the total
contraction condition. Its image in U contains a pure copy of the
line along a nonzero v, contradicting admissibility. The common-kernel
case is the dual assertion. Scalar action alone again repeats a simple.
This proves the length-three result.

## Projective and injective coefficients of any length

Take the acting algebra to be the image of Γ on T. The scalar
contractions of U give an epimorphism Uʳ→T. If T is projective
this splits, giving maps fᵢ:T→U whose composites with the respective
coordinate contractions sum to 1_T. If End_Γ(T) acts by scalars on
an applicable I, every column fᵢ restricts on I to inclusion along
a scalar vector. At least one vector is nonzero by the identity sum,
violating admissibility. Injectivity of T gives the dual argument
for scalar action modulo I′: the normalized dual coefficient T*
is projective over the opposite image algebra, and the contractions
of U-perpendicular span T*. Consequently neither of the applicable
scalar-action conditions can hold identically.

If dim End_Γ(T)≥4 and some element has degree at least three, the
[rank-two graph construction](2026-11-18-133134-split-inclusions-in-socle-chambers-give-bricks-at-rank-one-or-two.md#graphs-at-rank-two) proves the
claim. Otherwise use the [small-degree alternatives](2026-11-18-133134-split-inclusions-in-socle-chambers-give-bricks-at-rank-one-or-two.md#algebras-without-a-degree-three-element).
Under rank-one finiteness two summands have scalar ends and at
most one nonzero Hom direction. A single such direction forces
scalar action on I or modulo I′, and no direction gives endomorphism
dimension two. For indecomposable T let R be the radical of its local
endomorphism ring. If R²≠0 the varying radical images force one of
the same excluded scalar actions. If R²=0, the identity sum above
gives one column f:T→U with an invertible component, since the ring
is local. Dually there is a row g:T⊗V→T killing U with an invertible
component. The scalar parts a of f and b of g are both nonzero.
For u∈U, its scalar contraction by b belongs to RT because g(u)=0.
On RT the column f agrees with pure inclusion along a, as R²=0.
Hence the rank-one scalar map ab preserves U, impossible for a brick
of rank at least two. In particular the theorem covers a coefficient
which is a basic Frobenius algebra in its regular representation of
length at least four, since the right regular endomorphisms have that
same dimension.

## All semisimple multiplicities at a single sink

In the notation of the [two-dimensional sink theorem](2026-11-18-133416-stable-bricks-and-a-finite-test-at-a-single-two-dimensional-sink.md),
if G has infinite submodule lattice there is already a signed stable
family at sink rank one. Otherwise the lattice is finite, and every
vertex space of every subquotient T=P/L is uniserial over its local
corner. A radical element acts by a full Jordan block at each nonzero
vertex, as proved there. Choose these elements separately and add
different scalars on the different vertices. This gives one coefficient
acting cyclically on T.

Suppose an infinite set of bricks with m≤4 has unbounded r. The
filtered projection and Hom dimension arguments above only used
the scalar brick stabilizer, so apply to this partition as well.
They give m=4 and End_C(T)=k[c] of dimension four along the tail.
There are finitely many possible coefficient intervals. Any one of
these four-dimensional endomorphism algebras has an element of
minimal-polynomial degree four and therefore gives an infinite
rank-two graph family by the two-dimensional sink theorem. That
theorem gives one strictly signed stable weight.

For bounded ranks fix one r and one interval occurring infinitely
often. The cases r≤2 are in the same theorem. Otherwise select one
of the finitely many primary elementary-divisor types occurring
infinitely often. Its orbit under the primary matrix groups is
irreducible and has dimension at most m r²/4. Infinitely many
distinct scalar brick orbits of dimension r²−1 inside it force
dimension at least r²: a locally closed orbit of full dimension
would contain an open of the irreducible space. Thus m=4, r is even
and every layer dimension is r/2. The generic projection onto
r/2 scalar coordinates restricts to an isomorphism U→T^{r/2}.
Its complement in T⊗V is T⊗ker π. Brickness now gives
r²−1≤(r²/4)dim End_C(T) by the map Endₖ(V)→Hom_C(U,(T⊗V)/U).
Since r≥3, the endomorphism dimension must be four, and the same
rank-two graph and common-weight conclusion follows.
