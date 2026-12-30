# A full exact embedding cannot replace covering transport

Date: 2026-09-10T21:10:31+09:00
Agent: GPT-6
Status: proved/agent

## Obstruction and its precise scope

Over every field k there is an eight-dimensional split basic distributive
representation-infinite algebra B with the following properties.

1. B has a Galois covering with group Z containing a finite full convex
   subcategory C whose module category admits a k-linear fully faithful
   exact embedding of Kronecker representations. The embedding is explicit
   and works on arbitrary modules.
2. Every finite-dimensional B-module with endomorphism algebra k has
   dimension at most five.
3. There is no k-linear fully faithful exact functor mod kK_2 -> mod B.

Thus the finite embedding upstairs cannot in general be replaced by a
fully faithful exact Kronecker embedding downstairs. The example satisfies
the actual covering-construction hypotheses, rather than merely belonging
to the separate band case.

This does not prove that every proof without coverings is impossible.
Indeed, we give direct formulas downstairs for modules with a nonzero
square-zero endomorphism radical. The obstruction concerns preservation
of the whole endomorphism algebra by a full exact embedding.

All assertions below are proved algebraically. No computer calculation,
classification of indecomposables, or additional literature input is used.

## 1. The algebra is distributive

Take vertices 0,1,2,3, a loop alpha at 0, and arrows beta_i:0 -> i for
i=1,2,3. Let B be the path algebra modulo all paths of length two.
With compositions written from right to left, its relations are

    alpha^2=0,    beta_i alpha=0  (i=1,2,3).

Its basis consists of the four vertex idempotents and the four arrows,
so dim_k B=8 and J(B)^2=0. The corner e_0Be_0 is k[alpha]/(alpha^2),
whose subbimodules form the chain 0, k alpha, e_0Be_0. Each other corner
is zero or one-dimensional, so its subbimodules form a chain as well.
The [cornerwise criterion](2026-09-10-203756-non-distributivity-detected-cornerwise.md)
therefore proves that the ideal lattice of B is distributive.

## 2. Every finite-dimensional brick has dimension at most five

Write a B-module M as spaces M_0,M_1,M_2,M_3, a loop map A on M_0,
and maps B_i:M_0 -> M_i, satisfying A^2=0 and B_i A=0.

If A!=0, both M_0/im A and im A are nonzero. Choose a nonzero linear
map H:M_0/im A -> im A. Let f_0 be its composite with the quotient
M_0 -> M_0/im A and the inclusion im A -> M_0, and put f_i=0 for i>0.
Then A f_0=f_0 A=0 and B_i f_0=0, so f is an endomorphism of M.
It is nonzero and f^2=0. This is impossible if End_B(M)=k. Hence every
brick annihilates alpha. This argument allows arbitrary-dimensional M.

Now suppose M is finite-dimensional with End_B(M)=k. Put c=dim M_0 and
l_i=dim M_i. Since A=0, the only endomorphism equations are

    F_i B_i=B_i F_0  (i=1,2,3).

Their unknowns have total dimension c^2+sum_i l_i^2, and their target
space of equations has dimension c sum_i l_i. Therefore the kernel,
End_B(M), has dimension at least

    q=c^2+sum_i l_i^2-c sum_i l_i
     =sum_i (l_i-c/2)^2+c^2/4.

Thus q<=1 and c<=2. If c=0, sum_i l_i^2<=1 and dim M=1. If c=1,
q=1+sum_i l_i(l_i-1)<=1 forces every l_i to be 0 or 1, so dim M<=4.
If c=2, q=1+sum_i(l_i-1)^2<=1 forces l_1=l_2=l_3=1, so dim M=5.
This proves the bound. The count is an inequality between ordinary integer
dimensions, valid in every characteristic.

## 3. The required embedding does exist on a finite convex cover

Define R with vertices c_n and l_(i,n), for n in Z and i=1,2,3, and arrows

    alpha_n:c_n -> c_(n+1),
    beta_(i,n):c_n -> l_(i,n).

Impose all length-two paths as zero. Projection c_n -> 0 and l_(i,n) -> i,
with the corresponding arrow labels, gives a Galois covering pi:R -> B.
The group Z acts by shifting n. It acts freely and transitively on each
object fibre. The covering decompositions of morphism spaces can be checked
on identities and arrows, since all longer paths are zero: at each lifted
source or target there is exactly one lift of every incident downstairs
arrow. R is locally bounded.

Take the full subcategory C on c_0,c_1,l_(1,0),l_(2,0),l_(3,0).
Its only arrows are the four arrows from c_0 to the other four vertices.
It is the hereditary four-armed star, with underlying graph extended D_4.
It is convex: a directed path leaving these vertices cannot return, since
central indices only increase and the l_(i,n) are sinks.

