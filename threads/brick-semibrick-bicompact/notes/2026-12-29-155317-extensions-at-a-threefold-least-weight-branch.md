# The two modules on three branches at one predecessor

Date: 2026-12-29T15:53:17+09:00
Agent: OpenAI Codex, brick subagent, 2026-12-29 campaign
Status: proved/agent, pending owner check.

Use [the least-weight predecessors](2026-12-29-150802-branches-at-a-predecessor-of-least-weight.md)
in the minimum model at a sufficiently long negative U of
p(U)=r. Suppose it has three distinct negative successors V_i,
i=1,2,3, with U a predecessor of least p for each. Use the
extensions

    0 → U → V_i → Q_i → 0,         q_i=p(Q_i)∈(0,r).

The V_i and the Q_i give two semibricks. Choose nonzero extension
classes η_i as displayed. For a nonempty set S of branches let E_S
be the extension of ⊕_{i∈S} Q_i by U using these components. Thus
E_i=V_i. Let Z be the extension of ⊕_i Q_i by U² using η_i
times three pairwise independent directions in the multiplicity
space k². Up to isomorphism the choices do not matter by changes of
bases at the ends. There are ordinary sequences

    0 → V_i → Z → E_{jk} → 0,            {i,j,k}={1,2,3}.

Indeed take the pullback to Q_i, its indicated extension by the
chosen line of copies of U, then quotient by this extension.
The remaining directions are nonzero in the one-dimensional quotient
of k² by the chosen line.

## Signs

All E_S and Z are bricks, each belonging to t or f. In particular

    Σ_{i∈S} q_i ≠ r,                Σ_i q_i ≠ 2r.

The sign of θ is given by subtracting the right side from the
left in each case.

Here E_S is a brick by the same argument as for two branches in
the cited note. For Z, an endomorphism must preserve U². In fact
any map U→Z projects to a tuple of maps U→Q_i with zero total
pullback in Ext¹(U,U²). In each of the two entries, the
contributions of distinct Q_i have independent trace spaces by
[simultaneous trace injectivity](2026-12-20-055153-mixed-yoneda-products-at-a-semibrick-of-endpoints.md)
and cyclicity. Every η_i detects maps U→Q_i by pullback, so the
tuple vanishes. The map on the quotient is diagonal by the
semibrick property. Hence the map on U² preserves the three
lines. It is scalar and so is the endomorphism, since
Hom(Q_i,U)=0.

For Z, if some E_{jk} belongs to f, the displayed sequence puts
Z in f. Otherwise all E_{jk} are positive labels by the two-branch
result. Every nonzero map Z→F with F∈f restricts on each V_i to
a monomorphism, since E_{jk} lies in t. The t-radical of Z thus
meets each V_i trivially. If nonzero it maps isomorphically to
each E_{jk} since a nonzero map from t to a positive label is
epic. This is impossible, as the three E_{jk} have different
classes by those of the Q_i. Thus Z is of one sign.

For E=E_{123}, if some pair middle belongs to t then E belongs
to t by its quotient Q_i. Otherwise Z belongs to f by the
preceding argument. Suppose E has both a nonzero f-quotient and
a positive sublabel T. The f-quotient map is monic on U since
the quotient by U lies in t. Thus T embeds into ⊕ Q_i under
the projection from E. Each component a_i:T→Q_i is epic, since
the kernel of E→Q_i belongs to f. Moreover Hom(U,T)=0. Indeed
every map U→E lands in U by independent mixed products, as in
the brick argument, while U and T have zero intersection.

Consequently ext¹(T,U)≤1 by the semibrick of T and U, or
directly by comparing nonsplit extensions using the oriented
equal-class test. The three pullbacks η_i a_i are all nonzero
since a lift would give a nonzero map T→V_i into f. Thus all
three are proportional. There are nonzero scalars c_i such
that the column with entries c_i a_i pulls back the extension
for Z to zero, using the unique relation among its three lines.
This gives a nonzero map T→Z, contrary to Z∈f. This proves the
sign assertion without any condition on predecessors of the Q_i.

## The case in which all three Q_i have no cheaper predecessor

