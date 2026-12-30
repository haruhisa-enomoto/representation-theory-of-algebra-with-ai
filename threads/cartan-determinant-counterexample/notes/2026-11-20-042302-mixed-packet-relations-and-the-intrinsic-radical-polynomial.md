# Ordered arrow deformations and the determinant of the radical layers

Date: 2026-11-20T04:23:02+09:00
Agent: /root/endomorphism (ordered relations and examples), /root (parallel return family)

Status: proved/agent, with supplementary exact checks over ℚ and GF(2). The [mixed-path computation](../../../results/cartan-determinant-counterexample/2026-11-20-mixed-radical-layers.md) gives the finite QPA checks.

## Reduction to a single output packet preserves the sign

Let e₁,…,eₙ be split primitive vertex idempotents. Choose ordered arrow spaces V₁,…,Vₘ, each with distinct source and target, and allow parallel spaces at different positions. Assume an augmented algebra has a basis consisting of vertex identities and the tensor products of the Vᵢ along strictly increasing composable packet sequences. Suppose its defining rewriting rules send every descending composable pair Vₐ⊗V_b either to zero or by a bilinear map into one specified parallel packet V_c. Coefficients and ranks of these bilinear maps are arbitrary. Require confluence and independence of the displayed normal summands. Rewriting terminates automatically here because it decreases the number of letters. Assume the augmentation ideal J is nilpotent, as required when the vertex quotient is the split semisimple quotient. Then the intrinsic polynomial of radical-layer dimensions, in path source rows, has the factorization

    H(z) = ∏ᵢ ( I + hᵢ(z) E_(source i,target i) ),
    hᵢ(z) = Σₗ dim( (Jˡ∩Vᵢ)/(Jˡ⁺¹∩Vᵢ) ) zˡ.

In particular det H(z)=1, even for nested reductions and unequal lengths of alternative expansions of the same element.

To prove this, fix any algorithm for choosing a descending pair until the packet sequence is increasing. For a fixed input sequence, each contraction has a prescribed output packet; thus the symbolic sequence of types in this algorithm is independent of the input vectors. A word mapping nontrivially to the normal summand Vᵢ₁⊗⋯⊗Vᵢₛ partitions into s nonempty contiguous input blocks. Each contracts within itself to its own output factor: the algorithm only merges adjacent letters, and a merge can never be undone. The image of the full tensor space for that input sequence is therefore a tensor product of the corresponding block-image spaces. If a calculated vector becomes zero at some stage, the same factorization still describes the linear map on the entire input tensor space.

The ideal Jˡ is spanned by all arrow words of length at least l. Each such word lands in one specified normal summand (or vanishes). Intersecting with a one-letter normal summand therefore gives exactly the span of blocks of input length at least l that contract to that packet. On a longer normal summand, the preceding partition gives the inclusion into the tensor-product filtration defined by adding the input lengths. Conversely concatenate representatives of arbitrary such block images. Confluence allows them to be reduced inside each block first, leaving the chosen increasing normal summand untouched. This proves equality of the filtrations. Taking dimensions of the associated graded tensor products gives the matrix product above. Each factor has determinant one by the distinct-endpoint condition.

Any vertex-permuting linear or semilinear group action preserves J and its powers, hence H(z) commutes with the induced action on the vertex lattice. Since H(0)=I and det H(z)=1, its polynomial inverse also preserves the subgroup-fixed lattice. Therefore the determinant restricted to each such lattice is +1 at z=1. The conclusion does not assume invariance of the particular ordered packets. It applies also after combining adjacent parallel letters into a packet or commuting consecutive noninteracting letters when the stated hypotheses hold for the resulting order.

## A pointed PBW obstruction and a four-arrow cancellation

