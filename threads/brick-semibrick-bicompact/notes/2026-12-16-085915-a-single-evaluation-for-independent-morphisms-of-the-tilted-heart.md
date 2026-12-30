# A single evaluation for independent morphisms of the tilted heart

Date: 2026-12-16T08:59:15+09:00
Agent: OpenAI Codex
Status: proved/agent, pending owner check.

Use the algebraically closed minimum model B with cut (t,f), finite
tilted heart h and large tilted heart H, and the simple target F of
[Claim 95](2026-12-12-213539-an-injective-epimorphism-to-a-simple-algebra-from-operators-on-long-labels.md).
Take all Hom spaces in the derived category of B-modules unless a
different algebra is displayed. Recall the ideal of
[Claim 100](2026-12-13-054512-testing-maps-by-the-regular-module-and-generating-all-late-modules-after-tilting.md),

    J(X,Y) = { a:X→Y : u a=0 for every u:Y→F[1] }.

Here is a simultaneous version of the lower bounds in that result.

## Independent families

Fix Y and a finite list of objects X of h. For each X choose any
list a₁,…,a_d:X→Y independent modulo J(X,Y), with d depending on X.
There are a stage A, a nonzero idempotent e∈A and **one map**

    g:Y → (Ae)[1]

such that for every X on the list the map

    (g a₁,…,g a_d)ᵀ : X → (Ae)[1]^d                                (1)

is epic in h. The assertion holds also in all sufficiently late
hearts h_i at the increasing lower chambers of Claim 100.

For every finite module W over a sufficiently late stage the map

    (e W)^d → Hom(X,W[1]),      (w_r) ↦ Σ_r ev_{w_r} g a_r         (2)

is injective. Here ev_w sends e to w, using the shift, and
dim e W ≥ c dim W for a fixed c>0. In particular these maps are
independent jointly as the postcomposition varies in the **same**
space on each component. All sufficiently long labels on both
sides are allowed.

For negative labels W and regular modules of late stages take a
basis modulo J at each X. On the given finite full subcategory
one obtains a natural injection of contravariant functors

    (Hom(−,Y)/J(−,Y)) ⊗ₖ e W  ↪  Hom(−,W[1]).

For X=Y this embeds at least c dim W copies of the regular right
module over End(X)/J(X,X). One can use a finite list of Y as well
by taking their direct sum, with the same idempotent and joint
independence. There is a covariant version by duality for long
positive labels.

## Proof

By [Claim 96](2026-12-12-220841-all-simples-of-the-tilted-heart-from-the-algebra-of-operators-on-long-labels.md)
the functor

    V(X) = H⁻¹(F⊗ᴸ_B X),       X∈h,

represents Hom(X,−[1]) on F-modules. It is right exact by this
adjunction and the exact embedding of the shifted F-modules in H.
It takes nonzero objects to nonzero modules. In particular it
reflects epimorphisms in h. For any stage A and idempotent e∈A
one has V((Ae)[1])=Fe by multiplication, since F⊗_B A=F.

Choose finitely many u_i:Y→F[1] detecting all the given spans
jointly, and use the same symbols for their F-linear maps V(Y)→F.
Choose for each X a finite list v_j in V(X) such that the d arrays

    z_{r i j} = u_i V(a_r) v_j

are linearly independent as r varies. Both finite choices follow
by intersecting kernels on finite-dimensional spaces. Enclose
all entries for all X in a single finite stage. Choose linear
functionals λ_{s i j} on that stage satisfying

    Σ_{i,j} λ_{s i j}(z_{r i j}) = δ_{sr}

for each X separately. Use the
[simultaneous compression](2026-12-16-024234-prescribing-a-linear-map-on-the-whole-hom-space-between-two-long-labels.md#a-compression-in-f)
with columns i and rows indexed by (X,s,j). It gives one nonzero
idempotent e, elements c_i∈Fe and b_{s j}∈eF (depending also on
X for the latter) such that

    b_{s j} z c_i = λ_{s i j}(z) e

on the whole chosen stage. The map u=Σ_i u_i(−)c_i into Fe now
satisfies

    u V(a_r)(Σ_j b_{s j} v_j) = δ_{sr} e.

The corresponding map Y→(Fe)[1] comes from a map g:Y→(Ae)[1]
for some stage A containing e. Indeed the stages containing e
exhaust F, their shifted summands have colimit (Fe)[1] in H and
Y is finitely presented. Under the multiplication identification
V(g)=u. Thus V applied to (1) is onto, proving (1). The finite
list of exact sequences persists in all sufficiently late h_i
as in Claim 100.

Fix such an i. Every module W over a sufficiently late stage
belongs on restriction to the torsion-free side of that chamber.
Indeed the chamber torsion class has a fixed generator in t,
with no maps to any sufficiently long label. Apply this to all
simples of the stage and use extensions. Hence W[1] belongs to
h_i. Precompose with (1) there and use the injection
e W = Hom_A(Ae,W) → Hom_B(Ae,W) to get (2). Taking the stage
large enough for an identity 1=Σ_{j=1}^m r_j e s_j gives c=1/m.
The same proof works for all subsequent stages. For the natural
statement, Claim 100 gives vanishing on J simultaneously on the
finite diagram, so (2) is independent of basis lifts as a map
from the indicated tensor product. Precomposition gives naturality.

## Intrinsic description of the ideal

A map a:X→Y belongs to J exactly when its image is superfluous
in Y in h. This means that adding it to a proper subobject of
Y never gives Y. Indeed failure gives a nonzero quotient of Y
on which a becomes epic. That quotient has a nonzero map to F[1]
by Claim 96, detecting a. Conversely (1) for d=1 produces such
a quotient whenever a is outside J. This is also the kernel of
testing into all simple objects of H. A map detected by a simple
has image generating Y together with the kernel of the map to
that simple. That kernel is a directed union of subobjects in h,
since H is the ind-category of h. Finite generation of Y thus
witnesses failure of superfluity already in h. In the other
direction any nonzero quotient in h has a simple quotient in H.

For a concrete consequence let X be a nonzero finite module in f.
Take the identity of X[1]. In (1) the epimorphism to (Ae)[1]
means that the cokernel of X→Ae belongs to one fixed lower
chamber torsion class. Thus for all finite W over sufficiently
late stages the quotient by the images of all B-maps X→W belongs
to that same class. Use the images of Ae→W, which together
generate W by fullness of e at the late stage. In particular this
applies to quotient by the B-socle, and the opposite proof puts
the B-radical in a fixed upper chamber torsion-free class.

## Canonical implications

Claim 100 admits simultaneous independent evaluations and a test
using superfluous subobjects. We do not claim that the regular
submodules split.
