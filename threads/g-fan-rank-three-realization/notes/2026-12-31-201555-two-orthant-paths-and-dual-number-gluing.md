# Extending a path across two orthants and gluing over dual numbers

Date: 2026-12-31T20:15:55+09:00
Agent: Codex /root/magnitude (constructing agent)
Status: proved/agent. No independent audit or owner check.

Use the letters, differential convention and ray notation of the
[short-path construction](2026-12-31-200809-opposite-pairings-and-short-path-realizations.md).
The two results here address overlaps between active branches.

## 1. One length-four path

Start with that construction without the optional extra path, using
only the letters 0,s,p,L,R. Suppose the ij letter is p, the ik letter R,
the kj letter s or L, and the jk letter s or R. This statement may
also be applied in the opposite. Call the three arrows

    y:i→k,    z:k→j,    u:j→k.

Thus x=yz is the primary path at ij, and y′=yzu is the additional
element at ik. Keep the longer path

    x′=yzuz

and its subpath z″=zuz. Add a new loop t at k and identify yt=y′,
tz=z″, ytz=x′. As before, all other paths not required by the old
construction, these paths and their subpaths are killed. These
identifications are consistent. The only surviving extensions of the
two shorter identifications are exactly the third one. Their former
expressions have no other surviving extensions. In particular the
new length-two and length-three subpaths of yzuz which were present
before are yz, yzu and zu. The latter diagonal path can still act on
other branches as before. None of the old loop identifications involved
these three paths. There is a new diagonal path uz if it was absent,
but its action outside the displayed words is unchanged. The only
extra off-diagonal basis vectors are x′ and z″.

The new ij block has a mixed chain with noncoordinate rays 11 and 21,
both disappearing in the quotient through k. Denote this letter by v
and its opposite by u in the **following table**, independently of the
arrow name used above. The two changed orthants are as follows.

| Letters | Maximal cones |
| --- | --- |
| vR | PEF AEF ABF JAB JBK |
| us | PAB ABC BCJ JBK |
| uR | PAF ABF ABC BCJ JBK |

The first row applies at i positive, the other two at j negative after
taking the opposite. The table is obtained geometrically in the first
row by subdividing PA of pR at E. In the second or third row subdivide
AJ of ps or pR at C. Here ps and pR refer to the old table.

At i positive the cross blocks have bases (x,x′) and (y,y′), with
right actions x·uz=x′ and y·t=y′. Moreover

    yz=x,    yz″=y′z=x′,    xu=y′.

Use A=x, B=y, E=(x,x′)ᵗ, F=(y,y′)ᵗ. The two columns are compatible
with each other since each spans its own block by target scalars. For
A to F the scalar rows give both x entries and the products of F with
z and z″ give (x,x′)ᵗ and (x′,0)ᵗ, completing both x′ entries.
The opposite test uses the two rows of F. The A,B pair works because
yZ spans both x entries and xu supplies y′. The same yZ calculation
gives J,B. All remaining tests are single-branch tests.

At j negative reverse the paths. The first block has basis x,x′,
now with left action. The second has z,z″ and possibly z′ from
the old L on kj. In this orientation z′ is from the right action
and is also obtained from x by composition. The left loop uz supplies
x′ and z″ simultaneously. The second block multiplied by the other
primary paths has z followed by the reversals of y,y′ yielding x,x′.
This gives J,B and every test from A or C to B. In reverse, the
common target supplies z and z″ while z′, if needed, is supplied by
composition through x. When z′ occurs take F=(z,z′)ᵗ. It is adjacent
to A since the left action on x spans the first block and the two
entries of F span the second under the left action. For the second
branch alone the additional z″ has independent left and right actions
by the old diagonal path and the new loop t. Its homotopy array is
therefore filled by the same two scalar operations as the z array.
The remaining checks are the single-branch tests. The matrices used
are indecomposable by the minimality of the indicated rows or columns.

At k positive the new z″-array is obtained independently by the left
loop t and the right path uz. These change only the primary z entry
in the relevant row or column, so the old scalar operations suffice.
At k negative t acts on y just as the existing right path zu did on
that one entry. The old tests remain surjective. In all other orthants
no new surviving composite has output in the cross block. Old complexes
away from the two changed pieces remain indecomposable upon lifting
since reduction gives the old complexes and no nonzero minimal summand
can disappear. Equivalently, first add t to the old algebra acting on
y as yt=y′ and killing all other arrows, then obtain it as a quotient
of the new algebra by killing x′,z″ and any additional diagonal path.
For this quotient the old displayed representatives stay indecomposable
by their explicit row and column descriptions. The table gives the
full fan as in the earlier construction.

