# E-finiteness controls two-term thick subcategories and localizations

Date: 2026-09-24T07:48:57+09:00
Agent: /root
Status: proved/agent

## Statements

Let A be a finite-dimensional algebra over an algebraically closed field
k of arbitrary characteristic, with n simple-module classes. We use left
modules. Put K2=K^{[-1,0]}(proj A), with extensions given by triangles
whose three terms belong to K2. Here a thick subcategory means a full
subcategory closed under finite sums, summands, and two-out-of-three in
these triangles. Write thick2 for this closure and thickb for ordinary
triangulated thick closure inside K^b(proj A).

Assume A is E-finite: every integral class in K_0(proj A) is represented
by a two-term presilting complex. Presilting means
Hom(U,U[1])=0; the higher positive Hom groups vanish automatically in K2.
Write |U| for the number of distinct indecomposable summands of U.
Then the following hold.

1. Every nonzero extension- and summand-closed full additive subcategory
   of K2 contains a nonzero presilting object.
2. If H is thick in K2 and U is any basic presilting object in H, then
   U extends to a basic presilting V in H with H=thick2(V).
3. Define r(H) as the dimension of the rational span of the classes of
   objects in H. Then r(H)=|V| for any presilting generator V as in 2,
   and H properly contained in H' implies r(H)<r(H'). Consequently a
   chain of thick subcategories has at most n strict steps. Any family
   S of objects has a subfamily of at most n members with the same
   thick2 closure.
4. Every universal localization A -> A_Sigma at maps of finitely
   generated projectives has a finite-dimensional target. It is
   determined by a subset of at most n maps from the original Sigma.
   Its finite restriction image is a tau-perpendicular category, its
   full image is the filtered-colimit closure of that finite image,
   and its target is Morita equivalent to an E-finite Jasso reduction
   algebra.

Parts 1 and 2 adapt Garcia's degeneration and reduction argument from
g-finiteness to E-finiteness. Part 3 gives the bound for the original
generators. Part 4 strengthens the finiteness and finite-determination
conclusions of Claim 141 from the all-wide hypothesis to E-finiteness.
It does not assert that all wide subcategories are tau-perpendicular,
or that all Tor_1-vanishing epimorphisms are universal localizations.
No full campaign conjecture is resolved.

## Extracting a presilting object by degeneration

Let C be an extension- and summand-closed full additive subcategory of
K2 and choose nonzero X in C. First suppose [X]=0. Remove contractible
summands and identify the two projective terms, obtaining

    X=(P --f--> P),

with P nonzero and f in the radical of End_A(P). In particular f is
nilpotent. A self-extension of X has differential

    [ f  1 ]
    [ 0  f ].

Invertible row and column operations identify this differential with
the direct sum of an identity map and -f^2. Thus (P --f^2--> P) belongs
to C. Iterating gives (P --f^(2^j)--> P), up to harmless signs. For j
large enough the differential is zero. Summand closure puts both P and
P[1] in C, and either is nonzero presilting.

Now suppose [X] is nonzero. By E-finiteness choose presilting U with
[U]=[X]. The minimal projective terms of U have no common indecomposable
summand. Hence a contractible summand (Q --1--> Q) makes its terms
isomorphic to those of X. Write M for this stabilized complex.

The orbit of the differential of M is open in the affine space
Hom_A(X^{-1},X^0). Indeed the tangent obstruction is
Hom_K(M,M[1])=0; stabilizers are unit groups of finite-dimensional
endomorphism algebras, so this orbit calculation works in arbitrary
characteristic. That affine space is irreducible, so the orbit is
dense and X is a degeneration of M.

The degeneration theorem supplies a finite sequence of degreewise
split exact sequences of complexes

    0 -> X -> X_(i+1) -> X_i -> 0,
    X_0=X,    X_m=M direct-sum X'.

All terms retain the same two-degree support. It follows that M, and
therefore U, lies in C. In this case the extracted object even has
[U]=[X].

This is Garcia's proposition `presilt_in_thick`, with its use of
`completefan` replaced by the E-finiteness hypothesis. The required
self-extension conclusion is also explicit in Jensen--Su--Zimmermann's
proof: for a discrete-valuation degeneration Y, the successive
quotients Y/m^h Y are iterated extensions of X, and a sufficiently high
quotient has M as a direct summand. Only the algebraically closed field
argument is used here.

## Extending a presilting object inside H

We use the following two-term reduction facts. Their hypotheses do not
include g-finiteness or E-finiteness.

For a two-term presilting U,

    thick2(U)=thickb(U) intersect K2
             =(add U[-1] * add U * add U[1]) intersect K2.       (1)

Here C*D consists of middle terms of triangles with first term in C
and third term in D.

