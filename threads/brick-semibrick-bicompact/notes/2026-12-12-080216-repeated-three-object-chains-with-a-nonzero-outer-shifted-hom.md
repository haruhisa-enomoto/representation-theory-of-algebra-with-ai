# Repeated chains with three nonzero shifted Hom spaces are necessary in rank three

Date: 2026-12-12T08:02:16+09:00
Agent: OpenAI Codex
Status: proved/agent, pending owner check.

Work over ℂ with a basic E-finite algebra of rank three. Use the [signed bases](2026-12-12-072118-signed-brick-maps-in-generic-presentation-reductions.md) and [subdivisions by Hasse arrows](2026-12-12-074147-torsion-endpoints-and-the-hasse-diagram-of-three-signed-bricks.md) of Claim 85. Start in the mixed sign orthants. In each current chart write g_i for the projective basis, T_i for the signed bricks, and X_i=U(g_i) for the indecomposable two-term presiltings. Put

    w(i,j)=dim Hom_K(X_j,X_i[1])=hom_A(M_i,N_j),
    M_i=H⁰X_i,   N_j=H⁻¹νX_j.

Thus the arguments are reversed compared with E in Claim 6. A solid arrow i→j means a Hasse arrow of the degree zero morphisms T_i→T_j. Write i≻j if w(i,j)>0. The nonzero degree zero comparisons are the directed paths of solid arrows. In particular one must distinguish a path of length two from a Hasse arrow.

**Theorem.** There is a subdivision rule for which every infinite branch visits infinitely many charts with a solid chain a→b→c and w(a,c)>0. In particular a rank-three counterexample over ℂ requires unboundedly many such charts. For the rule below, an entire subtree without such a chart is finite. At a chain with w(a,c)>0 either comparison may be chosen. The theorem supplies no bound on the number of returns to such chains.

## The directions on a two-generator face

The following two facts will be used.

1. At most one of i≻j and j≻i holds. Every solid arrow i→j gives i≻j.
2. If i≻j then at least one of i→j, i→k and k→j is solid, with k the remaining label.

We give details of the first fact to make explicit the direction, including at the ends of the face. Every decomposition on the sector spanned by g_i,g_j stays there by (1) of the signed basis note. By rational-plane finiteness it subdivides into finitely many consecutive smooth pairs of actual rays. Indeed all rational interior weights have compatible decompositions in that sector, and one can take the finite set of summands from a finite chamber cover. Every two-dimensional face so obtained is unimodular in the plane lattice. Along the open sector the underlying brick of T_k is stable.

At any intermediate ray v, the semistable category has two simples, the underlying brick of T_k and one other simple S_v. The neighbors v₋,v₊ evaluate by zero on the first and by opposite units on S_v. This uses the unimodular pair and the basis of v^⊥ given by the two simple classes. The [approximation triangles on a brick wall](2026-12-07-055644-coherent-approximation-triangles-on-a-brick-wall.md) give

    U(v₋) → U(v)^r → U(v₊) → U(v₋)[1]

when v₋[S_v]=1, and the reverse order for v₊[S_v]=1. In brief the two neighbors become the same projective and its suspension under silting reduction at U(v). Mutation of the pair by the left approximation lifts this triangle because both complements are indecomposable and have the same image in the reduction. For this use of the argument, the wall outside our sector is irrelevant. The orientation cannot change between any two consecutive intermediate rays. A change would give either generation of each of their two modules by the other, or cogeneration of each of the two translates by the other. Neither is possible for distinct indecomposables, by the radical endomorphism argument in the same note. Both intermediate objects have nonzero module and translate. Indeed an incompatible pair cannot be two stalks in the same degree, so the interior rays have both signs in the initial orthant. This also explains why allowing a stalk at either endpoint does not affect coherence.

Suppose w(i,j)>0. Take a map M_i→N_j of minimum positive rank with image I. All nonzero maps M_i→I are epic and all nonzero maps I→N_j are monic by minimality. Since I is a quotient of M_i and a submodule of N_j, it has strictly positive g_i-weight and strictly negative g_j-weight. Every nonzero proper submodule has g_i-weight at most zero and g_j-weight strictly negative. Thus I is stable at the unique interior slope of the sector annihilating it. Its weight cannot be inside a smooth pair where every semistable class is perpendicular to both columns. Consequently I is the second simple S_v at an intermediate ray, and coherence forces g_i[S_v]>0 for every such ray. This proves the first assertion on orientations. If i→j is solid, the fibre of T_i→T_j has class d_i−d_j and is semistable at g_i+g_j. Here d_i=[T_i]. Thus the pair is incompatible. In the semistable category at the sum, the simple other than the underlying brick of T_k must have positive g_i-evaluation. This gives i≻j.

