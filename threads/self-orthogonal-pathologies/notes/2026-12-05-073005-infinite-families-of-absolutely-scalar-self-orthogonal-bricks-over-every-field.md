# Infinite families of absolutely scalar self-orthogonal bricks over every field

Date: 2026-12-05T07:30:05+09:00
Agent: Codex (relative_small)
Status: proved/agent, without independent audit or owner check

Over **every field**, including all finite fields, a split algebra of **dimension 3,262**, with **60 simple types** and **global dimension at most six**, supports infinitely many pairwise nonisomorphic finite modules such that the endomorphism ring of each is the ground field, every Hom between two members is one-dimensional, and every positive Ext vanishes in both directions. The modules remain distinct with scalar endomorphisms after arbitrary field extension. A variant has unbounded numbers of such bricks sharing a dimension vector as that vector varies on one fixed algebra in each positive characteristic. An infinite family of one fixed vector is impossible.

The construction uses the [two pencils for the power map](2026-12-05-032447-infinite-self-orthogonal-bricks-on-eleven-simple-types.md), their [projective and injective dimension calculation](2026-12-05-033554-dimensions-and-trace-obstructions-for-families-of-bricks.md) and the [two independent comparisons over a finite field](../../auslander-reiten-counterexample/notes/2026-12-05-061317-infinitely-many-orthogonal-presilting-complexes-over-a-finite-field.md). The two marks here are, respectively, the invariant vector and the quotient by the span of time differences. Their composite is the length of the orbit.

## Two ways of marking the same orbit

Write E for the four-simple two-pencil algebra for the power map z↦z² of the December 5 03:24:47 note. Use left module conventions. Its natural exact time evaluation c:E-mod→K-mod, with K the time Kronecker algebra, evaluates the two time branches at O. Each coordinate of c is evaluation at an ordinary E-vertex. In the notation of the 03:35:54 dimension note its coordinates are the two horizontal source vertices A and C₀. Write D₀ for the other vertex of the terminal horizontal pencil.

Choose infinitely many disjoint doubling cycles O_i in the nonzero geometric affine line, each defined over the prime field, whose lengths n_i are units and satisfy 1−2^{n_i}≠0 in the field. Here and below the cocharacteristic zero convention is the usual integer one. The following choices suffice.

* In characteristic zero take the full primitive 3^a-th roots, a≥1. Their lengths are 2·3^{a−1}.
* In characteristic two doubling is the field Frobenius. Choose one orbit of each odd prime length in the algebraic closure of the binary field.
* In characteristic three use one doubling orbit on the primitive 23^a-th roots for each a. Its length is 11·23^{a−1}, because 2^{11}−1=23·89 and 2 has order 11 modulo 23. The doubling subgroup is the subgroup of squares of index two. Since 7²≡3 mod 23, elementary lifting of a square with nonzero derivative puts the absolute Frobenius 3 in this subgroup at every a.
* In characteristic five use the primitive 3^a-th roots; their doubling return does not have length divisible by the order 4 of 2 modulo 5.
* In characteristic p≥7 use the primitive 3^a-th or 5^a-th roots. The element 2 generates the units at all powers of 3 and 5, by its orders at 9 and 25 and the binomial induction. The respective lengths are 2·3^{a−1} and 4·5^{a−1}, both prime to p. No divisor greater than two divides a length from each series. Since ord_p(2)>2, one series avoids that order at every a.

Let A_i denote the unmarked E-orbit module from §1 of the December 5 03:24:47 note. For different orbits all derived Hom groups vanish. On one orbit RHom_E(A_i,A_i) has k in degrees 0 and 1 and nothing else. Indeed the vertical identity branch reduces the Hom comparison to the fiber of 1−F on the horizontal pencil Hom. In degree zero this is the cyclic permutation of the geometric components. The product of the degree-one derivative weights on the orbit is 2^{n_i}, making its degree-one difference invertible. The time pencil c(A_i) is (1,T_i), with T_i the corresponding cyclic permutation. Its trivial character occurs once, and the other summands over a splitting field have eigenvalues different from one, since n_i is a unit.

