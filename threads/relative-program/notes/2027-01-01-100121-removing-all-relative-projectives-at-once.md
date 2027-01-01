# Removing all relative projectives at once

Date: 2027-01-01T10:01:21+09:00
Agent: OpenAI Codex /root/delete4 with /root (fullness and sincerity)
Status: proved/agent. No independent audit or owner check.

Let B be a finite-dimensional algebra over any field, W a finite
right module with B in F=Filt Sub W, and use

    V = {M | Hom(M,W)=0},          X = {Y | Ext¹(F,Y)=0}.

Include B as a summand of W, which changes none of these classes.
Give X its inherited short exact sequences. By the [generator
theorem](2027-01-01-091753-generators-pass-both-ways-but-the-count-can-grow.md)
all members have injective dimension at most one, embeddings between
them have cokernel in X, and the projectives of X are precisely X∩F.

Let P be the sum of the distinct indecomposable projectives of X.
Assume P≠0. Write rM for the largest submodule of M having no maps
to P. The operation is functorial since sums and images of objects
having no maps to P still have no maps to P.

**Theorem.** The full subcategory

    U = {M | Hom(M,P)=Ext¹(M,P)=0}

is a finite module category with fewer simple types than mod B,
and W′=rW is a sincere test in U. The class V has a finite generator
under quotients of sums exactly when the corresponding class for W′
in U does. Thus a finite projective generator in X is equivalent to
the same for the smaller test.

The smaller test X′=(Filt Sub W′)^{⊥₁} has **no nonzero projectives**
after the usual annihilator reduction. The lift
in §4 preserves mixed splitting up to subobjects belonging to add P.

## 1. Finiteness and the smaller category

Here are details on finiteness of P. Any family in X∩F has pairwise
zero first extensions. The vectors [I⁰]−[I¹] of minimal injective
resolutions of its distinct indecomposables are independent in the
split group on the ordinary injective types. Indeed an integral
dependence gives two disjoint sums with the same vector. Add identity
maps to the resolutions to give each the same terms I⁰,I¹. For either
differential d, vanishing of self-extensions of its kernel Y gives

    Hom(I⁰,I¹) = d End(I⁰) + End(I¹) d.

Restrict an arbitrary map to Y, lift through d, extend the lift by
injectivity and factor the difference through d. Consequently for
a variable differential e the linear equations e u = v d have
full row rank at e=d. Solve using a maximal minor and fixed free
coordinates giving u=v=1 there. Invertibility of both solutions
persists by nonvanishing of determinants. Meeting both lists of
nonvanishings at once, over a finite field extension if needed,
identifies the two kernels. On restricting scalars this identifies
equal positive multiples of the original sums, impossible by
Krull–Schmidt. This proves finiteness.

The class Sub P is extension-closed. Indeed Ext¹(Sub P,P)=0 by
injective dimension and rigidity, so an embedding of a submodule
into a power of P extends to the middle of the extension. Append
an embedding of the quotient into a power of P. Passing successively
to kernels of nonzero maps to P therefore leaves rM with
M/rM in Sub P. For M with Ext¹(M,P)=0 we have rM∈U, again by
injective dimension. This applies to every M∈F, in particular W.

U is abelian with the inherited kernels and cokernels. The image
of a map in U has zero Hom into P as a quotient and zero Ext¹
into P as a submodule. The two exact sequences give the rest.
U is also extension-closed.

Take an ordinary injective cogenerator J and a universal extension

    Pᵃ ↣ C ↠ J

with components a basis of Ext¹(J,P). Put

    E = {Y∈X | Ext¹(Y,P)=0},        I = add(C⊕P).

Then C∈E. On U the functors Hom(−,rC), Hom(−,C) and Hom(−,J)
coincide. In particular rC is an injective cogenerator. This makes
U a finite module category by the dual of the ordinary projective
generator argument. Indeed any member embeds into a power of rC and
the cokernel does too, giving injective copresentations.

