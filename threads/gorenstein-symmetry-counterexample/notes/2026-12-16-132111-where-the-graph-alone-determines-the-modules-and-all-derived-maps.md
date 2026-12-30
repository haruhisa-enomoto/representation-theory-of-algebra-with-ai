# Where the graph alone determines the modules and all derived maps

Date: 2026-12-16T13:21:11+09:00
Agent: Codex
Status: proved/agent. No independent audit or owner check.

Use the directed algebra A, positive matrix T₀ and sink t of
[the infinite predecessors](2026-12-16-130847-infinite-predecessors-a-simple-ring-and-the-von-neumann-continuous-factor.md) over any field k.
Put C=F A, Q=Hom_{right A}(C,A). Take the ordinary ring

    D = L_A(Q),             E=D₀,           J=rad E,

with the weight grading of the [Calabi–Yau localization](2026-12-16-131837-restoring-invertibility-and-an-exact-calabi-yau-algebra-of-the-orbits.md).
Here all modules are left modules unless indicated. Write Γ for the
graph with T₀(i,j) individual edges written i←j, read from i to j,
and P for its ordinary Leavitt path algebra. Thus P uses the same
letters c_e∈e_i P e_j, q_e∈e_j P e_i and the same relations

    q_e c_f=δ_{ef} e_j,             Σ_e c_e q_e=1

as D, over the vertex subalgebra in place of A. A path γ is read
in order for c_γ and in reverse order for q_γ. Set c_i=q_i=e_i
for paths of length zero. In particular

    Σ_{|γ|=l} c_γ q_γ=1.

If a∈A write F(a)_{ef} for its entries on C using the individual
edges. Inside D,

    a c_f = Σ_e c_e F(a)_{ef},       q_e a = Σ_f F(a)_{ef} q_f.     (1)

**Theorem.** P embeds in D. Both D and D/P are flat as right
P-modules. Say that a module X over P satisfies the following
condition. For every x∈X and l≥0 there is m≥l such that

    q_γ x=0    for every path γ of length m missing t
               at all positions from l through m.                   (2)

Equivalently every infinite path along whose successive prefixes x
has nonzero components visits t infinitely often. The class in (2)
is closed under subobjects, quotients, extensions and direct sums.
On this class there is a unique D-module structure extending the
action of P. Restriction gives an equivalence of the two full module
subcategories, with inverse D⊗_P−. It also gives an equivalence
between the full subcategories of the **unbounded** derived
categories with cohomology satisfying (2). In particular all Ext
groups in the ambient module categories agree. Everything still
holds with D/JD in place of D.

The ideal JD=DJ is the unique maximal proper two-sided ideal, is
nilpotent, and is nonzero in the original example. The quotient is
purely infinite simple. More precisely for any x outside JD there
exist a,b in D with axb=1. This last assertion is for arbitrary x,
including sums of different weights.

Condition (2) holds on the [path modules](2026-12-16-131001-infinite-bricks-on-a-full-measure-set-of-backwards-itineraries.md) and on their
orbits for a set of paths of full measure. This does not identify
the whole algebra with the graph algebra. Even in the simple
quotient the correspondence is being asserted on the indicated
subcategory.

## 1. Filtered right modules and the sink

In weight k the colimit presentation of D uses words

    c_α a q_β,    |α|−|β|=k,    a∈e_i A e_j,

where i,j are the last vertices of α,β. Expansion appends an edge e
to α and f to β with coefficient F(a)_{ef}. For P these are exactly
the scalar matrices between paths with the same last vertex, and
the expansion repeats each entry on identical continuations. The
scalar inclusions and the injectivity of their transitions prove
P⊂D.

Consider the finite projective right P-modules

    Z_m = ⊕_{|α|=m, last α=i, j} e_i A e_j ⊗_k e_j P.

Write [α,a]p for an elementary tensor in these sums. The transition is

    [α,a]p ↦ Σ_{e,f} [αe,F(a)_{ef}] q_f p.

These modules map compatibly to D by [α,a]p↦c_α a p. The resulting
colimit is D as a right module. The words above give surjectivity.
For injectivity expand each p into a finite sum of c_δ q_β and
apply sufficiently many transitions to remove every c_δ, by the
relations in P. In each weight the result now lies in one matrix
space of the weight colimit, so vanishing in D means vanishing at
some subsequent stage. There are only finitely many weights to
consider. This proves the assertion.

The scalar submodule in each Z_m is the direct sum of the
[α,e_i]e_i P. It maps isomorphically to P, by the prefix identity
and the q_α, and the transitions preserve it. Thus D/P is the
colimit of the complementary projectives taken modulo these
submodules. This proves both flatness assertions.

