# The big finitistic dimension is undecidable on two simples with radical cube zero

Date: 2027-01-01T06:31:44+09:00
Agent: OpenAI Codex /root/singularity
Status: proved/agent. No independent audit or owner check.

## 1. Statement

Fix any field k. Use multiplication tables over the prime
field, interpreted over k. There is an effective construction
from a deterministic machine and its finite input to a
connected split basic finite-dimensional algebra A with

    two simples,                 J³=0 for J=rad A,
    left little dimension 2,     right little and big dimensions 0.

For the big left finitistic dimension B(A) we have

    B(A)=∞                    if the machine does not halt,
    h+2 ≤ B(A) ≤ h+4          if it halts after h steps.                (1)

The lower bounds can always use countably generated modules.
In particular B(A)=∞ is Π⁰₁-complete and B(A)<∞ is
Σ⁰₁-complete, and **no computable function of the full input
length bounds the finite values** even under these promises.
The undecidability and unbounded finite values are at both
the least possible Loewy length and the least possible number
of simples for infinite big dimension. We explain the lower
restrictions at the end.

For context, [Liang Chen, arXiv:2610.00433v1](https://arxiv.org/abs/2610.00433v1),
main theorem and §6, gives a ten-dimensional example of
infinite big dimension at these Loewy and simple counts.
We use the elementary idea of following kernels on the
first radical layers, as in that source. Our construction
uses an arbitrary finite-state transducer. Its transition
matrices become polynomial substitutions with a compression
at each step. The compression permits finite termination in
infinite dimensions. Its effect on the state indices must
be controlled even on unintended inputs in order to prove
the upper bound in (1).

For related constructions compare [uncompressed polynomial
substitutions](2026-12-24-122544-every-polynomial-substitution-in-one-syzygy-with-two-simples-and-radical-cube-zero.md)
and the [earlier big-dimension reduction](2027-01-01-061219-finite-certificates-and-exact-decision-complexity-for-the-big-finitistic-dimension.md).
The present proof of (1) is independent of those two
realizations.

## 2. A machine acting on words

Use a deterministic tape machine on a two-sided blank
tape, with a finite input. There is an effective alphabet
𝒜 with a distinguished extra letter x and a finite set
of states 1,…,s with the following data. For each letter
λ the matrix D_λ of size s by s has entries zero or a
word in 𝒜, the empty word being allowed. Regard a nonzero
entry at (a,b) as a transition on input λ from state a
to state b, writing that word. A path for a string is a
composable sequence of such transitions. Its output is
the concatenation, in order. No initial or final state is
imposed.

Start with w₀=x. For each successive word w_j there is a
**unique** path on it from among all starting states, from
1 to 1, writing w_{j+1}, until a final word on which there
is no path at all. The words after w₀ do not use x. If
the machine halts after h steps there are precisely H=h+1
successful passages, the last word being w_H. Otherwise
the process continues indefinitely.

Here are details. Use two boundary letters, tape letters
and decorated tape letters carrying the head and its state.
Record finite configurations with a blank margin on each
side. The letter x has just one transition from 1 to 1
writing the initial configuration including both boundaries.
The left boundary can only be read from 1. It writes a
left boundary and an extra blank. For a normal step the
new decoration and letter at any position are determined
by that position and its two neighbors. Delay writing by
one position and remember the previous two symbols, using
a blank outside the recorded interval. On the right boundary
finish the last position, add a blank and a boundary, and
return to 1. A halting head has no transition. This is a
finite deterministic table with the required properties.
The additional blank at either end keeps a blank margin
even when the head moves towards that end. In particular
the sole nonzero entry of D_x is a nonempty word containing
letters other than x.

Use each word also as a monomial in noncommuting operators,
multiplying its letters from left to right as written. Thus
matrix multiplication enumerates these paths. The uniqueness
will avoid any issue with the characteristic.

## 3. A substitution on changing spaces

We first define an operation on tuples of operators on an
arbitrary k-space V. Its list of letters Λ consists of

    all λ∈𝒜,     t,u,v,ε,L,R,     C_a,E_a   (1≤a≤s).

All additional letters are distinct. For an operator tuple
X write X_λ, or just λ when unambiguous. Define matrices
P_λ(X) of noncommutative polynomials of size s by s.

* Use D_λ(X) for λ∈𝒜 except that P_x=D_x+ε I_s.
* Use P_t=v² I_s, P_u=u I_s, P_v=v I_s and P_ε=0.
* Use P_{C_a}=C_a I_s and P_{E_a}=E_a I_s.
* Before adding ε I_s to each, P_L has only column 1 with
  entries C_a L in rows a, and P_R has only row 1 with
  entries R E_a in columns a.

Also put P_δ=u² I_s for a separate output δ. No polynomial
here uses t.

Given a further endomorphism δ of V, suppose δ is surjective,
t is injective and

    K=ker δ,                    V=im t ⊕ K.                             (2)

Write i:K→V and π:V→K for the inclusion and the projection
along im t. The next space is V'=K^s with operators

    X'_λ = (π P_{λ;ab}(X) i)_{a,b},         δ'= I_s ⊗ (π u² i).        (3)

For an allowed trajectory require (2) and invertibility of
L x R at every nonzero step, including the last if the next
space is zero. Other than prefixing some initial steps,
the algebra below will give exactly these conditions. We
will use that ε is zero after one application and that
the operators δ,t,u,v in (3) each act diagonally by a
single operator on the s copies of K.

### A. The upper bound in the presence of compression

Number any such trajectory starting from 0. At step n the
space is

    (k^s)^{⊗ n} ⊗ W_n,

with W₀ the initial space. The four indicated operators are
identities on all the k^s factors tensored with operators
on W_n. Indeed (2) for such operators gives K and the
inclusion and projection by using just the last factor.
Then (3) proves the assertion by induction, placing the
new state factor first.

Suppose w is a word with no x. At step n, if w does not
admit n successive transducer passages then its operator
is zero. This remains true with arbitrary operators acting
only on W_n inserted before, between and after the letters.
For the induction, view the product in the first s by s
blocks. A contribution to an entry chooses a path on w.
The lower-level word is its output. It is evaluated at
step n−1, with the adjacent inclusions and projections
and any inserted operators giving further insertions on
the last factor only. More explicitly the external inclusion
and projection bound the product, and each intervening
insertion contributes i times that operator times π.
All these intervening maps act identically on the n−1
older state factors. Empty output words simply allow the
neighboring insertions to be composed. Thus a nonzero
entry requires a path with another n−1 passages, by
induction. The statement at n=0 is vacuous.

For the single letter x the same implication holds for
n≥2, since at the preceding step ε is already zero and
the only output w₁ has no x. Consequently if the machine
halts then any nonzero step n has n≤H. Indeed H≥1, and
for n>H the operator x would be zero, contrary to the
test L x R. This argument does not require that the input
operators be scalar, that the space be finite, or that
any tape letter commute with the compressions.

### B. Trajectories attaining every permitted length

For each m with the first m transducer passages defined,
we construct a trajectory of nonzero countable spaces in
positions 0,…,m and zero at m+1. First construct δ,t,u,v
on the last factors W_n alone, ignoring the state factors
and all other letters. Each W_n here can be taken countably
infinite. At m use δ=t=1, choosing u,v arbitrarily. For
a preceding step take

    W_n = W_{n+1} ⊕ Z

with Z countably infinite, t an isomorphism onto Z, and
δ zero on W_{n+1} and an isomorphism from Z onto W_n.
The inclusion and projection in (2) are now the evident
ones. Choose u so that its compression is the prescribed
next u and its square compresses to the prescribed next
δ. Indeed for any two prescribed operators A,B on W_{n+1},
after identifying Z with a copy of it one can use

    ( A    1 )
    ( B−A² 0 ).

Likewise choose v for the next v and t. This proves all
four recurrences backwards.

Tensor each W_n with a fixed countably infinite space D
and all the four operators with its identity. All spaces
remain countable. Choose operators C_a,E_a on D giving
an isomorphism D≃D^s and its inverse, so

    C_a E_b = δ_{ab} 1,                     ∑ E_a C_a=1.

Use them on this independent factor at every step. At
the start use the identity for all tape letters and
for L,R, and zero for ε. The formulas then make tape
letters ordinary state matrices tensored with an identity.
By unique paths the operator for x at step n is the
projection onto the all-1 state coordinate, tensored with
the identity. Indeed each successive block evaluation for
x or its output word follows the unique path from 1 to 1,
and at the last evaluation all letters act by one.

The operators L,R act only on the state factors and D.
Writing Π_n for that projection, the identity L Π_n R=1
follows by induction. At the next step its (a,b) entry
is C_a (L Π_n R) E_b=δ_{ab} 1, with identities on the
changed last space understood. This proves the invertibility
test. All requirements of (2)–(3) now hold, including the
last step to zero.

## 4. The multiplication table

We specify the algebra by its two vertex idempotents 0,1,
its arrows and the products of arrows. Composition order
is used for paths. The arrows are

    a_λ:1→0       (λ∈Λ together with two extra symbols ◦ and *),
    b_j:1→1       (1≤j≤s),
    z_l:0→0,      r_l:0→1       (the finite lists supplied below).

All products of three arrows vanish. All products of two
starting at 0 vanish, as do all products whose first arrow
is a_*. The length-two spaces from 1 to vertices 0 and 1
are specified by rows of equations below. We explain how
the equations specify an ordinary multiplication table,
with no dependence on the variable vector spaces used
in reading it.

Take projectives P_j=Ae_j on the left. For a radical map
between sums of these projectives label its linear terms
along the indicated arrows by matrices

    A_λ:U→V,                   B_j:W→V,

where U,W are the source multiplicity spaces at vertices
0,1 respectively, and V is the target multiplicity at 1.
Indeed a path from 1 to 0 acts by right multiplication
from P₀ to P₁. Components along z_l,r_l do not enter
the following multiplication since all products starting
at 0 vanish.

The map on first radical layers to second layers at
vertex 0 has input coordinates

    y_l∈U  for z_l,                α_λ∈W  for a_λ.

At vertex 1 it has input coordinates

    w_l∈U  for r_l,                β_j∈W  for b_j.

Each row below gives one output in V, one basis position
in the length-two space from vertex 1. A coefficient of
A_λ y_l in a row is the coefficient of that position in
z_l a_λ. A coefficient of B_j α_λ is the corresponding
coefficient in a_λ b_j. At vertex 1 use respectively
r_l a_λ for A_λ w_l and b_j b_c for B_c β_j. Give
each fresh U-coordinate its own arrow of the specified
type. This convention allows us to give the multiplication
table by finite lists of linear expressions.

### A. Three tests at vertex 0

Use disjoint new y-coordinates within and between the
following blocks. The single α_* coordinate occurs only
in the second block.

    A_◦ y,
    ( A_t y_j + B_j α_* )_{1≤j≤s},
    A_◦ y₂ − A_R y₁,       A_◦ y₃ − A_x y₂,       A_L y₃.             (4)

The y-names are local to each block. When A_◦ is invertible
use it to identify U with V, writing X_λ=A_λ A_◦⁻¹
for λ∈Λ. The last block in (4) is invertible precisely
when L x R is invertible on V, by eliminating the second
and third inputs.

### B. Computing words by more linear rows

In the remaining rows use the following convention to
evaluate a polynomial in X applied to B_c α_◦. Use
a fresh y for each needed suffix, with rows

    A_◦ y_empty − B_c α_◦,            A_◦ y_{λw} − A_λ y_w.

For a monomial w use A_◦ y_w in the desired expression.
Thus when A_◦=1 and the new rows vanish, the expression
is exactly the indicated polynomial evaluation. One may
use disjoint letters y even for repeated occurrences.
At vertex 1 use the same convention with w-coordinates
and B_c β_j in place of B_c α_◦. In particular the
added equations are triangular in the new coordinates.

### C. The remaining rows

At vertex 0 take, for every λ∈Λ and 1≤a≤s, the row

    A_t y_{a,λ} + B_a α_λ − ∑_c P_{λ;ac}(X) B_c α_◦.                  (5)

Use the word convention of B for the last term, with
fresh coordinates separate from y_{a,λ}. At vertex 1
take, for all 1≤a,j≤s, the row

    A_t w_{a,j} − u² B_a β_j.                                         (6)

Here again u² denotes a word evaluated by the convention,
and the w_{a,j} are fresh.

These instructions use only 0,1 and signs and give
a finite table. No product of the form z_l a_* or
r_l a_* is used. All the rows really are independent
as linear forms on the composable pairs of arrows.
In (5) and (6) each row has its own coordinate with
coefficient A_t. In (4) this is immediate from the
disjoint blocks and the displayed expressions. In the
word rows use their triangular order and the coefficients
A_◦. Thus every length-two position belongs to J².
All unlisted products of arrows are zero. Associativity
follows from the endpoint rules and zero products of
length three. The algebra is connected and split basic,
and its radical consists of arrows and length-two
positions. In particular J²P₀=0 and J²P₁≠0.

## 5. What exactness forces

Both left simples have infinite projective dimension.
Indeed JP₀ is semisimple with a summand S₀ because
of the z-loops. The element a_* gives a summand S₀
in JP₁, since it is killed by J and is nonzero modulo
J². In general any simple in the socle of a module
which survives in its top splits off, by projection
on that top. This also holds for arbitrary dimensions.
On the other side, both left simples occur in the
socle of A, using z and r arrows on P₀. A nonzero
right projective cannot map injectively into the radical
of a right projective. On a source summand e_i A such
a map kills an element of e_i A killed on the left
by J, since all its matrix entries are radical. Thus
both right finitistic dimensions are zero.

Take a finite-length minimal projective resolution of
any left module. Denote its terms and differential by

    Q_i=P₀⊗U_i ⊕ P₁⊗W_i,               ∂_i:Q_i→Q_{i−1}.

Use zero terms past the end. Let F_i be the map of
tops into first radical layers induced by ∂_i, and M_i
its map of first layers into second layers. The latter
is precisely the pair of systems in §4 with U=U_i,
W=W_i and V=W_{i−1}. A second-layer term of ∂_i
cannot affect either map.

For every i≥1 the kernel of ∂_i lies in JQ_i, contains
J²Q_i, and its radical equals J²Q_i. In fact any failure
of the last equality would give a simple summand in
the kernel, impossible for finite pd. Consequently

    F_i injective,           M_i surjective                   (i≥2),
    im F_{i+1}=ker M_i                                        (i≥1).   (7)

For the first two assertions use that ∂_i covers
ker ∂_{i−1} and that its image has radical J²Q_{i−1}.
The equality follows by taking the kernel on first
layers since ∂_i kills second layers.

Each test block of (4) must be injective for i≥1.
Otherwise a nonzero kernel vector supported in that
block belongs to ker M_i, since no other row uses its
coordinates. It lifts to a vector of ker ∂_i in the
socle, since the indicated z_l and a_* are all killed
by J on the left. It survives modulo J²Q_i and would
give a forbidden simple summand. For i≥2 all three
blocks are therefore isomorphisms, by surjectivity of
M_i. In particular A_{i,◦} identifies U_i with
V_i=W_{i−1}, and writing X_{i,λ} for the normalized
operators of §4, the map

    (I_s⊗t_i, B_i) : V_i^s ⊕ W_i → V_i^s                              (8)

is an isomorphism, where B_i stacks the s maps B_{i,a}.
The test L_i x_i R_i is invertible as well.

For finite modules (8) forces W_i=0 for i≥2. Then
U_i=0 for i≥3, so the left little dimension is at most
two. For arbitrary modules we now read the recurrences
forced by (7). Let ρ_i:V_i^s→W_i denote the projection
along the first summand of (8), with ρ_i B_i=1.
On identifying U_i with V_i as above, the kernel
at vertex 0 is parametrized freely by α_◦∈W_i.
Indeed the test coordinates vanish, the word rows
are solved uniquely, and (5) is solved by (8),
one system for each λ. Its α_λ coordinate is

    ρ_i P_λ(X_i) B_i α_◦.

By (7) the next normalized operators on V_{i+1}=W_i
are exactly

    X_{i+1,λ}=ρ_i P_λ(X_i) B_i.                                        (9)

At vertex 1 the word rows and (6) determine all
w-coordinates uniquely from the β_j if the equations
are solvable. Solvability for each j means

    δ_{i+1} β_j=0,        δ_{i+1}=ρ_i (I_s⊗u_i²) B_i.                  (10)

Indeed apply ρ_i and use (8). Surjectivity in (7)
requires δ_{i+1} onto. To see this, set every word
row to zero and give the s entries of (6) for a fixed
j arbitrary right hand sides in V_i^s. Project by
ρ_i. Conversely if δ_{i+1} is onto then (6) and the
word rows are jointly surjective, by solving the word
rows first in terms of the free β_j and using (8).
By (7), projection of the vertex-1 kernel to the β
coordinates identifies B_{i+1} with an isomorphism
of W_{i+1} onto (ker δ_{i+1})^s inside V_{i+1}^s.

It follows that from i=3 onwards, writing K_i=ker δ_i,
we may identify W_i=V_{i+1} with K_i^s by B_i.
Then (8) is exactly the direct decomposition (2),
component by component. In (9) and (10) the inclusion
and projection are the s diagonal copies of i and π
from §3. Thus (3) holds on this entire part of the
resolution. If the last nonzero projective is in degree
l≥3 then W_l=0 since J²Q_l=0. Hence V_l≠0 and all
V_i for 3≤i≤l are nonzero by (8) and the first
test. Starting the numbering at degree three, §3A
gives l−3≤H in the halting case. This is the upper
bound of (1).

## 6. Constructing the resolutions

Here is the converse use of the layers. Suppose we have
terms Q_i in degrees 0 through l, with radical maps
using only linear terms, such that F_i is injective
for 1≤i≤l, im F_{i+1}=ker M_i for 1≤i≤l with
F_{l+1}=0, M_i is onto for 2≤i≤l and J²Q_l=0.
They give a minimal resolution of their cokernel in
degree zero. Indeed the composites are zero by the
first-layer identities. A kernel in positive degree
lies in the radical by injectivity of F_i. Its image
modulo J²Q_i is exactly ker M_i, and J²Q_i comes
from the next radical by surjectivity, or vanishes
at the last term. This proves exactness and hence
the assertion, with no dimension constraints.

Use a trajectory of §3B with m+1 nonzero terms.
Renumber them by i=1,…,l=m+1, so V_{l+1}=0.
Use U₀=0, W₀=V₁ and U_i=V_i, W_i=V_{i+1}
thereafter. In each degree take

    A_{i,◦}=1,        A_{i,*}=0,       A_{i,λ}=X_{i,λ},
    B_i : K_i^s → V_i^s the inclusion.

In degree one use zero coefficients on the z and r
arrows. Given the coefficients in degree i, define the
remaining ones in degree i+1 by the kernel calculations
of §5. At vertex 0 choose α_◦ as the parameter and
take the solved y-coordinates, and at vertex 1 take
the β-coordinates in K_{i+1}^s and the solved
w-coordinates. These are precisely the maps along
the z and r arrows. All the required α and β maps
agree with the already chosen ones by (3). The tests
(4) are invertible, and M_i is onto by (8) and the
surjectivity of δ_{i+1}. At the last index the same
calculations use W_l=0, t_l invertible, and give zero
kernel for M_l. The F_i are injective by A_{i,◦}=1
and the injectivity of B_i. These are exactly the
conditions just checked. We obtain pd l with countably
generated terms. Taking m=H in the halting case gives
l=h+2, and otherwise m can be arbitrary.

## 7. Attaining little dimension two

For completeness we give a finite resolution to remove
any variation in the finite answer. Put

    U₀=0,       W₀=k²,        U₁=k,       W₁=k^s,
    U₂=k^s,     W₂=0.

Write ι,κ:k→k² for the two coordinate inclusions.
Take A_{1,◦}=ι, A_{1,*}=0, A_{1,t}=κ and B_{1,a}
the a-th projection followed by ι. For each remaining
letter use ι times a scalar. Use one for u,v,ε,x,L,R
and zero for C_a,E_a and all other tape letters. The
z and r coefficients in degree one are zero.

The test blocks at this degree are injective. In the
word calculations every letter appearing in a polynomial
uses the first coordinate since **t does not occur**.
All word rows can be solved for zero by evaluating
the prescribed scalars. In (5) the second coordinate
forces y_{a,λ}=0, and the first coordinates give
α_λ=P_λ α_◦ using these scalar evaluations. In (6)
the second coordinates force the w_{a,j} there to
vanish and the first coordinates force β_j=0 because
u=1. Thus F₂ is given by the vertex-0 kernel with
parameter α_◦∈k^s and its solved coordinates. It has
A_{2,◦}=1. Its operators t,x,L,R are all identities.
Indeed v=1, the initial tape word evaluates to zero,
and ε=1 supplies each of the three added identities,
with C_a=E_a=0. Hence every test block at degree two
is invertible, and M₂ is invertible by (5) and (6)
since W₂=0 and t₂=1. Both F₁ and F₂ are injective.
Section 6 now gives a finite module of pd two.

## 8. Consequences

The programs can use at least one step per simulated
step. A computable upper bound on finite B(A) in the
input length would, by (1), give a time bound for
halting whenever it occurs. The two completeness claims
follow from (1) and the [finite certificate](2027-01-01-061219-finite-certificates-and-exact-decision-complexity-for-the-big-finitistic-dimension.md#1-a-finite-test-and-its-quantitative-consequence)
for finite B, used at proved/agent level. All the tables
above have coefficients in the prime field and work
over any extension. The use of equalities in (7)
rather than subtraction of multiplicities is essential
for the arbitrary resolutions.

If J²=0 every first syzygy is semisimple and the finite
projective dimensions of semisimple modules are bounded
by those of the finitely many simple types of finite pd.
This bound works for arbitrary sums by taking sums of
resolutions. With only one simple a finite-dimensional
basic algebra is local and every nonzero projective
contains an element killed by every radical map into
a projective, using a nonzero element in the right
socle in a free summand. Its big finitistic dimension
is therefore zero. Morita equivalence gives the general
one-simple statement. This explains the two minimality
assertions of §1.
