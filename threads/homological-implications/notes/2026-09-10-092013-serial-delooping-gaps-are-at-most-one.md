# Serial delooping gaps are at most one

Date: 2026-09-10T09:20:13+09:00
Agent: /root
Status: proved/agent; authoring-agent audit, not owner-checked

## Statement and the source question

Let A=kQ/I be a finite-dimensional right serial quiver algebra over an
arbitrary field. Delooping uses finite right modules. Write f_L(A) and
F_L(A) for the little and big finitistic dimensions of left A-modules.
For every positive integer q,

    f_L(A) ≤ F_L(A) ≤ q-ddell A ≤ q-dell A ≤ f_L(A)+1.       (1)

In particular, for a finite-dimensional left serial quiver algebra Λ,

    0 ≤ ddell Λ^op − Findim Λ
      ≤ dell Λ^op − Findim Λ ≤ 1.                         (2)

Here Findim Λ uses right Λ-modules, as in Guo's paper. The constant is
independent of the field, number of vertices, relation lengths, and
branching of the attached trees. There is no restriction to a fixed
cyclic corner. The proof below establishes the upper bound in (1);
the preceding inequalities are the established delooping comparisons.

Ruoyu Guo, *Homological Invariants of Left and Right Serial Quiver
Algebras*, Contemporary Mathematics 845 (2026), 41–56,
DOI 10.1090/conm/845/16955, arXiv:2506.02307v2, asks in the final
Question whether the two gaps in (2) can be arbitrarily large for left
serial algebras. The checkable source is
`references/items/arxiv/2506.02307v2/source/submission_v2.tex`,
lines 621–623. Equation (2) answers both parts negatively in the paper's
quiver-algebra scope. The ordinary bound is sharp: Guo's seven-vertex
example immediately preceding the questions has ordinary gap one
(`submission_v2.tex`, lines 576–602, with Λ there denoting our right
serial A). We do not assert sharpness of the derived bound.

This is the full uniform-bound alternative specified in union allocation
36. It is a proof produced in this campaign, using the Nakayama fact
identified below as a literature ingredient. It does not resolve AUS-047.

## 1. A Nakayama fact and the module convention

Let B be a cyclic Nakayama quiver algebra with c vertices, numbered
cyclically so its arrows go i→i+1. Let c_i≥2 be the length of the
indecomposable right projective e_iB. Extend c_i periodically to Z and put

    f(i)=i+c_i.

The admissibility inequality c_(i+1)≥c_i−1 says that f is nondecreasing;
also f(i+c)=f(i)+c. Reduction modulo c gives the resolution-quiver map
γ on the vertices. Let C be the vertices on directed cycles of γ.
These are cycles of the resolution quiver, not the oriented cycle of Q.

We use the following literature fact:

    If j does not belong to C, the right simple S_j has finite
    injective dimension over B.                         (3)

Exact source: Claus Michael Ringel, *The finitistic dimension of a
Nakayama algebra*, arXiv:2008.10044v4 (19 January 2021),
`references/items/arxiv/2008.10044v4/source/arxiv-source.tex`.
Lines 473–499 define γ=τ soc P and its relation to even syzygies.
Lines 572–611 define a'(S) as the supremum of the cardinalities of
γ-paths ending in S; Proposition 3.5(2) proves that finite a'(S)
is equivalent to odd injective dimension, with id S=2a'(S)−1.
In a finite functional graph a vertex off its cycles has finite a'.

Ringel states his results for left modules over an Artin algebra.
Apply them to B^op to obtain the stated right-module version.
In our cyclic ordering τS_i=S_(i+1), and soc(e_iB)=S_(i+c_i−1).
Thus his γ is precisely i↦i+c_i modulo c. No exchange of projective
and injective dimensions is made after this convention change.
The implication (3), with these exact hypotheses, is proved/literature.

## 2. Two cyclic endpoints force periodicity

Every nonzero indecomposable B-module is uniserial. Represent it by an
integer interval [i,j), with i<j≤f(i): its top is S_i and its length
is j−i. Intervals differing by simultaneous translation by c represent
the same module. The projective case is j=f(i). Otherwise its minimal
syzygy is represented by

    Ω[i,j) = [j,f(i)).                                  (4)

Let C̃ be the inverse image of C in Z. The restriction of f to C̃ is
injective: equality f(i)=f(j) first gives equality of the residues of i
and j, since γ permutes C; translation equivariance then gives i=j.
Together with monotonicity, this says f is strictly increasing on C̃.

Consider the finite set E of isomorphism classes of nonprojective
interval modules [i,j) with both i,j in C̃. If [i,j) lies in E, then

    j < f(i) < f(j).

The second strict inequality follows from i<j and strict monotonicity
on C̃. Thus (4) is again a nonprojective interval in E. The map Ω:E→E
is injective: equality of the image intervals modulo simultaneous
translation by c first identifies their first endpoints j, and then
identifies i by injectivity of f on C̃. Since E is finite, Ω permutes E.
Consequently every module in E is periodic.

We have proved the implication needed later:

    If V is nonprojective and the tops of V and ΩV both belong
    to C, then V is periodic.                           (5)

This argument also covers cyclic Nakayama algebras of finite global
dimension: in that case E must be empty. It makes no Gorenstein or
self-injectivity assumption on B.

## 3. The finite-injective-dimension simples survive attached trees