## 2. Gluing two arbitrary chains at a matching extreme

Take along i→k and k→j arbitrary complete nonsingular rank-two
sign-coherent fans with only the indicated mixed quadrants subdivided.
Suppose the ik chain starts at e_i with a e_i−e_k and the kj chain
ends at −e_j with e_k−a e_j, with the same positive integer a.
Assume a=1 or 2. There exists an elementary algebra over any field
having these corner chains and exactly one additional noncoordinate
ray A=e_i−e_j. In the orthant with i alone positive, cone every
ik chain segment **except its first** to −e_j. Complete the piece
with

    cone(e_i,A,a e_i−e_k),      cone(A,−e_j,a e_i−e_k).

Use the opposite rule at j alone negative, and the usual single-chain
or coordinate pieces in the other orthants. One can add a disjoint
reverse ij chain by Claim 4.

Indeed the rank-two realization theorem and the sign decomposition
cited in [Claim 4](2026-09-09-210722-gluing-and-half-fan-rotation.md)
give elementary triangular algebras for the two quadrants. Write
Y=A_{ik}, Z=A_{kj} and S,T for the two local diagonal rings at k,
before gluing. Put

    V=Y/m_iY,    W=Z/Zm_j.

The dimensions of both spaces are a by the extreme-ray calculation.
Each has one-dimensional top on the remaining side. Indeed the
mixed chain includes the primitive ray (1,−1) by the rank-two
subdivision theorem. For its one-entry differential the homotopy
cokernel modulo both endpoint radicals is the double top modulo
the span of a single vector, and has to vanish.

For a=1 the action images on V,W are k. For a=2 both are the dual
numbers E=k[t]/(t²), after choosing a top generator and a nonzero
radical vector. Indeed the radical acts by strictly triangular
matrices and it acts nontrivially. In both cases the two modules
are regular on their respective sides over the common image E.
Replace S,T by S×_E T. It is local with residue k, and both projections
are onto. The old rank-two pieces remain unchanged since the additional
diagonal kernels act trivially there. Use the evaluation

    Y⊗_{S×_E T} Z → V⊗_E W → k

given by multiplication and the Frobenius functional on E. The latter
is the coefficient of t for the dual numbers. This is perfect on V,W.
Use it as the product into X=A_{ij}=k with scalar endpoint actions.
All other off-diagonal blocks vanish. This upper triangular algebra is
associative precisely by the balance and bimodule identities.

It remains to prove that J=−e_j is compatible with every mixed ray in
the ik chain. Let its minimal differential have p rows and q columns
of entries in Y. Those rows, viewed in V^q, are linearly independent.
Here is a proof of the point where minimality alone would be insufficient.
Presilting gives surjectivity of M d+d N onto all Y-arrays. Reduce
the entries modulo m_i Y. Every row relation among the reduced rows
would, after a scalar row change, give a zero last row. The last row
of the reduced homotopy array would then come entirely from M d, so
the other rows span V^q. The original rows then generate Y^q as a
left R_i-module by Nakayama, and the last can be eliminated entirely.
This contradicts indecomposability of the mixed ray. Thus the rows
are independent. Perfect pairing makes the map Z^q→X^p onto, proving
the desired compatibility. The pure negative endpoint has automatic
compatibility. The first mixed column itself has all a top generators,
so it is compatible with A by the same surjectivity in one direction
and generation of Y over R_i in the other. The A,J and A,e_i pairs
are immediate. The opposite proof gives the other mixed piece.
These cones cover their orthants, proving the description.

The proof works more generally whenever the two actions on V and W
admit a common local cover surjecting onto S and T under which the
pairing is balanced and perfect. The restriction a≤2 above ensures
this without any additional choice of the two rank-two realizations.

## 3. Keeping a quotient of one branch

The preceding construction admits the following variants with more
than one composite block. Start with direct bimodules on ordered
pairs of vertices. Use s for k and l or r for the natural column
module of length two on the left or the corresponding row module
on the right. Use m for the natural column module of length three
over the scalar-plus-strictly-lower-triangular algebra of
[Claim 7](2026-12-31-182332-coordinate-parallel-walls-and-gluing-two-active-branches.md),
and n for its opposite. The other endpoint acts by scalars in
each of these definitions. The lowercase letters have no products
into them. Also allow a direct triangular rank-two realization
labelled b or c, with mixed rays 11,12,21 or 11,21,32 respectively,
and d for the opposite of c. Here 32 denotes (3,−2) in the
rank-two coordinates. These last three types will appear only
alone or in the gluing of §2.

