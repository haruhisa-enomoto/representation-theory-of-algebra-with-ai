# One application suffices for stability and a projective exhaustion of the moduli spaces

Date: 2026-12-16T15:12:30+09:00
Agent: Codex
Status: proved/agent. No independent audit or owner check.

Use the [coherent heart](2026-12-16-111239-inverting-the-embedding-gives-a-noncommutative-projective-scheme.md) 𝓗=colim(A-mod,F) of the
[five-level presentation](2026-12-12-gorenstein-symmetry-simplified-proof.md) over k and the
[stability condition](2026-12-16-111239-a-pseudo-anosov-serre-functor-and-harder-narasimhan-filtrations.md) with the rank-two lattice.
There are q≥13 line vertices of common multiplicity a, with
σ=qa+3. Keep the separate auxiliary definitions in the presentation,
as specified in §1. Use left modules. Let p(X) be the dimension at
the source, r(X) the total dimension, and π(X)=(p(X),r(X)−p(X)).
At a finite stage the phase increases strictly with p/r, so that
semistability requires

    r(Y) − c p(Y) ≥ 0     for all submodules Y,     c=r(X)/p(X),

when p(X)>0. Write c=∞ for an object with zero source, always
semistable at that stage. The stage at index j realizes an A-module
as Φ^{−j}X, where Φ acts as F on the initial stage and

    π(F X)=g π(X),             g = [ 1    1     ] .
                                   [ σ    σ+1   ]

**Theorem.** Over every field, for an A-module X the ordinary
Harder–Narasimhan filtration of **F X** is the Harder–Narasimhan
filtration of X in 𝓗, written one stage later. For each factor all
its equal-phase subobjects, including its Jordan–Hölder filtrations,
already occur at that same stage. In particular X is stable
(respectively semistable) in 𝓗 precisely when F X is so in A-mod.

Over an algebraically closed field of characteristic zero, fix a
numerical class x∈ℤ² with ρ(x)>0, where ρ(p,b)=(1−1/λ)p+b and
λ>1 satisfies λ+1/λ=σ+2. The semistable objects of 𝓗 of class x have
a separated moduli scheme M(x) locally of finite type, for
S-equivalence. It is an increasing union of open finite-type
subschemes U_j and also of closed projective subschemes C_j, with

    U_j ⊂ C_j ⊂ U_{j+1}.

Every irreducible component with its reduced structure is projective.
For a primitive x all semistable objects here are stable and there is
a universal family, with the usual line-bundle convention. Families
in 𝓗 mean families locally given at a finite stage with the identifications
under passage to later stages. Quasi-compact families have image
contained in one C_j. The Kronecker components constructed separately show
why the finite-type proviso is local even for a primitive class.

## 1. A quotient which sees everything after one step

Let

    A₁ = A / ann_A(F A).

This annihilator is precisely the common annihilator of all F X,
by right exactness on presentations. At a line vertex the common
space in F X is H⊗(⊕ X_i) with dim H=a. The extra space is X_v.
Call a step a scalar matrix on the labels if its operator on this
common space acts within each label by a fixed matrix on H tensored
with the identity. This includes the constant operators. The other
step arrows have output supported on **at most three labels**,
independently of the module. All steps kill and miss the extra spaces.

