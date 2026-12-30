# Three visits and one-point extensions of Nakayama algebras

Date: 2026-12-22T20:15:40+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

**Theorem.** Over every field, for a basic split Nakayama algebra B
and any indecomposable B-module D, the one-point extension B[D]
is brick-finite if it is E-finite. The same holds for coextensions.

Use the [one-vertex subspace calculation](2026-12-22-201126-a-subspace-at-one-vertex-of-a-nakayama-module.md) including
its notation (1)–(4) and transposition. We work over an algebraically
closed field. By that calculation it remains to prove finiteness for
bricks with some summand of height three in their restriction to B.
The long intervals go through vertex 0 twice or three times.
Write L for the sum of the multiplicity spaces at height two,
C≠0 for that at height three, and N for that at height one.
Write A_i for the descending a≥i flag and E_j for the ascending
e≤j flag on each of these spaces. The underlying space carrying
the subspace H of the brick is

    T ⊕ M ⊕ S,    T=L⊕C,    M=N⊕C,    S=L⊕C.

Here T consists of first visits of long intervals, S of last visits
and M of the other visits. We use the labels of the preceding note,
noting that C has only positions on a=0 or e=0, by (4) there.

## Equations on the three layers

From (3) of that note all maps have block form

        b_T    0    0          b_T = ( b  d ),    b_S = ( b  0 )
         u     g    0                ( 0  c )           ( f  c )
         p     v   b_S         g = g_N ⊕ c.

Here b,c,g_N preserve both flags on the respective spaces, p is
free, and

    u = ( u_L  u_C ),     v = ( v_L  d ).
        (  f    R  )         ( v_C  R )

R:C→C′ is arbitrary. The maps u_L,u_C,d preserve A, and v_L,v_C,f
preserve E. The *same* d,f,R occur in the indicated places.

As p is arbitrary, H projects onto T and misses S. By a choice
of p in a change of splitting, H is described by

    W ⊆ M,       x:T→M/W,       y:W→S,

using vectors (t,x̃t+w,yw) with x̃ a lift. The equations on a
map are exactly

    gW⊆W′,     ū=x′b_T−ḡ x,       v|_W=y′g|_W−b_S y.              (5)

The bar on u means reduction modulo W′ and that on g means the
induced map. The block p is then determined. For endomorphisms,
solutions with zero diagonal on the three layers are nilpotent
and must vanish in a brick. In particular, putting
α=min a and β=min e among both long heights gives

    W∩A_α N=0,         pr_N W + E_{β−1}N=N.                     (6)

Use a column to N or row from N alone, as in the height-two
calculation. Transpose so some triple has a=0. Then W is a graph

    W = { (z w,w) : w∈V },       V⊆C,       z:V→N.

If V=0, all d are allowed from the triples at a=0 to L.
Indeed in (5) with zero diagonal choose R to compensate the
C-component of x b_T in these columns, and u_C to compensate the
N-component. With W=0 there is no last condition. Hence L=0.
If all triples have a=0, x can now be removed by u_C and R,
so only a single triple with N=0 can occur. If there are also
triples with a>0 then β=0 and (6) already gave N=0. Again R
removes x and the two flags on C must give a single line.
These cases have finitely many bricks.

## Triples on opposite sides

Suppose C has both a positive a and a positive e. Then α=β=0
and z is onto. Set P to be the part with a=0, and J the part
with e=0. We can arrange

    V∩J=0                                                       (7)

or be in the preceding zero case. Indeed if V∩J≠0, every
functional on P killing the projection of ker z to P must be
zero. Otherwise take R with this functional in the P columns
and output a fixed nonzero vector of V∩J. Compensate its
columns in u_C by zR, so ū=0. In the rows into J, its
restriction to V factors through z and can be cancelled by v_C,
since e=0 there. This is a forbidden nilpotent. Thus ker z
projects onto P. On transposing, the new V is the annihilator
of ker z in C*, and the new J is the dual P-block, giving (7).

Assume V≠0 and (7). The projection of V to P is onto. Otherwise
a functional on P killing this projection, with output in V,
gives the same endomorphism, this time with R|_V=0. Hence there
is no triple at (0,0), and V is a graph over P. The change of
basis P→J is allowed by both flags, so take C=P⊕J and V=P.
Now z:P→N is an isomorphism. A nonzero vector of its kernel
would give a nonzero R from J into that kernel with ū=0 and
R|_V=0.

This gives a nonscalar endomorphism in (5). Take c the projection
onto J, b=g_N=d=0. On L columns the required ū only has a J
component, because ḡ projects onto J in M/W=N⊕J (identify by
(n,p,j)↦(n−zp,j)). Choose f:L→J to supply it, allowed since
e=0 there. The right side of the row equation now takes values
only in J, and v_L=0 works. To meet the remaining equations
note that the following data can be prescribed simultaneously:

* the N and J components of ū on C columns,
* the P and J components of v|_W.