Use only products of two direct blocks, landing in composite blocks.
Choose at most one of the following rules per ordered pair ij.

* A p as in §2, using a perfect pairing of equal top dimensions one
  or two for the two direct factors.
* A u from the direct factors Y of type l or m at ik and Z of type
  s or r at kj. Use X of length two at ij, with Y projecting to X
  on the first two coordinates. In Y·Z take that projection times
  the first coordinate of Z. The X action on the left is induced by
  the Y action. On the right use scalars. Let v denote the opposite
  construction.

At each vertex glue the diagonal rings of the incident direct blocks
over k, except that each pair of actions in a p with a=2 is glued
over the common dual numbers as in §2. At a given middle vertex the
two possible directed products use disjoint pairs of incident actions.
Each required projection remains onto, including for the new composite
modules. The u product is balanced since the middle acts by scalars,
and both endpoint actions respect it. All triple products of cross
blocks are zero in both associations, so these rules define an
associative algebra. Only the prescribed pair of arrows can contribute
a nonzero internal action in a sign orthant where the target composite
is active.

Use this construction when each orthant is one of the following,
after branch ordering and, if necessary, passing to the opposite.

* A zero or single-direct-block piece, with the other signed coordinate
  coned to its chain.
* A p with either direct factor in the orientation of §2. The other
  direct factor is exactly the internal block supplying the perfect
  pairing. Use the cones of §2.
* A pair of direct blocks with letters ss or sr, giving the old
  independent pieces in §3 of the short-path construction.
* The following rows, where G denotes 103.

| Letters | Maximal cones |
| --- | --- |
| ul | PAB ABC BCH CJH BDH DJH DJK |
| um | PAB ABC BCH CJH BDH DJH DJG GJK |
| vs | PEB EAB JAB JBK |
| vl | PEB EAB JAB JBD JDK |

In the u rows write X=span(x₁,x₂) and Y=span(y₁,y₂,…) in their
natural bases. The first-coordinate product gives y₁z=x₁ and y₂z=x₂
for the first vector z of the internal block, with all other basis
products zero. Use A=x₁, B=y₁, C=[x₁ x₂], D=[y₁ y₂], and G the
full row for m. Now take

    H=[x₂ y₁].

This row is minimal because y₁ gives only x₁ by composition, and
there is no product into Y. For all these matrices with one positive
target the absence of a redundant source summand proves
indecomposability. The following checks give the full table.

* H generates the entire X block by source changes. Thus J,H and
  C to H work. H to C and the self-pair of H also work, since y₁
  generates Y by the left action.
* For A or C to B the entry x₁ comes freely from y₁z. For C, the
  x₂ entries then come from the strict lower entry and scalar on
  X respectively. In reverse y₁ generates Y by the left action.
* From H to B the x₂ coefficient is set by the common scalar and
  x₁ by y₁z. The y₁ coefficient can be chosen independently by a
  source change and every lower entry by the strictly lower entries.
  From H to D one can obtain X freely from D by composition.
* From B or D to H the Y columns are filled by the left action on
  y₁ or on y₁,y₂ and independent multiples of y₁ from the target
  differential. For D this uses the scalar on y₂ and the independent
  strictly lower entries. The same argument works for the third row
  coordinate when Y has length three.
* J is compatible with D and G since their columns generate X by
  composition. The other tests are the one-branch checks.

In the v rows X has its length-two right action, Y is left cyclic
of length one or two, and y₁ times the internal block spans X.
Use E=[x₁ x₂]ᵗ. The A,B and J,B tests follow directly from that
span and left cyclicity. E and B are compatible since the entries
of E span X and y₁ generates Y by the left action, independently
in each row. D, when present, is compatible with J since it includes
y₁. The other tests are again one-branch checks. These tables cover
the orthants. For ul start with ps, subdivide AJ at C and BK at D,
and then subdivide BJ at H. For um also subdivide DK at G.
For vs and vl subdivide PA of ps and pl respectively at E.
This proves the construction, including cases with a directed cycle
among the direct blocks.
