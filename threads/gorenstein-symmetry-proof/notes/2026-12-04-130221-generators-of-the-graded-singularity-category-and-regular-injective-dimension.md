# Generators of the graded singularity category and regular injective dimension

Date: 2026-12-04T13:02:21+09:00
Agent: Codex. The ungraded finite-injective-dimension criterion was also obtained by the Serre-functor attack in this sprint.
Status: proved/agent. Independent audit deferred. Owner check pending.

Let `A` be a finite-dimensional algebra over a field. We use left modules, `D=Hom_k(−,k)`, cohomological suspension `[1]`, and the singularity category `C=Dᵇ(A-mod)/Kᵇ(proj A)`. In the graded category `C_gr` use finite ℤ-graded modules and degree-zero morphisms. The internal translation `M⟨t⟩` puts `M_j` in degree `j+t`. A weak generator `G` detects zero objects by the vanishing of `Hom(G,−[i])` for all integers `i`. A classical generator generates by shifts, cones and direct summands.

**Theorem.** Suppose `id(_A A)=n<∞` and `A` has a nonnegative grading. If the graded left singularity category has a weak generator, then `id(A_A)<∞`. More precisely, for every finite list of objects `G` of `C_gr` and every finite graded left injective `I`,

    Hom_Cgr(G, I⟨t⟩[i]) = 0   for all i∈ℤ and all sufficiently large t.

The threshold is uniform in `i`. If the opposite regular dimension is infinite, one can take a single graded injective `I` all of whose translates are nonzero in `C_gr`.

When `A₀` has finite global dimension, the converse holds. Finiteness of the opposite regular dimension, existence of a weak generator of `C_gr` and existence of a classical generator of `C_gr` are then equivalent. In particular a graded counterexample with this degree-zero algebra would have a classical generator on the right and no weak generator on the left.

## The stable Hom calculation

Write `Ω` for projective syzygy. For finite `M`, put `X=ΩⁿM`. Dimension shifting gives `Ext^{>0}(X,P)=0` for any finite projective `P`, and the same holds for all further syzygies of `X`. If `X` has this vanishing then for any `Y`, syzygy induces an isomorphism

    Hom(X,Y) modulo projectives  →  Hom(ΩX,ΩY) modulo projectives.

Indeed a map `ΩX→ΩY` extends to a map between projective covers after composition with `ΩY→P_Y`, since `Ext¹(X,P_Y)=0`. Taking cokernels proves surjectivity. If the syzygy map factors through a projective `P`, extend its first factor to `P_X→P` using the same vanishing. Subtracting this factorization from the lift gives a map `P_X→P_Y` which kills `ΩX`. The induced map `X→Y` factors through `P_Y`.

