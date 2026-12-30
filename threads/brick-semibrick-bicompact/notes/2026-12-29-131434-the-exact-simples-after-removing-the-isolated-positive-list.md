# The exact simple objects after removing the isolated positive list

Date: 2026-12-29T13:14:34+09:00
Agent: OpenAI Codex, brick subagent, 2026-12-29 campaign
Status: proved/agent, pending owner check.

Continue the notation of [the orthogonal lists](2026-12-29-124702-orthogonal-lists-and-the-shortest-compatible-successor.md) and
[partial extensions](2026-12-29-124702-the-sign-of-every-partial-extension-by-the-orthogonal-positive-list.md). Thus W=Filt 𝒫 and

    H = g ∩ d^⊥,       H′ = g ∩ (d′)^⊥,       d′ = d∨tors 𝒫.

A simple in one of these categories means an exact simple, with
the inherited ordinary short exact sequences. We use the fact
that a map from a g-object to W has kernel in g and image in W,
and a map from W to a d^⊥-object has image in W and cokernel in
d^⊥. These follow from the two one-factor steps in (2) of the
orthogonal lists note by induction in W.

## The two lists of simples

Every exact simple of H or H′ is a brick, in t or f. In H the
t-simples are precisely the members of 𝒫. All its other simples
are orthogonal in both directions to 𝒫. Write Σ for this list of
other simples. It is finite by the finite partner property in 𝒦.

For U∈Σ form the representing W-object J_U of Ext¹(−,U) and
write E_R(U) for the extension of R by U given by inclusion for
a W-subobject R⊂J_U. Then

    {exact simples of H′} = {E_R(U) : U∈Σ, R⊂J_U in W}.            (1)

Every J_U has a finite distributive subobject lattice, with different
subobjects having different composition classes. A member E_R(U)
of (1) lies in t if p(R)>p(U), and in f if p(R)<p(U). Equality
never occurs. Here p(0)=0. For morphisms between members we have

    Hom(E_R(U),E_T(V)) ≅ {a:U→V : J_a(R)⊆T}.                    (2)

In particular over each fixed U the arrows record precisely
inclusions of the subobjects. There are no repetitions in (1).
This description uses all exact simples, including those that
are not themselves labels at the strict cut.

## The proof

For an exact simple X in H take its t-radical and f-quotient.
Both belong to H, so one must vanish. The same argument works
for H′. A nonzero map u:X→Y between H-simples has kernel in g^⊥.
Indeed if its kernel contains a nonzero g-subobject, remove its
entire g-radical from X. The resulting quotient is an extension
of the image of u by an object of g^⊥⊂d^⊥, hence belongs to H,
which is impossible. Dually the cokernel lies in d. As a result
θ[Y]≥θ[X], with strict inequality unless u is invertible. This
proves brickness and applies equally to H′ with d replaced by d′.

Every nonzero map from X∈H to P∈𝒫 is epic with kernel in H,
and every nonzero map P→X is monic with cokernel in H. Hence
𝒫 consists of isolated H-simples. Every t-object in H admits a
nonzero map to 𝒫 if nonzero, since it does not belong to d.
This proves the description of the H-simples.

For any nonzero X∈H′, (2) of the orthogonal lists note gives

    0 → A → X → B → 0,      A∈H,    B∈W,    Hom(A,W)=0.

Also Hom(W,A)=0 by membership in H′. In particular A is nonzero.
The extension class represents a monomorphism B→J_A since a
nonzero kernel would lift into X.

We claim X is H′-simple exactly when A is H-simple. Suppose first
that A is H-simple and take a short exact sequence

    0 → Y → X → Z → 0

in H′. For the map Y→B, its kernel Y∩A is in g and its image
is in W. Thus Y∩A and A/(Y∩A) lie in H since the latter embeds
into Z. If Y∩A=0, then Y∈W, forcing Y=0. Otherwise Y contains
A, so Z is a W-quotient by a W-subobject and is zero.

Conversely suppose 0⊊K⊊A with K and A/K in H. Then X/K is
in H by extension closure. Remove its maximal W-subobject as
in (2) of the orthogonal lists note, leaving Z∈H′. Here Z is
nonzero, since otherwise A/K⊂X/K would belong to W by the
g-image test, contradicting Hom(A,W)=0. The kernel Y of X→Z
is an extension of a W-object by K, hence in g, and a subobject
of X, hence in (d′)^⊥. This contradicts H′-simplicity.

For U∈Σ and any subobject R as in (1), the middle E_R lies in H
and receives no nonzero map from W by representability. Thus it
belongs to H′, and the equivalence just proved gives (1). The
universal mapping property gives (2), as in the partial extensions
note. The same equal-class argument as there gives the subobject
lattice description. Finally sign purity, proved at the start,
gives the assertions involving p.

## The exact category on the orthogonal part

