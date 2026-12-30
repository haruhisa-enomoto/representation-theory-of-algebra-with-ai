# First extensions from either resolution of a compatible pair

Date: 2026-12-29T14:56:22+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Use an arbitrary extriangulated hull B with matched finite families
T,U, the least bimodule K and the additive category H of compatible
pairs, as in [the faithful quotients](2026-12-29-145622-classical-tilting-on-the-quotients-acting-faithfully-on-the-common-maps.md). We use the notation
there. There is no dg hypothesis.

There is a canonical bifunctor of first extensions on H. Both
resolutions compute it, and it gives both six-term exact sequences.
A simple sufficient condition for a hereditary extriangulated
structure with this bifunctor is that K be faithful **on either
side**. We give a more general test too. The issue in general is
choosing realizations compatible with all morphisms of extensions.

## 1. Balance

Write t⁻ for the object with all outgoing maps to T over t∈T,
and u⁺ for the object with all incoming maps from U over u∈U.
Thus H(X,t⁻)=L_X(t) and H(u⁺,X)=R_X(u). Use conflations in B

    X ─i_X→ a_X ─f_X→ b_X     by δ_X,       a_X,b_X∈T,
    c_X ─g_X→ d_X ─p_X→ X     by ε_X,       c_X,d_X∈U

presenting the outgoing and incoming submodules. When viewed in H
we always use the minus lifts for a,b and plus lifts for c,d.
Here and below δ_u means the first conflation at u⁺ and ε_t the
second at t⁻. Set

    M_X(t) = ker(𝔼_B(t,X) → 𝔼_B(t,a_X)),
    A_Z(u) = ker(𝔼_B(Z,u) → 𝔼_B(d_Z,u)).

These are intrinsic. For instance the first kernel consists of
extensions killed by pushing along every allowed map from X to T.
Consequently M is covariant and A contravariant on H.

**Theorem.** There are canonical natural identifications

    M_{u⁺}(t) = A_{t⁻}(u) =: E₀(t,u)   inside 𝔼_B(t,u),
    𝔽(Z,X) := M_X ⊗_T L_Z
             ≅ R_X ⊗_U E₀ ⊗_T L_Z
             ≅ R_X ⊗_U A_Z.                                         (1)

In particular

    𝔽(Z,X) = L_Z(b_X) / f_X L_Z(a_X)
           ≅ R_X(c_Z) / R_X(d_Z) g_Z.

Indeed every element of M_X(t) is k*δ_X for some k:t→b_X.
Lift k pₜ∈K(dₜ,b_X) to v∈K(dₜ,a_X) by the surjectivity on K.
Complete (v,k) to a morphism of B-conflations from ε_t to δ_X.
The resulting map s:cₜ→X is allowed since i_X s=v gₜ∈K.
Thus k*δ_X=s_*ε_t. Conversely pushing ε_t along any such s gives
an element of M_X(t), since i_X s∈K extends along gₜ in K.

The kernel consists precisely of the s extending to dₜ by an
allowed map. In fact if s=y gₜ then i_X y gₜ extends in K.
Subtract the extension from i_X y. The difference factors through
pₜ, so is again in K. Hence y is allowed. This proves

    M_X(t) ≅ R_X(cₜ) / R_X(dₜ) gₜ.

Taking X=u⁺ proves the equality defining E₀. Since
U(dₜ,−)→U(cₜ,−) presents E₀(t,−), the isomorphism for general X
is exactly R_X⊗_U E₀→M_X induced by pushforward. Dualize to get
A_Z≅E₀⊗_T L_Z. This proves (1) by associativity. Pullback and
pushforward give a natural comparison

    β : 𝔽(Z,X) → 𝔼_B(Z,X).

As another consequence H/[T⁻]≃Λ by M, with Λ the greatest
iterable defect class. Indeed all such presentations occur.
A module map lifts to a square and then to a map of first terms
preserving L. A map kills M precisely when it kills δ_X, hence
factors through i_X. This is a factorization in H since every
map from a minus lift of T is allowed. The other quotient has
the dual description.