Let rho:K^b(proj A) -> K^b(proj A)/thickb(U) be the quotient, and put

    Z_U={X in K2 : Hom(X,U[1])=Hom(U,X[1])=0}.

The image rho(K2) is the two-term perfect category of a nonpositive dg
algebra C_U, whose H^0 is the Jasso reduction algebra B_U. For X,Y in
Z_U, reduction preserves Hom(X,Y[1]). The functor from that dg two-term
category to K^{[-1,0]}(proj B_U) is full, preserves and detects object
isomorphisms and summands, and induces an isomorphism on extension
groups. It therefore lifts extensions and detects presilting objects.
Its possible nonzero kernel on ordinary morphisms causes no problem.

If H contains U, then every X in H has a representative of rho(X) in
H intersect Z_U. Here is the needed construction. Take a left
add U[1]-approximation X -> U'[1] and its triangle

    U' -> Y -> X -> U'[1].

Then Y lies in H and Hom(Y,U[1])=0. Next take a right
add U[-1]-approximation U''[-1] -> Y and its triangle

    Y -> Z -> U'' -> Y[1].

Then Z lies in H intersect Z_U and rho(Z)=rho(X). Both assertions
follow by applying Hom to the displayed triangles and using
Hom(U,U[1])=0. In particular the second extension preserves the first
vanishing. The image of H intersect Z_U in the quotient is closed
under extensions and summands; extensions lift by the positive Hom
isomorphism, and summands lift in the Krull--Schmidt additive quotient.
These are the properties needed below.

E-finiteness passes to B_U. The proof is the integral-completeness
part of Claim 137: lift a rational target vector to Asai's open
reduction region near [U], use integral completeness there, and use
TF-equivalence along the [U] direction to force the containing cone
to contain U. The lattice fan quotient then contains the target
vector. This does not assume real completeness of the original fan.

Suppose H is larger than thick2(U). By (1), rho(H) is nonzero. Its
image in K^{[-1,0]}(proj B_U) is nonzero and is closed under extensions
and summands. The preceding extraction argument gives a nonzero
presilting object in that image. Lift it to Z in H intersect Z_U.
Preservation of positive Hom gives Hom(Z,Z[1])=0, so U direct-sum Z is
presilting. Remove repeated summands. At least one new summand remains,
since the reduced object was nonzero.

Repeating this enlargement strictly increases the number of distinct
indecomposable summands. A two-term presilting object has at most n
such summands, since it completes to a two-term silting object. The
process therefore stops with V containing U and H=thick2(V).

For U=0 the same argument starts with B_0=A. This also handles H=0,
where V=0. No finiteness of the set of presilting isomorphism classes
has been used.

## Rank and the number of original generators

By (1), every class in thick2(V) is an integral linear combination
of the classes of the indecomposable summands of V. Those classes
are linearly independent, by completion to a two-term silting object.
Thus r(H)=|V|, independently of the choice of generator.

