# Membership in one derived equivalence class of finite-dimensional algebras is undecidable

Date: 2027-01-01T09:27:39+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

## 1. Statement

Over every field k there is **one fixed finite-dimensional
algebra A** for which the following problem is undecidable.

> Given the multiplication table of a finite-dimensional
> algebra B, are the bounded derived categories of finite
> modules of A and B k-linearly triangle equivalent?

For each prime field the construction takes a fixed A
there and a computable sequence B_n of tables there.
For **every extension** k of that prime field, simultaneously,

    Dᵇ(mod B_n) ≃ Dᵇ(mod A)       iff n∈W,                             (1)

where W is a fixed computably enumerable complete set.
We suppress scalar extension in (1). All tables are
connected split basic, with a fixed number of simples
and a common bound on the Loewy length. The same
equivalence test holds using perfect categories alone
or unbounded categories of all modules. Over a finite
field the general membership problem for this A is
Σ⁰₁-complete. On the indicated computable sequence it
is Σ⁰₁-complete in all characteristics.

The reduction uses [Gorenstein-projective counter orbits](2027-01-01-092504-every-reversible-counter-runs-on-gorenstein-projectives.md),
proved/agent. We give the passage from those orbits to
ordinary derived equivalences separately, since in this
problem the equivalences are completely unrestricted.
A single additional projective with a large local
endomorphism ring forces any such equivalence to identify
the two copies of a specified regular module.