Put D=H∩{}^⊥𝒫∩𝒫^⊥. There are two full realizations of D in
smaller finite module categories, both with exactly n−|𝒫| simple
types. The first realizes D as a torsion-free class, the second as
a torsion class. Their two inherited exact structures agree, and
a sequence A₁→A→A₂ in D is short exact for this structure if and
only if the first map is an ordinary monomorphism, the second an
ordinary epimorphism, their composite zero, and

    ker(A→A₂) / image(A₁→A) ∈ W.                                 (3)

In particular its exact simples are precisely Σ. These structures
can differ from the ordinary inherited short exact sequences of D.

Indeed H is a torsion-free class in the finite tilted heart at g
and H[1] is a torsion class in the finite tilted heart at d by
the [standard HRS interval correspondence](2026-12-22-222148-compact-images-in-intersections-of-hearts-and-local-approximations.md). In the upper heart W
is Serre, while in the lower heart W[1] is Serre. In each case
delete its simple vertices by the idempotent functor M↦eM,
where e is the sum of all the other primitive idempotents in
the basic algebra of the finite heart. This functor is exact and
has the usual left and right adjoints Ce⊗_{eCe}− and
Hom_{eCe}(eC,−) for the ambient basic algebra C. Its restriction
to objects with neither subobjects nor quotients in the deleted
Serre subcategory is an equivalence to the corner module category.
The inverse takes the image of the natural map from the left to
the right adjoint. Indeed after applying e the map is the identity.
The left adjoint has no quotient in the deleted subcategory and
the right adjoint has no subobject there. The same two facts show
that every object with those two vanishings is the image of this
map, by the adjunction counit and unit.

For the upper heart H is the full inverse image of a torsion-free
class at the corner. To see this let M belong to H and map it
to the right adjoint on eM. Its kernel and cokernel lie in W.
Quotienting by this W-subobject in the upper heart
preserves H since ordinary W-subobjects have quotient in d^⊥.
Any monomorphism from W into H in that heart is ordinary monic,
by the two image tests. Dually one uses kernels of maps to W in
the lower heart. Consequently the right adjoint on eM lies in
the upper torsion-free class and conversely membership of the
adjoint forces membership of M. Its preimage at the corner is
closed under subobjects and extensions by left exactness and
the torsion-free properties. This gives the upper assertion,
and the dual argument gives the lower one.

A kernel-cokernel pair internal to a torsion-free class is short
exact in the ambient module category. Kernels are inherited, and
the cokernel of the kernel of any map is already its ordinary
image since the image belongs to the class. The converse and
the torsion class version follow immediately. Thus the two
structures on D agree, since each consists of its categorical
kernel-cokernel pairs.

For an exact sequence at the upper corner the maps are monic and
epic respectively in the upper heart, since the two possible
defects are in W and the endpoints have no W-subobjects or
quotients. The middle homology lies in W. The lower description
has the same properties after shifting. The lower monomorphism
is monic on ordinary degree −1 cohomology and the upper epimorphism
is epic on ordinary degree zero cohomology. Consequently the
ordinary maps have the indicated orientations. In the upper
heart the kernel of the second map and the image of the first
are then the ordinary kernel and image, by the cohomology
sequence, giving (3). Conversely (3) gives the required exact
sequence at the corner since the two ordinary sequences through
the kernel have terms in H.

Finally an H-simple in D is simple for (3) since a nontrivial
such sequence would give a nontrivial H-filtration. An
H-decomposition of an object in D into two nonzero terms stays
nontrivial after the upper corner functor. Indeed neither end
can be in W because of the two Hom vanishings. This proves the
simple list assertion.

## Subobjects and the two signs

For A∈D and R⊂J_A use X=E_R(A) as above. Every nonzero member
of H′ is obtained this way. The following rule describes its
ordinary subobjects with subobject and quotient both in H′.

Take a short exact sequence A₁→A→A₂ in the exact structure (3),
with maps i,p. Put

    R₁=J_i⁻¹(R),    R₂=J_p(R).

There is an ordinary short exact sequence

    0 → E_(R₁)(A₁) → X → E_(R₂)(A₂) → 0.                       (4)

It yields the prescribed exact sequence at the corner, and all
short exact sequences in H′ occur this way up to isomorphism.

To check the assertion put K=ker p and T=K/iA₁ in W. Then

    0 → T → J_(A₁) → J_A → J_(A₂)

is exact through J_A.
The map from T is the extension with middle K. Indeed test the
two ordinary sequences through K by a projective generator of W.
It has zero Hom to K,A₁,A,A₂ and zero Ext¹ to T by wideness and
extension closure, giving this exactness by the long exact
sequences. In particular R₁ contains T. Formula (2), which works
without simplicity, gives both maps in (4). On the subextension
with quotient T the first map is the inclusion K→A, by the
description of T and uniqueness. This makes the first map monic
since R₁/T embeds in R. The second is epic because p and R→R₂
are epic. The composite vanishes by uniqueness and the dimensions
give exactness.

Conversely apply the upper corner functor e to a short exact
sequence in H′. The functor takes E_R(A) to eA since it kills
W. This gives a sequence as in (3). A subobject in the upper
heart whose quotient has no W-subobject is determined by its
e-image, since a subobject with the same e-image maps to that
quotient with image in W, necessarily zero. This proves the
last assertion.

