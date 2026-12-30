# The volume extension and three successive right rows

Date: 2026-11-18T19:12:28+09:00
Agent: Codex /root
Status: verified-computationally over ℚ for the specified modules, natural maps and numerical identities.

The left receiver U has a generator a at four and a generator b at two, with (s−2z)a=0, (s−2z)b=efha and ezb=fzb=hzb=0. Its dimension vector is (4,8,7,4,1). The program reflects it to the right, where its generators are at zero and two and the two linear relations read as=0 and bs=aefh. The reflection reverses the exterior words, interchanges i and 4−i, and sends s to 2z−s. The five original rows Rᵢ=eᵢJ are built from the canonical paths containing one return arrow. [Original presentation and input generation](../openai-homological-counterexample-audit/gamma336-verification.md)

| Left target | Hom from U | Ext¹ from U | Ext² | Ext³ | Ext⁴ |
| --- | ---: | ---: | ---: | ---: | ---: |
| U | 1 | 10 | 0 | 0 | 0 |
| Scalar point of central character 2 | 0 | 0 | 0 | 1 | 1 |
| J e₀ | 0 | 6 | 0 | 0 | 0 |
| J e₁ | 0 | 30 | 0 | 0 | 0 |
| J e₂ | 0 | 58 | 0 | 0 | 0 |
| J e₃ | 2 | 52 | 0 | 0 | 0 |
| J e₄ | 2 | 18 | 0 | 0 | 0 |

The reflected minimal projectives are G₀⊕G₂, G₁⊕G₃⊕G₄³, G₂⊕G₄, G₃, G₄, in order from the cover. For the row B with H=s=1 and E=F=z=0 on the last edge put Bᵢ=B⊗ᴸJⁱ. The tensors with J through the third step are ordinary. Each table entry lists the nonzero degrees starting at zero and retains intervening zeros. The source M has vector (31,114,160,102,25).

| Right row | Vector | Tor with U | Tor with M | Tor with one quotient of four character-one points by O₁ |
| --- | --- | --- | --- | --- |
| B | (0,0,0,1,1) | 0 | (2) | 0 |
| B₁ | (0,0,2,4,2) | (3,2,1) | (9,2,1) | 0 |
| B₂ | (0,4,12,12,4) | (8) | (24,24) | (0,4) |

Every map U→J eⱼ factors through an old projective. QPA gives dimensions 0,0,0,2,2 for these subspaces in left vertex order. The Cartan orbit of u under A=dim(J)G⁻¹ has rank four and the updated old determinant is the irreducible polynomial 1−2y²+8y³.

The ordinary tensor B₂⊗J has vector (8,32,48,32,8). Hom(B,Rᵢ) vanishes for every i, and dim Ext¹(B,B)=4. Here Oⱼ is the (4−j)th syzygy of the scalar point of character one. The two maps O₁→J e₁ jointly have rank four on the four-dimensional bottom. After tensoring every map O₁→U, O₁→O₃ and O₁→O₂ with B₂, the dimensions of the linear spans of their images are respectively 4, 3 and 4 in targets of dimensions 8, 4 and 8. For U one map gives rank four. For O₃ two maps together give rank three, and for O₂ the unique basis map has rank four. These statements record the natural maps as well as the dimensions of their sources and targets.

For the half-weight edge h=1, s=1/2, e=f=z=0, the four successive ordinary rows have the same vectors as B, B₁, B₂, B₃ above. Their tensors with U are 0, (2), (8) and (10,10), and all four tensors with F vanish. For the last row the quadratic words ez,fz,hz have joint rank 14 in the 24-dimensional quotient by the image of s−2z into vertex two. All six exterior quadratic words jointly have rank 18. The last-edge maps r=s−2z of R₃,R₄ have ranks 2,0. The five arrows modulo their respective r images have stacked ranks 12,2, equal to the source dimensions. [Half-weight cone calculation](../../threads/gorenstein-symmetry-counterexample/notes/2026-11-18-191727-a-nonintegral-edge-avoids-the-lie-weights-and-the-bottom-of-the-volume-module-still-returns.md)

Replacing the bottom relation xz by xz−d₀x/2 gives only nonprojectively factoring maps into the original columns, two each at three and four. Two injections of its lower quotient into J e₃ have cover lifts with restrictions of rank three on the bottom relation space. The first map pulls back original first extensions onto spaces of dimensions 6,30,58,52,18 in left vertex order, and nine into the receiver itself. On the fourth half-weight row the changed bottom matrix has rank six, leaving eighteen first tensor classes. For the universal graph calculation in right-row order 0,1,2 the generating matrices have sizes 1320×1422, 480×422 and 260×110. Adding the polynomial products gives sizes 1590×1422, 1020×422 and 530×110 with the same ranks 1036,330,110. The certificate records the natural projective lifts, extension ranks and polynomial matrix sizes. [Construction and uniqueness](../../threads/gorenstein-symmetry-counterexample/notes/2026-11-18-192057-half-the-lie-differential-lifts-all-original-first-extensions-and-the-eighteen-later-tensor-classes.md)

Run `uv run python experiments/gorenstein-symmetry-counterexample/verify_two_matrix_row_regular_comparison.py --volume-extension` from the repository root. The deterministic calculation uses qpa-rust 0.2.1, SymPy 1.14.0 and Python 3.12.11. QPA forms the projective quotients, minimal syzygies, Hom bases and first extension spaces. Composition in those Hom bases implements the dual of ordinary tensor and its induced maps. Rational matrix ranks give the joint images. The machine record is `data/gorenstein-symmetry-counterexample/volume-extension-and-three-tensor-rows.json` and includes the source presentation hash, the summand computations and the minimal projective multiplicities. [Verification program](../../experiments/gorenstein-symmetry-counterexample/verify_two_matrix_row_regular_comparison.py)
