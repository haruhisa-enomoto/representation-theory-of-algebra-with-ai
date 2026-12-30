# Comparing pullback and composition with one extended section

Date: 2026-12-16T12:42:26+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

On the projective line consider the graphs of all powers of z. Each graph has its pullback along squaring equal to its composite with itself. The comparison with the [full commutator](2026-12-16-120651-two-bundle-operations-on-the-projective-line-give-the-full-commutator-comparison.md) suggests extending the parameters of the graph by the cotangent space. We give a variant where the two comparison equations are linear in the maps of a single extension. It has two useful features.

* With the comparison isomorphism free, distinct powers are orthogonal in **both** orders. On pinning this isomorphism to the identity, every unequal pair has just one derived map, in degree two.
* On a pair of localizations, successor and predecessor come from elementary modifications of the line at 0 and ∞. The entire inverse calculation uses values and first jets. It works on arbitrary complexes and with other coefficients acting. In particular we do not need a recognition theorem for representations of a matrix algebra.

The input can be taken to be a directed dg category with eight vertices. The extension gives the term which was missing in [the six-vertex comparison](2026-12-16-122412-a-directed-diagram-of-projective-lines-and-one-direction-of-the-weight-comparison.md). In the notation of the full commutator, we have replaced K in its feedback equation by the identity, and used the uncorrected input in the V term. We establish the results for this variant directly.

## 1. The diagram

Use the projective line over a commutative ring k, coordinates X,Y, points 0 and ∞ given by Y=0 and X=0 respectively. Write f for [X:Y]↦[X²:Y²]. Use unbounded derived categories of modules over k and quasicoherent complexes on the line. For maps out of f*P use derived pullback. Work with the enhancements, in particular a relation includes its specified nullhomotopy. Allow additional coefficient actions throughout. On the open categories below this construction makes sense for instance for diagrams of complexes of any fixed shape.

Take three projective-line objects P,R,Q and two scalar objects E,H, also denoting their constant pullbacks by E,H. Use arrows

    h:P → R,                 ι:f*P → R,
    a,b,ν:R → E,             c:R → E(1),                α=(M,N)ᵗ:P → E²(−1),
    t,g:E → H,
    q=(q₀,q₁):H² → Q,        β=(V,−Z):H² → Q(−1).

Write

    p=(p₀,p₁)ᵗ=(ah,bh)ᵗ,               (A,B)ᵗ=f*p − XY f*α.

Suppress diagonal repetitions and twists on arrows in compositions. Use seven relations

    c h = 0,                    q₀ t a + q₁ t b = V t c,
    ν h = X M,                  q t α = β t p,
    t c ι = Y g f*p₀,           t (a−ν) ι = g A,          q₀ t b ι + q₁ g B = 0.       (1)

Call this the common category. For the pinned category include one more arrow η of degree −1 with dη=g−t. No other relation uses η. This pin can be eliminated together with g−t, substituting g=t, by changing the later homotopies by the terms in η. We retain the presentation with η to identify the change in maps.

