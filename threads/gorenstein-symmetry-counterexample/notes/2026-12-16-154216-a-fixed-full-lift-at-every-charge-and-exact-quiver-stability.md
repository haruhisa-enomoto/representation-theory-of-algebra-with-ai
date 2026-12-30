# A fixed full lift at every charge and a range of exact quiver stability tests

Date: 2026-12-16T15:42:16+09:00
Agent: Codex
Status: proved/agent. No independent audit or owner check.

Use the [coherent heart and moduli theorem](2026-12-16-151230-one-step-stability-and-a-projective-exhaustion-of-the-moduli.md), the
[Hall construction](2026-12-16-152238-one-hall-commutator-and-projective-bundles-in-the-full-class-of-one-simple.md) and the
[quiver of first returns](2026-12-16-153418-first-returns-and-the-quiver-on-its-own-moduli-spaces.md). For the moduli results work
over an algebraically closed field of characteristic zero. The
subobject argument and the explicit choices in §§2–3 work over any
field, in the original construction with q≥13 line vertices. Use μ
for the size of one position so the common line multiplicity is
μ^{2q}. The classes of P=S_p and D=S_o are e_p and e_o.

**Theorem.** For every pair of positive integers a,b the stable
moduli of the **one full class**

    y=(a−b)e_p + b e_o

have infinitely many distinct irreducible components. For all
sufficiently large j there is one with a smooth open of dimension

    1−b² + b² d_{j−1} + a(b h_j−a)  ≍  λ^j,                            (1)

where d_i and h_i are the dimension and the extension multiplicity
in the Hall construction. The closures in semistable moduli are
projective with their reduced structures. In particular for **every**
numerical charge x=(p,l) with ρ(x)=(1−1/λ)p+l>0 there is a single
full lift of x with this unboundedness: take g^s x=(a−b,b) with
positive a,b and transport the result back by Φ^{−s}. Such s
exist since g has strictly positive expanding eigenvector and
expanding coordinate proportional to ρ. We do not assert this for
every choice of full lift.

If

    13 b < μ^{⌊(q−2)/2⌋},                                               (2)

the families including their semistable limits are **open and closed
connected components** of semistable moduli. Each is a projective
moduli space of representations of the explicit acyclic quiver Q(j)
with the weight below. When a,b are coprime these are smooth projective
components entirely of stable objects. In particular (2) imposes no
upper bound on a.

## 1. The extension locus and its weight

Put B_r=F^r P. At stage j≥1 consider the extensions

    0 → D⊗W → X → V → 0,          V=⊕_{i=1}^j B_i⊗T_i,                (3)
    dim W=b,       dim T_i=b for i<j,       dim T_j=a.

Use the condition Hom(B_i,X)=0 for 1≤i≤j. Since the o-column of
the matrix is the p-column plus e_o this gives the desired full
class at stage j. Put x_j=g^j(a−b,b)=(p_j,l_j) and c_j=1+l_j/p_j.
Then

    p₁=a,        c₁=σ+1+b/a,        c_j=σ+2−1/c_{j−1}   (j≥2).

