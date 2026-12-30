# An intrinsic count by the rank of the exact category

Date: 2026-12-27T11:54:31+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

**Theorem.** Let E be a skeletally small idempotent complete exact
category whose underlying additive category is a dualizing k-variety
over an algebraically closed field. Suppose E has a finite exact
projective generator P. Then E has a finite exact injective
cogenerator I and

    |ind add P| = rank K₀(E) = |ind add I|.

Here K₀ uses all conflations. Over an arbitrary field the proof works
when End(P) and End(I) are split. In that formulation the construction
of I needs just splitness of End(P). No equivalence with a resolving
subcategory, cotorsion pair or rank theorem is used.

We first construct an exact endofunctor F fitted with a split
epimorphism to the identity at each object. It has two properties.

* F factors through the finite list of projectives by projective
  evaluation and an exact functor in the reverse direction.
* Its error from the identity takes values in the injectives, and
  the error of its left adjoint takes values in the projectives.

Taking the trace of F on the exact group and comparing adjoints on
the union of the two lists will give the first equality. The second
is then the same theorem applied to the opposite category.

## Functorial presentations

Write 𝓟=add P and A=mod 𝓟, the category of finitely presented
contravariant functors on the projectives. Put h_X=E(−,X) and
J X=h_X|𝓟. This exact evaluation is the only input from E to A.
Let p be the number of indecomposable projective types, equivalently
the number of simple types in A. Use the [presentation theorem](2026-12-27-115259-projective-presentations-of-left-exact-functors.md)
and its [lifting lemma](2026-12-27-115108-lifting-exact-functors-through-a-full-exact-functor.md) to obtain an exact k-linear
C:A→E and natural sequences

    0 → K_M(X) → E(X,C M) → A(J X,M) → 0.                     (1)

Here K is exact separately in both variables. The theorem constructs
these sequences by taking a projective presentation of the last
functor and lifting along radical layers of End(P)ᵒᵖ. The
presentations themselves exist pointwise over a commutative Artin
base, before the lifting step.

Define F=C J. On M=J Y the last term of (1) is E(X,Y), as seen
on a projective presentation of X inside E. Thus by Yoneda we have
natural sequences, split at every object,

    0 → G → F → Id → 0.                                      (2)

Indeed the map π_Y:F Y→Y splits on lifting 1_Y. The kernels exist
by idempotent completeness. We have

    E(X,G Y)=K_{J Y}(X).

Exactness in X makes G Y injective. Exactness in Y for every X shows
that G carries conflations to split sequences.

If D is an injective cogenerator of A, then I=C D is injective
by (1) since A(J−,D) is exact. Every X inflates into a finite sum
of copies of I. Indeed take a monomorphism J X→Dᵐ and apply C.
This gives an inflation F X→Iᵐ, which can be preceded by a section
of π_X. Thus the injectives of E are precisely 𝓘=add I.

For each X the exact vector-valued functor K_−(X) on A is
represented by a projective J QX for QX in 𝓟. To see this, an
exact vector-valued functor on a finite module category is tensor
by a right projective by presentations, equivalently Hom from its
projective dual. Consequently

    0 → E(QX,−) → E(X,F−) → E(X,−) → 0

is exact. It splits as a sequence of functors by Yoneda. This gives
a left adjoint W of F with W X ≅ X⊕QX. The assignments Q and W
are functorial by representability. The splittings need not be
natural in X.

## Why a contraction is invertible

Set 𝓝=add(P⊕I). Both F and W preserve 𝓝. To apply the adjoint
trace theorem we check that πF:F²→F splits naturally there with
kernel a sum of functors U⊗ₖE(P′,−) for U,P′ in 𝓝.

For a simple S_j of A denote its projective cover by J P_j and
its injective envelope by D_j. Natural identifications give

    Dₖ A(−,D_j) ≅ A(J P_j,−),

where Dₖ is vector space duality. This follows from evaluation on
projectives, choosing the isomorphism on the simple socle by splitness.
For a k-linear functor B:A→E and U in E, there is an isomorphism

    Nat(B,U⊗ₖDₖ A(−,D_j)) ≅ E(B D_j,U)

by Yoneda. The finite tensor denotes the copower.

For B=G C, choose a retraction B D_j→B S_j of the split inflation
induced by S_j→D_j. The resulting natural map

    B → ⊕_j B S_j ⊗ₖ A(J P_j,−)

is an isomorphism on simples, hence on every object by exactness.
Each selected retraction extends to F C D_j along the pointwise
split inclusion G C D_j→F C D_j. By the same naturality formula
these extensions give a natural retraction F C→G C. Thus (2)
precomposed with C splits naturally. Precompose further with J to get
the assertion about πF, since A(J P_j,J−)=E(P_j,−).

## Two traces, one rank

Assume End(I) split as well, so End(P⊕I) is split. By the
[characteristic-free adjoint trace theorem](2026-12-27-114214-a-characteristic-free-adjoint-trace-theorem-and-resolving-counting.md)
we have tr W=tr F on the split group of 𝓝. Using the objectwise
decompositions above gives

    tr_𝓟 Q = tr_𝓘 G.                                          (3)

The trace of the identity on 𝓝 cancels, even if the lists overlap.

On A define Z M=ker(J C M→M), the restriction of K_M to 𝓟.
It is exact by (1). The matrix of Z on simple classes is the
transpose of that of Q on projectives. Indeed

    A(J P_i,Z S_j) = K_{S_j}(P_i) ≅ A(J QP_i,S_j).

In particular tr Z=tr_𝓟 Q. Also J C=Id+Z on K₀(A).

On K₀(E) we have C J=Id+ι G with ι the inclusion of 𝓘. This shows
first that K₀(E) is finite free, since its identity factors
through the sum of K₀(A) and the split group of 𝓘, two finite free
groups. Now take traces
over ℚ, writing r=rank K₀(E). By rectangular cyclicity,

    r + tr_𝓘 G = tr(C J) = tr(J C) = p + tr_𝓟 Q.

Equation (3) yields r=p. The same proof on Eᵒᵖ uses the cogenerator
already constructed. Since reversing conflations preserves K₀ this
proves the second equality of the theorem.

## Scope

The finite categories in this proof are the projectives and the union
of the two lists. The construction requires only that the functors
A(J−,M) admit the finite presentations above, and the analogous
condition on the other side when applying the theorem to Eᵒᵖ.
Dualizingness is a convenient symmetric hypothesis. In particular
the proof does not pass to a resolving realization of E to supply
approximations, enough injectives, or the rank formula.

The [presentation category](2026-12-27-115259-projective-presentations-of-left-exact-functors.md) and its Ext¹ comparison
work over any commutative Artin base. The step from individual
presentations to (1) is additional. Over a general base an exact
additive section can fail. For example take E the split exact
category of finite projectives over ℤ/p². In this case A is the
finite module category of ℤ/p². Any such C would have to send the
simple module to a projective killed by p, necessarily zero, contrary
to the surjection in (1) evaluated at the generator. This is an
obstruction to this construction and has no bearing on the count
for that example, where projectives and injectives coincide.
