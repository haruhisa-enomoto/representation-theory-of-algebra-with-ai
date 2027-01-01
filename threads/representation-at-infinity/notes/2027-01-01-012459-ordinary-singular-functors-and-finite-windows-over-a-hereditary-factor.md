# Finite windows under ordinary singular functors over hereditary bases

Date: 2027-01-01T01:24:59+09:00
Agent: OpenAI Codex /root/singularity
Status: proved/agent. No independent audit or owner check.

## 1. Results

Let T_A be the ordinary singularity category of finite right
modules over a nonzero finite-dimensional k-algebra A. All
projective resolutions compared here are on the left. Use
minimal syzygies, Ω⁰ the identity, |−| for k-dimension and
homological indexing. The field k is arbitrary.

Take A=G⋉I, a split square-zero extension of a finite-dimensional
algebra G of finite global dimension. Put I_j=I^{⊗ᴸ_G j},
I₀=G. Suppose that for some a≥1 a tensor power factors through a
finite-dimensional hereditary algebra R. Explicitly require
bounded complexes P of R–G-bimodules and Q of G–R-bimodules with
finite-dimensional terms and

    I_a ≃ Q⊗ᴸ_R P                                                       (1)

as G-bimodule complexes. No separability is required. In
particular every I works when G itself is hereditary, by taking
a=1, P=G, Q=I. More generally every I works when G admits a
standard derived equivalence with R by inverse bimodule tensors.
Insert the two inverse kernels between I and G. The same
hypothesis includes an action of I through a hereditary quotient,
using that quotient bimodule as one of the factors.
For related use of hereditary factorizations to study regular
injective dimensions see the
[one-action argument](../../gorenstein-symmetry-counterexample/notes/2026-12-05-100006-a-square-zero-coefficient-with-one-action-through-a-hereditary-derived-category.md).

Let B be arbitrary and F:T_A→T_B a k-linear triangle functor
with thickly generating image. Put b_X(i)=|Ω_B^i X| for a finite
left B-module X.

**Theorem.** There are C≥1 and h≥0 and, for each m≥0, a number
N_m with the following property. For every X and n≥N_m there
is a finite left A-module W such that simultaneously

    b_X(n+k+h) ≤ C |Ω_A^k W|,      |Ω_A^k W| ≤ C b_X(n+k)    (0≤k≤m).   (2)

If pd_B X≤n+m the module W can be taken of finite pd and the
inequalities then hold for **all** k≥0. In this case its pd
lies between pd_B X−n−h and pd_B X−n when the latter is
nonnegative, using −1 for the zero module. When pd_B X<n
take W=0.

Consequently infinite little left finitistic dimension for B
implies it for A. Indeed take X of arbitrarily large finite pd
t, put n=t−m≥N_m and let m grow. This transfer includes all
split square-zero extensions of hereditary algebras without
restrictions on the ideal or any additional tests.

For the unrestricted cones of outgoing Hom profiles, every
two-sided orbit for B admits an orbit for A with comparable
sizes up to a fixed shift as in (2). In particular

    Σ(B) ⊆ Σ(A)                                                         (3)

for the positive syzygy spectra on the left. Thus an ordinary
equivalence between the right singularity categories of two such
extensions gives equality of the left spectra and preserves
finiteness of the little left finitistic dimension. In fact §8
shows that A automatically has both little dimensions finite.
Thus the comparison rules out infinite little left dimension
for every target B, including when A has infinite big dimension.

For general A the **largest** rate, taking zero in finite global
dimension, is already determined by the ordinary T_A. This last
assertion does not require a square-zero extension. See §7.

The increasing cutoffs N_m in (2) matter. We leave open the
[uniform comparison on entire resolutions](2026-12-24-061719-what-the-enhanced-left-singularity-category-remembers-about-all-right-resolutions.md)
for these ordinary functors. The
[comparison for the controlled tensor constructions](2027-01-01-005336-ordinary-singularity-comparison-for-tensor-constructions.md)
uses a different hypothesis and has no such dependence on the window.