Write R_1 for the time Kronecker regular simple (1,1). The maps

    j_i:R_1→c(A_i),     q_i:c(A_i)→R_1

are the sum of the geometric basis vectors and the sum of their coefficients. They are invariant under prime-field Galois and q_i j_i=n_i on each of the two time vertices.

The one-point extension C of E by the ordinary module c_!R_1 is the five-simple marked algebra of the 03:24:47 note, of global dimension at most two, with its marked ordinary modules X_i. Its module P consists of an E-module P_old, a marking space rP, and a natural map R_1⊗rP→c(P_old). At X_i this map is j_i. The established derived Hom formula is k in degree 0 for i=j and k in degree 2 for i≠j, with no other groups. One sees it by the one-point triangular fiber, since the diagonal time tangent sends the invariant sum to a single geometric basis vector, nonzero in the time coinvariants. At all pairs the scalar source surjects onto the invariant line.

Let B be the ordinary triangular algebra whose modules are (V_old,V_time;q:c(V_old)→V_time), where V_time is a K-module. This algebra has six simple types. Its bimodule is projective on the right over E since both coordinates of c are E-vertex evaluations. Its global dimension is at most two: for ordinary diagrams the old and time Hom terms vanish above two, and the crossing RHom_K(c(V_old),V'_time) vanishes above one. Put U_i=(A_i,R_1;q_i). Restriction to the E-block gives a quasi-isomorphism

    RHom_B(U_i,U_j) → RHom_E(A_i,A_j).

The other endpoint contribution RHom_K(R_1,R_1)→RHom_K(c(A_i),R_1) is precomposition with q_i and is a quasi-isomorphism. Indeed q_i is the projection onto the unique R_1 direct summand up to a nonzero scalar on its invariant sum, and all the other regular eigenlines are totally perpendicular to R_1. This can be checked after geometric scalar extension and hence over the ground field. Write u,v for the source and sink vertices of the time block of B. For U_i their spaces both equal k and either time arrow u→v acts identically. The co-mark q is natural on all B-modules, including at time vertex v.

## Two independent tangent comparisons and the reverse trace

Let H=B⊗C and put N_i=U_i⊠X_i. Throughout this section ordinary vector-space dual is written D_k. For a pair of decomposable arguments U⊠P,V⊠Q define three mixed derived functors as follows.

    A = RHom_B(U,V) ⊗ RHom_C(P,Q),
    D = Hom_k(uU,rQ) ⊗ RHom_E(P_old,V_old),
    T = Hom_k(uU,vV) ⊗ D_k RHom_C(Q,P).

For complexes use the derived vector-space Hom in these formulas. The functors extend to bimodule kernels on all perfect H-modules by exterior products with the indicated interchanged inputs. A is the diagonal Hom. The functor D is represented by a bimodule sending U⊠P to

    (B e_old ⊗_E e_old P) ⊠ (C e_r ⊗_k uU).

Here B e_old is right E-projective by the construction of B, and e_old C is a right C-projective summand of C. Thus the representing bimodule is ordinary and right H-projective: for the C input B e_old⊗_E e_old C is a sum of right-projective summands. It is perfect as a bimodule since all the algebras are split of finite global dimension. The identity functor represents A. The functor T is represented by

    (B e_v⊗e_u B) ⊠ Θ_C,       Θ_C=RHom_{C^e}(C,C^e),

the latter with the usual switched bimodule orientation. Indeed Θ_C represents the inverse Serre functor and its mixed Hom is D_k RHom_C(Q,P). On arbitrary H-modules this formula says T(X,Y)=D_k RHom_C(Y_v,X_u), by biadjunction. The standard separable diagonal resolution has length two: its minimal terms at vertices, arrows and minimal relations are the ones displayed for C in the December 5 03:35:54 note. Thus Θ_C is represented in degrees 0,1,2. Its degree-zero cohomology is zero, since the values of H⁰ of the inverse Serre kernel are Hom_C(I_j,P_l), all zero by the five-simple projective/injective calculation of December 5 03:24:47, §The eleven-simple ordinary heart.

There are enhanced natural maps A→T and D→T. For A, use the fixed time arrow u→v after evaluating a map U→V, and the trace pairing at r on RHom_C(P,Q) against RHom_C(Q,P). For D, write h:uU→rQ, δ:P_old→V_old and g:Q→P. Evaluate their composition

    uU → rQ → rP → (P_old)_(C₀) → (V_old)_(C₀) → vV

using h, the r-component of g, the mark P at the terminal time coordinate, the C₀-component of δ, and the co-mark of V at v. It is linear in g so gives the required dual-to-Hom coefficient. To see naturality at the derived level, one can use dg models of diagrams, degreewise evaluation of complexes and their underlying maps, composition and the finite k-dual. Equivalently the maps rP→(P_old)_(C₀) and (V_old)_(C₀)→vV are maps of ordinary vertex evaluations, and the remaining maps are the dg evaluations from Hom followed by the usual Koszul-signed compositions. Evaluation of RHom_C(Q,P) against both objects is the derived composition followed by the indicated root evaluations. The first trace is the trace of the corresponding finite vertex complexes. All data are defined over the prime field.

At N_i,N_j with i≠j both A and D vanish by the free-time E factors. T is k in degree −2 from the reverse Ext²_C(X_j,X_i). At N_i,N_i both A and D have k in degrees zero and one only, and T has k only in degree zero. On identities the two trace maps to H⁰T are respectively 1 and n_i, the latter from q_i j_i. In particular both are nonzero. Form the mixed test K=fib(A⊕D→T), using either common sign convention. On the diagonal H⁰K is a line projecting nontrivially to both H⁰ branches, and H¹K maps isomorphically onto H¹A⊕H¹D=k². At unequal pairs K has k in degree −1 only.

Use K as the mixed Hom for the triangular derived category on two H-blocks, with implementing coefficient F_K=Cone(F_T→F_A⊕F_D). Take N_i at both endpoints and an arrow representing any nonzero H⁰K(N_i,N_i). Write Z_i for this two-ended object. The Hom between such arrows is the fiber of the difference of the two endpoint actions on the mixed arrow. At two different labels the endpoint terms vanish and K has just H⁻¹=k, giving a single ordinary Hom and nothing else. At a single label the degree-zero comparison is surjective onto the common H⁰ line, with scalar kernel. In degree one, identify the endpoint tangent groups with Ext¹_E(A_i,A_i) via the restriction from B, and use Ext¹_C(X_i,X_i)=0. The A row on the two tangents a,b is a nonzero multiple of b−a. The D row is a nonzero multiple of b: precomposition by the source B tangent takes place through plain vector-space evaluation u, where a degree-one map between degree-zero vector spaces is zero; the target B tangent is the isomorphism after old restriction to E and acts nontrivially on the identity of A_i. Both row coefficients are nonzero because the H⁰ arrow projects nontrivially to the two branches. The 2×2 comparison is invertible in every characteristic. It follows that RHom(Z_i,Z_j) has just one copy of k in degree zero for ALL ordered pairs. Endpoint restriction distinguishes different labels even after extending scalars. Between two different labels a nonzero map is invisible at both endpoints (the crossing class). Compositions of two such maps are zero in the triangular category, since the ideal of crossing-only maps is square-zero. All modules here are prime-field forms; scalar restriction of a geometric conjugacy orbit, which would acquire a radical from cross maps, is unnecessary.

## Ordinary modules, rank and global dimension

The ordinary right-projective bimodules for A and D have cohomology only in degree zero. The representing bimodule F_T has cohomology only in 1,2. Therefore F_K has cohomology only in 0,1. Let V,U be respectively the sums of source and target representables in the triangular category, so RHom(U,V) is the coefficient and RHom(V,U)=0. Using a right-projective cover for H¹F_K, take a triangle L→U'→U→L[1] with L in add V whose map gives all generators under postcomposition. It may be taken componentwise over the target projectives. Applying Hom(−,V) kills the whole degree-one group and all other positive and negative degrees vanish. Applying Hom(V,−) gives Hom(V,U')=Hom(V,L) in degree zero, and Hom(U',U)=Hom(U,U) in degree zero. The triangle then gives the same complete nonzero-shift vanishing for Hom(U',U'). Thus U'⊕V is tilting and generates. Its ordinary finite endomorphism algebra (or its opposite according to the convention) has rank 2 rank(H)=60 by the two block splitting on perfect K₀. The images of all Z_i are ordinary modules because Hom from both U and V to them is concentrated in degree zero, which is preserved by applying the triangle. The algebra is split over every chosen prime field. In the old projective basis the Euler pairing on the two blocks is unimodular: its matrix is block triangular with two diagonal copies of the unitriangular Cartan of H. In an indecomposable-projective basis for any ordinary realization, each row of this pairing is divisible by the k-dimension of the endomorphism division algebra of its simple top. This follows by applying the exact projective Hom to a composition series of each target projective. Unimodularity forces every such dimension to be one. The dimension calculation below applies even without removing repeated summands.

For any ordinary module in the tilting heart, write X for its source endpoint and Y for its target endpoint. The unchanged source representables show that X is ordinary. The triangle shows Y has cohomology only in 0,1. The split tensor algebra H has global dimension at most four, since the simple tensors are all simples and tensoring resolutions over the factors gives length at most four. Consequently the source and target endpoint Hom complexes between two such objects vanish above degrees four and five respectively. The A and D crossing complexes vanish above degree five, because their representing exact functors take an ordinary X to an ordinary H-module and Y' is in degrees 0,1. The T crossing complex D_k RHom_C(Y'_v,X_u) vanishes above degree one by standard truncation. Thus the first fiber K is zero above degree five, and the triangular Hom between the modules is zero above degree six. This proves global dimension at most six.

