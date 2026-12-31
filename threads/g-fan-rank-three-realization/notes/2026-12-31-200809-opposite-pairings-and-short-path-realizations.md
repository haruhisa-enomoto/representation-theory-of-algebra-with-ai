# Opposite multiplication tests and short paths for rank-three fans

Date: 2026-12-31T20:08:09+09:00
Agent: Codex /root/magnitude (constructing agent)
Status: proved/agent for the structural arguments, with the separate
exact incidence test linked below. No independent audit or owner check.

## 1. An obstruction coupling opposite orthants

Write A_{ij}=e_i A e_j, R_i=A_{ii}, m_i=rad R_i and D_i=R_i/m_i.
Use right projectives and compose paths from left to right. The
differential of the complex with positive part P_i and negative part
P_j is an element of A_{ij}. We start with arbitrary basic algebras.

Suppose that the ij corner in the (+,−) quadrant has exactly one
noncoordinate ray, e_i−e_j. Let k denote the other vertex, and suppose
the ik and kj cross blocks are both nonzero. Define a and b by the
extreme rays

    G=a e_i−e_k,         H=e_k−b e_j

adjacent to e_i and −e_j in their respective mixed corners. Put

    L = G is adjacent to −e_j in the full fan,
    R = H is adjacent to  e_i in the full fan.

Then **L implies a≤b, R implies b≤a, and if a=b then L and R agree.**
The two checks use different orthants. No elementary or split-field
hypothesis is needed.

For the proof, recall that the mixed extreme ray at e_i is represented
by the column of a minimal generating system of A_{ik} as left R_i
module. Indeed, in the two-term homotopy cokernel arbitrary changes on
the positive target already span every such column, proving presilting
and compatibility with P_i. The column has no redundant positive
summand, hence is indecomposable since its negative term is so. It
therefore gives the adjacent ray, by the coordinate-plane restriction
used in [Claim 7](2026-12-31-182332-coordinate-parallel-walls-and-gluing-two-active-branches.md).
The analogous argument applies to the other extreme by duality.
Consequently a=dim_{D_i} A_{ik}/m_i A_{ik}, and b is the right
D_j-dimension of A_{kj}/A_{kj}m_j.

Applying both extremes to X=A_{ij} shows that X is cyclic from each
side. Its left and right radicals agree. Indeed X m_j is a proper
left submodule and m_i X is a proper right submodule, so each lies
in the other by uniqueness of the respective maximal submodules.
Thus Q=X/m_i X=X/X m_j is one-dimensional on both sides. A generator
identifies D_i and D_j by their actions on Q. The multiplication pairing

    A_{ik}/m_i A_{ik}  ×  A_{kj}/A_{kj}m_j  →  Q

is therefore an a by b matrix over this common division ring in chosen
left and right bases. The edge L says precisely that multiplying the
chosen a generators of A_{ik} by a single element of A_{kj} covers
X^a. This follows from the cokernel for Hom(P_j[1],G[1]), the reverse
positive shift being automatic. Right Nakayama makes the condition
equivalent to rank a of the matrix. The opposite edge R tests rank b
of the same matrix by left Nakayama. This proves the assertion.

## 2. A construction with paths of length at most three

We now give an elementary algebra over **every** field. It simultaneously
specifies all orthants. In particular the construction allows overlap of
active cross blocks. The following finite alphabet specifies the desired
role of each ordered pair of distinct vertices. It is a prescription for
constructing a quiver and relations, not a claim that every algebra has
these forms.

| Letter | Primary path | Additional element |
| --- | --- | --- |
| 0 | none | none |
| s | arrow | none |
| p | product through the third vertex | none |
| l or L | arrow x | x′ from a loop on the left |
| r or R | arrow x | x′ from a loop on the right |

Uppercase means that x′ is also the product through the third vertex.
When taking the opposite interchange L with R and l with r. We allow
the construction when the following conditions hold.

* For a p at ij, the ordered pairs ik and kj carry arrows y,z. Normally
  take the primary path x=yz. If ik has r or kj has l, require both
  simultaneously and use the special rule below.
* For an L at ij the ik pair carries an arrow, and kj carries an arrow
  or a p with the ordinary rule. For R at ij the kj pair carries an
  arrow, and ik carries an arrow or an ordinary p.
