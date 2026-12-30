# Large subobjects in the category seen at the common limit

Date: 2026-12-24T15:12:57+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Use Γ,T,r,λ,a,b in
[the theorem on the two leading ranks](2026-12-24-150806-the-leading-rank-of-ext-on-a-pair-of-maps.md).
Here we identify the zero tests at the two common limits of
normalized syzygy, and prove extremality. The category of
stable tests of positive size has no simple objects. Every
object contains finite sums of the same sequence of objects
up to arbitrarily small relative error, with prescribed
asymptotic multiplicities. These are **subobjects** and we
will see examples where they cannot split.

## 1. The two categories

Let 𝒯 be the stable category of finite Γ-modules, [1]=Ω^{−1}.
Write ℋ for finitely presented covariant functors on 𝒯
and H_M for Hom_𝒯(M,−). This is abelian with pointwise
exactness and every object has the form

    F=im(H_N → H_M)

for an arrow f:M→N. Indeed triangles give weak kernels
and weak cokernels, so kernels of maps of representables
are themselves images of maps of representables and
finitely presented. Lifting along presentations then gives
the abelian assertion, and completing a presentation map
to a triangle gives the image form.

Use the additive size and Serre quotient

    m(F) = lim_{n→∞} dim F(T[n])/(a(T) λ^n) = a(f)/a(T),
    𝒟_a = ℋ / {F | m(F)=0}.

The limit and equality follow from the rank theorem.
There is a contravariant version 𝒟_b using evaluation
at T[−n] and b(g)/a(T) on images for g:U→V, with
the same results by duality. Write U_i=H_{T[i]} also
for its image in 𝒟_a, for i∈ℤ. Thus m(U_i)=λ^{−i}.
Objects in the Serre quotient can always be represented
by functors in ℋ. Use m on the quotient as well.

**Theorem.**

1. The category killed in defining 𝒟_a consists exactly of
   F with F(T[n])=0 for all sufficiently large n, and is
   equivalently the stable test category of size zero at
   the common backward limit h₋. For 𝒟_b use h₊.
2. There is a positive integer D, fixed for the algebra,
   such that for every F the object F^D has subobjects
   which are sums of U_i of arbitrarily large indices and
   whose sizes tend to D m(F). The multiplicities can
   be chosen in common proportions, specified in §3.
   In particular the categories have **no simple objects**.
   The center on each side is k.
3. Every nonnegative additive size dominated by m is a
   constant multiple of m. This holds before or after
   taking the quotient. Both h₊,h₋ are extreme points on
   the closed size-one slice of projective-free profiles,
   lying in the boundary of indecomposables.

