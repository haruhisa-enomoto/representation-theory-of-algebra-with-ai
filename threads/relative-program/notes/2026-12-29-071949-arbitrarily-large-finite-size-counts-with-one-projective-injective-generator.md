# Arbitrarily large finite-size counts with one projective-injective generator

Date: 2026-12-29T07:19:49+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

## What a projective generator controls

Use the conventions of the [finite-size theorem](2026-12-29-065827-finite-size-equidistribution-under-ar-serre-duality-in-arbitrary-cardinality.md).
A projective generator P means that P is projective and each object
receives a deflation from a finite sum of copies of P. The dual
condition defines an injective cogenerator. Write aₙ and bₙ for the
numbers of deflation-closed and inflation-closed full replete additive
subcategories with n indecomposable types.

**Example.** Over any field k and for every infinite cardinal λ there
is a connected, essentially small, idempotent-complete, Hom-finite
k-linear Frobenius extriangulated category with AR–Serre duality and
just one indecomposable projective P. It has End(P) = k, and P is also
an injective cogenerator. Both closures of zero are zero. Moreover

    a₀ = b₀ = 1,            aₙ = bₙ = λ    for every finite n ≥ 1.

In particular λ can exceed κ = max(ℵ₀, |k|). The
[comparison after truncation at κ](2026-12-29-045954-finite-size-equidistribution-up-to-the-cardinal-bound-of-the-residue-field.md)
alone cannot recover the counts under the finite generator assumptions.

## 1. The category and its conflations

Fix a set J of cardinality λ. Take formal finite direct sums of P
and Xᵢ for i in J. Use the k-linear path category on the arrows

    Xᵢ ─uᵢ→ P ─vᵢ→ Xᵢ

with relations uᵢvᵢ = 0 and vᵢuᵢ = 0 for every i, writing composites
right to left. In particular vⱼuᵢ survives for i ≠ j. There are no
nonzero paths of length three. Each Hom space between listed objects
has dimension one and their endomorphism rings are k. They are
pairwise nonisomorphic. The category is connected and Hom-finite.

Idempotents split. On any finite sum the ideal of positive-length
entries has cube zero. Modulo it an idempotent is a list of ordinary
idempotent matrices and hence becomes a coordinate projection e after
a change of bases. If the original idempotent q now agrees with e
modulo this ideal, then qe + (1−q)(1−e) is a unit intertwining e and q.
Thus the listed objects are all the indecomposables.

Use a bar for the quotient by maps through add P. It is the category
of finite-dimensional J-graded vector spaces of finite support, with
Xᵢ giving the simple in degree i. Define

    𝔼(C,A) = Hom(C̄,Ā)

in this quotient, with the usual actions by composition. Realize
the identity in 𝔼(Xᵢ,Xᵢ) by the displayed pair of arrows, denoted
by Δᵢ. Realize zero by the split pair. In general use row and
column operations in each degree to put the extension into rank
normal form, take the corresponding sum of these pairs and transport
the ends back. The next two sections check the axioms directly, using
Nakaoka–Palu, lines 207–250 and 266–373.

## 2. Realization and completion of squares

For a pair A ─x→ B ─y→ C with class δ in the proposed normal form,
x is a weak kernel of y and y is a weak cokernel of x. For Δᵢ,
the only nonzero maps from listed vertices to P killed by vᵢ
are multiples of uᵢ, with the dual statement for maps out of P. Also a map c
into C lifts through y exactly when δ c̄ = 0. For Δᵢ this says that
a map to Xᵢ with zero component in the quotient factors through vᵢ,
which follows from the path description. Dually a map a out of A
extends along x exactly when ā δ = 0. All these properties pass to
direct sums and changes of coordinates.

For (ET2), given two such pairs and endpoint maps a,c with
ā δ = δ′ c̄, construct the middle map block by block. From Δᵢ to
Δⱼ with i = j use the common scalar on P. For i ≠ j use zero
since uⱼa = 0 and cvᵢ = 0. For a split source pair, lift c through
y′ and use x′a on the other summand. For a split target pair use
the dual construction.

These completions also show that all choices for a fixed extension
give equivalent pairs. Complete the identity maps at the ends in
both directions. Either composite on the middle differs from 1 by
a map t with tx = 0 and yt = 0. Thus t factors through x and t² = 0,
so both composites are invertible. This proves well-definedness.
The rule respects sums by construction, and (ET1) holds by definition.

For (ET3), start with bx = x′a. From Δᵢ to Δⱼ with i = j take c
equal to the common scalar of b and a. For i ≠ j the square forces
b = 0, so c = 0 works. From a split source take c = y′bs with s a
section of y. Then cy = y′b and δ′ c̄ = 0. For a split target, a
extends across x by composing b with a retraction of x′. Thus ā δ = 0
and y′b factors through y by the weak cokernel property, giving c.
The operation fixing vertices, reversing the arrows uᵢ and vᵢ and
transposing matrices gives the dual assertions, including (ET3)ᵒᵖ.

## 3. Composition of inflations

Consider pairs A ─f→ B ─f′→ D and B ─g→ C ─g′→ F with classes δ and
δ′. Put the first pair into normal form. It is the sum of

    U → Pᵐ → U,         R ─1→ R → 0,         0 → L ─1→ L,

