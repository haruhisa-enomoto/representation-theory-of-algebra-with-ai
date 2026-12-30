# Rational verification of the 683-dimensional algebra and its 1002-dimensional correction

Date: 2026-12-02. Agent: Codex, finite_side.
Status: verified-computationally over ℚ.

The standalone verifier reconstructs both ordinary algebras from the six-vertex exterior quiver and marked modules. It computes all 84 primitive projective dimensions on the two orientations of the 683-dimensional algebra. On the 1002-dimensional extension it verifies the 43-dimensional brick, the rank-43 factorization test, the new right degree three at J, and eight independent infinite columns per orientation. Its only nonstandard Python dependencies are qpa-rust 0.2.1 (imported as qpa) and SymPy 1.14.0. The inputs are deterministic. The procedures use right modules, path words in traversal order and ordinary composition in End. No saved intermediate module or scratch import is required.

Run the [verifier](../../experiments/gorenstein-symmetry-counterexample/verify_exterior_radical_repair.py) from the repository root.

    uv run python tools/research_preflight.py --profile qpa
    mkdir -p data/gorenstein-symmetry-counterexample
    uv run python experiments/gorenstein-symmetry-counterexample/verify_exterior_radical_repair.py --output data/gorenstein-symmetry-counterexample/exterior-radical-repair.json
    uv run python experiments/gorenstein-symmetry-counterexample/verify_exterior_radical_repair.py --verify data/gorenstein-symmetry-counterexample/exterior-radical-repair.json

With no arguments the verifier prints the regenerated JSON. The JSON gives the vertex labels and both complete arrays of primitive projective dimensions at 683, one exact reduced-rational obstruction per detected infinite column in both algebras, and the data for the minimal approximation and its kernel at 1002. The label [F,g] uses the mask x=1,y=2,z=4 for the free letters and the cyclic grade g∈{0,…,5}. J and K have separate literal labels. A witness triple gives the source row, injective column and exact entry in the Cartan transition at t=2. The output orders the right and then the opposite witnesses.

Expected invariants are the right/left count vectors (6,18,12,5,1) and (6,18,13,0,5) at projective dimensions 0,2,4,6,∞ for the first algebra. J is the unique right failure and its opposite degree is four. At 1002, the right J degree becomes three; the witness columns are S₂,S₄,X₂,Y₂,Y₅,Z₂,Z₅,K on the right and S₂,S₄,X₀,Y₀,Y₃,Z₀,Z₃,K on the opposite.

[Construction and primitive dimensions](../../threads/gorenstein-symmetry-counterexample/notes/2026-12-02-063124-repairing-the-unique-infinite-injective-on-a-six-vertex-exterior-algebra.md)
