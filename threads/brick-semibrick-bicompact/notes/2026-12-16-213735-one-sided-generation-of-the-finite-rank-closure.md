# One-sided generation of the finite-rank closure

Date: 2026-12-16T21:37:35+09:00
Agent: OpenAI Codex
Status: proved/agent, pending owner check.

Use the notation of
[Claim 132](2026-12-16-212127-a-tilting-module-and-pure-injections-detected-by-the-simple-target.md)
and take U=W^(ℕ), where W is the countably dimensional tilting
module constructed there. In particular ℬ={}^⊥f=Gen W, with
the ordinary Hom perpendicular. Set

    Γ=End_B U,       J={a∈Γ : aU⊆tU}.

Use ordinary composition, with tU the largest submodule in
𝒯=lim→ t. Give Γ the topology of agreement on finite subsets.

## The ideal

The ideal J is the closure of the finite-rank endomorphisms and

    Γ/J ≅ End_B(U/tU).

In both alternatives of Claim 94, J=uΓ for some locally nilpotent
operator u with image tU. One can take u of finite rank on each
individual copy of W.

At stabilization J is nilpotent. Under escape it is nonzero
and idempotent, hence u=u²x for some x∈Γ. In this case J is
not finitely generated on the left. It contains a monomorphism
U→U but no nonzero idempotent.

### Closure and the quotient

Every finite-rank endomorphism has image in t since U∈ℬ.
Conversely let a∈J and fix a finite subset of U. Take a finite
sum C of filtration terms as in Claim 132 containing the subset.
Then a(C) lies in a finite submodule T∈t of tU. The map C→T
extends to U because T∈ℬ and we have the extension property of
Claim 132. This proves the closure assertion. The quotient map
on endomorphisms is onto since Ext¹_B(U,tU)=0, again using ℬ.

If the ideal 𝒫 in the finite tilted heart h satisfies 𝒫^m=0,
then every product of m+1 finite-rank endomorphisms of U is zero.
Indeed, between consecutive images the restriction of the next
factor belongs to 𝒫 by factorization through U∈𝒟 and
[Claim 120](2026-12-16-113110-the-minimal-definable-category-of-exact-functors-at-the-cut.md).
Use continuity of multiplication for the closure. This gives
the assertion at stabilization by Claim 103.

### A single generator on the right

Write M_i for the cofinal upper tilting modules of Claim 132.
Recall that they belong to 𝒰, that is, they are finite of
projective dimension at most one with Ext¹(M_i,t)=0.
By (1) of that note they test ℬ by Ext¹.

For every finite T∈t, all maps M_i→T factor through finite
sums of W. Indeed the evaluation from copies of W onto T has
kernel in ℬ, since applying Hom_B(W,−) gives a surjection
and Ext¹_B(W,W^(I))=0. Use Ext¹_B(M_i,ℬ)=0 and finite
generation. In the escape case we can in addition require
the first maps to land in the torsion parts of the sums of W,
as proved below.

Choose a countable list of finite T⊆tU in t whose union is
tU and which contains in some term every finite subset of tU.
For all i and each T, realize a basis of Hom_B(M_i,T) by these
factorizations. Assign independent copies of W as sources
for their second factors. One can also require that the indices
of these copies be larger than every index in the support of
the corresponding T. Indeed take the countably many requirements
in order, using unused indices each time. Sending all remaining
copies to zero gives u:U→tU, locally nilpotent by the strict
decrease of indices. It is surjective: the M_i generate T by
(1) of Claim 132 and finite tilting, since T∈ℬ. Moreover the
maps from the M_i to tU all lift across u. Thus ker u∈ℬ by
the connecting maps. Since Ext¹_B(U,ℬ)=0 this gives J=uΓ.

### Torsion factorizations at escape

Let L be a nonzero member of 𝒟∩𝒯 as in
[Claim 112](2026-12-16-071710-inverting-one-countable-presentation-and-taking-the-trace-in-the-large-heart.md).
For finite T∈t the evaluation L^(I)→T over all maps is onto
with kernel in ℬ. Indeed surjectivity follows from the
[ordinary quotient result](2026-12-16-061809-a-torsion-module-giving-an-exact-functor-and-propagation-of-escape.md).
For each V∈f any nonzero extension in Ext¹_B(T,V) is detected
by some pullback to L, by faithfulness of Hom_H(L,−) on h
applied to T→V[1]. This proves the kernel assertion since
Hom_B(L,f)=0.

