# Four simples and fourth radical power zero

Date: 2026-12-24T17:50:26+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

## 1. The result

Let B be any finitely presented unital k-algebra, over any
field. Let T be tensor on left modules by a k-central
B-bimodule finite projective on the right. For V≠0 write
t(V) for its last nonzero iterate index, counting V at 0,
allowing infinity.

There is a connected split basic finite-dimensional k-algebra A
with **four simple modules and (rad A)⁴=0** and exact functors
M,X from left B-modules to left A-modules, with

    pd M(V) = 3 for t(V)=0,          2t(V)+4 for t(V)≥1,
    X(V) = Ω⁶ M(V),                  Ω² X(V) ≃ X(TV),                  (1)
    |M(V)| = c |V|,                  c' |TV| ≤ |X(V)| ≤ C |TV|.

Here Ω uses minimal projective covers, and |−| denotes
dimension in the finite case. All three constants are
positive. The formulas for syzygies and projective dimensions
hold also for arbitrary modules. Both right finitistic dimensions
can be required to be zero and Dᵇ(A-mod)=thick(A⊕DA), with D
the vector-space dual on finite modules.

Take [deletion of a state from a cycle](2026-12-24-114751-a-finitely-presented-algebra-of-cycles-with-exact-deletion-of-one-state.md),
so T C₀=0 and T C_{i+1}=C_i with |C_i|=i+1. Put

    L_{2i}=X(C_{i+1}),                L_{2i+1}=Ω X(C_{i+2}).

Then L₀ is nonzero projective, Ω L_{i+1}≃L_i,
pd L_i=i and |L_i|=Θ(i+1). For the odd terms use also the
bounded size ratio in one syzygy. This gives **infinite little
finitistic dimension with both bounds simultaneously**. For
comparison [a different construction](2026-12-24-124641-two-simple-modules-suffice-for-infinite-little-finitistic-dimension.md)
reaches two simples with eighth radical power zero and realizes
T in a single syzygy.

The problem in getting fourth power zero is the interaction
of **left and right** multiplication in a square-zero ideal.
We move both desired answers to middle homology of three-term
complexes. This removes the long products. A fourth vertex
allows us to cancel two copies of an unwanted term. We use
homological degrees, products in composition order, and
tensor signs without subscript over k.

## 2. A four-term resolution, with zero cokernel space at the last vertex