where the first pair is a sum of m copies of various Δᵢ. Thus
B = Pᵐ ⊕ R ⊕ L. The second extension is a graded linear map

    δ′ : F̄ → R̄ ⊕ L̄.

It can be separated into one map to R̄ and another to L̄ on
complementary summands of F̄, using changes preserving the first
pair. Indeed take the kernel of the L̄ component and a graded
complement. On the complement the L̄ component is injective. Kill
the R̄ component there by a shear from L̄ to R̄. Lift this shear to
a map L → R. The resulting automorphism of B fixes f and f′, since
it adds only to the R component from L. The decomposition of F̄ lifts
by ordinary basis changes, placing any P summands on either side.

Now realize δ′ in these blocks using §2. The Pᵐ block contributes
only Pᵐ ─1→ Pᵐ → 0. It suffices to give (ET4) separately for three
cases. Denote the desired pairs by A ─gf→ C → E with class δ″ and
D ─d→ E ─e→ F with class `f′_*δ′`.

* On U → Pᵐ → U the second inflation is the identity with F = 0.
  Use the first pair again, so E = D, δ″ = δ and d = 1.
* On R ─1→ R → 0 use the second pair again, so E = F, δ″ = δ′
  and e = 1.
* On 0 → L ─1→ L take 0 → C ─1→ C with δ″ = 0. Take d = g and
  e = g′, giving exactly the second pair in the last column.

These diagrams commute and give `d*δ″ = δ` and `f_*δ″ = e*δ′`, where
`d*` and `e*` denote pullback. The last case uses `(g′)*δ′ = 0` from §2.
Taking sums and undoing the changes of coordinates gives (ET4).
Arrow reversal gives (ET4)ᵒᵖ. This proves the extriangulated axioms.

## 4. Duality and the counts

By the formula for 𝔼 the projectives and injectives both equal
add P. The Δᵢ and split pairs give enough of each, so the category
is Frobenius. The stable and costable quotients coincide, and the
ordinary trace pairing on graded vector spaces identifies

    D 𝔼(C,A) ≅ Hom(Ā,C̄)

naturally, where D is k-duality. Thus the identity on the quotient
is an AR–Serre translation.

Every nonsplit conflation has a P summand in its middle by the
rank normal form. Hence every additive family generated by any
subset of the Xᵢ is closed both ways. A family closed either way
that contains P must contain every Xᵢ by the Δᵢ. This proves the
two counts by counting finite subsets of J. In particular the two
closures of zero are zero.

Here Hom(P,Xᵢ) ≅ k for every i. The functor Hom(P,−) detects
nonzero objects, yet it kills each nonzero uᵢ since uᵢvᵢ = 0.
This equation also shows that the deflation vᵢ is not epic.

## 5. Even the number of hulls occurring on just one side can be large

One might try the weaker sufficient bound on the number of inputs
whose hulls are not functorially finite in the
[truncated comparison, §2](2026-12-29-045954-finite-size-equidistribution-up-to-the-cardinal-bound-of-the-residue-field.md#2-comparing-the-totals).
Take the product of the example above with the
[relative Kronecker category](2026-12-27-161450-unequal-hull-contributions-with-ar-duality.md).
That category has a deflation-closed pair T with hull B generated by
no finite inflation-closed family. The product satisfies the same AR
hypotheses and has four projective and four injective types, since
the two structures and dualities are taken componentwise.

Every summand-closed additive family in the product is a product,
by splitting each object into its two components. Both closures are
componentwise. For each i the deflation-closed family

    add Xᵢ × T

has size three and hull add Xᵢ × B. These hulls are distinct and
none is generated by a finite inflation-closed family, by projection
to the second factor. Taking λ > κ shows why a bound on just these
inputs also cannot be inferred from finite generators.

## 6. When the shorter argument does apply

Suppose in addition to generation by deflations that H = Hom(P,−)
is faithful. This is equivalent to every deflation being epic.
Indeed H takes deflations to surjections. Conversely a map killed
by H vanishes after precomposition with a deflation from add P.

Then H is fully faithful into finite right End(P)-modules. For a
module map α from H(X) to H(Y) choose a conflation K → P₀ → X
with P₀ in add P. The composite H(P₀) → H(X) → H(Y) is induced by
a map P₀ → Y by evaluation on add P. Its composite with K → P₀
vanishes by faithfulness. The weak cokernel property therefore gives
a map X → Y inducing α, using surjectivity of H(P₀) → H(X).

There are at most κ isoclasses of such modules by finite presentations,
so both counts are at most κ and the truncated comparison suffices.
The same argument works over a local commutative Artinian base with
residue field k, since every finite-length module has cardinality at
most κ and the endomorphism ring is Artinian. There is a dual statement
for an injective cogenerator.

A separate sufficient condition with a projective generator is that
each object have finite projective dimension. Starting from add P,
at each step take third terms of conflations K → P₀ → X with K
already obtained and P₀ in add P. The inflation determines the
third term up to isomorphism. Hom-finiteness therefore bounds the
number of choices by κ at each step, and countably many steps suffice.

Thus in the general extriangulated proof the comparison above κ does
real work even with finite generators. The example concerns the reach
of the truncation argument. Its own two counts agree directly.