Consequently each M_i→T factors through finitely many L by
the same lifting argument. The first map lands inside a finite
t-submodule T' there. Its inclusion factors further through a
finite member of t in L^(I) by a map in 𝒫, using the
[union calculation](2026-12-16-072257-pure-extensions-between-the-countable-torsion-modules-at-escape.md).
Alternatively just use Claim 120 on the map T'→T factoring
through L^(I). It factors through W and every map T'→W lands
in tW, as required.

For the u chosen with these factorizations, the restriction
tU→tU is still onto with kernel in ℬ, by the same tests.
Thus u=u j for some j∈J, by lifting U→tU. This proves J²=J,
and J²=u²Γ since J is two-sided. Also tU≠0 since any finite
nonzero t-submodule of L embeds in W by Claim 120. Under escape
U/tU is R⊗_B U by [Claim 131](2026-12-16-205705-flat-modules-from-exact-functors-and-a-self-orthogonal-pair.md),
so J induces zero over F.

Were a₁,…,a_s generators of J on the left, idempotence would
give a column a with these entries satisfying a=D a for some
matrix D over J. But 1−D on U^s becomes invertible over F,
so is monic by Claim 132, a contradiction. Similarly J has
no nonzero idempotent.

To obtain a monomorphism in J, every C∈𝒰 embeds into a member
of 𝒟 by starting the successive extension construction of
Claim 132 at C. Hence C embeds in L by Claim 120 and then in
tW: put its image inside a finite t-submodule of L and embed
that finite module into W. Exhaust U by an increasing sequence
of finite sums of filtration terms with successive quotients in
𝒰, starting at zero. At each step embed the quotient into tW
and extend the composite on the larger term to U using tW∈ℬ.
These maps jointly give a monomorphism into tU, since each
element is eventually killed and every nonzero element is
detected at its first step.

## An inverse limit

Under escape the choice of generator above gives one further
restriction. For every nonzero X∈h the action of u on

    E_X=G_X(U)=H⁰(DX⊗ᴸ_B U)

has image N_X satisfying uN_X=N_X and

    dimₖ (N_X∩ker u) = ℵ₀.                                      (1)

In fact u acts locally nilpotently by commutation of these
functors with sums and the strictly decreasing indices. The
surjectivity on its image follows from u=u²x. Form the inverse
limit of the E_X with transition u. This is a contravariant
exact functor on h. To verify surjectivity for a short exact
sequence of inverse systems, lift the terms of a compatible
sequence arbitrarily. Correct the successive errors in the
kernel term by solving

    z_i − u z_(i+1) = b_i.

In that term put z_i=b_i+c_i with c_i in the image of u.
Choose c₀=0 and solve successively for c_(i+1) using surjectivity
on the image. The remaining exactness is left exactness of
inverse limits. The functor is nonzero at DB since there u
has nonzero stable image tU.

This exact functor has values in spaces over k((s)). Evaluate
power series coordinatewise at u by local nilpotence, and
invert s using the shift on the inverse limit. By Serre
simplicity and absence of simple objects in h, its value at
every nonzero X is infinite dimensional even over this field.
Indeed it is faithful and finite dimension would bound all
strict subobject chains in X.

If the left side of (1) were a finite d, every compatible
sequence would have its entries in N_X and the inverse limit
would have dimension d over k((s)). To see this choose a basis
of the kernel in N_X and inductively choose preimages in N_X
under u for all its elements and their successors. Each chain
gives one copy of k((s))/k[[s]] by sending the initial vector
to the class of s⁻¹. Together they give N_X by induction on the
power killing a vector. The inverse limit on each copy is
k((s)) via a↦(s^(−i)a mod k[[s]])_(i≥0), by compatibility of
truncations. This is a contradiction. Countability of E_X
in dimension gives (1).

The inverse limit is another member of 𝒟 upon evaluation at DB.
The construction gives no finite-dimensional exact functor.
