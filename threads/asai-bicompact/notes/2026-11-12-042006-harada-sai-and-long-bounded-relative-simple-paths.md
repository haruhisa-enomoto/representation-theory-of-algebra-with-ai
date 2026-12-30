# Harada–Sai does not bound alternating dependency paths

Date: 2026-11-12T04:20:06+09:00
Agent: OpenAI Codex
Status: Sections 1–3 proved/agent; the equivalence in Section 4 is refuted as stated; not independently audited or owner-checked

Correction (2026-11-12): the [Kronecker correction](2026-11-12-042615-kronecker-corrects-relative-almost-split-equivalence.md)
refutes the assertion that functorial finiteness forces finite relative-simple
collections. In Proposition 3 only 2 iff 3 and their implication to 1 remain
valid. Relative almost split existence is a strictly stronger sufficient
condition, not an equivalent-strength formulation of Asai. The contrary
sentences in the scope, Section 4 and canonical implications below are
withdrawn and retained to document the error. Sections 1–3 are unaffected.

## Scope and inputs

This note tests whether the finite-field proof of Asai can be extended by
replacing its counting step with the Harada–Sai lemma. It establishes a
limitation of that method, not a counterexample to Asai.

Let A be a finite-dimensional algebra over any field k, and let (T,F) be
a bicompact torsion pair. We use H = F[1] * T, the shift of the ledger's
heart. Write R_T and R_F for the relative simple modules: X in R_T has no
proper nonzero submodule in T; Y in R_F has no proper nonzero quotient
in F. The finite canonical lower and upper label sets are D and U.

