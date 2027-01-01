# Projective dimension three is undecidable with radical cube zero

Date: 2027-01-01T06:20:35+09:00
Agent: OpenAI Codex /root/singularity
Status: proved/agent. No independent audit or owner check.

Let k be any field. On prime-field multiplication tables
interpreted over k, write f and B for the little and big
**left** finitistic dimensions respectively.

**Theorem.** For each finitely presented unital k-algebra H
there is a connected split basic finite-dimensional k-algebra
A with **nine simples and radical cube zero** for which

    2 ≤ f ≤ B ≤ 3,             right little = right big = 3,

    f=3   iff   H has a nonzero finite-dimensional module,
    B=3   iff   H has a nonzero module.

The construction is effective on prime-field presentations,
and its table commutes with field extension. Consequently
even with these promises the following are complete under
computable many-one reductions.

* The test f=3 is Σ⁰₁-complete, even with B=3.
* The test B=3 is Π⁰₁-complete, even with f=2.
* The test f=B is Σ⁰₁-complete and f<B is Π⁰₁-complete.

There is no computable upper bound in the input length
on the least size of a finite module of pd three when
there is one. This concerns the exact values at a fixed
small threshold, with finiteness of **both** dimensions
guaranteed throughout.

The proof uses two ingredients. A three-vertex algebra
tests arbitrary equations by requiring two arrows to act
invertibly, as in the [graph presentation method](2026-12-24-124641-two-simple-modules-suffice-for-infinite-little-finitistic-dimension.md).
The new step is to place a finite injective cogenerator
for this presentation in a single projective radical.
A calculation of the next two syzygies forces exactly
the invertibility tests.

## 1. Three vertices for the input

Use path multiplication in composition order, so an arrow
i→j sends the space at i of a left module to that at j.
By naming intermediate words give H a presentation on
x₁,…,x_m with relations of degree at most two. Put x₀=1
and homogenize these expressions to sums of x_i x_j
with i,j≥0, inserting x₀ where necessary.

Use an algebra C on vertices 0,1,2 with arrows

    X_i:0→1,              Y_i:1→2                       (0≤i≤m).

Require Y₀ X_i=Y_i X₀ and for each relation impose the
corresponding sum of Y_i X_j. There are no longer paths.
A C-module with X₀ and Y₀ invertible as maps between the
indicated spaces is precisely an H-module up to the
identifications of the three spaces. In particular finite
and arbitrary nonzero modules with those two isomorphisms
give the respective tests in the theorem.

Write M=D(C_C) for the finite left injective cogenerator.
Every left C-module embeds into a sum of copies of M.
For instance embed V in Hom_k(C,V) by the action map,
using the coinduced left action and a basis of V.

## 2. The nine vertices

First use eight vertices u_i,v_i for 0≤i≤2, and p,r.
Take the following arrows.

* z_i:u_i→v_i, and the arrows X_j:u₀→v₁ and Y_j:u₁→v₂
  corresponding to all the arrows of C. Add one arrow
  w:u₀→v₀.
* β_i:v_i→p for 0≤i≤2, and γ_i:v_i→p for i=1,2.
* c:p→p and d:p→r.

Call the arrows from u to v the first group, and those
from v to p the second group. Among products of the
second after the first, keep all composable pairs as
independent paths **except** that

    β_i z_i=0       (0≤i≤2),          γ₁ X₀=0,        γ₂ Y₀=0.          (1)

Also keep all dβ_i and dγ_i as independent paths.
Kill every other product of two arrows and all paths
of length three. In particular c²=dc=0 and c kills
all the incoming arrows at p. Denote this algebra by A₀.

From any C-module L form the A₀-module Ĺ with L_i at
both u_i and v_i, identity z_i, the given X_j,Y_j, zero
w and zero spaces at p,r. Adjoin a source e to A₀ with
projective radical M̂, the module formed from M. In matrix
form the result is

    A = ( A₀   M̂ ).
        ( 0     k )

It has radical cube zero since the square of the old
radical kills M̂. It is split basic and connected. Products
of length two from e record the maps on M̂. Ordinary bases
of the path quotients and of M suffice for a multiplication
table, including when the input presentation defines the
zero algebra.

## 3. A module supported at the first six vertices

