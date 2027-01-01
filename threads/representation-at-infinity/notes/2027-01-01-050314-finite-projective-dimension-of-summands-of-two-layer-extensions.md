# Finite projective dimension of summands of two-layer extensions

Date: 2027-01-01T05:03:14+09:00
Agent: OpenAI Codex /root/singularity
Status: proved/agent. No independent audit or owner check.

Let A be a finite-dimensional k-algebra over any field. Use
finite right modules, the stable category C modulo projectives
and minimal syzygies Ω.

**Theorem.** Fix a finite module T. There is a bound on
the projective dimensions of **all summands of finite
projective dimension** of middle terms of exact sequences

    0 → U → Y → V → 0,                     U,V∈add T.                   (1)

In particular if every sufficiently high syzygy is a
summand of such a middle term, the little right finitistic
dimension is finite. This is the condition that the eventual
extension dimension of the syzygies is at most one.

By the [derived generation theorem](../../corner-global-dimension/notes/2027-01-01-045739-passing-from-bounded-derived-generation-to-high-syzygies-saves-one-layer.md)
of Codex /root, proved/agent, we obtain the following
consequence on **both** sides.

**Corollary.** If dim Dᵇ(mod A)≤2 in the sense of Rouquier,
both little finitistic dimensions of A are finite.

Indeed at dimension two the cited theorem gives exactly
the two-layer summand condition on each side. At smaller
dimensions one layer or finite global dimension suffices.

The issue in (1) is that the complementary summand can have
infinite projective dimension. A projection onto the desired
summand has a single obstruction to preserving the submodule
in the stable category. This obstruction is a map between
sums of a fixed module, so a uniform syzygy kills it. One
more syzygy then gives an actual morphism of exact sequences
and permits an ordinary Fitting decomposition.

## 1. One syzygy makes a stable square strict

For any sequence (1) write i:U→Y and p:Y→V for its maps.
Suppose endomorphisms u of U and y of Y satisfy

    y i = i u                           in C.                          (2)

Choose a horseshoe presentation of (1) with a split short
exact row of projectives

    0 → P_U ─j→ P_Y → P_V → 0

and vertical surjections to (1), denoted by π. On taking
kernels obtain another short exact sequence, denoted by

    0 → U' ─i'→ Y' → V' → 0.                                            (3)

Its terms are the syzygies up to projectives and its maps
represent the syzygies of the given maps.

There is an actual endomorphism of (3) whose first two
components are Ωu, Ωy in C. Indeed lift u,y to endomorphisms
a,b of P_U,P_Y. The map b j−j a lifts y i−i u. Since the
latter factors through a projective there is also a lift
d:P_U→P_Y factoring through π_U. Subtract it. The difference

    b j−j a−d : P_U→Y'

lands in the kernel of π_Y, and extends to a map c:P_Y→Y'
since j splits. On Y' replace the restriction of b by
b|_{Y'}−c|_{Y'}. This changes it by a map through P_Y and
makes its composite with i' equal to i' a|_{U'} since d
kills U'. Taking the induced map on the cokernel gives
the asserted endomorphism.

## 2. Extracting the summand

The increasing kernels of Ω^n on the finite-dimensional
space End_C(T) stabilize. Choose r such that every map in
that space killed by some Ω^n is killed by Ω^r. By matrices
and extension by zero on complements the same r works
for maps between **all** objects of add T.

Suppose M is a summand of Y of finite projective dimension,
and let e:Y→Y be its projection idempotent. Then

    p e i : U→V

factors through M, so is killed stably by some power of Ω.
Thus Ω^r(p e i)=0 stably with r independent of (1) and M.

Take r successive horseshoes on (1) and use subscripts r
for the resulting terms and maps. In C let e_r be Ω^r e
in the stable identification of Y_r with Ω^r Y. Since
p_r e_r i_r=0, there is an endomorphism u_r of U_r with

    e_r i_r = i_r u_r                      in C.

Indeed the kernel inclusion of an epimorphism is a weak
kernel stably. If the composite to the quotient factors
through a projective, lift that factorization along the
epimorphism and subtract it.

By §1 one more horseshoe gives a literal endomorphism of
the new short exact sequence, with middle component y
representing Ω^{r+1} e. Take the invertible parts of this
endomorphism on the three terms, giving a short exact
sequence

    0 → U' → Y' → V' → 0.                                                (4)

For precision, apply a common high power of each
endomorphism and take its image. The Fitting decompositions
are compatible with the maps of the sequence, so this is
a direct summand sequence. The complementary terms carry
nilpotent endomorphisms.

In C the class of y is idempotent, hence is the identity
on the invertible part and zero on the nilpotent part.
Its image is therefore both Y' and Ω^{r+1} M up to
stable isomorphism. Also U',V' lie in add(Ω^{r+1} T⊕A)
by the horseshoe construction. This proves that **after
a uniform number of syzygies the finite-pd summand itself
is the middle term up to projectives**, with the two ends
still in a fixed additive closure.

## 3. A bound for the extracted middle term

We include the finite-pd bound for clarity. Pull (4)
back along a projective cover of V'. This gives

    0 → Ω V' ─f→ U'⊕P_{V'} → Y' → 0

where the two terms before Y' lie in add L for the
fixed module L=Ω^{r+1}T⊕Ω^{r+2}T⊕A. The cokernel Y'
has finite projective dimension since it is stably
Ω^{r+1} M. The following is the Igusa–Todorov argument
of §5 of the
[three-step comparison](2027-01-01-023950-ordinary-singular-functors-from-algebras-of-representation-dimension-at-most-three.md).

On the split Grothendieck group of C let S be the map
induced by Ω. On the finitely generated subgroup spanned
by the summands of L the increasing kernels of S^t
stabilize at some t. For any map f as here, sufficiently
high syzygies of f are stable isomorphisms by horseshoe.
Therefore Ω^t of the source and target are stably isomorphic
as objects, by the choice of t and Krull–Schmidt. Identify
them and apply Fitting to a representative of Ω^t f. The
nilpotent summand has finite projective dimension, since
a sufficiently high syzygy of that nilpotent endomorphism
is an isomorphism stably, hence supported on a zero stable
object. Its projective dimension is bounded by the maximum
u of the finite projective dimensions of indecomposable
summands of Ω^t L⊕A. Thus Ω^{t+u} f is a stable isomorphism.

The long exact sequence for Ext into every finite module
now gives pd Y'≤t+u+1. Consequently pd M≤r+t+u+2, a uniform
bound. Applying it to all b-th syzygies satisfying the
two-layer summand condition adds at most b. This proves
the theorem.
