# Recovering the opposite singularity category by an ideal of arrows

Date: 2026-12-24T08:58:11+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Let A be finite-dimensional over any field k. Work with finite
modules. Suppose the ordinary left singularity category

    T = D_sg(A)

is Hom-finite. Make no finiteness hypothesis on the maps in

    U = D_sg(Aᵒᵖ)ᵒᵖ.

In particular U has the **opposite** triangulation. We recover U
directly from T. The construction removes certain maps even when
one does not know whether removing a subcategory suffices.

## 1. The result

Choose a classical generator G of T. Consider the ideal

    J_G = { f | Hom_T(f,G[−m]) = 0 for all sufficiently large m }.

The threshold depends on f. A power of an ideal consists of
finite sums of products.

**Theorem.** The powers of J_G stabilize after finitely many
steps to an ideal I independent of G. For G the image of A/rad A
at most the Loewy length of A steps suffice. There is a k-linear
exact functor

    F:T → U,             Ann F = I,                                    (1)

lifting to a dg quasi-functor. It is a **cohomological quotient**
in the sense of [Krause](https://arxiv.org/abs/math/0308291v2).
Thus homological functors to abelian categories killing I factor
essentially uniquely along F. The assertion holds in both variances.

Here is how to reconstruct U. For a small triangulated category
T take mod T, the abelian category of finitely presented functors
Tᵒᵖ→Ab. Write h_Y=Hom_T(−,Y). Then

    mod U ≃ (mod T) / { im h_f | f∈I },                               (2)

a Serre quotient. Take its projectives to obtain U, with F
given by Yoneda followed by the quotient. Its triangles are the
direct summands of images of triangles in T. In particular the
result recovers the whole triangulated category from the ordinary
one on the other side.

The **object** kernel of F consists of Y such that

    Hom_T(Y,G[−m])=0             (m≫0).

The induced functor from the Verdier quotient by this kernel
is fully faithful iff each arrow in I factors through an object
of the kernel. In that case idempotent completion gives U. We do
not assume this additional factorization property.

One module-theoretic consequence of just the hypothesis on T is a
single integer b such that **every b-th right syzygy is a stable
summand of a cokernel in an acyclic complex of finite right
projectives**. It follows that all the right
[delooping levels d_r](2026-12-24-065720-isomorphisms-of-families-igusa-todorov-invariants-and-delooping.md#4-delooping-and-density)
are bounded by b simultaneously, over all finite modules and
all r≥1.

## 2. The adjoint on stable modules

Write C for the left stable category modulo projectives,
q:C→T for the natural functor, Ω for syzygy and Σ=Tr Ω Tr
for its left adjoint. Here Tr is stable transpose. Use the
[stable formulas for the adjunction](2026-12-24-065404-passing-a-left-triangle-functor-to-the-other-side-of-the-algebra.md#1-right-triangles-and-transpose).
Put

    r:C→U,          rV = q_right Tr V.

Thus qΩ≅[−1]q and rΣ≅[1]r. Via transpose, U is the stabilization
of C under Σ, with morphisms computed by applying common further
powers of Σ. This follows by the ordinary stabilization under Ω
on the right and taking opposites. In particular the rV and
their shifts exhaust U.

The functor q has a left adjoint

    L:T→C.

Indeed Hom_T(X,−) is pointwise finite. By the
[acyclic complex description](2026-12-24-084024-looking-backwards-and-forwards-along-syzygy.md#2-pointwise-finite-functors-and-duality-of-the-evaluations)
it comes from an acyclic complex Q=J X of finite right
projectives, with homological indexing, Q(n)=coker(Q_{n+1}→Q_n).
On qM it is

    H₀(Q⊗_A M) = Tor₁^A(Q(−1),M) ≅ Hom_C(Tr Q(−1),M).

Use the [stable transpose formula](2026-12-24-065248-a-left-adjoint-after-a-bounded-number-of-syzygies.md).
This proves the assertion with L X=Tr Q(−1), functorially by
Yoneda. Conversely existence of this adjoint implies Hom-finiteness
by taking the target to be a shifted module and adjusting the
source. Adjunction gives ΣL≅L[1] since qΩ≅[−1]q.

Take F=rL. In U this is the image of Q(−1), hence the composite
of J and the [evaluation E on the right](2026-12-24-084024-looking-backwards-and-forwards-along-syzygy.md#1-the-two-limits),
viewed in the opposite category and shifted by −1 there.
Consequently it is exact and has a dg lift. Explicitly take the
diagram of derived maps from X, with values in complexes of
vector spaces finite in each cohomology degree, then retain
only maps on tails. This is the dg construction in
[the duality proof](2026-12-24-084024-looking-backwards-and-forwards-along-syzygy.md#4-a-criterion-on-one-side-for-hom-finiteness-on-both),
which uses Hom-finiteness of T only to form this functor. It
gives Q on the diagram side and E Q on tails before the fixed
shift.

By the [family comparison](2026-12-24-063337-families-in-a-singularity-category-and-the-two-finitistic-dimensions.md#3-the-hom-finite-criterion)
there are integers a,c≥0 with the following properties.

* Every map qV→qW lifts after a syzygies to a stable map
  ΩᵃV→ΩᵃW.
* Every stable map killed by q is killed by Ωᶜ.

Apply fullness and faithfulness respectively to the families
of **all** the indicated arrows, using a small skeleton. For
the second assertion use that equality in the Hom colimit for
a family means equality after one common number of further steps.

Set b=a+c. For any V let B=ΣᵇV and use the counit ε:L qB→B.
After q it has a section by the unit. Lift the section after
a syzygies and impose the section equation after c further
ones. Thus Ωᵇε is a split epimorphism. By Σᵇ⊣Ωᵇ and B=ΣᵇV,
the identity of B lifts through ε. This proves that ΣᵇV is a
summand of L qΣᵇV. Take transpose for the asserted consequence
on syzygies. Applying r and shifting shows that every object of
U is a summand of some F X.

## 3. Computing maps to the other side

Write T_n for the isomorphism closure of qC[−n]. These are
decreasing with n. For Y∈T put

    Y_n = qL(Y[n])[−n],           u_n:Y→Y_n                            (3)

using the shifted unit of L⊣q. Every map from Y to an object of
T_n factors through u_n. More precisely it factors uniquely
if we ask for a **stable map** from L(Y[n]) to the chosen module,
shifted back after applying q. Denote the unit V→ΩΣV by ξ_V.
The transitions w_n:Y_n→Y_{n+1} are qξ_{L(Y[n])}[−n] using
ΣL≅L[1] and qΩ≅[−1]q. In particular w_n u_n=u_{n+1} by adjunction.
Write w_{n,m} for the composite to stage m≥n.

For Z=rV[s] in U the restricted representable W Z=Hom_U(F−,Z)
satisfies

    (W Z)(X) = colim_{n≥max(0,s)} Hom_T(X,qΣⁿV[s−n]).                 (4)

The transitions use ξ on the right as in (3). Indeed maps in the
stabilization are the colimit of

    Hom_C(Σ^{n−s}L X,ΣⁿV) = Hom_T(X,qΣⁿV[s−n]).

The mate of Σ on maps is the indicated transition. Explicitly
for s=0 the adjoint of f:L(X[n])→ΣⁿV is qf composed with the
unit. For Σf the same formula uses qΩΣf composed with qξ on
the source after shifting down once. Naturality of ξ gives (4).
In particular

    Hom_U(F X,F Y) = colim_n Hom_T(X,Y_n),                            (5)

and F f is represented by u_n f for any n. This already describes
its annihilator:

    I = { f | Hom_T(f,Z)=0 for all Z∈T_n for some n≥0 }.              (6)

Indeed the maps u_n themselves are tests and they give all
factorizations to T_n.

One more observation is essential. For Z∈T_{n+a},

    Hom_T(Y_{n+a},Z) → Hom_T(Y_n,Z)
    kills the kernel of precomposition with u_{n+a}.                    (7)

Write Z=qM[−n−a]. A map g:Y_{n+a}→Z lifts after a syzygies.
Thus g w_{n,n+a} is represented at level n by a stable map
L(Y[n])→ΩᵃM. First apply the iterated unit into ΩᵃΣᵃL(Y[n]),
then the lift. If g u_{n+a}=0, this representative has zero
adjoint, so is zero. This proves (7).

## 4. Split fractions

In (4) put Z_n=qΣⁿV[s−n]. Thus the natural map of the n-th
representable to W Z is given by

    p_n:F Z_n→Z,           p_n = r(ε_{ΣⁿV})[s−n].

Indeed the identity at Z_n corresponds to the counit under
adjunction. These arrows commute with the transitions. When
Z=F Y and s=0, one has Z_n=Y_n and p_n F u_n=1.

For m=n+d with d≥a we claim that the transition F Z_n→F Z_m
factors through p_n. Write B=ΣⁿV, and ξᵈ:1→ΩᵈΣᵈ for the iterated
unit. Removing the common shift s−m the transition comes from

    Σᵈ L qB ≅ L(qB[d]) → L qΣᵈ B

by applying L to qξᵈ_B shifted by d. Under Σᵈ⊣Ωᵈ and L⊣q,
this stable arrow corresponds to

    qB → qΩᵈΣᵈB → qΩᵈ L qΣᵈ B,

using qξᵈ_B followed by the unit at qΣᵈB shifted down by d.
The latter unit lifts after d syzygies. Thus the composite is q
of a stable map B→Ωᵈ L qΣᵈ B. Its adjoint under L⊣q factors
through ε_B, so the given stable arrow factors through Σᵈ ε_B,
as claimed.

Consequently for Z=F Y,

    F w_{n,m} = (F u_m) p_n.                                          (8)

Indeed any factor on the right of p_n is forced by its section
F u_n. Given α:F X→F Y, use (5) to take a representative
g:X→Y_n, so p_n Fg=α. Then

    (F u_m) α = F(w_{n,m} g),                 F u_m split monic.

This proves the dual split fraction condition of Krause's
characterization of cohomological quotients, together with
the summand assertion of Section 2. Apply it first to Fᵒᵖ.
The condition of being an epimorphism up to direct factors is
self-dual, so the characterization also gives the result for F.
For the precise statements see
[Krause, math/0308291v2](https://arxiv.org/abs/math/0308291v2),
arxiv-source.tex lines 697–705, 802–834 and 881–889.

For clarity on (2), the induced exact functor on finitely
presented functors is a quotient by the same characterization.
Each such functor on T is an image of h_f by completing a
presentation to a triangle. It is killed exactly when F f=0.
The projectives on the other side are the representables because
idempotents split in U, by [splitting at a common stage](2026-12-24-064213-extending-scalars-in-singularity-categories-and-discarding-small-errors.md#2-the-size-bound).
Every triangle in U is a summand of an image. Indeed complete an
arrow between summands by zero blocks to one between F-images,
then compose into the split target of (8). Take triangles of the
result and use splitting of the zero blocks. Conversely a direct
summand of a triangle is a triangle in this idempotent complete
category. This gives the stated recovery, also covered by
Krause's uniqueness theorem on the lines just cited.

The factorization test for the Verdier quotient follows as well.
Necessity uses the usual description of zero maps by fractions
and a triangle on a denominator. Conversely the Verdier quotient
then kills I. Write Q:T→T/ker F and H for the induced functor
to U. For an arrow α:F X→F Y choose g':X→Y_m and u_m as in
(8). The connecting map of u_m into its source (from the shifted
cone) lies in I, since F u_m is split monic. Hence Q u_m is
split monic too. Taking a retraction in the quotient gives a
map β:Q X→Q Y from Qg'. To see it maps to α use
F g'=F u_m α. This gives fullness. Faithfulness follows by
writing a map as a fraction and using that Q kills I. The
summand assertion finishes the argument.

## 5. Why powers stop

We first show I²=I without a finiteness condition on U. For f:X→Y
in I take n with u_n f=0. Complete the units to triangles

    K_n → Y → Y_n → K_n[1].

The first arrow is in I by (6) and factorization through u_n.
The map f lifts to K_n. We can use any such lift. To obtain a
factorization by two maps in I, observe that the induced map

    K_n → K_{n+a}

over the identity of Y belongs to I. Indeed for Z∈T_{n+a} the
maps from K_n to Z inject into Hom_T(Y_n[−1],Z) by the surjection
on maps out of Y_n. The same holds at n+a. Their images lie in
the kernels for u_n[−1], u_{n+a}[−1]. By (7) the transition kills
the latter kernel provided Z[1]∈T_{n+a}, which holds for
Z∈T_{n+a+1}. Use a morphism of triangles to conclude. Thus the
lift of f followed by K_n→K_{n+a} belongs to I, and the first
arrow at n+a gives the second factor. This argument also works
for a=0.

For any G, sufficiently negative shifts of G lie in T_n for
each n. Thus I⊆J_G. In the other direction use the following
elementary observation. If a target is an extension of objects
in two classes, a product of ideals killing maps into the two
classes kills maps into the extension, in the appropriate order.
Indeed after killing the component into the quotient, a map
lifts into the subobject by the triangle. The observation works
for all sufficiently negative shifts with a common bound for
the finitely many factors and classes under consideration.

For G=q(A/rad A) this gives J_G^l⊆I by the radical filtration
of **every** finite module, of length at most l, the Loewy
length of A. The threshold on m can depend on the particular
product, but is independent of the module filtered. For any
other classical generator G first build q(A/rad A) by finitely
many shifts, sums, cones and summands from G. The same observation
gives J_G^e⊆J_{q(A/rad A)} for some finite e. Hence in both
cases the powers reach I, since I²=I. Taking identities gives
the object kernel in Section 1. In particular that kernel alone
need not be used as a proxy for the arrow ideal.

## Canonical implications

This gives a direct construction behind [ordinary invariance
on the opposite side](2026-12-24-065540-when-an-ordinary-singular-equivalence-gives-an-equivalence-on-the-opposite-side.md). It uses one Hom-finite
category, arbitrarily high shifts of a single test object and
a finite stable power of the resulting ideal. The
[comparison of the two limits](2026-12-24-084024-looking-backwards-and-forwards-along-syzygy.md) gives the
duality case, when I=0.
