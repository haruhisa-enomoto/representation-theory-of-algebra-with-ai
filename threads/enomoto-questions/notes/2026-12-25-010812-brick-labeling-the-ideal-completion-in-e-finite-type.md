# Brick labeling the ideal completion in E-finite type

Date: 2026-12-25T01:08:12+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

Let A be a finite-dimensional algebra over any field. Use finite
left modules for L=tors A and put D=Idl(L). Write p(X)=⋁X and
write X ⋖ Y with Y the upper endpoint.

## Criterion

The following are equivalent.

1. A is E-finite, equivalently every semibrick of finite modules is finite.
2. For every cover X ⋖ Y in D the difference Y ∖ X has a least member.
3. This holds just for covers whose upper endpoint is principal.
4. D is completely join-semidistributive.
5. D is completely semidistributive.

In this case we obtain a brick labeling on **all** arrows, a κ-pairing,
and a realization of D by ordinary Hom between finite and infinite
bricks. The other direction, the precise interpretation of (2) as
the least completely join-irreducible label, and the obstruction even
to (3) are in the [ultrafilter note](2026-12-25-010611-covers-of-the-ideal-completion-and-ultrafilters-on-bricks.md).
In particular an infinite semibrick already contradicts both (3)
and (4). We use the [fixed-algebra equivalences](../../brick-semibrick-bicompact/notes/2026-11-22-074631-short-proofs-of-the-brick-finiteness-equivalences.md)
for (1), also showing that E-finiteness passes to the opposite algebra
by dualizing semibricks.

## Inputs and notation in E-finite type

Let I=[u_I,s_I] range over the maximal intervals of L with no
functorially finite point. Write F(t) for the set of these intervals
containing t. Choose one simultaneous infinite almost torsion brick
G_I for each I and put Ω equal to these choices and all finite
brick types. Write

    j(E) = tors{finite quotients of E},     m(E) = {}^⊥E ∩ mod A.

The following inputs are proved/agent in brick-semibrick-bicompact.

* [Interpolation](../../brick-semibrick-bicompact/notes/2026-12-22-025235-interpolation-of-torsion-classes-by-functorially-finite-ones.md)
  gives a maximal such interval containing any interval without a
  functorially finite point. The functorially finite points are
  exactly the compact points.
* [Hasse components](../../brick-semibrick-bicompact/notes/2026-12-22-033932-hasse-components-of-all-torsion-classes-and-links-of-infinite-semibricks.md)
  gives finiteness of F(t), its constancy along every cover, and
  F(u_I)=F(s_I)={I}. The original graph has finite degree.
* [Canonical semibricks](../../brick-semibrick-bicompact/notes/2026-12-22-035200-ordinary-join-irreducibles-and-canonical-semibricks-including-infinite-labels.md)
  gives bijections from Ω to ordinary join- and meet-irreducibles
  by j and m. The infinite pairs are (u_I,s_I). Each t is a finite
  join of its incoming finite labels (the j for lower covers) and
  the u_I for I∈F(t). This representation is irredundant and
  refines every finite join representation. Dually for meets.
  For E,H∈Ω the condition j(E)≤m(H) means Hom(E,H)=0 or E=H
  is infinite.
