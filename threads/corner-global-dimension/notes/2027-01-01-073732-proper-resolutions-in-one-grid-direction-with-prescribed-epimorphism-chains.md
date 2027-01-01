# Proper resolutions in one grid direction with prescribed epimorphism chains

Date: 2027-01-01T07:37:32+09:00
Agent: Codex (/root/corners, constructing agent)
Status: proved/agent, without independent audit or owner check

Keep the hypotheses of [the three-by-three grid theorem](2027-01-01-070552-exact-corner-and-generator-dimensions-for-a-three-by-three-grid-with-coefficients.md):
A is nonsemisimple self-injective of finite type, with stable
Auslander algebra F of monomorphism-finite type. Write L for
the linearly oriented three-vertex chain, H₂ for the two-vertex
chain and R=Lₓ⊗Lᵧ⊗A. Let W be the generator for pairs of
flags constructed [using the square](2027-01-01-070000-a-proper-generator-for-squares-of-modules-and-a-reduction-for-pairs-of-flags.md).
In this note the rows Yᵢ of a diagram refer to fixed y=i,
and x runs within a row. For Y∈add W put

    Sᵧ Y = (Y₃ → Y₃/Y₁ → Y₃/Y₂).

There is a finite generator G of R with the following properties.

* G contains Sᵧ W and every product of an x-suffix, an arbitrary
  interval in y, and an arbitrary A-module, up to additive closure.
* Every diagram with injective x-transitions, without restrictions
  on the y-transitions, has a proper add G resolution of length
  at most two.

The same statements hold on interchanging the two coordinates.
The construction below uses the top grade alone, so one may
also use the proof in the
[mixed-grade argument](2027-01-01-073302-enlarging-a-generator-by-transposes-of-modules-of-different-grades.md)
with the quotient on the top-grade simples. This result gives
the bound with the prescribed epimorphism chains. It does not
assert that G can at the same time contain W.

## A generator for complexes with three terms

Put D=H₂⊗F. We use the convention of D-modules as arrows of
F-modules. For an arrow f:T₁→T₂ of D-modules write

    Φ(f) = (T₁ → T₂ → coker f).

