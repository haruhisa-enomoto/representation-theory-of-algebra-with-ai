# Minimal incompatible cuts and the sink-deletion obstruction

Date: 2026-10-03T12:19:52+09:00
Agent: Codex (constructing agent)
Status: The lemmas and the symbolic calculation are proved/agent, not
independently audited or owner-checked. The finite-dimensional hereditary
converse remains unresolved. No novelty claim, enumeration, or computation.

## 1. Bounded task and minimality

Let k be any field, Q a finite acyclic quiver, and M a finite right kQ-module,
viewed as a representation with maps in the arrow direction. Set

    Sol(M)={U<=M : Hom(U,M/U)=0}.

The question is whether lattice existence forces Hom(U,M/V)=0 whenever
U<=V are solid. This attempt studies source/sink deletion for path algebras;
it does not claim a reduction of arbitrary hereditary species to split kQ.

Fix an incompatible solid pair U<V minimizing length(V/U) among such pairs
in this M. For every solid U<W<V, minimality gives both

    Hom(U,M/W)=0,   Hom(W,M/V)=0.                        (1)

These two vanishings do not imply Hom(U,M/V)=0. In particular, minimality
does not make incompatibility a defect of a cover. The existing A3 example
below has a unique incompatible pair with a solid intermediate term.

The outcome is a precise obstruction to the proposed induction: deleting a
sink controls one solid interval, but can destroy solidity of the lower
cut. Even if a least solid enlargement exists after deletion, the needed
Hom extension is blocked by an uncontrolled Ext^1 group.

## 2. The interval that sink deletion really preserves

Let s be a sink. Let Z be the subrepresentation of M supported at s with
Z_s=M_s, and write M^- for restriction to Q^-=Q without s.

Then Z is solid and restriction is an order isomorphism

    [Z,M] in Sol(M)  -->  Sol(M^-).                     (2)

Indeed, Z has no maps to M/Z. Submodules W containing Z correspond to
submodules W^- of M^-, and the target M/W has zero s-space. The arrow
conditions at s are then vacuous, giving

    Hom_Q(W,M/W)=Hom_{Q^-}(W^-,M^-/W^-).

More generally, if Z<=V, there is a natural isomorphism

    Hom_Q(U,M/V)=Hom_{Q^-}(U^-,M^-/V^-)                 (3)

for every U<=V, with no solidity assumption on U^-.

Consequently, if Sol(M) is a lattice then Sol(M^-) is a lattice. But (3)
does NOT permit induction on compatibility unless U^- is solid.

Dually, for a source r let R have zero r-space and full spaces elsewhere.
It is solid, and [0,R] in Sol(M) is the solid poset of the source-deleted
representation. Maps between cuts in this interval are computed there.
The source argument has the dual loss of solidity outside its interval.

For example, in a hypothetical counterexample with the least possible
number of vertices, no incompatible pair can satisfy Z<=U at any sink:
then both solid cuts lie in (2) and yield a smaller counterexample.
Dually its upper cut V must have nonzero space at every source.
These are necessary boundary conditions, not a contradiction.

## 3. The exact loss of solidity

Put D_U=direct-sum of U_i over arrows a:i->s, counting parallel arrows,
and let u:D_U->U_s be the sum of the incoming arrow maps of U.
For any U<=M, there is an exact sequence of k-vector spaces

    0 -> Hom_k(coker u,M_s/U_s)
      -> Hom_Q(U,M/U)
      -> Hom_{Q^-}(U^-,M^-/U^-)
      --B_U--> Hom_k(ker u,M_s/U_s).                   (4)

There is no assertion that B_U is surjective.

To define B_U, a map g on Q^- gives the map D_U->M_s/U_s obtained
by summing the induced incoming maps of M/U after g_i. Restrict this
map to ker u. A lift to a Q-map requires an s-component h satisfying

    h u = sum_a (M/U)_a g_i.

Such h exists exactly when this right side vanishes on ker u; choices
of h differ by Hom_k(coker u,M_s/U_s). This proves (4).

For solid U, B_U is injective. If U_s is proper in M_s, (4) also forces
u to be surjective. Nevertheless the deleted Hom space in (4) can be
nonzero: incoming-arrow relations can obstruct every deleted map from
lifting, thereby making U solid only before deletion.

The same sequence holds with M/V replacing M/U and the corresponding
quotient spaces at every vertex. If V_s=M_s its rightmost target
vanishes, recovering (3). This is the precise mechanism by which the
two solid cuts can have a nonzero cross-Hom after the sink obstruction
is removed.

## 4. Why the lattice in the smaller quiver is not enough

Assume Sol(M^-) is a lattice and put P=U^- for a solid U of M.
Let H(P) be the intrinsic meet, in Sol(M^-), of all its members
containing the actual submodule P. This is a finite nonempty family.

The join U join Z exists in Sol(M) if and only if

    P <= H(P) as actual submodules of M^-.             (5)

Indeed, upper bounds of U,Z correspond exactly under (2) to solid
submodules containing P. They have a least member exactly when their
intrinsic meet still contains P. If this holds the least member is H(P).

Thus lattice existence of Sol(M^-) does not provide a closure operation
on arbitrary submodules: its meet can discard P. Formula (5) is an
order-theoretic restatement of this specific missing join, not a solution
of the general converse. Under the additional hypothesis that Sol(M)
itself is a lattice, H(P) does contain P, by definition of that join.

