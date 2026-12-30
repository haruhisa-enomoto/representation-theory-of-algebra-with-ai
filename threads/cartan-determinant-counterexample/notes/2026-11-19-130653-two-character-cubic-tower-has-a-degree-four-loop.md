# The cubic two-character tower has a degree-four loop with no possible source

Date: 2026-11-19T13:06:53+09:00
Agent: /root (return calculation and obstruction), /root/transport (tower proposal)
Status: proved/agent, not independently audited or owner-checked.

To change the degree-four obstruction in the
[four-character construction](2026-11-19-130653-split-characters-and-the-surviving-degree-four-loop.md),
use two characters interchanged by the first x-step. Let k have
characteristic different from 2. Use layers 0 through 10, with
interval from i to j given by the degree j-i part of

    S = (k[t,g]/(g²-t⁸))[x;sigma]/(x³),
    |t|=|x|=1, |g|=4, sigma(t)=t, sigma(g)=-g.

Write Gamma for this algebra of intervals. Its point modules M_p have k
in every layer, t acting by 1, g by p in {1,-1}, x by 0. Extend by
J = (DM_+ tensor M_-) plus (DM_- tensor M_+), with J²=0.

Over k[t] the basis degrees of S are 0,1,2,4,5,6 from the six monomials
g^a x^b for a<2, b<3. Each such degree j contributes (11-j)(12-j)/2
dimensions to Gamma; the total is 230. The coefficient giving the sum
of inverse Cartan entries is

    [z^10] 1/((1-z)^2 H_S(z)) = [z^10] 1/((1+z^4)(1-z³)) = -1.

As each kernel summand adds the all-ones matrix, every extension is
472-dimensional with determinant -1. For example one may insert reciprocal
kernel elements in both x³ and g²-t⁸, constant along t. The x³g overlap
agrees since g has opposite characters at the ends of each summand.
The xg² overlap uses the zero x-actions, the t overlaps use transport,
and the g³ overlap lies outside the ten-step interval. Disjoint reductions
agree because J²=0 and the actions satisfy the quotient relations.
These examples implement the mixed construction; the obstruction below
applies to any square-zero cocycle with the given two summands.

## Resolving the point modules

Set e_(2a)=3a and e_(2a+1)=3a+1. The resolution of the infinite graded
right point module k[t] has one generator in bidegree (i,j) for i,j>=0,
in homological degree i+j, internal degree 4i+e_j and x-count e_j.
Horizontally the maps are left multiplication alternately by
sigma^(-e_j)(g-p t^4) and sigma^(-e_j)(g+p t^4). Vertically they
are left multiplication by x for odd j and x² for even positive j,
with the total-complex sign. The twist makes the unsigned squares
commute. Each horizontal row is exact above i=0 by the two factors of
g²-t⁸ and freeness over the degree-zero-in-x subalgebra. At horizontal
homology i=0 each row has k[t]-basis 1,x,x². The vertical maps alternate
multiplication by x and x², so only the required k[t] survives. Restrict
the resolution to internal degrees 0..10. This is an exact functor on
graded modules and takes a shifted free module to the projective at its
starting level, or zero if that level exceeds 10.

After tensoring with DM_q, vertical maps vanish. At fixed j the horizontal
row ends at i=floor((10-e_j)/4). Its two maps alternate a zero and an
isomorphism. The odd-i map is zero exactly if q=(-1)^(e_j) p. The rows
and their largest surviving index before taking homology are

    j       0  1  2  3  4  5  6  7
    e_j     0  1  3  4  6  7  9 10
    max i   2  2  1  1  1  0  0  0.

In the return model W_(n+1) is Tor_n. Diagonal return blocks have
q=-p and off-diagonal blocks have q=p. Thus W_1 is purely off-diagonal,
W_2 is purely diagonal, and (i,j)=(1,2) gives a diagonal W_4 generator:
the row ends at 1 and the odd map is zero. The largest generator degree
in the entire model is eight. The change from the four-character family
has indeed made the (2,1) degree-four class off-diagonal, but the (1,2)
class is diagonal.

For this latter class z the differential has degree three and is
decomposable. All possible words, W_1 W_2, W_2 W_1, and W_1³, are
off-diagonal. Hence dz=0. A pure power z^l with l>=2 could occur in a
generator differential only in source degree 4l+1 >=9. There is no
such generator. Killing the other vertex and every other generator
defines a dg surjection onto k[z], surjective on homology since z is
closed. The return bar identity gives unbounded Tor over the extension.
Thus this second construction has infinite global dimension for every
cocycle, independently of the auxiliary x-count used in the earlier
obstruction.