This is a three-term complex, with zero composite. Let V be
the [proper square generator](2027-01-01-070000-a-proper-generator-for-squares-of-modules-and-a-reduction-for-pairs-of-flags.md#the-square-approximation)
over H₂⊗D, where x is the coordinate in D and y the other
arrow. The cokernels of all y-arrows in add V are
monomorphisms of F-modules. For the quotient test U(K,M)
the cokernel is zero, and for the test W(g) its two entries
are the source and target of g, with arrow g up to sign.

In complexes of three terms over D take the generator
consisting of Φ(V) and all complexes supported at the last
term whose value is a monomorphism over F. This is a finite
additive class by hypothesis. It gives proper resolutions of
length at most two. In fact a map from Φ of any arrow into
a complex is exactly a map into the first arrow. Approximate
that arrow by V, and add a terminal test giving a right
approximation by monomorphisms at the last entry. This is
epic there since the projectives over D are monomorphisms.
The kernel has first arrow in add V and last entry a
monomorphism, since a subobject of one is again one. In
the next step use the identity on the first arrow and the
identity test at the last position. The kernel is supported
at the last term with value the cokernel of that first arrow,
so is already among the tests.

## The new starting generator

Let M be an additive generator of A-modules, N the sum of
the six indecomposable Lᵧ-modules, and put

    Uₓ=Lₓ⊗M,       Eₓ=End(Uₓ),       U₀=Uₓ⊗N,
    E=End_R(U₀)=Eₓ⊗End(N).

Here and below tensor factors can be reordered in the
notation. The modules over Lᵧ are sums of intervals [i,j],
by ordinary linear algebra. For the three-vertex chain this
follows by taking a basis at the middle adapted to the
intersection of the image and the kernel, then lifting the
image part and extending at the last position.

The algebra E is Auslander regular of global dimension five.
Indeed Eₓ=Lₓ⊗End_A(M), and the two endomorphism factors
End_A(M), End(N) are ordinary Auslander algebras. To recall
the details, for an additive generator T of modules over a
finite-type algebra D′, End(T) has global dimension at most
two by taking kernels between representables. Its first two
injectives in a resolution of the regular module are
projective: apply Hom(T,−) to an injective copresentation
of T. An injective value I gives an injective representable
since Hom(T,I)=Dₖ Hom(P,T) for a projective P with Nakayama
translate I. The argument on the left uses the opposite
algebra and the dual additive generator. Each simple at
a nonprojective label has grade two on the right. In a
projective presentation of this simple the underlying map
is epic since the simple vanishes at the projectives.
Including its kernel and dualizing the representable
resolution proves grade at least two. A projective label
gives grade zero: the top projection of that indecomposable
projective represents a nonzero map of the corresponding
simple into a representable, since every nonretraction
into the projective lands in its radical. As the factors
are nonsemisimple the upper bound two is attained.

Tensor the regular injective resolutions. The j-th term
has projective dimension ≤j on both sides, since the chain
factor is hereditary and its injective envelope of the
regular module is projective (each suffix embeds essentially
in a constant interval). Tensor products of injectives are
injective by duality. The simple factors in x and y are split,
so the global dimension bound and the simple grades follow by
tensoring simple resolutions. The grade-five quotient is

    H₂ ⊗ F ⊗ (End(N)/[projectives]).

The last factor is the algebra of the oriented three-vertex
line with its length-two path zero. The nonprojective labels
are [1,1], [1,2], [2,2], and the right-module arrows in
this order are induced by the projection and inclusion.
They have zero composite and none factors through a
projective, since there are no maps from these labels into
a projective. Thus modules over the grade-five quotient are
exactly the complexes just treated.

For any diagram X monic in x, Hom_R(U₀,X) is a second
syzygy. Indeed embed X in members of add U₀ by using the
last x-column as a constant and adding each suffix with
the quotient by the preceding x-column. These values are
diagrams of A-modules in y. Embed each value further into
an injective over Lᵧ⊗A, a sum of prefix intervals with
injective A-values. At every column the embedding is the
intersection with that column of the final embedding, so
the cokernel is monic in x. It therefore embeds into a
constant x-diagram with an injective value. This gives a
kernel between members of add U₀ as claimed.

Apply the mixed-grade construction to E with the complexes
generator at grade five and b=2. It gives the required
proper resolution bound, by a generator G containing U₀.
We verify the remaining inclusion.

## The prescribed chains

For Y∈add W, write its rows as Y₁⊆Y₂⊆Y₃. Each row is
monic in x. The following assertions hold.

1. Y₃∈add Uₓ and every map Yᵢ→Uₓ extends to Y₃.
2. The three values Pᵢ=Y₃/Y_{i−1} of SᵧY belong to add Uₓ,
   with Y₀=0.
3. With Qₓ(Z)=Ext¹_{Eₓ}(Hom(Z,Uₓ),Eₓ), the arrow
   Qₓ(Y₁)→Qₓ(Y₂) belongs to add V.

For Y in the rectangular suffix class these are immediate.
For the other tests use H=Hom_R(Lᵧ⊗Uₓ,−), so HY=Ω² L′
for L′∈add V on the two-by-two square. Evaluation at each y
label of the projective presentation defining Ω² gives
a projective presentation over Eₓ of that row of L′. Thus
HY at y=3 is projective over Eₓ. At y=1,2 the rows of L′
have grade at least three over Eₓ. Dualizing their presentations
gives Qₓ(Yᵢ)=L′ᵢ, compatibly with the arrow by lifting the maps
of rows. This proves the first part of 1 and assertion 3.

We have Ext¹(HY,Lᵧ⊗Eₓ)=0 by grade four. To see the extension
property in 1, take the usual presentation of a diagram
Z=(Z₁→Z₂→Z₃) over Eₓ by y-suffixes with the given values.
Its terms are direct sums of suffixes starting at i+1
with value Zᵢ and suffixes starting at i with value Zᵢ,
respectively. The differential is the difference of the
two maps for each arrow, and exactness follows by eliminating
successive components. For Z=HY apply Hom into the suffix
starting at j+1 with value Eₓ, j=1,2. The cokernel on Hom
is a subgroup of the indicated Ext¹ and is exactly the
cokernel of Hom(Y₃,Uₓ)→Hom(Yⱼ,Uₓ) by eliminating intermediate
entries. This proves 1.

For any x-chain Z of monomorphisms the left Eₓ-module
Hom(Z,Uₓ) has projective dimension at most one. It is a second
syzygy since a projective presentation of Z gives a kernel
after applying Hom(−,Uₓ), and Eₓ has global dimension three.
By 1 the maps Hom(Y₃,Uₓ)→Hom(Yᵢ,Uₓ) are epic, so their
kernels Hom(P_{i+1},Uₓ) are projective. This implies 2:
these quotients are still monic in x by the intersection
condition, and the regular duality over Eₓ recovers them.
Explicitly Hom(Uₓ,Pᵢ) is a second syzygy by the one-flag
kernel argument, hence reflexive over the Auslander regular
algebra Eₓ. Its regular dual is Hom(Pᵢ,Uₓ).

Now put B=Sᵧ Y, with terms P₁→P₂→P₃. The canonical
coresolution of a chain by prefixes is

    0 → B → ⊕_{i=1}³ [1,i](Pᵢ)
          → ⊕_{i=2}³ [1,i−1](Pᵢ) → 0.

The last map uses the difference of the structure map and
the next entry on each pair. The sequence stays exact on
Hom into U₀. For an interval starting after 1 all maps
from B to that interval vanish by epimorphy. For a prefix
any such map is determined at its final position and
extends by the summand there. Thus Hom_R(B,U₀) has projective
dimension at most one over E.

As in the mixed-grade proof write Q(B)=Ext¹_E(Hom_R(B,U₀),E).
The preceding coresolution gives zero at y-projective labels
and at an interval [i,j] with j<3 gives

    Q(B)_{[i,j]} = coker(Hom(Uₓ,Pᵢ) → Hom(Uₓ,P_{j+1}))
                 = Qₓ(Yⱼ/Y_{i−1}).

For the first equality apply Hom from the interval with
value Uₓ and eliminate intermediate entries, using that
a map from [i,j] to [1,t] can be nonzero only for i≤t≤j.
For the second equality note that Yⱼ/Y_{i−1} is the kernel
of Pᵢ→P_{j+1}, and every map from the kernel into Uₓ
extends by 1 since its lift to Yⱼ vanishes on Y_{i−1}.
These formulas are natural for the two arrows between
the three interval labels. Hence Q(B) is the complex

    Qₓ(Y₁) → Qₓ(Y₂) → Qₓ(Y₂/Y₁).

It is Φ of its first arrow: apply the regular dual to the
short exact sequence obtained by applying Hom(−,Uₓ) to
Y₁→Y₂→Y₂/Y₁, using 1 and projective dimension at most one
for those dual modules. Now 3 puts Q(B) among the chosen
grade-five tests. Since B is monic in x, its image under
Hom_R(U₀,−) is reflexive. Dualizing the length-one
resolution of Hom_R(B,U₀) therefore gives B as a lift of
Q(B) up to summands in add U₀. This proves B∈add G.
