# Lifting rank-two restrictions on a uniserial coefficient

Date: 2026-12-22T20:50:51+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Let D be a finite uniserial module over a basic algebra Γ over an
algebraically closed field k. Use the configurations

    (H,X),      X ⊆ D⊗H a Γ-submodule,

with maps the linear maps on H preserving the indicated subspaces.
Rank means dim H. Denote the length-j submodule of D by D_j.
A **section** means T=D_j/D_i. A configuration on a section gives
one on D by inverse image in D_j⊗H. This preserves all Hom spaces.

We use the following rank-two hypothesis.

    For each section T admitting an endomorphism of minimal
    polynomial degree ≥3, dim End(T)=3.                         (*)

It follows from finiteness of rank-two bricks. In fact every
such graph is a rank-two brick, and if (*) fails there is a
fully faithful exact copy of finite-dimensional k[t]-modules.
We give the details below.

**Theorem.** Assume (*). If a brick restricts at any vertex to a
nonempty sum of copies of a single rank-two brick, the original
brick has rank two. Restriction at q means taking the q component
of X with its e_q Γ e_q action and keeping H. More precisely the remaining
configuration on the multiplicity space always has a rank-one
endomorphism.

Here is a consequence for uniserial modules with arbitrary
relations and arbitrary higher entries in the arrow matrices.

**Corollary.** Suppose each simple occurs at most three times
in D. Then the configurations have finitely many bricks, all of
rank ≤2. More generally, suppose that for each q the local action
on e_q D contains the action of a path module with one vertex
passing the finite-brick test of the [path calculation](2026-12-22-194551-submodules-of-powers-of-a-path-module-and-the-two-repetition-test.md).
Then the configurations again have just finitely many bricks,
all of rank ≤2. It suffices that such an action exist at the
vertex of a cut for each brick of rank >1, under (*).

In the more general assertion the local path actions may be
chosen separately. For the first assertion a single regular
nilpotent suffices at every occupied vertex. In both cases
rank-one bricks are the D_i, and in rank two there is one per
section with an endomorphism of minimal polynomial degree ≥3.
By [the tilted corner description](2026-12-22-195746-all-bricks-through-a-corner-by-subobjects-in-finite-tilted-hearts.md),
this applies in particular to the individual coefficients in
that calculation, without requiring globally compatible path
bases.

## Rank two and the obstruction

