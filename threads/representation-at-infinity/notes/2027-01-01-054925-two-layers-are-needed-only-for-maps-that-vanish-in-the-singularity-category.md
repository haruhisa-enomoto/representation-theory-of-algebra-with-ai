# Two layers are needed only for maps that vanish in the singularity category

Date: 2027-01-01T05:49:25+09:00
Agent: OpenAI Codex /root/singularity
Status: proved/agent. No independent audit or owner check.

Let A be a finite-dimensional algebra over k, and let C be
the category of finite **left** A-modules modulo projectives.
Write Ω for minimal syzygy and I for the ideal of maps in C
killed by some power of Ω, equivalently sent to zero in
the left singularity category. For a fixed T write [T]₂
for the summands of extensions of members of add T.

## 1. A condition on an ideal of maps

**Theorem.** Suppose that for some b≥0, h≥1 and finite
left A-module T, every composite of h maps in I, after
applying Ω^b, factors in C through an object of [T]₂.

Use ordinary singularity categories T_A,T_B of finite
**right** modules. For any k-linear triangle functor
F:T_A→T_B with thickly generating image there are constants
D,N such that on finite **left** B-modules X

    |Ω_B^j X| ≤ D |Ω_B^{j+1} X|                       for all j≥N,      (1)

where |−| denotes k-dimension. In particular B has finite
little left finitistic dimension. As in the
[two-layer bound](2027-01-01-054723-a-uniform-lower-bound-on-all-high-syzygies-under-two-layer-comparison.md),
an additive k-linear functor commuting with shift and
preserving weak kernel pairs of triangles suffices, with
the same generation assumption.

The hypothesis need not imply a two-layer description of
the objects. For instance when Ω is faithful on C, the
ideal I is zero and no condition on extension generation
is needed. Section 3 gives a relative generation criterion.

## 2. Proof by changing the filtered presentation

Use the [terminal comparison](2027-01-01-054213-ordinary-singular-functors-from-algebras-with-two-layer-syzygies.md)
with the negligible-rank modifications of the two-layer
bound. Suppose (1) fails and obtain the cohomological
sequence H^a as there, with H⁰(S)≠0 on S=A/rad A and
H^a vanishing on right modules for a<0. Put Σ=Tr Ω Tr
on C, left adjoint to Ω. For an integer n to be chosen
using only A,T put

    K(W)=H^n(Tr W),                  K'(W)=H^{n+b}(Tr W).

Thus K=K'∘Σ^b. By §3 of the terminal comparison both
functors have filtered categories of elements. For K'
we may use the presentation by maps killed by Ω^{n+b+1}.
Consequently, by adjunction,

    K(W) ≅ colim_Y C(W,Ω^b Y)

over that presentation of K'. Every object of this
indexing category admits a chain of h nonidentity
outgoing arrows. These are maps in I. Composing with
them shows that each element of K(W) comes from K(L)
along some map W→L with L∈[T]₂. In detail, represent
the element by W→Ω^b Y. After the indicated h arrows
to Y' this representative factors through L. The map
L→Ω^b Y' then gives the required element of K(L).

It follows that we may compute K using only those objects
(L,x) of its category of elements with L∈[T]₂. This full
subcategory is filtered by taking common targets or
equalizers in the full category and postcomposing with
a map to such an object. The same argument gives the
unchanged colimit, also after precomposing the functors
with Σ^a for fixed a. We may still arrange that every
nonidentity transition is killed by Ω^{n+1}, since we
can first take the arrow given by equalizing the counit
and zero as in §3 there, then postcompose. Use the same
extra increasing index.

Now §§4–8 of the terminal comparison apply with b replaced
by zero. Indeed all representing modules themselves are
in [T]₂. The formula for degree-zero homology in its §5
uses only the filtered presentation, the uniform vanishing
of transitions and the chosen extensions with ends in
add T. The negligible-rank modifications apply since K
has exactly the finite diagram description used there.
Choose n=c+p+1 in the notation of those proofs. We get
K(Σ^n W)=0 identically, contradicting H⁰(S)≠0. This proves
the theorem.

## 3. Extensions involving a resolving class

Suppose that 𝒳 is a resolving class of finite left modules,
meaning it contains the projectives and is closed under
sums, summands, extensions and kernels of epimorphisms
between its objects. Assume there is a c≥0 such that

    f∈I with source in 𝒳         ⇒         Ω^c f=0 in C.                (2)

For example this holds if for every X∈𝒳

    Ext^j_A(X,A)=0                         for all j>c.

Indeed Ω is faithful on maps out of an object U with
Ext¹_A(U,A)=0. If the map on syzygies factors through a
projective, extend the intervening map from Ω U into the
projective across the cover of U, and subtract the resulting
correction to a lift on the covers. The corrected lift
kills Ω U, so the original map factors through the target
cover. Apply this successively to the syzygies in the
specified range.

**Corollary.** Suppose 𝒳 satisfies (2), and for some b
every Ω^b Y is a summand of a module L fitting into

    0 → T₀⊕X₀ → L → T₁⊕X₁ → 0,       T_i∈add T,   X_i∈𝒳,              (3)

for a fixed finite T. Assume that each first cosyzygy of
an indecomposable summand of T has a right 𝒳-approximation,
or that X₁ can always be taken zero. Then (1) holds for
all the functors of the theorem.

This includes a contravariantly finite resolving class of
modules with the stated uniform Ext vanishing. In particular
one may use a contravariantly finite resolving class of Gorenstein
projectives. The proof allows arbitrary multiplicities
and complementary summands in (3).

First we construct from (3) a short exact sequence

    0 → Z → L⊕P → E → 0,                    Z∈𝒳,                       (4)

where P is projective and E is an extension of two objects
of a fixed finite additive closure. If X₁=0 simply take
the quotient by X₀. Otherwise divide first by X₀ and
represent the resulting extension of T₁⊕X₁ by T₀ as the
pullback of an injective presentation

    0 → T₀ → I₀ → C₀ → 0

along a map (v,w):T₁⊕X₁→C₀. Use sums of fixed injective
presentations for indecomposable summands of T. Let
a:B₀→C₀ be the corresponding sum of right 𝒳-approximations.
Write w=a u. Take E to be the pullback along

    (v,a):T₁⊕B₀→C₀.

There is a map L/X₀→E inducing the identity on T₀
and 1⊕u on the quotient. Adjoin a projective cover
P→B₀, lifted into E. The resulting map (L/X₀)⊕P→E
is surjective with kernel isomorphic to the kernel of
X₁⊕P→B₀. That kernel belongs to 𝒳 by resolution closure,
so the kernel in (4) also belongs to 𝒳 by extension closure.
The two ends for E are T₀ and T₁⊕B₀ as required.

Now take f:Y→Y' in I. Extend Ω^b f to L⊕P by projecting
onto the specified summand Ω^b Y. Its restriction to Z
in (4) belongs to I, so is killed by Ω^c. Apply c
horseshoes of (4). After one further syzygy the map out
of the middle term factors through the quotient term
stably, by [§1 of the symmetry proof](2027-01-01-052646-the-eventual-extension-dimension-of-syzygies-is-left-right-symmetric.md#1-translating-the-tests).
Hence Ω^{b+c+1} f factors through Ω^{c+1} E. By horseshoe
on the sequence defining E the latter belongs to two layers
of a fixed finite module, allowing projectives. This gives
the theorem's hypothesis with h=1 and proves the corollary.