We use Rickard's derived Morita theorem, for instance
[Jasso–Krause–Schroll, arXiv:2509.06369v2](https://arxiv.org/abs/2509.06369v2),
main.tex lines 517–547 and 887–905. Our algebras are
finite-dimensional over a field. Existence of a tilting
complex with given endomorphism ring is equivalent to
equivalence of perfect categories and to equivalence
of unbounded derived categories. Such an equivalence
restricts to bounded finite objects because they are
characterized by finite total graded Hom from every
perfect object, equivalently from a perfect generator.
Conversely a bounded equivalence preserves the perfect
objects, characterized by vanishing of maps to each
bounded object in all sufficiently large positive shifts.
For the converse characterization test at the sum of
simples using a bounded-above minimal resolution.
We thus have these equivalences of **existence** without
any standardness assumption on a given equivalence.

## 2. The additional projective

Let R be a split basic finite-dimensional algebra, and
M an indecomposable nonprojective finite left R-module
with split local endomorphism algebra. Put

    C_M = add(R⊕M).

Form an additive category C_M^+ by adding one object t
with

    End(t)=L=k⊕V,     V²=0,         dim V=r≥1,
    Hom(t,X)=0,       Hom(X,t)=Hom_R(X,R)        (X∈C_M).

On the last space precompose in the usual way and
let L act by its quotient k. These rules define all
compositions. Take sums and summands. Write

    A_M = End_{C_M^+}(R⊕M⊕t).

We use right modules over A_M, so the finite projectives
are precisely C_M^+ by Yoneda, with their original Hom
directions. In particular t also denotes the corresponding
right projective. Call the objects in C_M old.

**Claim.** Let M,N be as above and Gorenstein-projective,
and choose r larger than the dimensions of the endomorphism
algebras of the indecomposable old objects in C_N.
Then A_M and A_N are derived equivalent if and only if,
up to twisting by an algebra automorphism of R, M and
N lie on the same two-sided stable syzygy orbit.

## 3. Moving one step

Let M′=ΩM with exact sequence

    0 → M′ → P → M → 0

from a projective cover. Since Ext¹_R(M,R)=0, the
inclusion is a left add R approximation. The general
construction here is the tilting complex from an
approximation sequence. We include the argument for
the additional object. Work in Kᵇ(C_M^+) and take
the complex

    T = R ⊕ t ⊕ [ P → M ],

where the bracket Z is in degrees 0,1. It generates
since P∈add R. Maps from any projective R-module Y
to Z have cohomology only in degree zero and there
give Hom_R(Y,M′). Maps back have the same concentration
by the approximation, with degree zero Hom_R(M′,Y).
Maps to t are just the case Y=R of this second
calculation with the action through k. Maps from t
to Z are zero.

In the endomorphism complex of Z a degree-minus-one
cycle is zero since P→M is surjective. A degree-one
map P→M lifts to P and so is a boundary. In degree
zero restrict to the kernel M′. Every endomorphism
there extends into P by the left approximation and
then induces an endomorphism of M. A chain map zero
on M′ has P-component factoring through P→M and the
resulting M→P is a homotopy to zero. This identifies
End(Z) with End_R(M′), compatibly with the maps
already computed. Thus T is tilting with endomorphism
ring A_{M′}. Syzygy and its inverse preserve nonprojective
indecomposables in the stable Gorenstein-projective
category, with representatives having no projective
summands. The endomorphism residue stays k, since
maps through projectives lie in the radical on these
indecomposables. This proves sufficiency by iteration,
since twisting by an automorphism just transports the
whole category with its regular object and preserves
the construction of t.

## 4. Recovering the distinguished projective

Suppose we have a triangle equivalence

    Dᵇ(mod A_N) → Dᵇ(mod A_M).

Use bounded minimal complexes to represent the images
of the indecomposable projectives, and let T be their
sum. It generates Kᵇ(C_M^+) and has zero self-maps
in nonzero shifts. We first prove that the summands
t in its terms all occur in one degree.

Project to Kᵇ(add t) by deleting the old summands,
a functor π since there are no maps out of t to them.
Some t must occur by generation. Let a,b be its first
and last degrees. If a<b, a nonzero element of V from
one t in degree b to one in degree a gives a negative
self-map of T. It is a cycle since V kills V and all
maps into t from old summands, and all t-to-t
differential entries are radical by minimality. It is
not a boundary since its projection by π has no
possible homotopy in the preceding degree. This proves
a=b. Shift the equivalence to put this degree at zero.

For each indecomposable summand of T involving t
the same argument now embeds the vector space V into
its degree-zero endomorphism algebra. By the choice
of r, only the image T_t of t on the N side can
involve t on the M side. In particular every old
projective has image in Kᵇ(C_M).

We show that this last inclusion is onto the old
perfect category. On either side the kernel of π
is precisely the old perfect category, by the
degreewise split triangle of the t subcomplex and
the old quotient. Take a preimage of an old perfect
object on the M side and represent it by a minimal
bounded complex. Project the image of its t subcomplex
by π on the M side. This gives zero since the image
of the old quotient also projects to zero.

But a nonempty minimal complex of t's on the N
side cannot have projected image zero. The object
πT_t consists of m≥1 copies of t in degree zero.
On endomorphisms the composite functor gives a
unital algebra map

    ρ:L → Mat_m(L).

The cohomology of the projected image, computed as
a complex of right L-modules, is that of the termwise
complex with L replaced by L^m and matrices acted
on by ρ. Indeed the stupid filtration triangles give
a single row in the cohomology spectral sequence
since the projected images of the terms are concentrated
in degree zero. Thus this computation uses no choice of
a lift of the equivalence. In the highest nonempty
degree the incoming image lies in copies of ρ(V)L^m,
a proper subspace since ρ(V)²=0. The resulting nonzero
cohomology is a contradiction. This proves surjectivity
onto the old perfect category.

Since t on the N side is left orthogonal to all old
objects in every degree, T_t is left orthogonal to
Kᵇ(C_M). The same is true of the subcomplex of t's
in T_t. Its old quotient is then itself left orthogonal
to the old category, hence zero. By indecomposability,
T_t≅t. Finally, on the old perfect category the functor

    X ↦ Hom(X,t)

is represented by the old regular **R**, termwise
by definition, hence also after passing to homotopy.
Thus the equivalence takes R to R by Yoneda, with
the same common shift already fixed.

## 5. The remaining projective

Let S be the simple right A_M-module at the summand M.
Its preimage under the equivalence has cohomology
supported only at the N vertex. Indeed maps into all
shifts from R and t vanish. Any two nonzero modules
with this support have a nonzero map between them,
by projecting onto the unique simple and including
it in the socle. If the first and last cohomologies
of the preimage are in degrees i<j, the projection
to the last followed by such a map to the first
and its inclusion gives a nonzero self-map of
degree i−j. It is detected on cohomology. A simple
has no such negative map. Thus the preimage is a
shift of one module, and this module is simple
since its endomorphisms form a division algebra
(use the same top-to-socle map if the length exceeds
one).

Let T_N be the image of the remaining projective N,
a minimal complex in Kᵇ(C_M). The graded dimensions
of maps from T_N into S count the occurrences of
M in its terms since the differentials are radical.
By the preceding paragraph there is **exactly one**
such occurrence, with multiplicity one. Regard
T_N as a complex of R-modules. Its cohomology is
computed by maps from R, and therefore concentrated
in degree zero and equal to N up to an automorphism
of R. Indeed the identification of the two regular
objects identifies their endomorphism rings Rᵒᵖ
up to such an automorphism, acting by precomposition.

In D_sg(R) all its terms except the one M disappear
by the stupid filtration. Thus N, up to twisting, is
a shift of M. By the fully faithful embedding of
stable Gorenstein-projectives, this is the required
orbit condition. This completes the claim.

## 6. The reduction

Take R and M_x from the Gorenstein-projective counter
proof, with the **first** reversible system, and put

    N=M_{q₀},        M=M_{q_n},       A=A_N,       B_n=A_M.

Fix r once using **only** N and R as in §2. On W the
module M is a forward syzygy of N, so §3 applies.
Off W the limiting lower rates in (8) of the counter
proof differ,

    liminf_i β_i(N)/(1+i)¹² = 0,     liminf_i β_i(M)/(1+i)¹² > 0.

These rates are unchanged by twisting, which only
permutes projective types, and by any fixed shift
along the stable syzygy orbit. Indeed after shifting
far enough a stable isomorphism of these syzygies is
an actual isomorphism by cancellation of projectives.
So §5 excludes every derived equivalence in this case.
This proves (1). The finite data of §2 are computed
by linear algebra from the prime-field modules and all
Hom spaces commute with field extension. The split
residue assumption on M_x follows from its stable
version in the counter proof, since projective
factorizations are radical.

The algebras have exactly two more simples than R.
They are connected since all old indecomposables
have nonzero maps to t, using that M embeds in a
projective. We justify the uniform Loewy bound.
Let L₀ be the Loewy length of R and b an upper bound
on the dimensions of the stable endomorphism rings
of the M_x. Consider any product of radical maps
between old indecomposables. A string of b successive
radical endomorphisms of M factors through a projective,
since the stable radical has nilpotence index at most b.
Insert such factorizations for disjoint strings, expanding
the projective intermediates into indecomposables.
Between successive projectives the composite is radical
in the projective category. This is immediate for an
original radical step, and for a passage through M
follows since a nonradical component between indecomposable
projectives would make a projective a summand of M.
Consecutive inserted factorizations may be chosen with
each single passage P→M→P′ treated in this way.
Consequently a nonzero product can visit at most L₀
projectives including inserted visits, and gaps before,
between or after visits are bounded by b+2 arrows
by using consecutive blocks of size b in each original
M string. Hence the length is uniformly bounded.
The extra vertex permits just entry and a bounded
number of radical endomorphisms. All algebras are
split basic by the endomorphism description.

Finally over a finite field membership for arbitrary
input tables is computably enumerable. Enumerate bounded
finite projective complexes and presentations of their
projective terms as split summands of free modules.
Test the endomorphism algebra and shifted vanishings
by linear algebra and finite enumeration. Generation
is witnessed by finite cones, shifts, sums, retracts
and homotopies producing the regular module. These
witnesses can be enumerated, giving the upper bound.

## 7. Even the lengths of tilting complexes cannot be bounded computably

For n∈W let j_n be the forward time from q₀ to q_n.
It is unique because that orbit visits infinitely
many different checkpoints. Then **every** tilting
complex over B_n with endomorphism algebra A has width
at least h j_n. Width means the last term degree minus
the first after passage to a minimal representative.
The reverse direction has the same lower bound.

Indeed §§4–5 force the term for t at degree zero after
a common shift and a single occurrence of M in T_N
at degree l. In the singularity category the twisted N
is M[−l], whereas M≅N[−h j_n]. There can be no
isomorphism of N with a nonzero shift of an automorphism
twist of itself. Such an isomorphism would force eventual
periodicity of its Betti numbers, contradicting their
unboundedness along the infinitely many different
checkpoints by (2) of the counter proof. Thus |l|=h j_n.
This applies to any proposed tilting complex by Rickard's
theorem using the corresponding standard equivalence.
For the reverse direction projective occurrences are
detected by maps into shifted simples. The argument of
§5 identifies the simple at M with the simple at N
up to the shift l in absolute value. The equivalence
also identifies the simple at t with the simple at t
without a shift, since old images have no t terms
and t has been fixed. Testing these two simples gives
the same lower bound on the inverse tilting complex.

A computable upper bound on the least such width in
terms of the input length or the vector-space dimension
of B_n would therefore decide W, by running the
reversible system from q₀ for that many steps and
checking for q_n. This argument holds also in
characteristic zero, independently of any decision
problem for equations over the base field.