Use the [presentation and notation of §2](2026-12-24-124641-two-simple-modules-suffice-for-infinite-little-finitistic-dimension.md#2-a-three-vertex-algebra-determined-by-a-presentation)
for a finitely presented algebra R. Thus x₀=1, x₁,…,x_m are
the letters, H has indexed basis u₀,…,u_m, E⊂H⊗H is spanned by

    u_i u₀ − u₀ u_i     (1≤i≤m)

and the padded quadratic equations. We omit tensor signs on
words in the u's. Choose a complementary space F in E to the
displayed slides. Write s=dim F. The algebra Γ has three vertices
and two successive steps of arrows a_i,b_i, with the space of
length-two paths E* by sending b_j a_i to evaluation at (i,j).
For R-modules V the resolution with successive coefficients
x_i along the two steps has cokernel N(V) on spaces V,V^m,V^s.

Adjoin a fourth vertex 3 with arrows c_i from 2, again indexed
from 0 through m. Use E* also for the paths c_j b_i. For
paths c_k b_j a_i of length three take the space dual to the
following s-dimensional subspace of H^{⊗3}, by evaluation at
(i,j,k). For f=∑ f_{ij}u_i u_j in F use

    t_f = u₀ f + ∑ f_{ij} u_i (u_j u₀ − u₀ u_j)
        = f u₀ + ∑ f_{ij} (u₀ u_i − u_i u₀) u_j.                      (2)

The two expressions give membership in H⊗E and E⊗H, so
the quadratic path relations already imposed are respected.
Projection of the last two letters of the first expression
onto F along the slides gives u₀⊗f. This proves independence
on a basis of F. Denote the resulting algebra by G. Its
radical J satisfies J⁴=0.

Write P_i=G e_i and inflate N(V) along G→Γ. A minimal
resolution P(V) is

    P₃⊗V → P₂⊗V → P₁⊗V → P₀⊗V,                                      (3)

with differentials ∑ c_i⊗x_i, ∑ b_i⊗x_i, ∑ a_i⊗x_i,
respectively. Arrows act by right multiplication between left
projectives. The equations in E make this a complex. Only
vertex 3 remains to be checked. There the sequence is

    V → H*⊗V → E*⊗V → F*⊗V.

The first map is the graph v↦(x_i v). The slides identify
the kernel of the second with just that graph. Modulo the
image of the second, each class has a unique representative
vanishing on the slides. Indeed the components with indices
1,…,m in H*⊗V can eliminate the slide values, and a vector
mapping to zero slide values maps to zero by the equations.
On these representatives the third map is the identity on
F*⊗V, by the first expression in (2) and x₀=1. This proves
exactness, including for infinite V. The same split operations
work with V=R carrying a commuting right action.

## 3. Two complexes and one map

Suppose T₀,T₁ are two tensor operations on R-modules given by
left actions on the **same** finite projective right R-module
W. Write W⊕W'=R^r. We make a G-bimodule I satisfying

    I ⊗_G P(V)  ≃  N(T₀V)[1] ⊕ N(T₁V)[2]                               (4)

in the derived category of left G-modules. We will have

    J³I=J²IJ=JIJ²=IJ³=0.                                              (5)

On the left use Γ-modules inflated to G. In this section P̄₀
denotes Γ e₀, L=rad P̄₀, J₂=D(e₂Γ), Q=J₂/S₂ for its socle S₂,
and S_i denotes the simple at i. Use the following fixed terms
in degrees 2,1,0, each tensored on the right by R^r.

    U  = S₀ ⊕ S₁^m ⊕ S₂^s,
    D₂ = L ⊕ S₂^s,       D₁ = P̄₀ ⊕ J₂^s ⊕ U,       D₀ = Q^s ⊕ S₀.

Make two complexes, called H₀ and H₁. On W in H_i do the
[middle homology construction (5)](2026-12-24-124641-two-simple-modules-suffice-for-infinite-little-finitistic-dimension.md#middle-homology)
for the module N(W) with action i. Explicitly the terms used
there, with coefficient W, are

    L → P̄₀ ⊕ S₁^m ⊕ J₂^s → Q^s.

It is exact at both ends and has middle homology N(W). In
the remaining slots use identity disks on S₂^s between 2 and 1
and on S₀ between 1 and 0. On W' instead use the exact triples

    L → P̄₀ → S₀,                       S₂^s → J₂^s → Q^s,

and the isolated middle term U. This gives only middle homology,
namely N(W) with action i and U⊗W'. All these assertions persist
under evaluation on any V.

We want a map H₁→H₀ inducing zero between the desired answers
and the identity between the unwanted U⊗W' summands. We need
the map to be **constant**, so that later it can use just b₀.

* Add an identity disk with coefficient R^r on a new copy of U
  in degrees 1,0 of H₁ and in degrees 2,1 of H₀.
* In degree 1 in both complexes interchange the original and new
  U on W' alone, transporting the differentials. This is an
  automorphism of the term using the idempotent for W'.
* Use α from the new U in H₁ to the new U in H₀, the identity
  with coefficient R^r and zero everywhere else.

The component into the new U from degree 2 in H₁ is zero.
The component out of the new U to degree 0 in H₀ is zero.
Thus α is a chain map. On W it goes from one disk to the
other, and on W' it acts as required.

Use [simultaneous linearization](2026-12-24-025647-lifting-three-term-complexes-through-a-presentation.md#1-retaining-both-differentials)
separately on H₀ and H₁, as in
[§3 of the construction on two simples](2026-12-24-124641-two-simple-modules-suffice-for-infinite-little-finitistic-dimension.md#linear-maps).
We detail why this keeps the required map. Lift the two
differentials with coefficients in the spaces of Γ-maps,
taking the specified zero blocks to be zero already in
the lifts. With the notation of the linearization, the old
middle term still occurs, and its incoming and outgoing blocks
are A₀ and B₀, the coefficient matrices of the lifts. The
other blocks introduce copies of the two outer terms. In
particular both zero blocks are preserved. The same α extended
by zero is a chain map. In the two disk eliminations one
first takes the subcomplex restricting the top along the
column of words and keeping only the old middle and the Q
part in degree 1. Then one divides out the disk given by Q
and projects the bottom by the row of words. Both steps
commute with α since α uses only the old middle. Thus α on
homology is unchanged, also after tensoring with V.

We continue to write H_i for the linearized complexes.
Take the cone of α, with H₀ in degrees 2,1,0 and H₁ shifted
up one degree. It gives the right side of (4). Indeed each
H_i has just one homology group, in degree 1. The map in the
derived category identifies with its map there by canonical
truncation. The identity pair cancels and the remaining map
is zero. This proves the **splitting** in (4). The argument
works before evaluation over Γ and R and commutes with
evaluation, since the terms and homology in the triples are
right projective.

## 4. The ideal and its products

In degree i of this cone let I e_i be the fixed left Γ-module
multiplying R. Take the coefficients of x_j in differential
1, 2 or 3 as the right actions of a_j,b_j or c_j, respectively.
This includes α in the b₀ action. Consecutive products on
each triple have coefficient arrays in E by linearization
and padding. Products crossing α are zero coefficient by
coefficient by the two zero blocks. Hence all quadratic
relations of G hold and every product of three arrows on
the right acts by zero. These are Γ-maps and we have a
G-bimodule. Its evaluation on (3) is exactly the cone. This
proves (4).

The left action factors through Γ. In each triple the outer
terms, including the added copies, are killed by J². Thus
images of all single arrows on the right are killed on the
left by J², since each uses at least one outer term or the
semisimple map α. A two-arrow product goes from a degree-two
term to a degree-zero term in one triple. Every Γ-map
between these terms has semisimple image. Indeed aside from
semisimple summands the only case is L→Q. The two supports
intersect only at 1. This proves (5).

For the extra assertions include in I two copies of every
left vertex simple tensored with each of the three right
modules for the identity disks. The disk at steps i−1,i
has one copy of k at each of these vertices and only the
index-zero arrow acting by 1. Their tensors with (3) are
acyclic, and (5) persists. Form A=G⋉I with I²=0. It is
connected and split basic with radical J⊕I. Now J⁴=0
and (5) imply (rad A)⁴=0.

For clarity each left simple embeds in I. This forces any
radical map from a nonzero projective right module to a
projective right module to have nonzero kernel, by using in
any source summand e_i A a nonzero element killed on the
left by rad A. Hence both right finitistic dimensions are
zero. As in [the two-simple proof](2026-12-24-124641-two-simple-modules-suffice-for-infinite-little-finitistic-dimension.md#5-the-size-of-the-radical-and-the-opposite-side)
the disks at 0,1 give at least two copies of every left
simple as summands of rad(A e₁), disjoint from its radical.
The disks at 1,2 give a right socle element at 1, so A e₁
occurs in the cover of DA. Since each simple has multiplicity
one in soc DA, after changing basis at least one of the two
copies belongs to Ω DA, still as a summand. This proves
thick generation.

## 5. The minimal resolution

Take R=B×B, T₀(V,V')=(TV,0), T₁(V,V')=(0,TV). Write P(i,V)
for (3) on input V in factor i alone and M(V) for the
cokernel of the first-factor resolution, inflated to A. Take

    Q⁰=P(0,V),             Qʲ=P(0,T^j V)[2j] ⊕ P(1,T^j V)[2j+1]      (j≥1).

Equation (4) gives quasi-isomorphisms

    Q^{j+1} → (I ⊗_G Qʲ)[1],

chosen zero into the acyclic part from factor 1. Take the
sum of A⊗_G Qʲ and add these maps into the ideal part as
degree-minus-one differentials. They anticommute with the
internal differentials and compose to zero because I²=0.
Over G there remain Q⁰ and acyclic pairs, giving an A-resolution
by projection to M(V). The entries are radical so this
resolution is minimal. As in [§6 of the two-simple proof](2026-12-24-124641-two-simple-modules-suffice-for-infinite-little-finitistic-dimension.md#6-one-step-of-minimal-syzygy)
the maps can be chosen once on the regular B-module, since
the source terms are projective over G⊗Bᵒᵖ and the cones
bounded acyclic complexes of right projectives. Evaluating
and shifting gives functorial choices, and all syzygies
are exact functors of the input by the kernel sequences.

The last term gives (1). The extra part P(1,TV)[3] ends in
degree 6. Thus starting in degree 7 the terms and maps
between them agree with those for TV two degrees earlier.
Taking cokernels at 7 gives Ω² X(V)≃X(TV). At 6 the top has
at least |TV| copies of the simple at 3, and the size of
the projective there is at most a constant times
|TV|+|T²V|+|T³V|. Since T is bounded on sizes, this gives
the remaining inequalities.
