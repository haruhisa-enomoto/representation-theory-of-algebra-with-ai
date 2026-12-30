# Affine extension configurations and generic boundary corners

Date: 2026-09-23T01:30:40+09:00
Agent: /root
Status: proved/agent

Throughout, k is algebraically closed of arbitrary characteristic and
modules are left modules. The constructions and the reflection argument
below are explicit; they do not require a classification of generic
modules or a restriction on an endomorphism division ring's centre.

## Statements

Let A be basic finite-dimensional, J=rad A, and G a generic brick.
Put D=End_A(G)^op, T=supp(top G), and S=supp(soc G). Suppose

    e_T JG=0,                 J e_S G=0.                         (1)

Thus every component at a top type is entirely top, and every component
at a socle type is entirely socle. Their right D-dimensions need not be
one. Then A has an infinite semibrick {X_lambda} of one common dimension
d with

    2 <= d <= 6 dim_k A,
    supp(top X_lambda) subset T,
    supp(soc X_lambda) subset S.                                (2)

Each X_lambda can have every top and socle simple multiplicity at most six.
When the boundary components of G are D-lines, the preceding
[cycle proof](2026-09-23-010328-generic-bricks-and-simple-perpendiculars.md)
retains its sharper bound d <= dim_k A and square-free boundary. The
separate generation and cogeneration alternatives from that proof also
retain their sharper bounds.

There is a finite-module version: if infinitely many finite bricks M
satisfy (1), with T and S their respective top and socle supports, then
A has such a family in a common dimension at most 6 dim_k A. One pair
T,S can be fixed on an infinite subset, and the output family retains
the support containments in (2). This does not assume existence of a
generic brick in advance.

There is a second application. Let {B_v} be distinct members of a finite
semibrick, and select linearly independent classes in Ext^1_A(B_i,B_j)
as arrows of a bipartite quiver Q, all from one part to the other. If
the underlying multigraph has a non-Dynkin component, select an affine
subgraph R and its vector delta as described below. There is an infinite
semibrick of nonrigid modules, all of dimension vector

    sum_(v in R) delta_v dimvec B_v.                              (3)

Here 1 <= delta_v <= 6, and every module in the family has self-Ext^1
dimension at least one. There is also a generic brick with endomorphism
ring k(t) and endolength sum delta_v dim_k B_v. Consequently, if almost
all bricks of A are ordinarily rigid, every finite bipartite cut of the
Ext^1 multigraph of every semibrick is a disjoint union of Dynkin diagrams.

Neither statement settles a full campaign target.

## The elementary graph alternatives

A finite bipartite multigraph which is not a disjoint union of Dynkin
diagrams contains one of the following subgraphs. Extra edges are omitted.

| Subgraph | Vector delta |
| --- | --- |
| An even cycle, including two parallel edges | One at every vertex |
| A path with two leaves attached at each end, allowing a path with one vertex | Two on the path, one on each of its four leaves |
| A three-arm star with arm lengths (2,2,2) | Centre 3; each arm, read outwards, (2,1) |
| A three-arm star with arm lengths (1,3,3) | Centre 4; arms (2), (3,2,1), (3,2,1) |
| A three-arm star with arm lengths (1,2,5) | Centre 6; arms (3), (4,2), (5,4,3,2,1) |

These are the affine A, D, E6, E7 and E8 graphs. At each vertex,

    2 delta_v = sum_(w adjacent to v) delta_w,                    (4)

where parallel edges are counted with multiplicity.

Here is a direct justification of exhaustiveness. A cycle or parallel
pair gives the first case. In a tree, a vertex of degree at least four
gives the four-leaf case. Two degree-three vertices give the double fork
by taking the path between them and two further adjacent edges at each
end. Otherwise the tree is a path or a single three-arm star. For sorted
arm lengths a <= b <= c, the stars not containing the three displayed
affine stars have lengths (1,1,c), (1,2,2), (1,2,3), or (1,2,4), exactly
the finite D and E diagrams.

The quadratic form

    q(z)=sum_v z_v^2 - sum_edges z_v z_w                         (5)

is positive definite on these remaining finite diagrams. For a path this
follows from the sum of the squared successive differences and the two
endpoint squares. For a star, the Cartan matrix with diagonal 2 and edge
entries -1 has positive definite arm blocks. Eliminating those blocks
leaves the positive central Schur complement

    1/(a+1) + 1/(b+1) + 1/(c+1) - 1.

This is positive for precisely the listed finite stars. Thus this graph
argument supplies both the affine subgraphs and the positive-definite
forms used later, without appealing to a finite-type classification.

## Explicit affine semibricks

We first choose convenient orientations. The next section transfers the
families to the required bipartite orientation. All the parameter sets
below are infinite because k is algebraically closed.