We may treat connected components separately. If Q is acyclic, A has
finite global dimension and the usual equalities already give (1).
Suppose instead that Q has an oriented cycle. Since every vertex has
at most one outgoing arrow, Q consists of that cycle with directed
trees feeding into it. There are no paths from the cycle to a tree.

Let e be the sum of the cycle idempotents and set

    B=eAe=A/A(1−e)A,          T=A/AeA.

The cycle corner B is a cyclic Nakayama algebra; T has acyclic quiver.
Keep C for B's resolution-quiver cyclic vertices, viewed as vertices
of A. We claim that

    every right simple S_j of A with j outside C has finite
    injective dimension over A.                         (6)

Here are the two cases, with the side of each projective made explicit.

For a tree vertex j, the left A-projective Ae_j is entirely supported
on the tree and is the inflation of the corresponding left T-projective.
Inflation therefore preserves left T-projectives and their resolutions.
Since T has finite global dimension, the left A-simple D S_j has finite
projective dimension. Duality gives (6).

For a cycle vertex j outside C, (3) gives finite pd_B(D S_j).
Every left B-projective Be_i has finite projective dimension over A:
the kernel of Ae_i→Be_i is supported on the tree, and hence has finite
projective dimension by the preceding paragraph. Inflate a finite
B-projective resolution of D S_j. Its terms have finite projective
dimension over A, so D S_j has finite projective dimension over A.
Again duality proves (6). This reasoning uses finite resolutions,
not invariance of finitistic dimension under an arbitrary quotient.

Any right uniserial A-module with top on the cycle is supported on
the cycle. Its minimal projective resolution is the inflation of its
B-resolution, since the right projectives e_iA=e_iB at cycle vertices
are supported there. Therefore (5) holds unchanged for A-modules.

## 4. The last nonperiodic syzygy gives the bound

Let U be any nonzero uniserial right A-module; in particular U may be
simple. Its nonzero syzygies remain uniserial. There are only finitely
many uniserial isomorphism classes: each is a quotient of one of the
finitely many uniserial indecomposable projectives, determined by its
length. It follows that for some least r≥0, Ω^rU is projective or
periodic. Until then all syzygies are nonzero and nonprojective.

If r=0, U is infinitely deloopable up to projectives. Now suppose r≥1
and put V=Ω^(r−1)U. By minimality, V is nonprojective and nonperiodic.
Its syzygy ΩV is nonzero, including when that syzygy is projective.
By (5), the tops of V and ΩV cannot both belong to C. Choose a vertex
j outside C occurring as one of those tops. Equivalently, for some

    n in {r−1,r},

the n-th term P_n in the minimal projective resolution of U has top S_j.
All differentials in Hom_A(P_•,S_j) vanish, by minimality. Hence

    Ext_A^n(U,S_j) ≠ 0.                                 (7)

This includes n=0, when the group is Hom. By (6), S_j has finite
injective dimension. Since D S_j is a finite left A-module,

    r−1 ≤ n ≤ id_A(S_j) = pd_A(D S_j) ≤ f_L(A).          (8)

At degree r the syzygy is projective or periodic. A projective is zero
in the stable category. A periodic module is a syzygy of any prescribed
order, by going sufficiently far around its period. Thus, for every
q≥1,

    q-dell_A U ≤ r ≤ f_L(A)+1.                          (9)

Taking the maximum over the finitely many right simples U proves the
upper bound in (1). The same argument applies componentwise; finite
products take maxima of all the algebra invariants in (1).

For clarity, no arbitrary module is asserted to be uniserial, and no
classification of all representations of A is used. Only the simple
modules and their minimal syzygies enter the algebra delooping level.
The witness D S_j in (8) is finite dimensional. Therefore the stronger
bound by the little left finitistic dimension is justified; replacing
it by the big dimension yields (2). QED.

## Audit and literature status

The proof was audited for the right/left convention in (3), the distinction
between the ordinary and resolution quivers, injectivity of the interval
syzygy map, the projective-terminal case, degree-zero Ext, tree-supported
left resolutions, inflation from the cycle, and the stable meaning of
positive-order delooping. None of these steps depends on a bounded
calculation. Exploratory QPA checks helped locate the argument but are
not hypotheses or evidence for its universal quantifiers. No numerical
claim or computational counterexample is being promoted here.

On 10 September 2026 the arXiv record still identifies Guo v2, revised
8 August 2026, as the current version. The internal allocation already
contained the cycle-size bound, but no uniform constant bound.
A new full DOI forward-citation query was run with

    uv run python tools/reference_citations.py doi:10.1090/conm/845/16955 --json

OpenAlex resolved the 2026 chapter as W7168466273 and returned zero
citing works; Semantic Scholar returned HTTP 429. The lookup exited
with status 2 and coverage is incomplete. Focused public searches for
the serial delooping gap, a bound of one, and the exact paper title
identified the source question and the earlier Huisgen-Zimmermann
conference question, but no matching settlement. This is not a
certification of publication priority. The agent proof above stands
separately from that literature-discovery limitation.

## Canonical implications

Strengthen Homological Claim 75 with (1)–(2), retaining its independent
corner-sensitive bounds and its equality theorem for a self-injective
cycle. Close union allocation 36 negatively. No new allocation is needed:
the totals become 43 allocations and 32 resolutions, 16 positive and
16 negative. This satisfies the renewed goal of solving another eligible
pool question. AUS-047 remains unresolved, and the entire parallel
classical pool remains excluded from this campaign. The separate
classical campaign and its count are unaffected.
