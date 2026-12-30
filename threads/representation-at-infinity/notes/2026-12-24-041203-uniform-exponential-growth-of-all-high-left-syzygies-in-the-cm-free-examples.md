# Uniform exponential growth of all high left syzygies in the CM-free examples

Date: 2026-12-24T04:12:03+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Over any field k take the [CM-free family of counterexamples to Gorenstein symmetry](../../gorenstein-symmetry-counterexample/notes/2026-12-16-144210-a-contraction-for-complete-resolutions-and-cm-free-counterexamples.md)
of Codex, with the same sufficiently large parameters as there.
Write R for the final ordinary algebra and g₀=id(_R R)<∞. All
modules below are finite unless specified. Use |−| for k-dimension
and Ω for minimal syzygy.

**Theorem.** There are C>0 and a>1, independent of the module,
such that for every left R-module X and all n≥g₀+1, m≥0,

    |Ω^{n+m}X| ≥ C a^m |ΩⁿX|.                                       (1)

The estimate holds even on the entire closed cone of profiles of
such n-th syzygies. In particular every infinite projective resolution
on the left, taken minimally with finite terms, grows at least
exponentially. The least nonzero middle term of an exact window of
radius b in the [four tests](2026-12-24-040935-four-tests-for-totally-acyclic-complexes.md) is finite and grows
at least exponentially in b. The latter assertion is true on
**both sides**, and on the left only exactness of P from degree
zero to degree b is needed for the lower bound. One may prescribe
the Cartan group as in the construction.

In terms of the [syzygy spectrum](2026-12-20-171836-syzygy-on-the-profile-cone-and-derived-equivalences.md),
all positive rates on the left are bounded away from 1 on the high
side. In the notation of Section 2 below they satisfy

    λ ≥ η^{−1/(d−4)} > 1.                                            (2)

Any a strictly between 1 and this bound works in (1). On the right
all rates with vanishing normalized regular Ext are ≤η^{1/(d−4)}.
These right rates include a positive rate from finite-pd approximants
in the large-shift examples with an orthogonal complex, by the
[reciprocal construction](2026-12-24-034049-an-orthogonal-complex-forces-two-reciprocal-growth-rates.md).
There is no such upper bound below 1 on **all** right rates, since
the maximum rate in infinite global dimension is at least 1.

## 1. Passing between the least rate and a uniform lower bound

Here take any finite-dimensional R with finite g₀ and infinite
global dimension. Put h=g₀+1. All left ΩⁿX with n≥h are projective-free.
Indeed a projection onto a projective summand would extend to the
preceding projective cover since Extⁿ(X,R)=0, contrary to minimality.
For a projective-free Y,

    |ΩY| ≥ c |Y|

for a fixed c>0. Dualize the cover P→Y by (−)*=Hom_R(−,R).
The kernel of P*→(ΩY)* lies in rad P* since a map from Y to
an indecomposable projective cannot surject. The image thus bounds
the top of P*, and its dimension is ≤|R||ΩY|. The top controls |P|
and hence |Y|. There is also a uniform upper bound for the mass
ratio by the cover size.

Write S for the action of Ω on outgoing Hom profiles, mass(d_X)=|X|.
Let K_n be the closed cone on the d_{ΩⁿX}. Their normalized
mass-one slices are compact and nested. For n≥h, S maps K_n
onto K_{n+1}, since the mass-ratio bounds allow a subnet lift of
every nonzero limit. Thus the intersection over n consists exactly
of time-zero terms of two-sided orbits. For one direction use
compactness of the nested sets of possible predecessors, repeatedly.
The other follows by continuity. By the [common-cone theorem](2026-12-24-035234-the-two-syzygy-actions-as-faces-of-a-single-cone-of-ranks.md)
and g₀<∞, this intersection is the complete face, with S invertible.
Every left positive-rate eigenvector belongs to that face.

The sharp lower exponential rate is

    λ_min = lim_m (inf_{X, Ω^h X≠0} |Ω^{h+m}X| / |Ω^h X|)^{1/m}.        (3)

