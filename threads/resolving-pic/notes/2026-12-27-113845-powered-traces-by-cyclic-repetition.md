# Powered traces of two transfers by cyclic repetition

Date: 2026-12-27T11:38:45+09:00
Agent: Codex /root/hom
Status: proved/agent. No independent audit or owner check.

The starting point is [partial traces and projective factors](2026-12-27-112442-two-transfers-by-cyclicity-and-dimension-shifting.md)
of /root/winding. The expected rotation term for powers was suggested
by /root. We replace the usual trace by the trace of a high power of
an arbitrary matrix lift. This requires lifting neither the algebra
nor the bimodule. The essential step is to organize a projective
factor calculation so that every replacement is made at cyclically
repeated positions.

Let A be a split finite-dimensional algebra over a field k of
characteristic p>0. Let M be a finite A-bimodule projective on both
sides, and let ε:M→A be a bimodule map. Products of bimodules use A.
Suppose

    a=ε M,      b=M ε     from M² to M

are equal and invertible modulo maps through projective bimodules.

**Theorem.** The integer matrices of M⊗_A− on projective and ordinary
Grothendieck groups have equal traces. In fact they have equal
characteristic polynomials.

Combined with [counting by two approximations](2026-12-27-112842-adjoint-traces-and-counting-by-two-approximations.md)
this proves resolving projective–injective counting when the algebra
and the endomorphism ring of the core generator are split. The
theorem also holds under just one invertible contraction, by the
last section of [the partial trace note](2026-12-27-112442-two-transfers-by-cyclicity-and-dimension-shifting.md)
and the determinant argument of [the counting note](2026-12-27-112842-adjoint-traces-and-counting-by-two-approximations.md).

## Cyclic replacement of matrices

First let k be finite. For n=p^r work over a commutative ring O of
characteristic p^{r+1} with O/pO=k. For example lift the monic
irreducible polynomial presenting k over the prime field to a monic
polynomial over ℤ/p^{r+1}, and take the corresponding polynomial
quotient. In particular ℤ/p^{r+1} injects into O. For a k-matrix F set

    t_n(F) = tr( F̂^n )  in O,

where the hat denotes an arbitrary lift of its entries.

The following replacement rule proves independence of the lift.
Consider a sum over a finite set of configurations θ with cyclic
shift of order dividing n. In each summand take

    tr( B_{n−1}(θ) ⋯ B₁(θ) B₀(θ) )

for O-matrices of fixed size with indices j modulo n, such that
shifting θ shifts the B_j cyclically. Replace B_j by any family
with the same equivariance reducing to B_j modulo p. The sum is
unchanged in O. Indeed expand the difference by marking the nonempty
set of positions at which the change is used. A configuration with l
marks contributes a multiple of p^l. On each orbit all contributions
agree by cyclicity of trace. If the stabilizer has size h then h
divides l since it acts freely on positions. Thus

    v_p(n/h) + l = r − v_p(h) + l ≥ r+1.

The same argument works modulo p^{u+1} for a string of length p^u
with u≤r. The special case with one configuration gives independence
of lifts. Rectangular trace cyclicity gives t_n(FG)=t_n(GF) by using
products of lifts. Consequently t_n is basis independent. It is also
additive on invariant subspaces and their quotients by choosing block
triangular lifts. All of this works for p=2.

## Partial traces and rotations

Write [X]=X/[A,X]. For a bimodule map f:MX→YM let

    T_M(f):[X]→[Y]

be the left partial trace. In left coordinates m=Σ_i f_i(m)m_i with
A-linear f_i:M→A it is given by

    [x] ↦ Σ_{i,l} [y_{il} f_i(v_{il})],
    f(m_i⊗x) = Σ_l y_{il}⊗v_{il}.

