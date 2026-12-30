# Large magnitude and minimal global dimension

Date: 2026-10-02T18:49:22+09:00
Agent: Codex (Astra, high)
Status: sourced bounds and symbolic counterexamples; weak finite-dimensional
existence principle unresolved. No numerical scan or new proof campaign.

This note answers the owner's explicit extension of the hereditary question:
does minimal global dimension identify large magnitude in a derived class?
Assume k algebraically closed throughout and finite-dimensional right modules.
Magnitude always means chi(mod A), not the magnitude chi(A) of A itself.
The source checks and short symbolic deductions below are not owner-checked.
The frozen manuscript was read for scope only and was not modified.

## Main conclusions

* The strong principle is false, even in finite-global-dimension classes
  with no hereditary representative: there are representation-finite
  global-dimension minimizers of magnitude 6 and 7 in the same class.
  The counterexample is disconnected and uses products; it does not settle
  the connected restriction.
* The weak principle, minimizing over representation-finite representatives,
  is not refuted here. In non-Dynkin classes, existence of a magnitude
  maximum itself must not be assumed.
* Minimizing over all representatives is different and can select only
  representation-infinite algebras. An explicit affine E6 example below
  has minimum 1 over all representatives, but 2 over the finite ones.
* There is already a useful LARGE-value structural characterization:
  for connected nonsemisimple representation-finite self-injective A,
  chi(mod A)/rank(A) <= 25/4, with equality exactly at stable tree type E8.
  This is an elementary corollary of the published exact formula, not a
  newly discovered theorem. The universal constant is attained.
* Fixed rank alone has no upper bound. Fixed indecomposable count or fixed
  algebra dimension does provide a bound, with very different meanings.

## Separate the assertions before testing them

For a fixed derived equivalence class D, let R(D) be its nonempty set of
representation-finite representatives, considered up to Morita equivalence.
Define d_rf = min{gldim A : A in R(D)}, with values in N union {infinity}.
Let d_all be the analogous minimum over all finite-dimensional representatives.
These minima exist by well-ordering, using infinity if all entries are infinite.
Do not define M as an attained maximum in advance.

Weak assertion: there is A in R(D) with gldim A=d_rf and
chi(mod B)<=chi(mod A) for every B in R(D).

Strong assertion: every A in R(D) with gldim A=d_rf has that property.

The strong assertion implies the weak one; both assert existence of a
magnitude maximum. Merely finding two unequal magnitudes at equal global
dimension does not refute either unless minimality is proved.

Finiteness of global dimension is derived invariant (Happel, Lemma 1.4).
Consequently a derived class either has entirely finite global dimensions
or entirely infinite global dimensions. In the infinite case all members
of R(D) minimize global dimension. The weak assertion becomes exactly
existence of a magnitude maximum; the strong assertion becomes constancy
of magnitude. Neither encodes homological simplicity in that case.

The stronger proposed *characterization* "maximizers are exactly the
global-dimension minimizers" fails already in connected type A3:
k(1->2->3) has global dimension 1, whereas its quotient by the length-two
path has global dimension 2; both belong to the A3 derived class and
both have maximal magnitude 3. This uses the known all-type-A equality,
not an assumption that a computed value is maximal.

## A symbolic finite-global-dimension counterexample to the strong assertion

Let H be a path algebra of type D4 and
C=k(1->2->3->4)/(the length-three path).
BHK Remark 4.5 identifies C as tilted of type D4. Thus H and C are
derived equivalent and representation-finite, and their magnitudes are
respectively 5 and 4 (BHK Theorem 4.3 and Corollary 3.6).
Their global dimensions are 1 and 2.

For completeness, the right projectives of C have composition lengths
(3,3,2,1), starting at vertices 1,2,3,4. The only simple of projective
dimension 2 is S_1, whose minimal resolution is

    0 -> P_4 -> P_2 -> P_1 -> S_1 -> 0.

The other simple dimensions are 1,1,0. This proves gldim C=2 directly.

Let E be the two-vertex Nakayama algebra with arrows a:u->v and b:v->u
and relation "first a, then b equals zero". All path products in this
paragraph are written in traversal order. Its basis is e_u,e_v,a,b,ba,
so dim E=5. Its right projectives have composition series

    P_u = (u,v),       P_v = (v,u,v).

The simple minimal projective resolutions are

    0 -> P_u -> P_v -> S_v -> 0,
    0 -> P_u -> P_v -> P_u -> S_u -> 0.

Hence gldim E=2. Being Nakayama, E is representation-finite (five
indecomposables: the lengths 1,2 starting at u and 1,2,3 starting at v)
and chi(mod E)=2 by BHK Corollary 3.6.

Its centre is k(e_u+e_v) plus k ba, isomorphic to k[z]/(z^2).
Indeed ba is a nonzero path at v annihilated on either side by every
arrow, and commuting with a and b forces the coefficients of e_u,e_v
in a central element to agree.

