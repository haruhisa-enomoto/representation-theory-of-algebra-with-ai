# Removing a rectangular coefficient ideal with a two-vertex source

Date: 2026-11-18T15:45:42+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

Let R⊆End_k(E) act on a finite space, and take R-submodules B⊆L⊆E. Suppose R contains all the operators in I=Hom_k(E/L,B), included by the quotient and the inclusion. Then I is a two-sided ideal with I²=0. Write R'=R/I. The two modules L and E/B and the natural map c:L→E/B are defined over R'.

**Theorem.** For each finite cross-orthogonal scalar test on E, existence of a common orthogonal is equivalent in finite dimension, and separately in arbitrary dimension, to ordinary common orthogonality for an explicit finite cross-orthogonal pair on a triangular algebra. Its upstream algebra is the path algebra of 1→2, its downstream algebra is R' in left-module conventions, and the connecting functor on the two indecomposable upstream projectives is c:L→E/B. In particular Asai on this triangular algebra implies finite detection for E. The statement allows arbitrary test sizes, arbitrary fields and geometric choices of the indicated submodules for the every-field consequence.

There is also an arithmetic sufficient condition. Uniform arithmetic openness of the invariant Grassmannians of all powers of the R'-module L⊕(E/B) implies the same for E, hence finite detection. For three radical layers with full action from the top to the bottom by the second radical, the resulting module has radical square zero. Its two adjacent-layer representations on the separated radical quiver can be used with the hereditary submodule criteria below. For instance a Dynkin or Euclidean separated quiver suffices for any layer dimensions.

## A flag that preserves the two Hom tests

For K⊆E⊗V invariant define two subspaces of V. Let F_min(K) be the multiplicity support of its projection in (E/L)⊗V, namely the span of all contractions there by (E/L)*. Let F_max(K)={v:B⊗v⊆K}. Applying every rank-one map in I gives F_min(K)⊆F_max(K). Both assignments are functorial for scalar maps carrying K into another configuration K'. These definitions and inclusions also hold for arbitrary vector spaces V.

Choose any F between the two subspaces. Then

    B⊗F ⊆ K ⊆ (E⊗F)+(L⊗V).

Pass to the quotient H(F↪V)=((E⊗F)+(L⊗V))/(B⊗F), on which I acts by zero. The image of K is an R'-submodule. Conversely every such submodule lifts to an R-invariant K satisfying the bounds. For a splitting V=F⊕D the quotient is (E/B)⊗F ⊕ L⊗D. A scalar map preserving F has an upper triangular matrix with blocks f:F→F', g:D→D' and h:D→F'. On the quotient these blocks become 1⊗f, 1⊗g and c⊗h. Preservation of the quotient submodule is equivalent to preservation of the original K.

Equip the incoming test M with F_min(M) and the outgoing test N with F_max(N). For any intermediate choice of F on a prospective witness, *every* scalar map from M preserving the configuration automatically preserves the flags, and so does every scalar map to N. Indeed F_min(M) maps into F_min(K)⊆F, and F maps into F_max(N). Thus retaining just the maps of flagged objects leaves both Hom spaces and the cross Hom unchanged. This asymmetric choice at the two tests is needed when the witness has more than one possible flag.

## An ordinary triangular algebra

For an arbitrary representation S=(V₁→V₂) of the upstream arrow, with structure map u, set

    H(S) = ((E/B)⊗V₁ ⊕ L⊗V₂) / im(l⊗v ↦ (c(l)⊗v,−l⊗u(v))).

This is a tensor functor from upstream modules to downstream R'-modules. For example it is tensor with the right module of the arrow algebra having components E/B at 1 and L at 2 and right-arrow map c from the latter to the former, with the commuting left R'-action. The triangular algebra has modules (S,Y,m:H(S)→Y), with morphisms given by the commuting square on the attachment. These triples describe left modules and work in arbitrary dimension. For an injective upstream arrow u:F↪V the tensor formula agrees with the preceding quotient: use the natural maps from E⊗F and L⊗V and their common L⊗F. For a flagged test use this S and the quotient attachment by its R'-submodule.