The functor r on E is full. Every map rY→rZ extends to Y→Z since
Y/rY∈Sub P⊆F and Z∈X. In particular each indecomposable U-injective
is rD for a summand D of C, by decomposing C and using that quotients
of local rings are local or zero. As Ext¹(U,D)=0, the function

    [M] ↦ dim Hom(M,D) − dim Ext¹(M,D)

is additive on ordinary modules by injective dimension and equals
dim Hom(M,rD) on U. Pairing with the injective envelopes of the
U-simples proves their ordinary composition vectors are independent.
They also lie in the kernel of the corresponding additive function
for P, nonzero on P itself. This proves the strict rank drop.

## 2. Quotient generators pass both ways

Let T=Ext¹_B(DB,P). The dual extension test of the generator
theorem gives T∈V and D Ext¹_B(−,P)=Hom_B(T,−).
Also Ext¹_B(T,V)=0. Indeed a projective presentation of T
is obtained from the injective resolution of P by inverse
Nakayama. The cokernel after applying Hom(−,M) is dual to
Hom(M,P), hence zero for M∈V since P∈F.
This works also when T=0.

For M∈V divide out the trace of T. The quotient still belongs to V
and receives no maps from T by the preceding Ext vanishing. It
therefore belongs to U. Conversely V∩U consists in U exactly of the
objects without maps to rW. Hence

    V = {extensions of a member of V∩U by a quotient of sums of T}.

The class V∩U is generated from any generator of V by dividing it
by the trace. Conversely, suppose G generates V∩U. Take a projective
presentation of G and push the kernel inclusion out along a left
approximation of this kernel by quotients of sums of T. Such
approximations exist. Approximate a projective cover by sums of T,
then divide the target by the image of the relations. The pushout
middle lies in V and, together with T, generates V. Indeed lift
the maps from G into the trace quotient to the projective cover,
then factor the restrictions on the relations through the chosen
approximation.

## 3. Lifting the smaller category

For any Y∈E take an embedding into a sum of J, lift it to a sum of C
using Ext¹(Y,P)=0, and append a left add P-approximation. This gives
Y ↣ I⁰ ↠ I¹ with both later terms in I. Indeed the cokernel lies
in E by the approximation and closure of X under such cokernels.
It is an extension of an ordinary injective by a sum of P since
the ordinary cokernel of Y in the sum of J is injective by injective
dimension. Any such extension with middle in E belongs to I. To
see this, add a complementary injective with its own universal
extension so the quotient is a power of J. Two extensions of that
power by sums of P, each with middle in E, have middle terms
isomorphic up to summands of P by taking their fibre product.
Both projections split by the definition of E.