Now set A=H x E and B=C x E. Products preserve representation finiteness;
componentwise derived equivalences show A and B derived equivalent.
The full Hom matrix is block diagonal, so magnitude is additive.
Global dimension is the maximum of the factor global dimensions. Thus

| Algebra | Rank | Global dimension | Magnitude |
| --- | ---: | ---: | ---: |
| H x E | 6 | 2 | 7 |
| C x E | 6 | 2 | 6 |

**Minimality over ALL representatives.** Their centre has a nonzero
nilpotent element, namely (0,ba). Derived equivalence preserves centres
(Rickard, Proposition 9.2). Every finite-dimensional hereditary algebra
over an algebraically closed field is Morita equivalent to a product of
acyclic path algebras, whose centre is a product of copies of k and
therefore reduced. This also covers global dimension zero.
No representative of this derived class can have global dimension <=1.
Thus d_all=d_rf=2, and B is a verified global-dimension minimizer which
does not maximize magnitude, since A has larger magnitude.

This proves the strong assertion false in finite global dimension without
a hereditary representative. It is a short agent symbolic proof using
literature inputs, valid in every characteristic. It is not a connected
counterexample and is NOT a counterexample to the weak assertion.

## Infinite global dimension

Let R=k[epsilon]/(epsilon^2). It has two indecomposables, is
representation-finite, and chi(mod R)=1. For example its Hom matrix,
in the order simple, regular, is [[1,1],[1,2]], whose inverse entries
sum to 1. Its simple has the periodic resolution by multiplication by
epsilon, so gldim R=infinity.

H x R and C x R are representation-finite and derived equivalent,
with magnitudes 6 and 5 and global dimension infinity. Since finiteness
of global dimension is derived invariant, d_all=d_rf=infinity in
this class. Thus this also refutes the strong assertion, and explains
why including infinity makes a global-dimension criterion degenerate.

In contrast, among representation-finite self-injective representatives,
derived equivalence preserves the stable AR type and rank, so the BHK
formula below makes magnitude constant. On that restricted class all
representatives are simultaneously minimizers and maximizers; this
does not relate large magnitude to small finite global dimension.

## All representatives versus representation-finite representatives

Take L=k(1->2->...->7)/(the path 2->3->4->5->6).
This is a linear Nakayama algebra with one relation of length four
starting at vertex 2. Fosse's theorem `thm:AnToQuipu` gives

    A_(7,(2))^(4) derived equivalent to k D_(2,2)^(2).

The underlying tree is the tripod with arms of lengths 2,2,2:
the extended Dynkin diagram affine E6. Thus the class contains a
representation-infinite hereditary algebra and d_all=1.
The single relation gives gldim L=2 (S_2 has resolution
0->P_6->P_3->P_2->S_2->0; other simples have projective dimension <=1).
L is representation-finite and has magnitude 7.

There is no representation-finite hereditary algebra in this derived
class: such an algebra would be Dynkin and its symmetrized Euler form
positive definite, whereas the affine E6 symmetrized Euler form has
a nonzero radical; derived equivalence preserves this form. Semisimple
representatives are excluded for the same reason. Hence d_rf=2.

Consequently the variant demanding a representation-finite maximizer
whose global dimension is d_all already fails because no
representation-finite representative reaches d_all. This is a domain
mismatch, not a refutation of the intended weak assertion using d_rf.

## Known upper bounds and what they mean

Write n for the number of simples, N for the number of indecomposables,
a for the total AR-arrow count (irreducible multiplicities included),
and ell for the number of AR arrows whose target is indecomposable
projective, again with multiplicities. All statements here use the
algebraically closed/split setting; the unweighted formulas must not
be transferred to arbitrary nonsplit fields.

* BHK Lemma 1.9 gives chi=2N-a-n. This is an identity, not an upper-bound
  theorem. There are N-n meshes.
* BHK Proposition 2.4 gives chi<=N-ell<=N. Equality chi=N is equivalent
  to semisimplicity. This is a sharp bound with an equality characterization
  when N is the parameter, but tells little about an extremum in a fixed
  nonsemisimple derived class.
* The same proof gives
  chi=N-ell-sum_X(alpha(X)-1), with X nonprojective indecomposable and
  alpha(X) the number of indecomposable middle summands in its almost
  split sequence, counted with multiplicity. Thus equality in N-ell
  means every such middle term is indecomposable. This is an immediate
  equality criterion from the formula, not a new classification.
* BHK Remark 1.11 explicitly gives unbounded chi at fixed n=2:
  for even omega>0, loops b_1,b_2 at two vertices and one connecting
  arrow a, with relations b_1 a=a b_2, b_1^omega=0, b_2^2=0,
  give a connected representation-finite algebra with chi=omega.
  Its stated counts are N=(omega+1)(omega+4)/2 and
  a=omega(omega+4)+2, which indeed give chi=omega.
  For every fixed n>=2, products with k^(n-2) give unbounded magnitude.
  These algebras are not asserted to lie in one derived class.