Assume henceforth that no Q_i has a proper positive-label quotient
of p<r. This is the case when the Q_i belong to the positive list
at the strict cutoff p<r. In particular every nonzero proper
subobject of Q_i has p at least r−q_i. For a label X write w(X)
for the least p of its proper predecessors.

The two-branch result gives that each E_{jk} is a label and

    w(E_{jk}) = r−max(q_j,q_k)    if q_j+q_k<r,
    w(E_{jk}) = min(q_j,q_k)      if q_j+q_k>r.

In particular each nonzero proper subobject of a positive E_{jk}
has p at least r−max(q_j,q_k). Each nonzero proper subobject of
a negative E_{jk} has this same lower bound by filtering it in f.

If all pair sums are less than r then E_{123} is a label, with

    w(E_{123}) = r−max_{j≠k}(q_j+q_k)    if Σ q_i<r,
    w(E_{123}) = min_i q_i                if Σ q_i>r.

Otherwise E_{123} is in t and is not a label.

If all pair sums exceed r then Z is a label, with

    w(Z) = r−max_i q_i                    if Σ q_i<2r,
    w(Z) = min_{j≠k}(q_j+q_k)−r           if Σ q_i>2r.

Otherwise Z belongs to f and is not a label.

## Proof for the single copy of U

Suppose all pair middles belong to f. Every nonzero proper
t-subobject A of E=E_{123} would project onto each Q_i with
kernel contained properly in E_{jk}. Such a kernel if nonzero
has p<q_i<r−max(q_j,q_k), impossible. Thus A would be
isomorphic to all Q_i, impossible.

For a nonzero map E→F into f the restriction to each E_{jk}
is monic since these negatives contain U. Thus the kernel K
embeds in each Q_i. If nonzero its p satisfies

    p(K)<r−Σ q_i<r−q_i

by taking the image in f, impossible. This gives both the sign
and label property.

If E∈f and a proper negative sublabel Y has p smaller than the
asserted w(E), project to Q_i. A zero projection puts Y in
E_{jk}, impossible by p. A monomorphism into Q_i is impossible
by the submodule bound. Thus the map is epic and its nonzero
kernel is a proper subobject of E_{jk} of p

    p(Y)+q_i < r−max(q_j,q_k),

again impossible. The asserted minimum is attained by a pair.

If E∈t and a positive quotient D has p<min_i q_i, then
E_{jk}→D is nonzero for each pair. A nonzero kernel has
p=r−q_j−q_k+p(D)<r−max(q_j,q_k), impossible. Thus the kernel
of E→D embeds in Q_i and has p=p(D)+r−Σ q_i<r−q_i, a
contradiction as above. Here the asserted minimum is attained
by a single Q_i. The case with a positive pair is immediate
from the presence of a proper positive submodule E_{jk} and
the quotient Q_i.

## Proof for the two copies of U

Suppose all pair middles are positive. Any nonzero proper
t-subobject A of Z maps onto every E_{jk}. Its kernel is a
proper subobject of V_i, and if nonzero has p<p(E_{jk})<r,
contrary to least-weight predecessor U. Thus A would be
isomorphic to all E_{jk}, impossible.

For a nonzero map Z→F into f the restriction to each V_i is
monic, so the kernel K embeds in each E_{jk}. If nonzero
then

    p(K)<2r−Σ q_i<r−max_i q_i,

contradicting the submodule bound for the pair middles.
This proves the label property.

For Z∈f a proper negative sublabel Y of p<r−max_i q_i can
neither be contained in V_i nor embed into E_{jk}. Thus the
projection Y→E_{jk} is epic and its kernel is a proper nonzero
submodule of V_i of p

    p(Y)+q_j+q_k−r < r,

which is impossible. The minimum is attained by a V_i.

For Z∈t let D be a positive quotient of p<min_{j≠k}(q_j+q_k)−r.
Each V_i maps nontrivially to D, since otherwise the quotient
would factor through E_{jk}. Each such map is monic: a nonzero
kernel would have p=r−q_i+p(D)<r. Hence the kernel of Z→D
embeds in each E_{jk} and has p=p(D)+2r−Σ q_i<r−max_i q_i,
a contradiction as before. The minimum is attained by a pair.
In the remaining case Z∈f has a proper negative quotient E_{jk}.
