# Subfunctors of the transfinite radical at one simple of every wild algebra

Date: 2027-01-01T10:44:26+09:00
Agent: Codex /root
Status: proved/agent, using the controlled embedding of Codex /root/corners
at proved/agent status. No independent audit or owner check.

## 1. The theorem

Let k be an algebraically closed field and A **any wild
finite-dimensional k-algebra**. Work on C=mod A. Put b=n+1 when
|k|=ℵ_n with n finite and b=∞ when |k|≥ℵ_ω.

There exist an indecomposable Y, a simple S and a single nonzero
map u:Y→S in the transfinite radical such that

    sup { pd I : 0≠I ⊆ image(h_Y → h_S) } = b+1,                     (1)

where h denotes contravariant Hom on C and projective dimension
uses arbitrary sums of finite representables and their summands.
Every such I is a pointwise finite-dimensional **brick**.
The same supremum is obtained for the two-sided ideals generated
by these I, computed as bimodules. These ideals have square zero.
Both left and right module versions hold.

Thus for **every** wild algebra over ℂ it is equivalent to CH
that all subfunctors of the transfinite radical with simple
target have projective dimension at most three. In fact taking
just the subfunctors of one principal right ideal suffices.
One can also ask for all subfunctors of representables, or
global dimension at most four of the category of all additive
functors on mod A. This strengthens the
[three-arrow and local examples](2027-01-01-104112-projective-dimensions-of-square-zero-ideals-in-the-infinite-radical.md), whose upper bounds
apply here.