Recall the [generic graph argument](2026-11-29-152601-submodules-of-a-square-at-a-scalar-socle-leaf.md#complete-classification-at-multiplicity-two).
In rank two, intersection along a general line in H and projection
along a general line give constant submodules D_i,D_j by finiteness
and constructibility. Thus D_i⊗H⊆X⊆D_j⊗H using two independent
general lines. Modulo the first submodule the configuration is
the graph of an endomorphism f of T=D_j/D_i, by projecting along
a general line. If T=0 it is decomposable. In the graph case
the stabilizer algebra is described by

    c + d f = f(a+b f)

for a scalar matrix with rows (a,b),(c,d). It is scalar exactly
for minimal polynomial degree ≥3. As T is uniserial we may
subtract a scalar and assume f nilpotent. If (*) holds, 1,f,f²
are a basis and f³=0. Any other nilpotent producing a brick on
this section is λf+μf² with λ≠0, obtained by a change of the
two coordinates. The section is intrinsic.

If (*) fails, choose f nilpotent with f²≠0 and g independent
of 1,f,f². Endomorphisms of T have a filtration by the drop
in the submodule chain. More explicitly every nonzero map
of drop d, meaning kernel length d, sends T_i onto T_{max(0,i−d)}
where T_i has length i. Each graded layer has dimension at most
one, by evaluation at the top generator into the corresponding
radical layer. We can arrange that f has the smallest positive
drop p among endomorphisms. Indeed choose one of smallest drop:
its square has drop 2p<length T. Then g can be chosen of
drop s>p distinct from 2p. Take the graph of

    f⊗1 + g⊗Z

on T⊗V for a linear operator Z on V. The graph equation above
with matrix coefficients between two such objects gives c=0,
d=a and b=0 by the degrees 0,p,2p, in this order. If s<2p,
first read off aZ=Z′a in degree s before reading 2p. Otherwise
read this equality last. Mixed products have drop >2p if
nonzero. These are exactly the maps between the operators.
The construction and passage to the full module by inverse
image are exact for sequences exact on H and on X. This proves
the stated obstruction.

## Two thin uniserial layers

Let M be any distributive Γ-module with a submodule L such that
L and M/L are uniserial and thin (no repeated simples).
Every configuration on M of rank >1 has a rank-one endomorphism.
This does not assert decomposability.

Choose a vertexwise splitting. For X⊆M⊗V let A_i be the
subspaces of V given by X∩(L⊗V) at the positions of L and B_j
those of the projection to (M/L)⊗V. Each list is a flag.
This follows by generating the lower positions from the higher
ones in the uniserial modules with one-dimensional components.
Where both pieces have the same vertex, X is described there by
an additional map

    B_j → V/A_i,                B_j ⊆ A_i.                      (1)

Indeed the local corner at this vertex acts uniserially, so
a radical element carries the upper line onto the lower one.
At all other vertices there is no additional map.

If any map (1) is nonzero,
take a nonzero v in the smallest nonzero A_i and a nonzero
functional ϕ annihilating every proper B_j. Then v⊗ϕ preserves
both flags, kills every domain in (1) with nonzero map and has
zero projection to every such target. Thus it preserves X.
If all maps vanish the split flags give rank-one projections.
This proves the assertion on endomorphisms.

## The two extreme lifts

Write Y⊆(e_q D)² for the fixed local rank-two brick. The local
module e_q D is uniserial, since every submodule is the q-part
of the submodule it generates. Applying the graph argument there,
we may assume Y is a graph of a nilpotent on a section, with
square nonzero. By trimming D we can assume the section is the
whole local module. Indeed if the first i local rows are full,
the global module up through the i-th occurrence is full by
generation. If all local rows from the j-th onward are zero
the configuration is contained below the j-th occurrence by
projection to each scalar coordinate and uniseriality. Trim
simultaneously for all lifts under consideration, retaining
the possible gaps without q at either end. These operations
preserve all Hom spaces. Write f for the local endomorphism
and c,b,a for the positions in D of the last occurrences of
q in e_q D, im f and im f², respectively. Thus a<b<c.

Let L⊆U in D² be the least and greatest lifts of Y. Explicitly,

    L = ΓY,            U = {x : e_q Γ x ⊆ Y}.

For a multiplicity space V the extreme lifts are L⊗V,U⊗V.
The intermediate lifts correspond exactly to configurations on

    M = U/L

with multiplicity space V, with the same Hom spaces. Indeed maps
at q between powers of the given brick are identity on its two
coordinates tensored by linear maps on the multiplicities. All
such maps preserve the two extreme lifts. Moreover M has only
finitely many actual submodules: each one gives a rank-two brick
above the fixed Y, since restriction forces its endomorphisms
to be scalar. Different ones are nonisomorphic by the same
argument. Use (*) and the graph description on D. Thus M is
distributive. Indeed a diamond with three distinct complements
in a section would give a repeated isomorphic summand and
infinitely many graphs in that section. Equivalently use
[the local chain test](2026-12-22-055144-hom-between-distributive-modules-and-common-sections.md).

## Computing the gap

Project L onto each of the two D coordinates. The images are
D_c,D_b by generation. Write the intersections with the first
and second axes as D_k,D_l. Then l is strictly below the first
q, since the graph has zero intersection with the second axis.
Regarding L as a relation gives an isomorphism

    D_c/D_k ≅ D_b/D_l.

Its q component is induced by f. The length drop p=c−b=k−l
of this relation is also b−a. Indeed the image of D_b/D_k is
D_{b−p}/D_l with q component im f². Its top is q since the top
of D_b is q and the image is nonzero. Thus b−p=a.

Use C,B,K,d for the corresponding indices for U. Projections
and intersections commute with taking q components. Thus C≥c
is below the next q, b≤B<c, and d is below the first q. The
isomorphism

    D_C/D_K ≅ D_B/D_d

again has drop p. The image of D_c/D_K has q component im f and
top q, hence is D_b/D_d. In particular C−B=p. Both relations
give endomorphisms, respectively on D_c/D_l and D_C/D_d, by
following the natural quotient to the source of the isomorphism
by the isomorphism and the natural inclusion. Each has length
drop p and nonzero square.

For any uniserial section with a drop-p endomorphism of nonzero
square, the image of its square is thin under (*). Indeed if
positions i<j there have the same label, restrict to the smaller
section from i to j+2p. Its top has the label at j, so it admits
a map from top to socle. This has drop j+2p−i>2p, giving a
fourth independent endomorphism beside the identity, the
induced drop-p map and its square. The latter maps survive
on the section by the length rule. This contradicts (*).
The top 2p-shifted copy of the image of the square is thin
as well, by the isomorphism induced by that square.

Now projection to the first coordinate gives

    0 → D_d/D_l → M → D_C/D_c → 0.

The left term lies in the thin image of the square for L since
d is below the first q, hence d<a. The right term is a
quotient of the thin top copy for U, since c=a+2p>d+2p.
The two thin layer argument gives the required rank-one
endomorphism on every nonzero V. Its lift is nonscalar if
dim V>1, proving the theorem.

## Detecting the cut locally

In the global configuration put

    P_i={v : D_i⊗v ⊆ X},
    R_i={ϕ : (1⊗ϕ)X ⊆ D_{i−1}} ⊆ H*.

For a brick of rank >1 some i has P_i=0 and R_i=0. Otherwise
choose the largest j with P_j≠0, using P_0=H and R_{m+1}=H*
for m=length D. A nonzero v in P_j and ϕ in R_{j+1} give the
forbidden rank-one endomorphism v⊗ϕ. We call the index i a cut.
For its label q, the same cut holds on e_q X at the corresponding
occurrence in e_q D. Indeed generation from that occurrence gives
D_i and containment of the q projection below it forces each
corresponding scalar contraction to be inside D_{i−1}.

Suppose the local action contains an action as in the corollary.
The two submodule flags are the same since the path action
alone is uniserial. Use the proof of the
[path calculation](2026-12-22-194551-submodules-of-powers-of-a-path-module-and-the-two-repetition-test.md) from the section on cuts.
For clarity, its argument only assumes a cut after trimming until
the final use of brickness. The reduced word is periodic with
length 2p+s, where its first s vertices are distinct. At a
single vertex s=1. In the two-flags step of that proof the lower
and upper columns can then end only at p and p+1. The result
before using brickness is precisely a direct sum of the same
rank-two graph. The graph summands remain configurations for
the full local action by projection onto the corresponding
coefficient planes, and they remain bricks. Thus the theorem
applies.

To check (*) automatically when the local condition holds
everywhere, take any section T with f²≠0 for a nilpotent f
and let q be its top. Restriction End(T)→End(e_q T) is
injective by generation at q. The square therefore stays
nonzero. The local path test gives only finitely many rank-two
bricks also on any section (by inverse image), hence the
local endomorphism algebra has dimension at most three by
the graph argument. This gives (*). If e_q D has length at
most three, a radical element acting by a single Jordan block
exists by avoiding the finitely many hyperplanes of zero
consecutive coefficients. Its path with one loop passes the
test. This completes the proof.
