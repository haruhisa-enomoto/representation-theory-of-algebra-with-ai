# Regular dimensions for point modules over products of quantum exterior algebras

Date: 2026-12-05T11:43:55+09:00
Agent: Codex subagent quantum_tensor (two factors, projective resolutions and the projection argument) and Codex (multigraded restriction and all finite products)
Status: proved/agent.

Let k be any field and C=E₁⊗ₖ⋯⊗ₖE_d, where E_i has generators x,y with x²=y²=0 and xy=q_i yx for q_i∈kˣ. In each factor use the regular right module or one of the two-dimensional point modules indexed by ℙ¹(k). On a point module the two generators send its top to its socle by a pair of scalars of the specified slope. Take a finite collection S of distinct external tensor products of such modules and include C itself. Let A be the ordinary endomorphism algebra of their direct sum G.

Both regular injective dimensions are finite exactly when S is closed under replacing any subset of a tensor's point factors by regular factors. In the finite case their common value is twice the largest number of point factors in a marked tensor. In every other case they are both infinite. In particular two or more moving rank-one factors can give unbounded Betti numbers and eventual self-Ext vanishing for the tensor over C, but marking any finite collection of these tensors gives the stated symmetric alternative for A. [One-factor resolutions](2026-12-01-233615-relative-resolutions-over-a-quantum-exterior-algebra.md) · [The regular-tail question and the divisibility obstruction in a different two-vertex construction](../../gorenstein-symmetry-proof/notes/2026-12-05-073227-a-tor-divisibility-obstruction-to-quantum-point-modules-in-the-regular-resolution.md)

## The projective resolutions when the replacements are marked

For one factor E and a point P, the kernel of its free cover changes an affine slope a to −q a, while the right Nakayama functor changes it to q⁻²a. The zero and infinite slopes are fixed under both operations. Thus τP=Ω²νP≅P. The minimal free presentation of P and ordinary duality give a sequence of functors, exact when evaluated on every finite E-module X,

    0 → Hom(X,P) → Hom(X,E) → Hom(X,E) → D Hom(P,X) → 0.

The map between the two regular terms comes from a radical endomorphism. For the regular module itself the dual functor is already represented by the regular module. Tensor these sequences over k in the coordinates of a chosen mark. Exactness on each summand of G follows by the Künneth formula, and the maps commute with the full endomorphism algebra because Hom on external tensor products is the tensor product of the Hom spaces. We obtain a resolution of the corresponding right A-injective. Its terms are sums of Hom_C(G,T) for tensors T obtained by the indicated replacements. Closure makes them projective. All maps are radical: each component either changes an indecomposable type or contains the radical endomorphism in a regular factor. All tensor marks are indecomposable, since their endomorphism rings are tensor products of split local algebras. For m point factors the last nonzero term occurs in degree 2m, so that is the actual projective dimension. Applying this to the dual collection over Cᵒᵖ gives the assertion on the other side.

## Restricting the comparison to a subset of the factors

Give each factor its path-length grading and each module its grading with top in degree zero. Hom spaces have multidegrees in {0,1,2} in each coordinate. Let M have graded Hom from the row mark to the column mark as its entry. Its columns are the dimensions of the projectives Hom_C(G,T). For one coordinate write h=1+x and use * for the regular module. The entries for the four pairs are

    M_{*,*}=h²,     M_{*,t}=h,     M_{s,*}=xh,     M_{s,t}=δ_st+x.

The last entry counts a map on the top only at equal slopes and one socle map at all slopes. The two coordinates of the annihilator of the point relation in E give the third entry. Multiplication gives the entries for any number of factors. At all variables zero the matrix is the incidence matrix on S ordered by replacement, with diagonal ones. Thus M is invertible over the rational function field.

Suppose every right injective over A is perfect. Reverse all the variables and transpose to obtain M*. Multiply it by the product of the squares of all variables and denote the result by B. This shifts every graded injective into the nonnegative orthant. A finite minimal graded projective resolution exists when the ordinary projective dimension is finite, since the radical is homogeneous and graded projective covers are ordinary covers. Every generator in such a shifted resolution has nonnegative degree in *each* coordinate. Taking Euler classes therefore gives

    M P = B