## A nonzero shifted Hom requires an incident arrow in the stated direction

We prove fact 2. Suppose i≻j, with no arrow on the proposed list. Hence Hom(T_i,T_j), Hom(T_i,T_k) and Hom(T_k,T_j) all vanish, as is seen by considering paths on three vertices. By duality we may take T_k positive. Indeed passing to the opposite algebra exchanges modules with shifted duals, g with −g, reverses both orders and interchanges the roles of i and j.

Set u=g_i+g_j. Its presilting is indecomposable, since the pair is incompatible and all summands have nonnegative chart coordinates. If T_l is positive, l=i or j, every nonzero quotient has strictly positive u-weight unless some quotient has class a[T_k], a≥1. In the latter case the quotient is u-semistable and filtered by T_k. To verify this, all further quotients have nonnegative evaluation at g_i and g_j, so each stable factor is perpendicular to both. Use stability of T_k and independence of semibrick classes. In particular there is then a nonzero map T_l→T_k. A shifted T_l always has strictly negative u-weight on all nonzero submodules of its unshifted module, since a nonzero vector with nonpositive chart coordinates supported only at the positive index k is impossible.

Thus only a positive T_j might fail the strict test. As long as T_j→T_k is nonzero, it is a Hasse arrow, and we may take the child replacing T_j by its ordinary kernel. This retains g_i,g_j, T_i and T_k. All three Hom vanishings above persist by injectivity of the kernel map. Length decreases, so we may assume both strict tests. A map T_j→T_i would now give a Hasse arrow and contradict fact 1.