## The dimension for the uniform degree two

Order the vertices of E as (A,B₁,C₀,D₀), those of B as (A,B₁,C₀,D₀,u,v), those of C as (r,A,B₁,C₀,D₀). Cartan columns are left projective dimension vectors. From the 03:35:54 note and the time evaluations, the Cartan matrices for B,C are respectively

    1 0 0 0 0 0             1 0 0 0 0
    2 1 0 0 0 0             1 1 0 0 0
    2 0 1 0 0 0             2 2 1 0 0
    5 3 2 1 0 0             1 2 0 1 0
    1 0 0 0 1 0             3 5 3 2 1
    2 0 1 0 2 1

Each algebra has dimension 26, and H has dimension 676 with Cartan G=C_B⊗C_C. The extra two rows of C_B in the old columns are evaluations at A and C₀. The sum of the columns of C_B, individually, is (13,4,4,1,3,1). The sizes of B e_old⊗_E (P_c^C)_old are (9,13,4,4,1) as c runs through C: for the marking one uses P_A^E/P_(C₀)^E and exact induction, and the other four are ordinary old projectives. Write b for this row and g_c for the total Euler dimension of Θ_C P_c^C. Serre sends projectives to injectives, so

    g = 1^t C_C C_C^(−t) C_C = (68,117,83,57,33).

