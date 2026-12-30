# A universal source test for the two-site elliptic intervals

Date: 2026-11-19T19:44:45+09:00
Agent: OpenAI Codex
Status: proved/agent. Independent and owner checks are pending.

On the rational elliptic graph algebra a single incoming module of dimensions **(1,44,14)** excludes all the unbalanced two-X-site intervals, at every positive source size and arbitrary amplification of the old interval. It passes the matched residue bricks at every sufficiently good prime, for all source gluings. It can be added to the pair with the [quadratic outgoing module and the last-cut (56,15) summand](2026-11-19-192552-a-quadratic-outgoing-test-detects-every-balanced-interval-and-passes-the-residues.md#removing-all-witnesses-with-zero-source). The enlarged pair still has a rational witness of dimensions (3,10,3).

### The fixed six-plane

Write V=U⊗A for the four last arrows in Y coordinates, where U and A are the two-dimensional spaces of sections of the Y input and target pencils. Put L=V*. Identify a sink-cogenerated last cut with its middle subspace of L⊗T, where T is its sink. Use the fixed old module K with sink A and middle

    K₁ = U*⊗sl(A) ⊂ L⊗A.

For any line ku⊂U the hyperplane H(u) with sink A and middle the kernel of contraction with the functional t↦u⊗t on L⊗A contains K. A copy of the old unbalanced interval with two X sites and three Y sites is precisely such a hyperplane up to sink basis. Its single middle constraint compares the two evaluations at the shared Y site. In the [interval notation](2026-11-19-191447-an-exterior-square-detects-the-end-of-a-balanced-elliptic-interval.md#cutting-the-translating-high-block), the normals c_i and a_(i+1) annihilate respectively the planes through the X line and the Y target line at p_i and at αp_(i+1). Thus they are the fibre planes v_(αp_i) and v_(p_(i+1)), up to nonzero scalars. The points αp_i and p_(i+1)=ρp_i have the same Y input value. Their planes span u⊗A for its vanishing section u, since they contain distinct X lines of one ruling. This gives the required sink basis. All assertions about intervals use general sites as in the linked construction.

There is no nonzero last-cut map K→H into any of the matched residue line blocks, nor into the characteristic-zero short block. Let f:A→T_H be its sink map and write F(x)∈A* for its value at a point of the X target line, in local frames. The formula for the [evaluation of a middle vector at a fibre plane](2026-11-19-183915-three-last-arrows-and-coinduced-quotients-of-the-elliptic-bricks.md#the-pullback-controlling-a-tensor-of-rank-one) applies to all vectors of K₁ with the same nonzero scalar factor. Write αp=−p for the X involution and βp=−P−p for the Y input involution. The two factors of v_p are the vanishing section of U at the Y input value and the vanishing section d_p of A at αp. At p and βp the binary quotient on the Y line has the same value. After contracting by an element of U* nonzero on the common U factor, this gives

    d_p⊗F(x(p)) − c d_(βp)⊗F(x(βp)) ∈ k·id_A

at general points, with nonzero scalar c depending on the frames. Indeed these two sides agree on trace-zero tensors. The two d's are independent generically: the two vanishing points αp and αβp have sum P, distinct from the class 3P of the A ruling. Applying the identity to d_(βp) shows F(x(p)) kills that vector. Repeating at αp forces the same functional to kill d_(βαp). Their vanishing points αβp and αβαp have sum 2P, again distinct from 3P, so they span A generically. This proves F=0 and then f=0. The middle of the target embeds in L⊗T_H. The argument holds on every good fibre with the indicated divisor classes distinct, including the required unbounded orders.

### Adding a source that works for every attachment

Let X be the two-dimensional X corner space, and set

    B = Hom(X,A) ⊕ sl(A),       P₀=B*.

At a native source vector w of any module with old part H(u), its four corners give a pair of maps X→A and A→A. The second map has trace zero: its first tuple in the Y direction h∈U* pairs with the hyperplane normal as h(u) times that trace. Thus the pair lies in B. There may be additional X conditions, which can be left to the target.

Use one source basis vector, sink A⊗P₀, and take its corner values ω_i to be the universal pair, dual to the inclusion of B in the space of all corner maps. For a first direction h of colour i let m_i(h) be the tuple v↦ω_i(C_i(v)h), where C_i(v) is multiplication on that colour. Take as middle the span of K₁⊗P₀ and all m_i(h) in L⊗A⊗P₀. The four first arrows are these tuples and last arrows are evaluations. The prescribed corner factorizations give the native relations. All Y tuples already lie in K₁⊗P₀ by trace zero. The two X tuples are independent modulo it: for any nonzero X first direction h choose u and a basis vector a of A with C_X(u⊗a) invertible, then a linear map X→A supported in the corresponding output coordinate detects the trace of that tuple in the u direction. Such a rank-one Y tensor exists off the other quadric. This gives middle dimension 6·7+2.

For a target with old part H(u) and source vector w, evaluate P₀ on its pair of corner maps. The resulting sink map sends K₁⊗P₀ into the target middle. The universal first tuples go to its first values on w, since equality of last evaluations identifies middle vectors. Sending the source basis to w now defines a morphism. This works coordinatewise for arbitrary sums of H(u), even for different u and mixed source attachments. For w≠0 the morphism is nonzero. Conversely any map of our incoming module to a residue brick kills its sink by the copies of K, which together span the sink. Sink cogeneration of the brick then kills the whole map.

### Compatibility

Retain the two simples, the trace-zero incoming module D and the outgoing pair of the quadratic construction. To check the new incoming summand against the coinduced quadratic test it suffices to kill all maps K→J on the last cut, since the copies of K span its sink and J has zero middle socle. In the graded presentation C(K) with variables x_(ij) for the two rows and columns, take sink generators e₁,e₂. The trace-zero relations in each input direction j kill x_(1j)e₂ and x_(2j)e₁ and identify x_(1j)e₁=x_(2j)e₂. Every product of this remaining degree-one class by any variable vanishes, by using one of its two expressions. Hence C(K)₂=0.

For the old outgoing summand D′, use its description as the kernel of D⁴→I. Its sink is the trace-zero hyperplane in V⊗L. Its middle in L⊗V⊗L is killed by both adjacent contractions (the one defining D in each copy and the one defining the kernel). Consequently any map from K with sink component g:A→V⊗L has the form

    g(t) = Σ_i (u_i⊗t)⊗ℓ_i

for a fixed basis u₁,u₂ of U and some ℓ_i∈L. Indeed on every scalar component in the last factor its sink map must belong to the annihilator of K₁ in V⊗A*, which is U⊗k·id_A. For our full incoming module this gives ℓ_i(e) linear in e∈P₀. Since D′ has zero native source, its sink map kills all the universal corners. Looking in the u_i coordinate shows ℓ_i kills every A-coordinate of those corners. Together these span P₀ by the defining inclusion of B. Thus the sink map vanishes and so does the morphism. This proves compatibility on the original rational algebra.

### The next surviving interval

On the unbalanced interval with both exterior Y sites and at least three X sites, K has zero Hom into the old part. Write F_i∈A* for its sink components. At edge i the same annihilator of K₁ gives

    d⊗F_i − d′⊗F_(i+1) ∈ k·id_A,

in suitable nonzero frames, where d,d′ are independent sections of A vanishing at p_i and αp_(i+1). Thus F_(i+1) kills d and F_i kills d′. At an interior site j the two sections it must kill vanish at p_(j−1) and αp_(j+1), whose sum is 2P since ρ translates by −P. For general sites these are independent by the ruling class 3P. Hence F_j=0, and the displayed relation propagates zero in both directions since a rank-one matrix cannot be a nonzero scalar identity. The new incoming module therefore passes every such interval that is sink-cogenerated.

Take three general rational X sites with the four adjacent Y sites, source mapped isomorphically to the X coefficients and onto a general three-plane B′ in the four Y coefficients. The two Y first arrows give B′+zB′ modulo the X slots, which is the entire four-space for distinct ruling values and general B′. This proves source generation and zero source socle, and joint last evaluation is injective as in the interval construction. The quadratic test has zero outgoing Hom since both exterior Y sites are present. The (56,15) outgoing summand is killed by generation. For D the adjacent constraints on its trace-zero middle give differences of two rank-one tensors which must be scalar four-by-four identities, so every sink component is zero as in the two-site proof. Thus (3,10,3) is a common finite witness of the enlarged pair. Source-generated short examples with injective source attachment also survive.
