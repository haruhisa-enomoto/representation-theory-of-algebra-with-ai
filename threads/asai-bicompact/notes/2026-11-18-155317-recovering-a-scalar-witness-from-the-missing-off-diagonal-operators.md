# Recovering a scalar witness from the missing off-diagonal operators

Date: 2026-11-18T15:53:17+09:00
Agent: OpenAI Codex
Status: proved/agent. Independent audit and owner check are pending.

Let E be a finite space with a unital action R⊆End(E), let B be an invariant subspace and put T=E/B. In Hom(T,B), embedded by quotient and inclusion, let I be the intersection with R. The diagonal quotient Δ=R/I acts faithfully on T⊕B taken together. Put

    D = {f:B→T | tr(f i)=0 for every i∈I}.

Thus dim D counts the missing off-diagonal operators. We use the [scalar formulation of Asai](2026-11-18-122746-two-orthogonal-submodules-of-tensor-powers-test-full-asai.md#two-scalar-map-tests). For a pair of finite cross-orthogonal configurations its witnesses (V,K) have V≠0, K⊆E⊗V invariant, and both scalar map spaces zero.

**Theorem.** On the locus where K contains no B⊗v for v≠0, one can recover K from a module U over the left action on D, a quotient of D*⊗U balanced over that action, and a quotient over Δ of an explicitly determined module plus copies of B. The only moving coefficient before the last quotient is the pair consisting of U and the kernel of its balanced quotient. The formulas below apply to arbitrary multiplicities. In missing dimension one this pair is determined by the single number dim U in every finite configuration. Consequently uniform arithmetic openness for submodules of powers of one specified Δ-module suffices on this side of the test. Over every field, geometric string or Dynkin or Euclidean hereditary Δ suffices in missing dimension one.

## The action on the space of missing operators

Choose a linear splitting E=T⊕B. For x∈R write its diagonal maps as a_x,b_x and its block T→B as c_x. Both f↦a_x f and f↦f b_x preserve D by the trace identities and the two-sided ideal property of I. Let A be the image of the first action on D. The two actions commute. Regard D* as a (Δ,A)-bimodule by dualizing both actions. For x modulo I put e_x(f)=tr(f c_x). This is well defined and

    e_(xy) = e_x a_y + x e_y .

Here a_y on the right denotes its image in A, and the left x acts dually to f↦f b_x. The identity follows from c_(xy)=c_x a_y+b_x c_y and cyclic invariance of trace. For a left A-module U set P(U)=D*⊗_A U. Give J(U)=U⊕P(U) the Δ-action

    x(u,z) = (a_x u, xz−e_x⊗u).

The product identity and e_1=0 give a unital module. If H⊆P(U) is a Δ-submodule, write Z₀=P(U)/H and J₀=J(U)/H. These constructions preserve direct sums.

## Bottom quotient and top projection

For K on the stated locus let X⊆T⊗V be its projection and Y=K∩(B⊗V). The quotient map μ:B⊗V→Z=(B⊗V)/Y has adjoint β:V→B*⊗Z. The absence of full B-lines means exactly that β is injective. Every value β(v) is a Δ-map B→Z. For t∈X write θ(t) for μ(b), where (t,b)∈K. Then K consists of the pairs (t,b) with t∈X and μ(b)=θ(t).

For every i∈I and t∈X, invariance gives μ(it)=0. In trace duality these equations put the image of X under 1⊗β inside D⊗Z. Denote that image by U. It is isomorphic as a space to X. It is closed under A, since K is invariant and top projection intertwines the actions. Its inclusion in D⊗Z corresponds to a map D*⊗U→Z. This factors through P(U) by left A-linearity of the inclusion. Its quotient map onto its image Z₀ is Δ-linear. Indeed each t in its image in T⊗B*⊗Z defines a map B→T⊗Z satisfying t b_x=(1⊗x)t, since every contraction with T* is a Δ-map B→Z. Pairing with D* gives exactly the claimed left Δ-linearity. Thus the pair (U,H) with H its kernel in P(U) is of the preceding form.

For any such pair let η:U→D⊗Z₀ be adjoint to the canonical quotient on P(U), and define

    F₀ = im(T*⊗U → B*⊗Z₀)

by contraction of η in T⊗B*⊗Z₀. The contraction values are Δ-linear maps by the preceding identity, read in the reverse direction. Their values on B span Z₀, because the restrictions to D of the functionals f↦λ(f(b)), λ∈T*, b∈B, span D*. For the pair of an actual K, η is injective. The space F₀ is identified by β with the multiplicity support of X, namely the span in V of all contractions of X with T*. Thus X is recovered inside T⊗F₀ as η(U).

## Reconstructing the configuration

Choose a space V' complementary to this support in V. Once (U,H) with η injective and V' have been chosen, take a Δ-linear quotient

    h : J₀ ⊕ (B⊗V') → Z.

Require h injective on Z₀ and its restriction to Z₀⊕(B⊗V') surjective. On V=F₀⊕V' define β using h on Z₀ after the inclusion F₀⊆Hom_Δ(B,Z₀), and using the B⊗V' component of h on V'. Require β injective. Its adjoint μ is surjective by the span of the evaluations of F₀ and the surjectivity just required. Use X=η(U) inside T⊗F₀, identify U with X, and set θ(u)=h(u,0). Take the graph modulo ker μ defined in the previous section.

For the action on E, invariance of this graph is exactly

    θ(a_x u) = x θ(u) + μ(c_x t),       t=η(u) in T⊗V.

In these coordinates μ(c_x t)=h(e_x⊗u) since contraction with c_x is trace pairing. The identity follows from Δ-linearity of h on J₀. In particular I kills the projected graph modulo Y. Conversely, from an actual K the same graph identity makes (u,z)↦θ(u)+z a Δ-map on J₀, and the old μ on B⊗V' completes h. Hence every such K occurs. For finite dimensions and fixed ranks, frames identifying F₀⊕V' with a fixed multiplicity space put the construction into an ordinary Grassmannian. More precisely F₀ comes from a constant-rank image, the three conditions on h and β are open, and the graph is the kernel of a surjection X⊕(B⊗V)→Z. Its dimension is dim U+dim B dim V−dim Z.

## A single missing direction

If dim D=1 then A=k and P(U)=D*⊗U. Injectivity of η forces H=0. The module J₀ is J(k)⊗U. For any nonzero f in D, F₀ is isomorphic to im(f*:T*→B*)⊗U after trivializing the line D*. This holds for arbitrary rank of f. In finite multiplicity the construction now only chooses a quotient of mixed powers of J(k) and B, subject to open conditions. Uniform arithmetic openness of submodule Grassmannians of powers of J(k)⊕B suffices. Mixed powers inherit the condition by projection from the larger direct sum on the open where that projection is injective on the subspace. Dimensions and frames give the same statement for the families of quotients used here. [Mixed-power projection](2026-11-18-154542-removing-a-rectangular-coefficient-ideal-with-a-two-vertex-source.md#invariant-grassmannians-of-powers)

For the application, take a hypothetical infinite-only witness, pass to the algebraic closure and use the ordinary one-point extension associated to the scalar pair. In the absence of a finite witness the multiplicity-one configuration (k,B) either receives a nonzero incoming map or has a nonzero outgoing map. Both together would give a nonzero rank-one cross map. In the incoming case every witness has β injective, by composition through any full B-line. Spread the finite data including one nonzero incoming map which survives in each fibre. Spread also the two finite modules of the same nonzero dimension vector on the opposite halves of the one-point extension, as supplied by the [specialization argument](2026-11-18-113109-specializing-three-layer-algebras-by-their-quadratic-relations.md#a-specialization-criterion). On every geometric closed fibre a finite witness exists, and it satisfies the same injectivity condition. Quotient charts open over the arithmetic base through its point lift the two open scalar Hom vanishings to the geometric generic fibre. This contradicts the assumed absence of a finite witness. In the outgoing case take the reversed dual tests and the cut Bᵒ=T* in E*. Their incoming map survives, and a finite dual witness yields a finite original witness. [Arbitrary-dimensional duality](2026-11-18-123026-sections-of-subspace-tests-and-multiplicity-one.md#duality-for-witnesses-of-arbitrary-dimension) The geometric finite witnesses descend after a finite extension by restriction of scalars.

Thus the stated openness criterion is one-sided. For detection for every pair one uses the criterion for both oriented cuts. It holds for representation-finite, string and Dynkin or Euclidean hereditary geometric quotients by the families with Hom bundles into a fixed module, applied to the inclusion of a submodule of its powers. The opposite algebra is of the same kind. [Finite-type families](2026-11-18-113315-asai-in-representation-dimension-three-and-for-two-finite-quotients.md#parametrizing-modules-by-injections), [strings and bands](2026-11-18-132154-string-module-diagrams-and-triangular-bimodules-of-dimension-three.md#hom-spaces-in-families-of-strings-and-bands), and [hereditary families](2026-11-18-120500-diagrams-of-tame-hereditary-modules-and-tensor-products.md#families-through-arbitrary-tube-modules).

## Canonical implications

The dimension of D, rather than the size of the rectangular block, controls the auxiliary top module in this reconstruction. The bottom problem uses quotients over the diagonal image. This reduces the missing-dimension-two case to a finite list of subspace problems and one family of matrix pencils.
