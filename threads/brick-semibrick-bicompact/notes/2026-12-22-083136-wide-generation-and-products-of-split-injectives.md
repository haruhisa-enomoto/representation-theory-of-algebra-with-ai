# Wide generation and products of split injectives

Date: 2026-12-22T08:31:36+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent for the deductions. No independent audit or owner check.

Let A be a finite-dimensional algebra over any field and (t,f)
a torsion pair in mod A. Put 𝒯=Gen t and ℱ=t^⊥ in Mod A.
Use degrees −1,0 for the small and large tilted hearts

    h=f[1]∗t,                    H=ℱ[1]∗𝒯=Ind h,

with [the usual local coherence](2026-12-22-013421-isolation-after-every-finite-type-localization-of-a-tilted-heart.md).
Write P₀ for the degree-zero simples of h. They are the
maximal positive labels, with positive labels ordered by
P≤Q if P is a quotient of Q. A positive label P is a nonzero
object of t with all proper submodules in f. Use the
[label test](2026-12-22-035109-directed-sets-of-relative-simples-and-ordinary-join-irreducibility.md#principal-maximal-ideals).
The degree-zero simples in H are the same, since every
nonzero object in 𝒯 contains a nonzero t-submodule, which
embeds also in H.

An object of ℱ is **split injective in ℱ** if every embedding
into a member of ℱ splits. Also consider the weaker condition

    Y∈ℱ and every embedding Y→Z in ℱ has cokernel in ℱ.           (M)

For split injectives this follows by closure under summands.
The wide category β(ℱ) of [Angeleri Hügel–Sentieri](https://arxiv.org/abs/2304.00845v1)
(source lines 436–444, 934–954) requires the cokernel condition
for **all maps** from Y into ℱ. We distinguish that requirement
throughout.

## Results

The least definable category with finite submodule class f is

    G(f) = {Y∈ℱ : Ext¹_A(f,Y)=0=Ext¹_A(P₀,Y)}.                  (1)

All its pure-injectives are precisely the summands of products
of critical modules of ℱ. The critical modules are the ones
from the injective envelopes of the shifted simples in the
large tilt over C=A/tA. Here tA is the t-radical of the
regular module and C is the faithful quotient for f.

The following are equivalent.

1. t is widely generated, i.e. t is generated as a torsion class
   by a wide subcategory, or equivalently by a semibrick.
2. The split injectives of ℱ are closed under arbitrary products.
3. Every product of critical modules of ℱ satisfies (M).
4. Every pure-injective in G(f) is split injective in ℱ.
5. Condition (M) specifies a definable category.
6. The modules satisfying (M) are closed under products.

When these conditions hold, (M) says exactly that Y∈ℱ and
Ext¹_A(P₀,Y)=0. If they fail, some product of critical modules
admits a nonsplit embedding in ℱ with cokernel a **single
positive label**, of arbitrarily large finite dimension.
The product uses at most max(|k|,ℵ₀) factors.

Thus A is brick-finite iff at **every** torsion pair in mod A
the split injectives of ℱ are closed under products. For an
E-finite algebra at **each** pair separately the equivalent
conditions above are equivalent to functorial finiteness of t.

The background includes the critical module theorem and the
example of a product failure over the Kronecker algebra in
[Angeleri Hügel–Herzog–Laking](https://arxiv.org/abs/2205.11883v2),
Theorem A, lines 277–300, 930–967 and 1138–1140. For wide
generation we use [Enomoto](https://arxiv.org/abs/2005.01626v3),
source lines 1026–1052, also [Sentieri](https://arxiv.org/abs/2607.15991v1),
lines 248–262. The simple-subobject criterion for the small
tilt is [Shimpi, Proposition 5.4](https://arxiv.org/abs/2502.05146v2)
(mainv2.tex lines 3685ff). We spell out the part used here.

## The least definable category

Recall [the fiber theorem](2026-12-22-082857-least-definable-categories-with-prescribed-finite-submodules.md) and
[the description of ℰ(t)](2026-12-22-065108-relative-injectives-and-all-definable-subcategories-through-a-torsion-pair.md).
The largest Serre subcategory of h contained in t is

    W = Filt P₀.

Indeed, degrees force the heart sequences inside t to be
ordinary short exact sequences. A Serre subcategory contained
in t therefore has finite length on each object. By the
[Serre correspondence](2026-12-22-013133-serre-subcategories-at-a-tilt-and-wide-intervals-through-a-torsion-class.md)
the corresponding wide interval is [a,t], with
a^⊥={X in mod A : tX∈W}. Thus ℰ([a,t]) is the right hand
side of (1), using the ordinary torsion decomposition and
the exact sequence in Ext.

It has finite submodule class f. In fact for any 0≠x∈F∈f
take the map A→F at x. The image of the induced map
Hom(F,−)→Hom(A,−) of coherent tests is nonzero on this
category. Under the fully faithful exact description of
the opposite test category inside h/W it corresponds to
the image of C[1]→F[1]. Upstairs this map is nonzero, and
its image is a nonzero shift since ℱ[1] is quotient closed
in the heart. It thus survives modulo W. This proves point
separation, so finitely many maps embed F into a member.

In particular G(f)⊆ℰ(t). Every definable subcategory there
is ℰ([a′,b′]) for a wide interval through t. Having finite
submodule class f forces b′=t by the Hom vanishing. Thus
its associated Serre class is contained in W. This proves
(1), including the case C=0.

## Working on the faithful quotient

All Y∈ℱ are C-modules and ℱ is unchanged on passing to C.
The new finite torsion pair is (t_C,f) by restriction.
The split injectives and condition (M) are unchanged as
these concern only maps in ℱ. The least category G(f) is
also unchanged by the fiber formula with split injectives,
or the fact that definable classes of C-modules are the
same as definable classes of A-modules annihilated by tA.
Purity for sequences of C-modules is the same over the two
rings, by finite equations. Pure-injectivity also agrees by
the algebraic compactness criterion, or the pure-injective
envelope in the definable class of C-modules.

Wide generation is unchanged. Indeed it means every positive
label lies below a maximal one by the cited criterion. The
positive labels over C are exactly the positive labels
annihilated by tA. Every other positive label P is a quotient
of tA via a nonzero map into P, so has dimension at most dim tA.
If the criterion fails on either side, a label with no
maximal one above it begins a strictly increasing chain of
unbounded dimensions. Above the bound the two orders on
labels and all further enlargements agree.

We may therefore assume A∈f for the remaining arguments.
In this case the injectives in H are exactly the Y[1] for
pure-injective modules Y∈ℰ(t). We recall a direct proof.
Every object Z∈H embeds in an object of ℱ[1]. Write it as
an extension of T∈𝒯 by F[1]. For a free presentation step
0→K→P→T→0 we have K,P∈ℱ. The class in Ext²_A(T,F) comes
from an extension of K by F with middle term B∈ℱ. Then Z
is the pullback of B[1]→K[1] along T→K[1] in H, by dimension
shifting. This gives the embedding. Thus every injective has
the form Y[1]. Such an object is injective exactly when
Ext¹_A(ℱ,Y)=0, since this implies Ext²_A(𝒯,Y)=0 by the
same free presentation step. By [purity of extensions](2026-12-22-065108-relative-injectives-and-all-definable-subcategories-through-a-torsion-pair.md#definable-subcategories-and-purity)
this is true for pure-injective Y∈ℰ(t). Conversely the
vanishing implies Y∈ℰ(t) and splits its inclusion into its
pure-injective envelope, since the pure quotient lies in ℱ.

The shifted simples give the critical modules of ℱ by the
cited Theorem A applied to this cotilting pair, in our shift
convention. Here the torsion-free class is definable and
contains the regular module. One can see the cotilting
hypothesis directly. An injective cogenerator Y[1] in H
satisfies Ext¹_A(ℱ,Y)=0 and has injective dimension at most
one as an ordinary module. For a module outside ℱ use its
torsion radical T≠0. Then Ext¹_A(T,Y)≠0 by cogeneration,
and restriction onto this space is surjective by dimension
shifting. For F∈ℱ, every nonzero x∈F is detected by a map
F→Y, by extending from the nonzero image of A[1]→F[1].
This gives ℱ=Cogen Y={}^⊥₁Y.

## Split injectivity and products

For Y∈ℱ condition (M) means that Y[1] has no nonzero
subobject in 𝒯. Indeed the kernel of the shifted map
of an embedding in ℱ is exactly the torsion radical of
the cokernel. Conversely a monomorphism T→Y[1] in H
is an extension of T by Y with middle term in ℱ by the
cohomology sequence. It suffices to test finite T since
𝒯 is the directed union closure of t. It follows that

    Y split injective in ℱ  ⇔  Y[1] injective in H and (M).      (2)

For necessity embed Y[1] in an injective and use ordinary
splitting. For sufficiency every embedding shifts to a
monomorphism in H.

Here are details that products of critical modules up to
summands give precisely the pure-injectives of G(f). One
inclusion follows from the fiber theorem. Take such a
pure-injective Y and a nonzero subobject U⊆Y[1] in H.
It contains either a nonzero shifted subobject or a nonzero
T∈t. In the first case use any nonzero finitely generated
shifted subobject of U, obtained as the image of a map
from A[1], and take a simple quotient, necessarily shifted.
In the second case Ext¹_A(T,Y)≠0. By the fiber theorem some
critical module J has Ext¹_A(T,J)≠0. In either case a map
to an injective J[1] from a critical module detects U, by
extension to Y[1]. This gives a monomorphism from Y[1] to
a product of these injectives, which splits. Products of
shifted objects here are ordinary products shifted. This
follows by testing on h with finite projective resolutions
in the needed degrees and using H=Ind h.

If t is widely generated, every nonzero T∈t contains a
simple subobject in the heart. Take a positive submodule
and a maximal positive label surjecting onto it. This
surjection is monic in the heart since its kernel lies
in f. Thus (M) is precisely Ext¹_A(P₀,Y)=0 inside ℱ.
This proves all the product assertions by (1), (2) and
definability. In general each of 2, 4, 5, 6 implies 3.

Suppose now t is not widely generated. Choose an arbitrarily
large positive label P having no maximal positive label
above it. Then P has no simple subobject in H. Indeed it
has no shifted subobject, and a nonzero map from a degree-zero
simple would be an ordinary epimorphism. For every nonzero
subobject of P take a nonzero finite t-subobject T′ in it.
Then T′∉W. The description of (1) by h/W, with A∈f, shows
that Ext¹_A(T′,−) is nonzero on G(f). Thus it is nonzero on
a critical J. A nonzero map T′→J[1] extends across P.
Take one such detector for every nonzero finite subobject
of P in h. Together these maps give a monomorphism

    P → (∏ J_i)[1].

Only the asserted number of choices is needed by finite
dimension of the algebra. In modules this gives an embedding
of the product in ℱ with cokernel P. It cannot split since
P∉ℱ. This proves the equivalence and obstruction, also
over the original algebra by restriction.

Finally if A is brick-finite all pairs are functorially
finite, hence widely generated. If brick-infinite, apply
[Sentieri's existence theorem](https://arxiv.org/abs/2011.09253v1)
(arxiv-source.tex lines 814–823) to the opposite algebra.
This gives a nonzero torsion class with no lower covers,
so no maximal positive labels. For E-finite A, wide
generation is equivalent to functorial finiteness by
[the canonical joins](2026-12-22-035200-ordinary-join-irreducibles-and-canonical-semibricks-including-infinite-labels.md).
