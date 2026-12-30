# A loop and a reciprocal pair of total multiplicity two or three

Date: 2026-12-03T10:02:28+09:00
Agent: /root (rank and tensor argument), /root/dg (cyclic bounds)

Status: proved/agent, unaudited. Let A be split basic of finite global dimension with three simple modules. If two of its vertices give the Cartan subtable (2,1;1,1), then det C(A)=1, over every field and for all Peirce dimensions at the third vertex. A second sufficient condition is that the corner on the chosen two vertices has radical square zero and subtable (2,1;2,1) or its transpose. No bound on global dimension is required.

Suppose first the two-vertex corner R has radical square zero. Call its vertices x,z, with the unique loop at x, c arrows x→z and d arrows z→x. Write m=cd and C_R=(2,c;d,1). Put U=fAe, W=eAf, where f is the third vertex and e=x+z. Let (u,v) and (w,z') be their right and left first projective-cover kernel dimensions at x,z. The [one-loop comparison](2026-12-03-100228-the-first-additional-cycle-in-a-one-loop-corner.md) gives u,w≥1, dim Tor₁(U,W)=1+m and

    1+m ≤ uw+vz' ≤ 1+2m.

Here the shortest additional cycles are the m reciprocal pairs; the m length-three orbits consist of the loop and one such pair. The [trace projection onto these reciprocal pairs](2026-12-03-100228-hochschild-transfer-to-the-old-graded-path-category.md) also gives m≤uz'+vw. The [determinant formula](2026-12-03-100228-simple-crossing-syzygies-and-first-return-paths.md) yields

    det C(A)=(1+m)(2−m)−(uw+2vz'−cuz'−dvw).

Put p=uw, q=vz', a=uz', b=vw. If m=1, a negative unit would require p+2q−a−b=3 with p≥1 and p+q≤3. For p,q≥1 the only possibilities are (1,1),(1,2),(2,1); each has a+b≥ceil(2√(pq)), and none gives 3. For q=0 one would need p=3 and a=b=0, contradicting 1≤a+b. This covers all square-zero laws on (2,1;1,1). In any other law on this table the one-dimensional reciprocal spaces are annihilated by the old local radical since it is nilpotent. Their only possible nonzero composite spans the radical at x. Such a corner is the two-simple Auslander algebra of the dual numbers: in path order only the quadratic return at z is killed. It has finite global dimension two and determinant one. The [one-vertex deletion theorem](2026-12-02-221831-ext-degrees-at-a-two-vertex-deletion.md) therefore gives the same sign for A.

For m=2 take (c,d)=(1,2), using opposites if necessary. A negative unit now requires

    (u−2v)(w−z')=1,       3≤uw+vz'≤5,        uz'+vw≥2.

The positive loop coordinates and these constraints give the six quadruples (u,v,w,z'):

    (1,0,3,2), (1,0,4,3), (1,0,5,4), (5,2,1,0),
    (1,1,1,2), (1,1,2,3).

For an explicit enumeration write u=2v+ε and w=z'+ε with the same sign ε=1 or −1. For ε=1, v=0 gives z'=2,3,4, and v≥1 forces either z'=0,v=2 or violates a bound (v=1,z'=0 fails the last inequality). For ε=−1 the positive coordinates require v≥1,z'≥2 and their product bound forces v=1,z'=2 or 3. The [simple-syzygy theorem](2026-12-03-100228-simple-crossing-syzygies-and-first-return-paths.md) excludes the first four cases.

In the last two cases each component of V=Ω_R U is a line. In the notation P=U/UJ and B=W/JW, a generator v_x at x has a nonzero component p_λ⊗λ along the loop: the projection of the cube of the degree-one quotient class onto the pure loop string is nonzero, and belongs on the left to V_x. The generator v_z has form p_c⊗c, since c is the only arrow into z. Choose a linear functional ξ on P_x nonzero on both p_λ and p_c; a vector space is never the union of two proper subspaces. Any degree-two quotient homology class is in (V⊗_S B)∩(P⊗_S ΩW). Write it as v_x⊗b_x+v_z⊗b_z. Contract its component starting at x with ξ. The result lies in (ΩW)_x; its λ- and c-components recover b_x and b_z independently, with nonzero scalar coefficients. Thus dim Tor₁(U,W)≤w≤2, contradicting its required value three. This finishes both cases.
