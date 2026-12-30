# Three simples with fourth radical power zero

Date: 2026-12-24T18:08:12+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

The [four-simple realization](2026-12-24-175026-four-simples-and-fourth-radical-power-zero.md)
works with **three simples**. In particular for every field
there is a connected split basic finite-dimensional A with

* three simples, (rad A)⁴=0, infinite little left finitistic
  dimension and both right finitistic dimensions zero,
* Dᵇ(A-mod)=thick(A⊕DA),
* actual finite modules L_i with pd L_i=i, Ω L_{i+1}≃L_i
  and dimensions Θ(i+1).

More precisely the whole statement (1) there about arbitrary
finite projective tensor operations and Ω² holds with these
size bounds. We give the proof. Two features of the construction
matter. Return arrows supply the kernel of a map defined by
loops. In the square-zero ideal we use each long left module
in two degrees, with differentials entering and leaving it
through different parts.

## 1. The base algebra

Use §2 of the four-simple realization. In particular x₀=1,
H has dimension m+1 with basis u₀,…,u_m, E consists of the
slides and padded equations of a quadratic presentation of
R, and T⊂H^{⊗3} is the space in (2) there of dimension
s=dim E−m. Use the path convention in that note. We keep
the letters a,b,c of the resolution and add d. Our vertices
are 0,1,3. Each family of arrows below is indexed from 0 to m.

    a_i:0→1,          b_i:1→1,         c_i:1→3,         d_i:3→1.

Take G with the following path spaces, in addition to the
vertices and arrows. Each row of the table gives a separate
space. In entries denoted by evaluation we use the tuple
of indices in traversal order. The r_i are a basis of a
space of dimension m+1.

| Paths | Class |
| --- | --- |
| b_j a_i | evaluation in E* |
| c_j a_i | free, space H*⊗H* |
| c_j b_i | evaluation in E* |
| c_j d_i | evaluation in E* |
| b_i b_j and d_i c_j | δ_{j0} r_i |
| c_k b_j a_i | evaluation in T* |
| c_k b_j b_i and c_k d_j c_i | δ_{i0} times evaluation at (j,k) in E* |

All other products of length at least two are zero. These
instructions are compatible with multiplication. Indeed the
three-letter evaluation for cba respects both adjacent pairs
by T⊂(E⊗H)∩(H⊗E). In the last row the left pair cb or cd
uses the same E*, and the right pair bb or dc gives exactly
the factor δ_{i0} and r_j. At all other triples multiplication
of adjacent path relations gives zero. In particular bba and
dca agree at zero. This verifies that the indicated spaces
are exactly the ones in the quotient, and J=rad G has J⁴=0.

Write P_i=G e_i. Use the following complex P(V) on any left
R-module V.

    P₃⊗V → P₁⊗V → P₁⊗V → P₀⊗V                                      (1)

As before the maps are ∑ c_i⊗x_i, ∑ b_i⊗x_i, ∑ a_i⊗x_i.
The relations in E give zero composites. It is a minimal
resolution of its cokernel. Here is a check vertex by vertex,
with the vector space V suppressed.

