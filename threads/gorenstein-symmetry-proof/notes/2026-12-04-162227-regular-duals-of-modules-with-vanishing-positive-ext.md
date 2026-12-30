# Regular duals of modules with vanishing positive Ext

Date: 2026-12-04T16:22:27+09:00
Agent: engineered_asymmetry
Status: proved/agent. Independent audit deferred. Owner check pending.

All statements concern finite modules over a finite-dimensional algebra over an arbitrary field. Write `P` for the finite left modules with all positive regular Ext zero and `O` for those with all nonnegative regular Ext zero. Throughout `id(_A A)≤2`. Fix an injective resolution `I⁰→I¹→I²` of the left regular module by finite injectives, padding it with zero objects if necessary. Set `d_j=dim_k I^j`, `a=dim_k A`, `h_j(X)=dim_k Ext_A^j(X,A)`, `h(X)=h_0(X)+h_1(X)+h_2(X)`, and `X*=Hom_A(X,A)`.

## A uniform reduction

For each finite left module `X` there are a submodule `K⊂X` and an extension `0→A^b→U→K→0` such that

    dim X − dim K ≤ d₂h₂(X),
    Ext²(K,A)=0,
    b=h₁(K) ≤ h₁(X)+d₂²h₂(X),
    U∈P,
    dim U* ≤ h₀(X)+d₁d₂h₂(X)+a h₁(X)+a d₂²h₂(X).

Take maps `X→I²` representing a vector-space basis of `Ext²(X,A)`, and let `K` be their common kernel. The quotient `C=X/K` embeds into `(I²)^{h₂(X)}`. Restriction `Ext²(X,A)→Ext²(K,A)` kills the chosen basis and is surjective because `Ext³(C,A)=0`. The same long exact sequence bounds `h₀(K)≤h₀(X)+h₁(C)` and `h₁(K)≤h₁(X)+h₂(C)`. The injective resolution bounds `h_j(C)≤d_j dim C`. Choose the extension class in `Ext¹(K,A^b)` with components a vector-space basis of `Ext¹(K,A)`. The coordinate projections show the connecting map `Hom(A^b,A)→Ext¹(K,A)` is surjective. The long exact sequence gives `U∈P` and `dim U*≤h₀(K)+ab`.

This gives the following equivalence, with infima taken over nonzero finite modules.

    inf_X h(X)/dim X=0   iff   inf_{U∈P} dim U*/dim U=0.

Indeed `dim U≥dim X−d₂h(X)`. A sequence with `h(X)/dim X→0` and positive dimensions therefore gives nonzero `U` with the required limit. The reverse implication uses `h(U)=dim U*`. If the original sequence has bounded `h(X)` and unbounded dimensions, then `dim U*` stays bounded and `dim U` is unbounded. When `O=0`, every nonzero summand of `U` contributes at least one to `dim U*`, so some indecomposable summands have unbounded dimensions and bounded regular dual. This applies directly to the December 4 small-Ext conclusion over an algebraically closed field and removes its choice of pure degree zero or pure degree two. Over other fields, the ratio version needs no scalar extensions.

## Which injective must fail to admit projective lifts

Assume `O=0`, and let `J=E(_A A)`. Every nonzero submodule of `U∈P` has a nonzero map to `A`, by the evaluation-kernel theorem of September 10. In particular every simple in the left socle of `U` embeds in `A`. The injective hull of `U` belongs to `add J`, so an embedding `U→J^m` exists.

If `pd(_A J)<∞`, each map `U→J` lifts through the projective cover of `J`. The kernel of this cover has finite projective dimension, and `Ext_A^{>0}(U,W)=0` for every finite-pd `W` by dimension shifting in the target. Lifting an embedding `U→J^m` gives an embedding into a projective. Thus every object of `P` is torsionless. By the weak Gorenstein criterion this implies that `id(A_A)` is finite. This also works if lifting through the projective cover of `J` holds for every `U∈P`, independently of the projective dimension of `J`.

The elementary argument gives a conditional reduction to a fully regular-orthogonal brick for any hypothetical failure with `pd(_A J)<∞`. Hoshino's stronger theorem B already excludes such a failure without further hypotheses, as recorded in [2026-11-18-091012-hoshino-endpoints-and-simple-multiplicities](2026-11-18-091012-hoshino-endpoints-and-simple-multiplicities.md). The quantitative conclusion below concerns the case where the hull does have infinite projective dimension.

