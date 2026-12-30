# A negative rational return without long pure alternating low cycles

Date: 2026-11-19T14:33:06+09:00
Agent: /root/transport
Status: proved/agent, not independently audited or owner-checked.

The base field is Q. This construction changes the degree multiplicities,
the number of conjugate middle lanes and the endpoint operations in
[the two-head construction](2026-11-19-143306-two-higher-return-blocks-and-an-extremal-endpoint.md). It still has infinite Tor, detected
after extending scalars to Q(i).

## A template with arbitrary endpoint forms

Use the same strictly directed quiver with endpoints 0,3,4,7, two
fixed arrows a_0,a_1 at the start and a_5,a_6 at the end. The last
arrow t_x of the left arm and the first arrow z_x of the right arm
are now each parametrized linearly by V=Q^8. The shortcuts e_x:0→7
also form a copy of V. The low arrows from 3 to 4 form a vector space
B of dimension three. Add a second middle route of length six.
Over the biquadratic Galois field F=Q(i,√2), each of its steps has
four parallel arrows labelled by embeddings s:F→F. The Galois group
acts regularly on their labels, fixing all vertices. All radical
arrow products vanish except for adjacent pairs in the six-step
route with different labels, whose products are unrestricted.
Conjugate descent gives a split basic ordinary algebra O over Q.

The coefficients u_x:0→3 and v_x:4→7 form copies of V. Introduce
low left- and right-end coefficient spaces A=Q³ and C=Q⁷, in
the components 1→4 and 3→6; one central W=Q⁵ in 2→5; and a single
coefficient for each of the two high end components, as in the
preceding note. All are killed by the radical. The cocycle κ is
linear, supported on the following triples and zero on other radical
inputs:

    κ(a_0,a_1,t_x)=u_x,      κ(z_y,a_5,a_6)=v_y,
    κ(a_1,t_x,b)=α(x,b),    κ(b,z_y,a_5)=β(y,b),
    κ(t_x,b,z_y)=P(x,b,y).

Here α,β,P are the rational multilinear forms specified below.
On the first high middle arrow of label s use the same left triple
with value s(π_1 x) times the high left coefficient. On the final
arrow of label s use the same right triple with value s(π_2 y) times
the high right coefficient, where (π_1,π_2):V→F² is any fixed Q-linear
isomorphism. These prescriptions are Galois equivariant. They define
a cocycle because ordinary products of radicals have path length at
least two and κ has radical-annihilated values. Adjoin p_1:4→0,
p_2:7→3 as before but now give all shortcuts both actions

    e_x p_2=u_x,      p_1 e_x=v_x.

The base L without the two new heads is smooth by directedness.

## The low operations

Let H_Q have quaternion basis 1,I,J,K with I²=J²=K²=IJK=−1. Set
V=H_Q ⊕ H_Q and B=span(I,J,K). Write xb=(x^{(1)}b,x^{(2)}b).
Use coordinates in the ordered quaternion basis. Set

    α(x,b) = (Re(x^{(1)}b), (x^{(2)}b)_I, (x^{(2)}b)_J),
    β(y,b) = (Im(y^{(1)}b), y^{(2)}b).

For d=(d_I,d_J,d_K) in B, use the Euclidean dot product. Put

    π(x)=(Im(x^{(1)}), Re(x^{(2)}), x^{(2)}_I) ∈ Q⁵,
    P(x,b,y)=π(x) · (b ⋅ Im(y^{(1)})).

End reduction as in the preceding note gives m_2(e_x,b)=±α(x,b)
and m_2(b,e_y)=±β(y,b) in the old diagonal blocks. Whenever these
respective products vanish, the full triple (e_x,b,e_y) has Massey
product ±P(x,b,y) in W. Its defining primitives are the two complete
four-arrow words in t_x and z_y. The full seven-arrow differential
has those two peripheral replacements and the additional P term.
The indeterminacy is zero because the diagonals have no degree-five
homology. In particular these identities hold simultaneously on
admissible tensors for any transferred minimal return model. All five
directions of W are such outputs. For the first three take first
quaternion x=I,J,K in turn and choose a basis b perpendicular to x,
with y=b; set the second quaternion to zero. For direction four use
x=(0,1), b=K, y=(K,0). For direction five use x=(0,I), b=I,
y=(I,0). The respective α,β vanish in all five examples.

For nonzero rational b, β(y,b)=0 forces y=(c b,0) for some rational c:
the second product vanishes, the first is real, and b² is a nonzero
negative rational. Thus the two binary products at (x,b) cannot both
vanish for nonzero x,b. More strongly, consider an alternating pure
low word containing the segment

    b' | e_x | b | e_y.

