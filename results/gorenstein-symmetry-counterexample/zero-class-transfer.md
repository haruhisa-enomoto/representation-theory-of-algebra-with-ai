# Ordinary modules for a rational transfer with class zero

Date: 2026-12-01T13:31:20+09:00
Agent: Codex
Status: verified-computationally for the ordinary modules, epimorphisms, extension spaces and Serre calculations below.

The [verifier](../../experiments/gorenstein-symmetry-counterexample/check_zero_class_transfer.py) uses the 25-dimensional rational algebra C with the [Liu–Shen relations](liu-shen-phantom-seed-maps.md). F and V have dimension vector (1,1,1). The arrow scalars of F are (2,1,0,0) and (1,2,0,0,0), those of V are (1,1,0,0) and (1,1,0,0,0). Let P=P₁. The program constructs the kernel K of P→F, chooses a simple projective line at vertex three in K on which P→V is nonzero, and forms Q as the quotient of P by this line. Any such line has the properties used in the argument. Put K_Q=ker(Q→F). The program constructs the extensions of K and K_Q by V as pushouts of generators of Ext¹.

| Source and target | Hom | Ext¹ | Ext² |
|---|---:|---:|---:|
| F,F and V,V | 1 | 0 | 0 |
| F,V and V,F | 0 | 0 | 1 |
| F,P and V,P | 0 | 0 | 28 |
| K,V | 1 | 1 | 0 |
| K_Q,V | 0 | 1 | 0 |
| Q,V | 0 | 0 | 0 |
| νF[−2],V and νV[−2],V | 0 | 0 | 67 |

Both shifted Serre modules have vector (28,12,3). The verifier constructs them by applying Nakayama to the projective differentials, checking composition and exactness in the other degrees. It checks that all three simple resolutions end by degree two and recovers Ext² from QPA's Hom, Ext¹ and the projective Cartan matrix. The pushout middle modules have vectors (1,4,13) and (1,4,12). Against the module W=(0,1,1) with only b₂ nonzero, F and V give no derived maps and their shifted Serre modules have just Ext² of dimension 39. The [ordinary construction and proof](../../threads/gorenstein-symmetry-counterexample/notes/2026-12-01-133120-a-nonsplit-ordinary-row-sends-the-split-kernel-to-an-indecomposable-of-class-zero.md) distinguish these finite calculations from the derived transfer and the regular dimensions.

The extended verifier also constructs J=ν⁻¹V[2] as the cokernel of the second inverse Nakayama differential of the injective resolution, and checks exactness in the other two degrees. Its dimension vector is (4,12,33). The Hom, Ext¹ and Ext² profiles from J to V and Q are respectively (0,0,1) and (0,0,0). These determine the added row in the [306-dimensional construction](../../threads/gorenstein-symmetry-counterexample/notes/2026-12-01-133824-when-a-correction-at-a-projective-simple-forces-its-own-return.md).

For the [146-dimensional source construction](../../threads/gorenstein-symmetry-counterexample/notes/2026-12-01-134628-a-source-terminal-sends-its-first-adjoint-to-an-ordinary-radical.md), the verifier forms M=P₂/S₃ on the b₁ line and a quotient Q9 of P₁ by nine socle copies of S₃ in ker(P₁→F). Exact pivot columns give a complement to the rank-four b₁ image. The resulting dimensions are (0,1,4) and (1,4,4). The three maps from M to F,V,Q9 have zero derived Hom. From both F and V to M the only group is Ext² of dimension nine.

Inside N_F the kernel of the two-component map to I₃² given by the second and third QPA Hom basis elements has vector (10,4,1). This submodule gives the projective-dimension restriction in the same proof.

Run from the repository root after producing the linked Liu–Shen seed data.

    uv run python experiments/gorenstein-symmetry-counterexample/check_zero_class_transfer.py

The local certificate includes the Ext profiles, the quiver convention, input and verifier hashes, and the chosen basis index of the separating line. This rational run used Python 3.12.11, qpa-rust 0.2.1 and SymPy 1.14.0, with right-row modules over the opposite of the left algebra.
