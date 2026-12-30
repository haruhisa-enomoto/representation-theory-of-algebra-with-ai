# Equidistribution from two Serre subcategories and first extensions

Date: 2026-12-16T11:17:38+09:00
Agent: Codex /root, hidden-20261216
Status: proved/agent. No independent audit or owner check.

## 1. The question in an abelian category

The [costable proof](2026-12-16-105839-a-categorical-proof-by-passing-to-the-costable-category.md) uses two operations on an extriangulated
category. On the abelian side they are **a Serre quotient and a Serre
subcategory**, in that order. This leads to a version of equidistribution
with neither extriangles nor a quiver among the hypotheses.

Let A be the category of finite modules over an Artin algebra. Equivalences
of such categories are harmless. Write V for its simple labels and S_x
for the simple with label x. Suppose we have an exact equivalence

    ν : U → W

between two Serre subcategories of A. Suppose for all F in U and
all x in V we have

    Ext¹_A(F,S_x) = 0    ⇔    Ext¹_A(S_x,νF) = 0.                   (1)

This is the only matching condition. Use the following three sets of
labels, taking supports without multiplicity:

    Y(F) = top F,     M(F) = {x : Ext¹_A(F,S_x) ≠ 0},
    X(F) = socle νF.

Call a subset T of V left closed if for every F in U

    M(F) ⊆ T     ⇒     Y(F) ⊆ T.                                    (2)

For right closure use X(F) in place of Y(F). These implications
define closure systems. Call the smallest set closed both ways
containing T its hull.

**Theorem.** There is a canonical bijection between the two families
preserving hull and the multiset of endomorphism division rings of the
simples in the subset. It comes with a matching of the omitted labels.
It commutes with equivalences of the data, fixes sets closed both ways
and reverses under duality. It admits the following description.

* Restrict to a hull B by taking the Serre quotient of A by the
  simples outside B. Left and right extension from the quotient
  identify the new pair of Serre subcategories (§§3–4).
* In this quotient remove a compulsory boundary. In the notation
  before restriction the smaller problem has ambient category W
  and equivalence

      ν : U ∩ W → ν(U ∩ W)                 inside W.                 (3)

  If W = A there is only the full choice in this hull.

These operations give a common parametrization. After the first step
the successive ambient categories can all be taken to be **wide
subcategories of U**. Here wide means full, abelian with the inherited
exactness, and extension closed. Section 6 gives the weights and the
precise extra choices for this formulation.

## 2. Why these three supports

In the setting of the [finite extriangulated theorem](2026-12-16-105839-a-categorical-proof-by-passing-to-the-costable-category.md), take

    A = mod C,       U = Def C,       W = {G ∈ A : G(I) = 0},
    ν = D Δ_C,