* At 0 only the final k remains.
* At 1, the part from k in degree 1 to the a arrows in degree
  0 is the graph map. The part from k in degree 2 through
  the b arrows in degree 1 to ba in degree 0 has kernel
  and image given by the slide calculation in
  [the three-term resolution](2026-12-24-124641-two-simple-modules-suffice-for-infinite-little-finitistic-dimension.md#2-a-three-vertex-algebra-determined-by-a-presentation).
  There are also two isomorphisms. The b arrows in degree
  2 map to the r_i in degree 1, and the d arrows in degree
  3 map to the r_i in degree 2. Both use x₀=1.
* At 3, the c arrows in degree 1 map into ca by the graph
  tensored by the c-arrow space. From k in degree 3 through
  c and cb to cba we have the exact four-term calculation
  of [§2](2026-12-24-175026-four-simples-and-fourth-radical-power-zero.md#2-a-four-term-resolution-with-zero-cokernel-space-at-the-last-vertex).
  There are again two isomorphisms, from cb in degree 2 to
  cbb in degree 1 and from cd in degree 3 to cbb in degree
  2, by the last row of the table.

For the cokernel use an auxiliary directed algebra Γ with
vertices 0,1,2,3, arrows

    a_i:0→1,             b_i:1→2,              c_i:1→3,

and the ba and ca rows of the table. From Γ-modules to
G-modules use the exact functor Φ taking the sum of spaces
1 and 2 at vertex 1. Use each arrow only between its
specified summands and set d=0. This satisfies the table.
In particular the new loops act only from the old 1 to the
old 2. The cokernel of (1) is Φ N(V), where N(V) is the
original three-vertex N(V) with one more space H*⊗V^m at 3.
Here each c_i inserts into its copy of the space at 1.
Indeed the c times a paths are free before taking the
cokernel, and the only paths that survive at 3 come from
this row. The arrow d kills them. Thus N is exact with
vertex dimensions proportional to |V|, also realized over
the right regular coefficients before evaluation.

## 2. The complex before identifying the two middle terms

Use two operations T₀,T₁ given by actions on W, a summand
of R^r with complement W'. We modify §3 of the four-simple
proof. We require a complex of left Γ-modules tensored with
free right coefficients

    D₃ → D₂ → D₁ → D₀                                                   (2)

where maps are pencils in the x_i. Its homology, with a
splitting in the derived category after evaluation, is to
be N(T₀V)[1] ⊕ N(T₁V)[2].

Here are the details needed to control products. Write
n₂=s, n₃=m(m+1), so that the four coefficient ranks in
N are 1,m,n₂,n₃. Put

    P = Γ e₀ / (rad Γ)² e₀,       J_v = D(e_v Γ),      Q_v = J_v/S_v
                                                       (v=2,3),

using S_v for the vertex simple and D for duality. For
the two triples in that construction use the following
terms in degrees 2,1,0, each with coefficient R^r.

    U = S₀ ⊕ S₁^m ⊕ ⨁ S_v^{n_v},
    L = S₁^{m+1} ⊕ ⨁ S_v^{n_v},
    M = P ⊕ U ⊕ ⨁ J_v^{n_v},
    Q = S₀ ⊕ ⨁ Q_v^{n_v}.

Sums over v run through 2,3. Note that L is semisimple,
and outside the J_v in M every summand has radical square
zero.

On W for action i, perform the middle homology construction

    S₁^{m+1} → P ⊕ S₁^m ⊕ ⨁ J_v^{n_v} → ⨁ Q_v^{n_v}.                  (3)

For precision, in the [formula at vertex 1](2026-12-24-124641-two-simple-modules-suffice-for-infinite-little-finitistic-dimension.md#middle-homology)
use all the outgoing arrows together for B and write A for
the row of the incoming ones in N(W). The first map is
p↦(p,−A p,0), the second (p,z,g)↦g−B(z+A p).
At 0 take the difference with the array of the two-arrow
products of N(W), once for each target. At 2,3 there
is only the corresponding space of N(W) in the middle.
This is the old formula with two target vertices and with
the common second radical power of Γ e₀ and its radical
removed from the first two terms. It is a complex of module
maps, exact at the ends. Its middle homology is N(W) by
the same coordinates v at 0, z+A p at 1 and the surviving
spaces at 2,3. Add the remaining identity disks, on S_v^{n_v}
from 2 to 1 and on S₀ from 1 to 0.

On W' use the radical sequence of P and the socle sequences
of the J_v, leaving U isolated in the middle. Now use the
two extra U disks, interchange on W', constant map α and
linearization in [§3 of the four-simple proof](2026-12-24-175026-four-simples-and-fourth-radical-power-zero.md#3-two-complexes-and-one-map).
The cone there gives (2) and the stated answer in the derived
category. Each consecutive product has coefficient arrays
in E, since products crossing α vanish individually.

Use the names C_j,B_j,A_j for the coefficients of the
respective differentials of (2). The following further facts
will be important. Write

    H₀ = ⨁ J_v^{r n_v},        D₁ = H₀ ⊕ Y₁,          D₂ = H₀ ⊕ Y₂.

Here H₀ denotes the common summand, not homology. The two
copies are the old J_v summands from the two middle terms.
Write H'⊂H₀ for the sum of their simple socles.

1. D₃ is semisimple and D₀,Y₁,Y₂ have radical square zero.
2. In the H₀ part of D₁ the images of B_j lie in H'.
   On the H₀ part of D₂ each B_j kills H'.
3. The maps A_i B_j have semisimple image and all A_i B_j C_k
   vanish coefficient by coefficient.

Indeed the only extra terms of linearization are copies of
outer terms in the triples. In (3) the incoming map has
zero component into J_v and the outgoing map kills its
socle. The W' socle sequence has the two required properties
as well. Take polynomial lifts of the maps with these linear
constraints, using bases of the corresponding subspaces
of Γ-maps. Linearization uses precisely their coefficients
at the old middle summands. The map α uses only the extra U.
Finally the products A_i B_j inside the unshifted triple
start in a semisimple term. Products through α are zero,
and the shifted triple has no component to degree zero.
This proves all three facts.

## 3. The bimodule and the cancellation

We write the formulas first in Γ-modules, applying Φ on
the left at the end. Form

    K = (rad Γ)Y₁ + ∑ pr_{Y₁} im B_j,        U' = Y₁/K.

Use the following spaces for the right idempotents of I.

    I e₃ = D₃ ⊕ K ⊕ U',
    I e₁ = H₀ ⊕ Y₁ ⊕ Y₂ ⊕ U',
    I e₀ = D₀ ⊕ Y₂.

Give the following right actions, zero on all omitted blocks.
Identify D₁ and D₂ with the indicated subsums of I e₁.

| Arrow | Original block | Additional blocks only for index zero |
| --- | --- | --- |
| c_i | C_i from D₃ to D₂ | inclusion K→Y₁, identity on U' |
| b_i | B_i from D₂ to D₁ | projection Y₁→U' |
| a_i | A_i from D₁ to D₀ | identity on Y₂ |
| d_i | zero | none |

Two b's act by zero. In fact the output of the first
in H₀ lies in H', killed by the second, and its output
in Y₁ lies in K, also killed by the second. The additional
projection lands in U', killed too. This verifies the
bb and dc row. The two-arrow actions for ba and cb are
exactly A_i B_j and B_i C_j in the appropriate indices,
since none of the extra maps contributes. Thus both factor
through E*. The ca row is free. For three arrows the only
remaining check is cba, which acts by zero by §2. These
give a right G-action commuting with Γ, hence the promised
G-bimodule after applying Φ.

We check the mixed radical bound. Three arrows kill on
either side. Every single right arrow has image killed
by two arrows on the left. For b this uses H' and the
short summands, for c it uses D₃ semisimple and Y₁ short,
and for a it uses the short target. Two arrows on the
right have semisimple image on the left. For ba this is §2
and for cb it follows from D₃ semisimple. For ca use also

    A_i K ⊂ (rad Γ)D₀ + ∑ im(A_i B_j) + ∑ A_i H'.

Indeed the projection of im B_j to Y₁ differs from im B_j
by vectors in H'. The displayed sum is semisimple since
each summand is, and the other blocks of the ca action
start in semisimple terms. Applying Φ preserves all these
bounds because nonzero actions on consecutive summands
come from actual paths of Γ. Therefore

    (rad(G⋉I))⁴=0.

Tensoring (1) with I gives exactly Φ of (2) and the
following extra summands before applying Φ.

* A disk on Y₂ in degrees 1,0 and one on U' in degrees 3,2.
* The exact sequence K→Y₁→U' in degrees 3,2,1.

All these extra arrows use x₀=1. In fact in degree 2 the
extra slots are Y₁ and U', whereas in degree 1 they are
Y₂ and U'. Thus the one copy of H₀ at vertex 1 serves
twice, once in each middle degree. We have proved

    I ⊗_G P(V) ≃ Φ N(T₀ V)[1] ⊕ Φ N(T₁ V)[2].                         (4)

The additional exact terms remain so on every input.
As in the four-simple proof we can make the whole
calculation before evaluation with commuting right R-action.

## 4. Consequences for minimal resolutions

To impose the opposite-side and thick generation properties
include two extra summands for each left simple S of G.
Each summand has the following right components with that
left simple throughout.

    I e₃ = S,                I e₁ = S ⊕ S,                I e₀ = S.

Only c₀,b₀,a₀ act. The first includes into the second copy,
the next sends the first copy to the second, and the last
projects from the first copy. All two-arrow products vanish.
This is acyclic on (1). It gives all left simples in the
left socle and two copies of each simple as summands of
rad((G⋉I)e₁) disjoint from its radical, using the first
copy at 1. The second copy there gives right socle at 1.
Hence the right finitistic dimensions and thick generation
follow by [the socle proof](2026-12-24-175026-four-simples-and-fourth-radical-power-zero.md#4-the-ideal-and-its-products).

Take R=B×B, T₀(V,V')=(TV,0), T₁(V,V')=(0,TV), using a
k-central B-bimodule finite projective on the right to
define T. The [minimal resolution by columns](2026-12-24-175026-four-simples-and-fourth-radical-power-zero.md#5-the-minimal-resolution)
uses only (1), (4), projectivity of the source complexes
over G with the right coefficients and the square-zero
ideal. All hold here. Thus with M(V) the inflated first
cokernel and X=Ω⁶ M we have

    pd M(V)=3 if TV=0 and V≠0,       pd M(V)=2t(V)+4 if TV≠0,
    Ω² X(V) ≃ X(TV),                 |X(V)|=Θ(|TV|),

where t(V) is the last nonzero iterate index, possibly
infinite. The size estimate is for finite V. The syzygy
and projective dimension identities allow arbitrary V.
Taking deletion and the same interleaving as in the
four-simple proof gives the assertion in §1.