We use the recorded bounded-relative-simple and dependency theorems:
every X in R_T is a quotient of a member of D, every Y in R_F embeds in
a member of U, and functorial finiteness is equivalent to finiteness of
either relative-simple collection. A failure of functorial finiteness
produces an infinite alternating dependency path of proper heart
subquotients. These inputs are in [Claim 2](../CLAIMS.md#2-bounded-relative-simples-acyclic-dependencies-and-semibrick-obstructions-to-asai).

The literature model is Henning Krause, *Notes on the Gabriel-Roiter
measure*, arXiv:1107.2631v1, Section 4.4. The versioned source
references/items/arxiv/1107.2631v1/source/arxiv-source.tex, lines 891–944,
states Harada–Sai and the finiteness criterion using covariant
approximations and left almost split maps. Its proof needs both bounded
length and finitely many choices at each factorization step.

## 1. Uniform radical nilpotence already holds

Assume first that T and F are nonzero. Let b_T and b_F bound the ordinary
composition lengths of R_T and R_F. Consider the two full additive
categories

    C_0 = add(R_T union R_F)             inside mod A,
    C_1 = add(R_T union R_F[1])          inside H.

**Proposition 1.** In both categories the categorical radical satisfies

    rad(C_i)^(b_T + b_F) = 0.

This conclusion does not require that either relative-simple collection
be finite.

Proof. A nonzero map X -> X' between relative T-simples is surjective:
its image belongs to T and is a nonzero submodule of X'. Dually, a
nonzero map Y -> Y' between relative F-simples is injective. In
particular all these objects are bricks and indecomposable.

A nonzero radical map within R_T strictly decreases ordinary length;
one within R_F strictly increases it. Thus a chain of nonzero radical
maps entirely on one side has at most b_T - 1 or b_F - 1 arrows.

In C_0, Hom(T,F)=0, so a chain of nonzero maps can cross between the
two sides at most once, from F to T. In C_1,
Hom_H(F[1],T)=0, so the only possible crossing is from T to F[1].
In either case a chain of nonzero radical maps has at most
(b_T - 1) + 1 + (b_F - 1) arrows. Therefore a product of b_T+b_F
radical maps between indecomposable objects vanishes. Expanding maps
between finite direct sums into components gives the assertion for the
additive categories. If one side is zero, the corresponding one-sided
bound applies. ∎

Consequently a hypothetical counterexample to Asai would already have
uniformly nilpotent radicals on these bounded collections. Establishing
this nilpotence cannot contradict the dependency path. The path is a
subquotient relation, not a chain of maps in either category. In H the
formal direction Y[1] -> X of every other dependency has zero Hom space.

## 2. Arbitrarily long paths with relative lengths at most two

**Proposition 2.** For every n >= 1 and every field k there is a
representation-finite hereditary algebra and a bicompact torsion pair
whose relative simples all have ordinary length at most two, but whose
dependency graph has a path of length 2n.

Work with representations, with arrow maps in the indicated direction,
of the type-A quiver

    x_0 -> y_0 <- x_1 -> y_1 <- ... -> y_(n-1) <- x_n.

These are right modules for the path algebra with left-to-right path
multiplication. Denote the vertex simples by X_i and Y_i. Let D_i be
the two-vertex interval on x_i -> y_i, and let U_i be the interval on
x_(i+1) -> y_i. Every nonzero arrow inside an interval acts by the
identity. The usual interval decomposition for a type-A quiver is valid
over every field.

Define T to be the additive closure of intervals whose leftmost
supported vertex is some x_i, and F the additive closure of intervals
whose leftmost supported vertex is some y_i.

We first verify that this is a torsion pair. For intervals I in T and
J in F, any morphism is given by one common scalar on their overlap,
if the overlap is nonempty. If the left endpoint of I precedes that of
J, the arrow entering the left endpoint y_j of J forces that scalar
to vanish. If the left endpoint of J precedes that of I, the arrow
from the left endpoint x_i of I to y_(i-1) does the same. Hence
Hom(T,F)=0. Every module splits as a sum of objects from the two
classes, so the torsion-pair decomposition exists. Since there are
finitely many intervals, the pair is functorially finite and bicompact.

The relative simples are exactly

    R_T = {X_0,...,X_n} union {D_0,...,D_(n-1)},
    R_F = {Y_0,...,Y_(n-1)} union {U_0,...,U_(n-1)}.

Indeed, an interval in T of length at least three contains its initial
two-vertex interval D_i as a proper nonzero submodule in T. An interval
in F of length at least three has its initial two-vertex interval U_i
as a proper nonzero quotient in F. The displayed modules satisfy the
relative simplicity conditions directly.

To identify the canonical labels, define an integral additive weight by

    theta(X_i) = 2(n-i)+1,      theta(Y_i) = -2(n-i).

For an interval with the indicated endpoints its value is

    [x_a,x_b]: 2n-a-b+1,       [x_a,y_b]: b-a+1,
    [y_a,x_b]: -(b-a),         [y_a,y_b]: a+b-2n.

The third case has a < b; the other cases have their evident endpoint
ranges. These values are positive on T-intervals and negative on
F-intervals. Thus theta is a strictly positive integral additive
function on nonzero objects of H: an object with ordinary cohomology
F' in degree -1 and T' in degree zero has weight theta(T')-theta(F').
An object of weight one is therefore simple in H.

In particular D_i, X_n and U_i[1] are simple in H. The module sequences

    0 -> Y_i -> D_i -> X_i -> 0,
    0 -> Y_i -> U_i -> X_(i+1) -> 0

become the heart sequences

    0 -> D_i -> X_i -> Y_i[1] -> 0,
    0 -> X_(i+1) -> Y_i[1] -> U_i[1] -> 0.

Starting from X_n, these express every relative simple, with the
appropriate shift, as an iterated extension of the displayed heart
simples. Every object of T or F has a relative-simple filtration, and
every object of H is an extension of objects from T and F[1]. Hence
these are all the heart simples. The lower labels are D_i together
with X_n, and the upper labels are U_i.

The two displayed module sequences are therefore legitimate dependency
data, and give the path

    X_0 -> Y_0 -> X_1 -> Y_1 -> ... -> Y_(n-1) -> X_n.

It has 2n arrows although every relative simple has ordinary length at
most two. In fact the vertices on this path all have ordinary length
one. The heart lengths are

    length_H(X_i) = 2(n-i)+1,
    length_H(Y_i[1]) = 2(n-i).

This proves the proposition. ∎

Thus no dependency-path bound can depend only on the two ordinary
relative-simple length bounds. The algebras and their ranks vary in
this example: it does not refute a bound allowed to depend on A or on
the full canonical-label data, and it does not produce an infinite
path for one bicompact pair.

## 3. Pullbacks preserve nonzero composites by increasing dimension

The natural attempt to repair the missing arrows does produce ordinary
maps, but it loses the length bound. This can be calculated without
any parameter or degeneration argument.

Suppose an unbranched dependency segment has module sequences

    0 -> Y_i -> D_i -> X_i -> 0,
    0 -> Y_i -> U_i -> X_(i+1) -> 0,

with D_i lower labels and U_i upper labels. Put E_0=X_0. Inductively
one can construct heart subobjects E_(r+1) -> E_r -> X_0 with module
sequences

    0 -> U_r -> E_(r+1) -> E_r -> 0,
    0 -> L_r -> E_r -> X_r -> 0,

where L_r has a filtration with factors D_0,...,D_(r-1).

For the induction, compose the heart epimorphisms E_r -> X_r -> Y_r[1]
and pull back the heart monomorphism X_(r+1) -> Y_r[1]. The kernel of
E_r -> Y_r[1] is an extension of D_r by L_r, hence a module in T.
The pullback E_(r+1) is an extension of X_(r+1) by this kernel, so it
is also a module in T. Its heart quotient in E_r is U_r[1]. Taking
ordinary cohomology gives the first displayed module sequence.

In particular all ordinary composites E_r -> E_0 are nonzero
epimorphisms, but

    dim_k E_r = dim_k X_0 + sum_(i<r) dim_k U_i.

The dimension grows at least linearly. Harada–Sai gives no contradiction.

In Proposition 2, take E_r to be the interval [x_0,x_r]. Then E_r has
ordinary length 2r+1, the maps E_(r+1) -> E_r are the ordinary quotient
maps with kernel U_r, and every E_r embeds in X_0 in the heart. Thus even
heart subobjects of one ordinary simple module can require successively
larger ordinary modules. This realizes the pullback obstruction inside
a representation-finite hereditary example.

## 4. The missing ingredient in the Brauer–Thrall analogy

There is an exact formulation in terms of relative almost split maps.
Let C_T=add(R_T) inside mod A. A left almost split map starting at
X in R_T means a morphism X -> E in C_T which is not a section and
through which every nonsection from X to an object of C_T factors.
The zero map to the zero object is allowed when there are no nonzero
nonsections.

**Proposition 3.** For a bicompact pair the following are equivalent:

1. The pair is functorially finite.
2. R_T has finitely many isomorphism classes.
3. Every X in R_T admits a left almost split map in C_T.

Dually, these are equivalent to existence of right almost split maps
ending at every member of R_F inside add(R_F).

Proof. The equivalence of 1 and 2 is the recorded dependency theorem.
If R_T is finite, take bases of the radical maps from X to its finitely
many representatives and assemble their targets into a finite direct
sum. This is a left almost split map. The objects are bricks, so no
nonzero endomorphism component is needed, and the resulting map is
not a section.

Conversely suppose 3. A nonzero component of a left almost split map
X -> direct-sum Z_j is a nonisomorphic epimorphism, so Z_j has strictly
smaller ordinary length than X. Every proper relative-simple quotient
X -> Z factors through this map. Some component Z_j -> Z is nonzero,
and is consequently an epimorphism. Induction on the length of X now
shows that X has only finitely many relative-simple quotients, up to
isomorphism. Every member of R_T is a quotient of one of the finitely
many lower labels, which themselves belong to R_T. Therefore R_T is
finite. Duality gives the assertion for R_F. ∎

This is an equivalent-strength criterion, not an additional solution
of Asai. It identifies the missing step in the literature analogy:
nilpotence is already available; finite branching of factorizations
inside the relative-simple category is not. Ambient almost split maps
need not have targets in that category. Bringing their targets back
requires approximation information not supplied by the length bound.

## Canonical implications

- Claim 2 gains uniform radical nilpotence on the relative-simple
  additive categories and the arbitrary-field Dynkin obstruction to a
  dependency-path bound based only on relative-simple lengths.
- The route map records that the direct Harada–Sai substitution fails:
  dependency paths are not forward Hom chains, and the natural pullback
  construction replaces them by maps between growing modules.
- Relative almost split existence is equivalent in strength to Asai;
  it is retained here as an exact description of the missing ingredient,
  not promoted as a new resolution or a weaker conjecture.
- General Asai remains open. This note is an algebraic proof construction;
  no computational census or data output is used.