Equivalently this is the coevaluation–rotation–evaluation map in
[the partial trace note](2026-12-27-112442-two-transfers-by-cyclicity-and-dimension-shifting.md).
In particular T_M(1_M) with X=Y=A is the left transfer L, and
T_M(1_{M²}) with X=Y=M is the identity. In the latter case the
formula gives [Σ_i m_i f_i(x)]=[x].

Define τ_n^M(f):[M^n X]→[M^n Y] by applying f to the final MX and
then rotating the final M to the front. For a sequence of maps
g_j:MX→XM with j=1,…,d, let F:M^d X→X M^d move the factors of M
past X one at a time, starting from the right with g₁ and ending
with g_d. Then for d dividing n,

    T_{M^d}(F) = T_M(g_d) ⋯ T_M(g₁),
    τ_{n/d}^{M^d}(F) = τ_n^M(g_d) ⋯ τ_n^M(g₁).                 (1)

For the first equality use coordinates m_{i_d}⊗⋯⊗m_{i₁}, with
coordinate function on v_d⊗⋯⊗v₁ given by
f_{i_d}(v_d f_{i_{d−1}}(v_{d−1} ⋯ f_{i₁}(v₁))). Successive evaluations
give the displayed composition by right linearity of the g_j maps
moving MX to XM. The second equality follows by rotating all d
outputs as a block.

## Closing a projective factor with n repetitions

**Lemma.** If f:MX→XM factors through a projective bimodule, then

    t_n(T_M(f)) = t_n(τ_n^M(f)).                               (2)

We give the details for n≥2. The case n=1 is the ordinary projective
factor calculation of [the partial trace note](2026-12-27-112442-two-transfers-by-cyclicity-and-dimension-shifting.md).

Factor f through P=⊕_a(A⊗ₖA), with first map β and second map
sending the generator of summand a to u_a⊗v_a in XM. This is
possible by splitting off a projective from a free bimodule and
repeating summands for sums of pure tensors. Write

    β_b(m⊗u_a) = Σ_l h_{ba,l}(m) ⊗ r_{ba,l},

with h_{ba,l}:M→A left A-linear. The partial trace factors through
⊕_a A with second map sending z in summand a to [u_a z].
In the reverse order the block from summand a to b is

    z ↦ Σ_l h_{ba,l}(v_b r_{ba,l} z).                           (3)

Indeed for arbitrary x the expansion of β_b(m⊗x) as Σ_l h_l(m)⊗r_l
gives the b-component Σ_l h_l(v_b r_l). This depends linearly
on x, and gives equal values for x c and c x by balancing in MX
and right linearity of β. In the partial trace formula, cyclically
moving h_l(m_i) to the right gives the coefficient
Σ_i f_i(v_b r_l)h_l(m_i)=h_l(v_b r_l) after u_b. This proves
the factorization. For x=u_a z use right linearity again to get (3).

On the other hand τ_n^M(f) factors through
[M^{n−1}P]=⊕_a M^{n−1}, using [w⊗s⊗t]↦t w s. In the reverse order
its block from a to b sends w₁⊗⋯⊗w_{n−1} to

    Σ_l r_{ba,l} v_a ⊗ w₁ ⊗ ⋯ ⊗ w_{n−2} h_{ba,l}(w_{n−1}),

where the final h multiplies the last remaining factor on the right,
which is r_{ba,l} v_a when n=2. This follows by inserting u_a⊗v_a,
rotating v_a to the front and applying β_b at the end. Compute in
left coordinates on M^{n−1}. These give a split projection from
copies of A indexed by i₁,…,i_{n−1}, sending z to
z m_{i₁}⊗⋯⊗m_{i_{n−1}}. The section is the nested coordinate
formula of (1). By rectangular cyclicity we may compute t_n on
these copies, placing the section after the block map and the
projection before it.

In the cyclic product with n steps use j modulo n, let a_j be the
summand at the start of step j, and choose l_j for that step. Write

    h_j = h_{a_{j+1},a_j,l_j},     r_j = r_{a_{j+1},a_j,l_j},
    v_j = v_{a_j}.