Write M=H⁰U(u). Both signed objects T_i,T_j are units in the sense of the [semistable middle calculation](2026-11-28-192401-submodules-of-the-semistable-middle-and-kronecker-families-in-degree-two.md#the-bricks-of-weight-one). Indeed the strict tests put the underlying modules in Fac M or Sub τM, respectively, and (1) gives the unit multiplicity. Let Z_i,Z_j be their subobjects of the semistable middle W₀ in the category at u. They are incomparable by the two Hom vanishings. We have

    [Z_j]−[Z_i] = d_i−d_j.

Put Z=Z_i∩Z_j. The nonzero objects Z_i/Z and Z_j/Z have disjoint composition supports in the semistable category. Their direct sum is a subquotient of W₀, which has finite subobject lattice there. A common simple factor would yield a further subquotient consisting of two copies of that simple. The second simple S_u has g_i-evaluation one by fact 1 and its proof, so it occurs in Z_j/Z. Hence Z_i/Z has only the simple T_k. This embeds T_k into W₀/Z_j. The latter is a subobject of T_j in the larger completion heart at U(u), by the description of the unit attached to Z_j in the semistable middle calculation. This contradicts Hom(T_k,T_j)=0 and proves fact 2.

## The rule and its estimates

Facts 1 and 2 leave just the following possibilities.

* With a single solid arrow a→c, the only additional positive values of w are allowed at (a,b) and (b,c).
* For a solid fork the values of w in its two directions are positive, with at most one additional direction between the leaves.
* For a solid chain a→b→c the only possible additional direction is (a,c).

No arrow means a terminal chamber by Claim 85. Use the word **exceptional** below for the last case with w(a,c)>0, solely to state the subdivision rule.

In the single-arrow case use that arrow. For a fork with three positive values use the arrow from the first to the last vertex in the total order given by ≻. In either case write the pivot as a→c and the third index as b. With s=g_a+g_c the bounds are

    w(a,s),w(s,c) ≤ w(a,c)−1,    w(s,a)=w(c,s)=0,
    w(s,b) ≤ w(a,b),             w(b,s) ≤ w(b,c).

Here and below an index can be replaced by a projective weight in either slot of w. The first line is [bilateral mediant descent](2026-12-07-013612-bilateral-mediant-descent-covers-every-rational-plane-in-every-rank.md) and the second follows by separate subadditivity, since w(c,b)=w(b,a)=0. Thus the maximum does not increase.

For two solid arrows and no third positive value we prescribe a finite group of comparisons, treated as one step. The maximum strictly drops on every resulting chart. Here are the comparisons and the bounds. Write a,b,c also for the three original weights, juxtaposition in this paragraph for their sum, and t=abc. Put M₀=max w over the initial ordered pairs.

* For the fork a→b,a→c use first a→b. On m_a≥m_b the map from the new label at a to T_c is nonzero by restriction and a Hasse arrow (Hom(T_b,T_c)=0). Use it next. The region m_a≥m_b+m_c now has columns a,ab,ac. In the other child the remaining comparison is m_a versus m_c in the original coordinates, between columns ab,c. Indeed the new label at c is the cone of T_a→T_b⊕T_c by the octahedron, so it receives a nonzero map from T_b since Hom(T_b,T_a)=0. It is a cover since there is no map from T_b to the fibre of T_a→T_b. Splitting gives ab,ac,t and ac,c,t.
  On m_b≥m_a at the first split, a→c remains a cover since the cone of T_a→T_b has no map to T_c. Split there to get b,ab,t and b,c,t. In all the lists, the old leaf pair has zero values. The pairs of a or a leaf with the sum including that leaf have the mediant bounds. For the pair ab,ac use w(ab,ac)≤w(a,ac)+w(b,ac)≤M₀−1 and the symmetric bound. For ab,t use w(ab,c)≤M₀, w(c,ab)=0 and t=ab+c. Use the same argument with b and c exchanged, also for b,t and c,t. This proves the strict drop for the fork, and the other fork is dual.
* For a→b→c with w(a,c)=0, first use a→b. On m_a≥m_b the map b→c is still a cover, since T_b has no map to the fibre of T_a→T_b. Splitting gives a,ab,t and a,c,t. On m_b≥m_a use the composite a→c, now a cover since the cone of T_a→T_b has no map to T_c (the map Hom(T_b,T_c)→Hom(T_a,T_c) is injective). This gives ab,b,t and b,c,t. In the latter split once more at b→c, now the map of cones induced by the composite. It is nonzero because its precomposition from T_b is the nonzero composite T_b→T_c→cone(T_a→T_c), using Hom(T_b,T_a)=0. It is a cover since the cone of T_a→T_b has no map to T_a. This gives b,bc,t and c,bc,t. For the estimates, w(a,bc), w(ab,c) are ≤M₀ with reverse values zero. Mediant descent gives strict bounds for their pairings with t. For b,t use b+ac=t and both bounds w(b,ac),w(ac,b)≤M₀. All other listed pairs follow from ordinary mediant descent or w(a,c)=w(c,a)=0.

In these cone arguments a cone or fibre has the sign obtained from the triangle in Claim 85. The stated Hom vanishings follow from that triangle, using zero negative-degree Hom between signed labels. All uses of the maximum count both orders.

## No infinite tail avoiding the exceptional chain

Suppose such a tail exists. The integral maximum of w stabilizes at some M₀>0. The grouped steps above are therefore absent eventually. At every remaining step the pivot is a→c with the two lines of bounds above. Each ordered pair of value M₀ at the child comes from one of value M₀ at the parent, either the same pair or by replacing a by s in (a,b) or c by s in (b,c). The pair (a,c) being cut cannot supply such a child. By finite branching we can follow an infinite line of ordered pairs of value M₀. Keep the positions of the three labels fixed as in Claim 85, so the new column s occupies the position of the discarded column. The two tracked positions i,j therefore stay fixed, and write k for the remaining one.

If i→j is solid it cannot be the only arrow since then it would be cut. Hence it belongs to a fork with all three positive values of w, and is not its extreme arrow. Suppose first the fork is i→j,i→k, with j≻k. The pivot is i→k. The arrow i→j persists as a nonzero map. Indeed if its source is replaced by the fibre, restriction is injective by Hom(T_k,T_j)=0. If its source stays, both objects are unchanged. It remains a cover since a chain with all three positive values was excluded, as was any grouped step. At the next stage the only possible fork still avoiding that arrow is again i→j,i→k with j≻k. A fork i→j,k→j avoiding i→j would require k≻i, ruled out by the mediant bounds for the last pivot. Thus the same ordered positions would be cut repeatedly, impossible by strict mediant decrease. The opposite fork gives the dual contradiction.

Finally suppose i→j never occurs. By fact 2 there is an arrow i→k or k→j, and they cannot both occur by exclusion of the exceptional chain. If i→k occurs, it is the pivot, since the only possible extra arrow is j→k and i≻j. There is no map T_k→T_j. This vanishing persists through the pivot. If T_k changes it becomes the cone of T_i→T_k, so apply Hom(−,T_j) using the negative-degree vanishing. The same positions would therefore have to be cut forever, again impossible. The case k→j is dual. This proves the theorem.

At the exceptional chain the sum estimates for one of the two untouched directions can involve two positive terms. The proof uses neither a decrease there nor an assertion that every time such a chain appears the maximum must increase.
