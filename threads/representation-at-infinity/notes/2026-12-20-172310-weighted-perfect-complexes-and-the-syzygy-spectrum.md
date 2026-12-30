# Weighted perfect complexes and the syzygy spectrum

Date: 2026-12-20T17:23:10+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Let A be a nonzero finite-dimensional algebra over k, s>0 and
D=Dᵇ(mod A). Use the [outgoing profiles and syzygy operator S](./2026-12-20-171836-syzygy-on-the-profile-cone-and-derived-equivalences.md)
and [the corresponding sizes on Q_A](./2026-12-20-171922-syzygy-eigenprofiles-as-sizes-modulo-injectives.md).
Call d approximable when it belongs to K_A, the closed cone
of finite module profiles. Write |M| for k-dimension.

For a bounded **minimal** complex P of finite projectives write
Bⁱ=im(Pⁱ⁻¹→Pⁱ) and put

    t(P) = Σ_i sⁱ |Pⁱ|,          m(P) = Σ_i sⁱ |HⁱP|,
    b(P) = Σ_i sⁱ |Bⁱ|,          t(P) = m(P)+(1+s⁻¹)b(P),
    L_P(Z) = Σ_j s^(−j) hom_D(P,Z[j]),                 Z∈D.

The functions L_P are additive, subadditive on triangles,
scale by s on shifting the target by one, and L_P(DA)=m(P).

**Theorem.** Under the correspondence d↦f_d, the approximable
solutions of S d=s d correspond exactly to the functions in the
pointwise closure of {c L_P : c≥0, P perfect} vanishing at DA.
View the latter as functions on Q_A by descent. In particular

    s∈Σ(A)    ⇔    sup_{P≠0} t(P)/m(P) = ∞.                           (1)

It suffices to use indecomposable perfect P in (1). It also
suffices to use finite initial pieces of minimal projective
resolutions. In the absence of s the size of any term of a
minimal P is controlled by a weighted sum of the sizes of its
cohomologies, with an exponentially decaying factor in the
distance. See §4.

## 1. Measuring the boundaries

Use the unnormalized vector

    D(P)=Σ_i sⁱ d_{Bⁱ},              mass D(P)=b(P).

We claim, in each fixed module coordinate M, that

    (S−s)D(P) = O_{s,M}(m(P)),
    L_P(M) = s^(−2) e_{D(P)}(M) + O_{s,M}(m(P)).                       (2)

Constants may depend on the algebra. To see the first estimate
consider Pⁱ⁻¹→Bⁱ. Its kernel Zⁱ⁻¹ is a sum of Ω Bⁱ and a
projective T coming from the excess over a projective cover.
The quotient Zⁱ⁻¹/Bⁱ⁻¹ surjects onto top T since T is a
summand of Pⁱ⁻¹ and Bⁱ⁻¹ lies in its radical. Hence
|T|≤C |Hⁱ⁻¹P|. Comparing Hom into M for Bⁱ⁻¹ and Zⁱ⁻¹
costs at most hom(Hⁱ⁻¹P,M)+ext¹(Hⁱ⁻¹P,M), bounded by
a constant times |Hⁱ⁻¹P| by a composition series. Thus

    S d_{Bⁱ} = d_{Bⁱ⁻¹} + O_M(|Hⁱ⁻¹P|).                                (3)

Sum with weights sⁱ. For the second estimate put Cⁱ=Pⁱ/Bⁱ.
Calculation in the Hom complex gives

    hom_D(P,M[−i]) = hom(Cⁱ,M)−hom(Pⁱ⁺¹,M)+hom(Cⁱ⁺¹,M).

Replacing Cⁱ in the first term by Bⁱ⁺¹ costs O_M(|HⁱP|)
by the sequence 0→HⁱP→Cⁱ→Bⁱ⁺¹→0. The resulting expression
equals ext¹(Cⁱ⁺¹,M). Replacing Cⁱ⁺¹ here by Bⁱ⁺² costs
O_M(|Hⁱ⁺¹P|) by the same sequence one degree later and
the long exact sequence of Ext. Summation gives (2).

For any fixed Z∈D there is likewise a continuous linear
combination a_Z of finitely many coordinates such that

    L_P(Z) = a_Z(D(P)) + O_{s,Z}(m(P)),       a_Z(d)=f_d(Z)/s           (4)

on eigenvectors for the second equality. Indeed replace Z
modulo a bounded injective complex by a shifted module M[r]
by truncating an injective resolution. The bounded complex
and all fixed shifts of it have L_P bounded by a constant
times m(P) by their term filtration. Triangle inequalities
in both directions show that a_Z=s^(r−2)e_{(−)}(M) works.
Here e_{(−)}(M) is nonnegative on K_A.

## 2. The limiting cone

If m(P)/b(P) tends to zero, take any cluster point d of
D(P)/b(P), using compactness at mass one. Equations (2) and
(4) give S d=s d and s L_P/b(P)→f_d on the corresponding
subnet. In particular unbounded ratios in (1) imply existence.