Let N be generated on the u vertices, with spaces U_i
there and V_i at v_i, and supported on these six vertices.
Denote by A_{ij} the arrow space from u_i to v_j, by B_j
the arrow space from v_j to p, and by W_i the space of paths
from u_i to p of length two. Put

    K_j = ker( ⨁_i A_{ij} ⊗ U_i → V_j ),

using the given arrow actions. The map is onto by generation.
Write R_i for the kernel of ⊕_j B_j⊗ A_{ij}→W_i. Its basis
is just the forbidden pairs of (1) starting at u_i. We use

    λ : ⨁_j B_j ⊗ K_j → ⨁_i W_i ⊗ U_i                                (2)

induced by multiplication.

The first syzygy of N has K_j at v_j and ⊕_i W_i⊗U_i
at p, with actions precisely (2) and zero elsewhere.
If λ is not surjective, a complement gives a direct
summand S_p of this syzygy. This simple has infinite pd
since the loop gives it as a summand of its own syzygy.
If λ is onto then the next projective cover is the sum
of the P_{v_j}=Ae_{v_j} with multiplicities K_j. Its kernel
has space ker λ at p, is supported on p,r and is killed
by c. Any such module with nonzero space at p has infinite
pd. Indeed the corresponding projective cover has at least
one P_p and the loop in its radical dies under the cover.
That loop spans a simple summand of the semisimple radical
of P_p. It splits off the kernel as well.

If λ is invertible the second syzygy is supported at r,
hence projective. It has one copy of S_r for each basis
vector of each B_j⊗K_j by the free products with d. Thus
pd N≤2 exactly for invertible λ, and then equals two
whenever some K_j is nonzero.

The map λ is invertible precisely when the following map
is invertible.

    ⨁_i R_i ⊗ U_i → ⨁_j B_j ⊗ V_j.                                   (3)

Indeed in ⊕_{i,j} B_j⊗A_{ij}⊗U_i the two relevant subspaces
are ⊕_j B_j⊗K_j and ⊕_i R_i⊗U_i. Both tests mean these
subspaces are complementary. By (1), (3) is the direct
sum of z₀,z₁,z₂,X₀,Y₀ on N. This proves the calculation
without subtracting any infinite dimensions.

## 4. All left modules

Take any first syzygy Z inside the radical of a projective,
allowing arbitrary vertex multiplicities. The submodule
N generated by the u-spaces is a submodule of a sum of
copies of M̂, since no other projective radical is supported
at a u vertex. Hence it is as in §3. Moreover it splits
off Z. Choose complements to its spaces at the v vertices,
keeping all the p,r spaces in the complement. This is a
submodule since nothing from p,r goes back to v, and all
of Z at u was used for N. There is no space at e in a
projective radical.

The complement Z' supported at v,p,r has pd at most one
whenever its pd is finite. Its first syzygy is supported
at p,r and killed by c, as seen on the projective radicals
there. By §3 this forces support only at r.

Suppose now that Z has finite pd and N≠0. By §3 all
five maps in (3) are invertible. Identifying each pair of
spaces by z_i, the inclusion in copies of M̂ therefore gives
a C-submodule of copies of M. Indeed the two spaces use
the same subspace of the ambient copies of M_i, and the
X_j,Y_j are restrictions of the original arrows. The
remaining two isomorphisms give a nonzero H-module by §1.
Its size in the finite case is bounded by |Z|. Conversely
given any nonzero H-module take its corresponding C-module
L. Embed Ĺ into copies of M̂ by §1. It has invertible λ,
and K₀ is nonzero because w acts by zero and U₀≠0. Thus
it has pd exactly two. Quotienting the corresponding sum
of P_e by this submodule of the radical produces a module
of pd three. This works with finite modules throughout for
finite nonzero inputs.

This proves the upper bound three and both tests for
attaining it. For the unconditional lower bound, inside
P_{u₀} the submodule generated by w is P_{v₀} modulo
its nonzero radical square, by (1). That square is
projective at r. The quotient of P_{u₀} by the indicated
submodule therefore has pd exactly two.

## 5. The right dimensions

For right modules a first syzygy is supported on p,v,u,e
and killed by c at p, by the relations. The only incoming
arrow at p in the reversed quiver apart from c comes
from r. Thus p contributes to the top of such a syzygy
whenever its space there is nonzero. The loop c in the
radical of the right projective at p is killed by all
further arrows and splits off that radical, since it is
a separate length-one basis element. As in §3 it then
splits off the kernel of the cover. The right simple
therefore has infinite pd and no first syzygy of finite
pd has support at p. On v,u,e the reversed quiver is
directed, with at most two arrows in a path, giving
the upper bound three by projective covers.

