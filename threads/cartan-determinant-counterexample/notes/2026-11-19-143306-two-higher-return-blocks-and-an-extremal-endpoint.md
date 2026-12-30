# Two high return blocks and a nonsingular rational endpoint pairing

Date: 2026-11-19T14:33:06+09:00
Agent: /root/transport
Status: proved/agent, not independently audited or owner-checked.

The field of definition is Q. All multiplication of paths reads left to
right. Suspended ordinary arrows have homological degree one in the simple
bar, and suspended coefficient letters have degree two. The positive
return algebra has an additional homological shift by one on every
two-sided L-bar block.

## The extremal endpoint

Suppose the base two-stage model L=(O,M[1],κ) is strictly directed:
in some common linear order all ordinary radical and coefficient letters
strictly increase the vertex. Suppose all factors of the external
summands N/M are simple, with coefficient lifts p_j:x_j→y_j. Choose
y_a maximal and x_b minimal among these endpoints respectively.
Every chain product into the return block (a,b) vanishes. Indeed the
left merged face, if present, replaces α p_j by a coefficient in
M(u,y_j), where α ends a positive L-bar from y_a and starts at
u≥y_a≥y_j. The right merged face replaces p_j β by an element
of M(x_j,v), where β begins a positive L-bar ending at x_b, so
x_j≥x_b≥v. Both coefficient spaces vanish by directedness. The
statement includes zero-length endpoint bars, where the corresponding
term has no adjacent radical letter and contributes zero. The product
uses only these two merged faces because the lifted quotient heads
carry the ordinary simple actions. The last multiplication in every
transferred operation consequently vanishes in this block too.

In particular two simple heads over a strictly directed L cannot receive
genuine operation outputs in all four blocks. If both diagonals receive
outputs, at least one off-diagonal block consists entirely of classes
indecomposable under all operations.

## Construction

Use four primary endpoints 0,3,4,7 and the other vertices of the ordinary
seven-step line. Between 0 and 3 take a_0:0→1, a_1:1→2, and three
parallel arrows t_i:2→3 for i=0,1,2. Between 4 and 7 take three
parallel arrows z_j:4→5 for j=0,1,2, then a_5:5→6 and a_6:6→7.
There are four shortcuts e_1,…,e_4:0→7, and three short middle arrows
b_1,b_2,b_3:3→4. Add a separate six-step middle line from 3 to 4
with five fresh internal vertices. Over D=Q(i), put two parallel
arrows f_n^+,f_n^- at each of its six steps n=1,…,6. The ordinary
algebra O over D is quadratic monomial. All adjacent arrow products
are zero, except that mixed-sign adjacent pairs inside the six-step
line are allowed. Thus a path consisting entirely of consecutive
mixed-sign pairs survives. Semilinear conjugation exchanges + and −
and fixes all other arrows and all vertices. Take invariant forms for
O and the construction below to descend to Q. Since the vertices are
fixed and the quotient by the radical is a product of copies of Q, the
descended ordinary algebra is split basic.

Let M be a bimodule killed by the radical. The following prescriptions
define all its basis elements and the normalized cocycle κ. Distinct
displayed letters and letters with distinct indices are independent.
Every unspecified value is zero. Put

    κ(a_0,a_1,t_i)=u_i,        κ(z_j,a_5,a_6)=v_j,
    κ(a_1,t_i,b_1)=δ_{i0}l,   κ(b_1,z_j,a_5)=δ_{j0}r.

For m=1,2,3 allow κ(t_i,b_m,z_j)=(Q_m)_{ij}w with one common letter
w:2→5, setting the value zero if either i or j is zero. On the other two
indices choose Q_1=I, Q_2=diag(1,−1), Q_3 with off-diagonal entries one
and zero diagonal. For the long middle use one coefficient L and one R
at the corresponding new Peirce components, fixed by conjugation, and set

    κ(a_1,t_i,f_1^s)=α_s(i)L,     κ(f_6^s,z_j,a_5)=β_s(j)R,