Here is the choice implicit in the label bound. In the original
presentation the scalar letters carrying old arrows, the rows B,
columns C, and operators G on intervals each have a single old
output vertex. Transposition within H, multiplication by position
operators and taking entries do not change it. The definitions of
the extra paths in [Part 1](2026-12-12-gorenstein-symmetry-simplified-proof.md#providing-the-paths)
are made one family at a time. The row for q_α has the output of
that family. For the two self-reproducing path prescriptions the
family row and the self row together use its output vertex and
the old vertex 1. The scalar correction can also use p. Use separate
letters as there for single inputs of these prescriptions and take
linear combinations of paths only afterward. All intermediate
products and sums in each row are then confined to those labels
or are scalar matrices on the labels. The coefficient tables and
their auxiliary constants act within the labels. No new hypotheses
on a comparison of diagonals are needed.

For an outgoing unit C from a line vertex to either outside vertex
after the line, and a step y ending at its source, there are two
consequences in A₁:

* If y acts within the labels by scalar matrices, Cy is a linear
  combination of outgoing units from the preceding vertex.
* Otherwise Cy is zero except for at most 12a choices of C,
  counting both outside vertices.

These are equalities after acting on every F X. For the count use
three possible labels, a common input positions, two later vertices,
and at most two target positions on a fixed label at each. A unit
reading an extra space gives zero. This is the only place we need
to replace A by A₁.

## 2. How much does a family of subspaces cost?

Let Z be any A-module and P any family of subspaces of its vertex
spaces. In F Z take at the source the direct sum ⊕ P_i. At v≠p the
images of the individual units directly from p span

    B_v(P) = (⊕ P_i)^{z_v} ⊕ P_v,

where z_v is the common multiplicity. In the submodule generated by
that source, let R(P) be the sum away from p of the excess dimensions
beyond these subspaces. Write AP for the ordinary submodule of Z
generated by P.

**Estimate.** When Z is an A₁-module,

    dim AP − dim P ≤ (1+12a) R(P).                                 (1)

First, in the common positions of the last vertex t, one for each
old label, we can read the images on P of every single old arrow
and every old path ending on the line. More precisely each such
image is contained by itself at its output label in the generated
submodule. For a single old arrow use its row in a step from the
first line vertex, with individual units for input and readout.
Equivalently use the path q_α of the construction and then read
the output to t.

For a path ending on the line, reduce all consecutive matrix units
by their products. The step part is an interval J. The operator G_J
is a single named step. Applied at the first input tags in J it
lists in disjoint output tags all products of the old step arrows,
one per old word, by the successive action on separate slots. If the
old path begins with an incoming common unit, first use its row B at
the preceding physical step, selecting the column by a unit from p.
Its output has the required first tags. An incoming extra unit
followed by a step is zero by incidence. Without an incoming unit
use an input unit directly to the required first tags. In each case
an outgoing unit at the physical endpoint reads the selected word
into the common position at t of the specified label. This needs
at most two physical steps. The interval, positions, and named
operators here are those of [the variable
laws](2026-12-12-gorenstein-symmetry-simplified-proof.md#variables). Old paths of length zero
are in P already.

Let W consist of P enlarged by all these read images. Their total
increase in dimension is at most R(P), since the common positions
at t are separate and their baseline consists exactly of the P_i.
On the line W already agrees with AP. At the two later vertices
the only additional images needed are those of outgoing units C
on W at line vertices, since consecutive matrix units collapse.
Choose at each line vertex a basis modulo P from individual path
images on P. A basis element whose path ends in a matrix unit
adds only single-unit images after C, by the product laws. One
whose last step is scalar on the labels reduces to outgoing units
at an earlier vertex by §1. Process vertices in increasing order,
so these cases have already been counted. For each remaining basis
element the second bound of §1 gives at most 12a new vectors.
The number of these basis elements over the entire line is at most
R(P). This proves (1).

## 3. The filtration after one step

Let Z be a semistable A₁-module with c>1+12a. We claim F Z is
semistable as an A-module and its equal-phase subobjects are exactly
the images of equal-phase subobjects of Z. For a submodule E⊂F Z
project E_p onto the old label spaces to obtain a family P. Put
b=dim E_p, e=dim P, and let R be the sum of excesses of E over the
B_v(P) away from p. The units out of p depend individually on a
single label. Thus E contains those spaces, and its generated part
away from p is the same as if its source were ⊕ P_i. In particular
R≥R(P). Direct counting gives, with c′=σ+2−1/c,

    r(E) − c′ p(E)
       = (e−c p(P))/c + (c′−1)(e−b) + R.

Since the source of AP is P_p, semistability gives
e−c p(P)≥−(dim AP−dim P). By (1) the result is nonnegative, with
equality only if e=b and R=0. In that case P is a submodule, E is
exactly F P, and P has the same slope as Z when nonzero. Conversely
these submodules give equality. For c=∞ the term on the right
involving c is zero since P_p=0, so the same conclusions hold.

Now take Z to be a Harder–Narasimhan factor of F X in A-mod. All
these factors are A₁-modules. Every submodule of F X has r/p at
least σ+1, by just the common units out of p. This holds for the
first factor, hence for the rest since their r/p increase. The
bound σ+1>1+12a follows from q≥13. Thus applying F preserves all
these semistable factors and their phase ordering and creates no
new equal-phase subobjects. This argument iterates since all images
are again A₁-modules of the required slopes. Every finite diagram
of subobjects in 𝓗 occurs at a finite stage. This proves the first
theorem, including the assertion on Jordan–Hölder filtrations.

## 4. Open immersions of the representation stacks

For the moduli assertions use algebraically closed k of characteristic
zero. The functor F identifies the stack of A-modules with an open
substack of itself, taking the disjoint union over dimension vectors.
Indeed the [matrix-diagram conditions](2026-12-12-gorenstein-symmetry-simplified-proof.md#recognizing-the-second-image)
are open rank conditions on the individual vertex bundles. They give
the image on all geometric points. For an affine family satisfying
them the required injections and surjections split as maps of modules
over the base ring: the ranks are full on every fibre. Forget the
base action and use matrix-diagram recognition over k for arbitrary
vector spaces. This gives an underlying preimage. Full faithfulness
on all modules lifts the base action and all maps uniquely. Each
preimage vertex space is a direct summand of a vertex bundle after
this identification by the formula for F, so it is finite locally
free. This construction descends and proves the assertion on stacks,
also for nonreduced bases. Equivalently one may use the finitely many
short exact three-term tests of the construction. All iterated
images are open too.

For clarity the numerical pair alone at a given finite stage gives
only finitely many dimension vectors, considered disjointly. The
matrix on full dimension vectors is unimodular, so the preimage
vector in a given image stratum is specified. The open substack
above factors through A₁-modules even scheme-theoretically: the
action of its defining ideal is identically zero in the formula
for F.

## 5. Gluing the moduli schemes

Take j sufficiently large that x_j=g^j x=(m,l) has m>0 and
1+l/m>1+12a. These conditions hold thereafter, since l/m tends to
λ−1. Write M_j for the ordinary projective moduli scheme of semistable
A-modules of numerical pair x_j. Use the integral weight
m r−(m+l)p. Here and below take the finite disjoint union over
dimension vectors. We use [King, Theorem 4.1 and Propositions 4.3,
5.3](https://www.math.uni-bielefeld.de/~sek/sem/stability/king.pdf)
and the good quotient formulation in [Chindris–Kinser](https://arxiv.org/abs/1705.10255v2),
local Decomposition_of_moduli.tex lines 313–319. With scheme structures
one can first take the quiver semistable locus and then impose the
relations: the stable and semistable tests are unchanged for a module
satisfying them. In characteristic zero the exactness of invariants
for the reductive group on each affine quotient chart gives the
closed immersion of quotients, including the scheme structures.

Within M_j let U_j correspond to the locus where **every** nonzero
equal-phase subquotient in the semistable category belongs to im F.
This is the same as requiring it of all the stable factors, by
extension closure of im F. Thus it is saturated for S-equivalence.
It is open. Indeed the excluded locus is detected by some flag
X₁⊂X₂⊂X with both terms of weight zero and X₂/X₁ outside im F.
Such a quotient is automatically semistable. For fixed ranks the
flag incidence is projective over the representation scheme, and
the exclusion is closed there by §4. Take the finite union of
these closed images and then the good quotient. The same proof
works with im F².

Let C_j be the projective moduli scheme for A₁ in M_j. Then
U_j⊂C_j is open by §4, including the factorization of the stack.
The following two maps are induced by F:

* U_j→U_{j+1} is an open immersion. Its image requires all stable
  factors to lie in im F². Indeed §3 gives the equal-phase
  correspondence for objects of U_j. Conversely an object satisfying
  the latter condition is F X. Its preimage is semistable by
  exactness and preservation of the phase order, and each of its
  equal-phase subquotients goes to an object in im F². Use full
  faithfulness to descend once. This is an identification of the
  corresponding open stacks by §4, hence of the good quotients.
* C_j→U_{j+1} is a closed immersion. Every object of C_j goes to the
  indicated locus by §3. On the stack of U_{j+1} apply the inverse
  of F, which exists there by §4. The preimage has numerical class
  x_j and is semistable. Requiring it to satisfy the relations of A₁
  cuts out exactly the closed substack in question. Its good moduli
  scheme embeds as a closed subscheme by exactness on the affine
  quotient charts. This proves the assertion without assuming that
  every extension of two A₁-modules as A-modules belongs to A₁.

The union of the U_j along their open immersions now gives M(x).
Every semistable object at the infinite stage occurs there: after
one application the filtration is final, and after one more its
stable factors are in im F. The same open conditions apply to
geometric fibres of families. The good quotients glue since these
opens are saturated, and the stabilized factors give the asserted
S-equivalence. The scheme is separated, as the products U_j×U_j
cover the square and have closed diagonals. Each C_j remains closed
in the entire space by projectivity and separatedness. This proves
the two exhaustions. If an irreducible component meets U_j, its
intersection there is dense in the component and contained in C_j.
Thus the reduced component is projective.

If x is primitive, so is every x_j. No proper nonzero subobject of
equal phase can occur since its pair would be an integral proper
positive fraction of x_j. Every full dimension vector is indivisible.
For a universal family choose an integral functional taking value one
on x and use its transport by g^{−j} on x_j. The corresponding product
of determinant lines of the vertex bundles, with integral exponents,
has scalar weight one. Tensoring by its inverse gives descent as in
King's construction. The normalization agrees on the opens since F
on vertex bundles is direct sums with the specified multiplicities.
Equivalently glue successively along the nested opens using these
identifications, with the order of determinant factors fixed. This
gives the universal family in the stated sense.
