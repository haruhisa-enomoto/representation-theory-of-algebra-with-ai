# Endomorphism algebras of 64 generators over the rational Jørgensen–Şega ring

Date: 2026-12-02T00:07:20+09:00
Agent: Codex, finite_gluing
Status: `verified-computationally` for the rational graded Hom spaces, determinant census and dimension equalities. The passage to global and regular injective dimensions is `proved/agent`.

Among 64 endomorphism algebras obtained by adding radical sections to a fixed generator, 49 have infinite regular injective dimension on both sides and 15 have finite global dimension. The three-summand starting algebra has dimension 71. Adding the first two proper radical quotients of the ring and the first proper radical quotient of the marked module gives a 364-dimensional algebra with finite global dimension.

## The generators

Let R be the commutative 14-dimensional graded local Frobenius ring of Jørgensen and Şega with parameter α=2 over ℚ. Its degree-one generators are t,u,v,x,y,z. Write m for its radical. The marked module M is the cokernel of the map R²→R² with columns (v,y)ᵗ and (2x,z)ᵗ. Its Hilbert function is (2,10,2), and its socle has one generator in degree one and two in degree two. The presentation of the ring is recorded in the existing rational input. [Jørgensen–Şega, §2 and Theorem 3.2](https://arxiv.org/abs/math/0510644v1) · [Rational relations](../../experiments/weak-gorenstein-symmetry-counterexample/js29-input.json)

Every generator contains R⊕M⊕k. Independently add zero or one copy of each of the following six modules. In the table, each section has its lowest degree placed in degree zero.

| Name | Module | Graded dimensions |
|---|---|---|
| R01 | R/m² | (1,6) |
| R02 | R/m³ | (1,6,6) |
| R12 | m/m³ | (6,6) |
| R13 | m | (6,6,1) |
| R23 | m² | (6,1) |
| M01 | M/m²M | (2,10) |

Write E=End_R(G) with composition of ordinary maps. Hom_R(G,−) is right E-valued. Both regular dimensions refer to the ungraded algebra E.

## The graded Cartan calculation

The verifier unfolds degrees zero through three into four vertices, placing the six arrows from each degree to the next and imposing the original homogeneous relations in each applicable degree. Right QPA modules use row vectors and paths in travel order. The projective at degree zero represents R. The quotient of two such projectives by the two indicated degree-one vectors represents M. QPA computes the degree-j maps X→Y as ordinary module maps from X to the section of Y starting in degree j. All generators have top in degree zero, so every ungraded map is a sum of its homogeneous components of degrees zero through three.

Each summand has one-dimensional degree-zero endomorphism space and is indecomposable. Their graded dimensions distinguish their isomorphism classes, including after forgetting the normalized grading because the layers are radical layers. The directed graph of nonidentity degree-zero maps has topological order R, R02, M, R01, R13, M01, R12, R23, k. Scaling the original degrees and shifting the weights at the vertices along this order gives a positive grading with semisimple degree zero. The vertex shifts conjugate the graded Cartan matrix diagonally, so its determinant undergoes just the common variable substitution.

For a positive grading, finite regular injective dimension on either side requires the graded Cartan determinant and its reversal to agree up to sign. Indeed the graded composition vectors of the indecomposable injectives then have finite integral graded projective expansions. Taking determinants gives a Laurent-polynomial quotient of the reversed and original determinants. Its product with the quotient evaluated at the inverse variable is one, so it is a signed monomial. The determinant for R⊕M⊕k is 1+16t+52t²−6t³. In the 64 choices there are 49 nonreciprocal determinants. Each of the other 15 equals one.

## Finite global dimension in the 15 cases

Suppose G=C⊕X is basic, f selects C, and fEf has finite global dimension. It suffices to prove finite projective dimension of the simple at X on either side. For a left E-module Z, the derived evaluation Ef⊗ᴸ_{fEf} fZ→Z has perfect first term. The cone has bounded cohomology supported at X. Each cohomology module has a finite filtration by the simple at X, so the cone is perfect when that simple has finite left projective dimension. Every Z is then perfect. Applying this argument to the opposite algebra covers a right projective dimension bound as well.

For 14 cases the verifier records an order of removals down to k. One allowed removal uses a surjection X→Y onto the quotient by the highest nonzero radical layer, with Y∈add(C). When all radical maps out of X factor through it, Hom_R(Y,G) injects into Hom_R(X,G) with image the radical of this projective. The simple at X has left projective dimension at most one. The dual removal uses rad X→X when that radical is in add(C) and contains the images of all radical maps into X. This bounds the right projective dimension by one. Positive-degree endomorphisms are radical, and the Hom table checks factorization for every other summand. For the quotient rule, degree j suffices if j+ℓ(X)−1 exceeds the highest degree of the target, where ℓ(X) is Loewy length. For the radical rule, a positive-degree map into X lands in rad X. A semisimple section belongs to add(k) regardless of its multiplicity.

The 364-dimensional example has additional summands R01, R02, M01. Remove R by the quotient R→R02, M by M→M01 and R02 by R02→R01. Next use the radical inclusion k⁶→R01 and the top quotient M01→k². Induction from k proves finite global dimension.

The remaining case has dimension 609, with additional summands R01, R02, R13, M01. First remove R by its projection onto R02. The homogeneous maps now show that all nonisomorphisms from X=R13 to the remaining indecomposables, together with its radical endomorphisms, factor through X→R12. This latter module has the exact sequence

    0 → R12 → R02 ⊕ k⁶ → R01 → 0.

The first map uses the radical inclusion and the projection onto the top of R12. Modulo its graph the middle term is R02/rad²(R02)=R01. Applying Hom_R(−,W) stays exact for all six remaining W. In order M, k, R01, R02, R13, M01 the table gives

    dim Hom(R12,W) = dim Hom(R02,W) + 6 dim Hom(k,W) − dim Hom(R01,W)
                   = 20, 6, 36, 37, 12, 60, respectively.

Thus the left simple at R13 has a projective resolution of length at most two. Removing R13 leaves the 364-dimensional case after its first reduction. The same idempotent induction proves finite global dimension in the last case.

## Reproduction

From the repository root, run the QPA preflight, generate the certificate, and replay it with the following commands. [Verifier](../../experiments/gorenstein-symmetry-counterexample/check_js_loewy_repairs.py)

```bash
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/gorenstein-symmetry-counterexample/check_js_loewy_repairs.py
uv run python experiments/gorenstein-symmetry-counterexample/check_js_loewy_repairs.py --verify
```

The run used Python 3.12.11, qpa-rust 0.2.1 and SymPy 1.14.0. It is deterministic over ℚ. The machine-readable output includes the full 9×9 graded Hom table, the nine dimension vectors, all 64 ungraded algebra dimensions and determinant polynomials, the 14 elementary sequences of removals, and the six Hom dimensions for the remaining coresolution. The recorded certificate has SHA-256 `1635ae2562b3c49bbdc6e60b091141d9124126493976e5c4e0a97c93d00308f7`. Local certificate
