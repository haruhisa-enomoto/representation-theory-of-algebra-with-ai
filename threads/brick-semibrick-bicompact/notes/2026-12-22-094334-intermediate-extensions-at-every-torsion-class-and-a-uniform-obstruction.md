# Intermediate extensions at every torsion class and a uniform obstruction

Date: 2026-12-22T09:43:34+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Keep A,I=[u,s],W=s∩u^⊥,F,K=FeF,R=eFe,J,C,Q and the
adjunction λ⊣r of the [quotient theorem](2026-12-22-094116-a-module-category-generated-by-one-simple-after-removing-the-finite-types.md).
In particular A is E-finite over an arbitrary field, I
is maximal avoiding functorially finite points, and R is
a simple locally finite-dimensional algebra. Use τ_t for
the torsion radical of Gen t in Mod A, and q_t:H_t→Q
for the localization. We use ordinary k-duality D.

## A finite presentation for the upper extension

There is an R-A-bimodule T finitely presented on the left,
with a canonical epimorphism and identifications

    T ↠ eF,         ker = sing T,            T⊗_A F ≅ eF.       (1)

For an arbitrary left R-module X put

    U_u(X) = J(X) ⊆ C(X) ⊆ U_s(X) = Hom_R(T,X),
    U_t(X)/J(X) = τ_t (U_s(X)/J(X))         for u⊆t⊆s.         (2)

All inclusions and identifications are natural. Then
U_t(X)[1] is the **unique** lift of rX to H_t with neither
a nonzero subobject nor a nonzero quotient in ker q_t,
up to unique isomorphism over rX. Moreover

* U_s(X)/J(X)∈Ind W. For X in the [class 𝒟_R](2026-12-22-092708-intermediate-and-upper-extension-at-the-simple-corner.md),
  including all regular X, U_s(X)=C(X). On simples this
  gives the original family of infinite bricks.
* U_t is fully faithful into A-modules, preserves filtered
  colimits and carries pure sequences to pure sequences.
  At t∩W functorially finite in W it also preserves products.
* U_s(X) is the universal extension by Ind W of J(X), and
  of C(X). The inclusion of C(X) is the sum of the images
  of **all** maps from F-modules into U_s(X). We have
  D(sing T)∈Ind W.

## When all extensions lift exactly

The following are equivalent.

1. Every W-simple has bounded multiplicity at the lower
   endpoint, or equivalently at the upper one.
2. F is simple.
3. At **some** t∈I the functor U_t preserves cokernels.
4. At **every** t∈I the functor X↦U_t(X)[1] is exact into
   H_t and its image is closed under all subobjects and
   quotients there.

In this case all U_t agree with the ordinary Morita
equivalence followed by restriction along A→F. Otherwise
there is a **single map between finite free R-modules**
whose cokernel no U_t preserves. A single short exact
sequence of countably presented R-modules fails to lift
exactly in every H_t. This is a statement about all
R-modules. The [pure transport theorem](2026-12-22-021703-pure-transport-and-universal-extensions-by-a-wide-subcategory.md)
still gives exact lifts throughout the interval on
regular R-modules.

## Construction

J(X) lies in the common core D(I) by the
[corner theorem](2026-12-22-091532-a-simple-corner-and-regular-modules-for-every-infinite-semibrick.md). Thus it has no maps from
s or to u^⊥ on finite tests. In particular it has no maps
in either direction with Ind W, using a finite cogenerator
for W on outgoing maps. Take its universal extension
U=U_s(X) by Ind W from the pure transport theorem. That
construction works for all s-free modules. Recall that

    U/J(X)∈Ind W,          Hom_A(Ind W,U)=Ext¹_A(Ind W,U)=0.

We also have U∈s^⊥. Thus U[1] is the right section of
rX at u, where the kernel is (Ind W)[1]. The embedding
J(X)⊆C(X) has quotient killed by K, hence in Ind W, and
C(X) has no nonzero submodule there by the corner
adjunction and stability of finite W-submodules. It follows
that this embedding extends to a unique comparison C(X)→U
fixing J(X), and this comparison is monic. Indeed the
vanishings on U give existence and uniqueness, and the
kernel would belong to Ind W. The same description gives
U as the universal extension of C(X). For X∈𝒟_R the
comparison is invertible by the upper extension theorem.

More precisely for any F-module Y, adjunction gives

    Hom_A(Y,U) = Hom_Q(q_u(Y[1]),rX)
               = Hom_R(eY,X) = Hom_F(Y,C(X)).

The identifications are induced by the comparison, as can
be checked by applying e to the maps with target C(X).
Also any A-module V has

    Hom_A(V,U) = Hom_R(λ q_u((V/τ_u V)[1]), X).                 (3)

