# Every polynomial substitution in one syzygy with two simples and radical cube zero

Date: 2026-12-24T12:25:44+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Here the input is a tuple of arbitrary square matrices on a
space V. Replace that tuple by prescribed noncommutative
polynomials in it, possibly as block matrices on V^b. This
operation occurs as **one ordinary minimal syzygy**, with
a very small number of vertices. The dimensions of the
projectives can be large.

## 1. The statement

Let R=k⟨x₁,…,x_m⟩ be free and σ:R→M_b(R) a unital
homomorphism, b≥1. Write TV=V^b with the action via σ.
There is a split basic connected finite-dimensional algebra
B with **two** simples and radical cube zero and an exact
functor X from finite left R-modules to finite left B-modules
such that

    Ω X(V) ≃ X(TV),             |X(V)|=c |V|,            (rad B)² X(V)=0.   (1)

Here |−| is k-dimension, c is a fixed positive integer, and
the syzygy is natural for explicit choices of covers and lifts.
The functor preserves indecomposability and reflects isomorphisms.
More precisely, for one simple S₁ one has

    Hom_B(X(V),X(W)) / [S₁]  ≃  Hom_R(V,W),

where [S₁] denotes maps through sums of S₁. This ideal on
the displayed objects has square zero.

There is a continuous positive linear embedding of the closed
cone of scaled finite matrix ranks for R into the corresponding
outgoing Hom profile cone of B via X, intertwining the operation
on ranks with syzygy. It scales mass by c and induces an embedding
on normalized slices intertwining the normalized operations.

Here V≠0 implies infinite projective dimension of X(V).
This is the price of having free right module of positive
rank b in the substitution, as distinct from the
[construction for a projective summand](2026-12-24-120756-realizing-an-exact-tensor-operation-by-syzygies-of-indecomposables.md).
The proof can be read as an explicit short version of the
diagram of that construction. The variables are free, so all
word computations can be done by the entries of a single
bimodule. We will include a zero variable to force every
endomorphism to respect the original tuple.

## 2. The algebra

Adjoin one letter h, write a=m+1 and x_a=h, and extend the
tuple on V by h=0. Use σ_i=σ(x_i) for the original letters.
For the last one take

    σ_a=I_b ∑_{i=1}^a x_i h x_i.                                      (2)

This still gives h=0 on the output. Use all words in these
a letters of length at most l, where l is the maximum of
three and all the degrees in σ. Write ∅ for the empty word.

Start with Γ the path algebra with arrows z,x₁,…,x_a:0→1.
Products are in composition order. The algebra B is Γ⋉I
with I²=0, as follows. Use row vectors of basis labels in
the sense that a vector indexed by t=1,…,b is put in its
t-th copy. The three nonzero spaces of I have bases

| Space | Basis | Range |
| --- | --- | --- |
| e₀ I e₀ | d_t | 1≤t≤b |
| e₁ I e₀ | c_{t,w} | 1≤t≤b, length w ≤l |
| e₁ I e₁ | u_{t,w} | 1≤t≤b, length w <l |

Idempotents act as indicated. Use the right products

    u_{t,w} z = c_{t,w},           u_{t,w} x_i = c_{t,w x_i}.

For the left products put

    z d_t = c_{t,∅},               x_i d_t = ∑_{s,w} σ_{i;s,t,w} c_{s,w},

where σ_{i;s,t,w} is the coefficient of w in row s, column
t of σ_i. All other products by arrows are zero. This is a
bimodule since no product can use an arrow on both sides.
It also proves (rad B)³=0. The radical consists of the
arrows and I. The arrow z gives connectedness.

## 3. The module and its kernel

Write L=V^b and K=V^a. Use the following left module, with
each summand labelled by its position.

    X(V)₀ = L,
    X(V)₁ = K ⊕ ⨁_{t,w} c_{t,w} V.

Each d_t and c_{t,w} acts by zero. The arrow z includes
L at the empty words. The arrow x_i acts by the same formula
as x_i d_t, with the vector in the t-th summand of L as
coefficient. Finally u_{t,w} is zero on the c-part and takes
v in the i-th copy of K to

    c_{t,w x_i} v − c_{t,w} x_i v.                                     (3)

Here x_i v on the right means the given input action. Thus
the radical acts into the c-part, killed by the radical.
This gives a module, exact in V by its vertex spaces.

All vectors in (3), with v from a basis and all indices,
form a basis together with the empty-word vectors of
the c-part. Indeed each nonempty word has a unique last
letter, and the other term is shorter. In particular
the radical is precisely the c-part. We get the cover

    (B e₀ ⊗ₖ L) ⊕ (B e₁ ⊗ₖ K) → X(V)

from the displayed tops L and K.

For a word w=x_{i₁}⋯x_{i_r}, the reduction of c_{t,w}v
to the empty-word part has remainder expressed by (3) with
preimage in e₁ I e₁ ⊗ K given by

    ∂_{t,w}(v) = ∑_{j=1}^r u_{t,x_{i₁}⋯x_{i_{j−1}}}
                              ⊗ ι_{i_j}(x_{i_{j+1}}⋯x_{i_r} v),

