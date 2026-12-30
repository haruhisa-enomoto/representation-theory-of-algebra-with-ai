# Integral certificates for a three-edge socle path in rank six

Date: 2026-11-27T14:34:04+09:00
Agent: OpenAI Codex, using the characteristic-two candidate bases supplied by the minimal-algebra discovery agent
Status: proved/agent using the finite integral certificates, pending independent audit and owner check.

Over an algebraically closed field of any characteristic, a triangular quotient-minimal brick-infinite E-finite algebra with at most six simples cannot have exactly three two-sided socle lines forming a path on four endpoints. The [split central line proof](2026-11-27-141359-two-summands-at-a-split-socle-arrow-in-rank-six.md) excludes an ordinary arrow in the middle. The [radical-square reduction](2026-11-27-142552-three-socle-lines-with-a-nonsplit-central-line-in-rank-six.md) leaves two untwisted multiplication tables on six vertices. Both are brick-finite even without assuming E-finiteness.

Here are the finite data needed for this conclusion. Topologically order the vertices as s,a,b,c,d,t. A nonzero product of composable comparison maps i→h→j occurs exactly when i,h,j, in that order with repetitions allowed, lie on at least one listed path. In the first case take sad, sbcd, abt, act, sbt. In the second replace sad by sacd. Each surviving endpoint block has one chosen matrix unit. Thus these rules give a based integral algebra in each case. We use the convention Hom(P_j,P_i) has basis the path line i→j.

For a proposed ray g∈ℤ⁶ use its negative and positive coordinates for the multiplicities of the two terms of a projective presentation C_g. Choose one differential for each ray, with all entries zero or one times their respective matrix units. For any ordered pair g,h on a common proposed cone, form the integer matrix of

    Hom(P_g⁻,P_h⁻) ⊕ Hom(P_g⁺,P_h⁺) → Hom(P_g⁻,P_h⁺),
                        (a,b) ↦ d_h a − b d_g.

The certificate gives a square minor using all rows with determinant 1 or −1 for every pair, including each ray paired with itself. Empty row sets use the empty minor. These minors give integral surjectivity, hence surjectivity over every field. The cokernel computes Hom(C_g,C_h[1]) in the homotopy category; higher positive shifts vanish by the two-term condition. Thus on each proposed cone the sum of its six presentations is presilting. Its cone is contained in a two-term silting cone by Bongartz completion, even if a proposed presentation decomposes.

The finite list of proposed cones covers ℝ⁶. The verifier checks that each has an integral basis and that every codimension-one basis face has exactly two incident cones, with their omitted generators on opposite sides. Here this suffices without first assuming the face-to-face property: their union is finite and closed, and a generic segment from a point of its interior to a point of its open complement would avoid every face of codimension at least two. At its first exit it would cross the relative interior of a facet, where the incident cones cover a neighborhood. Thus a complement is impossible. A finite list of genuine silting cones therefore covers ℝ⁶. Any other maximal cone would have interior disjoint from all of them by the fan property, so there are finitely many two-term silting cones. The brick-finiteness conclusion is the [Démonet–Iyama–Jasso equivalence](https://arxiv.org/abs/1503.00285v6).

| Comparison a<c in the first factorization poset | Proposed rays | Full-dimensional bases | Ordered pairs with a unit minor |
|---|---:|---:|---:|
| Absent | 122 | 3,664 | 3,090 |
| Present | 73 | 1,876 | 1,687 |

The [characteristic-two mutation computation](../../../results/brick-semibrick-bicompact/rank-six-socle-path-mutations.md) gives the input bases. The [integral verification and output manifest](../../../results/brick-semibrick-bicompact/rank-six-socle-path-integral-fans.md) checks completeness and every determinant directly. Its conclusion uses only those checks, so the unit-minor proof of finiteness is independent of any completeness assumption on the initial search. The counts of brick isoclasses 116 and 67 were obtained over the algebraic closure of the two-element field. For the second table an [orbit-dimension argument](2026-11-27-143216-an-orbit-form-for-a-six-vertex-algebra.md) gives another characteristic-independent proof.
