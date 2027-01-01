# A cyclic source over the commutative ring of length nine can read every linear-space unary language

Date: 2027-01-01T09:34:16+09:00
Agent: OpenAI Codex /root/singularity
Status: proved/agent. No independent audit or owner check.

## 1. Statement

Use the same algebras over every field k,

    B=k[x₀,x₁]/(x₀,x₁)²,              C=B⊗B.

Use B as the cyclic C-module given by multiplication.
In this note * denotes k-duality, with a shift of
internal degrees so that the dual of a module with
layers in degrees zero and one again has these
degrees. Use total dimensions of ordinary Ext and Tor.

Let L be **any** language of unary strings decidable
by a deterministic machine in linear space. There
are an effectively obtained q≥4 and one finite graded
B-bimodule P given by integral matrices such that,
over **every field at once**, the following hold.
Put

    d_n = 1 if n=q(w+1) for some w≥1 with 1^w in L,
          0 otherwise.

For every n≥1,

    dim Ext_C^n(B,P^*) = dim Tor^C_n(B,P) = dim HH_n(B,P)
                       = d_n + d_{n+1}.                               (1)

Equivalently the left side can be replaced by
dim Ext_C^n(P,B^*) or dim HH^n(B,P^*). Each number is
zero or one. P is absolutely indecomposable with scalar
degree-preserving endomorphisms and Hilbert function
(a,2a) for some a. **All four modules B, B^*, P and P^*
have linear resolutions** over the fixed Koszul ring C.
In particular B and P have Betti numbers 2ⁿ and a·2ⁿ,
respectively. The information in (1) occurs despite
these elementary resolutions by size and degree.

There is also a parameter version. Take a computable
enumeration of single polynomials over ℤ in finitely
many variables. In a common integral polynomial family
of P the chosen lengths w can be the print times
at which the printed polynomial vanishes at the given
field point. The ratio of successive print times
can be required to tend to infinity. There is an
affine-linear version for a single parameter at
integer points in characteristic zero.

Here are consequences.

1. The commutative ring C violates **Auslander's
   condition on vanishing of cohomology** over every
   field, including every finite field. Even with
   the source fixed at B, the finite last nonzero
   Ext degrees against absolutely indecomposable linear
   modules have no upper bound. One can arrange just
   two consecutive positive degrees arbitrarily late.
2. With C and B fixed, vanishing of all positive groups
   in (1) is Π⁰₁-complete. Eventual vanishing, rationality,
   algebraicity and D-finiteness of their dimension
   series are Σ⁰₂-complete. The same rationality and
   algebraicity assertions hold after reduction of
   the series modulo any prime. There is no recursive
   bound on the finite last degree even from the
   whole input.
3. The preceding decision results work over each
   fixed field with inputs in the prime field, in
   characteristic zero on the nonnegative integer
   points of **one affine line of modules of one
   dimension**, and with a **single integral module
   and only the prime of reduction as input**.
4. There is one integral P for which the **degree
   alone**, written in binary, gives an EXPSPACE-complete
   nonvanishing problem in (1), simultaneously in
   all fields. Here completeness uses polynomial-time
   many-one reductions.

