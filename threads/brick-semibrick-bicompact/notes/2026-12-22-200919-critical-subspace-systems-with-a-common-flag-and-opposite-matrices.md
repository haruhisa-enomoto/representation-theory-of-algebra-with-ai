# Critical subspace systems with a common flag and opposite matrices

Date: 2026-12-22T20:09:19+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

We use Kleiner's theorem for finite posets. The field k is
algebraically closed, in any characteristic. All spaces are finite.
A brick has scalar endomorphisms.

## The matrix problem

Take two finite posets I,J and integers d≥1 and 0≤s≤d.
For i∈I take weakly increasing bounds l_i,r_i and for b∈J
a weakly increasing bound v_b, with

    0≤l_i≤s≤v_b≤d,     l_i<r_i≤d,      v_b>0,
    r_j>l_i whenever j≤i in I.                                  (1)

The constraints on each side apply also when the other side is
empty. A representation consists of

    0=F_0 ⊆ F_1 ⊆ ... ⊆ F_d=V,
    z_i: U_i → F_{r_i}/F_{l_i},          y_b: F_{v_b} → B_b.

Allow equality of flag steps and zero spaces. A morphism consists
of a filtered linear map a on V, matrices ρ:U→U′ and β:B→B′ on
the sums, both with a block from column i to row j allowed just
when j≤i in the respective poset. Impose

    a z_i = Σ_{j≤i} z′_j ρ_{ji}          modulo F′_{l_i},
    y′_b a = Σ_{b′≥b} β_{bb′} y_{b′}    on F_{v_b}.              (2)

The natural maps of flag sections are understood throughout.

Make a poset P with chain F_1,...,F_{d−1} and copies of I,J
with nodes Z_i,Y_b. Keep both orders, and generate the remaining
relations by

    F_{l_i} ≤ Z_i ≤ F_{r_i},     Y_b ≤ F_{v_b},

ignoring bounds at 0,V. In particular there is no order relation
from a flag node to a Y-node. These are poset relations by the
monotonicities and (1).

**Theorem.** If P has finite subspace representation type, (2)
admits only finitely many bricks. Otherwise (2) has an infinite
family of pairwise Hom-orthogonal bricks in bounded dimensions.
For this alternative zero label spaces and collapsed flag steps
must be allowed. The finite conclusion remains valid with any
further restrictions on objects. The distinguished space V of
the infinite family has dimension at most six.

## Reading the subspaces

For V≠0, on a brick the following column and row tests hold.

* For each i the map from ⊕_{j≤i} U_j given by the z_j modulo
  F_{l_i} is injective.
* For each b the map from F_{v_b} into ⊕_{b′≥b} B_{b′} given by
  the indicated y's is surjective.

For these tests omit i if U_i=0 and b if B_b=0. A failure gives
a nonzero endomorphism with a=0 by using only that column or row.
Consequently in considering an infinite set of bricks we may first
fix the set of nonzero labels and discard the others. The induced
poset with the same flag is the full subposet on the remaining
nodes by monotonicity. If V=0 there are just the elementary
one-dimensional bricks at single labels.

For these tests define

    Z_i = F_{l_i} + Σ_{j≤i} im z_j,
    Y_b = F_{v_b} ∩ ⋂_{b′≥b} ker y_{b′}.                         (3)

Use lifts for the first sum and restrictions for the second.
Then (2) identifies Hom bijectively with the linear maps on V
preserving the indicated systems. Indeed preservation of Z_i
determines a unique column by the injectivity test on the target,
and preservation of Y_b a unique row by the surjectivity test
on the source. Thus a brick gives a brick of P, proving the
finite assertion.

## The critical systems

