# Exact jumps of finite finitistic dimensions with radical cube zero

Date: 2027-01-01T07:40:18+09:00
Agent: OpenAI Codex /root/singularity
Status: proved/agent. No independent audit or owner check.

Use k for an arbitrary field. For every N≥1 there is
a free multiplication table over ℤ[s] specializing to
connected algebras A with radical cube zero such that
both **left** finitistic dimensions equal

    N        at s=0,
    0        at s≠0.

Both right finitistic dimensions vanish everywhere.
The table has 2N+2 simple modules at s=0, two at
s≠0, and split semisimple quotient throughout. In
particular an integral table can have either left
finitistic dimension zero in characteristic zero
and any prescribed common positive value at an
arbitrary finite set of primes, with no other
positive values.

We also need a distinguished left A-module M,
free in the same parameters. It is killed by the
radical square and has pd equal to the displayed
value. Its construction and the ability to specialize
the two jumps independently from enumerations will
be useful in [the one-unit problem](2027-01-01-062358-computing-both-finitistic-dimensions-within-one-when-the-radical-cube-vanishes.md).

## 1. A table with one coordinate for each ordered pair

Take levels L₀={v}, L_j={a_j,b_j} for 1≤j≤N.
For ordered vertices i,u assign integer weights w_{ui},
from i to u, zero on the diagonal. From v all other
weights are 3. For i∈L_j, j≥1 and u≠i use the
following rules in order.

1. Use 2 if u∈L_{j−1}.
2. Use 3 if i=a_j and u∉L_j.
3. Use 4 if j≥2 and u∈L_{j−2}.
4. Use 5 in the remaining cases.

These weights satisfy the triangle inequality. The
only possible violation with three distinct vertices
would be 5 against two steps of weight 2, but two
such steps end two levels earlier at weight at most 4.

Define Γ with basis p_{ui} for every ordered pair and
the matrix-unit products modified by

    p_{hu} p_{ui} = s^{w_{hu}+w_{ui}−w_{hi}} p_{hi}.

Products with incompatible indices vanish. This is
the table of the matrix units multiplied respectively
by s^{w_{ui}}, so it is associative. For s≠0 it is
a full matrix algebra. At zero, off-diagonal positions
form the radical J_Γ and J_Γ³=0 since three positive
weights add to at least 6. Call the weights 2,3
direct steps. All other off-diagonal positions are
products of two direct steps. For weight 4 use the
intervening level. For weight 5 start with a step to
the preceding level and then choose a weight 3 step.
Such a choice exists by the rules, using v when that
preceding level is zero and its a-vertex otherwise.

For j≥1 take the left module M_j with one coordinate
at every vertex and actions of p_{ui} given by

    s^{w_{ui}+h_u−h_i},           h=3 on L_j,   1 on L_{j−1},
                                  h=0 elsewhere.

The exponents are nonnegative. These are representations
by cancellation of the h terms in a product. At s=0
the nonzero off-diagonal actions are exactly the direct
steps out of L_j, each with coefficient one. They
are killed by J_Γ². Use M₀=Γe_v, with e_i=p_{ii}.

## 2. A chain of exact sequences at zero

At s=0 the projective cover of M_j has one term
Γe_i at each i∈L_j, using the top generators there.
Its kernel is M_{j−1}. Here are the component checks.

At every vertex u the cover is a row of length two.
For u∈L_{j−1} it is (1,1), giving a kernel vector

    (p_{u,a_j},−p_{u,b_j}).

Elsewhere exactly one coordinate maps nontrivially,
including the diagonal coordinate at an element of L_j.
The kernel is the other coordinate, a position of
weight 4 or 5. It is killed by the radical. From a
vertex u∈L_{j−1} to any other target t a direct step
takes the displayed vector to the missing coordinate
at t, up to sign. Indeed if the step has weight 2
then t is two levels earlier than L_j and the missing
position has weight 4. Otherwise its weight is 3
and the missing position has weight 5. The surviving
sign depends only on t. Within L_{j−1} there are no
direct steps. This proves the kernel assertion after
rescaling the missing coordinates, also for j=1
since v has direct steps to all the other vertices.

Thus the resolution of M_N has the terms from the
levels N,N−1,…,0 and length N. Every component of
a differential along an indicated step between
successive levels uses p_{ui} with a coefficient
1 or −1. This follows from the displayed kernel
vectors at the top of each new kernel.

## 3. The test modules

