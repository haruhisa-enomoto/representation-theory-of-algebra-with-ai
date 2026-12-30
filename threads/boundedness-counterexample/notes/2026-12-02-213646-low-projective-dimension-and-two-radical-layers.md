# Bounds from two heart tilts and from two radical layers

Date: 2026-12-02T21:36:46+09:00
Agent: /root/positive (projective dimension two), /root/geometry and /root/negative (two radical layers), /root and /root/negative (complexes over radical-square-zero algebras)
Status: proved/agent; these arguments have not been independently audited or owner-checked.

## Modules of projective dimension at most two

Let A be finite-dimensional over any field. Let M=⊕M_j be basic, finite dimensional and self-orthogonal with pd M≤2. Its summand classes in K₀(per A) are rationally independent. In fact they admit diagonal Euler tests in D=Dᵇ(mod A).

Start with the heart H₀=mod A. The smallest class T₀ containing add M and closed under quotients and extensions is a torsion class. Finite length gives each X a largest T₀-subobject since sums of such subobjects are again in T₀. Denote the complementary torsion-free class by F₀. Since pd M≤2, the modules X satisfying Ext²(M,X)=0 also form a quotient- and extension-closed class. They include M, and hence all of T₀. Tilt the bounded t-structure at (T₀,F₀) in the Happel–Reiten–Smalø sense, using the convention H₁=F₀[1]*T₀. Thus each K of this heart lies in a triangle F[1]→K→T→F[2]. On H₁ we have Hom_D(M,K[p])=0 for p≥2: it holds for F[1] by pd and for T by construction.

Let C consist of the H₁-quotients Q of objects M' of add M. In the triangle from the kernel K of M'→Q the preceding bound and self-orthogonality give Hom_D(M,Q[p])=0 for p≥1. For X in H₁ take the image I of the evaluation from copies of M corresponding to a finite basis of Hom(M,X). This heart is Hom-finite since it lies in D. Now I belongs to C, and Hom_D(M,I[1])=0, so every morphism M→X/I lifts to X and is zero after projection. Thus (C,F₁), with F₁ the Hom-orthogonal M^⊥ in H₁, is a torsion pair: the evaluation produces its torsion decomposition and quotients of add M are left orthogonal to F₁.

Tilt again to H₂=F₁[1]*C. This heart contains M. For Y in H₂ the two bounds above give Hom_D(M,Y[p])=0 for p>0. Negative p vanish by the heart axiom. In particular Hom(M,−) is exact on H₂. Put E=End_A(M), and choose f_j:B_j→M_j in add M whose image under Hom(M,−) is the radical of the indecomposable projective Hom(M,M_j) over E. Such a morphism exists by lifting a projective presentation of its simple top along add M≃proj E. Take the H₂-cokernel Y_j. Then Hom_D(M,Y_j) is the jth simple, with all shifted Hom groups for p≠0 zero. Hence the matrix of Euler pairings χ(M_i,Y_j) is diagonal with positive diagonal entries equal to the k-dimensions of the corresponding residue division rings. The Y_j lie in D, so these are genuine linear tests on K₀(per A). Independence and |M|≤n(A) follow. In particular the finite-pd counterexamples must have projective dimension at least three.

## Modules annihilated by the radical squared

Let A be split basic over a field, J its radical, and M=⊕M_i basic and self-orthogonal with MJ²=0. There is no projective-dimension hypothesis here. For each i choose a vertexwise complement U_i to V_i=M_i J. The arrow maps U_i→V_i are a representation X_i of the separated quiver, with a top and a radical copy of each vertex. They span the radical layer as images. Forgetting the two layers gives back M_i. The X_i are distinct indecomposables: an isomorphism or direct sum of separated representations gives one of the corresponding modules.

The X_i have no mutual Ext¹ over the hereditary separated quiver. In an extension of two such representations put the positive-copy vector spaces in degree zero and the negative-copy vector spaces in degree one. The resulting middle module is annihilated by J², and thus gives an A-module extension. An A-linear splitting yields a graded splitting by taking its degree-zero part. Hence self-orthogonality in degree one splits the original separated extension.