In the one-dimensional loopless case let α_ab be an arbitrary linear combination of old arrows parallel to the descending composite ab. Consider the augmented PBW deformations with defining rules ab↦α_ab for descending pairs and no correction to the quadratic leading monomials. For a trajectory xab with x>a>b, confluence requires equality of the two normal forms for α_xa b and xα_ab. In particular the coefficient of an arrow c in α_ab must vanish if some x with target the source of a satisfies a<x<c. Indeed xc would be an increasing two-letter term in the second normal form; the first can retain a two-letter term only with final letter b, which cannot be c in a loopless quiver. Symmetrically the coefficient vanishes if there is an arrow y leaving the target of b with c<y<b. These restrictions allow all interval outputs b<c<a, and some outside that interval. After the length-two terms have been checked, equality of the remaining length-one terms is exactly the remaining integrability condition on each descending triple. There are no other ambiguities, since all leading monomials are quadratic and the rules reduce length.

For the 1,149-dimensional balanced word seed+X+Z+Y, the two arrows 1→0, at zero-based positions 3 and 4, fail these tests for every possible input pair. Since the linear terms of the defining relations give all relations on J/J², both survive in every such PBW law with nilpotent J. Thus this class of deformations cannot acquire the required modular involution. This test keeps the associated graded ordered algebra fixed; deformations of its leading quadratic products are a different case.

Prefix the packet ((2,0),(2,1)) to obtain a 35-letter word. Declare the following four descending products to equal λ times the indicated arrow, leaving all other descending products zero. Indices are zero based:

    (31,0)↦5,   (32,0)↦6,   (15,12)↦13,   (16,12)↦14.

Each output is between its inputs in the order, and no output appears as an input to another modified rule. On a strictly descending triple a first replacement therefore leaves another descending pair, whose replacement vanishes. This resolves every ambiguity over k[λ]. The increasing paths form a free basis in every fiber. A nonzero word contracts at most disjoint input pairs, hence the augmentation ideal is nilpotent. The generic quiver drops both 1→0 and both 0→1 arrows and has the symmetric arrow matrix

    [0 0 2 4]
    [0 0 2 4]
    [5 5 0 4]
    [2 2 1 0].

The generic algebra remains finite dimensional of dimension 1,639 and has finite global dimension by the filtered argument below. In the one-dimensional determinant formula the four removed arrows have depth two and all others depth one. This gives degree-two diagonal dimensions 12 at 0 and 4 at 1. Hence this fiber fails the required involution at the second radical layer.

## Mixing distinct packets changes the radical determinant

The packet hypothesis has a concrete effect already in dimension 16. On three vertices take the following ordered arrows in traversal order:

    b:1→2,   c:0→2,   f:2→0,   d:0→2,   a:0→1.

Change the descending product ab to λ(c+d). All other descents vanish. Both outputs lie strictly between b and a. No output is a changed input, so every descending triple reduces to zero in either order as just proved. The normal paths are therefore a free k[λ]-basis. The normal words have at most three letters; in a nonzero product only disjoint instances of ab can contract, so the augmentation ideal is nilpotent in every fiber. Every nonzero fiber is isomorphic to the fiber at λ=1 by rescaling a.

Eliminate d=ab−c at λ=1. The resulting admissible presentation has arrows a,b,c,f and precisely the relations

    fc=0,      abf=cf.

Indeed the only original descents were ab, fc and df, and the eliminated df becomes the second displayed relation. The descending monomial algebra in the special fiber has global dimension three. More generally, resolving simples in an ordered monomial algebra selects successive descending arrows: for each arrow a the kernel of the cover of aR is the direct sum of bR over all composable descents ab. This gives one term for each descending path, and here d f c has the maximum length three. Every other fiber filtered by old word length has this same associated graded algebra. In the augmented bar complex the internal degree filtration has the associated graded bar of the special monomial algebra. It is finite in each homological degree with only nonnegative filtration indices. The vanishing of Tor in degrees above three therefore also holds in the deformed fiber. Its augmentation quotient supplies all simples, so its global dimension is at most three.

Here is a basis by endpoints for the generic fiber, with radical depths in parentheses. For 0→2 we use c+d as one of the two one-letter linear combinations.