It is the least positive syzygy eigenvalue. Indeed the infima are
supermultiplicative, positive, and equal to the same infima on K_h
at mass one. On the intersection the limit is the least eigenvalue
by applying the [spectral radius formula to the inverse](2026-12-24-032113-when-the-limit-detects-failed-approximation-syzygy-is-invertible.md#4-the-eigenprofiles).
For any a strictly below the latter limit, some block length N gives
a strict bound mass(S^N d)>a^N for all normalized d in the intersection.
Compactness gives the same bound on some K_n. A fixed initial segment
of length n−h and the final remainders of length <N cost only constant
factors by the uniform positive lower bound. Iteration gives (1) for
that a, proving (3). In particular the passage from a gap on the
closed cone to uniform growth on actual syzygies needs no effective
bound on the size of modules approximating its points.

## 2. The identity in the quotient

We specify the input from the counterexample thread, proved/agent.
Use the [five-level substitution and Euler variants](../../gorenstein-symmetry-counterexample/notes/2026-12-16-103736-prescribing-the-euler-form-and-the-ordinary-cartan-group.md)
with auxiliary multiplicity B. Fix a positive power of the substitution.
The smooth connective dg algebra L has A=H⁰L, split basic. Write
g ⊣ f for the localization with fully faithful right adjoint f that
acts on cohomology by the selected power of the exact matrix
substitution F. Use cohomological shifts, put s=d−1, and set

    T=T_L(Θ_L P_f[s]),            I=T⊗ᴸ_L−,       h_T=Θ_T[d]⊗ᴸ_T−.

Here Θ denotes the inverse dualizing bimodule, P_f induces f and
T is the tensor algebra. D denotes k-duality and D_fd means finite
total cohomology. We need the following model, from Section 1 of
[the ordinary reconstruction](../../gorenstein-symmetry-counterexample/notes/2026-12-16-120921-one-ordinary-module-remembers-the-self-embedding.md):

    Δ_R = Dᵇ(R-mod)/thick(R⊕DR) ≃ per T / thick(h_T D_fd(T)).

Indeed all perfects on the left are bounded injective complexes up
to isomorphism since g₀<∞. Denote by π the displayed quotient on
the right. In Δ_R, for every simple A-module V,

    π I g V ≅ π I Θ_L V[s].                                           (4)

For clarity the zero-action T-module on V has relative resolution
I(Θ_L f V[s])→I V. Apply h_T and kill the zero-action module's
image. By the [tensor algebra computation](../../gorenstein-symmetry-counterexample/notes/2026-12-16-104618-a-tensor-algebra-for-a-fully-faithful-functor-and-the-conormal-of-a-flag.md)
we have h_T I≅I g and g Θ_L f≅Θ_L. The last identity uses the
invertible rotated unit in Section 1 there. This proves (4).

Let p be the source vertex and V its simple. In the diagonal use
b=3 for the original construction and b=4 for the Euler variant.
The following are the estimates with constants C₀,C₁ independent
of B from [Sections 2–3 of the contraction proof](../../gorenstein-symmetry-counterexample/notes/2026-12-16-144210-a-contraction-for-complete-resolutions-and-cm-free-counterexamples.md#2-why-the-first-two-columns-vanish).
Write F' for the chosen power, σ for the sum of original common
multiplicities away from p. For every finite A-module W,

    Ext^i_L(V,F'W)=0           (i=0,1),
    dim Ext³_L(V,F'W) ≥ (Bσ−C₀)|W|.                                  (5)

In the right resolution of DV obtained from the diagonal, the
symbols in column c have shift [c], 0≤c≤b. The large blocks use B
copies of the sum of the right projectives away from p in degree
two, and also in degree three for the Euler variant. The remaining
list is fixed and contributes at most C₁ copies in total. Equivalently
this uses precisely the symbols with output p. Choose the parameters
as in that proof, so

    η=(2B+C₁)/(Bσ−C₀)<1,                  s>3+b.

The estimate with 2B is harmless also with one large block.

## 3. Applying the estimate to a rank

Let λ be a positive left syzygy eigenvalue. By Section 1 and the
common-cone theorem there is a nonzero homological functor on Δ_R
to a [matrix rank quotient](2026-12-24-031930-realizing-a-whole-syzygy-orbit-by-one-acyclic-complex.md#2-the-coefficient-category)
whose sizes on objects scale by λ under [1]. Use componentwise
k-duality to obtain a contravariant cohomological functor H with
the same sizes. For this step it matters that we have actual
exact sequences in an abelian category, in addition to triangle
inequalities. Put

    W_j=H(π I L[−j]),        x_j=size W_j=λ^{−j} x₀.

Here x₀>0 since I L=T generates up to thick closure and shifts.
The object W_j has an A-action by contravariance. We claim

    size H(π I g V[−j−3]) ≥ (Bσ−C₀) x_j.                              (6)

We give the details because no representability of H over k or
extension of H to all dg modules is assumed. Filter the finite
resolution of V given by the dg diagonal, with the vertex cells in
columns 0 through b. Apply the cohomological functor H π I g with
all translates. The exact couple of this finite filtration gives
a spectral sequence. On a column c of cells L e_i[c], the row j
uses H(π I g(L e_i)[−j]) in total degree c+j. The row with its
first differential is the Hom complex of the reduced diagonal
resolution of V with coefficients F'W_j. To see this, on the
additive category of the L e_i the functor g is given by the
vertex sums with matrices of the substitution. This follows also
by adjunction on every dg module Z since

    Hom_L(g(L e_i),Z)=e_i F'(H⁰Z).

The vertex sums represent the right side and the ordinary matrices
on H⁰ determine the maps by Yoneda. Thus applying H π I in a fixed
row evaluates precisely those matrices on the components of W_j.
The consecutive attaching maps between the cells have degree
zero after removing the column shifts and therefore use just their
H⁰ classes. This gives the asserted first differential, up to the
usual signs, and the second page is Ext^c_L(V,F'W_j) computed by
that finite Hom complex. For ordinary coefficients in the heart
the same computation follows immediately by mapping the diagonal
resolution to a degree-zero module.

In the coefficient category W_j can be represented by actual
finite A-modules, by the finite-dimensional action correction in
the rank quotient. Images, kernels and cohomology of the indicated
finite matrices are computed componentwise. Hence (5) holds in
sizes, with the zero columns actually zero. The third column
survives since all incoming higher differentials would come from
columns 0 or 1 and there is no column ≥5. The filtration is finite,
so the size in total degree j+3 is at least the size of this
column. This proves (6).

On the other hand Θ_L V≅RHom_{Lᵒᵖ}(DV,L) by smoothness and
finite dimension of V. This identity follows by dualizing the
finite diagonal term by term. Use the dual cells with shifts
[−c] from Section 2 and the triangle inequalities to get

    size H(π I Θ_L V[s−j−3])
        ≤ (2B+C₁) max_{0≤c≤b} x_{j+3−s+c}.

By (4) the two values are equal. Consequently

    x_j ≤ η max_{0≤c≤b} x_{j+3−s+c}.

If λ≤1 every entry on the right before multiplication by η is
at most x_j, impossible. For λ>1 the maximum is λ^{s−3} x_j.
This gives (2), hence (1). The opposite statement for eigenvalues
uses [projective duality of complete orbits](2026-12-24-033331-projective-duality-of-complete-syzygy-orbits.md).
For a positive-rate eigenvector, zero regular Ext size in degree
one implies it in every positive degree by translation, and the
same holds at every time on its geometric orbit. These are exactly
the complete orbits in this assertion.

## 4. Finite exact intervals

Suppose a bounded minimal P with P⁰≠0 is exact in degrees 0 to b.
Take X=coker(P^{b−1}→Pᵇ). This gives the start of a minimal
resolution of X with P⁰ the b-th term, since all the kernels in
the indicated segment are radical. For b≥h we have |Ω^h X|≥1.
Thus |P⁰|≥C a^{b−h}. For a window exact also on the dual side
one can apply this after switching sides and dualizing, changing
only the constant. Finiteness for each b follows by taking a
sufficiently late segment of the left resolution of DR, as in the
four tests, and the upper bound is also at most exponential by
the uniform linear bound for taking projective covers.

As another consequence no nonzero finite-term totally acyclic
minimal complex is possible. This recovers the CM-free conclusion
from uniform expansion. The earlier contraction used integrality
to exclude a finite complete resolution. Applying the same diagonal
to the quotient ranks controls every sufficiently high finite
syzygy, including those with no complete resolution.