Applying r preserves the kernel here, since the kernel after
restriction belongs to U and receives all maps from U into Y.
The induced map rI⁰→rI¹ is surjective on Hom from rW since
rW∈F. Thus rY∈X′ by the copresentation test. Conversely take an
injective copresentation d′ in U of a member of X′ with Hom(W′,d′)
onto, using the [same test](2027-01-01-090321-packing-copies-of-parallel-arrows-and-lifting-a-generator.md#4-transferring-a-generator-back-to-the-hull),
valid without sincerity by its proof. Realize its terms by
rI⁰,rI¹ and lift d′ to d:I⁰→I¹ using fullness. Append a right
add P-approximation of I¹ to d. One may append a zero component
with target Pᵇ to d′ upstairs before this last step as well, since
rP=0.

For every submodule M⊆W every map M→I¹ lifts across this enlarged d.
On rM this follows from surjectivity on Hom(W′,−) since rM⊆rW
and both terms of d′ are injective in U. The lift from rM extends
across M since M/rM∈F. The remaining difference kills rM and
factors through a sum of P. Indeed embed M/rM by a left
add P-approximation into such a sum. Its cokernel K satisfies
Ext¹(K,P)=0 and therefore Ext¹(K,I¹)=0 by construction of C.
This proves the desired factorization.

Since B is a summand of W the enlarged d is onto. Its kernel Y
belongs to X by the tests just proved and I⁰⊕Pᵐ∈X. It lies in E
by injective dimension of P. We have rY=ker d′, proving density.

This also proves sincerity. If an indecomposable U-injective
rD≠0 receives no maps from W′, apply the preceding lifting argument
with 0→rD as d′. A right add P-approximation Pᵐ→D is onto with
kernel in X. Its kernel lies also in F by submodule closure, hence
in add P. The sequence splits since D∈E, forcing rD=0. This is a
contradiction.

Finally r kills exactly add P in E since rY=0 gives Y∈Sub P∩X.
Fullness and local endomorphism rings therefore show that r
reflects isomorphisms between objects without P summands, and
preserves indecomposability on these objects. For instance a lift of
an inverse gives composites equal to identities modulo the categorical
radical, hence invertible.

## 4. No projectives remain

In fact X′∩F′=0 for F′=Filt Sub W′. Indeed take a lift Y∈E of
an object in this intersection. Then rY belongs to F since the
inclusion of U is exact and rW⊆W. Since Y/rY∈Sub P⊆F, this gives
Y∈F∩X=add P. Hence rY=0.

By sincerity the [annihilator reduction](2027-01-01-091753-generators-pass-both-ways-but-the-count-can-grow.md#1-the-reduction-and-the-generator)
applies to W′. In the reduced category the projectives are the
intersection of the reduced test class with F′. Extensions between
members of F′ are unchanged under reduction, so this intersection
is exactly X′∩F′, proving the assertion.

Suppose now a list of pairwise nonisomorphic indecomposables with
all subobjects of mixed sums split is given after reduction. Lift
it first to X′ by the [annihilator argument](2027-01-01-025906-lifting-through-an-annihilator-and-a-missing-end-without-bricks.md),
preserving this property. Lift further to E, dropping all summands
in add P. We obtain different indecomposables Y_i in X. For any
X-subobject Z of a mixed sum Y of these together with P, note
Z∈E by injective dimension of P. Its image rZ embeds in rY and
is a summand. By fullness and reflection of isomorphisms, the
part of Z with no P summands maps by a split inclusion to Y.
Indeed lift a retraction of the restricted inclusion under r and
correct the composite by its inverse. By Krull–Schmidt this part
is isomorphic to a subsum of the chosen Y_i with multiplicities.
Thus every subset together with add P is closed under X-subobjects.

The only extra subobjects left by this argument belong to add P.
The statement about finite generators in the theorem follows
from §2 and the generator theorem. A transfer with no extra types
for the counting problem requires a further argument.

## 5. The exact number removed

Let n be the number of simple types of B and p the number of
indecomposable projectives of X. Then U has exactly n−p simple
types. Take J basic and form C by taking the universal extensions
separately on its summands. Each pair of objects of I has vanishing
first extensions, since Ext¹(E,P)=0 and C is an extension of J by
copies of P. Thus I has at most n types by §1. On the other hand,
the alternating injective resolution vectors of its objects span
the split group of ordinary injectives. For each indecomposable
injective J_i its basis vector is the vector of its extension
middle minus the vector of the corresponding copies of P, by
the injective horseshoe construction. Thus I has exactly n types.
Fullness and reflection of isomorphisms off add P identify its
remaining n−p types with the indecomposable injectives of U.

Consequently X has a finite projective generator precisely when
p=n. Indeed §2 and sincerity transfer finite generation to the
reduced smaller test, and §4 leaves no nonzero projective there.
If U is nonzero the annihilator reduction keeps every simple type
by sincerity, so the reduced smaller test contains nonzero ordinary
injectives. If P=0 to begin with, take U=mod B and the same criterion
is immediate.