For comparison, Jorgensen and Şega,
*Nonvanishing Cohomology and Classes of Gorenstein Rings*,
[arXiv:math/0306001v2](https://arxiv.org/abs/math/0306001v2),
source arxiv-source.tex lines 129–182 and 808–835,
give the condition and examples of failure, including
a commutative self-injective Koszul ring and a
commutative ring of length eight with radical cube
zero, over fields not algebraic over finite fields.
Their nonzero degrees include the pattern 0,q−1,q.
See [AUS-024](../../auslander-questions/status/AUS-024.md)
also for the earlier all-field noncommutative result
in this repository. Here C is commutative of length
nine with radical cube zero, and is not Gorenstein.

Related constructions include the
[circular tape in ordinary extensions](../../auslander-reiten-counterexample/notes/2026-12-08-014911-periodic-tilings-and-regular-orthogonality-over-every-finite-field.md)
and [a fixed resolution testing labels](2026-12-24-132039-a-fixed-resolution-with-any-enumerable-list-of-tensor-obstructions.md),
both proved/agent. We use the finite-state calculation
of [Free kernels recording arbitrary computations, §2](2027-01-01-091730-free-kernels-recording-arbitrary-computations-over-two-free-algebras.md#2-a-finite-state-calculation-on-words-of-length-n),
proved/agent. The main step here is to project onto a
single marked word inside the **ordinary Hochschild
boundary**. A commutator distinguishes reaching the
initial mark from reaching another mark with the same
label. We can therefore read a whole linear tape
inside the circular boundary with no contribution
from longer words containing repeated copies.


## 2. The Hochschild boundary as a matrix

Write W=k x₀⊕k x₁. A graded C-module with two layers
can be specified by taking a space V in degree zero
and V⊗W in degree one. Specify both B-actions by
arbitrary maps

    X_i,Y_i: V → V⊗W,                i=0,1,

killing the second layer. Use X for the action on the
left of the bimodule and Y on the right. These do
define a bimodule since all products on the module
are zero. Regard X,Y as two square matrices on V⊗W,
using i as the input W-letter.

The normalized Hochschild complex of B with this
coefficient module has terms P⊗W^{⊗n}. Since W²=0,
only the two end terms of the boundary can contribute.
The degree-one layer maps to zero. For n≥1 its map
from the degree-zero layer in term n to the degree-one
layer in term n−1 is square. To describe it write
words in the order a₁…a_n of the bar factors, with
the W-coordinate of an output in V⊗W placed **last**
after the remaining bar factors. The two terms act by

    Y_{a₁} v with remaining word a₂…a_n,
    (−1)^n X_{a_n} v with remaining word a₁…a_{n−1}.

Here subscripts are the bit indices of the letters.
Let S move the first letter to the end and set
T=(−1)^n S. Up to a common sign the square map on
V⊗W^{⊗n} is

    R_n = X + Y T,                                                     (2)

where X and Y act on V and the current **last** bit,
and rotations act only on the word. This description
includes n=1. Thus with ν_n the nullity of (2),

    dim HH_n(B,P) = ν_n + ν_{n+1}           (n≥1).                     (3)

The usual bar resolution of the diagonal identifies
this with Tor over C=B⊗B^op, and duality gives the
other interpretations in (1).

We record the matrix operations available in (2).
Use the four matrix units on the current bit, T, scalar
coefficients and finite matrices in additional state
coordinates. Allow additions, products and matrix
inverses when the inverted matrices are invertible
in every size n≥1. An expression of this kind giving
a square matrix A_n can be made into a single matrix
(2) with the same nullity for every n. Indeed linearize
by Schur complements. An occurrence of a product U V
in a block can be replaced by zero there and extra
blocks −U, V with identity diagonal, so eliminating
the identity recovers the product. For an inverse
use −I,I and diagonal equal to the inverted matrix.
More explicitly an additive contribution to the
upper left block is recovered by eliminating the
lower right block in

    ( 0   −U )          ( 0   −I )
    ( V    I )     or   ( I    U ).

Insert row and column inclusions for a contribution
to a subblock. Repeating until all entries are linear
in the basic operations gives the claimed form.
Eliminating in reverse order uses exactly the
invertible blocks specified by the expression.
A scalar or a local matrix unit is already of form
(2), as is T. Coefficient parameters may be included
as separate scalar operations, so even polynomial
expressions can be linearized with affine-linear
entries over ℤ. Schur elimination here preserves
both nullity and corank. In particular T⁻¹ can be
used freely.

## 3. Block codes and a projection

We now construct, uniformly for all n≥1, a projection
on the binary words W^{⊗n}. Its image will be just
one copy of a prescribed word space k[Γ^w] at
n=q(w+1), and zero at all other n. Γ is any fixed
finite alphabet and brackets denote the space on
the word basis.

Use two marked symbols m₀,m₁ and two colors of each
data symbol, written (0,a),(1,a) for a∈Γ. Assign
all these symbols distinct codes of one common even
length q≥4. Each code starts with 11, has no other
11 and ends with 0. There are arbitrarily many such
codes for large q, by allowing variation only at
alternate internal positions separated from the
initial 11 by a zero. No proper nonempty suffix of
one code is a prefix of any code. For length one
use the final zero, and for longer lengths use the
unique 11. These properties hold independently of
the data.

Read a block from the current bit in the direction
of the shift S, so that the next bit after the
current last bit is the first bit of the written
word. All block operations below use only §2.
For instance the projector checking the successive
bits of a code i₀…i_{q−1} is the product over h
of

    T^{−h} E_{i_h i_h} T^h,

with E the ordinary matrix units on one bit.
The signs cancel. After applying this projector one
can replace the bits by any other specified code,
using the corresponding conjugated matrix units.
For n≥q this checks and changes q distinct positions.
For n<q the checking projector is zero, since a
code read around a shorter circle would have a proper
nonempty suffix equal to its prefix. Always check
the whole input before writing. Denote the resulting
block matrix units by [a←b]. Let M be the projection
onto a mark of either label at the current position,
and put

    D₊=∑_{a∈Γ} [(1,a)←(0,a)],        D₋=∑_{a∈Γ} [(0,a)←(1,a)].

Let U move forward from a mark to the next mark,
changing intervening data of color zero to color one.
Let V' move backward from a mark, changing color one
to zero. Precisely, set

    U  = M (I−T^q D₊)⁻¹ T^q M,
    V' = M (I−T^{−q} D₋)⁻¹ T^{−q} M.                                  (4)

The powers T^{±q} have no sign since q is even.

Both inverted matrices are identity minus a nilpotent
in every size. For the forward operation, an arbitrarily
long trajectory would read complete codes of color zero
and write complete codes of color one as it advanced
on the circle. When n≥q, after the first n bit positions
the input bits are precisely the previously emitted bits
with delay n. In the two concatenations of codes, the
positions of the starts of 11 are exactly the block
starts, since all codes end with 0. Thus an infinite
trajectory requires q|n. But then revisiting a block
encounters the opposite color. More directly when
q does not divide n, the first block overlapping an
earlier written one would have a proper suffix or
prefix matching the earlier code, which is impossible.
The latter argument applies equally when going backward,
as do the divisibility and color arguments with the
orientation reversed. For n<q all the code changes
are zero. This proves nilpotence, since we have partial
maps on finite bases. The same proof will apply with
arbitrary additional matrix states and changes of
the data letters, as long as the input and output
colors have these requirements.

Accordingly the inverse expansions in (4) just sum
the possible finite runs. A run returning a nonzero
word must pass the first marked block it reaches to
the final M, since it cannot use a data update on a
mark. It cannot pass a malformed block. It also cannot
partially overlap the starting mark because of the
suffix condition on the codes. Thus for a successful
U the end mark is either a distinct disjoint block
or the initial mark itself after one whole turn.
V' reverses the successful run, restoring all positions
and colors. The statement still holds if the label
of the end mark is changed just before applying V'.

Put

    A=[m₀←m₁],          D=[m₁←m₀],          Z=V' D U.

On a successful run with a distinct end mark, Z acts
on **that** mark and A on the initial mark. They
commute there. On failure both orders of the two
operations give zero, since changing a mark's label
does not change run validity. When the run makes
one whole turn, Z acts by D on the initial mark.
The square of A D−D A is the identity on the two
labels in every characteristic. It follows that

    Π = [m₀←m₀] (A Z−Z A)²                                            (5)

is the projection onto precisely the words with
initial mark m₀ followed by w complete color-zero
data blocks filling the circle. It is zero unless
n=q(w+1), allowing w=0 for now. Thus it gives the
claimed copy of k[Γ^w]. The two occurrences of a
mark in the test were allowed to have identical
labels throughout. Only incidence at the **same
positions** makes the commutator nonzero.



## 4. A finite-state matrix in the projected space

Suppose a family of matrices M_w on k[Γ^w] has entries

    (M_w)_{b₁…b_w,a₁…a_w} = λ L_{b_w,a_w} ⋯ L_{b₁,a₁} s,             (6)

for a fixed finite state space with start column s,
end row λ and updates L_{b,a}. The same formula at
w=0 gives the scalar λs. In (4) replace D₊ by

    ∑_{a,b∈Γ} L_{b,a} ⊗ [(1,b)←(0,a)],

starting the forward run in state s and applying λ
at the end mark. Call the resulting operator U_M.
The new inverse exists by the same nilpotence proof.
On the image of Π, the composition V' U_M returns
to the initial position with the original colors
and applies exactly the word matrix (6). In particular

    I−Π + Π V' U_M Π                                                  (7)

has the nullity of M_w when n=q(w+1) and is invertible
at all other lengths. This realizes (7) by (2) with
one finite module, over the integers if the coefficients
in (6) are integral. The operations are independent of
the length of the input. The n=1 instance of (7)
is the identity.

We give the machine producing the required M_w. On
words of length w≥1 use a finite alphabet of parallel
tracks to encode a deterministic computation on unary
input 1^w in linear space. A fixed number of tapes
of w cells suffice by splitting any longer work tapes
into tracks, relaying a head at the boundary with
finite additional control and travel. Equivalently
compress a constant number of adjacent tape squares
into each cell with a finite subposition on the head.
One can take the machine with blank initial work tracks
and a head at the beginning of each, with the input
length specified by the tape boundaries. A configuration
is well formed if the heads, state and boundary labels
have the required form. Write the control at a designated
head. The graph of one transition is a regular relation
read in parallel on two length-w words. One takes
the finite union over the control and the scanned
symbols, checks the head locations by finite states,
and tests the changes at the heads and their neighbors.
Agreement at all other positions and the boundary
conditions are regular as well. This is the familiar
configuration calculation of §2 of the free-kernel
note.

Add a counter with w digits in a fixed sufficiently
large base, with the least significant digit first.
The number of unaugmented configurations is bounded
by c^w with a fixed integer c, so use a base greater
than c+1. Incrementing the counter is a regular
relation by storing a carry. Start at zero. An ordinary
transition increments the counter, and overflow gives
no successor. On rejection or malformed words there
is no successor. An accepting configuration resets
to the canonical initial word with counter zero.
At length zero give no successor. Denote this partial
function by F_w, and use its matrix on the word basis,
with undefined columns zero.

Each cycle necessarily contains the canonical word,
since a run without a reset cannot cycle. The original
deterministic decider on 1^w halts before exhausting
the counter, by the bound on configurations. There
is therefore exactly one cycle when it accepts and
none otherwise. The matrix M_w=I−F_w has form (6).
Indeed indicator matrices of regular relations use
a deterministic finite automaton on letter pairs
with its initial and accepting coordinates. Use a
direct sum with appropriate signs for subtraction.
For w=0 take M₀=1, as also given by this description.

Over any field, ker M_w is one-dimensional in the
accepting case and zero otherwise. Powers of a
finite partial function eventually have image
supported on its cycles, and on a single cycle
fixed vectors have constant coefficients. Thus the
nullity in (7) is exactly d_n.

For the parameter version use instead the printing
machine of [the free-kernel note, §§2 and 5](2027-01-01-091730-free-kernels-recording-arbitrary-computations-over-two-free-algebras.md).
On width w it has only the initial cycle, and only
when w is a print time. We recall the construction.
A single advancing clock mark permits w−1 ordinary
steps from the initial configuration in w cells,
and at the final position the next step must be
a print to reset. Other final positions have no
successor. Each tape starts at its left end and
can travel at most one cell per step. The output
track at the print contains a word of elementary
integral transvections in three dimensions whose
product has (2,1) entry equal to the desired
polynomial p. Only additions of ±1 or ±t_i in
an off-diagonal position are required as letters,
using addition by multiplying transvections in
one position and multiplication by
[E_{ij}(a),E_{jh}(b)]=E_{ih}(ab) for distinct
indices. The machine can prepare the word before
printing. The spacing clock of §5 there permits
printing only at pulses with successive time ratios
tending to infinity.

Change the coefficient on a resetting column of
F_w from 1 to 1+p, leaving all ordinary transitions
unchanged. This is still of form (6) with integral
affine entries by taking a direct sum for the
constant and the entry of the word product, along
with the regular graph test. On malformed tracks
one may use any fixed regular convention for the
product. The unique possible cycle contains just
one reset, so a nonzero fixed vector exists precisely
when the product of the edge weights is one, i.e.
p=0. If the reset coefficient is zero the cycle is
broken. As before no other words can support a fixed
vector. This proves exactly the same nullity formula
in the parameter case.


## 5. Making the modules absolutely indecomposable

The preceding argument produces X,Y in (2) with
D=X−Y invertible, since ν₁=0 and S acts trivially
there. In fact D is invertible over the integral
polynomial ring of the construction. At n=1 all
inversions used to form (7) are of units or identity
minus nilpotents over that ring, and the final test
is the identity. Schur elimination over the ring
proves the assertion. Identify the second module
layer by left multiplication by D⁻¹, so the two
action matrices become I+A and A with A=D⁻¹ Y.
Write A_{ji} for their latter entries as maps
on V, with row j and column i in the bit coordinates.
We give an enlargement preserving all ν_n.

Take another space L of dimension b>dim V and a
companion operator N on L whose characteristic
polynomial is relatively prime to that of A_{01}.
For uniformity over the polynomial ring, take the
monic polynomial

    1 + z det(z I−A_{01})

of degree dim V+1. This gives the relative primeness
after every specialization. In the basis
e,Ne,…,N^{b−1}e for the companion operator, let
J:V→L include V as the first dim V coordinates.
On L⊗W put N in bit entry (0,1) only, calling the
resulting matrix E. Take K:V⊗W→L⊗W to have the
single entry K_{00}=J. We may also include K_{10}=t J
when there is one parameter t.

Use the following **unnormalized** actions on the
enlarged layers with V replaced by V⊕L,

    X' = ( X    0   ),         Y' = ( Y    0 ),
         ( K   I+E )                ( K    E )

grouped by the spaces V,L. In (2) the new diagonal
block is I+E(I+T). The second summand strictly lowers
the number of ones in any word on which it acts
nontrivially, and hence is nilpotent. Thus all ν_n
are preserved. Also X'−Y' is block diagonal with
entries D and I. In particular the second layer
is generated by the first and equals the socle,
since the action difference on each bit is a
coordinate inclusion after normalization. Put
a=dim V+b.

We check endomorphisms over any field extension.
After normalizing X'−Y' to the identity as above,
a graded endomorphism is given by a matrix f on
V⊕L, with f⊗1 on the second layer. It must commute
with all four bit entries of the normalized Y'.
The (0,1)-entry is block diagonal with A_{01} and N.
Relative primeness forces the off-diagonal blocks
of f to vanish, by applying the relatively prime
annihilating polynomials. Write f=f_V⊕f_L.
Now f_L commutes with N, so it is a polynomial in
N of degree less than b, by the cyclic basis. The
(0,0)-entry imposes f_L J=J f_V. Preserving the
proper nonzero initial subspace of length dim V
in that basis forces this polynomial to be scalar.
Indeed applying it to e first bounds its degree
j by dim V−1. If j>0 apply it to N^{dim V−j}e
to obtain a forbidden coordinate at N^{dim V}e.
Thus both maps are the same scalar. The kernel of
passing from ordinary endomorphisms to the induced
maps of layers is the square-zero ideal of maps
from top to radical. This proves absolute
indecomposability.

In the single-parameter case at integer points
in characteristic zero one may instead use the
constant companion polynomial z^b−2, irreducible
over ℚ by Eisenstein. Since b>dim V it is coprime
to the rational characteristic polynomial of
A_{01} at each such point, and the coprimeness
persists on field extension. With K_{10}=t J the
same proof for morphisms between two integer points
forces the induced maps on their layers to be a
common scalar. The (1,0)-entry then forces that
scalar to be zero at distinct parameters. The
displayed unnormalized actions are **affine-linear**
in t. This proves the claimed version on one line.


## 6. Linearity of both inputs

The ring C is Koszul, as is seen by tensoring the
linear resolutions of k over the two square-zero
factors. Its Yoneda algebra is

    D₀ = k⟨u₀,u₁,v₀,v₁⟩ / (v_j u_i + u_i v_j).

Here u,v are dual to the two actions X,Y. The bar
verification and the two-layer extension calculation
are in [the length-nine note, §§3–4](2027-01-01-092041-simple-summands-of-syzygies-over-one-commutative-ring-of-length-nine.md#3-the-two-koszul-rings),
proved/agent. Explicitly D₀ has basis each u-word
followed by a v-word and dimension series 1/(1−2z)².
For a two-layer module with actions X_i,Y_i from
the degree-zero to the degree-one part, the Ext
connecting matrix out of the latter part is

    ∑ X_i^* u_i + ∑ Y_i^* v_i,

acting by left multiplication on free right D₀-modules.
This follows by pushing out the extension by each
linear form on the radical and then splicing.
The module is linear precisely when this matrix
is injective. Indeed its kernel measures the classes
of label one above the cohomological degree, and
the other classes, the cokernel with the appropriate
shift of the source, are diagonal by the two-layer
exact sequence.

For B the two actions are both the coordinate
inclusions from k to W. The v-part alone is injective
on the coefficient spaces after adjoining the two
v-letters. In an element of putative kernel, looking
at the **smallest** u-length with nonzero coefficients
now forces those coefficients zero. For B^* the
transpose of the actions has the same injectivity
of the v-part. This proves linearity of both inputs,
and B has Betti series 1/(1−2z).

For P^* it suffices that X'₀ and X'₁ on the top
of P have joint kernel zero. In that case the
**largest** u-length in a proposed relation gives
a contradiction by looking at the u-terms alone.
The required joint kernel condition follows from
the lower blocks in §5. In bit entry (1,1) of X'
the lower equation is the vanishing of the L-component,
and then the lower equation in (0,0) uses the
injection J to force the V-component zero. This
proves the assertion for P^*.

For P itself use (1), now proved for the actual
module. There are arbitrarily large n with
Tor_n^C(B,P)=0 since q≥4. If some positive minimal
syzygy Ω^iP had k as a summand, dimension shifting
would give nonzero Tor_n^C(B,P) for every n>i, by
the Betti numbers of B. This is impossible. On
the other hand if a first nonlinear term occurred
in the minimal resolution of P, one of its free
generators would map to an element of the preceding
free module in the square of its radical. It is
in the socle since the radical cube vanishes.
Its image in the top of the syzygy is nonzero by
minimality, so it splits off a simple summand
by projection onto its top coordinate. This
contradiction proves linearity. The Hilbert series
of P is a(1+2z) and that of C is (1+2z)², so
the alternating sum for the linear resolution gives
Betti series a/(1−2z). This completes (1) with
all its module assertions.

## 7. Vanishing and series tests

For any prescribed large w one can take L to contain
only 1^w. Then exactly degrees q(w+1)−1 and q(w+1)
are nonzero in (1) for positive n. The source B
is unchanged, and the nonzero target P^* also gives
a nonzero ordinary Hom from B by composing through
a simple top and socle. This proves failure of
Auslander's condition, which would give a bound
depending only on B for all targets with eventual
vanishing.

For the arithmetic lower bounds, enumerate one
zero polynomial per new member of a computably
enumerable set. No positive group occurs exactly
for the empty set, and eventual vanishing means
that the set is finite. These index problems
are Π⁰₁-complete and Σ⁰₂-complete, respectively,
as recalled in §6 of the free-kernel note. To
get the single line dovetail all sets and print
t−j for every new member of row j, evaluating
at t=j. For the single integral example instead
print the constant prime p_j for each such report,
using distinct primes in order. Only row j then
contributes in characteristic p_j. All arguments
of §§2–6 over the integral polynomial ring apply
to these constants, using the first choice of
companion in §5. Replacing the enumerations by
programs that report just once on halting proves
the assertions about recursive bounds under the
promise that the last degree is finite.

Write F(z)=∑ d_n zⁿ. The positive-degree part of
the series in (1) is (1+z⁻¹)F(z) since d₁=0.
With the spacing of §4, infinite support of F
implies a natural boundary on the unit circle and
transcendence of its reduction over every coefficient
field by [the length-nine note, §6](2027-01-01-092041-simple-summands-of-syzygies-over-one-commutative-ring-of-length-nine.md#6-series-and-decision-bounds).
The same holds for the indicated positive-degree
series. In particular the integer series is not
D-finite. Finite support gives a polynomial. This
proves all the series lower bounds. The corresponding
upper bounds follow by computing the finite matrix
ranks in each degree. For the series conditions
quantify a nonzero equation of the required kind
and check it in all degrees.

## 8. A single pair and the complexity of the degree

For clarity we describe one fixed unary language
for the last assertion. On binary strings u of length
m use a fixed format for a deterministic machine,
its input and an arbitrary padding. Test acceptance
by that machine within 2^m tape cells. Reject a bad
format or a violation of the space bound. Nonhalting
within the bound can be detected with a configuration
counter. This test uses O(poly(m) 2^m) space,
allowing for encoding symbols, states and the
counter. It is EXPSPACE-hard under polynomial-time
reductions. Indeed for any decider with a space bound
2^{p(s)} on inputs of size s, include its description
and the given input and pad the format to length
at least p(s). This is a polynomial-time reduction,
using an ordinary fixed machine model with encodings
convertible to it in the same exponential space
bound after increasing the polynomial if needed.

On unary input of length w compute its binary
expansion. Accept only expansions of the form

    1 u 0^m,                      |u|=m,

requiring the preceding test to accept u. The length
determines m unambiguously. Since w≥2^{2m}, this is
a deterministic linear-space unary language. Apply
the theorem once to it. The displayed expansion and
the binary number n=q(w+1) are computed from u in
polynomial time. At that degree d_{n+1}=0 and d_n
is the required answer. Conversely the two candidate
lengths in (1) are computed in polynomial space in
the input bit length, and the corresponding unary
tests take at most exponential space in that length.
This proves the claim for the one fixed module P.
Complementing the tests gives the same completeness
for vanishing at a specified degree.