For T=(V,W;a,b), define L(T) on C by putting V direct-sum W at c_0,
V at c_1, and W at the three other vertices. The four arrows are

    p_V,    p_W,    (a,1),    (b,1),

respectively, where (a,1)(v,w)=a(v)+w. A morphism from L(T) to L(T')
must have block-diagonal component (g,h) at c_0: the equations for p_V
and p_W force this and identify the first two leaf components with g,h.
The equations for (a,1) and (b,1) identify both remaining leaf components
with h and give

    h a=a' g,    h b=b' g.

These are precisely the Kronecker morphism equations. Conversely every
such (g,h) gives a morphism. Thus L is k-linear and fully faithful.
It is exact because exactness is checked vertexwise, where it uses only
V, W and their direct sum. This proof includes arbitrary dimensions.

## 4. Finite Kronecker bricks of unbounded dimension

For n>=1 let T_n have V=k^n, W=k^(n+1), and arrows

    a(v_1,...,v_n)=(v_1,...,v_n,0),
    b(v_1,...,v_n)=(0,v_1,...,v_n).

Then End_K(T_n)=k. To check this, write an endomorphism as (G,H).
The equations H a=a G and H b=b G say that column j of H is column j
of G followed by zero, while column j+1 of H is zero followed by column j
of G. For 2<=j<=n the overlap gives

    G_(1,j)=0,
    G_(r,j)=G_(r-1,j-1)  (2<=r<=n),
    G_(n,j-1)=0.

These force all off-diagonal entries of G to vanish and its diagonal
entries to agree; the equations then give the same scalar for H. The
case n=1 follows directly from its two columns.

If F:mod kK_2 -> mod B were k-linear fully faithful and exact, F(T_n)
would be a brick. If S_V,S_W are the source and target simples, the
short exact sequence

    0 -> S_W^(n+1) -> T_n -> S_V^n -> 0

would give

    dim F(T_n)=n dim F(S_V)+(n+1)dim F(S_W)>=2n+1,

since faithfulness makes both simple images nonzero. Already n=3 contradicts
the bound five from Section 2. Hence no such F exists.

## 5. The direct construction has a square-zero endomorphism radical

For any Kronecker representation T=(V,W;a,b), put Z=V direct-sum W and
define a B-module M(T) by

    M_0=Z direct-sum V,    M_i=W  (i=1,2,3),
    A(v,w,u)=(0,0,v),
    B_1(v,w,u)=w,
    B_2(v,w,u)=a(v)+w,
    B_3(v,w,u)=b(v)+w.

The relations hold directly. These are also the formulas obtained by
extending L(T) by zero to R and pushing down along pi: the two vertices
c_0,c_1 contribute to the same downstairs vertex 0.

Since im A is the final V summand, an endomorphism preserves that summand.
Writing its component at 0 in blocks, the loop equation forces its Z-to-Z
part to have first row (g,0), with the same g acting on the final V.
The equation for B_1 kills the remaining off-diagonal entry and makes
the Z-to-Z part diag(g,h). The equations for B_2,B_3 make all three leaf
components h and impose h a=a g and h b=b g. The Z-to-final-V block
is an arbitrary H:Z -> V and enters none of these equations.

Therefore, when End_K(T)=k,

    End_B(M(T)) = k id direct-sum Hom_k(V direct-sum W,V),

with the second summand a square-zero ideal. It is the Jacobson radical,
so M(T) is indecomposable. This calculation is valid for arbitrary
dimensions. For T_n, its total dimension is 6n+4, proving that B is
representation-infinite over every field. For a large Kronecker brick of
vertex dimensions kappa, M(T) has dimension kappa and nonzero square-zero
endomorphism radical. The covering fibre bound is exactly two here.

## Canonical implications

This is an agent proof, not owner-checked. It gives a durable obstruction
to one proposed simplification of the remaining covering case: a full exact
Kronecker embedding downstairs does not follow even when the covering has
an explicit full exact embedding on a finite convex subcategory. The
obstruction is catalogued separately because it rules out a reusable
replacement strategy, not merely an intermediate manipulation.

The direct formulas show the distinction precisely. Transport can preserve
indecomposability and the residue endomorphism algebra while introducing a
nonzero nilpotent ideal. Requiring full faithfulness would lose this example.
The note does not prove that all infinite-dimensional B-bricks are finite,
nor that no alternative argument can avoid coverings. It proves the stated
finite-brick bound and absence of a full exact embedding on finite modules.

The main theorem and the current construction remain unchanged. The example
uses no numerical experiment or computer algebra, so there is no computational
certificate or data output. Its presentation, modules, covering and linear
equations above are the complete algebraic witness. No manuscript or writing
state is edited, and no novelty is asserted.