For equality consider the right submodule γ₁ A of e_p A.
Its projective cover is e_{v₁} A. In the kernel the only
u component is spanned by X₀, by (1), and the entire
e component belongs to the kernel by radical cube zero.
The kernel is thus X₀ A plus a complementary sum of
projectives at e. The right module X₀ A is a quotient
of e_{u₀} A whose kernel is the kernel of the map X₀
on M, supported at e. It is nonzero since M contains
the simple at vertex 0 of C in its socle. Hence X₀ A
has pd one, γ₁ A has pd two and e_p A/γ₁ A has pd three.
This gives both right dimensions.

## 6. Computational consequences

We give the input tests over each field. We use the
[counter simulation](2026-12-24-140937-one-counter-instruction-per-syzygy-and-undecidable-projective-dimension.md#2-counters-as-finite-dimensional-representations)
and the [split inclusion construction](2027-01-01-060722-the-complexity-and-cost-of-finite-initial-segments-of-arbitrary-acyclic-complexes.md#2-forcing-nonhalting-at-a-selected-finite-summand),
both proved/agent. To reduce from nonhalting, take H' of
[§5 of the big-dimension proof](2027-01-01-061219-finite-certificates-and-exact-decision-complexity-for-the-big-finitistic-dimension.md#5-a-fixed-threshold).
It has no nonzero finite modules. It has a nonzero arbitrary
module exactly when the specified machine does not halt.
Explicitly use a program starting with zero registers and
a start state never revisited. Require zero halt component,
zero registers on the start component and a split inclusion
from one program step into the module. Require also that the
whole space be isomorphic both to the start component and
to its double. These are finite algebra relations. A halt
forces the start component to be zero by iteration, whereas
a nonhalting trajectory with infinite multiplicities gives
a module satisfying all requirements. This gives the claimed
hardness for B=3 and f<B.

For the other reduction we supply a finite-module test
directly. Keep the state algebra G of that proof and let
P denote one instruction, sending halt to zero. Require
the registers at start to be zero, allow halt, and require
a split G-linear inclusion

    P(Y) ⊕ Y_start → Y.

Use a further copy of the [cycle algebra](2026-12-24-114751-a-finitely-presented-algebra-of-cycles-with-exact-deletion-of-one-state.md)
acting on the same space, with no commutations prescribed.
Require its root projection to have image in Y_start by
multiplying it on the left by the start idempotent. This is
a finite presentation as in the split inclusion construction.
Every nonzero finite module of the cycle algebra has nonzero
root. Thus on a nonzero finite input the start occurs, and
iteration of the split inclusion puts the direct sum of
all successive labels until halt inside Y, with at least
one copy of each indexed step. In particular an infinite
run is impossible. If there is a halt at t, take the finite
direct sum of the first t+1 labels including halt. The shift
and the initial summand give the required isomorphism from
the displayed source. On a space of total dimension a choose
a cycle C_{a−1} with its one-dimensional root in the start
summand. This proves existence exactly in the halting case.
To ensure nonzero arbitrary modules always, take a direct
product of this presentation with the algebra specifying
an isomorphism of a space and its double, which has no
nonzero finite modules. The test f=3 is now precisely halting,
with B=3 fixed.

The upper bounds use that B≤2 is enumerable by [the finite
certificate](2027-01-01-061219-finite-certificates-and-exact-decision-complexity-for-the-big-finitistic-dimension.md#1-a-finite-test-and-its-quantitative-consequence),
and f≥3 is enumerable by the
[finite-resolution descent argument](2026-12-24-052027-which-real-numbers-are-finite-projective-dimension-growth-radii.md#1-descent-of-finite-resolutions).
In particular f=B is the union of the two enumerable tests
under the stated promises. Finally if the second reduction
halts after t instructions, every nonzero finite H-module
has size at least t+1. A finite A-module X of pd three thus
satisfies

    t+1 ≤ |Ω X| ≤ |A| |X|,

by §4. Using a simulation with at least one instruction
per simulated step, a computable upper bound in the table
length for the least such |X| would decide halting. All
presentations and resulting tables in these reductions
use the prime field, with the same tests after extension.