To the incoming flagged test append the triple (S₁,H(S₁),id), with S₁=(k→0). Maps from it to any triple are exactly upstream maps from S₁, by the identity attachment. Their vanishing means ker u=0. To the outgoing flagged test append the old injective cogenerator with zero upstream part. Vanishing of maps to it means the attachment is surjective, in arbitrary dimension as well, since D_k(R') is a cogenerator. The two enlarged tests are cross-orthogonal. The first additional test has no map to the flagged outgoing test because its upstream arrow is injective. Both incoming attachments are surjective, so neither maps to the old cogenerator.

For any ordinary common orthogonal the upstream arrow is therefore an injection, its attachment is a quotient, and a nonzero triple has nonzero V₂. The previous construction lifts its kernel to a configuration on E of the same multiplicity dim V₂. Conversely any scalar witness and any intermediate flag produce an ordinary witness. Finite-dimensional objects correspond in both constructions since E,L,R' are finite. This proves both existence equivalences, without specialization. For geometric data a scalar witness over a finite extension descends by restriction, and an arbitrary-dimensional scalar witness persists on extension. [The every-field scalar criterion](2026-11-18-122746-two-orthogonal-submodules-of-tensor-powers-test-full-asai.md#two-scalar-map-tests)

## Invariant Grassmannians of powers

Spread the finite submodules, the full space of operators and the quotient action, retaining their ranks on one localization. For a geometric K in a finite multiplicity space take any intermediate F and a complement D. Fix their dimensions and choose their frames. The remaining datum is precisely a submodule of (E/B)⊗F ⊕ L⊗D, with no incidence conditions on it. Taking its inverse image in (E⊗F)+(L⊗V) gives the family of desired configurations. The dimension of the inverse image is the dimension of that submodule plus dim B dim F. Thus with the two finite dimensions fixed this construction is a morphism of the parameter spaces.

Uniform openness for powers of L⊕(E/B) gives it for mixed powers of the two summands. Embed the mixed ambient module as a direct summand of such a power. Near any point of its submodule Grassmannian, considered as a point in the larger one, projection to the mixed summand is injective on the tautological subspace on an open neighbourhood. It defines a morphism there to the mixed Grassmannian hitting the original point, also after every base change. These neighbourhoods suffice for universal openness. Combining this with the frames above covers all geometric submodules of powers of E, uniformly after the one localization. [Mixed powers and the scalar arithmetic argument](2026-11-18-135909-cotangent-spaces-of-hereditary-coefficients-and-isotropic-bricks.md#removing-a-line-of-the-multiplicity-space)

For the three-layer application use L=JE and B=J²E, where J=rad R and J³E=0. The full top-to-bottom hypothesis says precisely I⊆R for these choices. J² kills both summands of L⊕(E/B). For a radical-square-zero module its submodules in a power are parametrized by its projections at the top idempotents, its intersections at the bottom idempotents and free linear lifts at common idempotents. The projections and intersections are subrepresentations of a power of the fixed separated-quiver representation of the radical maps. One may choose any semisimple top and bottom splitting across which the radical acts, allowing unused simple components. Applied to L⊕(E/B), the separated representation is the sum of the two adjacent-layer representations, with independent multiplicities also permitted. Uniform arithmetic openness of submodule varieties of powers of this sum suffices. It holds on tame hereditary components and for rigid regular coefficient sums on wild components by the [four-quiver submodule theorem](2026-11-18-115549-euclidean-cuts-and-wild-regular-coefficients.md#submodule-varieties-of-fixed-hereditary-representations). This proves the stated three-layer case with an arbitrary middle.

## Canonical implications

The flagged triangular test removes a full rectangular ideal from the coefficient algebra while preserving the finite and infinite common-orthogonal questions separately. Its new upstream algebra has two vertices. A failing original test still has to be excluded on the resulting triangular algebra in general.
