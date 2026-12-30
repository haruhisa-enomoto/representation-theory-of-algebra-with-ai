# A local second-translation test for the whole graded theory

Date: 2026-12-16T11:30:47+09:00
Agent: Codex /root, hidden-20261216
Status: proved/agent. No independent audit or owner check.

## 1. The input

Use the notation of [the lifting theorem](2026-12-16-112616-when-higher-ar-translation-sends-selected-simples-to-simples.md) with n = 2.
Thus A is the category of finite right modules over an Artin algebra
Λ. On some simple labels y choose distinct partners a = τy, with

    Ext¹(S_y,Λ) = 0,     τ₂ S_y ≅ S_a,

or with S_y projective and S_a injective. No compatibility of the
division rings across the latter pairs is needed for counting.
Let U,W be the Serre subcategories on the chosen labels and their
partners. Let T be the correspondence on objects from that theorem.
Use C = proj Λ so A = mod C by Yoneda and a projective presentation.
The indecomposable labelled x in C is the projective cover of S_x.

Use the two closures of [the abelian proof](2026-12-16-111738-equidistribution-from-two-serre-subcategories-and-first-extensions.md). More explicitly
for F in U use the implications from the support of Ext¹(F,S_x)
as x varies to the top of F on the left and the socle of T(F) on
the right. Equivalently use the two factorization tests (9) there
in C with boundaries P,I the complements of the two selected sets.

**Theorem.** The abelian recursion and the graded mesh recursion work
under this local hypothesis alone and give the same bijection, hence
also periodic sorting. For every B closed both ways the new pairs
are precisely the second-translation pairs in the corner with the
induced choices in §2. The induced simples are bricks whose radical
and socle filtrations coincide in reverse. For a pair a → y in B
the new degree is one more than the Loewy length of the induced
simple at y, and the eliminating vectors record the radical layers
as in [the defect calculation](2026-12-16-110522-the-new-meshes-are-radical-layers-of-induced-defects.md). The middle multiplicities are
those of the minimal projective presentation in the corner. If the
original projective-simple to injective-simple pairs match isomorphic
division rings, then all omitted matches preserve division rings.

This includes the case where the natural duality (4) of the abelian
proof holds, by §6 of the lifting theorem. The weak vanishing hypothesis
(1) of the abelian proof alone does not imply the local test here, as
its three-vertex example illustrates.

## 2. Restriction and deletion on objects

For clarity we justify every use of the abelian proof in the absence
of a chosen functor T. First,

    D Ext¹_A(F,G) ≅ Ext¹_A(G,T(F))                                    (1)

naturally in G for each F in U, by higher duality. The possible added
injectives do not affect the right side. Also T preserves sums, radical
and socle filtrations, and short exact triples in both directions.
It therefore preserves vanishing of first extensions between objects
of U as in §4 of the lifting theorem.

Use r,L,R for the quotient and adjoints at B as in §3 of the abelian
proof. The same equations (5)–(6) there hold on objects. In particular
T carries U ∩ im L bijectively to W ∩ im R. The exactness argument
there applies verbatim to L and R. Indeed it uses only the existence
of a short exact sequence on the three images under T. There is no
prescribed map needed between those images. Thus

    U_B = {H : LH in U},    W_B = {H : RH in W},    T_B(H) = r T(LH)

give Serre subcategories of A_B and a bijection on their isoclasses
preserving short exact triples both ways. In particular simple objects
and composition factors correspond, since simplicity is detected
by subobjects. The intermediate-extension calculation (8) of the
abelian proof gives (1) in the corner, naturally in G for each H.
Taking G projective and then applying the Hilton–Rees argument from
§6 of the lifting theorem to the simples gives the required local
test downstairs. The closures restrict by (8) and adjunction.

The boundary proof (9) uses only projective presentations and the
correspondence of middle supports in (1). After deletion the data are

    ambient W,      source U ∩ W,      target T(U ∩ W).

The last category is Serre inside W by the triple property and its
inverse. Equation (1) holds with G in W since W is Serre. To identify
the right problem on U with the right problem on W use T. This only
requires vanishing of first extensions *within* U to be transported
to W, and the correspondence of socles. Indeed in a module category
with a specified target Serre subcategory the right implications are
from the support of Ext¹(S_x,H) to the socle of H for H in that
subcategory. Thus the deletion in §5 of the abelian proof works, and
again (1) on the smaller category gives its local test. This proves
the recursion for all Artin input here.

## 3. The meshes in the projective category

Write x also for the projective cover of S_x. For each nonempty
pair, the first three projectives in the minimal resolution of S_y
are

    a → M → y.                                                       (2)