For some constant ε>0, if X≠0 and |θ[X]|<ε, then X is a label
at the original strict cut precisely when for **every** nontrivial
sequence in (3) with middle A one has

    θ[A₁]+p(R₁)<0,          θ[A₂]+p(R₂)>0.                      (5)

To see this, use functorial finiteness to choose ε bounding
θ on nonzero d′-objects below by ε and θ on nonzero g^⊥-objects
above by −ε. For the first bound use filtrations by quotients
of one finite generator in t. For the second use subobjects of
a finite cogenerator in f. The forward implication follows from
(4) and the ordinary label conditions.

Conversely a nontrivial decomposition by the t-radical of X
is an exact sequence in H′ and violates (5). Thus X belongs
to t or f. For X∈t suppose Z is a nonzero proper t-subobject.
The quotient X/Z cannot lie in d′ by the small-weight bound.
Take the preimage of its d′-radical to enlarge Z to a proper
t-subobject with quotient in H′. This violates (5). For X∈f
suppose X has a proper nonzero f-quotient with kernel K. Then
K cannot lie in g^⊥ by the same bound. Replace K by its nonzero
g-radical and the quotient is still in f, giving the opposite
violation. This proves the criterion.

## All long labels come from a faithful functor to W

For A∈D put Â=E_(J_A)(A). Consider the full subcategory

    D₀ = {A∈D∩f : Â∈t}.

Then J:D₀→W is faithful and every sufficiently long label X
of either sign has A_X∈D₀ in (3) of the orthogonal lists note.
In particular the subobjects needed for the label problem are in
the range

    0 < p(A_X) < p(J_(A_X)).

Indeed for any A,Z∈D the map on completions gives

    Hom(A,Z) ≅ Hom(Â,Ẑ).

If A∈D₀ and Z∈D∩f, an a:A→Z with J_a=0 therefore extends to
Â→Z. This is zero by the two signs. For the assertion on labels
we have X⊂Â with quotient in W using A=A_X. Thus if X is positive,
Â∈t. For a negative X suppose Â has a nonzero f-quotient F. The
map X→F is nonzero as the cokernel of X⊂Â lies in t. Hence it
is injective. Any noninvertible endomorphism of A has a nonzero
kernel, so after completion its composite X→Â→Â→F cannot be
monic and is zero. Restrict to A and use injectivity of A→F.
The original endomorphism vanishes. This would make A a brick.
But there are only finitely many bricks in D, and for each such
A the size |X| is bounded by |A|+|J_A|. Thus no sufficiently
long negative gives this exception.

In the strict tilted heart h=f[1]∗t, every A∈D₀ gives an exact
sequence

    0 → Â → J_A → A[1] → 0.

Here Â has no maps or first extensions from W, and A[1] has no
maps or first extensions to W. For the assertion about Â the
Hom vanishing follows from representability. Any extension of
a W-object by Â has quotient by A in W. The latter object has
a map to J_A restricting to the identity on J_A by the defining
property of Â, so this quotient extension splits. The injection
Ext¹(W,Â)→Ext¹(W,J_A), from the universal class, proves vanishing.
The tests at A[1] are immediate. For A,Z∈D₀ the image of
Hom(A,Z) in Hom(J_A,J_Z) therefore consists exactly of the
maps carrying Â into Ẑ in h. Indeed take the induced map on
the quotients in h and use the universal extension classes.

Finally X=E_R(A) has the following description by subobjects
in h. Write tX and fX for the two parts at the strict cut.

    0 → tX → R⊕Â → J_A → (fX)[1] → 0.

The middle map is the difference of the inclusions. This follows
by taking tilted cohomology of the ordinary pullback sequence.
Thus a positive X is the intersection of the two subobjects
whose sum is all of J_A. For a negative X they are disjoint and
the quotient by the sum is X[1].

## Two bounds on maps between simple objects of D

Take distinct U,V∈Σ and 0≠a:U→V. Then

    p(ker J_a)   < θ[V]−θ[U],
    p(coker J_a) < θ[Ṽ]−θ[Ũ].

Indeed (2) gives a nonzero map E_(ker J_a)(U)→V and a nonzero
map Ũ→E_(image J_a)(V). Both are between nonisomorphic exact
simples of H′. Use the strict θ-increase on such arrows.

In particular hom(U,V)≤1 if the first difference is at most
min_{P∈𝒫} p(P) and J_U≠0. Every nonzero J_a must then be monic.
The possible images form a finite list because J_V has finite
subobject lattice, so one fixed image contains the images of
all maps. Indeed the linear space of a is a finite union of
the corresponding linear subspaces, and the field is infinite.
A pencil of isomorphisms onto this fixed nonzero image is
impossible over an algebraically closed field by the determinant.
Dually the second difference at most this minimum and J_V≠0 give
the same conclusion, using the finitely many kernels instead.