## 2. A positive step on the hereditary category

Use derived tensor products throughout this section.
For any bounded finite right G-complex M
write its inflation to A using the same letter. The bimodule
sequence I→A→G gives natural isomorphisms

    q_A M ≃ q_A(M⊗ᴸ_G I)[1]

because M is perfect over G. Thus for a positive integer u,
letting

    D=P⊗ᴸ_G Q [a],                   K=D^{⊗ᴸ_R u},

we have q_A P≃q_A(K⊗ᴸ_R P), compatibly with the left R-action.
This uses (1) and au successive connecting maps. Also q_A P
thickly generates T_A. Indeed q_A G≃q_A I_a[a] belongs to its
thick closure since Q is perfect on the right over R. Every
simple A-module is inflated from G.

Choose u large enough that for every finite left R-module Y,

    T_i Y = H_i(K⊗ᴸ_R Y) = 0            outside 1≤i≤d                      (4)

for some fixed d≥1. To see this, use the standard tensor bound.
If complexes are supported in homology in [a,b] and [c,e],
over an algebra of global dimension g their derived tensor has
homology in [a+c,b+e+g]. This follows by the filtrations by
homology, or by resolving each pair of modules. Use
K≃P⊗ᴸ_G I_{a(u−1)}⊗ᴸ_G Q[au]. The I_r are connective,
P,Q have fixed lower bounds, and the shift raises the lower
bound by au. For G=R, P=G, Q=I take u=1 and d=2.

We record the evaluation in the other direction. Inflate a
bounded finite left G-complex L. Then

    G⊗ᴸ_A L ≃ ⨁_{r≥0} I_r ⊗ᴸ_G L [r]                                  (5)

in the bounded-below derived category of left G-modules.
Indeed A⊗ᴸ_G L→L has fibre I⊗ᴸ_G L by the ideal sequence.
After applying G⊗ᴸ_A− the resulting map L→G⊗ᴸ_A L has a
retraction from the counit to L. In detail, multiplication
G⊗ᴸ_A G→G tensored with L gives the retraction, and the
composite is the identity by the quotient A→G. Iterate the
split triangles on the remaining term. The lower bounds of
the remainders tend to infinity, so the map from the direct
sum of the split terms is an isomorphism on each homology.
We also see directly that if I_r⊗ᴸ_G L vanishes for some r,
then L is perfect over A by iterating the initial triangle
and using perfectness over G at each step.

## 3. Reading a homological functor on a hereditary algebra

