# A split-character tower removes all degree-two returns

Date: 2026-11-19T13:06:53+09:00
Agent: /root/transport
Status: proved/agent, not independently audited or owner-checked.

Take a field with a primitive fourth root w, for example F_5 with w=2.
Fix odd s>=3 and odd h with 1<=h<s, put N=4s+h, and work on vertices 0..N. In the
traversal-order convention the directed algebra Gamma has interval i,j
equal to S_(j-i), where

    D=k[t,g]/(g^4-t^(4s)),  S=D[x;sigma]/(x^2),
    deg(t)=deg(x)=1, deg(g)=s, sigma(t)=t, sigma(g)=w g.

Products use the graded algebra S, with x g = w g x. Its degree-d basis
is t^(d-as-b) g^a x^b for a=0..3, b=0..1, as+b<=d. Give the thin right
module M_p the character t=1,g=p,x=0 for p=+1 or -1. Take the reciprocal
kernel J=DM_+ tensor M_- plus DM_- tensor M_+. The Cartan matrix of
every extension is G+2*11^T, G the upper triangular Toeplitz matrix of
the graded dimensions. The sum of inverse entries is

   h_N=[z^N] 1/((1-z)^2 H_S(z))
      =[z^N] (1+z+...+z^(s-1))/((1-z^(4s))(1+z)) = -1.

Indeed the coefficient of (1+...+z^(s-1))/(1+z) at N is -1 since
s and N are odd, and its coefficient at h is zero since h<s is odd. Thus det C(A)=-1. At s=3, h=1 the interval dimensions at lengths
0..13 are 1,2,2,3,4,4,5,6,6,7,8,8,8,8; dim Gamma=406, dim A=798.

## The actual two classes

View words as paths with t,x stepping one vertex and g stepping s
vertices; subscript each letter by its starting vertex. For character
indices p,q distinct each copy of DM_p tensor M_q has a unit basis
u_ij in every Peirce position. For coefficients in the two components
choose any two vectors B,C in k² and replace the valid instances of the
relations x²=0 and g⁴=t^(4s) by the corresponding transported values
B_ij and C_ij, respectively (the second added to the t path). Retain
the t and xg commutations. Normal words plus the kernel form a basis.
Indeed reorder t,g,x, reduce g⁴ and x², and reduce products involving
u's by the character actions. Overlaps of commutations obey the scalar
commutation rule. For the x²g overlap, x²g=w² g x² and on the
reciprocal kernel right g equals minus left g. For xg⁴, w⁴=1 and x
annihilates the kernel. Triple x gives zero by the same actions. All
t overlaps commute by transport. An overlap g^5 would have step 5s>N.
Reducctions of a zero relation acting on u agree since both characters
satisfy all original relations. These are all critical overlaps (also
two relaxations on disjoint subwords multiply their corrections by zero).

Each single component B gives a nonzero class because shifting lifts of
the x arrows does not change x² when both character x-actions vanish.
For C, first normalize lifts of t so all variations vanish (or use that
one may vary t in the following calculation). If this extension split,
write lift corrections s_i on t_i and h_i on g_i. Commutation with t on
the deformed section forces h_i and h_(i+1) to differ by the boundary
from the variations s_i. Conjugating the section by 1 plus a *diagonal*
element of J changes t corrections by the arbitrary successive
differences of its vertex values, so we may set all s_i=0. Then all h_i
are one constant. Its effect on g⁴ is that constant times
p³+p²q+pq²+q³=0 for the distinct fourth roots. It cannot remove C.
B and C are independent by x-count: for J in x-degree 0 the cocycle
losses are respectively 2 and 0. Both coefficients may be taken
nonzero in both summands, giving a genuine mixed extension.

