# Vertex maps for two families of twists over ℚ

Date: 2026-12-01T11:20:45+09:00
Agent: Codex
Status: verified-computationally for both graded Euler tests and all vertex maps on the two specified bases, the indicated matrices for one hereditary base, the determinant polynomial for the coupled construction, and the dimensions and matrix powers for the nonsplit section.

For an endomorphism σ of a split basic algebra R, form R⋉D(R_σ), with R_σ the regular bimodule twisted on the right. For both of the following bases exactly the identity vertex map gives a polynomial graded projective Euler matrix on either side. The [regular-dimension argument](../../threads/gorenstein-symmetry-counterexample/notes/2026-12-01-111922-twisting-the-dual-bimodule-forces-one-infinite-regular-side.md) gives the consequences for all σ, including noninvertible maps with identity vertex map.

| Rational base | Maps tested, by increasing image size | Maps passing the left test | Maps passing the right test |
|---|---|---|---|
| Tang's 387-dimensional algebra | 7, 2646, 63210, 294000, 352800, 105840, 5040 | Identity only | Identity only |
| 336-dimensional finitistic-dimension algebra | 5, 300, 1500, 1200, 120 | Identity only | Identity only |

Write Cᵢⱼ=dim eᵢReⱼ. For the five-vertex algebra the program transposes the QPA right-projective rows from the [336-dimensional verification](../openai-homological-counterexample-audit/gamma336-verification.md), which uses the opposite algebra. For Tang's algebra it reads the multiplicities of projectives in the seven minimal right resolutions over F from the published TeX. Write B for the quadratic dual of F in Tang's componentwise convention. The multiplicity of eⱼF in degree d of the ith resolution equals dim eᵢB_d eⱼ. Summing over d gives the Cartan matrix of the 129-dimensional fibre B. Its determinant is one and its five degree totals are 7,24,42,40,16. Central freeness multiplies every entry by three for the 387-dimensional algebra. The seven rows in Tang's vertex order (1,3,5,6,8,9,11) are

    (6,3,0,0,0,0,0), (9,6,3,0,0,0,0), (15,12,6,3,0,0,0),
    (21,15,9,6,3,0,0), (30,24,15,12,6,3,0),
    (36,30,21,15,9,6,3), (18,12,12,6,6,3,3).

The source resolutions and endpoint conventions were checked in the [Koszul certificate](../extension-conjecture-proof/tang-koszul-certificate.md). Tang defines the componentwise dual and right Koszul resolution in his Koszul-duality lemma. [Tang, hexagon:2611.01451v1](https://hexagonmath.org/2611.01451v1)

For each vertex map the program evaluates the two matrix identities in the proof note. The five-vertex test uses exact integer matrices. For the seven-vertex test the common scalar three can be removed. A nonzero entry modulo 1009 certifies an integer entry is nonzero. Whenever either test has only zero residues, the program recomputes both full integer matrices with SymPy. All modular products reduce after each bounded group of factors, with intermediate absolute values below the signed 64-bit limit. This is a test of integer matrices for algebras over ℚ. Every vertex map is included, whether or not it lifts to an algebra endomorphism.

For the path algebra on three vertices with arrow counts 1,2,2 on (01,12,02), the certificate also gives both polynomial tests for the map (0,0,1) and the integer tensor matrix on simple classes. Its first three powers have ranks 2,1,0. The nontermination argument for this example uses heredity and endomorphism dimensions, proved in the linked note.

For the [coupled triangular construction on the 25-dimensional Liu–Shen algebra](../../threads/gorenstein-symmetry-counterexample/notes/2026-12-01-114321-one-omitted-simple-in-a-triangular-retraction.md#coupling-two-matrix-blocks-over-the-rational-algebra-with-a-phantom), the program forms the old and new Cartan matrices, the restrictions of the two new simples, and the two off-diagonal rows. Over the polynomial ring ℚ[r] it checks that the determinant of the induced derived functor on old simple classes is r²+5r+13. It stores the full specialized matrix for r=1. The rational source matrices are specified in that construction.

For the [nonsplit section](../../threads/gorenstein-symmetry-counterexample/notes/2026-12-01-121133-a-nonsplit-section-with-nilpotent-euler-action-and-a-killed-object.md), the four lists of multiplicities, sources, and quotients give dimensions 252 for the new diagonal, 144 for its bimodule and 842 for the ordinary square-zero algebra. The induced matrix on the three simple classes has ranks 2, 1 and 0 in powers one through three. The derived termination on one object and the infinite regular dimensions use the argument in the note.

## Reproduction

Use the deterministic [verifier](../../experiments/gorenstein-symmetry-counterexample/check_endomorphism_twists.py) from the repository root. If inputs are missing, retrieve Tang's TeX and regenerate the five-vertex JSON following the two source certificates above.

    uv run python experiments/gorenstein-symmetry-counterexample/check_endomorphism_twists.py

The local output records the input and verifier hashes, software versions, matrices, counts, and all passing maps. This run used Python 3.12.11 and SymPy 1.14.0. No random sampling occurs.