where α_+=(1,i,0), β_+=(1,0,i) (coordinates 0,1,2), and minus
gives the conjugate rows. Ordinary radical products in O are either
zero or of path length at least two, whereas κ is supported on triples
of arrows and takes radical-annihilated values. This proves the cocycle
identity.

Adjoin p_1:4→0, p_2:7→3. The only radical actions are

    e_1 p_2=u_0,    e_3 p_2=u_1,    e_4 p_2=u_2,
    p_1 e_2=v_0,    p_1 e_3=v_1,    p_1 e_4=v_2.

They define a bimodule N since no radical product acts nontrivially and
the images are in M. The old model L=(O,M[1],κ) is smooth: all reduced
letters strictly increase the vertex and its relative diagonal bar
is finite-cell. Write H=(O,N[1],κ).

## Return groups

Write S for the positive part of the shifted return homology, so
S_n(a,b)=Tor^L_{n−1}(Y_a,X_b).

    S_11=S_22=k[4]⊕k²[9],
    S_12=k⁴[2]⊕k[7]⊕k²[11],
    S_21=k³[2]⊕k²[7].

Here k=Q, and extension of scalars to D computes these dimensions
faithfully. First take ordinary binary bar homology, filtering by
coefficient count. For each string of ordinary arrows the internal
bar sums all ways to join adjacent allowed pairs while always cutting
at forbidden pairs. If an allowed pair occurs this augmented simplex
complex is contractible. Consequently, on the first page the basis
consists of coefficients separated by arrow words all of whose pairs
are forbidden; a six-step middle segment of positive length is
constant-sign wherever its arrows have not been absorbed into coefficients.
Give arrows weight one and coefficients weight three. In fixed weight
W the first page at coefficient count c lies entirely in homological
degree W−c. Thus only the page differential raising c by one is
possible. It replaces one κ-triple. This computes the full bar by
ordinary finite filtration.

For a short middle b_m the bar from 3 to 4 has its one primitive.
On the prefix from 0 to 4 one may replace the whole left triple,
giving u_i, or at m=1 additionally replace its last two arrows and
b_1 to give l. The map from the all-arrow words to these replacements
is injective by its u_i-coordinates. Its cokernel is one-dimensional
for m=1, generated by the l-word (also by [u_0|b_1] up to sign),
and zero for the others. The suffix gives the same calculation with r.
In the full interval with a short middle, all-arrow words (i,m,j)
map injectively by their u_i replacement. The degree-five words are
the disjoint pairs of replacements of types (u_i,v_j), (u_i,r),
(l,v_j), the last two only at m=1. The single r replacements map
onto the (u_i,r) block and the single l replacements map onto
(l,v_j). The single u_i replacements map onto (u_i,v_j) modulo
the (u_i,r) block. Therefore the last map is onto. Apart from the
single extra w-word, the dimensions of the three terms are respectively
27,60,33. The word [a_0|a_1|w|a_5|a_6] is a cycle and no degree-seven
boundary can isolate it, by the distinct u_i coordinates. It supplies
the only degree-six full-interval homology. There is additionally one
degree-one class per shortcut.

For the six-step middle, choose the sign s on its unclipped core.
At least the four steps in positions 2 through 5 always remain, even
when both edge κ-replacements are made. In degree six, the reverse
bar from 3 to 4 is the two-dimensional span of the constant-sign words
h_s. In the diagonal with the left arm the first-page complex for
every s is the injection

    t_i ↦ (u_i, ±α_s(i)L)    in span(u_0,u_1,u_2,L).

Here L denotes a_0 followed by the L-letter and the five remaining
middle arrows, while the u_i term retains the entire middle word.
Its cokernel is generated by that L-word in bar degree eight.
Use the same formula with β,R for the other diagonal. On the full
interval these two end-replacement complexes are a tensor product
for each s, because their triples are disjoint and the remaining
middle segment retains the same sign. The only homology is their
cokernel tensor in bar degree ten, generated by the double L,R
replacement. This proves the four displayed profiles.