Here a is the projective cover of S_{τy}, by §4 of the lifting theorem.
In C the first map is a minimal source and the second a minimal sink.
Indeed one has a minimal resolution through these terms for S_y,
and after Nakayama the start of a minimal injective resolution for
S_{τy}. They say exactly that (2) has both weak exactness properties
at M and that the two ends present the two simples. More explicitly,
applying Hom_C(x,−) presents S_y, and applying Hom_C(−,x) presents
the covariant simple at a, since N identifies maps of projectives
with maps of injectives. The empty pairs have no incoming radical
maps at y or outgoing radical maps at a. These facts hold also
for each corner and after each deletion by §2.

Consequently the ordinary graded mesh matrix K of
[the restriction theorem, §7](2026-12-16-103753-restricting-meshes-and-removing-the-two-boundaries.md#7-input-from-a-finite-extriangulated-category)
applies to C, with c_x the length of End(S_x). The valuations rotate
because the middle in (2) is the same on the two sides. The lengths
at the two ends agree for a nonempty pair by Iyama's equivalence.
For the strict inequalities in that section only weak exactness
and factorization through the sink and source are used. For the
closure tests take the projective and injective boundary labels
in the sense of §1 above. The row proof there uses detection
by evaluating
maps from P in the quotient **by the tested set**. This detection
is exactly (9) of the abelian proof. The column proof uses the
representable of a missed label in that quotient. It vanishes on
P, so the successive presentation argument uses only (2) and
its weak kernel and source properties. Thus the two closure systems
are exactly the two mixed inverse tests. This also proves that the
unmatched labels after restriction are the complements of the
simples of U_B,W_B by the one-vertex deletion tests.

## 4. Comparison with elimination

We specify how to apply the defect calculation in this generality.
For a chosen simple s_y of U_B put F = Ls_y. The restriction of
F to B is simple there and F has top S_y by adjunction. Its presentation
has the same maps as that of s_y in the projective category on B.
Consequently the radical-layer calculation in
[§3 of the defect note](2026-12-16-110522-the-new-meshes-are-radical-layers-of-induced-defects.md#3-computing-the-entire-induced-simple)
applies. Its first step uses only the description of F as the
representable at y modulo maps factoring through B with radical last
map into y. The induction uses (2) in C. The column h_y of that proof
therefore records the layers of F, and dually the row k_a at
s_a = T_B s_y records those of D T(F). Indeed T(F) ≅ R s_a.

Here is a short way to read the partner from these facts. If b
starts the pair at y given by elimination, the row-column identity
in the endpoint lemma forces a factor at τ⁻¹ b in F. Its image in
T(F) contributes a factor at b. Since r T(F) = s_a, this forces
b = a. The same identity says that the layers of F and D T(F)
match through τ in reverse order. The two end terms have multiplicity
one. The first possible successor occurs at time two, giving Loewy
length equal to the new degree minus one, exactly as in
[§4 there](2026-12-16-110522-the-new-meshes-are-radical-layers-of-induced-defects.md#4-recovering-translation-and-loewy-length).
The identification of radical and socle filtrations follows because
T transports both, and D reverses them. Full faithfulness of L gives
the brick assertion.

The remaining middle calculation is now (5) of the lifting theorem
with n = 2. The left side for F is

    [top F] − β₁(F) + [soc T(F)] = e_y − β₁(F) + e_a.

The term β₁(F) is the middle multiplicity vector in B by the minimal
presentation from L. On the right one sums the ambient mesh columns
with multiplicities [F:S_z]. For an added empty pair use e_z + e_{τz}
as the column, as follows directly by additivity on that isolated
factor. In symmetric normalization this is K h_y at 1. An empty
pair with unequal residue lengths is itself unchanged, and cannot
contribute to any other induced simple. This proves the middle
assertion.

After boundary deletion, projectives between surviving labels
have the same irreducible spaces as before deletion, since factoring
through a deleted vertex contributes only to the radical squared.
The pairs are precisely the ones with both ends surviving by §2.
Thus resetting arrow and pair degrees is legitimate by
[the regrading argument](2026-12-16-110522-the-new-meshes-are-radical-layers-of-induced-defects.md#6-forgetting-the-grading-between-steps).
The recursions agree step by step. The [comparison theorem](2026-12-16-104941-what-the-reflections-remember-about-restriction.md)
now gives periodic sorting. Its proof of the division-ring assertion
applies with the stated hypothesis on empty pairs.

## Canonical implications

The graded comparison, the defect filtration result and the abelian
recursion meet under a condition on the first three projectives at
the selected simples of an Artin algebra. No exact realization and
no global translation functor are required for this theorem.