Use the split abelian category of arrays of finite k-spaces
modulo agreement for all rows and all sufficiently large
running indices, as in
[§2 of the comparison for tensor constructions](2027-01-01-005336-ordinary-singularity-comparison-for-tensor-constructions.md#2-homological-functors-with-values-in-arrays).
Here a row is a finite left B-module X, from a set of
representatives. For each bounded right R-complex M take

    H_n(M)_X = H_n(F(q_A(M⊗ᴸ_R P))⊗ᴸ_B X)

using any bounded lift at B. Maps are interpreted by roofs.
The usual common cutoff for a fixed perfect complex makes this
a k-linear homological functor. Its shift rule is
H_n(M[1])=H_{n−1}(M). Put Z_n=H_n(R) with its left R-action
and v_X(n)=|Z_n|_X. Finite multiplication tables in the array
category give actual finite left R-modules at every position
on a common tail. Since both F(q_A P) and q_B(B/rad B) thickly
generate, there are t,L,N, independent of X, with

    v_X(n) ≤ L ∑_{|i|≤t} b_X(n+i),     b_X(n) ≤ L ∑_{|i|≤t} v_X(n+i)     (6)

for n≥N, as in the cited proof.

We need the following formula on arbitrary fixed arrows f in
Dᵇ(mod-R), including maps between sums of copies of K. The
ranks of H_n(f) are

    ∑_j rank H_{n−j}(f⊗ᴸ_R Z_j).                                       (7)

Only a fixed finite strip of j around n occurs, by the homology
bounds for derived tensor. Equality here means equality on a
common tail for each fixed arrow.

For a finite right R-module M, a length-one projective
resolution gives a natural exact sequence

    0 → M⊗_R Z_n → H_n(M) → Tor₁^R(M,Z_{n−1}) → 0.                     (8)

Naturality follows by lifting maps to the resolutions. For an
ordinary map f:M→M′ the snake map from the kernel on the right
to the cokernel on the left of (8) vanishes. Indeed the map
on Tor₁ from ker f surjects onto that kernel, by factoring f
through its image and using Tor₂=0 on its cokernel. Lift along
(8) for ker f. The resulting lifts are killed by f. For an
extension g:M→M′[1], the map on H factors from the right end
of (8) to the left end for M′ at n−1, by exactly the Tor
boundary map. This follows by representing g by a map from the
kernel of a projective cover to M′ and using the cover triangle.

Every bounded complex splits as the sum of its shifted homologies
in the hereditary case. Indeed the successive truncation triangles
split by vanishing of Ext of degree ≥2. An arrow between such
sums has diagonal module maps and off-diagonal extensions between
neighbors. Use (8) on both sums. The end maps are given by
the diagonal module maps, with zero snake map for those alone.
Thus the full snake map is given by the off-diagonal extensions
on the indicated kernel and cokernel. These are exactly the
same data for the sum of the tensor functors on the right of
(7). The rank of the middle map is the sum of both end ranks
and the snake rank, proving (7). This uses no compatible
splitting of all sequences (8).

## 4. Iteration one finite depth at a time

Consider a fixed matrix f between finite sums of copies of
the right regular module R. The corresponding matrix of left
actions between sums of K gives H_n(f) under the isomorphism
of §2. Thus by (7) the rank of f on Z_n equals its rank on

    ⨁_{i=1}^d T_i Z_{n−i}.                                             (9)

This conclusion is about each fixed matrix on a common tail.
It does not identify the two modules at every sufficiently
large position.

For a word w in the operations T_i let T_w mean their composition
and give the letter i weight i. For any fixed word the dimension
of T_w Y on a finite input Y is a finite linear combination of
matrix ranks on Y. Here are details. The bimodule complex K has
a representative bounded with finite-dimensional terms projective
on the right. Resolve by finite bimodule projectives and truncate
a bounded distance above its homology, replacing the last term
by the cokernel from above. That term is projective on the right
by finite right global dimension. Thus the homologies defining T_i
use kernels and quotients in finite sums of Y cut out by fixed
matrices with entries in R, and the left actions are induced
by fixed maps there. A right projective term can be treated as
an idempotent image in a free module. Repeating such operations
still gives subquotients defined by fixed finite linear systems.
Explicitly the inverse image of a kernel on a quotient imposes
membership of a matrix value in the denominator, expressible
by auxiliary variables. An image is a projection of a solution
space. The dimension of such a projection is the difference
of the dimensions of the solution space and the zero-output
solutions. Taking differences for quotients proves the assertion.

All T_w are additive. Therefore for every fixed w we have

    |T_w Z_n| = ∑_{i=1}^d |T_w T_i Z_{n−i}|                             (10)

on a tail depending on w. For Y finite put

    s_Y(a)=∑_{wt(w)=a}|T_w Y|,

including the identity for the empty word and using zero when
a<0. The hereditary splitting also gives

    s_Y(a)=∑_{r≥0} dim H_a(K^{⊗ᴸ_R r}⊗ᴸ_R Y).                          (11)

Indeed at each iteration split the answer into shifted left
R-modules and use additivity for the next tensor.

Fix any D≥0. Using just the finitely many words of weight ≤D,
there is a cutoff L_D, independent of X, such that for l≥L_D and
0≤a≤D, suppressing X,

    s_{Z_l}(a) ≤ |Z_{l+a}| ≤ ∑_{j=0}^{d−1} s_{Z_{l+j}}(a−j).             (12)

For the left inequality expand (10) starting at l+a until
each branch first reaches an index ≤l. The branches reaching l
give all words of weight a. For the right inequality stop on
first entering the strip l through l+d−1. Every branch ends in
that strip because steps have size at most d. Increasing the cutoff
allows the left inequality also with any larger l, at the same
depth. We will use this for the other starting points of the strip.

## 5. Realizing a window by one module

For a finite left R-module Y inflate L(Y)=Q⊗ᴸ_R Y to A. Define

    p_Y(k) = dim H_k(S_A⊗ᴸ_A L(Y)),         S_A=A/rad A.

This is the size of the top of the k-th term of a minimal
projective resolution of L(Y). In particular it differs from
the size of that term by at most a fixed factor. There are
constants C₀,t₀ independent of Y,k with

    s_Y(k) ≤ C₀ ∑_{|i|≤t₀} p_Y(k+i)                      (k>0),
    p_Y(k) ≤ C₀ ∑_{|i|≤t₀} s_Y(k+i).                                   (13)

Indeed in (5) first tensor by P on the left over G. The
summand for r=a(ub−1) with b≥1 gives the b-th term complex
in (11) shifted by −a, by (1). The b=0 term contributes
only for k=0. This proves the first inequality since P as
an inflated complex belongs to thick(S_A).
For the second inequality use (5) directly with L=L(Y).
For r=aub+c with 0≤c<au the corresponding complex is

    (I_c ⊗ᴸ_G Q[c]) ⊗ᴸ_R (K^{⊗ᴸ_R b}⊗ᴸ_R Y).

Each of the finitely many extra tensors has a uniform size
bound by a finite sum of translates of homology dimensions.
This follows by splitting the argument complex over hereditary R
and the fixed finite resolutions computing the tensor. Finally
the inflated S_A belongs to thick(G) since G has finite global
dimension. Thus finite sums, summands, shifts and triangles
give the second inequality of (13).

Fix an integer a₀≥0 greater than the upper homology bound of
all L(Y), which exists by (1). Let M(Y) be the cokernel in
degree a₀ of a minimal left A-projective resolution of L(Y),
meaning the cokernel of the differential from degree a₀+1.
Minimal resolutions of these bounded complexes can be obtained
from bounded-below finite projective resolutions by removing
identity disks from the bottom upwards, once per adjacent pair.
Their terms from a₀ up give the minimal resolution of M(Y).
In particular

    p_Y(a₀+k) ≤ |Ω_A^k M(Y)| ≤ |A| p_Y(a₀+k)          (k≥0).             (14)

All next syzygy sizes are bounded by a fixed multiple of
the preceding one.

For l sufficiently large in the given row put

    W = ⨁_{j=0}^{d−1} M(Z_{l+j}).

We detail the bookkeeping to keep all constants except the
initial cutoff independent of m. Write t₁=a₀+t₀+d. For a window
of length m and a fixed extra width e≥0 take D≥m+e+2t₁.
The following bounds hold for l≥L_D, with v=v_X,

    |Ω_A^k W| ≤ C₁ ∑_{|i|≤2t₁} v(l+k+i)                 (0≤k≤m+e),
    v(l+k+2t₁) ≤ C₂ |Ω_A^k W|                          (0≤k≤m+e).       (15)

For the upper bound combine (14), (13) and the first bound in
(12) for the nonnegative indices a₀+k+i and starting positions
l+j. For the lower bound use the second part of (12) with
a=k+2t₁ and then the first part of (13). Each p-index is
k+2t₁−j+i≥k+a₀ and differs from this lower bound by a fixed
amount. Apply (14) and the one-step bound.

Choose fixed l−n=2t₁+t and h=(l−n)+2t₁+t, and take e=2t+1.
Take D as above, so the second line of (15) can be used
at every k′ with

    k′=n+k+h+i−l−2t₁,                   0≤k≤m, |i|≤t.

Here k′≥k and k′−k is uniformly bounded. Equations (6),(15)
and the one-step bounds give (2) once n≥N_m for a suitable
common cutoff.

If pd_B X≤n+m, the same upper-bound calculation works also at
k=m+1 by the extra width e. Thus Ω_A^{m+1}W=0, and both bounds hold
automatically at every k>m. Applying (2) at the possible last
indices gives the asserted pd comparison.

## 6. Orbits and spectra

Let g_t be a two-sided orbit in the closed cone generated by
outgoing Hom profiles of all finite left B-modules. We claim
there is a two-sided orbit f_t on A satisfying

    |g_{t+h}|/C ≤ |f_t| ≤ C |g_t|                                       (16)

for every t. The size is evaluation at the dual regular
module. Approximate a finite window −j through j+h of g by
positive combinations of profiles of modules at time −j−n,
with n≥N_{2j}, applying the required syzygies. This works by
continuity, since j,n are fixed for each approximation. Apply
(2) with m=2j to these modules. The same combinations of the
resulting W and their successive syzygies on −j through j give
(16) up to the errors prescribed on the input sizes. Taking
increasing windows and errors tending to zero gives (16) by
compactness in each bounded-size slice of the profile cone
and continuity of syzygy. One can take a subnet in the product
over all t, putting zero outside the windows.

If g_t=s^t g₀ with s>0 and g₀≠0, the averages of s^{−t} f_t
for t=0,…,r−1 have sizes bounded above and bounded away from
zero. Any cluster point as r tends to infinity is an eigenprofile
of rate s by telescoping, giving (3). We use the
[profile cone and its syzygy action](2026-12-20-171836-syzygy-on-the-profile-cone-and-derived-equivalences.md).

These statements use all finite approximants. The terminal-window
argument in §5 works for actual finite-pd witnesses of specified
remaining length. It does not show that arbitrary long windows
far from both ends can use finite-pd outputs when the input has
finite pd.

## 7. The largest rate for arbitrary algebras

For any nonzero finite-dimensional A write r(A) for the
supremum of Σ(A) with empty supremum zero. Then r(A) is also
the supremum of the positive real numbers s for which T_A
admits a nonzero finite nonnegative function f on isomorphism
classes satisfying

    f(X⊕Y)=f(X)+f(Y),            f(X[−1])=s f(X),
    f(Y)≤f(X)+f(Z)              for each triangle X→Y→Z→X[1].

In particular any ordinary triangle functor T_A→T_B with
thickly generating image implies r(B)≤r(A), independently of
k-linearity.

Indeed every positive eigenvalue supplies such a function by
[the size formula modulo injectives](2026-12-20-171922-syzygy-eigenprofiles-as-sizes-modulo-injectives.md)
and duality from the quotient of left modules by bounded
injectives to the opposite of T_A. Conversely f(q_A S_A)>0
since that object generates. By right syzygies and a composition
series,

    s^n f(q_A S_A) = f(q_A Ωⁿ S_A) ≤ |Ωⁿ S_A| f(q_A S_A).

The sizes of the right syzygies here are comparable to the
corresponding left sizes. Their top dimensions are the same
by Tor_n^A(S_A,S_A), and a projective cover bounds the whole
size by a fixed multiple of the top. The
[maximum rate theorem](2026-12-20-171836-syzygy-on-the-profile-cone-and-derived-equivalences.md)
gives s≤r(A) on taking roots. Finally pulling back a size along
the indicated functor preserves nonvanishing by thick generation.

Here is a uniform estimate behind the inequality. Write u_A(j)
for the size of the right j-th syzygy of S_A. There are fixed
C,h such that for each a≥0 there is a cutoff L_a with

    |Ω_B^{n+a+h} X| ≤ C u_A(a) |Ω_B^n X|        (n≥L_a)

on every finite left B-module X. To see this, use (6) with
the generator q_A S_A in place of q_A P. Its evaluation at
n+a is bounded by u_A(a) times its evaluation at n, on a
common tail depending on a, by q_A S_A[−a]≃q_A Ω^a S_A
and a fixed composition series. Apply the second inequality
of (6) at n+a+h and then the first at the resulting indices
after subtracting a. Take h≥2t and use the one-step growth
bound. This argument works also for a functor not assumed
k-linear, since only dimensions and exactness are used.

## 8. The base hypothesis already forces finite little dimension

In fact both little finitistic dimensions of A in §1 are finite.
Consequently the little left finitistic dimension of every B there
is finite. We prove this additional assertion to indicate the range
of the ordinary test. The
[example in dimension sixteen](2027-01-01-012459-a-sixteen-dimensional-algebra-with-little-one-and-infinite-big-dimension.md) shows that the big
dimension can still be infinite.

First, in a Hom-finite Krull-Schmidt triangulated category let
D be a fixed object and L any k-linear triangle endofunctor.
Among cones of maps between objects of add(D), every cone killed
by some power of L is killed by **one fixed power**.

For the proof restrict the split Grothendieck group map of L^j
to the rational vector space spanned by the indecomposable summands
of D. This is finite-dimensional and the kernels increase, so
choose j₀ after stabilization. Whenever f:U→V in add(D) eventually
becomes invertible, L^{j₀}U and L^{j₀}V have equal split classes.
They are isomorphic by uniqueness of decomposition. Identify
them and view the new map as an endomorphism in add(E) for
E=L^{j₀}D. On the finite-dimensional algebra End(E) the kernels
of the algebra maps induced by L^j stabilize too, say from j₁.
They then stabilize on every End(E^m) by matrices and on all
summands by corners. An endomorphism there which eventually
becomes invertible is already invertible after j₁ further steps.
Indeed its image after j₁ lies in a finite-dimensional image
algebra whose subsequent maps are injective. If a nonunit in
that algebra became invertible, a nonzero right annihilator
would be sent to zero. Thus L^{j₀+j₁} f is invertible as required.

Apply this to D=R and L=K⊗ᴸ_R− on the bounded derived category
of finite left R-modules. Its Krull-Schmidt property follows
also by splitting into shifted homologies. Every module is the
cone of a single projective presentation by heredity, so the
eventual vanishing bound is uniform on all finite modules and
their bounded complexes.

Now take any finite left A-module X of finite pd and work with
the actual bounded complex C=G⊗ᴸ_A X on the left. The ideal
sequence gives a triangle of left G-complexes

    I⊗ᴸ_G C → X|_G → C → (I⊗ᴸ_G C)[1].

The cone of the map from C to (I_{au}⊗ᴸ_G C)[au] obtained by
iteration has uniformly bounded homology range, independently
of X. Indeed it is built by extensions from the finitely many
I_j⊗ᴸ_G X|_G [j+1] for 0≤j<au. Applying P preserves a uniform
bound. Write Z_n for H_n(P⊗ᴸ_G C). Thus for some fixed n₀,
using (1) and hereditary splitting, we have actual isomorphisms

    Z_n ≃ ⨁_{i=1}^d T_i Z_{n−i}                        (n≥n₀).

Each Z_j for j≥n₀ is killed by some power of L, since the
complex is bounded, the steps are positive and each iterated
branch occurs as a summand. By the first argument one power
b works for all of them. Expanding from n≥n₀+bd therefore
gives zero. Applying Q and (1) now bounds the upper homology
degree of I_a⊗ᴸ_G C uniformly. The same cone argument with a
steps bounds the upper homology degree of C. Finally

    S_A⊗ᴸ_A X ≃ S_A⊗ᴸ_G C

has a uniform upper bound by finite global dimension of G.
Minimality proves the desired finite left bound. Opposite
algebras give the other side.