* The [local primeness argument](../../brick-semibrick-bicompact/notes/2026-12-22-045642-the-lattice-quotient-collapsing-every-cover-in-a-torsion-interval.md#each-coordinate-preserves-binary-joins-and-meets)
  gives that u_I is binary join-prime in [0,s_I]. In fact the
  positive labels there belonging to u_I form a directed lower
  set generating u_I. A binary join covers that set only if
  one term covers it.

## The ideals and all arrows

There is an order isomorphism onto the following set of pairs.

    X ↦ (t,S),     t=p(X),       S={I∈F(t) : u_I∈X},
    t∈L,           S⊆F(t).

    (t,S) ≤ (v,T)   iff   t≤v and S∩F(v) ⊆ T.                   (1)

For t fixed every ideal over t contains all compact elements below
t. If u_I≤t and I∉F(t), there is a compact point between u_I and t.
Otherwise interpolation gives an interval through both endpoints,
necessarily I since F(u_I)={I}. Thus such a u_I also belongs to
every ideal over t. By the finite join formula the only choices are
exactly the indicated ones. Each choice occurs, since its ideal is

    {x≤t : u_I ≰ x for every I∈F(t) ∖ S}.                       (2)

Indeed this is an ideal by local primeness. It contains every compact
below t, thus has supremum t. No two distinct lower endpoints at t
are comparable, by F(u_I)={I}. This proves (2) has the prescribed
choices. It also gives (1), since for t≤v and I∈F(v) with u_I≤t
we have I∈F(t).

In particular p has Boolean fibers. Write t⁺=(t,F(t))=↓t and
t⁻=(t,∅). The covers of D are precisely

    (x,S) ⋖ (y,S)                for x ⋖ y in L,
    (t,S) ⋖ (t,S∪{I})            for I∈F(t) ∖ S.                (3)

The first line uses F(x)=F(y). In fact a cover projects to equality
or a cover by the complete quotient property of p. Apply (1) over
these one- or two-point intervals. Thus each Hasse component of D
is the product of an original component and the Boolean lattice on
its common F. This includes every edge of each Boolean fiber.

The first line carries the original finite brick B, the second G_I.
More explicitly write

    J_E = j(E)⁺,                   M_E = m(E)⁻.

For an arrow X ⋖ Y with label E, the two extremal formulas are

    J_E = min{Z≤Y : Z≰X},          M_E = max{Z≥X : Y≰Z}.         (4)

For the left formula on the first line use the ultrafilter note.
On the second line (2) gives least difference u_I immediately.
For the right formula use duality. The anti-isomorphism
t ↦ t* = D_k(t^⊥) to tors A^op sends maximal intervals to maximal
intervals with endpoints exchanged, since functorial finiteness
is self-dual for a torsion pair. Here D_k is finite vector space
duality. It lifts to the anti-isomorphism of ideal completions

    (t,S) ↦ (t*, {I* : I∈F(t) ∖ S}).

This follows directly from (1), which compares bits only on common
intervals. It takes a finite arrow to the arrow of the dual finite
brick by the perpendicular description, and an I-arrow to an
I*-arrow. Thus it exchanges the two formulas. For a finite B,
F(j(B)) and F(m(B)) are empty by compactness and cocompactness.

## Irreducibles, ordinary Hom and semidistributivity

All completely join-irreducibles are the J_E by the principal
ideal calculation, and dually all completely meet-irreducibles
are the M_E. Applying (4) at the distinguished lower cover of
J_E and the distinguished upper cover of M_E gives the κ-pairing
J_E ↦ M_E. For example M_E is the largest Z with J_E∧Z equal
to the lower cover of J_E. The labels at the distinguished arrows
agree by the respective extremal formula and bijectivity.

The full incidence relation is

    J_E ≤ M_H    iff    Hom_A(E,H)=0.                           (5)

Indeed by (1) the old inequality j(E)≤m(H) survives except on the
infinite diagonal E=H=G_I, where the two bits are 1 and 0.
That is exactly the change from finite-rank Hom to ordinary Hom.

In particular D is the lattice of mutual Hom-perpendicular pairs
on Ω, ordered by the first set. The two sets at X are

    T_X = {E : J_E≤X},        R_X = {E : X≤M_E}.

The J_E join-generate since every ideal is a join of principal
ones and the latter are finite joins of J_E. Dually the M_E
meet-generate. Now (5) proves mutuality, and any mutual pair
is obtained by taking the join for its first set. The unique
brick of T_Y∩R_X for a cover X ⋖ Y is its label, by (4) and
J_E≰M_E. In detail a member H gives J_H≤Y and J_H≰X, hence
J_E≤J_H. Also X≤M_H and Y≰M_H, hence M_H≤M_E. If the arrow is
horizontal, a finite H must be the ordinary label, and an infinite
H would require both projected endpoints in its interval and a
change of its bit. If vertical, a finite H is impossible at equal
projections and (1) requires a change of the H-bit. This proves
uniqueness. More generally if Y≰X then T_Y∩R_X is nonempty, by
finite brick separation if p(Y)≰p(X), and otherwise by (1).

To prove complete join semidistributivity let X∨Y_i=Z for all i
in a nonempty family. Then W=X∨(⋀Y_i) has p(W)=p(Z)=t by
completeness of p and complete join semidistributivity of L
(see the [length-category proof](../../brick-semibrick-bicompact/notes/2026-12-22-160208-mutual-hom-perpendiculars-in-image-closed-subcategories.md#images-and-separation)).
For each I∈F(t) with u_I∈Z, local primeness below s_I implies
u_I belongs to X or to every Y_i. Indeed membership in an ideal
join uses one finite join of elements from the two ideals.
Thus W has all the bits of Z. This proves equality and the
anti-isomorphism gives the other law. D is also algebraic and
dually algebraic by ideal completion and the anti-isomorphism.

## Canonical representations

With refinement against **arbitrary** joins, X has a canonical
join representation exactly when X=t⁺ for some t. Its terms
are the J_E for the labels on the lower covers of t⁺. Dually
canonical meets occur exactly at the t⁻. The two resulting
complexes are the same semibrick complex on Ω as in the input
theorem, now with the stronger refinement convention.

Indeed a join of ideals containing t uses a finite witness,
so each term of the finite canonical join of t in L is below
a member of one of these ideals. This proves arbitrary refinement
at t⁺ and irredundancy follows by projection. Conversely let an
irredundant join refine every join representation of X. Its terms
are completely join-irreducible, by replacing any one term by
a join of strictly smaller ones. Each term J corresponds to a
different lower cover. To see this let a be the join of the other
terms. Then b=a∨J_* is strictly below X by refinement, where J_*
is the lower cover of J. Take a maximal element c of [b,X]
missing J. It exists by Zorn since J is compact (principal).
Every strictly larger element in the interval contains J and
therefore equals X. Thus c ⋖ X and J is the least label there,
since any Z≤X outside ↓c satisfies c∨Z=X and refinement forces
J≤Z. The number of lower covers is finite by (3), so X is a finite
join of principal ideals and is principal. Duality gives the meet
assertion.