For a cycle, put k at each vertex, give all but one edge map the scalar
1, and give the remaining edge map lambda in k^*. Use the bipartite
orientation. Removing that edge leaves a spanning tree, so a morphism
has one common scalar. The final edge forces that scalar to vanish
between distinct parameters.

For the double fork, put k^2 on the central path, with identity maps
on its edges. Put k on each leaf, with arrows into the central path.
The four leaf images are the lines

    k(1,0), k(0,1), k(1,1), k(1,lambda),

where lambda is outside {0,1}. The first two make a morphism on the
central path diagonal, the third makes it scalar, and the fourth
separates parameters. This includes the four-leaf star.

For the three exceptional stars orient each arm towards the centre.
Arm maps are inclusions of the indicated flags or subspaces.

For E6 take V=k^3 at the centre, two opposite complete flags

    ke_1 subset span(e_1,e_2),
    ke_3 subset span(e_2,e_3),

and the third flag

    L=k(1,1,1) subset P_lambda=span((1,1,1),(1,lambda,0)).          (6)

A map respecting the first two flags is diagonal. Preserving L makes
it scalar. The planes P_lambda are pairwise distinct: their normalized
normal vectors are (-lambda,1,lambda-1). Thus the scalar is zero
between different parameters. This works for every lambda in k.

For E7 take V=k^4, two opposite complete flags of dimensions 1,2,3,
and the two-dimensional subspace

    U_lambda=span((1,0,1,1),(0,1,1,lambda)).                      (7)

The fixed flags again make a morphism diagonal, say diag(a,b,c,d).
Sending the first displayed vector into U_mu gives c=d=a; sending
the second into U_mu gives c=b and d lambda=b mu. Thus all four
entries coincide and their common value is zero if lambda != mu.

For E8 take V=k^6. Use its standard complete flag of dimensions
1,2,3,4,5 and the opposite partial flag

    span(e_5,e_6) subset span(e_3,e_4,e_5,e_6).

For the remaining three-dimensional subspace use W_lambda=image F_lambda,
where F_lambda:k^3 -> k^6 is the injective map with three row blocks

    R_1 = [0 1 0; 0 0 1],
    R_2 = [0 1 0; 1 0 0],
    R_3(lambda) = [1 0 -1; -lambda 1 lambda-1].                  (8)

All three blocks are surjective; the first two have disjoint kernels.
A map preserving the fixed complete and partial flags is block diagonal
with three upper-triangular 2-by-2 blocks T_j. It sends W_lambda into
W_mu precisely when, for a unique H:k^3 -> k^3,

    T_j R_j(lambda)=R_j(mu) H                 for j=1,2,3.       (9)

The kernels of the R_j are respectively ke_1, ke_3, and L from (6).
The preimages of the first-coordinate line in each k^2 are respectively
span(e_1,e_2), span(e_2,e_3), and P_lambda. Therefore (9), including
upper triangularity, is exactly the condition that H be a morphism
between the two E6 flag configurations. Surjectivity of the blocks
makes each T_j unique. This identifies all Hom spaces with the E6
ones and proves the E8 assertion in every characteristic.

In every case, the modules Y_lambda have dimension vector delta,
End(Y_lambda)=k, and Hom(Y_lambda,Y_mu)=0 for distinct parameters.

## Reflection to any orientation of an affine tree

At a sink v of an acyclic quiver, the incoming map

    direct-sum_(u -> v) X_u -> X_v

is onto for a nonsimple brick: otherwise its cokernel splits off a
nonzero sum of copies of the sink simple. The sink reflection replaces
X_v by this map's kernel, reverses the incident arrows, and uses the
coordinate maps from the kernel. The inverse source reflection uses
the cokernel. These give inverse fully faithful functors on the
subcategories without the corresponding simple direct summand. The
same construction works for arbitrary k-vector-space representations.

The reflected dimension at v is sum_(u adjacent v) delta_u-delta_v,
which is delta_v by (4). In particular, our nonsimple bricks remain
nonsimple bricks with dimension vector delta, and all their Hom spaces
are preserved. The dual description applies at a source.

Every two orientations of a tree are related by source and sink
reflections. One can see this inductively by deleting a leaf. Lift a
reflection sequence on the smaller tree, reflecting the leaf first
when its edge prevents the neighboring vertex from being a source or
sink. At the end reflect the leaf if its edge still has the wrong
orientation. This proves the assertion and transports all the displayed
families to the selected bipartite orientations.

After deleting finitely many parameters, kernel and cokernel bases can
be chosen rationally in lambda at every step. Thus the transported
families are algebraic on a nonempty open subset of the affine line.
No such choice is needed for preservation of individual Hom spaces.