For B=(1,1), C=0 there is an optional finite-global-dimension ambient
algebra. Let T=S/(t-1), the radical-square-zero four-cycle. The algebra
T' of the same cycle with only the two length-two paths starting at the
odd vertices set to zero has kernel U spanned by the length-two paths
starting at the opposite even vertices; U²=0. Their left and right g
characters are precisely the reciprocal ±1 pair. T' has gldim <=2:
at a start with a surviving quadratic path, the radical of the
projective is next vertex's projective; at a start with a zero path
it is the next simple, already of pd 1. Identify S_d with the filtered
piece of T (degree weights 1,s on x,g) by t=1. Pull Gamma back along
M_(N+1)(T')->M_(N+1)(T). It gives the displayed B-extension with C=0.
The C-component is a genuine additional class arising from truncation.

## Exact relative Tor

Over S, a graded free resolution of M_p extended indefinitely as the
point module k[t] has one generator at each (i,j), i,j>=0, of degree
d_i+j, homological degree i+j and x-count j. Here

   d_(2a)=4sa,        d_(2a+1)=4sa+s.

Horizontal maps multiply on the left by sigma^(-j)(g-p t^s) for odd i,
or sigma^(-j)((g⁴-t^(4s))/(g-p t^s)) for even i>0; vertical maps
multiply by x with sign (-1)^i. The commutation determines the signs
in the total complex. The horizontal rows are exact above i=0 by the
matrix factorization over D and left D-freeness of S. At i=0 the row
homologies each have k[t]-basis represented by 1 and x; the vertical
maps send the first onto the second and kill the second. This proves
exactness with the indicated augmentation. Restrict the components of
the resolution to internal degrees 0..N, obtaining projective
P_(d_i+j) for each surviving generator (zero if its start exceeds N)
and a resolution of the actual thin Gamma-module.

After tensor with DM_q all vertical maps vanish. In row j the horizontal
maps specialize alternately f and its complementary factor at the
character q, with root p_j a fourth root rotated j times from p.
Thus f vanishes iff q=p_j and the complementary factor vanishes iff
q differs from p_j. Scalars that do not vanish are invertible.
The largest horizontal index in row j is 2 for 0<=j<=h, is 1 for
h<j<=3s+h, and is 0 for 3s+h<j<=N. In the first range the row
homology is H_0=k if q=p_j and H_2=k if q!=p_j (all others zero).
In the middle range both H_0 and H_1 are k iff q=p_j, otherwise zero.
In the last range H_0=k unconditionally. Add j to the horizontal index
to obtain the Tor degree. For our two characters, among even j,
p_j=p when j=0 mod 4 and p_j=-p when j=2 mod 4; odd j gives neither.

In particular W_1 (Tor_0 suspended) consists of the reciprocal
off-diagonal arrows, and W_2 is zero in every block. Diagonal W_3
has dimension two (classes at (i,j)=(2,0),(0,2)); the off-diagonal
Tor inputs swap p,q. The same mutual Ext² computation, by
HH²(Gamma,DM_p tensor M_q)=Ext²_right(M_p,M_q), proves the two
constructed classes span each component's extension space. All cocycles
can therefore be replaced up to isomorphism by the normalized classes
described above, and every insertion has x-count loss 0 or 2. When a
section is chosen by the ordered normal-word basis, taking the product
of two basis words contributes a kernel correction only when their
total x-count is 0 or 2: the C-correction is killed by an x factor,
and x² is itself annihilated by x.

## A higher closed loop remains

Use the minimal return dg algebra with generators W_(n+1)=Tor_n.
All linear reductions of the raw bar model can be done preserving
x-count, since both endpoints and Gamma are x-graded. A monomial of
word length l in the transferred differential arises from exactly
l-1 quadratic cocycle insertions: in transfer each insertion increases
word length by one, and the remaining linear homotopies, inclusions
and projections preserve length and x-count. Thus the x-count of its
source exceeds the sum of x-counts of its l letters by at most 2(l-1).

At either vertex take the diagonal W_4 class at (i,j)=(2,1) for p!=q,
with x-count one. In row j=1 the horizontal cap is two and q differs
from p_1, an imaginary fourth root. Its differential is zero, since W_2
vanishes and words of three W_1's have off-diagonal endpoints. To see
that all powers survive, project onto just this loop. A possible source
bounding its l-th power (l>=2) belongs to diagonal Tor_(4l), hence has
i+j=4l with i<=2. Its x-count is j>=4l-2, whereas the target has
x-count l. The required loss is at least 3l-2, which exceeds 2(l-1).
Projection onto the polynomial algebra on the loop is a dg map
surjective on homology. Finite global dimension is impossible for every
extension class throughout the family. It removes all degree-two loops
and arrows, but the finite interval creates a closed higher loop at each
return object.

More generally if the insertion loss is at most a, put
epsilon(v)=|v|-x-count(v)-a. Each length-l term v_1...v_l in dv then
satisfies epsilon(v)>=1+sum epsilon(v_i). Hence a closed diagonal
generator with maximal nonnegative epsilon freely generates a polynomial
quotient detectable on homology. Here epsilon=i-1 and the displayed
generator attains its maximum one.