There is a second, independent hole in the optimistic induction. Suppose
Z<=V, C=H(P) exists above P, and compatibility is already known for the
smaller representation. Since V^- is solid and contains P, C<=V^- and

    Hom(C,M^-/V^-)=0.

Set D=C/P and F=M^-/V^-. The exact sequence 0->P->C->D->0 yields

    Hom(P,F) -> Ext^1(D,F)                              (6)

injectively, because Hom(C,F)=0. A nonzero map in (3) is precisely a
nonextendable map P->F. Hereditaryness kills Ext^2, not this Ext^1.
Minimality in (1) controls only actual solid cuts of M; it supplies
neither solidity of P nor a vanishing for Ext^1(D,F).
If Z is not contained in V, even the favorable reduction (3) is
unavailable. No general treatment of that branch was obtained.

## 5. Existing A3 witness, now testing the induction steps

Reuse, rather than rediscover, the recorded module

    Q: 1->2->3,
    M=(ke,kx+ky,kz),  a(e)=x, b(x)=0, b(y)=z.

Write X=(ke,kx,0), U=(0,kx,0), Z=(0,0,kz),
V=X+Z, R=(0,kx+ky,kz). Then

    Sol(M)={0,U,Z,X,V,R,M}.                             (7)

For completeness, projection onto the two interval summands X and
Y=(0,ky,kz) forces any solid submodule to split across them. The map
Y->X sending y to x forces the X-socle whenever Y is present.
The remaining candidates are exactly (7) and K=U+Z. The map x->y
from K to M/K excludes K. Direct arrow checks show that the seven
members in (7) are solid.

The only incompatible nested pair in (7) is U<V:
Hom(U,M/V)=k. Its only solid intermediate term is X, and

    Hom(U,M/X)=0,   Hom(X,M/V)=0.

Hence it meets the minimality condition of Section 1 as strongly as
possible. The other proper nested pairs give Hom(U,Y)=0,
Hom(X,S_2)=Hom(Z,S_2)=0, and Hom(U,S_1)=Hom(Z,S_1)=0.
The endpoints are automatic. Here the respective quotients by X,V,R
are Y,S_2,S_1; Z is not contained in X.

Delete the sink 3. The smaller module is

    M^-=X direct-sum S_2,

the regular module for k(1->2). Its solid poset is the four-element
Boolean lattice

    {0, X, T=(0,kx+ky), M^-}.

This follows either from the hereditary regular-module result already
in the ledger or directly: full invariance and the map S_2->soc X
leave the extra candidate P=(0,kx), and P is not solid.

Here P=U^- lies in both X and T, but

    X intersect T=P,   X meet_{Sol(M^-)} T=0.

Thus P has two incomparable minimal solid upper bounds; H(P)=0 does
not contain P. The sink join fails exactly as in (5). Lifting X and T
back through (2) gives the already known competing upper bounds V,R.

The loss of solidity in (4) is also explicit. U_s=0,
D_U=ker u=kx, and M_s/U_s=kz. The deleted map P->M^-/P sends x
to the class of y. B_U sends it to x->z, so B_U is an isomorphism
between one-dimensional spaces. It was precisely b(y)=z that made
U solid before deletion.

Finally, even replacing P by the particular solid upper bound X
does not allow Hom extension: the identity P->S_2 cannot extend to
X->S_2, and its obstruction is

    Ext^1(X/P,S_2)=Ext^1(S_1,S_2)=k.

Thus rigidity of the deleted regular module does not kill the kind of
group in (6). This last calculation illustrates failure for a chosen
solid upper bound; X is NOT a least solid closure of P here.
It is not a counterexample to an additional closure theorem under
the unfulfilled hypothesis that Sol(M) is a lattice.

## 6. Stop condition and a genuinely different next route

The bounded source/sink attempt stops here. The successful interval
reduction (2) and exact sequence (4) do not produce the required
competing bounds for every minimal incompatible pair. Repeating sink
deletion without new control on the closure and extension steps would
repeat the same gap.

A different approach would retain the entire ambient module category
and use Auslander--Reiten duality/factorization on the nonzero class

    delta(f) in Ext^1(U,V/U),

rather than pass to a smaller quiver. The discriminating task would be
to determine whether a map detecting this class can give a trace or
cotrace that is already solid and separates candidate upper bounds.
This is an untried recommendation, with no claimed existence or
vanishing theorem. It is not the stopped categorical-detection or
tau-rigid programme.

The hereditary tube example remains a separate ambient-category
warning; none of its lattice assertions is transported to mod kQ.

## Evidence and canonical implications

All calculations above are elementary symbolic arguments over any field.
The source facts and example provenance are in
[the hereditary A3 note](2026-10-03-110524-hereditary-a3-obstruction-and-the-failed-cut-extension.md),
especially Sections 1--4, and
[the previous bounded attempt](2026-10-03-121114-solid-lattice-converse-and-the-ambient-submodule-obstacle.md).
No external result beyond the already recorded Hom criterion, finiteness
of Sol(M), and hereditary path-algebra facts is needed.

Update the ledger's current obstacle and link the next-route recommendation.
Do not promote a general converse, create a new catalog theorem for an
internal induction lemma, or change the statuses of Claims 37--39.
No new script, data/ output, independent audit, or broad search was run.

## Follow-up on the proposed AR route

[The requested bounded AR-duality attempt](2026-10-03-123238-ar-duality-lattice-attempt-and-research-assessment.md) explicitly uses
the lattice hypothesis, records the unresolved kernel-preservation step,
and stops this converse route. Its final section assesses the positive
results and recommends one separate stability-realization question.