In particular take T=λ q_u((A/τ_u A)[1]), finitely presented
on the left by the quotient theorem. The right A-action comes
from right multiplications. This represents U as in (2),
including its left A-action. The comparison C→U corresponds
to an epimorphism T→eF of bimodules by Yoneda. It induces
the asserted isomorphism after tensoring with F by the
formula on Y=F and the action on its right multiplications.
The kernel is precisely sing T. Indeed eF embeds into a
finite sum of copies of R by the [finite presentation
argument](2026-12-22-092157-the-two-kernels-of-a-finite-presentation-over-an-operator-algebra.md), and every map T→R factors through
eF since C(R)=U_s(R). Finally take X=D(R_R), the dual
of the right regular module. The quotient U/C at X
identifies with D(sing T), proving its membership in Ind W.

## Intermediate lifts

In Ind W the trace of Gen t agrees with the radical for
w=t∩W. Indeed the images in Ind W of finite sources in t
are in W, since they are also u-free. Consequently (2)
has the prescribed endpoints. We have U/U_t(X)∈t^⊥,
and U_t(X)∈s^⊥ by inclusion in U. Thus U_t(X)[1] has
image rX in Q. Here we use that q_t on shifts of s-free
modules is identified with q_u on the same shifts, by
[change of heart and filtered colimits](2026-12-22-015934-simple-objects-represent-all-classes-of-the-injective-spectrum.md).

There are no maps from the kernel of q_t to U_t(X)[1].
For the shifted part use s-freeness. For B∈t∩W use
Ext¹_A(B,U)=0 and Hom_A(B,U/U_t(X))=0. This suffices
by the small canonical sequences and filtered colimits
of sources. Conversely there are no maps into the kernel.
Only its shifted term can receive a map, by the canonical
sequence. That term comes from an object in Ind W∩t^⊥,
which receives no map from J(X) or from the quotient of
U_t(X) by J(X). This gives uniqueness and full faithfulness
by Serre fractions. For filtered colimits use the formula
by the torsion radical, which commutes with them, and
finite presentation of T and the finite matrix for J.
Thus pure sequences, filtered colimits of split ones, are
preserved. Products follow by the same formula when w
is functorially finite, since then its radical in Ind W
is the trace of one finite module. Here Ind W is closed
under products by its finite algebra model, or by using
a finite generator of W and the test for u-freeness.

## The common map

The first equivalence in the result on exactness is the
[finite visibility theorem](2026-12-22-091445-the-finite-simple-modules-visible-from-one-infinite-brick.md). If F is simple,
then eF is a finitely generated projective left R-module.
The epimorphism in (1) splits and its kernel is finitely
presented and singular. It vanishes by the generator
property in the finite presentation argument. Hence the
two outer functors in (2) agree by Morita equivalence.
The lifted functors are exact. Subquotients lift uniquely
since the quotient image r(R-Mod) is subquotient closed.
In detail lift a subobject in Q using this exact functor.
For any other subobject with the same image, divide the
first by the intersection. The quotient is killed, hence
zero by the no-quotient condition. The second now contains
the first with killed quotient, again zero by the
no-subobject condition on the lifted cokernel.
Also, exactness on short exact sequences of shifts in H_t
implies ordinary exactness by cohomology, proving 4⇒3.

Fix generators w₁,…,w_m of eF on the left over R and
v₁,…,v_n of Fe on the right. Take the row map of left
R-modules

    ∂ : R^{1×m} → R^{1×n},       z ↦ z (w_i v_j)_{ij},

and write Z=coker ∂. In U_t(R) we have

    Fe = J(R) ⊆ U_t(R) ⊆ C(R) = Hom_R(eF,R).

The identifications use U_s(R)=C(R) and the zero left
annihilator in Fe of multiplication by all eF, by absence
of finite-dimensional left ideals of F. The tuple of v_j
in U_t(R)^n maps to zero in U_t(Z). Indeed it already does
so in J(Z) by the matrix formula, evaluating at each w_i.
If U_t preserves this cokernel then there are y_i∈C(R)
such that

    v_j = Σ_i y_i (w_i v_j)             for every j.            (4)

This uses the right R-action on U_t(R) induced by the
functor. The equality extends to every v∈Fe by right
linearity. Evaluating on an arbitrary w∈eF gives

    ( w − Σ_i y_i(w) w_i ) Fe = 0.

The element in parentheses annihilates K on the right,
so is zero by absence of finite-dimensional right ideals.
This is a dual basis for eF. By the [projectivity test](2026-12-22-092819-two-wide-categories-and-the-obstruction-to-products-at-the-upper-endpoint.md)
it follows that K=F, proving 3⇒2.

Finally take the direct sum of the short exact sequences
for the kernel and cokernel of ∂, using im ∂ in the two
sequences. Exactness on this direct sum would imply
preservation of the displayed cokernel. All terms
are countably presented by the countable k-dimension of
R. The middle and right terms are finitely generated.
We do not need finite generation of ker ∂.