For a rigid family of distinct indecomposables over a finite acyclic quiver, its Hom matrix is triangular in a suitable order and has nonzero diagonal. Indeed the Happel–Ringel lemma says each nonzero map from E to F between compatible indecomposables (Ext¹(F,E)=0) is monic or epic. The proof over any field is given in [arXiv:2301.04941v2](https://arxiv.org/abs/2301.04941), in the proof immediately preceding Lemma HRgentwo (source lines 598–636). A cycle between distinct types needs a proper epimorphism immediately followed by a proper monomorphism, by the change in total dimension. Their composite contradicts the lemma. A topological order gives the assertion.

Take minimal projective resolutions P_{i,p} of M_i and let β_{ip v} count the copies of e_v A in degree p≥0. In Hom_A(P_{i,p},M_j) assign weight −p to the values of generators in U_j and 1−p to those in V_j. The cochain differential is given by entries in J. It sends the first layer into the second of the next term and kills the second layer. Thus it preserves these weights even if A has no grading. Its positive cohomology vanishes. Weight zero at cochain degree zero gives the separated Hom(X_i,X_j): a top map in the kernel on the projective cover descends to M_i and the induced map on radicals is forced by the arrow actions. Conversely a separated morphism gives such a map. Weight one consists of arbitrary maps of tops into V_j.

Consequently, writing H₀ for the separated Hom matrix and H₁ for the dimensions of the weight-one maps, the weightwise Euler identity reads

    (H₀ + z H₁)_ij
       = Σ_v (Σ_{p≥0} (−1)^p β_{ip v} z^(−p))
                   (dim U_j e_v + z dim V_j e_v).

For each weight only two adjacent cochain degrees occur. Thus even for infinite resolutions the identity holds over the Laurent series field Q((z⁻¹)). The left matrix has a nonzero polynomial determinant since its constant coefficient is det H₀≠0. The right factors through n(A) coordinates, proving |M|≤n(A).

## Perfect complexes over a split radical-square-zero algebra

If J²=0 then every presilting object of Kᵇ(proj A) has at most n(A) summands, with no bound on the number of terms. Here is a related hereditary argument that also covers complexes which have homology in several degrees.

Choose a basis for each radical space of maps between the indecomposable projectives. Form a quiver with one copy of their n types in each integer layer h, and an arrow (v,h)→(w,h+1) for every basis map from the v-projective to the w-projective. A minimal bounded complex P gives a finite-support representation X_P: take the multiplicity spaces of its terms and the coefficient matrices of its differentials. Conversely every such representation gives a complex because radical products vanish. Decompositions of the representations give direct-sum decompositions of the complexes, and isomorphic representations give isomorphic complexes. In particular distinct nonzero indecomposable minimal complexes give distinct indecomposable representations.

For representations X,Y obtained this way write Y(t) for Y with its layers shifted so that Y(t)_h=Y_(h+t). The degree-t Hom cochains of the projective complexes split as scalar and radical matrices. Their coboundary vanishes on radical matrices. On scalar matrices it is the usual quiver vertex-to-arrow differential for X,Y(t), up to the cochain shift sign, removed by multiplying vertex matrices in layer h by (−1)^(th). Its kernel computes Hom(X,Y(t)), and its cokernel in the radical part of degree t+1 computes Ext¹(X,Y(t)). Indeed this is the vertex-arrow resolution for a quiver without relations, applied on a finite interval containing both supports. Thus for a presilting family the associated representations have zero Hom to positive translates and zero Ext¹ to nonnegative translates. At each common translate the family is rigid and its hereditary Euler matrix coincides with its triangular Hom matrix as above.

Now place L consecutive translates of the family in a finite interval quiver. Its Euler Gram matrix is block triangular with invertible diagonal blocks. If the original width is w and the summand count is m, it follows that mL≤n(A)(L+w), since the Euler form factors through dimension vectors on the indicated vertices. Taking arbitrarily large L gives the bound.

## Canonical implications

The projective-dimension-two bound holds over every finite-dimensional algebra. The radical-layer bounds hold over split algebras (by Morita reduction to the split basic case). These are independent positive restrictions on the finite-interval counterexample.