where Δ_C is [Lin's duality](https://arxiv.org/abs/2007.15806v1)
(source, lines 591–632)
and D is Artin duality. The two Serre subcategories consist of functors
vanishing on the projectives and injectives respectively. This is a
version of the two defect subcategories familiar from
[Enomoto's classification of exact structures](https://arxiv.org/abs/1705.02163v4)
(source, lines 628–645 and 803–823).
Here the middle calculation survives when the maps in an extriangle
need only be weak kernels and weak cokernels.

In fact there are natural isomorphisms, for every F in U and G in A,

    D Ext¹_A(F,G)  ≅  Ext¹_A(G,νF).                                  (4)

To see this, take a presenting extriangle a → m → y for F. The left
side is the dual of the middle homology of

    G(y) → G(m) → G(a),

by the projective presentation and the weak kernel property at m.
The same computation using the covariant defect and the weak cokernel
property gives Ext¹ in mod Cᵒᵖ from Δ_C F to DG. Apply D to extensions
to get the right side. The construction is natural by lifting maps of
defects to maps of extriangles. This argument does not require the
extension bifunctor of C to be linear over the specified base.

The minimal presentation of F has target summands labelled by Y(F)
and source summands labelled by M(F). The dual statement for νF
gives X(F). For a deflation m → y, its presenting map need not be
minimal. Its minimal first term of relations is still a summand of m.
Any summand lost from y splits off using m. Conversely every minimal
presentation of a defect comes from a deflation by the projective
test in [the defect calculation, §2](2026-12-16-110522-the-new-meshes-are-radical-layers-of-induced-defects.md#2-a-wide-subcategory-of-defects).
This proves that (2) is exactly deflation closure. The argument with
the other defect proves the inflation statement.

Thus the two middle supports in (1) agree for a homological reason.
On simple defects (4) is the symmetry of the two sides of an AR
mesh. For nonsimple defects it supplies the same symmetry through
restriction.

## 3. How restriction works

Use Q and S for left and right closure. Let B be closed both ways
and D₀ = V ∖ B. Write

    r : A → A_B,       L ⊣ r ⊣ R

for the Serre quotient by the simples in D₀ and its two fully faithful
adjoints. Concretely, write A as the functor category on its projectives,
restrict to the projectives labelled by B, and use induction and
coinduction. This is the ordinary idempotent recollement, see
[Ogawa](https://arxiv.org/abs/1703.06224v1)
(source, lines 397–470).
The quotient is again an Artin module category. Its simples have labels
B with the same division rings.

For F in A we have

    F ∈ im L   ⇔   Hom_A(F,S_x) = Ext¹_A(F,S_x) = 0    for x in D₀,
    F ∈ im R   ⇔   Hom_A(S_x,F) = Ext¹_A(S_x,F) = 0    for x in D₀. (5)

Indeed the first condition on the right of the first line means
that a projective cover uses only labels in B. The second requires
the same of the projective cover of its kernel. Such presentations
are exactly the ones obtained by applying L to a projective
presentation downstairs. The dual argument uses injectives.

Put

    E(B) = {F in U : M(F) ⊆ B}.

Then

    E(B) = U ∩ im L,              ν E(B) = W ∩ im R.                 (6)

These equalities use respectively (2) and its right counterpart,
together with (1).

**The key exactness argument.** The subcategories

    U_B = {H in A_B : LH in U},    W_B = {H in A_B : RH in W}

are Serre, and L and R are exact on them. Here is a proof which
also explains the need for both directions of closure.

The first is closed under extensions and quotients by right exactness
of L and the Serre property of U. Given a short exact sequence

    0 → H′ → H → H″ → 0

with H in U_B, put F = LH, F″ = LH″ and F′ = ker(F → F″) in A.
All three belong to U. The last two terms of

    0 → νF′ → νF → νF″ → 0

belong to im R by (6). Hence so does νF′, by (5) and the long exact
sequence. Thus F′ belongs to im L by (6), so F′ ≅ LrF′ ≅ LH′.
Under this identification the inclusion is the map induced by H′ → H
by adjunction. This proves both claims. Dualize for W_B and R.

Consequently E(B) is wide in U, and

    ν_B = r ν L : U_B → W_B                                         (7)

is an exact equivalence, with inverse r ν⁻¹ R. In particular the
restriction of ν to E(B) transports induction to coinduction.

## 4. The extension condition descends

For b in B one has, writing s_b = r S_b,

    Ext¹_{A_B}(H,s_b) ≅ Ext¹_A(LH,S_b),
    Ext¹_{A_B}(s_b,H) ≅ Ext¹_A(S_b,RH).                              (8)

More generally the simple in the middle of the comparison can be
replaced by any G downstairs and its intermediate extension JG
upstairs, the image of LG → RG inducing the identity on restriction.
Indeed JG has no subobject or quotient killed by r, by adjunction.
For the first line take a presentation 0 → K → P → H → 0 with P
projective. The kernel of LK → LP is killed by r, so maps from LK
to JG factor uniquely through its image in LP. Compute Ext¹ against
JG by this image and the projective LP. Adjunction gives exactly
Ext¹ downstairs. Dualize for the other line. Also Js_b = S_b, by
simplicity on restriction and the absence of killed subobjects and
quotients.

Equations (1), (6) and (8) give (1) downstairs with ν_B. In the
presence of (4) they give the whole natural isomorphism (4) downstairs
by using JG in both comparisons. The Hom counterparts follow by
adjunction. Thus the sets Y,M,X for H in U_B are exactly those of
LH in U, read inside B. Every F with M(F) ⊆ B occurs this way by (6).
This proves that both closures inside B are the original closures on
subsets of B. When A = mod C, (6) is precisely the wide embedding
of [the induced defects](2026-12-16-110522-the-new-meshes-are-radical-layers-of-induced-defects.md) and (7) is the equivalence for B.

## 5. The boundary and the induction

Write P and I for the labels of simples outside U and outside W,
respectively. For each label write P_x for the projective cover of S_x
in A, and use [T] for maps factoring through sums of P_t with t in T.
Then

    y ∈ Q(T)   ⇔   Hom(P_p,P_y) = [T](P_p,P_y)  for all p in P,
    x ∈ S(T)   ⇔   Hom(P_x,P_i) = [T](P_x,P_i)  for all i in I.     (9)

For the first line, a relation (2) forces the indicated factorizations,
by applying Hom(P_p,−) to a minimal presentation of F. The labels
satisfying the factorization test already form a closed set by
substitution. Conversely, if the test holds at y outside T, take

    F = P_y / (sum of images of P_t → P_y for t in T).

This nonzero object has top S_y. It is in U by the test, and M(F)
is contained in T by its presentation. Hence (2) forces y. For the
second line use the dual proof with W, ν⁻¹ and injectives, then the
Nakayama equivalence between projectives and injectives, preserving
their labels. This proves (9).

The subgroup `[T](P_p,P_i)` is unchanged by either closure for p in P
and i in I. Thus a left closed T has full hull iff it contains I,
and a right closed T has full hull iff it contains P. Indeed for a
full hull (9) forces the inclusion. Conversely S(I) and Q(P) are
the full set. If I is empty, so is P by the equivalence, and both
families contain just V.

Assume now that I is nonempty. For left closed sets containing I,
delete I. The resulting left problem is exactly the one on W with
source U ∩ W in (3). Indeed the category of projectives of W is the
ideal quotient of the projectives of A by those labelled I. This
follows by presenting W as modules over the algebra modulo the
idempotent ideal on I. Test (9) in this quotient, where the surviving
testing labels are P ∖ I. Dually the right problem after deleting P
is on U with target U ∩ W. Transport by ν from U to W. This gives
precisely the right problem for (3). Its condition (1) holds since
W is Serre and both arguments now lie in W.

First restricting to the hull, then using this reduction, proves the
theorem by induction on the number of simples. On the right undo
the transport on labels by ν⁻¹. Omitted labels outside the hull
match identically. Inside the hull use the smaller matching followed
by this same ν⁻¹, where ν is taken after restriction. Division rings
are preserved at each step, so cancellation gives the refinement
on the retained labels too. The construction is equivariant and
reversed by duality since L,R exchange roles and the two smaller
problems are identified by inverse equivalences. The full set maps
to itself inductively, giving the fixed-hull assertion.

For A = mod C this is the categorical recursion. The map of simples
of ν is the AR translation. On passing to W the projective category
is C/[I], the new source consists of functors vanishing on the old
projectives as well, and the target omits the translates of the
nonprojective injectives, just as in §4 of the costable proof.
More intrinsically the new equivalence on this source is the old
one restricted. A defect F vanishing on I represents precisely an
extriangle retained by the relative structure. Both its defects
vanish on I, so passing to the quotient leaves both unchanged by
their presentations. This also holds on morphisms of defects.

## 6. A formula over wide subcategories

There is redundancy in summing separately over all hulls. Write E for
any of the wide subcategories E(B) of (6). Its simple objects form a
finite family by the equivalence with U_B. Put

    C(E) = union of Y(F), M(F), X(F) for the simples F of E,
    r(E) = number of simple isoclasses in E.

The same union over all objects of E gives C(E), by the long exact
Hom sequences and exactness of ν. Every simple F of E has singleton
Y(F) and X(F), by (6)–(8) and the fact that U_B, W_B are Serre.
Distinct simples of E have distinct Y's, and distinct X's. These
simples are pairwise Hom-orthogonal bricks.

The hulls giving E are precisely

    B = C(E) ∪ J,       J ⊆ V ∖ C(E),       E(C(E) ∪ J) = E.         (10)

Here E(T) always denotes the test M(F) ⊆ T in U, whether or not T
is closed. Necessity follows from closure. Conversely the stated
equality forces (2) in both directions. In particular C(E) itself
is the least such hull, and the allowable J form a simplicial complex
K(E), possibly just the empty face. Equivalently a wide subcategory
with finitely many simples occurs exactly if E(C(E)) = E, using
the union definition also before knowing the singleton property.
Intersections of hulls give intersections of the corresponding wide
subcategories directly from the M test.

**The remaining problem depends only on E.** Identify the new ambient
W_B of (3) after restriction with E via the equivalence F ↦ rνF.
In E its source and target are the Serre subcategories generated
respectively by the simples F with

    X(F) in Y(E),                 Y(F) in X(E),                     (11)

where Y(E), X(E) denote the unions of the singleton labels. Indeed
the simple labels of U_B are Y(E), those of W_B are X(E). The new
equivalence on the source in (11) is

    F ↦ LrνF,                                                       (12)

since ν_B = rνL. This too is independent up to natural isomorphism
of the choice of B in (10). Restrict LrνF to the least hull C(E).
There one gets just the restriction of νF by composition of
restrictions. The restriction functor on E to this least hull is
fully faithful by (6), which proves the assertion. This proves in
particular that the successive problems form a descending chain
of wide subcategories in U. The successive E's need not be Serre
in the original U.

Let Z_A(q) denote either enumerator with the original data, and Z_E(q)
the one with ambient category E and data (11)–(12). We obtain

    Z_A(q) = Σ_E q^(|C(E)|−r(E)) (Σ_{J in K(E)} q^|J|) Z_E(q).        (13)

If the two subcategories in (11) exhaust E, put Z_E = q^r(E) directly.
This convention accounts also for the terminal hull |B| = r(E).
Otherwise the ambient number of simples drops strictly, since equality
would force B = V and both boundaries empty. For a fixed B, the
number added at the current step is |B|−r(E), exactly the number
of boundary labels on each side. This proves (13) and describes
the common parameters more precisely as successive wide subcategories
and faces J. For extriangulated input the labels in J are exactly
those objects of B appearing in no AR extriangle of B, in any of the
three positions. Within B they may be removed independently.

## 7. Some small distinctions

**The weaker hypothesis really is weaker.** Let A consist of
representations of the path 1 → 2 → 3 over a field with no relations.
Take U and W generated by S₁ and S₃ respectively and match the two
simples. Both categories are semisimple and (1) holds because each
middle support is {2}. Here (4) fails. For G the interval on 1 → 2,
Ext¹(S₁,G) vanishes since the arrow of G is onto, whereas
Ext¹(G,S₃) is nonzero by the projective presentation of G.
Thus the theorem includes data which cannot arise this way from
extriangles. In general any two semisimple Serre subcategories matched
by an equivalence satisfying the simple incidence test give examples,
irrespective of the relations of the algebra.

**The extra faces cannot in general be suppressed.** In the ordinary
module category of 1 → 2 → 3 write [i,j] for an interval. The two
singletons {[1,3]} and {[2,2]} illustrate the face phenomenon
after the following change of structure. Keep only the nonsplit AR
relation

    [2,3] → [1,3] ⊕ [2,2] → [1,2].

One can do this directly in (1), using just the Serre subcategory
generated by the simple defect at [1,2] and its image under ν.
That simple has no self-extension, since the displayed AR middle
does not contain [1,2]. Thus E = 0 allows each singleton and excludes
their union. In particular K(E) need not be a simplex.

**Boundary maps alone may miss a hull.** On the same path take
instead the two simple defects at [2,2] and [1,1], with AR sequences

    [3,3] → [2,3] → [2,2],          [2,2] → [1,2] → [1,1].

They generate a semisimple Serre subcategory for the same reason.
These data also come from the relative exact structure requiring
surjectivity on Hom from [1,2], by the AR criterion of the costable
proof. Now { [1,3] } and { [1,3], [2,2] } are different hulls by (2).
Yet they give the same `[T](P_p,P_i)` in (9) for every pair of boundary
labels. Indeed all maps from the projective boundary to [2,2] factor
through [2,3], and all maps from [2,2] to the injective boundary
factor through [1,2]. Their composite [2,3] → [2,2] → [1,2] also
factors through [1,3] by the first displayed mesh. This is exactly the
mesh suppressed by the change of exact structure. Thus the invariant
used in §5 detects the full hull but need not separate smaller ones.

For these illustrations the six intervals are obtained by simultaneous
choice of bases for the image of the first arrow and the kernel of the
second inside the middle space, then lifting and extending bases.
The three sequences above follow by inclusion and projection, with
opposite signs on the two paths in the first mesh. To check right
almost splitness directly, a map [i,j] → [k,l] is nonzero up to
scalar precisely when k ≤ i ≤ l ≤ j. The nonisomorphisms to each
target factor through the listed summands, which are irredundant.
Thus these are AR sequences by minimality.

## Canonical implications

The [categorical recursion](2026-12-16-105839-a-categorical-proof-by-passing-to-the-costable-category.md) is a special case of equidistribution
for (1). Formula (13) places its successive choices in a single
abelian category and separates the part detected by induced defects
from the remaining choices of objects. The duality (4) gives a
homological interpretation of the local reflection rule.