## 2. Sequences and their two tests

Call a pair X ─j→ Y ─q→ Z in H admissible here if it underlies
a B-conflation and both

    L_Y → L_X,                  R_Y → R_Z                            (2)

are onto. This definition concerns pairs of arrows only.
The two resolutions in §1 are admissible by the surjectivities
on K. In any admissible pair j,q are weak kernel and weak
cokernel in H by the ordinary factorization in B and (2).

**An H-map j starts such a pair iff it is a B-inflation surjective
on L. Its completion can use any given B-conflation starting with
j.** There is a dual assertion for q.

For the proof take X→Y→Z in B and prescribe R_Z to be the image
of R_Y under q. Its generator is the deflation q p_Y. By the
composition axiom for deflations we can use a diagram

    c_Y → d_Y → Y
     ↓     ‖    ↓ q
    c_Z → d_Y → Z

with conflation c_Y→c_Z ─v→ X, and g_Z:c_Z→d_Y satisfying
p_Y g_Z=j v. In particular c_Z∈U by inflation closure.
The map v lifts every r∈R_X. Indeed j r lifts along p_Y to m.
In the composition diagram c_Y→c_Z→X represents j*ε_Y.
So r lifts to r′ into c_Z and m−g_Z r′ factors through c_Y.

To see that R_Z defines a compatible pair, test surjectivity
of K(d_Y,−)→K(c_Z,−) as in the [object criterion](2026-12-29-135003-a-hereditary-exact-category-over-the-common-hull.md#2-objects-described-by-ordinary-compositions).
Restrict an allowed map c_Z→t to c_Y and extend in K to d_Y.
Subtracting this extension leaves a map h v. Since every r lifts
along v we have h∈L_X. Extend h to L_Y by hypothesis and use
p_Y. This proves the required surjectivity, giving the assertion.
The completion at the new end is forced by the specified image.
Dually L_X is the image of L_Y for a prescribed last map.

It follows already that admissible first maps compose, as do
admissible last maps. More precisely **the diagrams of the two
composition axioms in B lift on all their objects and arrows**.
For successive first maps X→Y→C with last terms Z,N, use the
ambient composition diagram. Give the last term W of X→C→W
the prescribed R_W. In Z→W→N both maps preserve incoming maps
by surjectivity from Y and C, and R_W→R_N is onto. Every map
in L_Z extends to W. Indeed choose l∈L_C extending the pullback
of h∈L_Z to Y. Since Z→W→N represents the pushforward of the
second extension along Y→Z, the map h extends to W in B. After
restriction to C the difference from l kills Y, so factors through
N. Subtract the corresponding map through W→N from the extension.
Now its restriction to C equals l, proving membership in L_W by
surjectivity on R. The dual proof gives the other composition
diagram.

## 3. Realizing a class and the two exact sequences

For k∈L_Z(b_X) take a pullback of δ_X along k in B with
a homotopy cartesian square. Thus we have

    X ─j→ Y ─q→ Z       by k*δ_X,       w:Y→a_X,       w j=i_X,
    Y ─(w,q)ᵗ→ a_X⊕Z ─(f_X,−k)→ b_X       by j_*δ_X.                (3)

Conversely given the first conflation and w extending i_X, there
is a k giving (3). We use [Zhang–Lu–Zhang, good completions with
an identity at one end](https://arxiv.org/abs/2604.22186v1)
(source lines 790–831,
parts (1)′ and (2)′, and lines 656–671).
The signs in (3) use the permutation and negation taking
(−q,w) to (w,q).

Give Y the outgoing maps generated by w and L_Z q. To see that
this works, compose the first arrow of the second line in (3)
with 1⊕i_Z and apply the composition axiom. The extension between
b_X and b_Z is split since k extends along i_Z. Thus Y has a
presentation

    Y → a_X ⊕ a_Z ─F→ b_X ⊕ b_Z,      F = [ f_X   −h  ]
                                             [  0    f_Z ],           (4)
    h i_Z = k.

This passes the surjectivity test on K by triangularity. It
gives the indicated outgoing maps so defines an object of H.
Then j,q are H-maps, L_Y→L_X is onto and so is R_Y→R_Z. For
the latter lift k r for r∈R_Z(u) in K along f_X and use the
weak kernel in (3) to obtain the required lift into Y. It is
allowed by its composites with w and L_Z q.

Conversely for an admissible pair and a B-extension realizing it,
lift i_X to w in L_Y and use the converse in (3). We get
k∈L_Z(b_X), since k q=f_X w is allowed and R_Y→R_Z is onto.
The indicated generators give the original L_Y. Indeed after
correcting the restriction to X by a multiple of w, the remaining
map factors through q, necessarily via an element in L_Z by (2).

Call the class in 𝔽(Z,X) of this k the class from (3), denoted
η. Its image under β is the given B-extension. For every W∈H we
have exact sequences

    H(W,X) → H(W,Y) → H(W,Z) → 𝔽(W,X) → 𝔽(W,Y) → 𝔽(W,Z) → 0,
    H(Z,W) → H(Y,W) → H(X,W) → 𝔽(Z,W) → 𝔽(Y,W) → 𝔽(X,W) → 0,

where the connecting maps use η.

Here are the details at Hom. A map s:W→Z lifts to Y iff k s
lifts to a_X in H, by (3) and the generators of L_Y. For a map
x:X→W choose a morphism (x,v,b) from δ_X to δ_W by extending
i_W x along i_X. The condition x_*η=0 reads

    b k = f_W l          for some l∈L_Z(a_W).

Then f_W(v,−l)=b(f_X,−k) gives a map Y→W by completing the square
of deflations. It is allowed since its composite with i_W is
v w−l q. Its restriction to X and x push δ_X to the same class,
by the second line of (3). Thus the difference factors through
i_X and can be corrected through w. Conversely if x extends by
y:Y→W write i_W y=v′w+l′q with l′ allowed. Complete
(y,(v′,l′)) on the first maps of the second line of (3) and
δ_W to a morphism of conflations. Its third component b′ gives
b′*δ_W=x_*δ_X and b′ k=−f_W l′. This proves the converse.

For the first tail use (4) on the defects M. The inclusion of
b_X induces M(j) and projection to b_Z induces M(q) by the
composition axiom and (3). Thus after tensoring with L_W the
three terms are the cokernels of f_X, F, f_Z evaluated on L_W.
The kernel at the first cokernel is the image under h of elements
of L_W(a_Z) killed by f_Z. These factor through i_Z by maps W→Z
in H, giving exactly the connecting image. For the second tail
apply M_W⊗− to the presentations of L_Z,L_Y,L_X. Now the kernel
at the first cokernel is induced by applying M_W(h) to elements
of M_W(b_X) killed on a_X. Such an element is an extension
b*δ_W which equals x_*δ_X for some x:X→W by exactness in B.
The map x is allowed since i_W x kills δ_X and hence factors
through i_X. This gives exactly the second connecting image.
Exactness at the other two cokernels in each line follows
directly from the triangular matrix.

## 4. When this gives a hereditary extriangulated structure

Use the exact category D_T of [the faithful quotients](2026-12-29-145622-classical-tilting-on-the-quotients-acting-faithfully-on-the-common-maps.md).
There is another natural comparison

    λ : 𝔽(Z,X) → Ext¹_{D_T}(L̄_X,L̄_Z).

It takes k to its class modulo f_X after reduction. This is
well defined and natural by the projective presentations in
that note. Indeed maps lift to squares by completing the
commutative square on the first arrows, and the map at b_X
implements the pushforward on M_X. The comparison is onto.
In (3) the image is exactly the class of the short exact sequence

    0 → L̄_Z → L̄_Y → L̄_X → 0,

by the projective presentation (4), with the convention of
pushing out the first syzygy sequence along k.

**Theorem.** Suppose the two maps β and λ are jointly injective
on each 𝔽(Z,X). Then H has a hereditary extriangulated structure
with extension bifunctor 𝔽, the admissible pairs as conflations,
projectives U⁺ and injectives T⁻. The functors to B and D_Tᵒᵖ
are extriangulated. It suffices that K be faithful on T or on U.

Indeed for an admissible pair and a fixed B-extension the class
η from (3) is forced by the two images. All triples of H-maps
which are morphisms of the corresponding B-extriangles therefore
respect the classes in 𝔽, by naturality of the module extensions.

**Lifting a morphism of extensions.** Take η,η′ from (3) with
data k,w,j,q and k′,w′,j′,q′. Given x:X→X′ and z:Z→Z′ with
x_*η=z*η′, choose (x,v,b) between δ_X and δ_X′. Then

    b k − k′ z = f_X′ l,         l∈L_Z(a_X′).

First lift x,z to y:Y→Y′ in B, possible by β. Write

    w′ y − v w + l q = s q            for some s:Z→a_X′.

This is possible by restriction to X. We have f_X′ s q=0,
so (3) gives f_X′ s=t k with t f_X=0, absorbing a sign in t.
Consequently f_X′ s is allowed and t kills K since f_X is onto
on K. The class of f_X′ s in 𝔽(Z,X′) is killed by β because of
the factorization through f_X′ and by λ because t vanishes
in T₀. By joint injectivity f_X′ s=f_X′ l₀ with l₀ allowed.
Thus s−l₀=i_X′ r. Replacing y by y−j′r q keeps both squares
and makes w′ y allowed. Since q′ y=z q we have an H-map.

This also proves independence of the realization of a class.
For identity end maps the middle comparison is an isomorphism
in B. Its pullback on L gives equality, by the formula for w′ y,
the common generators and the use of the same i_X at both ends.
It is therefore invertible in H. Direct sums and the split class
follow by taking direct sums in (3) and k=0. A change of generators
adds split pairs after minimalization and gives the same realization.
More explicitly, for two different choices use comparison maps on
a_X extending the identity at X in each direction. In the displayed
formula the image of v w then generates modulo L_Z q. Indeed an
inverse comparison v′ on the first terms gives v′v−1 factoring
through f_X, and f_X w=k q.

For the two square axioms complete the square in B. A last map
obtained this way preserves R by surjectivity from the middle,
and a first map preserves L by the dual argument. The comparison
of classes in the first paragraph applies. For the composition
axioms use §2 and the same comparison on all three morphisms
of extriangles in each diagram. This proves all the axioms.
The two admissible resolutions and (2) identify the projectives
and injectives and prove heredity.

If K is faithful on T then T₀=T and λ is an isomorphism by (1)
and the length-one resolution of L_X. If it is faithful on U
use the same proof in the opposite category. In fact the two
reductions of (1) agree. The map between them on E₀(t,u) is
given by the short exact sequence obtained by pulling the
reduced first resolution of u back along t→bᵤ or pushing the
second resolution of t out along cₜ→u. The square (v,k) in §1
gives a morphism between the two reduced resolutions with these
end maps. Hence the two calculations agree there, and therefore
on (1) by naturality and the tensor description.

If T acts faithfully, L:H→D_Tᵒᵖ is also full with square-zero
kernel. Fullness follows by lifting to projective presentations
and completing the square of deflations in B. For a map x in
the kernel, i_X′ x=0. Complete (x,0) on first arrows to a
morphism of conflations with last map b. Then b f_X=0 implies
b=0 by faithfulness, so x factors through i_X. This proves the
square-zero assertion by composing two such maps.

The [dg realization](2026-12-29-141237-matching-by-a-perfect-equivalence-and-the-intersection-of-two-categories-of-presentations.md)
gives the hereditary structure without this test when an
enhancement is available. For completely general input we have
proved the two computations (1), the exact sequences and the
composition diagrams. Joint injectivity is only a sufficient
condition. No general assertion of uniqueness of a lift of a
class in (3) is made here.

The [universal property of the exact category](2026-12-29-145622-the-universal-exact-category-of-a-hereditary-extriangulated-category.md) uses only
the unconditional statements of §§1–3 and surjectivity of λ.