Use R to J for the J column component. For the P row component
choose R from P to P. For the N column component on P compensate
by u_C there, which is unrestricted. On J columns choose R to P
using invertibility of z. Finally v_C into J is unrestricted and
supplies the required J row component using z. This proves the
assertion. Since both P and J are nonzero the supposed brick
cannot occur.

## All triples at a=0

It remains, after possible transposition, to take all triple
positions at a=0. If 0≠V⊊C, choose a nonzero R:C→V killing V.
Use u_C=zR and zero elsewhere to obtain an impossible nilpotent.
Thus V=C. For any triple row j, the space z(C) is in E_{e_j−1}N.
Otherwise a nonzero row v_C into that position killing E_{e_j−1}N
and nonzero on z(C) could be compensated by R=−v_C z and u_C=zR.
There is the same restriction for every double row j. In fact
any v_L into that row could be compensated by d=−v_L z in the
last equation, and then by u_C in the column equation, since
M/W=N via (n,w)↦n−zw. Thus by (6)

    N=E_{β−1} N.

In particular v_L=v_C=0 for all maps, and all e in N are below
all e in the long spaces.

We may restrict to N≠0. With N=0, equations (5) have independent
flag endomorphisms b,c. Choose d and R to meet the row equation,
with f=0. Thus L=0 and C must be a line, with y removable by R.

Here is the remaining problem for N≠0. Retain the two flags on N,
the two flags on L, the E flag on C and

    z:C→N,      x_i:L_i → N/(A_{a_i}N + z E_{e_i}C)             (8)

for each double position i. We claim z is injective and

    z E_{e_i}C ∩ A_{a_i}N = 0   for each occupied i.             (9)

The morphism equations are exactly preservation of z and the x_i
by (g_N,c,b), with the natural projections in each column.

Indeed the graph condition gives g_N z=z′ c. In (5), the L column
uses u_L−z′ f, with u_L and f precisely the two choices in the
denominator of (8). On the other hand d and R always solve the
row equation uniquely after b,c,f are set, since W projects
isomorphically to C and d is unrestricted. The remaining triple
column is then solved uniquely by u_C. In particular for a brick
the sum map from A_{a_i}N ⊕ E_{e_i}C must be injective with the
sign on the second term and z as above, or there would be a
nonzero nilpotent with b=c=g_N=0. Moreover a nonzero kernel of z
would allow a nonzero c with image there, taking a column from a
last flag position of C and using b=g_N=f=0. With N≠0 this
would not be scalar. This proves (8)–(9) and the asserted Hom
description on a fixed support.

Thus C gives a flag Z_j=z E_j C in N. Also β≥1. Each double
has a_i≥1 since an a_i=0 would give a zero column in (8)
and hence a summand. By (4) the doubles lie on a=1 or e=1, a
chain in the order (−a,e). Hence the columns in (8) amount to
one more flag, in the following precise sense. Write

    R_i=A_{a_i}N+Z_{e_i},      Q_i=R_i+Σ_{j≤i} im x_j

using arbitrary lifts. The R_i increase, as do the Q_i.
The sum of columns through i modulo R_i must be injective by
using a single b-column in (8) if it fails. On a fixed support,
linear maps on N preserving its two flags, Z and Q lift uniquely
to morphisms by solving each column for b. This is the column
test of the critical poset calculation. In particular this test
on bricks identifies isomorphisms and endomorphisms.

## The small flag lists

If all triple e's are one, then β=1 and N has only its A flag.
Every R_i contains zC. Take a projection of N onto zC preserving
the A flag, available by simultaneous splitting. With c=1 and
b=0 it satisfies (8). Thus a brick requires N=zC and L=0.
The one remaining flag yields just a single line.

If some triple e≥2, then n≤4: for n≥5 its interval would allow
a double at (2,2) by using the last two visits, contrary to (4).
Write a*,e* for the maximum indices on the whole support. If
a*=0 there are no doubles, hence just the E flag on N and the
Z flag, which split simultaneously. Otherwise a*+e*<n forces
n=4, a*=1, e*=2. If β=1 the flags on N have at most one step
from A and two each from Z and Q. These are subspace systems on
the disjoint chains of lengths 1,2,2, of finite type by Kleiner.
If β=2 there is only one possible double label (1,2). Both flags
of N have at most one proper step, as does Z. Together with one
possible Q this is the diagram of subspaces

    A_1 N ⊆ Q ⊇ zC,       Q ⊆ N ⊇ E_0 N.

Use Q=N if necessary. This has finite type, for instance by the
Dynkin diagram D₅, or by Kleiner on the four subspace positions.
All statements of finite type bound the bricks by the Hom
description above, with only finitely many supports.

This proves the theorem over algebraically closed fields.
The split algebra and the indecomposable interval stay split
and indecomposable over the algebraic closure. E-finiteness
ascends and brick-finiteness descends by
[Claim 10](../CLAIMS.md#10-endolength-and-scalar-extension).
Ordinary duality supplies the assertion on coextensions.