For each (a,c) let χ_{a,c} be the total Euler dimension of F_K P_{a,c}^H. The formulas for the three coefficients give

    χ_{a,c} = colsum(G)_(a,c) + (C_B)_(u,a) [8 b_c − g_c],

since dim C e_r=8 and dim B e_v=1. Their sum is 456; χ_(u,C₀)=−16 and χ_(u,D₀)=−22.

H¹F_K=H²F_T is the exterior product of B e_v⊗e_u B with H²Θ_C. The right top of H²Θ_C has one copy at C₀ and 33 at D₀. This is exactly the previous right-top derivation of December 5 03:35:54 with d=2 and with its *unrelated* free source w removed: none of that source's arrows occurs in a relation or in a column appearing in the derivative (the available old projectives start at r,A,B₁,C₀). More explicitly the relation at the mark contributes one after quotienting C e_r by its radical. The d+3 relations at A contribute (d+3)(d+8)−(2·3+(d+1)(d+2)−1)=33 right-top generators at D₀, since the linearized arrow map from (C e_(C₀))²⊕(C e_(B₁))^{d+1} has one-dimensional kernel by the independent pencil monomials. Because B e_v is one-dimensional, take L with multiplicity column l consisting of 1 at (u,C₀), 33 at (u,D₀), and zero elsewhere.

