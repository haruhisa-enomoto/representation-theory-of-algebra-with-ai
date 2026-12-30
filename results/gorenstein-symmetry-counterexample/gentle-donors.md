# Two rational sink attachments and the projective corner tests

Date: 2026-12-01T20:43:52+09:00
Agent: Codex
Status: verified-computationally for the module identifications, extension groups, integral orbits and finite census below.

Both algebras have a 22-dimensional six-vertex base and give 84-dimensional twists for the single projective at the added source. Changing the donor at one sink from 3S₃ to F changes the Serre image relevant to the transfer. For the F donor, only 73 of the 100,842 assignments of simples for a projective corner pass the sixth-power class test.

## Modules over the rationals

The three-vertex algebra has arrows a,b from 1 to 2 and c,d from 2 to 3. In travel order the relations are ac=bd=0. The thin modules F,V have nonzero arrows (a,d) and (b,c), respectively. The verifier uses QPA right modules over the opposite of the left-module algebra and stores projective dimension vectors as Cartan columns.

Both F and V have self-Ext dimensions (1,0,0) in degrees 0,1,2. Each has Ext dimensions (0,0,1) into the other and into S₃. The global dimension is two. Applying the Nakayama functor to their projective resolutions gives νF≅V[2] and νV≅F[2]. The module Q=P₁/(bc) surjects onto F with kernel S₂ and all its derived maps into V vanish.

The two new sinks t,s have donors 3S₃ or F at t and Q at s. The radical of the new source projective Pₗ is V. For each donor the verifier identifies these three modules by quotient or kernel isomorphisms. In vertex order 1,2,3,t,s,l the six simple projective dimensions are (3,2,1,0,0,4). The kernel K of Iₛ→F has dimension vector (0,1,0,0,1,0). The space Ext¹(K,V) is one-dimensional. Pushing out along a nonzero representative gives the extension V→Z→K with dimension vector (1,2,1,0,1,0). All Ext groups from Iₛ to V, from Z to Pₗ and from Z to V vanish. The calculation covers degrees zero through four, and the global dimension gives all higher vanishings.

For the 3S₃ donor, keeping just the old vertices and t gives Serre characteristic polynomial (x+1)²(x²+7x+1). For the F donor, retaining both sinks and omitting l gives νIₜ≅V[2], checked directly on the projective resolution of Iₜ. The iterated transfer maps of the full 84-dimensional twists require the derived comparisons in the mathematical proof.

## All corners containing the source for donor F

For a set J containing l take U=Be, where e is the sum of the selected vertex idempotents, and Γ=eBe. An assignment f sends each simple of Γ to one of the six simples of B under restriction. Write D for the Cartan matrix of B, E=D⁻ᵗ, P for the columns of D indexed by J, C for its principal submatrix on J, and π for selection of the coordinates in J. The jth column of R is the dimension vector of the simple at f(j). With k=[K] and z=[Z], the tested matrix is

    G = D E − P C⁻ᵗ π − k zᵗ E − P C⁻ᵗ C Rᵗ E.

The verifier tests G⁶ simultaneously on k, z−k, and all columns of P and R. In the six-dimensional class space passing the test is necessary for some power of G to kill all primitive coefficient quotients and kernels. The enumeration is over all 32 corners containing l and all assignments f. The following corners have passing assignments.

| J | Passing assignments |
|---|---:|
| 1,3,t,l | 2 |
| 1,3,s,l | 2 |
| 1,2,3,s,l | 9 |
| 1,3,t,s,l | 7 |
| 1,2,3,t,s,l | 53 |

For J={l} the section-independent summand has matrix A=DE−PC⁻ᵗπ−kzᵗE. Its fourth iterate sends k to w=(1,2,1,0,0,0), and Aw=−w. For each of the five surviving corners, the verifier also checks the short exact sequences used to generate all six simples from K,V,P₁,P₃,Pₗ and their Serre translates. The inference from this generation to infinite regular injective dimension uses the Serre-tail argument.

## Reproduction

Run the [verifier](../../experiments/gorenstein-symmetry-counterexample/check_gentle_donors.py) from the repository root.

    uv run python experiments/gorenstein-symmetry-counterexample/check_gentle_donors.py

The run used Python 3.12.11, qpa-rust 0.2.1, SymPy 1.14.0 and NumPy 2.5.1. All QPA modules are over ℚ. SymPy forms the integral class matrices. NumPy evaluates the powers in signed 64-bit arithmetic after the program bounds the absolute row sums and all intermediate products. The largest bound for the six powers is 1,062,882,000,000. The inputs are deterministic. The local certificate records the Cartan matrices, group dimensions, each passing assignment, the per-corner integer bounds, package versions and verifier hash.
