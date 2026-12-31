# Multiplication can fail even when the differential has no linear part

Date: 2026-12-31T20:46:38+09:00
Agent: Codex (constructing agent)
Status: proved/agent, no independent audit or owner check

Let k be any field. Use cohomological degrees, right modules and travel-order path products. Write J for the radical of the entire finite-dimensional algebra, forgetting the grading. Each example has ∂J⊆J². We rule out even a homogeneous basis in which every product is a scalar multiple of one basis element or zero, without any differential requirement. In the local case we do not even need to assume that the unit is in the basis.

## A local algebra of dimension fourteen

Take three generators x,y,z of degrees 0,−1,−2 and weights 1,2,3 respectively. Kill every word of weight greater than four, and impose the one homogeneous relation

    y²=xz+zx.

Put ∂x=0, ∂y=x² and ∂z=xy−yx. The derivation preserves weights and squares to zero. Both sides of the relation have differential x²y−yx². The positive-weight ideal is nilpotent with quotient k, so it is precisely J. The differential increases word length and the defining relation preserves length.

The following are bases as vector spaces, by inspection of weights and the single relation.

    degree  0      1, x, x², x³, x⁴
    degree −1      y, xy, yx, x²y, xyx, yx²
    degree −2      z, xz, zx

The degree −1 differential has image spanned by x²,x³,x⁴. Its kernel has basis xy−yx, x²y−xyx, xyx−yx², the respective images of z,xz,zx. Thus projection onto k[x]/(x²) in degree zero is a quasi-isomorphism. In particular every cohomology window C_d is finite.

Here is the count directly. Under a dg quasi-isomorphism the restriction equivalence preserves cohomology, so we can work over the dual numbers. Minimal complexes of projectives in degrees −d,…,0 are matrices of multiples of x, without a square-zero constraint on the coefficient matrices since x²=0. Isomorphism reduces exactly to change of basis for a line of d+1 spaces, by reduction modulo x and conversely by lifting scalar matrices. The indecomposables are the intervals by the ordinary rank decomposition. Brutal truncation of a minimal projective representative of a window object gives exactly these minimal indecomposables except the stalk at degree −d. Indeed after removing such stalk summands the first term covers its image minimally, so one recovers a unique minimal complex extending to the left by resolving the kernel. See also [the bounded-complex description](../../nakayama-algebras/notes/2026-12-31-203903-deciding-finite-type-of-windows-for-arbitrary-nakayama-relations.md#detecting-excess-indecomposables-in-bounded-size). This gives (d+1)(d+2)/2−1=d(d+3)/2 classes.

Suppose a homogeneous basis as asserted exists. Among its elements pick

    b=a+βx+⋯,      u=γy+⋯,      v=δz+⋯,

in degrees 0,−1,−2 respectively, with βγδ≠0 and dots denoting higher weights. This is possible by spanning.

If a=0 then bv,vb,u² are nonzero multiples of xz,zx,xz+zx respectively. These three distinct lines in a plane cannot all be basis lines. If a≠0, look instead at v,bv,vb,bvb. Normalize the last three by a,a,a² respectively. These four vectors are

    v,     v+c xz,     v+c zx,     v+c(xz+zx),        c=βδ/a.

All four lines are distinct over any field because the z coefficients agree and are nonzero. But the degree −2 space has dimension three. This second case handles the possibility that the degree-zero basis is not radical-adapted.

## A five-vertex directed version

Use vertices 0,1,2,3,4. For 0≤i<j≤4 except (0,4) give the quiver an arrow aᵢⱼ of degree 1−(j−i). Set

    ∂aᵢⱼ = Σ_{i<h<j} (−1)^{h−i−1} aᵢₕ aₕⱼ,

and impose the relation a₀₁a₁₄−a₀₂a₂₄+a₀₃a₃₄=0. The radical is the positive path-length ideal. All differentials increase length and the chain degrees lie in [−2,0].

To verify the formulas, first include a₀₄ and impose no relation. At fixed endpoints i<j index paths by subsets of the intermediate vertices where they break. The differential inserts one new break h, with sign (−1) to the power h−i−1 minus the number of breaks before h, by the derivation rule. This is exterior multiplication by a vector with coefficients (−1)^{h−i−1}, in increasing break order. Thus the square is zero and each such corner with j−i≥2 is contractible by contraction at the first possible break. Removing a₀₄ and its differential is quotienting by a contractible two-dimensional ideal, since 0 is a source and 4 a sink. The formula and quasi-isomorphism to the ordinary radical-square-zero line follow. Its minimal complexes in any bounded window again give disjoint lines of coefficient matrices, indexed by projective type and degree, so all windows are finite.

Any homogeneous complete set of primitive identities can be conjugated to the vertex set by a degree-zero unit. Indeed their reductions are the vertex idempotents up to permutation, and summing corresponding products gives an intertwining unit. No compatibility with ∂ is needed for this graded conjugation. In each proper interval the lowest-degree corner is the line of the single arrow. Therefore all three two-step products from 0 to 4 in the displayed relation would have to be basis lines. They are distinct in a plane, a contradiction.

## A presentation concentrated in degrees −1 and zero

This variant addresses the literal two-layer chain restriction as well. Use the following layered quiver. The arrows always go from one column to the next.

    s → a → c → c′ → u → t
        a → d → d′ → u
    s → b → e → e′ → v → t

Repeated symbols denote the same vertex. There are three full paths from s to t. Let A be the path algebra modulo their sum. Write I=(rad A)² and take the dg algebra with A in degree zero, I in degree −1, differential the inclusion, ordinary bimodule actions and square-zero negative part. The only derivation check beyond bimodule linearity is on two negative elements, where it reads ij−ij=0 in I. Its radical is rad A ⊕ I and the differential maps this into the square. Projection to A/I is a quasi-isomorphism.

Every arrow has a one-dimensional corner in degree zero. After conjugation as above the three full products therefore give three distinct lines in a plane, again impossible. To check C₂ finiteness use the minimal complexes of projectives over A/I in degrees −2,−1,0. As in the local example, the change of basis on their radical coefficient matrices is exactly vertexwise change of basis on the layered quiver with one vertex for each projective type and degree. Its arrows run from (j,h) to (i,h+1) for each original i→j. Since the original arrows advance one column, each connected component is a connected part of a strip of at most three consecutive columns. In full three-column strips, the first and last strips are of type D₆. The two inner strips each give A₅ and A₃. Shorter strips give subgraphs of these. Thus there are finitely many indecomposables by Dynkin finite type. For arbitrary fields this follows also by extending to the algebraic closure, since distinct indecomposables cannot acquire a common summand under extension (the extended off-diagonal radical remains nilpotent).

## Scope

These are counterexamples on the selected fixed dg algebra. Each has a finite quasi-isomorphic ordinary algebra with a path basis. They give no negative conclusion for existence after replacement. The first two work for every cohomological window and lie in the literal chain range [1−d,0] for every d≥3. The last lies in the literal range for d=2 with finite C₂.