If its three binary faces vanish, then x=(d b',0) and y=(c b,0)
with c,d nonzero. Therefore P(x,b,y)=(d b',0,0)·c(b⋅b) is nonzero.
This rules out every alternating pure low bar cycle of length at
least five over Q, even with changing choices at every position.
To see that a nonzero face cannot be cancelled here, project the
differential to the word summand with the higher-degree letter in
the specified position. At each fixed output length the positions
of this letter distinguish the faces, and binary and ternary faces
produce different lengths.

## Tor blocks and the sign

The calculation in the preceding note works for spaces of any ranks.
In the short-middle diagonal one has the map V⊗B→(V⊗B)⊕A given by
the whole left triple replacement and the overlapping α-replacement.
Its first coordinate is the identity, so the cokernel is A in shifted
degree four; the right side gives C. In the full short-middle block
the all-arrow words form V⊗B⊗V. The peripheral left and right single
replacements both have this dimension, while the internal singles
are A⊗V and V⊗C and the shared central W. The double replacements
are V⊗B⊗V, A⊗V and V⊗C. The first differential is injective by
the first peripheral coordinate. The two internal singles map onto
their corresponding double-replacement coordinates by identities,
and then a peripheral single maps onto the full triple tensor
coordinate modulo those two. This proves surjectivity of the second
map. Thus W is precisely the forward full-interval homology in
shifted degree seven; it has its literal central representative and
no boundary can hit a nonzero central word by itself.

On the long middle, ordinary bar homology comprises the constant-label
words, by the allowed-pair contraction in the preceding note. At each
end every fixed label gives an injective first-page map V→V⊕F after
extension of scalars to F (here V denotes its scalar extension), with
one-dimensional cokernel. On the full interval the two complexes
tensor for each label. The remaining four inner steps fix the label.
Weight one on arrows and three on coefficients concentrates each
fixed-weight column in a single homological degree on the first page;
there are no higher differentials. The positive shifted return groups are

    S_11=k³[4]⊕k⁴[9],     S_22=k⁷[4]⊕k⁴[9],
    S_12=k⁸[2]⊕k⁵[7]⊕k⁴[11],     S_21=k³[2]⊕k⁴[7].

Here k=Q. For nonzero h∈F in the high reverse block, the forward-
and reverse-order binary products define the pair of maps
x↦(hπ_1(x),hπ_2(x)). This is invertible over Q. The forward
degree-eleven block is generated by binary products using these
end values on both sides. The two low diagonal spaces are spanned by
binary values, since multiplication by any fixed nonzero pure b is
invertible on each quaternion component. All five central generators
are the Massey outputs above. Therefore all forward classes above
degree two and all diagonal classes are decomposable under operations.
The two-head Euler factor is

    I+χ(S) = [[1+3−4, 8−5−4],[3−4,1+7−4]] = [[0,−1],[−1,4]].

The Euler determinant is −1. Claim 146's capacities are 3+7+5+4=19
on the primitive (2,2) pair and 4+4=8 on the (2,7) pair in either
order; they never give a positive excess.

## The extension-field survivor

In Q(i) take b=I+iJ and x=(b,0). Then b²=0 and b⋅b=0. Both binary
products on the repeated (e_x,b) pair vanish, and the forward ternary
product is zero by the central formula and b⋅b=0. The reverse ternary
product into the six-step block vanishes by the extremal-endpoint
lemma. Four degree-two inputs would produce degree ten (absent), and
five or more would produce degree at least thirteen. Consequently
every power (e_x|b)^t survives in the minimal bar over Q(i):
all its faces vanish, and no boundary can have a component consisting
entirely of minimum-degree letters. This yields nonzero endpoint Tor
in degree 6t−2 over Q(i) and hence over Q by faithful flatness.
There are rational cycles involving sums of tensors, even though no
sufficiently long pure rational low word is a cycle. This argument
makes no assertion about mixed words with both high and low reverse
letters.

Finally, the entire support above has a positive grading on every
minimal return regardless of the maps: give homological degree n the
weight floor(n/2). A nonzero binary operation has at most one odd
input; a nonzero ternary operation has none, since its degree shift is
one. An arity-four operation on minimum degree inputs would have degree
ten and any larger input would push it to at least twelve. Larger
arities exceed eleven. These facts make every possible product weight
preserving. Thus the relative degree support itself still precludes
a finite negative return; the field-extension argument locates explicit
surviving Tor.

An explicit rational minimal-bar representative is the sum of the
displayed complex word and its conjugate, taking the minimal model over
Q before extension. Its coefficient on the tensor alternating e_(I,0)
and I in every position is two. Projection onto minimum-degree words
detects this rational cycle in every indicated degree.
