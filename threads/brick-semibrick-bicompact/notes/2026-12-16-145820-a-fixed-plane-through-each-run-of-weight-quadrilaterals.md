# A fixed plane through each run of weight quadrilaterals

Date: 2026-12-16T14:58:20+09:00
Agent: OpenAI Codex
Status: proved/agent, pending owner check.

Use the rank-three E-finite setting of the
[two unit coefficients theorem](2026-12-16-144908-two-unit-coefficients-in-every-weight-quadrilateral.md)
over algebraically closed k. At a non-functorially finite cut remove
the labels one at a time in order of decreasing absolute weight p.
We always work past the finite initial exceptions. There are no
ties. A generator means a retained negative label with no proper
retained negative sublabel, or a retained positive label with no
proper retained positive label quotient. Call the generator list
a triangle or a quadrilateral according as it has three or four
members.

**Theorem.** There are infinitely many triangles. In fact throughout
each consecutive run of quadrilaterals there is one pair of
positions, a negative and a positive, spanning a fixed rational
plane. Replacements in this pair are ordinary nonsplit extensions
of the positive by the negative in the pair. Every replacement at
one of the remaining two positions adds a nonnegative integral
combination of the pair in the plane. This statement includes
arbitrarily many occurrences of a relation with all four
coefficients one within a run.

## Transition at a nonunit side

All references to replacements use the
[single removal rules](2026-12-16-143237-changing-the-cutoff-one-label-at-a-time.md).
Those rules apply in the present setting by the cutoff facts of
the two unit coefficients theorem. We use modules in vector
identities for their ordinary classes. Write the relation as

    U+P = cV+dQ,                c,d≥1,                              (1)

with U,V negative and P,Q positive. The two unit coefficients
theorem gives a label E of class U+P filtered by V,Q. Thus

    Ext¹(Q,V) ≠ 0.

Indeed in the absence of such extensions, adjacent factors V
then Q could always be put in the other order, giving both a
positive submodule and a negative quotient of E, which cannot
hold for a label. So the nonsplit extension R of Q by V is a
retained label.

Suppose (c,d)≠(1,1) and Q is removed. Then R is positive, since
p(Q)>p(V), and

    Hom(R,P)=0.

Otherwise R would have quotient P with kernel in f of p less
than p(P). In particular V+Q−P would be a nonnegative combination
of the four generators. Making its P coefficient nonnegative
by (1) requires c=d=1.

Thus R becomes a generator. Indeed it surjects onto a positive
generator after the step, which must be new, and any proper such
projection has kernel in f filtered by the old generators by its
p bound. Each new generator is an extension of Q by a nonzero
retained negative label. Subtracting Q would express V as a
sum of two nonzero combinations of old generators, contrary to
extremality and (1).

The quadrilateral persists and the new relation is

    U+P = (c−d)V+dR,          c>d.                                 (2)

Positivity follows from extremality of all four columns. For V
removed one instead gets d>c and replaces d by d−c. These are
the only changes at this side while its coefficients are not
both one.

## The step following a subtraction

Immediately after (2) the pair V,R has p-sum equal to p(Q),
the last removed weight. Both cross-pairs U,R and V,P have
nonzero Hom from negative to positive by the relation and
equal class. Thus their p-sums are at least p(Q), by the first
omitted weight bound of the [cutoff theorem](2026-12-16-095556-ordinary-filtrations-of-the-entire-tail-at-a-weight-cutoff.md#the-first-omitted-weight).
Distinctness yields

    p(U)>p(V),                   p(P)>p(R).

The next removal must take place on the U,P side. The same
conclusion holds after the dual subtraction. In particular it
holds when the two coefficients in (2) both become one.

## Tracking the plane

At a removal on the U,P side, suppose P is removed and four
members remain. For the replacement Y the single removal rules
give

    Y=P+iV+jQ,          U+Y=(c+i)V+(d+j)Q,          i+j≥1,

with i,j nonnegative integers. Indeed the negative kernel of
Y→P is filtered by the other old generators. A copy of U in
that expression would make Y nonextreme by (1). The dual rule
holds with U removed. This calculation applies also to an
all-one relation and needs no orthogonality assumption on the
removed member.

At the start of any run, choose the V,Q side as the side with
nonunit coefficient pair. If all coefficients are one, choose
as V,Q the side opposite the first removal. Let the two positions
V,Q keep their names under replacements. Changes at U,P which
continue the run always leave the coefficient pair on V,Q
different from (1,1). Changes at V,Q are therefore always
subtractions: the only other way to reach an all-one relation
is by a subtraction, and the next removal then belongs to U,P.
This proves the fixed plane assertion, also showing that the
step ending a finite run always removes one of U,P.

If a run were infinite, take a linear functional w annihilating
the initial V,Q, positive on P, thus negative on U. The signs
and zeros persist throughout by the rules. Each removed label
is itself a generator. Hence w is nonnegative on all but
finitely many positive labels, and nonpositive on all but
finitely many negative labels. For small ε>0 the weight θ+εw
is then strictly positive on t and strictly negative on f by
the label filtrations on the two sides. This contradicts
[uniqueness of the separator ray](2026-11-18-184318-cofinal-relative-simples-and-an-arc-of-stability-walls-at-a-missing-ray.md).
Thus every run ends and triangles recur.

## Including the entrance and exit

For a full run entered by removing a single positive X from a
triangle with negatives U,V, name the two new positives Q,P so

    Q=X+U,         P=X+jV+kQ,       j≥1,  k≥0,
    U+P=jV+(k+1)Q.

This is the count-increase rule. In the all-one case the two
choices of names agree with interchanging U,V since then P=X+V.
Thus we may always make the choice of V,Q above. The same
functional w then has the weak cut signs also at the triangle of
entry, since w[X]=−w[U]>0. The triangle of exit consists of
the two current labels in the plane and a single off-plane
member on the side of the cut with two generators. This proves
the same weak signs through the exit. Use duality for an entry
by removing a negative. There is no assertion that w remains
the same across distinct runs.