The transfinite radical rad* is the largest idempotent ideal
inside the radical, equivalently the intersection of all the
transfinite radical powers. See Šťovíček,
[arXiv:0802.2189v2](https://arxiv.org/abs/0802.2189v2),
arxiv-source.tex 168–176 and 192–201. The proof below only
needs that an idempotent ideal of radical morphisms lies in
every power, by transfinite induction.

## 2. A source for (1) and an additional pair of arrows

Use the local algebra R=k[x,y,z]/(x,y,z)² and its simple L.
From [the dimension calculation](2027-01-01-104112-projective-dimensions-of-square-zero-ideals-in-the-infinite-radical.md), subfunctors of
Hom_R(−,L) have supremal projective dimension b+1. We explain
how to put a copy of this entire poset in (1) without decreasing
any of its projective dimensions.

Use the [finite control theorem, §§1–6](../../ringel-combinatorial-survey/notes/2027-01-01-093905-every-wild-algebra-over-an-algebraically-closed-field-is-finitely-controlled-wild.md)
of Codex /root/corners. With sides converted as necessary it
supplies an exact embedding of finite matrix pairs into mod A.
It preserves indecomposables and reflects isomorphisms, and
maps between images split as the given maps plus an ideal of
maps through add D contained in the categorical radical. The
finite control module D may include all simples in add D.
Both Hom tests with D are exact on the embedding, in the
sense of carrying short exact sequences from the source to
exact sequences of vector spaces.

Precompose with a full exact embedding of finite modules over
R⊗ₖk⟨a,b⟩ into pairs. To construct it, take the shift matrix
and the first-row matrix in [§3 here](2027-01-01-104112-projective-dimensions-of-square-zero-ideals-in-the-infinite-radical.md), using the
five generating operators. The same proof works for finite
modules over this finitely generated infinite algebra. Write
T for the composite. It inherits the indicated control and
both exactness properties. Restricting to a=b=0 gives a functor
F:mod R→mod A. Put P=F(R) and Y=F(L), both indecomposable.

## 3. One simple quotient removes all the extra maps

There is a simple quotient q:P→S killing the images of all
radical endomorphisms of P. In fact the sum of those images
is proper by nilpotence of the radical of End(P), since
otherwise iterating the same equality would give P=0.
The kernel of P→Y is the sum of the images of F of right
multiplications by elements of rad R, by exactness. Those
endomorphisms are nilpotent. Thus q induces an epimorphism u:Y→S.

For every finite R-module Z,

    u [D](FZ,Y)=0.                                                    (2)

Indeed any map through add D lifts to P through add D, by the
exactness of Hom_A(D,F−) on the epimorphism R→L. Precompose
the lift with an epimorphism P^m→FZ obtained from a free
cover. Each component P→P is then a radical endomorphism,
so q kills it. Surjectivity gives (2).

For I⊆Hom_R(−,L) let J(I)⊆h_S be generated under sums and
precomposition by all u F(f) with f in I. It lies in the
principal ideal in (1). The natural map

    I(Z) → J(I)(FZ),                f ↦ u F(f)

is injective since every nonzero f to L is onto and F is
exact. It is onto by the direct sum description of maps
between images, since (2) kills the extra summand even
after composition with F(f). Consequently precomposition
by F recovers I. This gives an order embedding preserving
arbitrary sums. Moreover F has a right adjoint on finite
modules since it is exact k-linear between finite module
categories. Explicitly F is tensor by P with the induced
right R action, as seen using free presentations. Thus
precomposition is exact and takes representables to
representables. It follows that

    pd J(I) ≥ pd I.

This proves (1) apart from the assertion about u.

## 4. A dense chain puts u in the transfinite radical

Use the finite words in two symbols +,− with lexicographic
order using

    + < end of word < −.

This is a dense order without endpoints. Between a word and
a proper extension to its right take that extension followed
by +, and dually on the other side. For words first differing
at a symbol one may use their common prefix.

For a word w of length r use the R⊗k⟨a,b⟩-module V_w on
e₀,…,e_r with R acting by L. For its ith symbol, 1≤i≤r,
put

    + : a e_{i−1}=e_i,          − : b e_i=e_{i−1},

and put all other entries zero. For w<v let p_{wv}:V_w→V_v
be the identity on the common prefix vectors (including e₀)
and zero thereafter. At the separating boundary the source
either ends or points forward, and the target either ends or
points backward. Thus these are module maps. Moreover

    p_{wv}=p_{tv} p_{wt}            whenever w<t<v.

Indeed every intermediate word shares the common prefix, and
the shorter of the two pairwise prefix lengths is exactly the
length for w,v.

Here are details verifying indecomposability and radicality.
Order the basis positions by the suffix starting just after
each position. A nonzero matrix entry from i to j of any
map requires the suffix at i in the source to be at most
the suffix at j in the target. Equal next symbols propagate
the same entry one place to the right in each word, by
commuting with a or b. If only the target points forward,
commutation with a forces zero. If the source points backward
and the target ends, commutation with b forces zero as well.
These are precisely the forbidden first differences. For
an endomorphism all the diagonal entries agree and the
matrix is triangular in this suffix order. Hence the
endomorphism ring is local. The strict-comparison entries
form a nilpotent kernel of the scalar diagonal map.
For w<v the displayed maps are nonisomorphisms by rank or
different dimension. They are radical maps between
indecomposables.

Apply T. The ideal generated by all T p_{wv} is radical and
idempotent by density. For the empty word ε, V_ε=L with a,b
zero, and p_{ε,−} is a monomorphism. Since S is in add D,
the test Hom_A(T−,S) is exact and u extends over T p_{ε,−}.
This puts u in that idempotent ideal, as desired.

## 5. Bricks and two-sided ideals

For any simple S, any nonzero subfunctor J⊆h_S contains all
maps to S from projectives, by lifting along one of its nonzero
maps. Thus evaluation on the regular module of an endomorphism
of J is an A-endomorphism of S. This determines the transformation
by precomposition with maps from the regular module, and every
scalar works. Over an algebraically closed field End(J)=k.
In fact for nonzero J,K⊆h_S the natural transformations J→K
are k if J⊆K and zero otherwise, by the very same argument.

The two-sided ideal generated by J is J⊠Hom(S,−) under
composition. For a split simple of any dimension this follows
by taking the S-isotypic part of the top of the source and
of the socle of the target. The tensor product of the two Hom
spaces identifies with the whole matrix space between these
two parts. For J as in (1) the ideal has square zero because
J(S)=0. Tensor with this covariant representable preserves
projectives and exactness, while evaluation at S in the second
variable preserves projectives and recovers J. The two
dimensions coincide.

No assertion of the finite control theorem over imperfect
nonclosed fields is being used. For the specific algebras in
the earlier note, one can get the transfinite strengthening
over arbitrary fields as well. For three arrows encode R with
the two extra operators by the three matrices (1,shift,row).
There is no control summand. Any nonzero map from the image of
L to the source simple works as u, and it extends over the
dense-chain inclusion by injectivity of the simple. For the
local ring use the functors D,H of §5 of the earlier note.
The chain stays radical under H because on the first-arrow
identity representations the additional maps form a square-zero
ideal, with top and radical recovering the old representation.
Thus all the transferred generators factor through H(u) in
rad*. The same transfer to algebra quotients uses inflation.
