# Two interacting coefficient heads and a ternary return

Date: 2026-11-19T14:16:06+09:00
Agent: /root/transport
Status: proved/agent, not independently audited or owner-checked.

The symbolic constructions work over any field unless a field is specified. Use left-to-right paths and the normalized bar relative to the vertices.
Ordinary arrows in the suspended bar have homological degree one. Coefficient
letters have degree two. Signs below are the suspension signs and are
irrelevant whenever a scalar is specified up to sign.

## Five shortcuts and two products

Let O be radical-square-zero on the line 0→1→…→7 with consecutive arrows
a_0,…,a_6, and five further arrows e_j:0→7. Let M be a radical-annihilated
bimodule with basis m_i:i→i+3 for i=0,1,3,4. The normalized three-cocycle
κ takes (a_i,a_{i+1},a_{i+2}) to m_i at these four indices and is zero
on every other basis triple. All terms of its Hochschild differential
vanish. Write L=(O,M[1],κ). Its simple bar is bounded since every nonunit
letter strictly increases the vertex. The relative bimodule bar resolving
its diagonal is bounded for the same reason and has finite sums of
representable bimodule cells, so L is smooth.

Adjoin two coefficient lifts p_1:4→0 and p_2:7→3. Their images modulo M
are external tensors of endpoint simples. The only new radical actions are

    p_1 e_2=m_4,     e_1 p_2=m_0.

The radical kills M on both sides, so these actions give a bimodule N;
κ remains a cocycle in N. The lifts are unique in their Peirce components
and the two extensions are nonsplit. Put H=(O,N[1],κ).

For heads indexed by 1,2, write y=(0,3) for the terminal vertices of the
lifts, x=(4,7) for their initial vertices, and T_ab for the homology of
the two-sided L-bar from y_a to x_b. To calculate T, replace each m_i
in a word by its unique three-arrow expansion. The differential preserves
the expanded path. In a summand over a line path of length n, the bar
basis is indexed by collections of pairwise arrow-disjoint allowable
triples in that path. A collection of size t has degree n−t. Its
differential adds one allowable triple disjoint from the collection.
The coefficient on each permissible inclusion is ±1. Up to rescaling
the basis these are augmented simplicial cochains of the complex of
disjoint triples, with the grading reversed and translated. For the
examples below this also follows directly by normalizing the coefficients
from the empty collection and using d²=0 on each edge.

Both diagonal four-arrow intervals have precisely two overlapping
triples. Each gives k in degree three. Representatives of T_11 are
[m_0|a_3] or [a_0|m_1], whose nonzero cohomology classes agree up to
sign. Representatives of T_22 are [a_3|m_4] or [m_3|a_6]. For [0,7]
the only compatible pairs are {0,3},{0,4},{1,4}, which form a tree
on the four singleton vertices. This summand is exact. The shorter
interval [3,4] contributes only its arrow. Consequently

    T_11=T_22=k[3],    T_12=k^5[1],    T_21=k[1].

Each entry is the Euler pairing associated to D_L=C(O)−[M] after taking
Euler characteristics. This also follows by taking the Euler sum of
the simple bar, which is the inverse Euler matrix of L. The determinant
lemma and the two new coefficient blocks give

    det D_H=det D_L det(I−χT)=det [[2,5],[1,2]]=−1.

For the relative return bar cutting at p_1,p_2, the positive part of
the desuspended return algebra has chain blocks Bar_L(y_a,x_b)[1].
Its product merges two blocks by consuming the intervening p at an
endpoint of an adjacent block using a radical action into M. The only
nonzero products on return homology are, up to sign,

    e_1 a_3=[m_0|a_3]    and    a_3 e_2=[a_3|m_4].

Indeed the primitive shortcuts and the a_3 class have degree two after
shifting, while the diagonal classes have degree four. All other binary
products vanish by the specified actions or by degree, and every minimal
higher multiplication vanishes by degree.

There are actual H-bar cycles in arbitrarily high degrees. For t≥1
use t consecutive chunks [e|p_2|a_3], separated by p_1. In each chunk
choose e independently among e_3,e_4,e_5. No face acts, and every
nonzero differential of a basis word contains a member of M. Our cycles
contain none. Their classes are therefore independent and give dimension
at least 3^t in degree 6t−2 of the simple bar from 0 to 4.

## A ternary product on a former simultaneous kernel