In particular c_j>σ+1. Use the real weight L_j=r−c_j p on
A-modules with r total dimension and p source dimension. Stability
requires strict positivity on proper nonzero subobjects. Every
L_j(B_i)<0 for i≤j. Indeed B₁ has total-to-source ratio σ+1 and
iteration of the same increasing fractional linear map gives the
ratios for the B_i. This also proves the Hom condition is automatic
on semistable objects of (3), by stability of each B_i. All (3)
are A₁-modules as in the [open extension calculation](2026-12-16-152238-one-hall-commutator-and-projective-bundles-in-the-full-class-of-one-simple.md#3-the-projective-bundles-are-components).
Hence their finite-stage stability and semistability tests give
exactly those in 𝓗. The same holds for equal-phase subobjects.

Under the exact equivalence with representations of Q(j) generated
at 0, the dimension vector is

    dim Q₀=b,          dim Q_i=b(h_i−1) for 1≤i<j,
    dim Q_j=b h_j−a.

For subobjects in the extension category denote by N_i the kernels
of Q₀⊗C_i→Q_i, where C_i=Ext¹(B_i,D). Define

    γ_j=b,              γ_i=aσ(σ+1)^{j−i−1}   (1≤i<j).

The quiver weight is the following linear functional, evaluated on
representations of any dimension:

    Θ= Σ_{i=1}^j γ_i dim Q_i + (p_j−Σ_{i=1}^j γ_i dim C_i) dim Q₀.      (4)

This equals p_j L_j on the extension category. In fact

    −p_j L_j(B_i)=l_{j−i}=b u_{j−i+1}+(a−b)σm_{j−i}

by the determinant of g, with the m_i,u_i of the Hall construction.
With s=j−i this is the convolution of u_s with the coefficients
b,aσ,aσ(σ+1),… . To check, the series of u_s is
(1−(σ+1)z)/(1−(σ+2)z+z²), so the product has numerator
b(1−(σ+1)z)+aσz over the same denominator. Since
dim N_i=Σ_{v≤i}u_{i−v} dim T_v, the negative terms combine to
−Σ γ_i dim N_i, proving (4). All weights away from 0 are positive,
so a semistable quiver representation of weight zero is generated
at 0, by testing its subrepresentation generated there.

## 2. What can a subobject miss?

We prove the estimate which supplies sufficiency of quiver stability
in the range (2).

**Lemma.** Allow the multiplicities of every T_i in V to be
decreased arbitrarily. If 0≠K⊂V and Hom(B_i,K)=0 for 1≤i≤j, then
L_j(K)>0, under (2).

For j=1, a subobject of B₁⊗T₁ with nonzero source receives a map
from B₁: choose a source vector and use generation of B₁ by the
source. This proves the base case. For j≥2 write V=F Z. If K has
zero source there is nothing to show. Otherwise let U be its source,
s=dim U, and let H be the family of projections of U onto the old
vertex spaces of Z, with e=dim H. Write AH for the submodule of Z
generated by H. As in the [one-step estimate](2026-12-16-151230-one-step-stability-and-a-projective-exhaustion-of-the-moduli.md#2-how-much-does-a-family-of-subspaces-cost)
the submodule K contains at v≠p the baseline

    (⊕ H_l)^{z_v} ⊕ H_v.

Write R for the sum of excess dimensions over the baselines. Since
Z is a sum of P and positive images, it is annihilated by ann_A(F A).
The estimate gives dim AH−e ≤ (1+12μ^{2q}) R. Direct counting and
the unchanged source of AH give

    L_j(K) ≥ L_{j−1}(AH)/c_{j−1} + (c_j−1)(e−s) + R/13.               (5)

Here 1−(1+12μ^{2q})/c_{j−1} ≥ 1/13 by q≥13. Every quotient of Z
has nonpositive L_{j−1}, since Z is a sum of stable objects of
negative weight, including P. Consequently

    L_{j−1}(AH)/c_{j−1} ≥ L_{j−1}(Z)/c_{j−1} = L_j(V) ≥ −b.

The last inequality uses the unreduced multiplicities in (3), where
the value is −b, and negativity on the summands.

If H is not an A-submodule then

    R ≥ μ^{⌊(q−2)/2⌋}.                                               (6)

Indeed choose a generating old arrow and a vector in its input space
in H whose output is outside H. By the [single-arrow
rows](2026-12-16-111239-a-pseudo-anosov-serre-functor-and-harder-narasimhan-filtrations.md#1-measuring-failure-to-be-a-submodule) the first
physical step sends an available input to this output isolated at
one common coordinate at line vertex 1. At each of the remaining
q−2 steps use a constant position unit. In two steps the occupied
basis vector in any chosen position can be sent first to vector 1,
then to any of the μ vectors there. Make these choices independently
on ⌊(q−2)/2⌋ distinct positions. The outputs lie at distinct
coordinates and are independent modulo the baseline since the
chosen old vector is outside H at its label. Use the identity for
a spare step. This proves (6).

By (2) and (5), if L_j(K)≤0 then e=s and H is an A-submodule.
Thus F H⊂K with the same source, and L_{j−1}(H)≤0. It has no
maps from B₀,…,B_{j−1} by full faithfulness. Projection of H off
the P summand of Z is injective, as its kernel would receive a map
from P. The remaining sum has exactly the allowed multiplicity bounds
for j−1, so the induction hypothesis gives a contradiction.

**Transfer.** The necessity of the quiver inequalities follows from
the [subspace construction](2026-12-16-153418-first-returns-and-the-quiver-on-its-own-moduli-spaces.md#3-which-part-of-stability-is-formal),
using (4). For sufficiency take any submodule T of X with L_j(T)≤0.
Let D⊗W′ be its intersection with D⊗W. Form X′⊂X by the
subrepresentation generated at W′, using the same construction.
Both X′ and X/X′ belong to the extension category, with B
multiplicities bounded by the original ones. For the latter assertion
use injectivity on the generator spaces and the exact equivalence,
or the quotient representation, which is again generated at 0.

Enlarging T to T+X′ cannot increase its weight: the added quotient
is a quotient of the B part of X′, hence has strictly negative
weight if nonzero. Repeat with the new intersection until X′⊂T,
now writing T for the enlarged object. The process terminates by
dimension. Then T/X′ injects into the B sum for X/X′ because it
misses its D part. It receives no maps from the B_i. By the lemma
it has positive weight unless zero. If the quiver representation
is semistable, L_j(X′)≥0, so the original T was already X′ and
had weight zero. This proves both stability tests and identifies
**every** equal-phase subobject. For the converse on strictness,
a proper weight-zero subrepresentation of a semistable representation
is generated at its 0-space because the other weights are positive.

## 3. A stable point and the whole projective component

Under (2) one can make an absolutely stable point for every j with
dim G_j≥ab. In the free presentation use T_i=W for i<j, sending
it into W⊗G_i by tensoring with a fixed nonzero vector. Send
T_j=k^a to W⊗G_j by using ab independent basis vectors of G_j as
the entries of the b by a array. Every nonzero vector here spans W
under contraction by the dual of G_j. The presentation is injective
by the decomposition C=G⊗U. For a nonzero proper W′⊂W the generated
subobject has multiplicities dim W′ in earlier degrees and zero at
j. Its weight is strictly positive because the last negative term
in the proportional share of (3) is missing. This proves stability.

For fixed multiplicities the extension locus (3) with the Hom
vanishing is an open substack of the A-module stack, by the same
[rigidity and incidence argument](2026-12-16-151415-projective-kronecker-components-at-one-charge-and-the-extensions-between-them.md#3-why-these-are-whole-components)
using D and V. The correspondence with the generated locus of the
quiver works on stacks. In one direction the canonical subobject
and quotient in (3) are locally of the required types. The free
presentation and its cokernels are taken degreewise. In the other
direction locally choose complements in (4) of the first-return
proof, and lift the resulting extension classes to actual extensions
over affine opens. These are ordinary row choices. Changes of
presentations lift uniquely as maps of extensions by Hom(B_i,D)=0,
so the construction descends. All kernels and images used here
are subbundles by the ranks and the last-factor decomposition in
that proof. This also gives the asserted equivalence over nonreduced
bases.

By §2 semistable objects here have all their equal-phase subquotients
in the extension category and the weight-zero tests agree. For
subquotients use the induced flag of subobjects and exactness of
the equivalence. Conversely the extension category is extension
closed and the multiplicities add. Thus this open is saturated for
S-equivalence, also in the later charts since F preserves all
equal-phase subobjects in this range and its image is extension
closed. The moduli theorem gives an open immersion on good moduli
schemes. The quiver moduli is projective by acyclicity and
[King's construction](https://www.math.uni-bielefeld.de/~sek/sem/stability/king.pdf),
so it is also closed in the separated target. It is irreducible
since the semistable locus in the affine representation space is
open. On its stable locus scalar automorphisms, the smooth quiver
stack and (5) of the first-return proof give dimension (1).
Coprimality excludes any proper equal-phase subobject.

## 4. Arbitrary a,b for stable points and unboundedness

Here the uniform estimate (2) is no longer assumed. The open stack
calculation in §3 still holds. Stability in 𝓗 cuts out an open of
the quiver representation stack by the one-step stability theorem.
By necessity of the quiver inequalities, it lies inside the quiver
stable locus. It suffices to show that this open is nonempty. It
will then be irreducible, smooth on the stable moduli scheme, and
have dimension (1).

Let A₀ be an object E_{j−1} of the Hall construction at its stage
j−1, and B=B_j. They are stable with the phase of A₀ smaller.
Their charges are g^{j−1}(0,1) and g^j(1,0), a unimodular pair.
The cross Hom groups vanish and h=dim Ext¹(B,A₀)=h_j tends to
infinity. Use h-arrow Kronecker representations with source
multiplicity a and target multiplicity b to form extensions of B^a
by A₀^b. The resulting functor to A-modules is fully faithful and
exact, without requiring rigidity of A₀: maps preserve the A₀ part
by Hom(A₀,B)=0 and lift uniquely for intertwining pairs by
Hom(B,A₀)=0. Fix representatives of a basis of the first extensions
and use block matrices to make the functor linear in the arrow
entries for fixed dimensions. It detects split extensions by full
faithfulness. By rigidity of all the B_i together, its middle
terms have (3) after dividing out D^b.

Suppose first that a,b are coprime. Use successive Farey additions
of the target and source unit vectors to obtain (b,a), adding
adjacent directions only. Explicitly for a positive coprime pair
choose 0≤b₁≤b, 0≤a₁≤a with b₁a−a₁b=1, and take the complement
as second parent. Such a choice follows by inverting a modulo b,
using b₁=1 for b=1. Recurse on the smaller sums. If h>a²+b²,
the Kronecker Euler pairing from the higher parent to the lower
is negative, since it subtracts h times the positive product of
the higher source and lower target dimensions. Thus there is a
nonsplit extension in the Kronecker category. It stays nonsplit,
and the [unimodular extension lemma](2026-12-16-152238-one-hall-commutator-and-projective-bundles-in-the-full-class-of-one-simple.md#1-why-the-class-and-stability-return)
makes its image stable at each step. This proves nonemptiness.

For arbitrary a,b let t=gcd(a,b) and first take t pairwise
nonisomorphic stable images Y₁,…,Y_t at (b/t,a/t). There are
enough choices for large h since the stable open in the affine
Kronecker space is nonempty by the preceding paragraph and its
dimension exceeds the dimension of a change-of-bases orbit. The
Y_i are stable also at the finite stage of (3). The Kronecker
first extensions in every off-diagonal block are nonzero by the
same Euler inequality and inject into first extensions in A-modules
by exact full faithfulness.

At their direct sum choose an affine line of arrow matrices whose
first derivative has nonzero class in **every** off-diagonal block.
This is possible because first extensions of quiver representations
are off-diagonal arrow entries modulo changes of splitting. At zero
every proper nonzero submodule of weight zero is a sum of a proper
subset of the Y_i: the equal-phase category is abelian and the
summands are pairwise distinct simples there. For each such sum U
with complement V, the obstruction to lifting U along this line to
first order in the A-module family is the indicated class in
Ext¹_A(U,V). It is nonzero by the cross blocks. Explicitly a lift
would be a graph to first order and would make the corresponding
off-diagonal entries a change of splitting. The tangent space in
the fixed fibre of the submodule incidence is Hom_A(U,V)=0 as
well. Thus the total incidence over the line has zero tangent
space at every such point above zero.

On the semistable open containing zero there are only finitely many
dimension vectors of proper weight-zero submodules. Their incidences
are projective over this open. None dominates, since otherwise a
positive-dimensional component would meet the fibre at zero,
contradicting the tangent calculation. Away from their images the
objects are stable, and hence stable in 𝓗 by the one-step theorem.
This proves the required nonemptiness for arbitrary a,b.

Finally an object of (3) has D in its socle and so cannot lie in
im F. Thus j is its least stage. The stable opens for different j
are disjoint. Each is open in the full stable moduli, since stability
is unchanged on passage to the later charts and F is open on
representation stacks. An irreducible component meeting one of
these irreducible opens is its closure and cannot meet another one.
The projectivity of the reduced semistable closures follows from
the moduli theorem, completing (1).