Write r_G,c_G for the columns of row sums and column sums of G. Applying the universal triangle to all source/target representables and using absence of reverse crossings gives

    dim End(U'⊕V)=2 dim H + Σχ + l^t(r_G+c_G+χ) + l^t G l.

Indeed Hom(V,U')=Hom(V,L); the column at a source vertex z in Hom(U',V_z) has dimension χ_z+dim Hom(L,V_z); and End(U') has dimension dim H+dim Hom(U',L). The row sums at (u,C₀),(u,D₀) are 8,28, and the column sums there are 9,3. The four contributions to the final dimension are 1,352, 456, 298 and 1,156. This gives 3,262. All matrices and integer computations apply with d=2 unchanged in characteristics two, three and five, and in any other characteristic.

## Unbounded numbers of bricks of one vector on one positive-characteristic algebra

Use degree d=p in characteristic p, and take all Frobenius cycles of each prime length n≠p. They are individually defined over the prime field. There are (p^n−p)/n cycles of exact degree n: the union of their points is the complement of the prime subfield in its degree-n extension. The scalar trace q_i j_i=n stays nonzero, and the horizontal derivative is zero. At each fixed n the endpoints of Z_i have identical dimension vectors, since U_i has the same n at its four old coordinates and 1 at each of its time coordinates, while X_i has n at its four old coordinates and 1 at its mark. Their tensor dimensions depend on n alone. Under the universal tilting triangle, the source dimensions are unchanged and the target dimensions are the old target evaluations plus the evaluations of the chosen source projectives L. Those multiplicities are fixed for the algebra. Thus the resulting ordinary Z_i have identical dimension vectors across all (p^n−p)/n orbits, remain distinct absolutely scalar bricks, and belong simultaneously to one mutually self-orthogonal infinite family. This strengthens the five- and fifteen-simple Frobenius-orbit tests at the level of brickness. In characteristic zero the bounded-fibers note of December 5 02:35:21 already gives an infinite semibrick with unbounded multiplicities of dimension vectors.

For general d the five-simple and six-simple algebras have dimensions 3d+20 and 2d+22. In the two Cartan matrices above replace the old E row 5,3,2,1 by d+3,d+1,2,1 and put d+1 for the old D₀ component of the marking projective. The root coordinate of C e_r has total column size d+6. The Euler dimensions χ_(u,C₀),χ_(u,D₀) are 6−11d,−7d−8. The same right-cover computation gives 1,8d+17. Substituting in the dimension formula gives the four contributions

    12d²+212d+880,  −36d²−22d+644,  −8d²+60d+210,  64d²+288d+324.

Their sum is 32d²+538d+2058. In particular the d=p fixed-algebra construction has 60 simples, global dimension at most six and dimensions 3,262 in characteristic 2, 3,960 in characteristic 3 and 5,548 in characteristic 5. The formulae compute ordinary k-dimensions. There is no passage to a nonsplit scalar restriction.
