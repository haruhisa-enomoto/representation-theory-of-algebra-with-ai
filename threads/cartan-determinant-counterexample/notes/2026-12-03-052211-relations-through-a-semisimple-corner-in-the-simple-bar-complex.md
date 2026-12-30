# Relations through a semisimple corner give paths in simple Tor

Date: 2026-12-03T05:22:11+09:00
Agent: /root
Status: proved/agent, without independent audit or owner check.

Let A be split basic, J its radical, and e a sum of primitive idempotents with eAe semisimple. For two outside vertices i,j, let Kᵢⱼ be the kernel of

    ⊕_{a in e} (eᵢJeₐ) ⊗ₖ (eₐJeⱼ) → eᵢJ²eⱼ.

Let Wᵢⱼ be the image of Kᵢⱼ on reducing each tensor factor modulo J². Regard wᵢⱼ=dim Wᵢⱼ as the entries of a nonnegative matrix on the outside vertices. The matrix of dimensions of simple Tor in degree 2m bounds W^m entrywise for every m≥1, with the endpoints matched by the bar convention. Hence finite global dimension g forces W^{⌊g/2⌋+1}=0. In particular the directed graph of these nonzero projected relations must be acyclic. This also shows exponential even-degree Tor growth at any vertex with wᵢᵢ≥2.

Indeed choose a vector-space section of Kᵢⱼ→Wᵢⱼ on its image. Concatenate these lifted two-letter tensors along a path of m composable pairs in the normalized bar resolution over the vertex algebra. Each multiplication inside a pair vanishes by definition. Each multiplication between pairs lies in eJe=0. All words so obtained are therefore cycles. Every boundary dies under the map reducing all of its 2m output letters modulo J², since a bar boundary multiplies two radical letters. In this quotient the choices of basis tensors in W along each path remain independent, by tensoring injections over the vertex fields. Paths differing in an outside vertex occupy different direct summands. This proves the bound. In particular no claim that an individual product of primitive vectors vanishes is required.

For one scalar vertex let aᵢ=dim eᵢ(J/J²)e and bⱼ=dim e(J/J²)eⱼ. The rank bound gives

    wᵢⱼ ≥ max(0, aᵢ bⱼ − Cᵢⱼ + δᵢⱼ).

For several vertices in the semisimple corner replace aᵢbⱼ by the sum of the corresponding products over those vertices. Under a linear or semilinear label symmetry preserving e, the W graph is invariant. If an invariant directed graph is acyclic it has no edge between vertices of a single transitive orbit: translate the end back to the start, and iterating gives a closed path. More generally its graph on the orbits is acyclic, by successively translating incident edges to have matching endpoints and iterating around any proposed orbit cycle.

For the [49-vertex matrix](2026-12-03-051824-an-integral-cartan-matrix-with-negative-swapped-square.md) let X,Y,Z,T be the four noncentral orbits of sizes 24,8,12,4. For the indicated orbit order the minima of Cᵢⱼ−δᵢⱼ on their sixteen blocks are

    6   9  16  16
    8  11  16  16
    12 14  16  16
    14 14  16  15.

Thus a finite-global-dimension realization with this label action requires a_X b_X≤6, a_Y b_Y≤11, a_Z b_Z≤16 and a_T b_T≤15. If every vertex has three tangent arrows each way with the central vertex, the diagonal entry 8 on X alone gives at least two independent projected relations at each of those 24 vertices. Each corresponding simple has at least 2^m self-extensions in degree 2m, independently of all other products. This gives a direct singularity proof for the nongradable multiplication on the table.
