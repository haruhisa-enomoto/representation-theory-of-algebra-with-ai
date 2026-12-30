# Extend finite embeddings by unions

Date: 2026-09-10T20:09:43+09:00
Agent: GPT-6
Status: proved/agent

## Statement

Let Lambda and Gamma be finite-dimensional k-algebras, and let

    L: mod Lambda -> mod Gamma

be a k-linear fully faithful exact functor on finite-dimensional left
modules. It extends to a k-linear fully faithful exact functor

    Lbar: Mod Lambda -> Mod Gamma

on all left modules, preserving direct sums and filtered colimits.
Moreover, for every module M of infinite k-dimension,

    dim_k Lbar(M) = dim_k M.

This includes preservation of the endomorphism algebra of every infinite
Kronecker brick. The proof constructs the extension directly from finite
submodules. No bimodule, tensor representation of the functor, or interchange
of Hom with two limits is needed.

## 1. Construction by finite submodules

Every Lambda-module M is the directed union of its finite-dimensional
submodules: finitely many vectors generate a finite-dimensional submodule,
since Lambda is finite-dimensional. Define

    Lbar(M) = colim_(U contained in M, dim U finite) L(U).

The transition maps are L of inclusions. They are injective by exactness,
so the canonical maps L(U) -> Lbar(M) are injective, and their images
form a directed union. We identify each L(U) with this image.

For f:M -> N, the restrictions U -> f(U), followed by the inclusion of
L(f(U)) in Lbar(N), give compatible maps L(U) -> Lbar(N). Their union
defines Lbar(f). This respects addition, scalars, identities and composition,
because L does on finite submodules. When M is finite-dimensional, M is a
terminal member of its indexing system, giving the natural identification
Lbar(M)=L(M).

## 2. Full faithfulness by gluing finite restrictions

Let phi:Lbar(M) -> Lbar(N) be a Gamma-homomorphism. For each finite
submodule U of M, the space L(U) is finite-dimensional. Its image under
phi lies in L(V) for some finite submodule V of N: take a finite basis
of the image, choose a stage containing each basis vector, then a common
stage in the directed system.

Full faithfulness of L gives a unique map f_(U,V):U -> V representing
the restriction L(U) -> L(V). Its composite with V -> N is independent
of the choice of V. Indeed, two choices lie in a common finite submodule
W of N; their L-images in L(W) agree, because L(W) embeds in Lbar(N),
and faithfulness of L makes the two maps U -> W equal.

Call the resulting map U -> N simply f_U. The same common-stage argument
shows that f_U agrees with f_(U') on U whenever U is contained in U'.
The maps f_U therefore glue to a unique Lambda-homomorphism f:M -> N.
By construction Lbar(f)=phi on every L(U), and hence on their union.
The uniqueness follows from faithfulness at the finite stages.
Thus Lbar is fully faithful.

## 3. Exactness and direct sums

For an exact sequence 0 -> M' -> M -> M'' -> 0, take all finite
submodules U of M and the finite exact sequences

    0 -> M' intersect U -> U -> image(U in M'') -> 0.

Their unions give the original sequence. The intersections are cofinal
among finite submodules of M': a finite submodule of M' is itself an
eligible U in M. The images are cofinal among finite submodules of M'':
lift finitely many generators and take the finite submodule they generate
in M. Applying L gives short exact sequences. Taking their directed unions
is exact, as can be checked on any element in a finite stage. The resulting
sequence is precisely the sequence obtained by applying Lbar. Thus Lbar
is exact.

For a family (M_i), every finite submodule of direct-sum_i M_i lies in
a finite sum of finite submodules U_i contained in M_i. These finite sums
are cofinal in the defining system. Since L preserves finite direct sums,
taking unions gives

    Lbar(direct-sum_i M_i) = direct-sum_i Lbar(M_i)

naturally. In particular Lbar preserves arbitrary direct sums.
It also preserves filtered colimits: any such colimit is the cokernel
of the standard pair-difference map from the direct sum indexed by the
diagram's arrows to the direct sum indexed by its objects. Exactness and
preservation of direct sums preserve this cokernel presentation.

## 4. A general dimension estimate

Let U_0=L(Lambda), put d=dim_k U_0, and let M have infinite dimension
kappa. Full faithfulness ensures U_0 is nonzero, so d is a positive
finite integer. A basis of M gives a surjection Lambda^(kappa) -> M.
Exactness and preservation of direct sums give a surjection

    U_0^(kappa) -> Lbar(M),

and therefore dim Lbar(M)<=d kappa=kappa.

For the reverse bound use the regular module as a test object. There are
k-linear identifications and an inclusion

    M = Hom_Lambda(Lambda,M)
      = Hom_Gamma(U_0,Lbar(M))
      contained in Hom_k(U_0,Lbar(M)).

If mu=dim_k Lbar(M), this gives kappa<=d mu. In particular mu is infinite,
and d mu=mu. Combining the bounds gives mu=kappa.

This works for every infinite-dimensional M. It replaces the separate
Kronecker dimension calculation using the images of its two simple modules.

## 5. Application to the large-indecomposable proof

The previously audited structural input gives a finite-dimensional tame
concealed algebra Gamma and a k-linear fully faithful exact functor
mod kK_2 -> mod Gamma. Apply the construction above to a large Kronecker
brick T. Then Y=Lbar(T) has End_Gamma(Y)=k and dim_k Y=dim_k T.
Extension by zero to the finite convex subcategory's ambient cover remains
the same as in the original proof.

Combined with the [finite-block push-down argument](2026-09-10-200823-covering-push-down-by-finite-blocks.md), the infinite-module
part of this case now consists of:

1. extend the finite embedding by unions;
2. preserve the brick and its infinite dimension by full faithfulness and
   the regular-module estimate;
3. extend by zero and apply the finite-block nilpotence lemma downstairs.

The finite tame concealed embedding and the covering remain structural
inputs. No new classification or literature claim is made.

## Canonical implications

This is an agent proof, not owner-checked. It supplies an alternative proof
of the embedding extension and strengthens its recorded dimension statement
to all infinite-dimensional modules. It replaces the Eilenberg--Watts and
double-limit route in Section 5 of
[the original note](2026-09-06-095743-large-indecomposables-by-coverings.md).
The hypotheses and conclusion of Claim 1 remain unchanged.

The extension argument is recorded here as a proof ingredient, without a
separate catalog claim or a novelty assertion. No computation is used, and
the manuscript and its writing state remain unchanged.
