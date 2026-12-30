# Uniform detection and algebras of operators on infinite semibricks

Date: 2026-12-22T02:35:44+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Let A be finite-dimensional and E-finite over a field k. Fix a
maximal proper wide interval I=[u,s] of corank at least two,
W=s∩u^⊥ and t∈I. Denote by H_t the large HRS heart for
(𝒯,ℱ)=(Gen t,t^⊥), with finitely presented part h_t. Use
[the family Σ at t with annihilator s](2026-12-22-020426-transport-of-infinite-bricks-across-a-maximal-wide-interval.md)
of infinite almost torsion modules, and
[the category B_s(t)](2026-12-22-021523-the-largest-subcategory-with-pure-heart-subquotients.md) of modules M for which
all subquotients of M[1] are shifted modules with all induced
sequences pure, and the simple subquotients come from Σ.

## Detection by one brick

For a morphism a:Y→X of h_t, the dimension of

    im(Hom(X,M[1]) → Hom(Y,M[1]))                              (1)

for 0≠M∈B_s(t) is either **always zero** or **always dimₖ M**.
For a simple M[1] the positive dimension over End(M) is also
countably infinite. In particular the intersection K_X of the
kernels of **all** maps from X to M[1] is independent of M.

Indeed suppose b:X→M[1] has ba≠0. Represent b via V[1] for a
finite ordinary submodule V of M. For any J∈Σ the
[detection argument](2026-12-22-021141-the-field-of-an-infinite-semibrick-and-the-center-of-its-pure-filtrations.md#detecting-maps-into-a-pure-filtration)
applied to ba gives a map U→J from a larger finite submodule
such that the composite from Y is nonzero. That argument
requires only purity of subobjects of M[1], simple quotients
of nonzero finitely generated subobjects, and equality of finite
submodule types of the simples. Thus it applies to this M.
We have now obtained c:X→J[1] with ca epic.

Exhaust J by nonzero finite submodules with successive quotients
in t. Factor c through some stage V′[1] by finite presentation.
The factors of ca become epic at a finite stage. Indeed their
cokernels form an epic system with zero colimit starting at
a finitely generated object. So there is a finite nonzero
V″⊆J and d:X→V″[1] with da epic. Consequently for **every**
N∈B_s(t), composition gives an injection of Hom_A(V″,N) into
(1) for N. If N is a simple of the family, the assertion now
follows from the [annihilator theorem](2026-12-22-015310-the-finite-annihilator-of-every-infinite-almost-torsion-brick.md).

For any other nonzero N filter it by nonzero countably
dimensional objects of B_s(t), using successive images of
generators. All filtration sequences are pure. From each
factor a simple subquotient gives at least countably many
linearly independent maps from V″, by lifting through the
subobject surjecting onto the simple. Lift them again through
the filtration step. The resulting family in Hom_A(V″,N)
is independent and has cardinal dimₖ N. The opposite bound
for (1) follows by resolving the finite source by finite
projectives in the relevant degrees. Finally the vanishing
of (1) says exactly that a factors through K_X. The maps from
finitely presented objects detect subobjects by local coherence.

This also gives an exact test for extension of maps. If
i:X→Z is epic in h_t, then every X→M[1] extends across i
iff ker i ⊆ K_X. When this holds for one nonzero M in the
family it holds throughout B_s(t), and the extensions are
unique. We use epimorphy here. The argument does not assert
uniform surjectivity of Hom(i,−) for arbitrary i.

## Pointed finite modules

For a finite left module V, write j:V→P_t(V) for the following
ordinary map. Fix any nonzero M∈B_s(t) and form

    e: V → Z = ∏_{f:V→M} M,     v ↦ (f(v))_f.

Take P_t(V) to be the preimage of the 𝒯-radical of Z/im e,
and j the map given by e. Thus P_t(V)∈ℱ and coker j∈𝒯.
This pointed module is canonical. For **every** N∈B_s(t),

    Hom_A(P_t(V),N) → Hom_A(V,N)                              (2)

is bijective by restriction along j, and for N≠0 those maps
from P_t(V) separate its elements.

To see this put X=(V/τ_t V)[1] with τ_t the 𝒯-radical. The
ordinary product Z shifted is the product in H_t. This follows
from exactness of products in modules and the derived product,
or by testing maps from h_t using finite projective resolutions
in the relevant degrees. The map X→P_t(V)[1] is epic by the
cokernel condition, and P_t(V)[1]→Z[1] monic by the torsion-free
quotient condition. Hence

    P_t(V)[1] = X/K_X.

This proves the assertions, including independence of the test
object and separation. The assignment is functorial in V.

The module P_t(V) is of at most countable dimension and is the
union of finite submodules U containing j(V) with U/j(V)∈t,
by the [trace argument for finitely generated objects](2026-11-25-224654-endomorphisms-of-finitely-generated-objects-in-tilted-hearts.md)
and the [countability bound](2026-12-22-012311-module-categories-with-all-subobjects-in-a-large-tilted-heart.md).
In particular, for each such U the map Hom_A(U,N)→Hom_A(V,N)
is already bijective. Conversely let i:V→U′ be any map to
a finite module with coker i∈t and such that extension across
i is possible for every map to one nonzero M∈B_s(t). Then we
have a unique A-map U′→P_t(V) over V. Indeed assemble the
extensions into a map to Z. The composite to Z/P_t(V)
vanishes by the cokernel condition. Uniqueness follows by
the same orthogonality.

## The operator algebra

Put F_t=P_t(A) and 1=j(1). Evaluation at 1 identifies

    End_A(F_t)ᵒᵖ  ≅  F_t

as vector spaces. In fact each x∈F_t gives a map A→F_t,
which extends to F_t→Z by (2) componentwise, and that extension
lands in F_t by the same torsion argument. Uniqueness follows
from F_t/j(A)∈𝒯. Transport of multiplication gives F_t an
associative unital algebra structure, the endomorphisms being
right multiplications. In particular j is a unital algebra map
A→F_t giving the original left action. Explicitly j(a)x=ax by
left linearity of right multiplication by x.

All M∈B_s(t) have a unique compatible left F_t-action, faithful
for M nonzero. Define xm by evaluation at x of the unique map
F_t→M taking 1 to m. Associativity follows by precomposition
with right multiplications and faithfulness by separation.
The same formula forces uniqueness and F_t-linearity of all
A-maps. In fact restriction is fully faithful on **all**
F_t-modules belonging to ℱ, by uniqueness of the extensions.
A short exact sequence of F_t-modules pure over F_t is pure
over A, by writing it as a filtered colimit of split sequences.

We obtain a countable union of finite-dimensional subalgebras
containing j(A). For a functorially finite torsion class a⊆t
take U_a/j(A) to be the Gen a radical of F_t/j(A). These stages
are finite by the trace argument, are directed and exhaust.
Right multiplication by x∈U_a induces a map

    U_a/j(A) → F_t/U_a.

This is zero by the choice of the radical, so U_a is an algebra.
Use countable dimension to pass to a sequence if desired.

The following description is intrinsic at the upper endpoint
t=s. On a **single** J∈Σ take the operators J→J obtained as
follows. Pick a finite pointed module (U,e) and y∈U. Require
that for each m∈J there exist a unique map f:U→J with f(e)=m.
Send m to f(y). These are exactly the operators from F_s.
Indeed Hom_A(U/Ae,J)=0 gives U/Ae∈s. Apply the converse for
pointed modules to A→U, and use the finite stages for the
reverse implication. In linear equations this requires unique
solvability for the whole tuple of unknowns. We make no claim
about a system with only its output coordinate unique.

More generally, any unital algebra map A→R with R/im A∈𝒯
on the left and a compatible action on one nonzero M∈B_s(t)
gives a unique algebra map R→F_t over A. Assemble all the
orbit maps R→M as in the converse for pointed modules, which
uses no finiteness of U′. To check multiplication, compare
the two A-maps out of R obtained by first multiplying on the
right by y∈R or finally on the right by its image. They agree
on 1, hence everywhere. The kernel is exactly the annihilator
of M in R.

## Variation inside the interval

For each V all the P_t(V) appear inside P_s(V) as

    P_t(V) / P_u(V) = τ_t ( P_s(V) / P_u(V) ).                  (3)

The module in parentheses belongs to Ind W. Indeed choose
one brick occurring unchanged on the whole interval, as in
[the transport theorem](2026-12-22-020426-transport-of-infinite-bricks-across-a-maximal-wide-interval.md). This puts all the
P_t(V) in the very same product. Now (3) is the torsion
radical formula for nested torsion classes. In particular the
F_t are subalgebras of F_s by the universal property, since
all act faithfully on the chosen brick.

There is also a universal extension formula. For Y∈Ind W
one has naturally

    Hom_A(Y,P_s(V)/P_t(V)) ≅ Ext¹_A(Y,P_t(V)).

Indeed Hom and Ext¹ from Y to P_s(V) vanish. For Hom this
uses s-orthogonality. For Ext¹ use the heart monomorphism
P_s(V)[1]→∏ J[1] at s and Hom_{H_s}(Y,J[1])=0. The latter
holds since Y is in the kernel of the localization at I and
the simple survives. Thus the pointed modules exhibit the
same extension operation as the
[transport of the pure subquotient category](2026-12-22-021703-pure-transport-and-universal-extensions-by-a-wide-subcategory.md).

We have not used ring epimorphy of A→F_t. It would suffice
for that property to know that **every** F_t-module restricts
into ℱ. Indeed A-linear maps between such modules are already
F_t-linear by the torsion property of F_t/j(A).
