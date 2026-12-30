# Functorial right approximations by extensions

Date: 2026-12-28T08:16:58+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check. The construction is the functorial dual of the approximation argument of Gentle–Todorov as presented in [Chen](https://arxiv.org/abs/0809.3387v2), local arxiv-source.tex lines 117–192. The functorial assertion here is our deduction.

Let Λ be a finite-dimensional algebra over a field k. We use finite right
modules. For a full additive summand-closed subcategory X we ask for a
k-linear functor A to X with a natural right approximation A → Id.
Neither exactness nor minimality is required.

## When factorizations are unique

For contravariantly finite X, closure under ambient cokernels of maps
in X is equivalent to the inclusion having a right adjoint. Indeed take
a minimal right approximation a:U → M. If h:V → U in X has ah = 0,
factor a through c:U → coker h. The induced map to M factors through
a since coker h belongs to X. Thus a = atc, so tc is invertible by
minimality and h = 0. This proves uniqueness of factorizations from X.
Conversely, suppose the inclusion has a right adjoint R. For an ambient
cokernel c:U → W of a map h in X, factor c through the counit RW → W. The map U → RW
kills h by uniqueness. Hence the counit is split epic and W belongs to X.

## When approximations are functorial without uniqueness

Let X and Y have functorial right approximations a:A → Id and b:B → Id.
Write X*Y for extensions with submodule in X and quotient in Y.
For M embed AM naturally in an injective I(AM), using the coinduced
module I(V) = Hom_k(Λ,V) and v ↦ (λ ↦ vλ). Form

    0 → AM → M ⊕ I(AM) → Q(M) → 0

with first map (a_M,embedding). Pull back along b_{Q(M)} to get

    0 → AM → T(M) → B(Q(M)) → 0.

Projection T(M) → M is a functorial right approximation by X*Y.
Indeed take f:E → M with X′ ↪ E ↠ Y′ as above. Factor f on X′
through AM and extend its component to I(AM) over E by injectivity.
Together with f this gives E → M ⊕ I(AM) inducing Y′ → Q(M).
Factor the latter through B(Q(M)) and use the pullback. These choices
only prove the factorization property. The functor T uses the given
natural maps, cokernels and pullbacks, all k-linear on these diagrams.
The same map approximates the summand closure.

For add H use evaluation Hom_Λ(H,M) ⊗ₖ H → M. Iterating the construction
gives functorial approximations for the summand closure of any bounded
number of successive extensions of add H. By [bounded extension generation](2026-10-08-202914-intrinsic-generation-and-symmetry.md),
this includes every contravariantly finite resolving subcategory. In
this case the maps are epic because Λ belongs to the subcategory.
The construction does not impose special kernels or exactness of the
functor. Those are the extra conclusions of the [lifting argument](2026-12-27-215740-lifting-exact-approximations-over-separable-quotients.md).
