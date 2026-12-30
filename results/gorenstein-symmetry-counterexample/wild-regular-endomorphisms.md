# Regular injective dimensions for seven rational endomorphism algebras

Date: 2026-12-01T23:39:40+09:00
Agent: Codex /root/finite_side
Status: verified-computationally for the seven specified algebras over ℚ

## Question and scope

The experiment computes the two regular injective dimensions of E=End_R(G), with ordinary function composition as multiplication. The two 25-dimensional examples for each of two base forms differ in one entry of an arrow matrix. The other examples use a 31-dimensional endomorphism algebra for each form and one 52-dimensional algebra for the identity form. This is a fixed list of seven algebras.

## Conventions and encoding

The base R has ordered basis 1,x,y,z,s. Products of two elements of W=span(x,y,z) are uv=F(u,v)s, and Ws=sW=s²=0. The Gram matrices are the 3-by-3 identity and the matrix with rows (1,1,0),(0,1,1),(0,0,1). The checked QPA presentation has one vertex and three loops. Replace every quadratic word by its Gram entry times x², and put s=x². In both cases the resulting homogeneous quotient has dimension five, so all paths of degree three vanish. Products of paths are read left to right.

The generator order starts with the right regular R-module and the simple k. For each following summand the three displayed matrices map the top to the radical, in the order x,y,z, acting on row vectors. All other blocks are zero.

| Case | Further summands in order |
|---|---|
| Directed flag | M₀ given by I₂, diag(0,1), E₁₂ |
| Deformed flag | M₁ given by I₂, diag(0,1), E₁₂+E₂₁ |
| Plane and point | U given by (1,0),(0,1),(0,0), then the thin point (0,0,1) |
| Four points | The thin points (1,0,0),(0,1,0),(0,0,1),(1,1,1) |

For the QPA converted algebra H the path convention gives e_i H e_j=Hom_R(G_i,G_j) in the displayed summand order. Thus the conventional composition algebra E is Hᵒᵖ. The program checks the Cartan rows against the matrix of Hom dimensions and its transpose; the 31-dimensional example distinguishes the orientations. On each side it also checks that the top of the i-th indecomposable projective and the socle of the i-th indecomposable injective have the i-th unit dimension vector.

## Implementation and replay

The standalone verifier builds the seven algebras and generates the local certificate. These commands run from the repository root.

```bash
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/gorenstein-symmetry-counterexample/verify_wild_regular_endomorphisms.py --output data/gorenstein-symmetry-counterexample/wild-regular-endomorphisms.json
uv run python experiments/gorenstein-symmetry-counterexample/verify_wild_regular_endomorphisms.py --verify data/gorenstein-symmetry-counterexample/wild-regular-endomorphisms.json
```

The rational computation used qpa-rust 0.2.1 and Python 3.12.11 on x86_64 Linux. There is no random list or search. QPA builds the specified right modules and checks that the converted endomorphism presentations are complete at bound 12. Their dimensions also equal the sums of the original Hom matrix entries. Finite projective dimensions are tested through degree four, with an actual projective terminal syzygy and a nonprojective predecessor for every positive answer. On E one can also compute its projective injective dimensions directly; the program checks them against injective projective dimensions on Eᵒᵖ.

## Results

The first numerical column lists pd of I_i=D(Ee_i) over right E. Its maximum is the left regular injective dimension. The next lists id of P_i=e_iE over right E. Its maximum is the right regular injective dimension.

| Case | dim E | pd of right E-injectives | id of right E-projectives |
|---|---:|---|---|
| Directed flag, both Gram forms | 25 | ∞ at k | ∞ at k |
| Deformed flag, both Gram forms | 25 | (0,3,3) | (0,3,3) |
| Plane and point, both Gram forms | 31 | (0,4,3,3) | (0,4,4,4) |
| Four points, identity Gram form | 52 | (0,3,3,3,3,3) | (0,3,3,3,3,3) |

For each directed flag, the certificate contains the comparison Ω⁴I_k→Ω⁵I_k over E and separately over Eᵒᵖ, giving four maps altogether. Both modules have dimension vector (16,8,20). The verifier reconstructs the comparison from the recorded rational matrix entries in the module bases returned by QPA. QPA checks that it commutes with every arrow and is an isomorphism. Both syzygies are nonprojective. The fourth syzygy has endomorphism space dimension 108 and a 100-dimensional subspace of maps factoring through projectives, so its stable endomorphism space has dimension eight. Period one from that stage certifies infinite projective dimension. The certificate also contains all six dimension vectors from degree zero through five. A complete replay checked the seven algebras and all four saved maps.