* Fixed basic-algebra dimension d DOES bound magnitude, very coarsely:
  Bongartz's theorem `bounds` bounds the number u(d) of indecomposables
  by 9 d^6 2^(2d+7)+C d for d>=4 and a universal constant C.
  Combining chi<=N<=u(d) is a formal consequence; it is not a sharp
  magnitude bound or a proposed extremal characterization.
* In a Dynkin derived class, N<=|Phi_+| gives an upper bound and
  integer-valued magnitude therefore attains a maximum on the nonempty
  set of representation-finite representatives. The stronger h-1 bound
  for D/E remains the question from the previous dossier.
* No bound or maximum-existence theorem for every fixed derived class
  was established in this cycle. Fixed rank alone cannot supply one.

The user's manuscript proves/states the lower bound chi>=n and the
special-biserial equality characterization; its primitive-deletion and
graded-interval arguments do not supply the proposed maximum or a
global-dimension-minimum characterization.

## A genuine large-value characterization already available

For connected nonsemisimple representation-finite self-injective A,
BHK Theorem 5.8 gives

    chi(mod A)/n = 2(h_T-1)/|T_0| - 1,

where T is the stable AR tree class. The complete Dynkin table gives

| T | chi/n |
| --- | --- |
| A_m | 1 |
| D_m | 3-6/m |
| E6 | 8/3 |
| E7 | 27/7 |
| E8 | 25/4 |

Consequently chi<=25n/4, with equality exactly for stable tree type E8.
This universal normalized bound is sharp: Asashiba's classification
includes standard representation-finite self-injective algebras of type
(E8,s,1), s>=1. It is not claimed that equality is attainable at every
prescribed rank n. The formula depends on stable AR type, not on global
dimension: every algebra under discussion has infinite global dimension.

This gives precisely one model for the owner's intended question:
what structural feature is selected by a LARGE normalized magnitude?
Within a single self-injective derived class the value is constant,
so this example also shows why "fix a class" and "fix a normalization"
lead to different meaningful extremal problems.

## Primary sources, exact locators, and stopping point

* Børve-Horiatakis-Kalck, *Magnitude of module categories*,
  [arXiv:2607.07555v1](https://arxiv.org/html/2607.07555v1):
  Lemma 1.9, Remark 1.11, Proposition 2.4, Corollary 3.6,
  Theorem 4.3, Remark 4.5 and Theorem 5.8.
  Local `references/items/arxiv/2607.07555v1/source/magnitude.tex`,
  respectively 381-386, 469-477, 650-676, 805-810,
  952-970, 995-1001, 1120-1143.
* Rickard, *Morita theory for derived categories*, J. London Math.
  Soc. (2) 39 (1989), 436-456, Proposition 9.2, p.454.
  Local extraction `references/derived/text/rickard-morita-derived-centres.txt`,
  lines 30-31; visually checked original PDF page 19.
* Happel, *On the derived category of a finite-dimensional algebra*,
  Comment. Math. Helv. 62 (1987), 339-389, Lemma 1.4, p.344.
  Local `references/derived/text/happel-derived-category-fda-full.txt`,
  lines 273-285.
* Fosse, *Quipu quivers and Nakayama algebras with almost separate relations*,
  [arXiv:2305.06642v1](https://arxiv.org/html/2305.06642v1),
  theorem `thm:AnToQuipu`, local
  `references/items/arxiv/2305.06642v1/source/Derived_equivalent_Nakayama_algebras.tex`,
  444-450; notation 77, 146-151, 179.
  This source was fetched for the concrete distinction of minima.
* Bongartz, *On representation-finite algebras and beyond*,
  [arXiv:1301.4088v2](https://arxiv.org/abs/1301.4088v2),
  theorem `bounds`, local source 1240-1246; algebraically closed/basic
  conventions 89-90. This is the original author's account of the bound.
* Asashiba, *The Derived Equivalence Classification of Representation-Finite
  Selfinjective Algebras*, J. Algebra 214 (1999), 182-221,
  type classification (4), p.189. Local
  `references/derived/text/asashiba-derived-classification-rfs-front.txt`,
  1072-1120; visually checked PDF page 8.
* User's frozen `paper/magnitude-conjecture/main.tex`, unchanged blob
  `a4c2b5b788a0f607285e6d14edbd2e4830c7021a`.

All new counterexamples here are symbolic; no QPA run, new numerical
certificate or wide scan was used. Existing GF(5) results are not used
to establish these characteristic-independent assertions.
No push, publication, model change, schedule, external correspondence
or unrelated program change occurred. Operational blockers: none.

Return to the owner now. The strong generalization is false; the weak
statement with d_rf remains unresolved here. A sensible next discussion
would choose between the connected finite-global-dimension existence
question and a structural extremal question with a specified normalization.
Do not automatically initiate either campaign.
