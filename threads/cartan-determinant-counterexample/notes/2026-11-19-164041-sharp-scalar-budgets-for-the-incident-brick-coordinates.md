# Allocating scalar traces to parallel brick tops and three right leaves

Date: 2026-11-19T16:40:41+09:00
Agent: /root/endomorphism
Status: proved/agent, without independent audit or owner check.

**Correction to the Euler calculation.** The [corrected sixth-leaf arithmetic](2026-11-19-202438-corrected-euler-determinants-for-the-ordered-five-site-profiles.md) supersedes the numerical values obtained here from the ordered six-type contraction, including any lower-order reductions of that matrix. The cyclic and bar comparisons use the original module data.

Use all directed edges among five distinct old components, each with one lower P. At edge e let p_e count parallel old upper P copies, and count each right-leaf copy in r_e. A rich edge has three distinct right labels and hence r_e≥3. If every directed old cycle contains a rich edge, the reverse arcs at each unordered pair cannot both be nonrich. Thus at least ten edges are rich and the right-leaf scalar budget is at least thirty.

After the diagonal pivots the old ordinary degree-five comparison has 10·4=40 paired first-decoration columns and twenty directed triangle columns. Its rows are exactly the old P and right-leaf scalar traces. A satellite introduces one triangle column and one reciprocal scalar row; retaining its indicated reciprocal row cancels its contribution to the old budget. This includes the fifty satellites in the asymmetric placement. Thus ∑(p_e+r_e)≤60 is necessary for surjectivity, and equality is necessary for an isomorphism. This calculation holds for distributions on the same fixed satellite graph with its original scalar rows; it makes no claim about redesigning those rows.

## Three incident P coordinates at every junction

Suppose p_{ij}+p_{jk}≥3 at every old junction (including two-cycles). The sharp lower bound is ∑p_e≥34, even if p_e=0 is allowed. One may truncate p_e to three. Set a_i=min_{k≠i}p_{ki}. Then p_{ij}≥max(3−a_i,a_j). Adding the two directions at an unordered pair gives

    p_ij+p_ji≥3+|a_i+a_j−3|.

Clamping a_i∈{0,1,2,3} to {1,2} weakly decreases each absolute-value term. For latters the sum of the terms counts pairs inside the two parts. Its minimum at sizes 2,3 is 4, giving 30+4=34. Equality is attained by choosing such a partition and setting p_ij=max(3−a_i,a_j). In particular even with zero right leaves on every poor arc, the two requirements cost at least 64 scalar rows.

## Blocking both designated cut obstructions at one junction per cycle

If it suffices that each cycle contain a junction with ≥3 incident P, reverse two-cycles already force ∑p≥30. This is compatible, sharply, with ∑r≥30: take the transitive rich orientation i<j, p=2,r=3 on rich and p=1,r=0 on poor, with each right label 4,5,6 used once on rich arcs. Every cycle contains a rich arc. The head of each rich arc is a junction of incident P count at least three, whichever subsequent arc is used.

Choose the pure second P components at each old site so that their projections to the three-dimensional source space, complementary to the sink second classes, are in linear general position. For example choose the point (1,t,t²) for each incidence with all t's distinct at that site, lifting it to a pure class. Choose also the pure right-leaf class c_l nonzero on each rich arc. At the head of a rich arc the pure P endpoint vectors of the incoming and outgoing edges then span the source space. This rules out a nonzero source-side second functional annihilating all those vectors. At the same head a third functional must annihilate c_l b_l for all three incoming right leaves in order to vanish on the pure right-leaf term. Those are the three basis third classes d_l. Thus every rich head precludes both of these local functional choices whenever the respective adjacent tests are imposed. In particular switching between these two annihilator tests does not produce a cycle: a walk satisfying either at each internal cut could have only strictly descending poor edges except possibly its last edge. Its length is at most five. This is a statement about these specified cutwise tests, not a proof that arbitrary mixed tensors are boundaries.

The 60-row scalar comparison is actually attainable for this allocation. Take the existing matching of the ten unoriented triangles to the ten edges, obtained from the 3-regular bipartite incidence graph. Use its two orientations to pivot one P of each direction on every pair. Choose the other mixed P component on each pair freely. The three mixed right-leaf outputs there have shapes u_l⊗q_l with q₄,q₅ independent and q₆=−q₄−q₅. These give three independent vectors, for example choose distinct first-coordinate choices e₁,e₂,e₁, respectively. The free P component completes them to a basis. The second P endpoint and pure right-leaf choices above are independent of the mixed components, and any entries of their pure degree-two terms on the already pivoted diagonal columns are immaterial. Each retained satellite scalar row can again use its own triangle pivot. Thus the homogeneous degree-five comparison alone does not obstruct this pattern.

With 6 left leaves on each rich arc and 10 on each poor arc the raw degree-six counts are also consistent: relative to the 1/1-P, 3/1-right, 6/11-left case, every pair gains one P trace with four first decorations, loses one right trace with three first decorations and loses one left trace with one first decoration. This dimension equality does not give invertibility of that comparison.

## An exact negative unit with the sharp multiplicities

Take rich arcs i<j, with p=2 and right labels 4,5,6 each once; take p=1 and no right leaf on arcs i>j. Use left multiplicities (2,2,2) on rich arcs and (3,3,4) on poor arcs. The following H,J give determinant −1:

    H=diag(1,2,2,0,3),
    J=[[2,2,1,2,0],[3,2,2,3,2],[1,0,2,2,3],[1,2,2,2,2],[1,3,2,0,2]].

Write F for the strict upper triangular ones, E=F+Fᵀ, I=I₅, R=3F, L=6F+10Fᵀ, and D=FL. In the six-coordinate contraction use the same K as for three right leaves; V has first block row (2I+F,0,0,F,F,F), diagonal J,H on its next two block rows, then just the left-leaf count matrices in the first column of its last three rows. Put

    T=−(I−4R+RH)⁻¹(D−2I−F−R),
    C=I−L+(5I−H)T,                       A=L−5T.

The inverse is integral since its argument is upper unitriangular. The full determinant equals det((I+J)C+3A). For the reduction introduce w as the sum of the right-leaf incidence matrices times the three leaf variables. Eliminate those three variables and z by their identity pivots and set t=w+(2I+F)x. In row/column order x,y,t the resulting matrix is

    [ I+2L,               3J,     −10I−H ]
    [ L,                  I+J,    −5I    ]
    [ 2RL+D−2I−F,         3RJ,     I−14R ].

Subtract three times the middle row from the first and three R times that middle row from the last. Then subtract R times the new first row from the last. Its only nonzero blocks are D−2I−F−R on x and I−4R+RH on t. Eliminate t=Tx. The remaining two block rows are (C,−3I) and (A,I+J), whose determinant is det((I+J)C+3A) by pivoting on −3I. This proof also shows that all left-label allocations with the same oriented totals L have the identical signed determinant.

For the witness the five-by-five matrix is

    [[ 14307, 14266, 13933, 10416,-12470],
     [-78373,-78115,-76308,-57011, 68020],
     [-27061,-26972,-26341,-19686, 23465],
     [-34591,-34468,-33664,-25163, 30008],
     [-37551,-37411,-36542,-27312, 32563]].

Its leading principal determinants are 14307, 477913, 3358596, −40250560, −1, with no swaps. The [fixed-matrix verifier](../../../experiments/cartan-determinant-counterexample/verify_asymmetric_leaf_determinant.py) checks both determinants. The candidate search is not needed to verify the arithmetic.