The base Euler determinant is one. Removing the two external head
blocks and using the matrix determinant lemma leaves the factor

    I+χ(S) = [[1+1−2, 4−1−2],[3−2, 1+1−2]] = [[0,1],[1,0]].

Thus det D_H=−1.

## Operations and the finite-Tor test

The old binary products e_1 b_1 and b_1 e_2 represent the two degree-four
diagonals. For x in the low forward shortcut space with coordinates
x_1,…,x_4, the products at either end of h_s are, up to fixed signs,

    x h_s = (x_1+s i x_3) L_s,
    h_s x = (x_2+s i x_4) R_s.

These identities follow by taking the endpoint action into the indicated
u_i or v_j and then passing to the cokernel just computed. Multiplying
L_s by e_2 (or e_1 by R_s) gives the nonzero full-interval class in
degree eleven for s, by the tensor-product description. Over Q the two
reverse degree-seven generators make one copy of the vector space D,
as does each degree-nine diagonal. For any nonzero h∈D the combined
pair of maps on Q⁴ is multiplication by h on both components of the
isomorphism

    x ↦ (x_1+i x_3, x_2+i x_4) ∈ D².

Therefore no nonzero rational forward primitive and nonzero rational
high reverse primitive annihilate one another in both orders.

The common low binary kernel K=span(e_3,e_4) has ternary products
m_3(x,b_m,y)=±x^t Q_m y times the degree-seven forward class, for
all m. The primitives for the two binary products are the all-arrow
prefix and suffix indexed by the participating t_i,z_j. Since i,j>0
the l,r coefficients vanish on them. The Massey expression is exactly
the two peripheral replacements from the full all-arrow boundary;
the additional term in that boundary is (Q_m)_{ij} times the w-word.
There is zero Massey indeterminacy since both diagonal return groups
vanish in degree five. Thus all three b_m occur in this pairing,
and for every nonzero x,y in K some b_m has nonzero product (the
matrices span the symmetric 2-by-2 matrices over Q). The degree-seven
forward class, both degree-eleven forward classes and both diagonal
degrees are all operation outputs. The indecomposable positive
generators consequently occur only in forward degree two and reverse
degrees two and seven. The numerical test in Claim 146 cannot detect
a cycle. For degrees (2,2) its output capacity is 2+1+2=5, versus
primitive dimensions 4 and 3. For degrees (2,7) in either order it is
2+2=4, versus primitive dimensions 4 and 2.

Infinite Tor nevertheless follows already on rational low primitives.
For any fixed 0≠x∈K choose a nonzero b in span(b_1,b_2,b_3) with
x^t Q_b x=0 (one homogeneous linear equation). The binary products
of x and b vanish. The ternary product in the opposite orientation
vanishes by the extremal-endpoint result. The displayed formula gives
zero in the forward orientation. In a weight-preserving minimal model
all these assertions hold simultaneously. An arity-four operation on
degree-two inputs would give degree ten, absent from every block;
arity at least five gives degree at least thirteen, above the whole
support. Thus (x|b)^t is a cycle for every t. Such words cannot be
boundaries because projection onto words of degree-two letters kills
all operation outputs. They supply nonzero rational simple Tor in all
degrees 6t−2 from 0 to 4 over H. The construction evades the numerical
criterion and removes every rational high/low pair that annihilates in
both orders, but the low trilinear pairing retains isotropic mixed
choices as b varies. The full model here admits positive weights
on its bottom; the direct Tor proof specifies where the obstruction
lies.

The support {2,4,7,9,11} also forces positive auxiliary weights on every
choice of transferred operations: use floor(n/2) in homological degree n.
Every possible binary multiplication has at most one odd input, and
every possible ternary multiplication has only even inputs. Four inputs
give degree ten if all have degree two and degree at least twelve
otherwise; every larger arity exceeds eleven. Thus the weights are
additive on all operations. In particular no modification of their
structure constants alone gives finite Tor at Euler determinant −1.