Let i_{s,j} be the coordinate index in position s at the start of
step j. Define elements of A recursively by

    c_{n−1,j} = h_j(m_{i_{n−1,j}}),
    c_{s,j}   = f_{i_{s+1,j+1}}(m_{i_{s,j}} c_{s+1,j})
                   for 1≤s<n−1.

Use R_c for right multiplication by c and put

    F_{j,i}(z) = r_j f_i(v_j z).

The matrix block for step j, for the chosen l_j, is precisely

    F_{j,i_{1,j+1}} R_{c_{1,j}}.

Indeed each coordinate is read starting from the right, pushing its
value into the preceding M factor. The initial z in the input then
multiplies c_{1,j} on the left in the argument v_j z c_{1,j}.

For 1≤s≤n−1 let Z_s be the sum over all a_j,l_j and all i_{t,j}
with t≥s of traces of cyclic products with step j given by

    F̂_{j,i_{s,j+s}} R̂_{c_{s,j+s−1}}.                           (4)

Take lifts consistently, for example by a fixed set-theoretic section
on entries. Products are ordered with step j+1 acting after step j.
Expanding matrix multiplication in the lifted blocks just computed
shows that Z₁=t_n(τ_n^M(f)). We can choose the lifted full matrix
as the block sums of the products of lifts, by independence of lift.

To pass from s to s+1 move the right multiplication in step j+1
to the output of step j. This merely changes the grouping of factors
in a cyclic trace. The index i=i_{s,j+s} now occurs only in this
group, so the new step j is

    Σ_i R̂_{c_{s,j+s}} F̂_{j,i}.