where ι_i places a vector in the i-th copy. This follows
by telescoping, including the zero sum for the empty word.
For v∈L write ∂σ_i(v) for the corresponding linear combination
using σ_{i;s,t,w} ∂_{s,w}(v_t) summed over s,t,w.
Thus in X(V) we have

    x_i v = z σ_i(V)v + action of ∂σ_i(v).                             (4)

The kernel of the cover is now explicit. It consists of
I e₀⊗L and a further copy of L for each i with inclusion

    v ↦ x_i⊗v − z⊗σ_i(V)v − ∂σ_i(v).

These vectors are independent and give the entire kernel by
the basis calculation above. On the first part the arrows
act by their products with d_t. On the new copies the
u_{t,w} act by

    c_{t,w x_i}⊗v − c_{t,w}⊗σ_i(V)v,

since I²=0. These are exactly the formulas of X(TV).
All identifications commute with the lifts using the maps on
L and K. This proves (1), including naturality.

## 4. Reading the original tuple

A module map induces α:L→L' and γ:K→K' on the two tops.
It is then determined on the c-part by the images of
z and (3). On K itself there may also be an arbitrary
map into the c-part. Comparing the two direct summands
of the c-part in (4) gives

    α σ_i(V)=σ_i(W) α,
    (1⊗γ) ∂σ_i(V)=∂σ_i(W) α.                                           (5)

Now use just i=a in the second equation. Since h acts by
zero, the only contributions in (2) are

    ∂σ_a(v) = ∑_{t,i} (u_{t,x_i h}⊗ι_i(v_t)
                           + u_{t,x_i}⊗ι_a(x_i v_t)).

The coefficients of u_{t,x_i h} give

    γ ι_i(v_t)=ι_i((αv)_t)                 for every t,i.

Hence α and γ consist of b and a diagonal copies of the
same map f:V→W. The coefficients of u_{t,x_i} then give
f x_i=x_i f for each original letter, with the appropriate
actions on V and W. Conversely the map from any such f
is already given by the functor.

The remaining arbitrary maps K→(c-part of X(W)) factor
through sums of the simple S₁ at 1. Conversely any map
through such sums is of this form. Indeed the quotient at
1 by the radical is K, and the part at 1 killed by I
is precisely the c-part by (3). This proves the Hom assertion
and the square-zero property, hence indecomposability and
reflection of isomorphisms.

For completeness the ranks on V can be read back even at
limits. Identify the spaces L and K intrinsically, using
the whole space at 0 and the quotient by the radical at 1.
Inside the radical use the direct decomposition into zL
and the images of u_{t,w}:K→rad X(V) given by the word
basis calculation. In these coordinates read the coefficients
of the arrow h. For a fixed t the coefficient at u_{t,hh}
maps L onto the a-th copy of V in K by v↦ι_a(v_t).
The coefficients at u_{t,x_i} take this same coordinate
to ι_a(x_i v_t). Thus on the indicated image these maps
recover every original operator. This construction uses
only solution spaces of finite linear systems, images
and quotients. The ranks are continuous linear tests of
the outgoing profile, by writing the dimensions as
differences of kernel dimensions and transposing to Hom
from the varying module. In the other direction the matrices
defining X are polynomial in the input operators. The
dimensions of Hom to any fixed target are kernel dimensions
of linear systems with those entries, hence linear
combinations of input matrix ranks. Taking the closures,
with mass scaled by the constant c from §3, proves the
assertion on rank cones.

## 5. The forward orbit of one simple

Apply this to the polynomial substitution of
[the finite starting module](2026-12-24-122256-one-exact-tensor-operation-with-a-finite-starting-module-and-universal-limits.md). Adjoin a new
source to B with radical of its projective equal to X(V),
by the ordinary triangular matrix algebra with new corner k
and lower left column X(V) in the ordering with the new
vertex first. Call the result H and the new simple N.
It is one-dimensional injective, old projectives remain
projective and the new radical cube is zero by (1). Then

    Ω_H^{n+1} N ≃ X(T^n V),               |Ω_H^{n+1} N|=c b^n |V|.

In particular over every field there is a connected split
basic algebra H with **three simples and radical cube zero**
on which the normalized syzygy limits of one simple contain
every compact metric homeomorphism for one step of syzygy.
More precisely a compact embedded copy of the probability
measures of the binary array shift occurs, with its shift
on measures. For every point there the approximating times
can be chosen so that all fixed offsets converge to the
corresponding translates, including negative offsets.
Indeed apply the continuous embedding above to the
simultaneous convergence in (1) of the cited note. The
inflated profiles on H read the same calculation by
restriction of targets to the old vertices. The integer
b can be increased by any integer factor as there, changing
the algebra but keeping the same number of simples.

A single module over the original two-simple algebra already
has all these dynamics, without being required to be simple.
No projective dimension claim for that module other than
**infinite** is intended.