There is a useful consequence for both categories at once.
For f above and a contravariant G=im(Hom_𝒯(−,g)), the
rank of F(g[n]) divided by a(T) λ^n converges to m(F)m(G),
where m on the second argument uses b. This is exactly
(2) of [the two-map theorem](2026-12-24-150806-the-leading-rank-of-ext-on-a-pair-of-maps.md#1-result).
The limit therefore needs only the objects in the two
quotients. It is positive for every nonzero pair.

## 2. Evaluation and multiplication

The first assertion follows from (3) of the two-map
theorem and the construction of the common limits from
T[n] and T[−n] with sizes asymptotic to positive multiples
of λⁿ. Stable Hom and ranks on it are coherent tests on
ordinary modules. For example maps out of M modulo those
through projectives use an embedding into an injective
projective and a cokernel on Hom. Incoming and outgoing
Hom profiles determine one another by the presentation
formula in [the common-limit proof](2026-12-24-134900-adding-loops-at-one-socle-gives-a-common-limit-for-syzygies.md#5-why-maps-involving-the-loops-give-a-smaller-error).
A morphism in 𝒟_a consequently gives a family
F(T[n])→G(T[n]) for sufficiently large n, compatible
with all maps in 𝒯 between these objects. Indeed a roof
with kernel and cokernel killed becomes invertible there
eventually. Such families detect zero morphisms by
applying the first assertion to the image. We do not
assert that every compatible family comes from a morphism.

For now suppose the algebra is split basic and the
hyperbolic pair in the loop calculation is available.
Use the complexes P(M,N) of
[the word calculation](2026-12-24-150806-the-leading-rank-of-ext-on-a-pair-of-maps.md#3-a-word-complex-for-the-two-arguments),
with marked letter y. The product at T in those complexes
agrees up to a degree sign with the Yoneda product. To
check this before taking the normal forms, lift a cochain
from M into T on the bar resolution by applying it to the
first segment in path order, leaving the remaining radical
factors unchanged. This is the cut of the normalized bar
resolution. In the shifted chain map condition the terms
on that first segment cancel by the cocycle equation and
the others match the differential on the remaining segment,
with the shift sign. Applying the second cochain is precisely
concatenation. The degree signs from the chosen order of
the bar differential can equivalently be absorbed by
rescaling each cochain degree. Projection to the normal
forms respects concatenation followed by reduction. In
particular multiplying x∈F(T[p]) by y corresponds to
the action of a map T[p]→T[p+1]. By Yoneda the result
defines U_{p+1}→F, acting on all high evaluations by
right multiplication on the word x y, i.e. sending
w to x y w. No choice of basis for F is part of its
definition.

## 3. A common sequence of subobjects

Let d_u=dim D_u be the dimensions of the cohomology of
the words at T that do not contain y, from
[the cutting argument](2026-12-24-150806-the-leading-rank-of-ext-on-a-pair-of-maps.md#4-cutting-at-a-marked-letter).
Use α=1/λ and put

    w_j=1−∑_{u=0}^{j−1} α^{u+1} d_u,             π_j=a(T) α w_j.

Here w₀=1, w_j≥0 and ∑ π_j=1 by (8) there.
For each t≥1 we have a monomorphism in 𝒟_a

    ⊕_{j=0}^t U_{t+j+1}^{n(t,j,F)} → F                               (1)

with the following convergence in the sum of absolute
values over j≥0, putting remaining multiplicities zero,

    λ^{−t−j−1} n(t,j,F) → m(F) π_j.                                  (2)

In particular if F≠0, for all sufficiently large t the
first multiplicity is positive.

To prove this use the spaces I'_{t+j} of
[§5 of the two-map theorem](2026-12-24-150806-the-leading-rank-of-ext-on-a-pair-of-maps.md#5-independent-products-in-the-simultaneous-image)
in F(T[t+j]). Choose a basis in each and take all the
maps represented by the products with y of §2. These
give (1). On T[n] for all n>2t+1 their direct sum is
injective by the triangularity argument there, now
taking the full right factor Ext^{n−t−j−1}(T,T).
The right variable has
no endpoint action, so no quotient by a small subcomplex
is needed on that end. Therefore the kernel has size
zero. Equation (9) of that proof gives

    λ^{−t−j−1} n(t,j,F) ≥ α a(f) w_j − K_f η^t                 (j≤t)

with η<1. As the sum of sizes is at most m(F), this
implies (2): for any fixed finite initial segment the
lower bounds tend to the desired weights and those
weights exhaust m(F).

In general choose a finite field extension k'/k of
degree D over which the algebra is split and a hyperbolic
pair is available, and take a basic corner containing c.
Here split means with semisimple quotient a product of
matrix algebras over k'. Such an extension suffices by
choosing bases, matrix units and vertex idempotents for
the radical and a splitting over the algebraic closure
and adjoining their finitely many coefficients. Nilpotence
and the matrix multiplication identities descend. The
marked simple remains a line. Morita equivalence has no
effect on the evaluations, shifts, or the ranks. Use
the image functor of the extended f. Evaluation at every
shift of the line gives F(T[n])⊗k' by scalar extension
on stable maps and on images. Expand each of the D
basis multiples over k of each product x y of §2 in a
k-basis of k'. They now give D maps U_{t+j+1}→F^D.
Evaluation on T[n] for all large n is exactly restriction
of scalars on the preceding injection. This proves (1)
and (2) over k, replacing the target by F^D and the
limiting weights by D m(F) π_j. No extension is needed
in the split basic case with an available hyperbolic pair.

If F were simple its D-fold sum would be semisimple of
finite length, and every nonzero subobject would have
size at least m(F)>0. The copies of U_{t+1} for arbitrarily
large t contradict this. Even F itself contains arbitrarily
small nonzero subobjects, by projection to one of its D
copies.

## 4. The center and the extremal sizes

Let h be a natural endomorphism of the identity on 𝒟_a.
On U_i it gives linear maps on A_{n−i}=Ext^{n−i}(T,T)
for all n≫0, as in §2. We may use k' and scalar extend
these linear maps. They commute with right multiplication
in the sense of maps between any two sufficiently high
degrees of the same tail. Indeed this is naturality on
the evaluation arguments. For every fixed degree p and
all its elements u∈A_p, the left multiplications by u
from the evaluation of U_{i+p} to that of U_i commute
with h at all sufficiently high evaluations. This is
naturality in the U_i themselves, using a finite basis
to have the same bound throughout each fixed degree.
Both commutations extend by linearity to k'.

Write h_i for the family indexed by the internal degree
in A on U_i. For p sufficiently large and q sufficiently
large depending on p we therefore have

    h_i(u) y^q = h_i(u y^q) = u h_{i+p}(y^q)           (u∈A_p).

Use u=y^p. The two concatenations involve no rewriting
and admit a cut at degree p: a final block y^q and
an initial block y^p meet only on the line k' y^{p+q}.
Indeed decompose by the lengths of the initial and
final runs of marks, which the internal differential
preserves, with the pure mark strings separate. After
taking cohomology only the pure string can occur in
both prescribed runs at total degree p+q. Multiplication
by a pure string of marks on either side is injective
by the same decomposition. Hence h_i(y^p) and
h_{i+p}(y^q) are scalar on the displayed vectors with
the same scalar. Now use arbitrary u to get that h_i
is that scalar on A_p. Consecutive sufficiently high
degrees have equal scalar by right multiplication by
y, and the different U_i have equal scalar by left
multiplication by y. It descends to k since the original
maps are over k. The tail detects zero morphisms, proving
the assertion on every U_i.

Subtract this scalar from h. On F^D its kernel contains
every subobject in (1), by naturality. Thus its image
has size zero by (2), so h is zero on F. This proves
the center assertion.

Finally let 0≤ν≤m be additive on exact sequences. It
descends to the quotient: it vanishes on the kernel,
and the usual description of a Serre quotient by
subobjects and quotients of objects in the original
category shows that its values are well-defined and
additive. For example a subobject of a quotient image
can be represented by a subobject before passage to
the quotient, by taking the image of a roof and pulling
back along the discarded quotient. Let d_i'=ν(U_i)/m(U_i).
The size of the cokernel in (1) tends to zero so (2)
gives

    ν(F) − m(F) ∑_{j≥0} π_j d'_{t+j+1} → 0.

The factor D cancels. Apply this to U₀ first. It follows
that ν(F)=ν(U₀)m(F) on all objects.

This extremality applies to the closed profile slice
itself. Indeed each profile there gives additive sizes
on the corresponding stable tests by continuity and
pointwise exactness, including the contravariant tests
by the incoming-outgoing formulas. These ranks determine
the original profile. Indeed for any exact sequence
0→L→U→N→0 the connecting map in Hom(M,−) factors
through stable Hom and has rank equal to the rank of
stable Hom(M,δ) for the stable connecting arrow δ:N→L[1].
Thus stable ranks and the two ordinary values at L,N
give the ordinary value at U by the long exact sequence.
For a simple target the stable value is the ordinary one
when M is projective-free: all maps from M to projectives
have radical image. Induct on length and use continuity.
The other orientation follows dually, since an embedding
of a projective into a module splits over a symmetric
algebra. This argument also gives the identification
without choices of shifts in the
[two-sided rank theorem](2026-12-24-035234-the-two-syzygy-actions-as-faces-of-a-single-cone-of-ranks.md#1-the-faces).

Thus a decomposition of a common profile would give
dominated sizes on stable tests and only proportional
ranks, hence the same normalized profile in each nonzero
summand. Both common limits are reached by the corresponding
shifts of T, indecomposables since syzygy is a stable
equivalence. Their sizes tend to infinity by the one-socle
theorem. This places the points on the indecomposable
boundary and finishes the proof.
