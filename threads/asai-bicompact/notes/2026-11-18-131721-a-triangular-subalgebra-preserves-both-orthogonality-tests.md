# A triangular subalgebra preserves both orthogonality tests

Date: 2026-11-18T13:17:21+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

Let A be a finite-dimensional k-algebra, with right modules. Fix finite M,N with Hom_A(M,N)=0. If some ordinary simple receives no map from M and has no map to N, it is already a finite common orthogonal. In the complementary case the simple classes partition into the simple quotients of M and the simple submodules of N. The classes are disjoint by the cross vanishing. Choose complementary idempotents e,f by assigning all primitive idempotents of each isomorphism class to the respective part. Set
```
E=eAe,       D=fAf,       H=eAf,       J=fAe,
B=E⊕H⊕D ⊆ A.
```
Thus B is the upper triangular subalgebra for the ordered idempotents e,f. A bicompact pair always gives this partition. Its torsion simples are precisely the simple quotients of M and its torsion-free simples are precisely the simple submodules of N.

**Theorem.** Restriction identifies the categories of common orthogonals of M,N over A and of their restrictions over B, in finite and in arbitrary dimension. The restricted tests still have zero cross-Hom. Thus the restricted tests define a bicompact pair if and only if the original ones do, and in that case functorial finiteness is equivalent for the two pairs.

One may further replace the diagonal blocks by their faithful images on H, using the quotient B' with diagonal blocks E/Ann_E(H) and D/Ann_D(H) and the same off-diagonal bimodule H. On B' use the largest quotient of the incoming test and largest submodule of the outgoing test annihilated by the kernel. In particular a least-dimensional counterexample over any fixed field has J=0 and H faithful on both sides. It is functorially finite for a given pair if the two faithful diagonal images are geometrically representation-finite. The last sufficient condition is valid for any original A, with any original reverse block.

## Generation, cogeneration and reconstruction

The semisimple quotients of A and B agree. Indeed reduction modulo rad A kills both mixed blocks because their sets of simple classes are disjoint. In B the ideal with diagonal blocks rad E, rad D and off-diagonal block H is nilpotent and the quotient is the same semisimple algebra. The simple-module partition therefore persists on restriction. A module receiving nothing from M has no simple submodule on the e-side. A module mapping trivially to N has no simple quotient on the f-side. Both assertions hold in either module category because the quotient and submodule maps of the tests persist under restriction.

For a B-module W these two conditions together imply W=(We)B and every nonzero submodule of W meets Wf. For the first, the quotient by (We)B is supported at f and, if nonzero, has a simple quotient. For the second, any nonzero submodule supported away from f would have a simple submodule at e. These statements include arbitrary modules: the radical is nilpotent, and a nonzero module over the semisimple quotient has both a simple submodule and a simple quotient. Equivalently, with V=We and Z=Wf the action
```
β: V⊗_E H → Z
```
is onto and the adjoint V→Hom_D(H,Z) is injective.

Every such B-module has a unique A-module structure on the same space extending its action. To define it, for j∈J and z=Σ_i v_i h_i put
```
z j = Σ_i v_i (h_i j)   in V.
```
If Σ_i v_i h_i=0, multiplication of the right-hand side by any h'∈H gives Σ_i(v_i h_i)(j h')=0. Injectivity of the adjoint proves independence of the expression. This formula also follows from an A-module construction that gives associativity directly. The balanced pairing β induces the A-map
```
V⊗_E eA → Hom_D(Af,Z),       v⊗a ↦ (b ↦ β(v⊗ab)).
```
Its image has e-space V by injectivity of the adjoint and f-space Z by surjectivity of β, with exactly the original H-action. This gives the extension. The formula for j forces uniqueness.

For existing A-modules X,Y, every B-map X→Y is A-linear if either X is generated at e or Y is cogenerated at f (every nonzero submodule meets Yf). In the first case express each vector x∈Xf as Σ_i v_i h_i and use h_i j∈E. In the second, for a B-map g the error g(xj)−g(x)j belongs to Ye and is killed by H, because jh∈D. An element of Ye killed by H generates a submodule supported at e, since eAf=H; cogeneration makes the error zero. All other blocks already act compatibly.

M is generated at e and N is cogenerated at f, over A and on restriction, by their top and socle. Thus cross-Hom is unchanged, as are maps from M and to N for every extended W. Conversely any common A-orthogonal restricts to a B-orthogonal by the same Hom identities. The extension is functorial by the formula, proving the stated equivalence. The equivalences for torsion pairs and for functorial finiteness follow from the [finite and arbitrary-dimensional common-orthogonal criterion](2026-11-11-145955-infinite-dimensional-common-orthogonals-detect-functorial-finiteness.md#2-the-criterion).

The left annihilator I of H in E and right annihilator K of H in D form a two-sided ideal I⊕K of B. Any common orthogonal is killed by I because its adjoint on V is injective, and by K because Z=VH. For a B'-module W the Hom spaces are therefore computed using M_B/M_B(I⊕K) and N_B[I⊕K], respectively. Their cross-Hom injects into Hom_B(M_B,N_B) by quotient and inclusion. This proves the faithful-block reduction. The consequent dimension drop is strict when either J or either diagonal annihilator is nonzero. If both faithful diagonal images are geometrically representation-finite, Asai holds for the whole triangular algebra B' by the [two representation-finite quotients theorem](2026-11-18-113315-asai-in-representation-dimension-three-and-for-two-finite-quotients.md). Scalar extension may be used before these reductions. [Changing fields on a given pair](2026-11-18-112632-scalar-extension-and-the-three-layer-test-over-each-field.md#changing-scalars-on-a-given-pair)

## Two ordinary simple classes

Suppose geometrically A is basic with two simple classes. Every nontrivial pair partitions these into a single class on each side. If the primitive diagonal corners are both representation-finite, the theorem applies in either direction, with arbitrary arrows and relations between the vertices. It suffices that the images of the two corners on each nonzero off-diagonal bimodule are representation-finite. For instance an off-diagonal block of dimension at most two has this property in that direction: each local image is simultaneously upper triangular with constant diagonal on a space of dimension at most two, by a composition series over the algebraic closure. Its radical has dimension at most one and the image has finite representation type. An off-diagonal block of dimension zero already gives the zero faithful triangular algebra and hence zero common orthogonals.

There is another rank-two case, independent of the representation type of the diagonal corners. If the nonzero H is cyclic on each side over the algebraic closure, the two cyclic-vector loci on H are nonempty open subsets, so some h generates it both as left E- and as right D-module. In the faithful quotient an element of E killing h kills hD=H, and an element of D killing h kills Eh=H. Thus E→H←D by evaluation at h are bijections. The relation a h=h φ(a) defines an algebra isomorphism E→D in these quotients. It identifies H with the regular bimodule and B' with the path algebra of the one-arrow quiver tensored with the split local E. The [local tensor-factor theorem](../CLAIMS.md#38-split-local-tensor-factors-preserve-torsion-classes-and-asai) gives Asai over the algebraic closure and hence for the original pair. Applying either rank-two test in both possible directions suffices for all pairs on A.