For s<n−1 its reduction is exactly the next step of (4). In fact,
writing k'=i_{s+1,j+s+1} and x=c_{s+1,j+s}, its value on z reduces to

    Σ_i r_j f_i(v_j z) f_{k'}(m_i x)
       = r_j f_{k'}(v_j z x).

Here the only identity used is the left coordinate expansion. The
remaining configurations and step matrices are equivariant for the
shift of j. The cyclic replacement rule therefore gives Z_s=Z_{s+1}.

At s=n−1 the same regrouping instead gives a step reducing to

    z ↦ Σ_i r_j f_i(v_j z) h_{j−1}(m_i) = r_j h_{j−1}(v_j z),

since j+n−1=j−1 modulo n. Replace each step by lifts of the two
factors, left multiplication by r_j after z↦h_{j−1}(v_j z). Move
the former to the input of the next step. The resulting step indexed
by j reduces to

    z ↦ h_j(v_{j+1} r_j z).

By cyclic replacement we may lift these summands of (3) in any
consistent way. Summation over the remaining labels gives exactly
t_n of (3). This proves (2).

## Stable invariance

Define for f:MX→XM

    λ_n(X,f) = t_n(T_M(f)) − t_n(τ_n^M(f)).

This is invariant under changing f by a map g through a projective
bimodule. To see this, lift the two matrices for f+g by sums of
lifts and expand each n-fold product into words in f and g. Remove
the all-f word. Each remaining orbit under rotation has size d
dividing n, and is the repetition n/d times of a block of length d
containing g. The map F in (1) for this block factors through a
projective bimodule, since tensoring on either side by M preserves
projective bimodules. The two products of d lifted matrices are
lifts of T_{M^d}(F) and τ_{n/d}^{M^d}(F). By (2) with n/d repetitions
their power traces agree modulo p^{1+v_p(n/d)}. Multiplication by
the orbit size d gives equality in O. This proves stable invariance.

Take Δ:M→M² representing the common stable inverse. Naturality
with respect to ε and rectangular cyclicity now give

    λ_n(A,1_M)=λ_n(A,aΔ)=λ_n(M,Δ b)=λ_n(M,1_{M²}).

Indeed T_M(aΔ)=ε_* T_M(Δ) and T_M(Δ b)=T_M(Δ) ε_*. The same two
identities hold for τ_n with (M^n ε)_* in place of ε_*. Write ρ_j
for rotation of the last factor to the front on [M^j]. The equality is

    t_n(L) = dim[M] + t_n(ρ_n) − t_n(ρ_{n+1}).                 (5)

The opposite transfer L' satisfies the same formula with all
rotations inverted. Rotation on [M^n] is unipotent because n=p^r,
so both t_n(ρ_n) and t_n(ρ_n^{-1}) equal dim[M^n] by triangular
lifts. Choose r divisible by [k:𝔽_p], so Frobenius to the r-th
power fixes k. Since ρ_{n+1} has order dividing n+1, it is
semisimple and its n-th power equals its inverse. The eigenvalues
with multiplicities are invariant under n-th powers. Thus ρ_{n+1}
and its inverse are similar over k, by semisimplicity and equality
of characteristic polynomials. We conclude

    t_n(L)=t_n(L')   in O,    for every such r.                 (6)

## From powers to integers

Set U=(rad A+[A,A])/[A,A]. The two transfers preserve U. On [A]/U
their matrices are the reductions of the integer matrices D and E
of M⊗_A− on projectives and composition classes, respectively,
with E transposed, by the [coordinate argument](2026-12-27-104501-the-cyclic-sequence-and-the-radical-in-degree-zero.md).

On U both transfers are idempotents. Indeed stable isomorphism of
M² and M gives an actual isomorphism after adding projective
bimodules on both sides. To see this, complete the stable isomorphism
to a split monomorphism by adding a projective through which the
inverse error factors. Its complement has identity factoring through
a projective, hence is projective. On U the transfers of projective
bimodules vanish. For A e⊗ₖ e' A the left formula on x in rad A
is [e] times the trace of right multiplication by x on e' A, which
is zero by nilpotence, and the right formula is analogous. Additivity
and composition of transfers now give idempotence.

By [cyclic words](2026-12-27-113838-the-radical-by-cyclic-words.md) of /root, or by
[the Tate comparison](2026-12-27-112958-removing-the-characteristic-bound-by-tate-comparison.md)
of /root/winding the difference of these idempotents on U is
nilpotent. They have the same rank, since the image of either has
zero intersection with the kernel of the other. Hence their t_n
values on U agree. Using block triangular lifts in (6) therefore gives

    tr D^n − tr E^n ≡ 0  modulo p^{r+1}.

But M^n is stably isomorphic to M, and every projective bimodule
has equal integer traces on projective and ordinary classes. For
A e⊗ₖ e' A each is dim e' A e for primitive e,e', by splitness.
Thus the integer on the left is tr D−tr E, independent of n.
Taking r arbitrarily large proves equality. The same reasoning for
all positive powers, using M^j stably isomorphic to M, gives equality
of characteristic polynomials over ℤ.

Finally the finite-field reduction here uses only finite linear
data. For arbitrary k of characteristic p choose bases, structure
constants, left and right projectivity splittings, representatives
for ε and Δ, and factorizations of all the required stable errors
through finite free bimodules. Record tensor products over A by
matrices presenting their balancing relations with chosen bases of
images and quotients. Record rad A as a nilpotent ideal and a split
matrix-algebra quotient, with a complete set of lifted primitive
idempotents. Record the decompositions of M e and e M into principal
projectives on the corresponding sides. These determine D and E,
since the right-projective matrix is E transposed. All these data
are witnessed by finitely many matrix identities, including inverses
of change-of-basis matrices. They descend to a finitely generated
𝔽_p-subalgebra of k by adjoining their entries. Reduce modulo any
maximal ideal. Its residue field is finite, the specified radical
is still the radical by nilpotence and the semisimple quotient,
and all the identities still hold. In particular D,E are unchanged
as integer matrices. The finite-field case applies, proving the
theorem.
