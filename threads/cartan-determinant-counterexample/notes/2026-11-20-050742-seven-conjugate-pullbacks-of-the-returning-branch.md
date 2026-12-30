# Seven half-turn pullbacks of the recurrent eight-dimensional module over GF(2)

Date: 2026-11-20T05:07:42+09:00
Agent: /root/transport; relative-cover computation for the original generator by /root/endomorphism.
Status: verified-computationally over GF(2), with the homological deductions proved/agent and unaudited.

Let M be the fourteen-summand generator including K. Let Y be the unique eight-dimensional complement to k in the kernel of the add(M) radical cover at B, with X the old eleven-dimensional middle in its recurrent pair. In the QPA Y basis fixed by the replay the three maps f_i:Y→k are the coordinate projections numbered 2,4,7 (one-based). For mask m use the sum of the f_i selected by its low three bits. Let W be the kernel of (f,gf):Y⊕gY→k, using the same coordinate formula on the copy of Y with its loops rotated by the half-turn. Each W has dimension 15 and an actual involution exchanging the ambient factors. Add the distinct new indecomposable summands to M, retaining one copy of old summands.

| Mask | Decomposition dimensions of W | Determinants (full, fixed, anti) | pd of both named simples |
|---|---|---|---|
| 1 | 6+6 (exchanged), 3 (fixed) | (−1,−1,+1) | infinite |
| 2 | 5+5 (exchanged), 5 (fixed cyclic) | (0,2,0) | infinite |
| 3 | 3+3 (exchanged), old K | (+1,+1,+1) | 6 |
| 4 | 15 (fixed indecomposable) | (−1,+1,−1) | infinite |
| 5 | 3+3 (exchanged), old K | (0,0,0) | infinite |
| 6 | 12 and 3 (both fixed) | (+1,−1,−1) | infinite |
| 7 | 6+6 (exchanged), 3 (fixed) | (−1,−1,+1) | infinite |

The residue field of every indecomposable in these bases is GF(2): its degree divides the dimension of End and all the radical-layer dimensions, as these are lengths over the finite-dimensional local endomorphism ring, and the gcd is one. The script checks this gcd. Permutations of new vertices are verified by QPA isomorphism with the actual arrow twist. In the two cases where an added K repeats the old K, the remaining two new summands form a conjugate pair; together with the old generator this gives a strictly exchanged model after basicization. In the other cases W is disjoint from M and multiplicity-free, so M⊕W already carries the exchange.

For each enlarged basic generator put F=Hom_Z(M_new,−). Write a relative syzygy arrow A→B for the occurrence of an indecomposable B as a direct summand of the kernel of the minimal add(M_new) right approximation to A. It implies that F(B) is a summand of ΩF(A). For all seven masks the radical-cover kernel at B is k⊕Y, and at gB is k⊕gY. In all seven, ΩF(X) still contains one F(Y) but ΩF(Y) contains zero copies of F(X); the same holds after exchange. Thus none retains the *old* Y→X→Y pair.

## Targeted paths

In this list a tuple denotes the radical layer dimensions of an indecomposable selected in the immediate kernel. The module δ₂ is the two-dimensional cyclic coordinate line where x₂ acts nontrivially. Each cycle starts and ends at Y, and its translate applies to gY.

| Mask | Sequence of actual direct summands of consecutive relative syzygies |
|---|---|
| 1 | Y → (2,3,2) → δ₂ → (2,7,3) → Y |
| 2 | Y → (2,3,1) → (1,4,1) → Y |
| 3 | Y → (1,2,1) → (4,5,2) → k → old K |
| 4 | Y → (4,8,3) → Y |
| 5 | Y → (1,2,1) → δ₂ → (2,7,3) → Y |
| 6 | Y → (2,5,2) → Y |
| 7 | Y → (2,3,2) → δ₂ → (2,7,3) → Y |

In mask 2, from the indecomposables with layers (1,4,1) select the one whose immediate next kernel has a split Y. In mask 3 every arrow gives the whole kernel and old K belongs to the generator. The intermediate modules are outside the generator, so pd F(Y)=4 and pd F(k)=1. Since Ω²S_B=F(k⊕Y), the simple has projective dimension six. In every other mask the displayed summand cycle can be iterated, and all its modules lie on nonzero minimal syzygies. It proves infinite projective dimension of both named simples. The 12-dimensional fixed summand in mask 6 has layers (4,6,2) and End dimension 29; its replacement for the old X in the simple-syzygy cycle has dimension 9 and layers (2,5,2).

The self-contained verifier uses QPA Hom, kernels, decomposition and isomorphism. Rank-nullity certifies that each chosen relative approximation generates the full required Hom image, or the projective radical for the initial named simple. The split multiplicity of each indicated summand is checked by the composition pairing into its endomorphism residue. The function verify_path follows only the listed steps. It does not enumerate a syzygy graph.

From the repository root run

    uv run python experiments/cartan-determinant-counterexample/halfturn_generator_resolutions.py --pullbacks

The [computation manifest](../../../results/cartan-determinant-counterexample/2026-11-20-halfturn-generator-resolutions.md) records the local JSON output with the seven decompositions, determinants, approximation ranks and splitting witnesses. The projective dimensions of the remaining simples in the third pullback are open here.
