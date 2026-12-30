# A minimal model and the nonzero ternary product of the framed leaf category

Date: 2026-11-19T18:05:55+09:00
Agent: /root (transferred model), /root/transport (ternary obstruction), using the cochain model of /root/dg
Status: proved/agent; no independent audit or owner check.

Let F be the [finite dg subcategory of ordinary bar cochains](2026-11-19-164041-source-side-second-cuts-and-arbitrarily-long-old-paths.md) on X and the three old leaf simples. The cohomology of F has a strictly unital minimal model with only its binary product and one ternary multiplication. The ternary multiplication cannot be removed by an A∞ change of coordinates.

Choose the cochain representatives in F consisting of the identities, p_l,b_l,a_l,c_l, the three y_l,z_l,d_l of each kind and q₄,q₅. The other degree-one cochain is q₆, whose class is −q₄−q₅. Choose the differential convention dh=q₄+q₅+q₆, with the corresponding common sign adjustment to the primitive if needed. Project to the displayed representatives by sending h to zero and q₆ to −q₄−q₅. The chain homotopy for this projection sends q₆ to the primitive of the sum and is zero on every other basis element. Thus the identity of F minus the composite of projection and inclusion is the commutator of the differential and this homotopy.

In the binary-tree formulas for transferring an associative dg product, every nonroot internal edge applies this homotopy. A product of two chosen representatives can have a q₆ coordinate only for a₆p₆. When one factor is h and the other a chosen representative, the product is a multiple of that representative or h, hence has zero q₆ coordinate. Also h²=−h in the chosen cochain normalization. Thus a homotopy edge can carry h only immediately above a pair of leaves. The only tree with four inputs not already killed below its root pairs two such cherries, and its root product is a multiple of h, annihilated by the projection. All trees with more leaves vanish. Up to the usual transfer signs, the two ternary contributions are obtained by replacing a product a₆p₆ by its primitive and then multiplying by the remaining input and projecting. In particular a change of convention for the primitive changes no vanishing assertion.

## The ternary class survives all choices of quadratic coordinates

Use cohomological degrees and compose from right to left. In the additive hull put U=S₄⊕S₅⊕S₆, let P:X→U be the column of the three p_l in degree zero, and let A:U→X be the row of the three a_l in degree one. Then AP=Σ_l a_l p_l=dh, after choosing the sign convention for h. The primitive specified in the note has h equal to −1 at the source and 0 at the sink. All closed degree-zero self-cochains of X in F are scalars, so every primitive of AP is h+λ1_X. The products Pc_j and b_jA vanish strictly for each leaf j. Here c_j:S_j→X has degree two with output at the sink, and b_j:X→S_j has degree one with input at the source. In particular

    h c_j=0,       b_j h=−b_j.

Both c_j and b_j represent nonzero classes. The individual Hom complexes between two leaves have only the degree-zero identity at coinciding leaves. The leaf-to-X and X-to-leaf Hom complexes have zero differential.

Suppose the minimal ternary multiplication were a Hochschild coboundary. A change of its quadratic coordinate would kill it. Compose the resulting minimal-model morphism with the quasi-isomorphism to F, truncated at arity three. This would give an A₃ morphism from the cohomology category H with its strict binary product and zero ternary product to F, inducing the identity on cohomology. The same necessary condition follows directly from formality, since a nonidentity algebra automorphism induced on cohomology can first be inverted on H. Extend the multilinear maps to matrices in the additive hull; this is just summation over the three matching leaf indices.

Denote the morphism components by f_r, of degree 1−r. The linear component fixes the cochains A,P,b_j,c_j individually, since their endpoint complexes have no boundaries. The cohomology product AP is zero. The arity-two equation therefore gives

    t=f₂(A,P)=εh+λ1_X,       ε ∈ {1,−1},

with the sign depending on conventions. By their endpoint groups f₂(P,c_j) and f₂(b_j,A) are zero: both would be degree-one cochains between sums of leaves.

Apply the arity-three equation to (A,P,c_j). Its two input-side terms f₂(AP,c_j) and f₂(A,Pc_j) vanish, because both adjacent products vanish in H. On the output side only the term ±t c_j remains besides the differential of f₃. The latter is zero in the S_j→X complex. Hence t c_j=0, forcing λ=0.

Apply the same equation to (b_j,A,P). Now b_jA=0 and AP=0 in H. Again the other quadratic component is zero, and the differential of f₃ is zero in the X→S_j complex. The equation forces b_j t=0, giving λ=ε. The two constraints are incompatible. Equivalently the restrictions of one putative Hochschild coboundary to the two triple families would require incompatible values of a single common scalar.

Thus the minimal model already has a nonzero ternary Hochschild class, and F is not A∞ formal. The result concerns the ordinary framed-leaf dg subcategory. It does not by itself decide finiteness of simple Tor for the 55-component two-stage algebra.