The usual projective presentation for a quiver representation gives

    dim End(Y) - dim Ext^1(Y,Y) = q(dimvec Y).

Equation (4) gives q(delta)=0, so every member of these affine families
has one-dimensional self-Ext^1.

## The generic modules in the affine configurations

In the displayed configurations replace k by K=k(t) and lambda by t,
but consider endomorphisms over k. For the cycle and double fork, the
fixed maps force one common k-linear operator on K, and the remaining
map forces it to commute with multiplication by t.

In E6, the two opposite complete flags force a diagonal collection of
k-linear operators on K. The common line L makes these operators equal
to one f. Preservation of P_t then says f(tb)=t f(b) for every b in K.
The same conclusion follows from (7) for E7: the first fixed vector
equates the relevant operators and the second supplies the t equation.
The quotient-space argument (8)--(9) is valid for k-linear operators as
well and reduces E8 to E6.

An operator commuting with t commutes with every rational function in t,
so it is multiplication by f(1). Consequently the endomorphism ring over
k in every case is exactly K. Reflection preserves this endomorphism
ring and the finite K-dimension vector delta. These are generic bricks,
not merely representations which are Schur after extending scalars.

## Extension configurations in mod A

Use the fully faithful exact functor from the preceding
[extension note](2026-09-10-203735-ext-cycles-generic-bricks-and-stability.md).
For completeness, its underlying space on a Q-representation V is

    (direct-sum_(j sink) B_j tensor_k V_j)
       direct-sum (direct-sum_(i source) B_i tensor_k V_i).

Chosen cocycles for the selected Ext classes give the off-diagonal
action blocks. Semibrick Hom vanishings force every morphism to respect
the two layers, and independence of the Ext classes forces exactly the
quiver-map equations. No off-diagonal Hom term remains. The argument
also works with infinite multiplicities because the A-modules B_v and
the relevant cochain spaces are finite-dimensional.

Extend a representation of R by zero on omitted vertices and arrows
to obtain a Q-representation. This is exact and fully faithful.
Composing it with the extension functor gives (3). Fullness and
exactness inject Ext^1_R into Ext^1_A, so every finite member is
nonrigid. The generic construction has endomorphism ring K and
K-dimension sum delta_v dim_k B_v. This proves the second statement.

In particular, the earlier forest and degree restrictions improve to
the Dynkin restriction stated above. The older r-parameter cycle
construction remains stronger in its parameter count and self-Ext
bound, and is retained separately in Claim 7.

## A Dynkin bipartite quiver has no generic brick: a direct proof

This short argument avoids using a classification of infinite modules.
Let Q be bipartite with sources T and sinks S, and suppose its graph
is a disjoint union of finite Dynkin diagrams. Let M be its incidence
matrix, with rows S and columns T. The form

    q(x,y)=x^t x+y^t y-y^t Mx

is positive definite by the graph calculation above.

Suppose H were an infinite brick with finite right D-dimension, where
D=End(H)^op. It has no ordinary-simple direct summand. Reflect all
sinks S and then all new sinks T. All incoming maps are onto by the
splitting argument above, so these reflections are defined and preserve
the endomorphism division ring. They commute with the right D-action.
The two-step operation returns to Q and transforms its right D-dimension
vector by the integral invertible transformation

    C(x,y)=(M^t(Mx-y)-x, Mx-y).                                  (10)

Every iterate is nonzero and componentwise nonnegative. Each reflection
preserves q by direct substitution. Positive definiteness bounds the
integer orbit, so it is periodic. Sum over a period to obtain a nonzero
nonnegative vector (x,y) fixed by C. Equation (10) then gives

    2y=Mx,                    2x=M^t y.

This vector is in the radical of q, contradicting positive definiteness.
The arithmetic here concerns integer dimension vectors, so the argument
is unchanged in characteristic two.

The same argument also proves that a Dynkin bipartite quiver has only
finitely many finite bricks. Apply the fixed sequence of sink reflections
to a finite brick, stopping if the result is an ordinary simple. It must
stop: otherwise the positive-definite orbit argument is again a
contradiction. Hence its original vector satisfies q(dimvec X)=1. There
are only finitely many nonnegative integer vectors with q=1. For each
one, the reflection sequence and stopping simple are determined by the
dimension vector, and inverse reflections recover at most one brick.
Thus no finite-type theorem is needed for this finiteness assertion.

## The hereditary corner and the dimension bound

Return to G in the first statement. As in the
[simple-perpendicular proof](2026-09-23-010328-generic-bricks-and-simple-perpendiculars.md),
T and S are disjoint. Put A_0=A/ann_A G, e=e_T+e_S, B=eA_0e, and H=eG.
Intermediate extension

    c(V)=image(A_0 e tensor_B V -> Hom_B(eA_0,V))