The finite description of [the first diagram, §1](2026-12-16-122412-a-directed-diagram-of-projective-lines-and-one-direction-of-the-weight-comparison.md#1-four-vertices-with-two-kinds-of-coefficients) applies without change. The two generators 𝒪(−1),𝒪 of each line give two vertices, with the two Kronecker arrows between them. In particular the block order P,R,E,H,Q gives **eight directed vertices**. The arrows and relations have finite perfect representing bimodules since they use twists, f*, the constant-complex functor and its left adjoint. Use finite projective resolutions for these bimodules and degree −1 relation generators for the seven expressions. Equivalently the objects form the successive spaces of choices of arrows and homotopies in (1), since this is the universal property of the free diagram with a disk attached to each expression. The models are smooth and proper, and can be chosen over ℤ with finite free terms. The map complex is computed by vertex maps, arrow variations, relation variations, with the differentials of the internal complexes and the Leibniz differentials of the expression paths, including the action on any nonzero homotopies.

The weight Lₙ, n≥0, has E=H=k, t=g=1,

    P=𝒪(−n),            Q=𝒪(n),              R=P⊕𝒪(1),
    p=(Xⁿ,Yⁿ)ᵗ,         q=(−Yⁿ,Xⁿ),          α=β=0.

Here h is inclusion, c second projection, a,b are p₀,p₁ after first projection, ν=0, and ι=(Xⁿ,Y X^(2n))ᵗ. All the displayed relations hold as equalities, with zero homotopies. The two scalar vertices detect the identity. All these data, including the evaluation on either scalar vertex, are defined integrally.

## 2. Solving for the extension

Require t invertible and use it to identify E and H. Require both sequences

    P ─h→ R ─c→ E(1),              P ─p→ E² ─q→ Q                           (2)

to be exact triangles with the specified composites zero. For the second sequence the path is obtained from the first two relations in (1). For any such graph and β the extension with a,b is determined by

    R = fib( E² ⊕ E(1) ─(q,−V)→ Q ),                                    (3)

with h induced by p. Indeed there is a canonical comparison to this fibre which is the identity on E(1) and the equivalence P≃fib(q) on the other end. This argument works with the paths. Giving a lift to the fibre means giving its three components with precisely the nullhomotopy from (1). The induced map from P to the fibre of c uses the path c h=0, so the path for qp is exactly the remaining datum on restriction to P. Thus (3) and the forgetful construction are inverse also on the spaces of choices.

For any M there is a unique extension ν of X M from P to R, with contractible space of choices including its restriction homotopy. Indeed RHom(E(1),E)=0 by the acyclicity of 𝒪(−1). This works for arbitrary coefficients by tensoring the formula for RΓ𝒪(−1), or by adjunction on constant complexes. It explains both the position of the twist and the absence of a new deformation parameter.

Write w=aι and u=bι. Given the value of cι in (1), specifying ι is equivalent to giving w,u and the nullhomotopy of d₀ below. We are left with the graph and square, and

    d₀ = q₀ w + q₁ u − Y V g f*p₀,
    d₁ = q₀ u + q₁ g B,
    l  = w − νι − g A,                                                    (4)

with paths to zero. In the last equation ι uses the preceding fibre lift. Thus (4) is a successive list of conditions. The ι before this reduction and the three maps w,u,cι encode the same choice.

## 3. All weights

Over any k the cohomology of RHom(Lₓ,Lᵧ) is free, with the indicated list of degrees, each of rank one.

    pair                     common                 pinned
    x=y                       0,1                     0
    x≠y                       none                    2.

At equality the class in degree one is detected by the variation of g−t. At inequality the degree-two class is supplied by inclusion of the η symbol.

We detail the change to [the calculation without the extension](2026-12-16-122412-a-directed-diagram-of-projective-lines-and-one-direction-of-the-weight-comparison.md#3-the-mapping-table). Exactness of (2) is a localization condition. The diagram alterations of §2 give the same mapping complexes at the weights. One way of computing these complexes rigorously is to make the alterations on triangular diagrams with the given two objects on the diagonal. The fibre of the space of extensions with both ends fixed is the mapping space into the shift of the other object. Shifting either diagonal gives the entire complex. On an off-diagonal entry a composition has exactly its Leibniz variation. This yields the same calculation as eliminating the extra terms of (1) by the triangles of §2. Products of two off-diagonal entries are zero.

In more detail the graph variations with the two bases of P,Q and the qp path leave Hom(Pₓ,Qᵧ) in the arrow column. This follows by taking the cones on the two exact graph sequences. The square qα=βp contributes Ext¹(Qₓ,Pᵧ(−1)), the s=x+y coefficients of the two cuts in [the cotangent calculation](2026-12-16-120651-two-bundle-operations-on-the-projective-line-give-the-full-commutator-comparison.md#4-the-four-arrays-are-the-four-sides-of-one-extension). There are no other internal degrees by cohomology of the line. In (4), ν is zero on the diagonal objects. Its variation is the extension of X M by zero on 𝒪(1) in the source splitting, by uniqueness. Thus δ(νι)=X^(x+1) M. In particular l eliminates the variable w with unit coefficient. The u term in d₀,d₁ is the inclusion by (Xʸ,−Yʸ)ᵗ with cokernel 𝒪(2y), so we can multiply by Yʸ,Xʸ respectively and add.

On X=1 write z=Y. Up to the orientation sign, the resulting variation in degree two is the polynomial of degree ≤2s

    C(z²) − (zˣ+zʸ) C(z) + z(z^(2y) M(z²)−N(z²))
               − z^(2y) M(z) − z^(y+1) V(z) + (z^(2x)−z^(2y)) δg.        (5)

Here C is the graph variation of degree ≤s, and δg is included only for the common calculation after eliminating t. Indeed varying the two occurrences of the graph in the composite gives the two terms multiplying C(z), and the new term is −z^(2y) M(z), coming from l through q₀ and Yʸ. The sole preceding differential is the root gauge giving the difference of the two graphs. To spell out the covector notation, for coefficients l₁,…,l_s one has

    M=Σ_{i≤x} lᵢ z^(x−i),      N=Σ_{i>y} lᵢ z^(s−i),
    V=Σ_{i>x} lᵢ z^(s−i),      Z=Σ_{i≤y} lᵢ z^(y−i).

These give exactly the solutions of −zʸM+N=V−zˣZ.

If both lengths are positive, the extreme rows 0,2s,1,2s−1 eliminate the extreme two coefficients of C, then l_s,l₁. The new term has exponents between 2 and 2s−2. With the four inputs zero, C=zC′ and the covectors are the inserted ones, so (5) is z² times the formula with both lengths one smaller. The root gauge respects this reduction. At x=y=0 the C term has coefficient −1. For x=0<y, V fills rows y+1 through 2y, δg fills the constant row, and C(z²)−(1+zʸ)C(z) has unit pivots in rows 1 through y on its nonconstant coefficients. For y=0<x, M=N, so the only covector part left is −M, filling rows 0 through x−1. Columns 0 through x−1 of the C map have distinct leading monomials x through 2x−1 with unit coefficients. The δg slot supplies row 2x. At either inequality the remaining kernel in the common calculation is exactly the root gauge, a primitive summand. Deleting δg in the pinned calculation removes one pivot. Equivalently add the η slot to the common cochains, which proves the detection claim too. All eliminations split over ℤ.

## 4. Two open conditions and the successor

In addition to (2) and invertibility of t, require

    at 0         p₀, q₁ invertible,
    at ∞         p₁, q₀ invertible.

Use the X-trivialization at 0 and the Y-trivialization at ∞. At ∞ normalize by p₁=1, q₀=−1 using these equivalences. Thus r=p₀=q₁ there, and (b,c) identifies R at this point with two copies of E. Since νh=XM, at ∞ we have ν=D c for a well-defined endomorphism D of E. All these identifications use the indicated paths. In this normalization write V for the normalized map as well.

Let 𝒰 in the pinned diagram impose all the conditions so far and also the first of the following tests. Let 𝒱 impose all three.

    ∞           1 + V + D,
    ∞           1 + V + D − r,
    0           f*p₀ − u.                                                 (6)

The tests say that the maps are invertible. In particular all weights belong to 𝒰. These are localizations at finitely many maps of perfect test objects. To see this without division, before normalizing at ∞ use the two rows

    t b,             q₀ t (c+ν) − V t c  [+ q₁ t c]

on R, taking the bracketed term for the second test. Up to a sign the second diagonal block is the specified endomorphism. The two triangle tests in (2) use the two generators of the line on their total cones. Tests on the fibres are representable by perfect objects using the point resolution. Such localizations are homological dg localizations, obtained by killing the test cones. The same conditions give common open categories without the pin.

Multiply the entries of the graph and its square by the coordinates,

    P′=P(−1),         Q′=Q(1),
    p′=(X p₀,Y p₁)ᵗ,       α′=(X M,Y N)ᵗ,
    q′=(Y q₀,X q₁),        β′=(Y V,−X Z).                                (7)

Apply XY to the homotopies for the graph and square. Exactness of the graph is preserved. Away from the points the sequence changes by isomorphisms, and at each point the surviving two components give split exactness. For arbitrary complexes one can test vanishing of the total cone by these restrictions. Vanishing at the derived fibres makes the defining coordinates of the points act invertibly locally by the divisor triangle, and restriction to their complement is then conservative. The same argument proves exactness after division in the reverse direction.

Build R′ by (3). There is a map j:R(−1)→R′ given by

    (a′,b′,c′) j = (X a,Y b,X c).

Indeed the defining expression of (3) is multiplied by XY. On P(−1) the induced map to P′ is the identity. The extension property has the following compatibility,

    ν′ j = X ν,                       D′ = D.                            (8)

For the first equality both maps restrict on P(−1) to X² M. Their difference, with this identification, thus comes from an endomorphism of E by the triangle for c. Such an endomorphism is determined by evaluation at ∞, also as a mapping space. There the second map is zero, and the first factors through ν′ h′=X² M because c′j is zero. In particular the difference is canonically zero there on the splitting by (b,c). This gives the homotopy relative to the prescribed restriction. To see the assertion about D, work on the double point at ∞ where x=X/Y has square zero. The splittings by (b,c) and (b′,c′) still hold since a map of complexes over the double point invertible on its reduced fibre is an equivalence by the two-step filtration. On the second summand j acts by x, and on the first by the identity. Hence on the second summand the equality in (8) gives x D′=x D, using any lifted versions of the two coefficients on the double point. Taking the coefficient of x gives D′=D. In this calculation the two summands are constant over the double point, so restriction to the linear coefficient is available for complexes too.

Leave E,H,t,g and the pin fixed and set

    ι′ = j ι(−1) X : f*P(−2) → R′.

Thus w′=X²w and u′=XYu. In (4) use respectively X²Y,XY²,X² on d₀,d₁,l, with (8) for the last equation. The prescribed c′ι′ follows with multiplier X². This defines the successor F. All the formulas are natural in complexes, preserve sums and are exact. In particular the extra homotopy in (8) is a natural linear operation on diagram objects. It can be formed in the category of functors itself, where the same triangles and acyclicity apply. By (8) and (7) the new V at ∞ is unchanged, r′=0 there, and u′=0 at 0. Hence F maps 𝒰 to 𝒱 and takes Lₙ to Lₙ₊₁. The same formulas work before pinning.

## 5. Recovering the predecessor on the pinned category

We prove that F:𝒰→𝒱 is an equivalence. Normalize t=g=1. In what follows use the unprimed names for the proposed **image** data. The underlying complexes P,Q have unique predecessors by twisting. The problem is one of division of arrows and homotopies. We explain the argument on spaces of choices, including the jets which account for all the homotopies.

At 0 normalize p₀=1 and q₁=1 on the fibre and write r=p₁, so q₀=−r by the graph. The d₁ value reads

    r (1−u) = 0.

The last test in (6) sets r to zero. Thus q₀=0, and d₀ gives u=0. This is why it is important to keep the term νι in l rather than adjust the second occurrence of u. At this end l does not require division. After these values are zero, the first jet of d₁ is −N. Indeed q₀u is divisible by Y² and f factors through the reduced point on the double point. Thus N=0, and the square gives V=0.

At ∞ normalize as in §4. The d₁,d₀,l values in sequence set

    u=r,              w=r u − V r,               w=(1+D) r.

Thus (1+V+D−r)r=0. By (6) we get r=0, hence q₁,u,w=0. The first jet of d₀ now sets the first jet of w to zero. Indeed q₁u is divisible by X² and f*p₀ has zero restriction to the double point. In the (b,c) coordinates on this double point, ν on the first summand is x M p₁⁻¹ while bι=u has zero value, and cι has zero first jet and value. Thus νι is zero there. The first jet of l therefore sets M=0. The square then sets Z=0.

Here are details of why the value and jet tests suffice on arbitrary complexes.

1. For any two complexes on the line, maps with a specified path to zero on a divisor are exactly maps with the target twisted by the negative of that divisor. This is the mapping-space fibre of the divisor triangle. A path to zero for a relation can likewise be specified by the path on the divisor followed by the path to zero of its resulting lift in the fibre. Repeat for the first jet. The argument uses no surjectivity on sections.
2. Work first over the graph with its homotopy and the unrestricted remaining parameters of §2. At 0, multiplication on the right by 1−u is an equivalence. Thus the d₁ path gives exactly a path of r to zero, even if the coefficient varies with the parameters. With this path, use the graph path to divide q₀ as well, and the d₀ path is the path of u to zero. At ∞ the d₁ path replaces u by r. The d₀ path then identifies w with (r−V)r. The l path imposes the indicated multiple of r. Over each tuple of parameters, multiplying a path by the invertible coefficient identifies the path spaces to zero. In particular there is no need to hold D constant as a function of the arrows. Using that path of r gives precisely paths of u,w to zero in place of the first two. These changes are reversible. In either case, dividing the graph path with the specified path of one component to zero is exactly the choice of divisibility of the other component and the divided graph path, since its remaining coefficient is invertible. For instance at ∞ the value q₁ is solved using p₁.
3. The same fibre argument at the next step is the calculation on the double point above. For d₀ the jet at ∞ divides w a second time. The l jet is taken using the d₀ lift, as required in (4). Its νι contribution vanishes with the specified divisibilities. Indeed in the (b,c) coordinates the two contributions are a product of two maps divisible by x, and a multiple of f*p₀ with its specified factor x². This description is independent of the presentation of R by (3), since (b,c) is an equivalence there. At both points the square has one invertible coefficient after the jet test. Its value divides the last indicated arrow. All these identifications use the given vanishing paths of the earlier terms. They are the triangular changes on the homotopy fibres of the evaluation equations, so pull back to the global spaces of choices.
4. We have now obtained exactly the multipliers (7), X² on w and XY on u. The graph and square divide by XY. The remaining d₀,d₁ paths divide by X²Y and XY². The resulting d₀ path constructs the predecessor ι by (3)–(4). The l path divides by X² using (8). To check compatibility of this last division with the specified zero jets, in the (b,c) splittings at ∞ the multiplier on b for j is 1 and on c it is x. The agreement on the first summand in (8) is the prescribed restriction to P(−1). The homotopy of agreement on the second summand was fixed to be zero at ∞, hence after the additional X in ι′ it has zero first jet as well as zero value. Thus the comparison of the l equations respects their specified paths on the double point. There is no extra choice after division. This recovers exactly the defining spaces for the old equations. The two points are disjoint and the operations can be applied in either order at the two ends.

By (8) the remaining open tests are precisely those of 𝒰. The argument proves equivalence of the spaces of diagrams, and the same proof for complexes of arrows gives equivalence on the spaces of arrows. Indeed the divisor triangles, splittings, and acyclicity apply in that coefficient category, with invertibility tested pointwise. Taking fibres over any pair of endpoints gives equivalence on mapping spaces, hence the claimed equivalence of enhanced stable categories.

## 6. What is used of the common category

We need full faithfulness of the unpinned F on objects whose underlying common diagrams admit pins. This follows without solving any unpinned deletion problem. For two pinned objects the fibre of the forgetful comparison of mapping complexes

    RHom_pinned(U,W) → RHom_common(U,W)

is RHomₖ(E_U,H_W) placed two degrees higher, by the single free η slot. This triangle is natural for F. It acts identically on this fibre. Indeed one can compute in the arrow category as in §3, keeping its diagonal endpoints fixed. Varying only the pin homotopy changes only the pin, by the identity. Equivalently, adjoining this homotopy is a pullback over the two-root diagram, fixed by F. Since §5 gives an equivalence on the pinned terms, the common terms compare by an equivalence too. The argument even applies to two independently chosen pins.

Consequently among common objects that admit pins, F identifies the full subcategories for the two opens. Any object in the second has a pinned lift to which to apply §5, and the full faithfulness just proved makes the answer independent of that lift as an object of the common category. This distinction avoids requiring an inverse on the entire unpinned chart. It will suffice on punctured products where each single coordinate occurs pinned on a face.
