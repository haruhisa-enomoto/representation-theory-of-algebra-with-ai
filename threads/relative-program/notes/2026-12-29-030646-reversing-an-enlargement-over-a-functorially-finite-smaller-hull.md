# Reversing an enlargement over a functorially finite smaller hull

Date: 2026-12-29T03:06:46+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Use the AR hypotheses
over a local Artinian base. Write Q,S for the two closures and H
for the hull. Throughout, size counts indecomposable isoclasses.
Let T₀ and T be finite deflation-closed families such that

    T = add(T₀,a),          a indecomposable outside T₀.

**Theorem.** If B₀=H(T₀) is functorially finite, there is an
inflation-closed family U of size |T| in H(T) such that

    B₀ ⊆ H(U),        X → a^s ⊕ b → c is a conflation
                      for some s>0, X in U and b,c in T₀.             (1)

The first assertion is containment of hulls. When B₀=T₀ one
can take U to contain B₀ itself by the
[one-object theorem](2026-12-28-234037-one-more-object-over-a-finite-subcategory-closed-both-ways.md).
In particular this result applies if T is a first one-sided family
along a chain of one-object enlargements.

## 1. Lifting a finite inflation-closed family of complexes

Put Z=Q(0) and Z′=S(0), with common size r. Choose p projective
deflating onto a generator of T. Use

    R=T/[Z],          W=D C(p,−)|T

with Artin duality D. The module W on R is sincere by the
[deflation test](2026-12-27-175655-removing-the-objects-forced-by-zero-from-the-obstruction.md).
View R as a category of projectives. Use the category of two-term
complexes D(W) whose differentials give injection on W. Its
conflations are the triangles with all three terms in D(W).

For a finite inflation-closed family E in D(W), use for each of
its indecomposables f the minimal lift

    L_f → A_f → C_f ⊕ z_f,              z_f in Z,

of [the lifting construction, §1](2026-12-27-190605-two-choices-beyond-the-objects-forced-by-zero.md).
Here A_f,C_f lift the negative and positive projectives of a
radical representative without Z summands, and the deflation is
minimal on the target and takes care of all maps from A_f to Z.
Then

    U(E) = add(Z′, L_f for f in E)

is inflation-closed in C and has size at most r+|E|.

Indeed for an inflation Y → ⊕L_f compose into the sum of A_f and
use the composition axiom. It gives deflations g,h through a member
of T, composing to the sum of the specified deflations, with Y
first in the conflation of g. All maps from the source to Z still
factor through g. Modulo Z the triangle of complexes for this
factorization has middle in E, so its first term, the reduction
of g, belongs to E. The minimal lift description applies to g,
including cancellation of identities and the extra maps 0 → z.
Thus Y is a sum of some L_f and members of Z′. We may ignore any
Z′ summands in the target of an inflation by composing with their
inflations to zero. This proves closure. Also every indecomposable
summand of the L_f is therefore in Z′ or equal to one of the L_f.
This proves the bound without requiring the L_f to be distinct or
indecomposable. The family lies in H(T).

## 2. The compact part

Take B=T₀/[Z] as a subcategory of R. The socle of W contains
the simple at a. If it did not, the map to a made of generators
of all radical maps in R would pass the W test. Lift to get a
radical deflation in T. Repeated substitution for each a-summand
of its source gives zero a-components by nilpotence of rad End(a).
Cancellation gives a deflation from T₀, a contradiction. Moreover

    {}^⊥(W|B) is compact

by [the converse using projectives in the hull](2026-12-29-025632-projectives-in-a-hull-and-unrestricted-deflation-presentations.md).
The same p works by projection onto the smaller generator.

Apply [the result over a compact perpendicular](2026-12-29-030646-one-extra-vertex-over-a-compact-perpendicular.md).
Write P₀ for its m=|T₀|−r projectives on B and L for the additional
complex. Both P₀ and add(P₀,L) are inflation-closed in D(W).
For P₀ alone use additivity of δ and the calculation in D₁, or
apply Hom(−,D₀[1]) to a triangle in D₀ with projective middle.
We claim

    H(U(P₀)) = B₀.                                                   (2)

One inclusion follows from support. For the other, take a surviving
vertex b of T₀ and the triangle U_b → Y_b → b[1] constructed in
§1 of the complex result. Its first two terms are in P₀. If
U_b is represented by A → C, the middle has a representative

    A ⊕ b → C

restricting to the given differential. Lift the map and add target
components z in Z for the required factorization into Z. Use
no Z summands in A,C. The resulting deflation d:A ⊕ b → C ⊕ z
is a lift of Y_b, so its first term K_d belongs to U(P₀), by the
minimal lift description. Its restriction to A is still a deflation
by the W test on U_b. Thus (d,pr_b) to C ⊕ z ⊕ b is a deflation
by row operations. Compose with projection onto C ⊕ z. The
composition axiom gives a deflation K_d → b. All surviving b are
therefore in the hull, and every hull contains Z. This proves (2).

## 3. Counting the enlargement

When B₀=T₀ use the one-object theorem as in the statement. Otherwise
B₀ has size at least n=|T|. By §1 and (2) the inflation-closed
U(add(P₀,L)) has size at most n and its hull contains B₀. The minimal
lift of L has the form (1) since it has positive δ and a does not
occur in degree zero. Apply
[extension within one hull](2026-12-27-203506-extending-a-family-and-extending-a-weight.md)
until the size is exactly n. This retains the first term of that
conflation and proves the theorem.

Write κ=max(ℵ₀,|k|) for residue field k and μ for the total
inflation count at size n. The number of T of size n admitting
such a T₀ is at most max(κ,μ). Indeed each output U has at most
κ indecomposable types in H(U)=Q(U). Each occurs via a conflation
with middle in U and first term also in U by inflation closure,
so it suffices to count maps between sums in U, using Hom-finiteness
and uniqueness of completion up to isomorphism. Thus there are at
most κ choices of T₀ for given U. With U and T₀ fixed, the possible
ends in (1) run over countably many isoclasses. Each extension group
has cardinal at most κ, so taking indecomposable summands of the
middles gives at most κ choices of a.

In particular at any n with μ≥κ a discrepancy with the deflation
side larger requires more than μ deflation inputs for which
**all** deflation-closed subfamilies of size n−1 have one-sided
hulls. There is always a subfamily of this size if n>r. Take any
simple in the socle of the sincere W. A deflation onto that vertex
from the remaining ones would be detected as impossible by this
simple, so the deletion is deflation-closed. The dual conclusions
hold with all directions reversed.