* At each vertex with it as the single positive coordinate, and in the
  opposite algebra as well, order the other two vertices j,k so that
  the two outgoing letters form one of the rows in the table in §3.

Give each l or r its own loop t with tx=x′ or xt=x′ as indicated.
The exception is a p with r at ik and l at kj. Use **one** loop t
at k for both arrows, and take x=ytz, with yz=0. Each r and l
can occur in at most one such exception.

For L or R put x′ equal to the product of the primary paths at ik and
kj. If both are arrows, also introduce a fresh loop giving x′ on
the indicated side and identify the two expressions for x′. If one
is a p, the resulting path of length three already has the prescribed
loop. For L it is yvx, with y:i→k and v:k→i, so the loop is yv.
For R the description is opposite.

There is one optional modification, in the given algebra or its
opposite. At a row Ls or LL beginning at i, with first arrow x:i→j
and second y:i→k, suppose kj has an ordinary p, so x′=yvx as above.
Allow the extra path w=yvy. Add an independent loop r₀ at k and
impose yr₀=w.

Keep the primary paths, the specified paths giving additional elements
and both sides of each path identification, including the optional
modification if used. Keep their subpaths and the vertex idempotents.
Kill every other path. These are consistent relations. Each identified
pair consists of paths with no surviving proper extensions, so the
quotient of the monomial path space simply identifies the indicated
basis elements. For example a length-two alternative through the third
vertex producing x′ cannot be a subpath of a longer permitted path,
since such a subpath between distinct vertices would be an ordinary
p or a loop product for a lowercase letter. Every algebra so constructed
has radical fourth power zero.

## 3. The local templates

In the orthant with i positive write pqr for p e_i−q e_j−r e_k.
The following are names of rays, with P,J,K the three stalks.

    P=100    J=010    K=001    A=110    B=101    H=111
    C=120    D=102    E=210    F=201    T=211    U=221

Here a triple of letters denotes the cone that they span.

| ij,ik | Maximal cones |
| --- | --- |
| 00 | PJK |
| 0s | PJB JBK |
| 0l | PJB JBD JDK |
| 0r | PJF JFB JBK |
| ps | PAB JAB JBK |
| pR | PAF ABF JAB JBK |
| pl | PAB JAB JBD JDK |
| pr | PAF JAF JFB JBK |
| ss | PAB ABH AJH BKH JKH |
| Ls | PAB ABH ACH CJH BKH JKH |
| Rs | PEB EAB ABH AJH BKH JKH |
| LL | PAB ABH ACH CJH BDH DKH JKH |
| LR | PAF ABF ABH ACH CJH BKH JKH |
| sr | PAF AFT BFT BTU ATU BHU AJU JHU BKH JKH |

The optional modification replaces ABH and ACH by ABU, BHU, ACU,
CHU in the chosen row and leaves every other orthant unchanged.

All rows cover their orthant. For 00 through pl this follows by
subdivision from the coordinate triangle, taking B first in ps,
pR and pl. In pr insert B, then F on PB, then A on PJ. In ss one
can start with ps and subdivide JB at H, then subdivide AJ or PA
for L or R respectively, and likewise for the second branch.
For sr start with ss, insert F on PB, then T on AB and U on AH.
The optional modification also inserts U on AH. These descriptions are
geometric here and need not be realizable at intermediate stages.

## 4. Verification by two-term differentials

Use the homotopy formula from [the earlier grid construction](2026-12-31-182332-coordinate-parallel-walls-and-gluing-two-active-branches.md).
For a differential d and another e, Hom(d,e[1]) vanishes exactly when

    M d + e N

spans all arrays from the negative term of d to the positive term of
e. The matrices M,N vary independently over the corresponding diagonal
blocks. In particular a triangle in §3 is a silting cone once its three
rays have indecomposable representatives with the pairwise vanishings,
including self-pairs. All representatives below are minimal. Use

    A=x,   B=y,   H=[x y],   C=[x x′],   D=[y y′],
    E=[x x′]ᵗ,   F=[y y′]ᵗ.