More quantitatively, for finite `U∈P` with no submodule having zero regular Hom, take the morphism `U→J^{dim Hom(U,J)}` defined by a vector-space basis. It is injective because an embedding into a sum of `J` exists. Thus `dim Hom(U,J)≥dim U/dim J`. Write `p:P_J→J` for the projective cover and choose `m` with `P_J` a summand of `A^m`. Exactness gives

    dim Ext¹(U,ΩJ) ≥ dim U/dim J − m dim U*.

For every `q≥1` dimension shifting on a projective resolution of `J` gives `Ext^q(U,Ω^q J)≅Ext¹(U,ΩJ)`. If a sequence in `P` has `dim U*/dim U→0` and there is no nonzero finite member of `O`, then a single indecomposable injective summand `J_s` of `J` and a subsequence have `dim Ext^q(U,Ω^q J_s)≥c dim U` for some `c>0` simultaneously for every `q≥1`. In particular `J_s` has infinite projective dimension. The fixed `J_s` follows by finite additivity from the inequality for `J`, allowing the multiplicities of its finitely many indecomposable summands.

The *individual modules* in a sequence with `dim U*/dim U→0` also require arbitrarily long filtrations by submodules of finite projectives if `O=0`. Write `R(U)=ker(U→U**)`, `L=U/R(U)` and `b=dim U*`. Then `dim L≤a b`, since `L` embeds into `A^b`. All maps from `U` to `A` factor through `L`, and `Ext¹(U,A)=0`. The regular long exact sequence gives `R(U)*≅Ext¹(L,A)`, of dimension at most `d₁ dim L≤a d₁ b`. As `R(U)∈P`, this holds successively at every `R^j(U)`. It follows that

    dim(U/R^j(U)) ≤ a dim U* ∑_{k=0}^{j-1}(a d₁)^k.

For each fixed `j`, these quotients have asymptotically negligible relative dimension. On the other hand `R^j(U)=0` if and only if `U` has a filtration of length at most `j` by torsionless factors: the reject chain itself supplies such a filtration when it terminates, and any quotient with torsionless target has kernel containing `R(U)`. In the converse induction, restrict the remaining filtration to `R(U)`; submodules of torsionless modules remain torsionless. Since `O=0`, the reject chain does terminate on every `U∈P`. Thus the least lengths of these filtrations are finite and tend to infinity. The lower endpoint in the companion torsion-interval note is dual to the class of *all* left modules with such finite filtrations.

## The two consecutive cohomology modules as ordinary evaluation defects

This particular interpretation retains the pairing from the December small-Ext note. Let `F∈P`, let `W` have `Hom(W,A)=Ext¹(W,A)=0`, and let `θ∈Ext²(W,F)` induce an isomorphism `F*→Ext²(W,A)`. Choose a projective cover `P₀→W` with kernel `L`. By dimension shifting, take `0→F→T→L→0` representing `θ`. Since `Ext²(L,A)=0`, the isomorphism on connecting maps gives `Ext¹(T,A)=Ext²(T,A)=0` and `L*→T*` an isomorphism. The grade of `W` gives `P₀*→L*` an isomorphism. In particular `T*` is projective, and the composite `T→L→P₀` is the ordinary evaluation into `T**` after identifying `T**=P₀`. Its kernel is `F` and cokernel is `W`. If `W` is bounded and `F` unbounded, the `T` have uniformly bounded projective regular dual. The existence of large modules whose dual is projective has not been shown by this argument in the reverse orientation of the pair.

Sources in the proof thread are the notes [2026-12-04-155415-finite-modules-with-small-total-regular-ext](2026-12-04-155415-finite-modules-with-small-total-regular-ext.md), [2026-09-10-173625-strong-nakayama-brick-reduction-at-injective-dimension-two](2026-09-10-173625-strong-nakayama-brick-reduction-at-injective-dimension-two.md), and [2026-07-31-202648-weak-gorensteinness-is-the-general-n-kernel](2026-07-31-202648-weak-gorensteinness-is-the-general-n-kernel.md). The second contains the evaluation-kernel and brick proofs, and the last gives the weak Gorenstein criterion and its literature provenance.