The two formulations of (2) agree by finite branching, since a
nonzero component requires all its ancestors to be nonzero.
Only closure under extensions needs elaboration. For a vector
in an extension first apply (2) to its image in the quotient.
There are finitely many remaining components on avoided paths
of that length, and they are in the submodule. Apply (2) to
those vectors and continue long enough to kill them all.
This proves the assertion including the offset l.

Now (D/P)⊗_P X vanishes for X satisfying (2). In fact, expand a
term [α,a]⊗x by sufficiently many transitions. A continuing column
that hits t has only scalar entries at that step, since e_i A e_t
is zero for i≠t and k for i=t. It remains scalar thereafter.
On all remaining columns the components q_γ x have become zero
by (2) with l=0. This proves the vanishing. Flatness of D/P then
gives an isomorphism X→D⊗_P X on restriction. Transport of action
gives existence and naturality. In any pre-existing D-action its
multiplication is inverse to this map, proving uniqueness.

For the quotient variant, an element of JD kills every such
module. In fact, at weight zero each element of J is represented
by matrices whose scalar parts are zero at all later stages.
Compute its action after expansion. Every column meeting t after
the original level vanishes outright, and the others act as zero
on x by (2) with l that original level. This proves the assertion
for J and hence for the ideal it generates.

We give details that justify flatness for the quotient too. Let

    I = ker(A→E/J).

At weight zero each stage matrix maps into J exactly if every
entry is in I, since all further expansions test its entries
block by block. The same is true of the corresponding rectangular
matrices for JD. Indeed isolate any one entry by q_α on the left
and c_β on the right, and use JD∩E=J by §2 below. Conversely every
entry from I gives a word in JD. Thus replace e_i A e_j by
e_i(A/I)e_j in the projectives above. The transitions are well
defined by the same block test, scalar copies persist and the same
argument applies. This proves all the flatness and module assertions
for D/JD.

Finally the derived unit is an isomorphism on complexes with
cohomology as specified, since extension is flat. On the other
side restriction is conservative and the triangle identity
gives the counit isomorphism as well. This proves the assertion
for unbounded categories without identifying a derived category
of the subcategory in (2) with an ambient one.

## 2. Compression to a vertex

D is strongly graded. Indeed 1∈D₁D_{−1} by the prefix identity
and 1∈D_{−1}D₁ since each label is the last label of some edge.
Iteration gives the corresponding identity for every weight.
For each l, D_l J D_{−l} is a nilpotent ideal of E by multiplication,
so lies in J. This proves DJ=JD, nilpotence and JD∩E=J. In the
original example [J is nonzero](2026-12-16-130847-infinite-predecessors-a-simple-ring-and-the-von-neumann-continuous-factor.md#2-the-scalar-matrices-and-the-nilpotent-ideal).

Take x∉JD. Choose a weight component x_l outside JD and a
homogeneous y of opposite weight such that x_l y∉J. Such a y
exists by 1∈D_{−l} D_l. In the stage expansion of x_l y there
is a nonzero scalar entry between two paths α,β with the same
last vertex j, by the test for J. Thus, after rescaling,

    z=q_α x y c_β ∈ e_j D e_j,             z₀=e_j.

Write every component as a sum of words with common right length N
by expansion, taking N≥1. Choose a path δ of length N from j to t,
possible by positivity. In z c_δ the only surviving coefficients
are in e_i A e_t. Hence q_δ z c_δ is e_t plus a finite sum of
nonconstant c-loops or q-loops at t, by cancellation of prefixes.
Take a path γ from t consisting of more repetitions of one loop
edge than the lengths of all these loops, followed by an edge
to another vertex p. For each nonempty loop u in the list, γ
fails to be a prefix of uγ. Indeed either u already disagrees
within the repetitions, or the last edge of γ makes the mismatch.
This kills both kinds of terms under the compression
q_γ(−)c_γ. The result is e_p. Choose one edge from p to each
vertex and form the sum b of their c's and the sum a of their q's.
Then a e_p b=1. These successive compressions give the required
two factors.

Consequently JD is the unique maximal proper ideal and equals the
Jacobson radical. For each vertex choose two distinct paths of
length two terminating there, with all choices distinct. Group
the choices into two families, each with one path per last vertex.
The corresponding sums b_i of c's and a_i of q's satisfy
a_i b_j=δ_{ij}1. Thus the unit remains properly infinite modulo
JD. Together with the two-factor compression this gives pure
infinite simplicity. For example every nonzero right ideal of
the quotient contains an idempotent equivalent to 1 by taking
x b a when a x b=1.