Primary paths are denoted by x,y in branch order. The target or source
of each displayed complex is indecomposable. There is no redundant
summand on the other side. For H in particular neither primary arrow
factors through the other. This proves indecomposability.

First omit the optional modification. In a single branch the row
[x x′] generates the block on the right when the action is on the
left, and x generates it on the left. Thus C is compatible with J,
A with P, and A and C with one another. For example to give the two
columns from C to the target of A, the scalar and the loop on the
left supply x′ in the second and first columns respectively, and
changes on the negative side supply x in either. The transposed
calculation gives E for the right action. These computations also
give the self-pairs and the same statements for B,D,F. They settle
00 and the three one-branch cases.

In ps, x=yz. The primary differentials are compatible by the scalar
on the common target, and J is compatible with B because yZ spans X,
where X=A_{ij}, Y=A_{ik}, Z=A_{kj}. This gives ps. In pl the same
argument works since y generates Y on the left. The added D is
compatible with J since it contains the column y. In pR we have
x=yz and y′=xu for the primary path u:j→k. Thus A and B are
compatible, the possible missing y′ being supplied by xu. For A
and F the two x-entries are obtained by arbitrary scalars on x,
and the opposite direction obtains all of Y from the column [y y′]ᵗ.
Again J is compatible with B. In pr the column [y y′]ᵗ times Z
spans X² by the paths z and tz in the shared-loop construction
(yz=0, ytz=x). Thus J is compatible with F, and also with B by ytz=x.
A and F are compatible as in pR. This covers the indicated triangles.

For ss and the four uppercase variants, the primary arrows are x,y.
For a left expansion L there is an independent common-target radical
element sending x to x′ and killing y. For a right expansion R there
is a negative-side radical element sending x to x′. In either case
yZ spans kx′, and the analogous rules hold for the other branch
if expanded. These statements follow immediately from the permitted
paths. In particular when both branches have a left expansion the
loops are distinct even when both come from two-cycles.

Here are the pair checks for those rows.

* A and B are compatible. From A to the target of B the scalar
  gives the primary entry x and yZ gives x′ if present. Interchange
  branches for the reverse direction.
* J and K are compatible with H, since the two columns of H generate
  the cross blocks on the negative side using the paths through the
  other vertex. This also gives every vanishing with H as target.
  In the direction H to A, the entry x comes from the source changes,
  y from the common scalar, any x′ from the left loop or xR_j,
  and any y′ from the left loop or the path through x. The H to B
  argument interchanges the branches.
* With a left expansion, C is compatible with H. From H to C, all
  of X comes from C on the negative side, and Y is obtained by the
  scalar and the left loop or the path through x. The corresponding
  check for D is identical with branch labels exchanged.
* With a right expansion, E is compatible with B. From E to B the
  entries of its column span X. From B to E the two y entries are
  free by changes on the target, and any y′ entries by the independent
  left action, since the other branch is s or L. This also proves
  the required F compatibility upon exchanging the branch names.

The pairs involving P or a shifted stalk that have not already been
mentioned follow directly from the one-branch check or have a zero
array. This proves the rows with uppercase letters.

For sr, the two branches are X=kx and Y=ky+ky′ with y′=yt, and
there is no nonzero cross action between them. Use the additional
matrices with the vertical bar separating source vertices

    T = [ x | y′ ]       U = [ x  0 | y′ ]
        [ 0 | y  ]           [ 0  x | y  ].

For both, the final column forces the residue matrix on the target of
an endomorphism to be triangular with equal diagonal entries. There
is no redundant negative summand, so an idempotent can only be zero
or the identity. Indeed a projection with zero target modulo the
radical has zero target summand, hence would split off a redundant
negative summand. Thus both are indecomposable.

Here is a direct verification of the remaining sr pairs.
For any source d and target e let x_d,y_d,z_d denote the scalar
matrices of x,y,y′. Write x_e,y_e,z_e similarly. The three required
arrays are

    M x_d + x_e N,   M y_d + y_e Q,   M z_d + z_e Q + y_e Q′.      (1)