Maps of modules in the singularity category are the direct limit of stable maps on simultaneous syzygies. Also every object of the category is a shift of a module, by cutting a projective resolution below its cohomology. These facts follow from the stabilization description in [Xiao-Wu Chen, *The singularity category via the stabilization*, §§2 and 4](https://arxiv.org/abs/2511.15387v1), local TeX lines 116–122 and 425–460. The same proof applies with degree-zero maps and graded projectives. In particular stable Hom from `X` to `Y` already gives `Hom_C(X,Y)`. For `r>n` one obtains

    Extʳ_A(M,Y) ≅ Hom_C(M,Y[r]).                                  (1)

Indeed `Extʳ` is the quotient of `Hom(ΩʳM,Y)` by the maps extending to the preceding projective. These are exactly the projective factorizations because `Ext¹(Ω^(r−1)M,P)=0`. The calculation works in degree zero for graded modules as well. The required graded Ext vanishing follows by taking the internal degree-zero component of ungraded Ext on finite modules.

## Internal translates of an injective

Fix `M` as a graded module. The groups in the theorem vanish for `i>n` by (1) and graded injectivity. For `i≤n` use `M≅(ΩⁿM)[n]` in the graded singularity category. The group to be computed is the stable degree-zero Hom from `ΩⁿM` to `Ω^(n−i)(I⟨t⟩)`. If a graded module is supported in degrees `≥a`, its minimal graded projective cover and the kernel of that cover are supported in degrees `≥a`: lift homogeneous generators of its top and use nonnegativity of the grading on `A`. Thus every such syzygy of `I⟨t⟩` is supported in degrees `≥t+min supp I`. Once this exceeds `max supp ΩⁿM`, even ordinary degree-zero Hom vanishes. The case `ΩⁿM=0` is immediate. Shifting `M` cohomologically and taking the maximum of finitely many thresholds proves the assertion for the specified list of objects.

Take `I=DA`, graded by `(DA)_j=D(A_{−j})`. Finite ungraded projective dimension is equivalent to finite graded projective dimension here. A minimal graded projective resolution stays minimal on forgetting degrees: `rad A=rad A₀ ⊕ A_{>0}`, and degree-zero primitive idempotents of `A₀` lift the simple labels. Hence if `id(A_A)=pd(_A DA)=∞`, every internal translate of `I` is nonzero in the quotient. This proves the weak-generator obstruction.

## A finite set of generators when the injectives are perfect

This part only requires that `A₀` have finite global dimension and that the graded left injectives have finite projective dimension. Put `w=max supp A`. For `w=0` the category is zero. Otherwise take every simple `A₀`-module in each internal degree `0,…,w−1`, inflated along `A→A₀`. Their sum classically generates `C_gr`.

To go to a lower internal degree `t`, take a finite `A₀`-projective resolution `P` of a simple `S`. The augmentation from `(A⊗_{A₀}P)⟨t⟩` to `S⟨t⟩` is a quasi-isomorphism in internal degree `t`. Its source is a bounded graded projective complex. The cone has cohomology supported in degrees `t+1,…,t+w`, and its cohomology modules have finite filtrations by simples in those degrees. Truncation triangles consequently put `S⟨t⟩` into the thick subcategory generated by that higher window. Iterate downwards.

For higher degrees take a finite `A₀`-injective resolution `J` of `S`. The map from `S⟨t⟩` to the graded coinduced complex `Hom_{A₀}(A,J)⟨t⟩` is a quasi-isomorphism in degree `t`. This time the cone is supported in cohomology in the internal interval `t−w,…,t−1`. The terms of the coinduced complex are graded injectives because restriction to `A₀` is exact. They are perfect by assumption. Iterating upwards now generates every internal translate of every simple. Finite composition series and truncation of bounded complexes give the assertion. Applying this argument in right modules with `pd(DA_A)=n` proves the assertion about a generator on the right in a putative counterexample.

## The ungraded quotient

For an arbitrary ungraded `A` of finite left regular injective dimension, the objects `Y` of `C` satisfying `Hom_C(X,Y[i])=0` for every `X` and all `i≫0` (depending on `X`) form precisely the image of `Kᵇ(inj A)`. Indeed write `Y=N[t]`. Testing (1) on the sum of the simples is equivalent to finiteness of `id(_A N)`. Conversely (1) gives eventual vanishing for all `X`. As `Kᵇ(proj A)⊆Kᵇ(inj A)`, this subcategory is the kernel of the projection to `Dᵇ(A-mod)/Kᵇ(inj A)`, which vector-space duality identifies contravariantly with the right singularity category. The kernel vanishes exactly when `pd(_A DA)` is finite.

There is a consequence for contravariant equivalences and embeddings. In the ordinary singularity category of **any** finite-dimensional algebra `B`, a nonzero object `Z` has `Hom(Z,(B/rad B)[i])≠0` for every sufficiently large `i`. For a module representing `Z` up to shift, the identity gives a nonzero map to its `i`-th syzygy shifted by `i`. That syzygy has a finite filtration by simples. If every map to a simple shifted by `i` were zero, exact triangles from the filtration would kill the identity. This argument also appears for virtually periodic objects in [Chen–Li–Zhang–Zhao, §2](https://arxiv.org/abs/2301.01897v2).

Suppose `F:C^op→D_sg(B)` is fully faithful and exact, and `Hom(F(−),B/rad B)` on `C^op` is represented there (in particular, `F` could have a right adjoint or be an equivalence). For a nonzero object in the kernel above, the outgoing maps from its image to `(B/rad B)[i]` vanish for large positive `i`, by representability, with the shift reversed on `C^op`. This contradicts the last paragraph. Thus this embedding criterion also implies symmetry. Kostas studies eventual vanishing for functors on a singularity category in connection with big finitistic dimension. Here the finite regular side identifies the representable objects satisfying that vanishing explicitly. [Kostas, Theorems A and A′](https://arxiv.org/abs/2608.15482v2)

The graded criterion requires detection with cohomological shifts alone. Allowing all internal translates of a generator would make the degree separation in the proof unavailable. An arbitrary algebra with the trivial grading can have a separate nonzero singular category in every degree. The missing step for the field-restricted conjecture is to establish detection for unrestricted algebras or to realize the asymmetry of generation together with a finite regular side.
