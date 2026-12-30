# Seven further products force all geometric nonnegative gradings to be trivial

Date: 2026-11-20T06:28:05+09:00
Agent: /root/dg
Status: proved/agent, unaudited.

There is an eight-parameter smooth family on the same four vertices and 2,503-dimensional underlying algebra space as the [twelve-rule deformation](2026-11-20-061017-two-isomorphic-leaf-corners-on-a-smooth-deformation.md). It contains the preceding [single-product socle deformation](2026-11-20-062805-one-socle-product-excluding-positive-gradings-on-four-vertices.md). Every fiber has global dimension at most nine, the original radical layers, and the same two leaf-corner multiplication tables. If every parameter is nonzero, the only nonnegative grading after extension to an algebraic closure is the trivial grading. The full ordinary Cartan determinant is +1 and the numerical orbit determinant for the two leaves is −1. The second radical layers continue to distinguish the leaves.

## The eight products

Let A be the parameter-one twelve-rule algebra, E its four vertex idempotent algebra, and J its radical. For a primitive label a use c_a for its coefficient in the old normal basis. Denote by d the original positive grading of A, with weights two on 25,26,27,28, three on 9,10,22,23, and one on the other labels. The [certificate](../../../experiments/cartan-determinant-counterexample/ordered_socle_grading_rigidity.py) specifies a nonempty set Z_ab of normal basis paths for each of eight zero products of primitive labels. On J put

    u * v = uv + Σ_(a,b) s_ab c_a(u)c_b(v) Σ_(z in Z_ab) z.

Keep E and its actions. Here are the output counts and common degrees.

| (a,b) | Number of target paths | Old degree of each target |
|---|---:|---:|
| (19,17) | 1 | 6 |
| (14,13) | 7 | 8 |
| (32,27) | 3 | 6 |
| (19,18) | 1 | 6 |
| (19,11) | 2 | 8 |
| (20,6) | 3 | 7 |
| (20,17) | 1 | 8 |
| (21,11) | 2 | 9 |

At (19,17) the sole target is (2,38,1,17,19,37), exactly as in the single-product example. All targets are two-sided socle paths of physical length at least three. Since c_a vanishes on J², all products of three or more elements of J coincide with their old values. This proves associativity and shows that every target is still in J³. The squares and all higher powers agree as subspaces under the old and new laws. The new terms vanish on pairs of elements in either leaf corner. Flatness follows from the fixed basis. Each target has old degree strictly greater than its source pair's total degree. The associated graded algebra for the descending old-degree filtration is A. The filtration on the normalized relative bar complex of the vertex simples is finite in every homological degree, giving the same upper bound nine for global dimension in every fiber.

## The separating integer grading

The integer function h listed in the certificate grades every old rule and all twenty added coordinates. It therefore defines a one-dimensional diagonal torus H over an algebraic closure. In the full normal basis it has two separation properties.

1. For each primitive a (29 labels), any other normal path of the same endpoints and h-weight is decomposable and of old degree strictly greater than d(a).
2. For each of the eight pairs (a,b), let X_a be the normal paths parallel to a of weight h(a), and define X_b similarly. For every x in X_a and y in X_b, the old normal product xy has zero coefficient at every z in Z_ab.

The [standalone verification](../../../experiments/cartan-determinant-counterexample/ordered_socle_grading_rigidity.py) checks the first condition on the whole basis. For the second, it checks 254 old normal products. The eight ordered pairs of input-space dimensions in table order are (2,7), (4,6), (15,11), (2,3), (2,2), (3,4), (3,7), (4,2).

We now identify the maximal torus of the group of vertex-fixing automorphisms. Let T be any torus containing H and take a cocharacter of T. It commutes with H and preserves the Peirce blocks. By the first separation property it acts on each primitive a by a scalar character of weight w_a modulo terms of strictly higher old degree. The six nonprimitive labels have the following exact expansions in primitive elements:

    25=(21,17), 26=(21,18), 22=(21,17,19), 23=(21,18,19),
    9=(27,2), 10=(27,3).

Each expansion is homogeneous for the old degree, so the action has the same leading-character property on these labels, using the sum of the corresponding primitive weights for w. Every normal path is its unchanged product of generator labels. Thus the action preserves the descending filtration, and on its associated graded A it acts diagonally on every normal path. In particular the weights w on the 35 labels satisfy the twelve old weight equalities.

For an active source (a,b) with parameter s_ab nonzero, evaluate the automorphism on the relation a*b=s_ab Σ z. In the old product of the two transformed factors, every selected coefficient vanishes by separation property 2. In the new correction only the primitive coefficients at a,b contribute, by property 1. On the right, all the listed z have the same old degree, so comparison in that degree reads every coefficient individually. It follows that

    w_a + w_b = Σ_(c in z) w_c   for every z in Z_ab.

These are equalities in the ordinary integer character lattice in every characteristic.

## The weight cone

On the 35 weights the twelve old equations and twenty new ones have rational rank 31, by exact Gaussian elimination in the verifier. Three independent solutions are vertex potentials, acting on each label i→j by v_j−v_i. The fourth is h, independent because the sums of h around the two-arrow cycles (0,17) and (1,18) are −9 and +15. These four solutions therefore span the rational kernel.

If the cocharacter gives a nonnegative grading, all its primitive weights are nonnegative. The sums on these two cycles must each be nonnegative, while the vertex-potential contributions vanish on both. The opposite signs −9 and +15 force the coefficient of h to be zero. The remaining potential has only nonnegative differences along the primitive quiver. The directed vertex cycle 3→0→2→1→3 then forces the potential to be constant. All primitive weights are zero. The action is consequently trivial on the associated graded algebra, hence unipotent on the filtered algebra. Since it is a torus action it is trivial on the algebra itself.

For any geometric nonnegative grading, J is invariant under the grading torus, and the induced action on A/J is trivial. Hence the degree-zero algebra surjects onto A/J, with nilpotent kernel J intersected with degree zero. Lift the four idempotents inside the degree-zero algebra and conjugate them to the displayed ones. The grading torus is now in the group of vertex-fixing automorphisms. By conjugacy of maximal tori in its reduced identity component, it can be moved inside a maximal torus containing H. Conjugation preserves nonnegativity, so the preceding proof applies. More generally the cocharacter lattice of this maximal torus maps injectively into the rational solution space: zero weights give a trivial action by the same filtration argument. The rank is therefore four, attained by the three vertex potentials and H.

The [computation record](../../../results/cartan-determinant-counterexample/2026-11-20-ordered-socle-grading-rigidity.md) gives the integral inputs, the reproduction command and the scope of the path and rank checks. The rational rank is taken on integer character relations in every characteristic.