Conversely suppose c L_P tends pointwise to a nonzero f with
f(DA)=0. Then c m(P)→0. On A/rad A minimality makes the
differentials of the Hom complex zero. Thus L_P(A/rad A)
is bounded above and below by fixed positive multiples of
t(P), using the finitely many indecomposable projectives.
Also f(A/rad A)>0 by additivity, composition series and
cohomological truncations. It follows that c b(P) is eventually
bounded above and away from zero. Taking a subnet, obtain a
positive limit β for it and a cluster point d as above.
Now f=(β/s) f_d. This proves one inclusion and accounts for
the normalization. The zero function causes no problem.

## 3. Building the complexes

Fix S d=s d in K_A of mass one. Given N≥1, finitely many
coordinates including DA and small ε>0, choose a finite X≠0
so that

    s^(−j) d_{ΩʲX}/|X|   is within ε of d

on those coordinates simultaneously for 0≤j≤N+1. This uses
continuity of the finitely many powers of S and approximation
by normalized modules. Take the piece in degrees −N through 0
of a minimal projective resolution of X. Then

    m(P) = |X| + s^(−N)|Ω^(N+1)X|,
    D(P) = Σ_{j=0}^{N−1} s^(−j) d_{Ω^(j+1)X}.

Thus m(P)/|X|≤1+s(1+ε) and D(P)/(Ns|X|) approximates d
within ε on the same coordinates. Taking N→∞, ε→0 and
enlarging the list by inclusion gives D(P)/b(P)→d and
m(P)/b(P)→0. This proves the other inclusion, the assertion
on resolution pieces and (1). Taking an indecomposable summand
of at least the average ratio proves the remaining assertion
about (1). Real scalar closure here is equivalent to allowing
positive real combinations by using rational approximations
and finite direct sums.

## 4. Uniform estimates off the spectrum

Each condition below is equivalent to s∉Σ(A).

* A finite real linear combination ℓ of outgoing Hom coordinates
  satisfies ℓ(Sd)−sℓ(d)≥mass d on K_A.
* For some C and all finite modules X and n≥0,

      Σ_{i=0}^n s^(−i)|ΩⁱX| ≤ C (|X|+s^(−n)|ΩⁿX|).

* For some C and 0<q<1 the individual summands on the left
  are bounded by C q^min(i,n−i) times the same endpoint sum.
* For some C and 0<q<1 every bounded minimal P as above satisfies

      sⁱ |Pⁱ| ≤ C Σ_j q^|i−j| sʲ |HʲP|.                                (5)

Indeed separate zero from the compact convex image of the
mass-one slice under S−s. A finite coordinate projection already
misses zero, so strict finite-dimensional separation and
rescaling suffice. Conversely such ℓ rules out any nonzero
eigenvector. One may take rational coefficients by uniform
slack and compactness.

For the second condition apply the first to the weighted
iterates s^(−i)d_{ΩⁱX} for i=0,…,n−1 and telescope, using
|ℓ(d)|≤C₀ mass d. Conversely use the approximations of §3
up to n and send n to infinity. To sharpen the estimate apply
it also to all subintervals, starting at the appropriate
syzygy. Deleting both endpoints reduces the sum by a factor
at most 1−1/C for C>1. This proves the third condition.

Finally put u_i=sⁱ|Bⁱ| and h_i=sⁱ|HⁱP|. Apply the first
condition and (3) to sⁱ d_{Bⁱ} and sum from i=l+1 to r.
Telescoping gives, for a uniform C₁>1,

    Σ_{i=l}^r u_i ≤ C₁ (u_l+u_r+Σ_{i=l}^r h_i).

Fix i, let U_a,H_a be these sums on [i−a,i+a] and put
q=1−1/C₁. Then U_{a−1}≤q U_a+H_a for a≥1.
Hence u_i≤Σ_{a≥1} q^(a−1) H_a, as P is bounded.
Summing the geometric series, then using
sⁱ|Pⁱ|=u_i+h_i+s⁻¹u_{i+1}, proves (5). Summing (5) recovers
a uniform bound in (1).

## 5. Naturality

Use a positive derived equivalence F:A→B and its map R as
in [the syzygy note](./2026-12-20-171836-syzygy-on-the-profile-cone-and-derived-equivalences.md). For approximable
solutions one has

    f_{Rd}(Z) = f_d(F⁻¹ Z).

Indeed in triangle (3) there the positive projective tail is
uniformly bounded in degrees, so for n sufficiently large
Hom(V_F X,Z[n]) in the derived category agrees in dimension
with Hom(X,F⁻¹ Z[n]) for every X. Both sides extend by finite
coordinate formulas, by coherent tests and the formula for R.
Apply the high-shift formula for f. Shifting the equivalence
changes this identification only by the corresponding scalar.