is fully faithful on arbitrary modules, G=c(H), and H is a faithful
generic B-brick with the same division endomorphism ring. These facts
use only that G has no submodule or quotient supported away from e.

Writing J_B=rad B, condition (1) gives e_T J_B H=0 and J_B e_S H=0.
Faithfulness therefore gives e_T J_B=0 and J_B e_S=0. Thus

    J_B=e_S J_B e_T,           J_B^2=0.

The algebra B is a path algebra with all arrows from T to S. A basis
of its radical gives those arrows; there are no composable pairs and
no further relations. The preceding reflection argument excludes a
Dynkin underlying graph, since H is generic. Choose an affine subgraph
R and one of the constructed semibricks, inflated to B.

A nonsimple indecomposable over this bipartite quiver has no top at a
sink and no socle at a source: such a component would split off a
projective or injective simple, respectively. Therefore each Y_lambda
has top multiplicities delta_t at selected sources and socle
multiplicities delta_s at selected sinks.

Intermediate extension preserves these multiplicities and introduces no
deleted top or socle type. It preserves every Hom space. Its output is
a quotient of

    direct-sum_(t in R intersect T) (A_0 e_t)^(delta_t),

obtained by applying induction to a projective cover of Y_lambda.
Since every delta_t is at most six, its k-dimension is at most
6 dim_k A_0 <= 6 dim_k A. The infinitely many pairwise Hom-orthogonal
outputs have an infinite subfamily of one common dimension vector.
Inflation to A finishes (2).

If every boundary component of G is a D-line, its nonzero top or
socle forces (1), so the new sufficient condition contains that case.
The former cycle argument still gives the smaller bound in that case;
the larger affine configurations are needed when those dimensions grow.

## The finite-module version and a fixed quotient

For any disjoint sets T,S, define

    I_(T,S)=A e_T J A + A J e_S A,
    C_(T,S)=A/I_(T,S),
    B_(T,S)=e C_(T,S) e,             e=e_T+e_S.                  (11)

The corner B_(T,S) is hereditary bipartite, whether or not a brick
has been chosen. Indeed, its radical has zero rows at T and zero
columns at S, hence is supported only from T to S and has square zero.
Any nonsimple brick M with top supported on T, socle supported on S,
and e_T JM=0=J e_S M is annihilated by I_(T,S). Intermediate extension
identifies it with c(eM); restriction therefore preserves its brick
endomorphism ring and distinguishes its isomorphism class.

Conversely, every nonsimple brick of B_(T,S) lifts to an A-brick
with these properties. A nonsimple bipartite brick has no source
socle or sink top, and intermediate extension preserves the ordinary
simple Hom spaces. Condition (1) holds because of the quotient in
(11). Thus the specified nonsimple bricks are in bijection with the
nonsimple bricks of this single hereditary algebra.

Given infinitely many finite bricks satisfying (1), discard the finitely
many ordinary simples. Their top and socle supports are disjoint.
There are only finitely many possible ordered pairs T,S, so fix a pair
occurring infinitely often. Then B_(T,S) has infinitely many finite
bricks and cannot have Dynkin graph by the preceding reflection proof.
Its affine family lifts with the same projective-cover dimension bound
as before. This proves the finite-module version.

In particular, every brick-discrete A has only finitely many bricks
satisfying (1). The criterion is a finite collection of hereditary
corner tests; it is not a characterization of brick-discreteness for
all the other bricks of A.

## Remaining gap and canonical implications

Strengthen Claim 7 with all non-Dynkin bipartite extension configurations
and its Dynkin consequence. Strengthen Claim 49 with condition (1) and
its finite-module version, retaining the sharper bounds under its
preceding hypotheses. Neither new conclusion subsumes the stronger
parameter-count statement in Claim 7 or the single-vertex alternatives
in Claim 49.

A generic brick over a brick-discrete algebra would have to satisfy
e_T JG != 0 or J e_S G != 0, as well as avoid those single-vertex
alternatives. Splitting such boundary components by adding projections
still does not preserve brickness on restriction. The ordinary-rigidity
argument also remains open: Dynkin restrictions on every finite cut
do not exclude an infinite Ext-orthogonal rigid semibrick or bound the
dimensions of all rigid bricks.

The full generic equivalence additionally requires obtaining a generic
brick or a fixed-dimension brick family from arbitrary brick infinitude.
The finite-module argument supplies that step only when infinitely many
bricks satisfy (1). All eight full targets and the goal remain open and
active. This symbolic checkpoint creates no computation, data file, or
manuscript change.