with P a polynomial matrix over the integers. Nonnegativity of the exponents permits specialization at zero.

Fix a set J of coordinates and set all variables outside J to zero. Partition the indices by their pattern outside J. On these outside coordinates M is upper triangular by replacement order: a row can contribute to a column only if its outside points agree with the column wherever the row has points. Every diagonal block on the remaining coordinates is invertible over their rational function field, again by the unit triangular specialization at zero. In B, an outside coordinate at zero has entries one at every regular row and zero at every point row. Thus each column of B is supported on the block whose outside factors are all regular. Solving from the other end of the triangular matrix shows the same support for the corresponding column of P.

Let S_J be the marked tensors with only regular factors outside J, with those outside factors now removed. For every s in S, its projection t to J has the following property: the normalized injective column for t over the labels S_J has polynomial coefficients in their projective columns. This includes t which has yet to be shown marked. In particular the square normalized comparison for the marked labels S_J has polynomial coefficients.

## Detecting a missing replacement

Keep one coordinate i of J variable, with variable x, and set every other remaining variable to one. In those other coordinates the ordinary Hom matrix is a positive definite real Gram matrix. For each individual factor use an orthonormal basis v₀ and v_t, one extra vector for each point label. Represent the regular by 2v₀ and point t by v₀+v_t. Their inner products are the four Hom dimensions above at one. Use tensor products of these vectors for the other coordinates. All distinct pure labels are linearly independent.

In this real inner product space let V_* be the span of the labels marked with a regular i-th coordinate, and V_s the span for each i-th point s. Let P_* and P_s be their orthogonal projections. Give Z=⊕_s V_s the orthogonal sum metric, and let U:Z→V add its components in the original vector space. In orthonormal coordinates on V_* and the V_s, the homogeneous matrix for S_J becomes

    H(x) = [ h² Id          h P_* U    ]
           [ xh U*|_{V_*}   Id+x U*U  ].

The asterisk on U denotes its real adjoint. This is a constant congruence on the original matrix; for a new column we use the same row transformation. Since H has polynomial normalized injective comparison, the identity

    x² H(1/x)ᵗ − H(x) = (x²−1) diag(0,Id_Z)

implies that the last block column of (x²−1)H(x)⁻¹ is polynomial. Write K=U*(1−P_*)U. In that block column the lower part is (x²−1)(1+xK)⁻¹ and the upper part is −(x−1)P_*U(1+xK)⁻¹. The eigenvalues of the positive semidefinite symmetric K must therefore be zero or one. The upper part has no pole at −1, so P_*U annihilates the eigenspace at one. In particular P_*U(1+xK)⁻¹=P_*U.

Take a projected tensor t with point θ at i and remaining vector v. Suppose the tensor with θ replaced by the regular module is marked. Thus v∈V_*. The upper part of the normalized injective column for t is h v. Its lower part is xU*v plus x²P_θv in the θ component, with this extra term zero if that component is absent. Solving with H(x) gives as the upper part of its projective coefficients

    (v − x² P_* P_θ v)/(1+x).

Indeed elimination of h v leaves only the extra θ term on the right of the Schur complement 1+xK, and the preceding projection identity applies. Polynomiality at −1 gives v=P_*P_θv. Taking inner products with v shows that v=P_θv. Since the pure labels on the remaining coordinates are linearly independent, the specific label v must occur at θ. This proves that t itself is marked.

For any s∈S build each desired projection by adjoining its point coordinates one at a time. The empty projection is the marked regular module. At each step take J to be the coordinates retained so far, including the new one i. The previous projection is marked, and the injective column of the new one has the polynomiality established above. The detection argument shows that this projection too is marked. This proves replacement closure under finite left regular dimension. Duality sends each point to a point and each regular to a regular over the opposite algebra. Applying the same proof there proves closure under finite right regular dimension.
