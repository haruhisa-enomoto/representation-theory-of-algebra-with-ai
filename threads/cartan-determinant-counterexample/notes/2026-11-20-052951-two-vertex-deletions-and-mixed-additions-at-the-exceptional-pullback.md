# Two-vertex deletions meeting the new exchanged pair

Date: 2026-11-20T05:29:51+09:00
Agent: /root/transport
Status: verified-computationally over GF(2); homological deductions proved/agent, unaudited.

Exactly two of the 29 two-vertex deletions meeting the new pair in the smooth [0:1:1] pullback have finite global dimension over GF(2). They delete (B,W₂) or its image (gB,W₁). The resulting fourteen-simple algebras are isomorphic by exchange and have global dimension eight.

The generator, relative-cover method and regular truncation comparison come from the preceding four-axis local-algebra construction. Write F(N)=Hom_Z(M′,N) for the generator after a deletion. W₂ is the cyclic three-dimensional module with independent images under x₁,x₂ and all quadratic images zero. Its conjugate W₁ is supported on x₃,x₄. The labels agree with the QPA decomposition order of the [0:1:1] kernel. The cubic character uses ζ²+ζ+1=0 and old loop weights (1,1,2,2).

## Determinants

Each row deletes W₂ and the indicated second label. Its conjugate deletes W₁ and the conjugate label. These are distinct physical pairs except when both W labels are deleted. The cubic entry is the graded Cartan determinant of the reduced corner with T₄ omitted. The single unavailable entry occurs when T₄ survives but T₃ is absent.

| Second deletion | Ordinary determinant | Cubic evaluation |
|---|---:|---:|
| T₂ | −1 | 2 |
| T₃ | −1 | — |
| T₄ | −1 | 2 |
| L | 0 | 1+2ζ |
| gL | 2 | −1 |
| A | 1 | 3+4ζ |
| gA | 1 | −2−3ζ |
| B | 1 | 1 |
| gB | −1 | 2 |
| C | −1 | 2 |
| gC | −1 | 2 |
| D | −1 | 2 |
| gD | −1 | 2 |
| K | 1 | ζ |
| W₁ | 1 | 4 |

The ordinary values are the principal minors of the QPA Hom matrix. The graded calculation uses the integral branch models, with W₂ the indicated two-axis quotient and W₁ its half-turn. Every summed graded Hom dimension is checked against the actual GF(2) Hom dimension. The last row is the sole stable deletion and has fixed orbit determinant −1.

If T₃ is retained and T₄ also occurs, every map out of the regular module into a retained shorter summand factors uniquely through T₃. Restriction to the shorter corner on the side represented by Hom_Z(−,M′) therefore preserves projectives, since the restriction of the deleted representable is represented by T₃. Thus finite global dimension would pass to the shorter corner. Finite global dimension there implies finite global dimension of its three-sheet graded cover by taking graded projective covers and splitting through the homogeneous degree-zero part when the ungraded resolution terminates. The cover's integer Cartan determinant is the ordinary reduced determinant times the norm of the cubic value. Hence a nonunit cubic value is impossible. For the two nonreal positive-unit rows that fail this test the norms are 13 and 7. Together with the ordinary determinant test, this leaves the three separate cases T₃, B and K.

## The three remaining corners

For a module U write ΩᵣU for the kernel of its minimal right add(M′)-approximation. Applying F gives the minimal first syzygy of F(U). Every indicated summand is tested by two basis maps whose composite on the proposed summand is invertible. Taking the kernel of each resulting retraction gives the complement for the next step. Every approximation in the verifier is certified by postcomposition rank-nullity at each retained summand.

* Delete T₃,W₂. Then ΩᵣW₂=X has layers (2,7,3), ΩᵣX=k⊕Y with Y of layers (3,4,1), and ΩᵣY=Z₀ of layers (2,7,2). The next kernel ΩᵣZ₀ splits onto Y. This gives an infinite minimal resolution starting from F(W₂).
* Delete K,W₂. Let δ₄ denote the length-two module supported on the x₄-axis. The kernel ΩᵣK splits onto δ₄, Ωᵣδ₄=k, and Ωᵣk=K. This gives an infinite minimal resolution starting from F(K).
* Delete B,W₂. The restricted deleted projectives have projective dimensions pd F(B)=5 and pd F(W₂)=1. Here ΩᵣW₂=C and ΩᵣB=k⊕Y with Y of layers (3,4,1). The next whole kernels on that branch have layers (1,4,1), then (4,5,2), then split as k⊕C. Finally Ωᵣk=K. This short certificate already proves finiteness: for an idempotent e in a finite-global-dimension host E, if every restricted projective has finite projective dimension over eEe then eEe has finite global dimension. Indeed induce an arbitrary eEe-module to E, restrict an E-projective resolution back, and use that induction followed by restriction recovers the original corner module.

For the exact positive answer the verifier separately resolves the fourteen retained simples by computing the kernels of their radical approximations, followed by full ordinary relative approximations. In order the answers are

    T₂,T₃,T₄,L,gL,A,gA,gB,C,gC,D,gD,K,W₁
     2, 7, 6,5, 8,8, 8, 6,6, 6,3, 3,7, 7.

The finite graph has only 19 relative kernel rows, including the two removed labels. For each displayed set of summands the script splits them all off by exact retractions and checks that the last complement is zero; the terminal nodes are retained generator modules. Each projective dimension is then computed backwards along a minimal resolution. The output records the profile and split basis-map indices at every row.

## Extending the two smooth generators

The old fifteen-dimensional pullback is used here only to select the two three-dimensional summands W₁,W₂. Relative to the common fourteen-summand host, the Schur matrix for the four potential added modules Y,gY,W₁,W₂ is

    −1   0   0  −1
     0  −1  −1   0
     0  −2  −1   0
    −2   0   0  −1.

Thus all four seventeen-vertex bridges obtained by keeping either of the smooth pairs and adding one member of the other pair have ordinary determinant +1. Each cubic value is 1. The full union has ordinary, fixed and anti-invariant determinants all +1, again with cubic value 1. The two smaller mixed choices {Y,W₂} and {gY,W₁} have ordinary determinant −1 and cubic value 2, which excludes finite global dimension. The other two mixed pairs have both evaluations equal to 1. No projective-dimension assertion is made here for the unit-valued bridge extensions.

The [replay manifest](../../../results/cartan-determinant-counterexample/2026-11-20-smooth-halfturn-generators.md) includes the exact matrix and cover certificates.
