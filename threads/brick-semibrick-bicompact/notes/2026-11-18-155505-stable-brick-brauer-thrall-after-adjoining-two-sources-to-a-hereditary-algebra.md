# Adjoining two sources to a hereditary algebra

Date: 2026-11-18T15:55:05+09:00
Agent: OpenAI Codex
Status: proved/agent, without independent audit or owner check.

Let A be a finite-dimensional algebra over an algebraically closed
field. Suppose deleting at most two loop-free sources of its ordinary
quiver leaves a hereditary algebra B. Then brick-infinitude of A gives
infinitely many bricks of one ordinary dimension vector stable at
one integral weight. The same holds for deleting at most two sinks.
There is no restriction on the two extension modules or on the
number of old vertices. This covers arbitrary relations in three-level
quivers with consecutive-level arrows and at most two vertices in
the first level, or at most two in the last.

We use the projective convention Hom(P_b,P_s)=0 for old vertices b
and new sources s. The opposite convention gives the dual case.
Distinct new sources have no projective maps between them and have
endomorphism ring k. A missing old integral vector remains missing
with zero new coordinates. Thus a non-Dynkin hereditary base is
settled by the [hereditary Euler test](2026-11-18-155354-stable-brick-brauer-thrall-for-one-point-extensions-of-hereditary-algebras.md#hereditary-bases).
Assume B is Dynkin and all integral vectors of A are covered.

## The two evaluations on an old presilting list

Positive new vertices split off and a single negative new vertex
is covered by the [one-point theorem](2026-11-18-155354-stable-brick-brauer-thrall-for-one-point-extensions-of-hereditary-algebras.md).
When both are negative, their independent changes into the old
negative term give two independent translation quotients above an
open old differential W. With the two new multiplicities t₁,t₂ the
remaining space is

    Homₖ(T₁,V₁(W)) ⊕ Homₖ(T₂,V₂(W)).

Here Tᵣ is a space of dimension tᵣ. The source bases are
independent. The old stabilizer acts through its homotopy action
on the two functors. Each is the right-exact evaluation attached
to that source, as in the one-point proof. For a finite B-module
Nᵣ it has the natural expression

    Vᵣ(W) = Hom_B(H⁰_B W,Nᵣ)*.

Indeed the right-exact tensor extension of Hom(P_s,−) has this
dual description by tensor–Hom adjunction and finite-dimensional
duality. The modules N₁,N₂ can be arbitrary.

Fix a compatible list of old indecomposable presiltings. A shifted
projective has zero evaluation. Every other label is the projective
presentation of an indecomposable Dynkin module X, identified with
X in the derived category. These active modules have mutually zero
Ext¹ in both directions. Scalar endomorphisms and the test at a
single X and one new source copy give dim Hom_B(X,Nᵣ)≤1. Decompose
Nᵣ into its individual indecomposable summands. At a label active
for r precisely one summand receives a nonzero map from X, and its
space of maps is one-dimensional.

## Detection within an indecomposable coefficient

Suppose D is one indecomposable Dynkin module and X,Y are distinct
compatible old modules with Hom(X,D) and Hom(Y,D) both lines. Every
nonzero f:X→Y induces an isomorphism Hom(Y,D)→Hom(X,D).

For an epimorphism precomposition is injective. Otherwise f is
monic by [Happel–Ringel, Lemma 4.1](https://www.math.uni-bielefeld.de/~ringel/opus/tilted.pdf).
Its cokernel C is indecomposable by the
[compatible kernel and cokernel calculation](2026-11-18-154711-two-independent-radical-corners-and-morphisms-on-dynkin-kernels.md#joint-kernels-and-quotients-detect-every-morphism-on-their-active-lines).
If precomposition vanished, the Hom sequence for 0→X→Y→C→0
would give both Hom(C,D)≠0 and Ext¹(C,D)≠0. This cannot happen
for two indecomposables of a Dynkin hereditary algebra. In fact
C would be nonprojective and the Auslander–Reiten formula would
give a nonzero map D→τC. Together with C→D and the path from τC
back to C in its almost split sequence, this contradicts
representation-directedness. In finite type every nonisomorphism
has a path of irreducible maps between its endpoints. The Dynkin
directedness is also immediate from the description of the
[Dynkin Auslander–Reiten quiver in the repetition quiver](https://www.math.uni-bielefeld.de/~ringel/lectures/izmir/izmir-5.pdf).
This proves detection.

## The four entries at two shared targets

Mark each old label X active for both evaluations by the ordered
pair (a,b) of indecomposable summands of N₁,N₂ to which it maps.
Two marked labels X,Y cannot have different summands in both
positions. If they did, every map X→Y or Y→X would act by zero
on both evaluations: precomposition preserves the summand of Nᵣ,
and the other old label has zero maps to that summand. Take one
copy of each old label and of each new source. There are four
independent scalar entries. The only effective group consists
of the four diagonal scalars, with the simultaneous scalar acting
trivially. Its orbits have dimension at most three. This contradicts
integral coverage of [X]+[Y]−[P_s₁]−[P_s₂].

A collection of ordered pairs in which every two agree in a
position lies in one row or one column. Indeed, once two pairs
in one row differ in column, a pair outside their row would have
to be in both columns. Consequently, after choosing the order of
the two new matrices, every shared target label maps to the same
indecomposable summand of the first Nᵣ. If there is at most one
shared label any order works. On those labels every nonzero old
morphism is detected by the first evaluation, by the preceding
lemma.

## Finite type of both matrices

Reduce the chosen first matrix. Its old target factors are lines
and its sole source changes independently. Integral coverage at
all multiplicities gives finite prinjective type for the resulting
bipartite poset. Every endomorphism of an indecomposable on the
active labels acts by the same scalar on its effective first
matrix spaces, by directedness of finite-type bipartite posets.
Unmarked old labels and the other new source occur as individual
indecomposables. These are the same orbit and endomorphism
arguments as in the [first of two finite reductions](2026-11-18-154711-two-independent-radical-corners-and-morphisms-on-dynkin-kernels.md#the-endomorphisms-after-the-first-reduction).

For an indecomposable supported on first-matrix labels, only the
shared old targets can contribute to its second evaluation. After
subtracting the scalar first action, the blocks between distinct
such targets vanish on the first evaluation and hence are zero old
morphisms by detection. At equal targets the same follows from
End_B(X)=k. Thus all its endomorphisms act by scalars on the second
evaluation as well. For a previously inactive old type this holds
by its Dynkin endomorphism ring.

Every list occurring in an open first-matrix orbit remains open
for arbitrary multiplicities of its distinct indecomposable types,
by the ordered-block tangent argument. Over each such list the
second matrix is unrestricted with independent new source bases.
The one-copy tests again force line values at the active targets,
and the incidence poset gives finite type. Decompositions lift
through the two reductions. There are finitely many old compatible
lists and finitely many first-matrix types. Hence integral coverage
gives brick-finiteness. The missing-vector theorem and duality give
the stated stable families.

For the three-level consequence, deleting the indicated end level
leaves a quiver with no composable arrows and hence a hereditary
algebra. The two new source or sink modules incorporate all original
relations.