Kleiner's theorem says that an infinite-type P has a full critical
subposet. See
[Futorny–Iusenko, arXiv:1707.00396v2](https://arxiv.org/abs/1707.00396v2),
arxiv-source.tex lines 205 and 828–844 (Kleiner and Simson).
We need the following property of the critical families, using the
matrices of
[Samoilenko–Yusenko, arXiv:1103.1085v2](https://arxiv.org/abs/1103.1085v2),
article_18_02_12.tex lines 270–323. On each critical poset C there
are mutually Hom-orthogonal brick systems (V_p) in a fixed V with
both properties below.

1. For any p the spaces V_q for q≤p split simultaneously as
   direct sums of the increments at their lower elements, using
   complements G_q in V_q to the sum of its strict predecessors.
2. The same holds in the opposite order for the annihilators,
   with complements G^*_q in V_q^∘. The star here labels these
   chosen subspaces in the dual ambient space.

For chains both properties are automatic. For the N component
of the remaining diagram, two lower spaces meet trivially
and two upper spaces sum to V. These conditions give the
assertions for arbitrary choices of the complements.

For precision we give the field check. Use the fixed part of
the cited systems, writing strings of basis indices inside a
span for coordinate spaces and e_{ijk} for sums of vectors.
In each case the missing space can vary between its stated
neighbors with quotient a plane. Different choices of a line
in this quotient give the family. A map between two members is
scalar from the fixed spaces alone.

* (1,1,1,1) uses three distinct lines in a plane.
* (2,2,2) uses opposite full flags in dimension three and the
  line through the sum of the basis vectors. Vary the plane
  containing that line.
* (1,3,3) uses 4⊂14, 3⊂23⊂123 and the plane on e_{123},e_{24}.
  Vary the three-space above 14. The fixed flags split off
  coordinates 1,4 and the plane 23 with its line 3. Projection
  from the prescribed plane to 14 and to 23 is invertible.
  The two coordinate lines and the line from 3 give three
  distinct lines there, forcing scalars.
* (1,2,5) uses 4⊂34⊂234⊂1234, 56⊂1256 and the three-space
  on u=e_{123}, v=e_{245}, w=e_{16}. Vary the five-space
  above 1234. The flags give the three blocks 12,34,56 with
  marked lines 2 and 4 in the first two. On the three-space
  the three projection kernels are k(u−v−w), kw, ku, a basis
  of lines. The preimages of 2 and 4 impose equality of their
  three scalars (in u,v,w coefficients they are x+z=0 and x=0).
  All three projections are onto.
* (N,4) uses the four-step flag as above in dimension five,
  5⊂125 and the plane L on e_{235},e_{134}. Vary a four-space
  containing both L and 5. The fixed flags split 12,34,5
  with marked lines 2 and 4. On L the corresponding preimages
  and the kernel at 5 are three distinct lines, and all block
  projections are onto. Also L meets 5 trivially and L+125=V,
  as needed for the two increment properties.

This verifies the scalar and independence checks over k in all
characteristics. The stated families over ℂ are due to the cited
authors.

## Keeping the flag

Choose a full critical subposet C of P and fix one of these
systems on C. We refer to nodes of C as selected. Assign all
selected flag steps their given spaces. Normally use the following
values on unselected steps.

* Through index s take the sum of the selected spaces below
  the step.
* From index s take the intersection of the selected spaces
  above it.

An empty sum is zero and an empty intersection is V. Each
choice respects the selected comparisons. There is a choice to
make at s only if 0<s<d and the step is unselected. If no
selected Z has lower bound s, use the intersection. If no
selected Y has cap s, use the sum. Postpone the case where
both occur.

For the moment select columns only at selected Z_i and rows
only at selected Y_b. Use the complements G_{Z_i} as columns,
modulo F_{l_i}, and G^*_{Y_b} as rows, restricted to F_{v_b}
(that is, evaluation into the dual of G^*_{Y_b}). We explain why
this works with the above choices.

For selected Z_i, every selected node below it is either a
Z_j with j≤i in I or is below or equal to F_{l_i}. This follows
by following the last passage from the flag into I. No such
Z_j with j≤i lies below F_{l_i}, by r_j>l_i. Thus the direct
increment decomposition within the principal ideal of Z_i gives
the column test and recovers the selected space exactly in (3).
It uses the sum convention for an unselected lower bound.
Dually the selected nodes above Y_b consist of Y_{b′} with b′≥b
and those at or above F_{v_b}, disjointly. Use the dual increments
and the intersection convention to get the row test and (3).
Selected flag bounds have both descriptions. Extra unselected
flag values are sums or intersections, preserved by all maps
respecting the selected nodes.

## A shared unselected bound

Suppose both a selected Y_b with cap s and a selected Z_i with
lower bound s occur. Every selected node below F_s precedes
every selected one above. Either there is a unique maximal
selected node below F_s, or a unique minimal selected node above
it. Indeed no critical poset contains two incomparable elements
below two incomparable elements. Moreover a maximal one below
can be chosen of type Y with cap s, by starting at the given b
and going up. No flag or Z can intervene on this ascent, and
all Y's reached have cap s. Dually a minimal one above can be
chosen of type Z with lower bound s.

If the maximum below is unique, say Y_b₀, put F_s=V_{Y_b₀},
the sum convention. Omit the row at b₀. That selected space
is already recovered as a flag step. The column argument is
unchanged. The only rows requiring a check have cap s and
are strictly below b₀. Each such Y_b has

    Y_b < Y_b₀ < Z_i

in the selected critical poset, so it lies in a chain component:
the N component has height two. Every selected Y above Y_b in
that component is below Z_i since no Z is below a Y. Hence it
is below F_s, by the bound of Z_i. It follows that between Y_b
and Y_b₀ there are only selected Y's. Restricting the dual
increments to F_s gives precisely the independent successive
rows of this chain up to, but excluding, b₀. Their joint kernel
is V_{Y_b}. No row with a different cap uses the omitted row,
by monotonicity and the minimum cap s.

If the maximum below is not unique, the minimum above is unique,
say Z_i₀. Use the intersection convention and omit that column.
This time the rows are unchanged. Any selected Z_i with lower
bound s strictly above Z_i₀ would give a three-element chain
with a selected Y below. This is impossible here: two incomparable
selected nodes below Z_i₀ force the N component. Thus no other
selected column at this bound needs a check. No column at a
smaller lower bound uses the omitted column.

In every case (3) and the flag recover the selected system and
the two tests hold on the occupied labels. Drop any zero labels
uniformly, passing to an infinite subfamily if necessary. By (2)
and the two tests the resulting representations are bricks with
zero Hom between distinct members. This proves the theorem.