The matrices M,N,Q,Q′ are scalar and independent. For target U the
first array is unrestricted by N. For source A or J there is no
Y-column. For sources B,H,T,U, the single y_d column is nonzero,
so M y_d can be prescribed. The vectors z_e,y_e form a basis.
For B,H, use Q,Q′ for the third array then choose M y_d. For T,U
the vectors z_d,y_d are themselves independent, so prescribe both
columns of M. This gives every needed map into U. For target H
both x_e and y_e are units, so all three arrays are unrestricted.
For target B or F the X-array from H,T,U,A can be prescribed by M
since x_d has full column rank. For target B, Q,Q′ then finish
the calculation. For target F with source T the first column of M
has now been chosen. Prescribe the third array by Q,Q′ since
z_e,y_e form a basis and z_d is the first standard column, then
use the second column of M for the second array. For target A,
N handles the first array and y_d,z_d of F,T or U are independent.
For target T the possible sources are A,B,F,T,U. Modulo the first
target row, the X-array prescribes the second row of M on the
columns of x_d. If d has a Y-column, the second array in its first
row prescribes the first row of M on y_d. The second row of that
array fixes Q. The first row of the third array prescribes the first
row of M on z_d plus Q. For d=T,U the vectors y_d,z_d are independent.
For d=B,F the second row of M is unconstrained by x_d, so use Q
freely as needed. The last entry is free by Q′. The other pairs are
the one-branch tests or have zero arrays. In particular J is compatible
with H,U by their X-columns. This proves sr.

## 5. The extra path changes just one orthant

Work with the orientation of the modification. The extra w=yvy can
affect a cross block only in the two orthants using y:i→k. In the
orthant with k the only negative vertex, w is supplied independently
in every required homotopy array. Indeed the fresh loop r₀ gives
yr₀=w and the diagonal loop yv gives (yv)y=w. In this orthant yv
acts only on the block ending at row i. Both loops kill all other
relevant basis elements. Thus the same scalar matrix operations
giving the primary y-coordinate in the old test give arbitrary
w-coordinates without changing the old entries. The primary arrow y
cannot be obtained as a product, so its array came entirely from these
diagonal scalar operations. The old representatives therefore still
give the full piece, and stay indecomposable by reduction.

In the orthant with i the only positive vertex, the same loop now
acts simultaneously by

    (yv)x=x′,      (yv)y=w.

Here Y is s or L. If Y is L its independently generated y′ is still
present. For an ordered pair in the old cones, the new w entry can
be supplied by the fresh negative-side loop whenever the target
differential has a y entry. Otherwise the only issue is a source with
a y entry and a positive target lacking one. The possibilities among
the old pairs are B to P or A, and H to A or C. For B the common
loop supplies w independently since there is no x in the source.
For H to C both x entries are supplied independently by C. For H
to A the remaining two entries x′ and w are obtained only in the
combination (x′,w). Indeed xR_j=kx, xA_{jk} is zero or ky′ and
the common-target radical has precisely this tied action, together
with the independent y′ action if present. Hence Hom(H,A[1])
has dimension one, represented by (0,w). All other required pairs,
including the reverse, still vanish.

Take a nonsplit triangle A→U→H→A[1] for this class. Its middle
two-term complex has vector 221. Applying Hom to the triangle shows
that U is compatible with A,H and with their two common neighbors
B,C. In the only potentially nonzero terms the boundary maps from
the identity of A or H hit the chosen generator of Hom(H,A[1]).
Applying Hom once more gives Hom(U,U[1])=0. The object U is
indecomposable. Indeed its summands are compatible with A,H,B,C.
It cannot contain A or H, which are incompatible. Neither can it
contain B or C, because C to B has a missing primary x in the
second source column. Thus two distinct summands of U together
with A and B would give four distinct presilting summands in rank
three. A repeated single summand is ruled out by primitivity.
This realizes exactly the replacement in §3 and proves the assertion
about the optional path.

The same proof works in the opposite by two-term duality with degrees
reversed. All constructed triples are basic presilting with three
indecomposable summands and hence two-term silting. They cover every
orthant by the table, proving the full fan description.

## Finite application

The [incidence certificate](../../../results/g-fan-rank-three-realization/path-profiles.md)
matches 104 of the 178 previously undecided operations to the above
construction and excludes eight by §1. These statements count
operations from the September list. Failing a sufficient construction
does not exclude realization.