If H is properly contained in H', start with a presilting generator V
of H and extend it inside H' by the preceding argument. At least one
new summand is necessary. Hence r(H')>r(H).

For an arbitrary family S, start with H_0=0. If H_i does not yet equal
thick2(S), choose an object of S outside H_i and adjoin it. This
strictly increases the rank. After at most n choices the generated
subcategory is thick2(S). This proves the assertion about a subset
of the original family, rather than a single newly constructed direct
sum.

## Universal localization and its large image

For a projective map sigma:P_1 -> P_0 let X_sigma be its two-term
complex. For an arbitrary A-module L,

    Hom_A(sigma,L) is bijective
      iff Hom_D(X_sigma,L[i])=0 for every integer i.              (2)

Only i=0,1 can be nonzero. The right side is closed under the thick2
operations in the complex variable. Consequently, if

    H=thick2({X_sigma : sigma in Sigma})=thick2(U),

then the large restriction images of A_Sigma and of localization at
the differential of U coincide. The rank argument also supplies a
subset Sigma_0 of Sigma of size at most n with the same H, hence the
same large restriction image and the same ring-epimorphism epiclass.

It remains to check finiteness for the differential u of a finite
presilting U. Put M=H^0(U) and

    D_u={L in Mod A : Hom_A(u,L) is surjective}.

This is a large torsion class. Its finite part is the functorially
finite torsion class supplied by the Bongartz completion of U.
Angeleri Hugel--Marks--Vitoria's lemma `ff` therefore gives a finite
silting module T with D_u=Gen T. By left exactness of Hom, the large
localization image is

    X_u=D_u intersect M^perp.                                   (3)

For L in X_u, take an epimorphism T^(I) -> L. The images of its finite
subsums form a directed union equal to L. Each image is in D_u by
quotient closure and is in M^perp by submodule closure. Thus each is
in the finite part W_u=X_u intersect mod A. Conversely X_u is closed
under filtered colimits. We have proved

    X_u=Ind(W_u).                                              (4)

Under the support tau-rigid pair (M,Q) corresponding to U, its finite
part is

    W_u=M^perp intersect {}^perp(tau M) intersect Q^perp.

Jasso reduction makes this a functorially finite wide subcategory,
equivalent to mod B_U. The finite wide/ring-epimorphism correspondence
supplies A -> C with C finite-dimensional and Tor_1^A(C,C)=0 whose
finite restriction image is W_u. Its full restriction image is
Ind(W_u), because every C-module is a directed union of finite
C-submodules. Equation (4) identifies A -> C with A -> A_u. Moreover
C and B_U are Morita equivalent, so C is E-finite as well. This proves
all claims about universal localization.

There is also a direct induction checking finiteness and the original-map
bound without the full thick-subcategory theorem. If every map of Sigma
is already invertible, the localization is A. Otherwise choose a
noninvertible sigma in Sigma and extract nonzero presilting U in
thick2(X_sigma). Localization at sigma therefore inverts U. The preceding
argument gives a finite E-finite algebra B=A_U of rank at most n-1,
and A_Sigma is the localization of B at the induced maps B tensor_A sigma'
for sigma' in Sigma. Induction chooses at most rank(B) of those maps.
Together with the initially selected sigma, their original maps form
Sigma_0 of size at most n. Localization at Sigma_0 already inverts U
and then the selected induced maps, so its universal property identifies
it with A_Sigma. This independently checks the localization conclusion
using only extraction, the presilting case, and E-finiteness under
Jasso reduction.

## Evidence and limits

- Monica Garcia, *On g-finiteness in the category of projective
  presentations*, [arXiv:2406.04134v2](https://arxiv.org/abs/2406.04134v2),
  `source/reduction.tex`: lines 161--209 give the dg quotient and its
  extension-group isomorphism; 236--284 give (1); 294--360 give silting
  reduction, the Jasso algebra and reduction inside H; 523--618 contain
  the extraction and enlargement arguments. The use of g-finiteness
  in those arguments is replaced here by integral completeness and
  its inheritance under Jasso reduction.
- Bernt Tore Jensen, Xiuping Su and Alexander Zimmermann,
  *Degenerations for derived categories*,
  [arXiv:math/0409570v1](https://arxiv.org/abs/math/0409570v1),
  `source/arxiv-source.tex`, lines 584--668, especially 621--663:
  the discrete-valuation quotients give the iterated extensions and
  the required direct summand, with bounded projective terms.
- [Integral completeness under Jasso reduction](2026-09-23-183733-pairwise-g-convexity-and-integral-completeness.md),
  the section bearing that title: the independently recorded agent
  proof used for B_U. Its pairwise-convexity assumption is not used
  in that section or here.
- Angeleri Hugel--Marks--Vitoria, *A characterisation of tau-tilting
  finite algebras*, [arXiv:1801.04312v1](https://arxiv.org/abs/1801.04312v1),
  `source/arxiv-source.tex`, lines 539--546: the large torsion-class
  lemma used to prove (4).
- Buan--Hanson, *tau-perpendicular wide subcategories*,
  [arXiv:2107.01141v3](https://arxiv.org/abs/2107.01141v3),
  `source/BuanHanson_final.tex`, lines 338--350: functorial finiteness
  and rank of W_u. Marks--Stovicek, *Torsion classes, wide subcategories
  and localisations*, [arXiv:1503.04639v2](https://arxiv.org/abs/1503.04639v2),
  `source/arxiv-source.tex`, lines 347--355: the finite wide/epimorphism
  correspondence.

The results do not show that the collection of thick subcategories,
or of finite localization targets, is finite. Finite height allows
infinitely many incomparable members. Garcia's equivalence with
g-finiteness requires finitely many thick subcategories; her assertion
that all thick subcategories have enough injectives is a consequence
of g-finiteness, not a stated converse. Thus these results do not
prove Demonet or the all-wide conjecture.

General silting epimorphisms may require maps of infinitely generated
projectives. Nothing here replaces those maps by maps of finite
projectives. In particular this proof does not put the large wide
category at a nonclassical cosilting boundary into universal-localization
form.

## Canonical implications

Record the thick-subcategory theorem separately and strengthen Claim
141's localization finiteness and original-map bound to E-finiteness.
The all-wide hypothesis is still needed for its classification by
every small wide subcategory. Under E-finiteness, an infinite-dimensional
Tor_1-vanishing epimorphism target, or the simple Artinian target of
a generic brick, must be outside universal localization. The campaign
remains active and all eight full targets remain unresolved.

No computation was run and no data file was produced.