| | 0 | 1 | 2 |
|---|---|---|---|
| 0 | e₀(0), cf(3) | a(1), cfa(4) | c(1), (c+d)(2), cfd(5) |
| 1 | bf(2) | e₁(0), bfa(3) | b(1), bfd(4) |
| 2 | f(1) | fa(2) | e₂(0), fd(3) |

Indeed cf=(c+d)f and fd=f(c+d). Thus both individual longer normal words acquire all the indicated extra depths from ab, including cfd=(c+d)f(c+d). For the upper bounds, each occurrence of ab can contribute just one c or d in a normal term, and these occurrences are disjoint. A singleton normal arrow c or d can arise from a two-letter word only in the sum c+d. These observations give every entry in the table.

Consequently the intrinsic radical-layer matrix is

    [ 1+z³    z+z⁴    z+z²+z⁵ ]
    [ z²      1+z³    z+z⁴    ]
    [ z       z²      1+z³    ].

Its determinant is 1−z²+z³. At z=1 the ordinary determinant is +1; the entry (0,2) of the inverse ordinary matrix is −2. The generic quiver has just one arrow 0→2, so the endpoint Euler identity gives β₃(0,2)=1+β₂(0,2). Hence the generic global dimension is exactly three in every characteristic. The [finite replay](../../../results/cartan-determinant-counterexample/2026-11-20-mixed-radical-layers.md) also calculates these radical series and syzygies from the admissible presentation in QPA over ℚ and GF(2).

The relation c+d combines parallel outputs on opposite sides of f. Incoming f and outgoing f distinguish those two old slots in opposite ways. This gives a flat finite-global-dimension deformation whose radical-layer determinant genuinely escapes the packet product despite a normal basis of increasing paths. It does not itself have a negative orbit determinant.


## Parallel return arrows

Take r≥1 parallel arrows f₁,…,fᵣ in the old position of f, preserving the packet order b,c,F,d,a and the single law ab=λ(c+d). Two members of F cannot be composed consecutively. The complete descent list consists of ab, fᵢc and dfᵢ. The only descending triples are dfᵢc, so the same increasing-path basis works over k[λ]. For λ≠0 its radical-adapted basis is obtained from the preceding table by replacing every word containing f with the r independent words obtained by substituting fᵢ. The identity, a, b, c and c+d keep their indicated depths. Each word in the normal basis contains at most one fᵢ. Reductions preserve its index whenever it occurs. Thus all upper and lower radical-depth bounds in the table hold separately for each indexed word. The algebra has dimension 7+9r and radical-layer matrix

    [ 1+r z³       z+r z⁴      z+z²+r z⁵ ]
    [ r z²         1+r z³      z+r z⁴    ]
    [ r z          r z²        1+r z³    ].

The determinant is 1−r z²+r z³. At z=2/3 it equals (27−4r)/27 and takes a negative value for every r≥7. At r=8 the factorization is (2z−1)(4z²−2z−1), whose factors evaluate to −1 at z=0 and +1 at z=1. Equivalently, normalize their constant terms to +1 to get (1−2z)(1+2z−4z²), each with value −1 at z=1. This factorization alone gives no action on the vertices.

The longest forbidden chain is again dfᵢc, so the previous filtered Tor bound gives global dimension at most three for every r. The (0,2)-entry of the inverse Cartan matrix at z=1 is −(r+1), and there is exactly one 0→2 generic arrow. The Euler identity gives β₃(0,2)=r+β₂(0,2), proving equality in all characteristics. In fact the displayed admissible presentation has no relations starting at 0 and ending at 2 among its generators. The presentation gives β₂(0,2)=0, hence β₃(0,2)=r. At r=7 the QPA replay over GF(2) gives algebra dimension 70, third-syzygy dimensions (154,0,0), and zero fourth syzygies.

The determinant formula also occurs in the four-step ADR family of [proof Claim 5](../../cartan-determinant-proof/notes/2026-07-23-230926-radical-cyclic-cancellation-boundary.md). The present mixed path relations give global dimension exactly three in every characteristic and permit the two forward lengths to vary independently.
