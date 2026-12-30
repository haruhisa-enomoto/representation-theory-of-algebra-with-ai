# Uniform quotients preserving size and distinguished by a simple module

Date: 2026-12-22T07:10:20+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Use ℬ, ℋ, L, Λ, M and the normalized sizes from the
[small quotient construction](2026-12-22-070921-small-quotients-detecting-modules-over-a-locally-matricial-algebra.md). In particular
ℬ is the Serre simple quotient at a maximal wide interval avoiding
functorially finite points and ℋ=Ind ℬ. Write κ=|k|^{ℵ₀}.

## Sizes of finitely generated objects

For a finitely generated U in ℋ set

    λ*(U) = inf{ λ(X) : X∈ℬ admits an epimorphism to U }.

If X→U is one such epimorphism with kernel K, then

    λ*(U) = λ(X) − sup_{Y⊆K, Y∈ℬ} λ(Y).                      (1)

Indeed the right side bounds the left side from above.
Pull any other finitely presented cover back to X as in the
[small cover argument](2026-12-22-070517-common-small-subobjects-and-one-injective-envelope-for-all-finite-presentations.md#a-simple-as-a-limit-of-epimorphisms).
One of the indicated quotients of X is a subquotient of that
cover, giving the reverse bound. In particular (1) is computed
along any increasing exhaustion of K by finitely presented
subobjects. The function is monotone on finitely generated
subobjects. To see this lift such a subobject to a finitely
presented subobject of any given cover with exactly that image,
by finite generation inside the directed union. All simples
have size zero by the same small cover argument.

## The result

Every nonzero X∈ℬ has **κ uniform quotients** U in ℋ with
pairwise nonisomorphic injective envelopes. Uniform means that
any two nonzero subobjects meet nontrivially. Each quotient
can be taken to satisfy, for any given ε>0,

    λ*(U) > λ(X) − ε,
    λ*(Y) > 0 for every nonzero finitely generated Y⊆U,        (2)

simultaneously for all normalized sizes. In particular there
is no simple subobject. For the same fixed M each U can be
assigned a different simple right Λ-module V, with

    M(Y) → M(U) ≅ V    an isomorphism for every 0≠Y⊆U.         (3)

So every nonzero subobject of U has the same value under M.
This is compatible with the common envelope theorem for X
itself. That theorem concerns the finitely presented objects,
while the kernels producing U here are infinite unions.

## A finite reduction for families of images

Let E⊆Hom_ℬ(P,X) be a finite-dimensional k-space. There is a
finite list of nonzero Q and finite-dimensional spaces

    H ⊆ Hom_ℬ(Q,X)

in which every nonzero member is monic, such that the image
of every nonzero member of E **contains** the image of some
nonzero member of one of the H.

Use induction on dim E, ignoring a zero family. First factor
out the common kernel, obtained from a finite basis. If a
nonzero member is not monic let K be its nonzero kernel.
Restrict the family to K. The resulting space has smaller
dimension, as does the subspace vanishing on K since the
common kernel was zero. Apply induction to these two spaces,
using the whole domain for the second one. This proves the
assertion. In particular images of nonzero members have
uniformly positive size, even taking the minimum over all
normalized sizes. This uses compactness and faithfulness on
each of the finitely many Q.

## The simple modules used in the construction

Take the right module V over Λ obtained as a union of the
natural row modules over the stages, tensoring each vector
with (1,α_i) at the next stage, for a sequence α with entries
in L. It is simple and faithful, and for any finite list
of L-independent vectors multiplication by an element of Λ
can give any prescribed images simultaneously. Use a common
matrix stage to see all these statements. As in the
[spectral category construction](2026-12-22-022347-spectral-categories-of-arbitrary-countable-algebras-in-a-single-class.md#making-the-copies-disjoint),
two such modules are isomorphic only if the sequences agree
eventually. Indeed the image of the initial vector at a fixed
stage must be killed by the same matrices on every later
individual tensor position. Repeating each coordinate
infinitely often gives κ inequivalent sequences.
Fix 0≠v∈V.

## One step retaining a chosen generator

Suppose 0≠Z∈ℬ, z∈M(Z) and

    ann_Λ z ⊆ ann_Λ v.                                         (4)

Fix any finite list of elements in M(Z), a finite list of
elements of ann_Λ v, a finite list of objects P in ℬ and δ>0.
There exists an epimorphism p:Z→Z′ with ‖ker p‖<δ having
the following properties. Denote M(p) by p on elements.

* The element pz still satisfies (4), and the listed elements
  of ann_Λ v kill it. The listed elements of M(Z) map into
  (pz)Λ.
* For **each** nonzero a:P→Z from the listed sources,

      pz ∈ M(im(pa)) ⊆ M(Z′).                                            (5)

Here Hom-finiteness and the finite reduction are essential to
handling all maps at once over an arbitrary field.

Start with the Λ-linear map ψ:zΛ→V sending z to v.
Extend it over the finitely generated submodule containing
also the listed elements by splitting, possible by regularity
as in the small quotient construction. We extend its domain
by only finitely many more generators so that for each family
H:Q→Z from the finite reduction for the indicated sources,
there are finitely many witnesses y_i∈M(Q) with all
M(b)y_i in the domain for b∈H and

    b ↦ ( ψ(M(b)y_i) )_i    injective on H over k.             (6)

Indeed if b≠0 is missed by the present witnesses, the image
of M(b) is isomorphic to M(Q) by left exactness. It cannot
lie in the current finitely generated projective domain by
the free rank assertion of the small quotient construction.
Choose y with M(b)y outside. Add the images at y of a basis
of H to the domain. A linear extension over Λ can be chosen
nonzero on M(b)y. In the split complement its component is
nonzero and a map of that finite projective to V can detect
it by faithfulness, using a free embedding. Use the zero
extension if the value on the old component already suffices.
The dimension of the kernel in (6) decreases, proving
termination. Do this for each of the finitely many H.

Call the final domain D. The L-span of the ψ-values of the
listed elements and all the indicated basis images at the
witnesses has a finite L-basis w_j. Choose c_j∈Λ with
v c_j=w_j. Define c(w)=Σ c_j t_j when w=Σ w_j t_j with t_j∈L.
Choose d_j∈Λ with w_i d_j=δ_{ij}v for all i. Impose in D
just the following finitely many relations:

    x = z c(ψ(x))          for the listed elements and
                           the basis images at the witnesses,
    z c_i d_j = δ_{ij} z,
    z r = 0                for the listed r∈ann_Λ v.

Their right span N of differences lies in ker ψ. Apply
(1) of the small quotient construction with D,N to obtain p.
Since D/N maps to V sending the class of z to v, we have
(4) at pz. For b≠0 in H choose a witness giving a nonzero
value in (6). The corresponding image after p is pz times
c(w) in the notation for the linear section, with w≠0.
Multiplying by a suitable d_j and then by a central scalar
recovers pz. Thus pz belongs to im M(pb) for every such b.

For an arbitrary nonzero a use im(pb)⊆im(pa) for the
monomorphism b given by the reduction. Left exactness on
the inclusion of images gives (5).

## Iteration

Use the countable list of nonzero detecting objects P_i of
the common envelope theorem. Starting with Z₀=X, choose
z₀∈M(X) generating a free rank-one submodule. Use successive
steps Z_n→Z_{n+1}, keeping z_{n+1} the image of z_n. At
step n test the first n+1 sources. Also impose the first
n+1 relations from a countable k-basis of ann_Λ v. Finally
take the images of the first n+1 vectors from fixed countable
k-bases of M(Z_i) for i≤n.

Choose an initial positive budget smaller than ε and than
min λ(X). At each step spend less than half the budget.
Choose the next budget at most half the old one, small
enough also to be less than half a positive lower bound
on the sizes of the nonzero images of all composites
P_i→Z_n→Z_{n+1} just tested. Such a bound exists by the
finite reduction applied to the spaces of composites.
Empty lists need no bound. Thus even the total remaining
loss leaves all those images of positive size in the limit
by (1), applied to each image and the increasing kernels.
The same argument for X gives the first part of (2).

Let U be the colimit. Since M preserves filtered colimits,
M(U) is generated by the image of z₀, with annihilator
exactly ann_Λ v by (4) and the relations. Thus M(U)≅V.
Every nonzero subobject Y receives a nonzero map from some
P_i. Factor its composite to U at a stage testing this
source. By (5) and passage to the image in U, M(Y) contains
the generating vector. The positive size bound for the
surviving image proves the rest of (2) by monotonicity.
Left exactness preserves intersections, so (3) proves
uniformity. Finally isomorphic envelopes would give
isomorphic nonzero subobjects by essentiality. Applying
(3) identifies their simple right modules. This proves
all the assertions.