Retain all the old arrows, add a sixth shortcut e_6:0→7, and add two
three-arrow branches r=(b_0,b_1,b_2):0→3 and s=(c_0,c_1,c_2):4→7.
Use four distinct fresh intermediate vertices. Retain radical square
zero. To M add the three distinct coefficients u,v,w of κ on r, s,
and (b_2,a_3,c_0), respectively. They expand into the indicated triples.
Give the old shortcut e_3 the additional actions

    e_3 p_2=u,    p_1 e_3=v.

All other new radical actions vanish. The two-stage and cocycle identities
follow as before.

On the new branches the diagonal bars over the expanded paths r a_3 and
a_3 s each have just one allowed replacement and hence are exact.
For [0,7] there are four seven-arrow paths using either left branch and
either right branch. The all-old component was exact. In each component
with precisely one new branch its triple is compatible with both old
triples on the other side; the compatibility complex is a cone and exact.
In the all-new component r a_3 s, there are three allowed triples.
The r and s triples form an edge, while the triple through a_3 forms
an isolated vertex. Reduced cohomology has dimension one, in degree six
of the bar. The class can be represented by the single word
[b_0|b_1|w|c_1|c_2]. Hence

    T_11=T_22=k[3],   T_21=k[1],   T_12=k^6[1] ⊕ k[6].

The Euler matrix of T has the same four entries as above, so det D_H
is again −1. Both previously displayed homology products remain nonzero.
The products e_3 a_3 and a_3 e_3 are now represented by [u|a_3] and
[a_3|v]. They are boundaries, with unique primitives up to boundaries
in the relevant degrees since T_11 and T_22 both vanish in degree four.
Take the primitives [b_0|b_1|b_2|a_3] and [a_3|c_0|c_1|c_2].

The Massey product of (e_3,a_3,e_3) in the associative chain return is
defined with zero indeterminacy. Its representative in the component
r a_3 s is a signed sum of the singleton replacements at r and s.
Indeed the two terms arise from multiplying each displayed primitive
by the remaining shortcut. The opposite endpoint action vanishes in
each case (a_3 p_1=p_2 a_3=0). Both coefficients of the sum are units.
As the representative is closed, the two edge coefficients cancel in
its differential. A boundary in degree six is a multiple of the
differential on the unique seven-arrow word, and the latter has a
nonzero coefficient on the isolated singleton w as well. Thus the
Massey class generates T_12 in degree six, equivalently degree seven
of the shifted positive return algebra. In particular the ternary
multiplication of the minimal return cannot be made zero. The remaining
shortcuts e_4,e_5,e_6 still supply the 3^t independent literal cycles
in degrees 6t−2, so the source is singular.

Both bottom models described so far admit positive auxiliary weights:
ordinary arrows 1, coefficients from κ 3, lifts p_1,p_2 2. The same
weights, with the weight of the intervening heads included in a return
word, grade the endpoint return bar.

## A connected enlargement without positive weights on the source

The following addition leaves the endpoint return unchanged while
ruling out a positive auxiliary grading on the full model. Start from
the example with the ternary product. Take an upper ordinary algebra A
on a separate copy of the old 0,…,7 line with arrows f_0,…,f_6, a
shortcut g:0'→7', and arrows q_1,q_2 from 7' to two distinct new sinks.
Write F=f_0…f_6 and impose exactly

    g q_1=F q_1,    g q_2=0.

Both F q_i are nonzero. Extend the bottom ordinary algebra O by a
one-sided bridge from A to O. Concretely take the upper triangular
matrix algebra with diagonal A,O and upper off-diagonal bimodule
B=e O (as a right O-module), where e is the sum of the eight old line
vertices within the enlarged bottom. A acts by the algebra map into
eOe sending f_i to a_i, g to e_1, all sink vertices and q_i to zero,
and the upper line vertices to their bottom counterparts. Sums of
idempotents map the unit to the unit e of eOe. Write h_i for the bridge
element e_i in the B-block. Thus f_i h_{i+1}=h_i a_i≠0,
g h_7=h_0 e_1≠0, and F h_7=0. The coefficient bimodules and κ on
the bottom are inflated by the unital lower diagonal projection; the
upper and bridge inputs in the reduced bar contribute zero to κ.
Inflation preserves the cocycle identities.

The resulting ordinary algebra and the L-model are still directed.
No path starting in the bottom reaches the upper part, so all four
two-sided bars and all return operations calculated above are unchanged
as complexes, including their Massey product. The Euler matrix of the
full H is block upper triangular with upper diagonal block C(A) of
determinant one, so the sign remains negative.