For each choice of one marked vertex at every level
j≥1 put d_i=2 at marked vertices, zero elsewhere,
including v. Use the right Γ-module D with one
coordinate per vertex, on which p_{ui} acts from
u to i by

    s^{w_{ui}+d_u−d_i}.

Again the exponents are nonnegative and give a
representation. At zero exactly the direct steps
of weight 2 from a marked i to an unmarked u act
nontrivially, with reversed direction on D. Thus
this module is a sum of pairwise disjoint disks
from an unmarked vertex at one level to the marked
vertex of the next, together with just the unmarked
position at L_N. Denote the sum over choices by D_*.
The number of choices used can be reduced to four.
Take one bit for even levels and one for odd levels,
choosing a or b by the corresponding bit. This
still realizes all prescribed markings at two
successive levels and both choices at each level.
We use these four choices, allowing repetition.

Take also the left Γ-module E with one coordinate
at every vertex with actions s^{w_{ui}}. At zero
this is the sum of all the vertex simples. Elsewhere
it is the unique simple of the full matrix algebra.
Use a further vertex w carrying k with simple S.
On Γ×k take the square-zero extension A by

    (S⊗D_*)  ⊕  (E⊗S)²  ⊕  (S⊗S)².

The last term consists of two separate loops. At
s≠0 the radical square vanishes. At s=0 each
bimodule is killed by any two old radical actions,
giving radical cube zero. Both sides of the table
are connected through w. Every left simple occurs
in the left socle by E and the loops, giving both
right dimensions zero. For s≠0 the right socle
likewise contains every right simple by D_* and
the loops, proving the vanishing assertions there.
We use the socle criterion of [the pd-two argument](2027-01-01-071811-projective-dimension-two-is-already-undecidable-on-three-simples.md)
at proved/agent status.

## 4. The upper bound

At s=0 let P be a minimal finite-length resolution
over A, allowing arbitrary multiplicities, and let C
be its reduction to Γ×k. Write W_n(i) for the vertex
multiplicity space of the term in degree n. The
simple S has infinite pd by a loop splitting off
its first syzygy. Thus by the [disk calculation](2027-01-01-071811-projective-dimension-two-is-already-undecidable-on-three-simples.md#2-low-degrees-in-a-general-square-zero-extension)
of (3) there,

    H_n(D⊗ C)=0           for all the choices and all n≥1,

where tensor is over Γ×k. The same test with the
loop forces W_n(w)=0 for n≥1. In each chosen D
the differential is a disjoint sum of the maps
along the disks of §3. For each successive pair
of levels L_{j−1},L_j and every u∈L_{j−1}, i∈L_j
choose u unmarked, i marked. This forces injectivity
of the component

    W_n(u) → W_{n−1}(i)                         for every n≥1.

And the isolated last position forces W_n(i)=0
for i∈L_N and all n≥1, by choosing i unmarked.
Consequently any positive term at degree greater
than N would propagate to a nonzero multiplicity
in L_N still in positive degree. This contradiction
proves the upper bound, with no finiteness restriction
on the terms.

## 5. Attainment by one family of modules

Take

    M = A e_Γ ⊗_Γ M_N.

At zero the resolution in §2 remains exact in positive
degrees after induction. Indeed on the extra summands
D⊗_Γ− each unmarked position maps isomorphically
to the next marked position by §2, leaving only the
unmarked position of level N in degree zero. The
induced resolution is minimal and has length N.
Moreover M is killed by the radical square. On
Γ this holds for M_N. In the ideal part, each
D J_Γ⊗_Γ M_N maps to zero in D⊗_Γ M_N, since the
surviving top position just described is unmarked
and D J_Γ consists of marked positions. Products
with two ideal factors vanish. Away from zero
induction gives a projective module and the algebra
already has radical square zero.

We check freeness in the parameter. For each D the
module D⊗_Γ M_N over ℤ[s] is generated by its
one unmarked coordinate in L_N. Write t_i for the
tensor of the two coordinate basis vectors at i.
The relation from p_{ui} reads

    s^{w_{ui}+d_u−d_i} t_i
        = s^{w_{ui}+h_u−h_i} t_u.

Let z be the unmarked vertex of L_N. Each u outside
that level has a direct step from some i in it,
so the right coefficient is 1 for this pair.
At the unmarked u in level N−1 the disk to the marked i
gives equality t_i=t_u. Hence all coordinates are
multiples of t_z. Sending t_i to s^{3−h_i+d_i}
is a well-defined map to ℤ[s] by the displayed
relations, and t_z maps to 1. This proves freeness
and gives fixed coordinates. Together with the
free Γ part of M this proves the claim on the
module family.