Suppose the full H had compatible positive auxiliary weights with
vertices in weight zero and ordinary radical and homological degree-one
coefficients in positive weights; even nonnegative weights on the
coefficients suffice for the contradiction. We allow an internally
homogeneous cocycle representative of the Hochschild class. The lines
of f_i, q_i, h_i, a_i are each their whole corresponding Peirce
component of the ordinary algebra and hence homogeneous. In e_{0'} A
e_{7'}=kg+kF the line kF is homogeneous. Choose a homogeneous lift
g+cF of g modulo it. If its weight differs from that of F, multiplying
by q_1 shows c=−1 since (g+cF)q_1=(1+c)Fq_1. Multiplying by q_2
shows c=0 since (g+cF)q_2=cFq_2. Thus the lift has weight |F|.
Since Fh_7=0 and h_0 identifies the bottom shortcut space with its
bridge image, the equality (g+cF)h_7=h_0 e_1 forces the line ke_1
to be homogeneous of weight |F|+|h_7|−|h_0|. Summing the seven
nonzero commuting-square identities gives

    |e_1| = |a_0|+…+|a_6|.

The coefficient p_2 spans its Peirce component. On (a_0,a_1,a_2),
the value of κ is unchanged by any normalized 2-cochain coboundary:
a_0a_1=a_1a_2=0, and there are no coefficients in either Peirce
component (1,3) or (0,2) for the two outside terms. Thus m_0 has
weight |a_0|+|a_1|+|a_2|. Now e_1 p_2=m_0 gives

    |p_2|=−(|a_3|+|a_4|+|a_5|+|a_6|)<0.

This excludes such positive gradings on the full two-stage model.
As usual, for a split basic positive grading one can first conjugate
a homogeneous vertex system to the displayed vertices. The proof
does not exclude positive weights on the four-block return itself:
its chains only see the bottom, which still has its displayed grading.

## Activating the whole simultaneous binary kernel

In the second model take eight shortcuts and three separate left branches
r_i and three right branches s_i for i=1,2,3. For each i put κ(r_i)=u_i,
κ(s_i)=v_i and κ(b_{i,2},a_3,c_{i,0})=w_i. Set κ to zero on the mixed
central triples with different indices. Retain the two original actions
and set e_{i+2}p_2=u_i and p_1e_{i+5}=v_i. For a branch pair (r_i,s_j)
the compatibility complex at i=j is the edge plus a point above; for
i≠j it consists of a full edge alone and is exact. Hence
T_12=k^8[1]⊕k^3[6], with the other blocks unchanged. The determinant
remains −1. The preceding grading bridge uses e_1 only, so it works here
as well.

Write A_i=e_{i+2} and B_i=e_{i+5}. The simultaneous kernel K of the
left and right binary products with a_3 is spanned by the A_i,B_i.
On K × K the ternary return is characterized, up to independent signs
of the chosen output generators, by

    m_3(x,a_3,y) = Σ_i x_{A_i} y_{B_i} [b_{i,0}|b_{i,1}|w_i|c_{i,1}|c_{i,2}].

For diagonal pairs this is the Massey computation above. For a mixed
pair the expanded-path target is exact. If x is a B_i or y an A_j,
the product on that side at chain level vanishes; the primitive from
the other side, if present, still has zero merge with the outside
shortcut. Each product has zero indeterminacy since the diagonal
homologies in degree four vanish. Thus the simultaneous left and
right annihilator of the family m_3(−,a_3,−) on K is zero. Every
nonzero member of the old common kernel takes part in a nonzero
higher product on at least one side.

Nevertheless alternating words on the space spanned by A_1,A_2,A_3
and the arrow a_3 survive in the minimal relative bar. The positive
degrees of the shifted return generators are 2,4,7. All operations
of arity at least four vanish by degree. The only possible ternary
operations on these alternating letters have a_3 in the middle, or
end at the block T_21 which has no degree-six part. The formula shows
that each vanishes on our words. The binary operations vanish on the
chosen letters. No boundary in a minimal bar has a component comprising
only degree-two letters because every nonzero multiplication produces
degree at least four. Consequently the 3^t choices of A-letters in a
word alternating t of them with t copies of a_3 detect independent
classes in degree 6t−2 of the H-bar from 0 to 4. The shift is two per
suspended return block, then minus two overall. In this variant every
nonzero shortcut in K has a nonzero chain-level action by some head,
so the basic literal-word cycle argument using annihilation by both
heads has been removed.

## A single higher target and a nondegenerate ternary pairing

The different central triples may have the same coefficient. In the
six-shortcut example use four paths r_i from 0 to 3 that share the same
first two arrows b_0,b_1 on new vertices, followed by four parallel
arrows t_i into 3. Use four paths s_j from 4 to 7 that begin with
four parallel arrows z_j and share the same last two arrows c_1,c_2
on new vertices. Set κ(r_i)=u_i, κ(s_j)=v_j with distinct coefficients
on the respective sides. There is now only one further coefficient w
in the Peirce component from the start of t_i to the end of z_j. Choose
a 4-by-4 scalar matrix Q and put κ(t_i,a_3,z_j)=Q_ij w. For i=1,…,4
set d_i=e_{i+2} and impose d_i p_2=u_i, p_1 d_i=v_i. Retain the old
two actions. Take Q to be the identity when working over the rationals.

The four diagonal-bar components on each new side still cancel in pairs.
The old-old and old-new full-interval summands cancel as before. The
new-new summand in degrees 7,6,5 has dimensions 16,33,16. In degree
seven there is the seven-arrow word for each ordered pair i,j. In degree
six there are two words for each pair, bearing u_i or v_j, and the
single word W=[b_0|b_1|w|c_1|c_2]. In degree five there is the word
[u_i|a_3|v_j] for each pair. The degree-six differential has rank 16
since its two words at each pair each map to that pair's word with
unit coefficient. The degree-seven differential is injective by the
unique u_i-word in its image for each pair. Since W is a cycle and
no linear combination of degree-seven boundaries cancels all those
u_i-words without being zero, it generates the single homology class.
This argument works for every Q and includes the additional chain
basis element W even when Q=0. The four T blocks, and therefore the
negative determinant, are as in the six-shortcut example.

Fix the two diagonal primitive choices on each side exactly as in the
one-branch computation. They yield the two singleton terms of the
corresponding pair in degree six, with coefficients independent of i,j
because all suspended degrees in the templates agree. The differential
of its degree-seven word shows that their sum, with the Massey signs,
represents ±Q_ij W. Consequently the entire simultaneous binary kernel
K=span(d_1,…,d_4) has the ternary return

    m_3(x,a_3,y)= ± (x^t Q y) [W].

Its indeterminacy is zero. With Q=I over the rationals this obstructs
every nonzero fixed-shortcut alternating family at the first repeat:
m_3(x,a_3,x) ≠ 0 for x≠0 in K. Nevertheless there are 4·3^(t−1)
basis words alternating t letters d_i and t copies of a_3 with
successive d-indices distinct. These are cycles in the minimal relative
bar because the corresponding dot products vanish, both binary products
vanish, and the degree bounds exclude all remaining operations. Projection
onto words whose letters all have the minimum positive generator degree
again annihilates every boundary. Thus these classes remain independent
in degree 6t−2 from 0 to 4 over H. The directed grading obstruction
above applies verbatim at e_1, while the return by itself still admits
positive weights.

## A dimension obstruction for all ternary pairings with this support

Suppose more generally that the only positive shifted return spaces are
k in degree four at each diagonal, V in degree two and W in degree seven
at (1,2), and kb in degree two at (2,1). Put n=dim V and c=dim W.
If det D_L=1, the sign condition det D_H=−1 forces 4−(n−c)=−1,
or n−c=5. The simultaneous kernel K of the two binary pairings with b
has dimension d≥n−2. The potentially nonzero ternary operation on
alternating words in K and b is a bilinear map f:K×K→W, with b in
the middle. All higher multiplications vanish by degree. For every x
in K the right nullspace of f(x,−) has dimension at least d−c≥3.

Choose a basis of K at the first position. For each current tensor word
ending in an x independently choose d−c independent allowed successors
in ker f(x,−). Append one such successor at the next position, with b
between every two positions and one further b at the end. The pure
tensors at each generation are independent: apply coefficient functionals
for the preceding independent prefixes and then use the independence of
the successors at that prefix. These words are cycles. All their binary
and ternary faces vanish and they have no higher faces. A minimal bar
boundary projects to zero on words of purely degree-two generators,
so the classes are independent in homology. Thus the two-head endpoint
Tor in degrees 6t−2 has dimension at least d(d−c)^(t−1) for all t≥1,
for every bilinear f over every field. In particular, modifying only the
ternary operation while retaining this support and sign cannot yield
finite Tor.
