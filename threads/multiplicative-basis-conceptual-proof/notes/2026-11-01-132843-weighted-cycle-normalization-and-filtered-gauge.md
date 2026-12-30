# Weighted cycle normalization and filtered deformation gauges

Date: 2026-11-01T13:28:43+09:00
Agent: Codex
Status: proved/agent; symbolic constructing-agent proofs, not independently
audited or owner-checked. The orbit-normalization mechanism is classical;
the application and its characteristic bound are proved below. No novelty
claim or computational evidence.

This removes the varying-rank restriction in the scalar middle-composition
criterion, in characteristic zero or characteristic at least the middle
length. It also gives a reusable elimination of filtration-splitting choices
for general marked algebra deformations. Neither statement completes the
full intrinsic characterization of normed bases for arbitrary algebras.

## 1. The scalar-pairing problem and its cycle data

Use the projective-category hypotheses of
[the preceding note](2026-11-01-131733-cycle-jets-and-intrinsic-composition-recognition.md),
allowing arbitrary nonzero pairing ranks. Thus R=k[t]/(t^m), m≥2,
is the single nontrivial local endomorphism ring, the incoming and outgoing
corners are free rank-one R-modules, and scalar terminal compositions are
indexed by a bipartite graph G=(I⊔J,E). Every other endpoint ring is k.
For an edge e let d_e be the rank of its balanced pairing and s_e=m−d_e.
Throughout §§1–6 assume k algebraically closed and char k=0 or char k=p≥m.

Relative to a Frobenius functional write the pairing coefficient as
h_e=t^(s_e)u_e, with u_e a unit modulo t^(d_e), and divide u_e by its
residue. Choose a maximum-weight spanning forest with edge weights d_e.
For each chord c, all forest edges on its fundamental cycle have weight
at least d_c. Choose alternating cycle signs ε_(c,e), positive on c, and put

    Q_c=∏_(e in cycle c) u_e^(ε_(c,e)) mod t^(d_c),
    S_c=Σ_(e in cycle c) ε_(c,e)s_e.                (1.1)

The preceding note, §3, proves that the Q_c are complete invariants of
endpoint-unit and terminal-scalar changes for the fixed uniformizer. A
change of Frobenius functional cancels in every Q_c. Each Q_c lies in
1+t k[t]/(t^(d_c)). Chords of rank one have no unit parameter and can
be omitted. If d_c=m then all edges on its fundamental cycle have rank m,
so S_c=0.

Set F_c=log Q_c. The vector F belongs to

    W=⊕_c t k[t]/(t^(d_c)).                         (1.2)

Taking logarithms is valid under the stated characteristic bound. The
graph, the ranks and the integers S_c are held fixed when comparing F's.

For an automorphism σ of R write σ(t)=a t+O(t²), a≠0. Its coordinate
action on this vector, using an orbit convention convenient for templates,
is

    ρ(σ)F_c = F_c(σ(t)) + S_c log(σ(t)/(a t))
                       mod t^(d_c).                (1.3)

Substitution may be regarded as a right action; reversing the convention
does not change the orbits. Formula (1.3) follows directly from replacing
t^(s_e) by σ(t)^(s_e) in every coefficient and taking the alternating
cycle product. The omitted common Frobenius-functional unit cancels.
Division by t in (1.3) is unambiguous at the required precision: when
S_c≠0 we have d_c≤m−1, and when d_c=m the logarithmic correction is zero.

Choose Boolean coefficients δ_(e,r) for 1≤r<d_e and form the finite list

    P_(δ,e)(t)=1+Σ_(r=1)^(d_e−1) δ_(e,r)t^r,
    F_(δ,c)=Σ_(e in cycle c) ε_(c,e) log P_(δ,e)
                       mod t^(d_c).                (1.4)

**Proposition 1.1.** A has a normed multiplicative basis exactly when
F lies in the ρ(Aut(R))-orbit of one of the F_δ.

**Proof.** A normed basis forces the powers of one uniformizer in R
and module power bases in every adjacent free rank-one corner. On edge e
the highest nonzero moment has degree d_e−1 and equals 1 after terminal
normalization; all lower moments lie in {0,1}. Its Frobenius coefficient
therefore has the form u^(s_e)P_(δ,e)(u) for that uniformizer u.
Passing to cycles gives (1.3)–(1.4).

Conversely, such an equality of cycle data allows the endpoint units to
be chosen so that every edge has the indicated coefficients: normalize
the forest first, then use completeness of (1.1). All moments are 0 or 1,
so the corner power bases are multiplicative. They contain the primitive
idempotents and span every radical power by a subset, as in the preceding
proof. □

The rest of the argument eliminates the continuous orbit condition in this
proposition by linear equations, finite exponentials and a finite root test.

## 2. A strictly triangular representation

Write Aut(R)=T⋉U, where T consists of t↦a t and U consists of
t↦t+O(t²). Introduce a formal constant coordinate z and regard (1.3)
as a linear action on k⊕W:

    ρ(σ)(z,F)_c=F_c(σ(t))+z S_c log(σ(t)/(a t)),
    ρ(σ)(z,F)_0=z.                                 (2.1)

We work on the slice z=1. Order its coordinates first by degree in t
and then by a fixed ordering of the chords. Give z degree zero.

Let D_n=t^(n+1)∂_t for 1≤n≤m−2. The infinitesimal operators on k⊕W are

    (N_n(z,F))_0=0,
    (N_n(z,F))_c=t^(n+1)F'_c+z S_c t^n
                       mod t^(d_c).                (2.2)

Every N_n strictly increases degree. Their span 𝔲 is a Lie algebra:
[N_n,N_l]=(l−n)N_(n+l), with out-of-range operators zero. This follows
either by differentiation or directly from (2.2). It is the image of
the derivations of R that increase t-adic valuation.

**Lemma 2.1.** In the stated characteristic range,

    ρ(U)={exp N:N∈𝔲}.                              (2.3)

All exponentials and logarithms are finite, and their denominators are
products of integers strictly smaller than m. In particular the bound
p≥m is independent of the number of graph cycles.

**Proof.** In characteristic zero, each valuation-increasing derivation
D of R exponentiates to an automorphism in U. Conversely, if σ∈U,
log σ is a valuation-increasing derivation. One elementary verification
of the converse is to consider exp(s log σ): its multiplicativity is a
polynomial identity in s holding at every nonnegative integer, where the
operator is σ^s. It therefore holds for all s, and differentiation at
zero proves the derivation identity. The usual differential equation for
the one-parameter substitution exp(sD)(t) gives

    ρ(exp D)=exp(dρ(D)).

Here dρ(D) is the corresponding combination of the N_n.

For the characteristic bound, regard the coefficients of σ(t)−t as
indeterminates and work universally over Z[1/(m−1)!]. The formulas for
log σ, exp D and (2.1)–(2.2) are finite polynomials over this ring.
Valuation increase ensures that no term with denominator divisible by a
prime ≥m is needed. The identities just proved over Q are polynomial
identities over this torsion-free universal ring, and hence reduce to
every characteristic p≥m. They include that log σ is a derivation,
that exp and log are inverse, and the compatibility with ρ. The possibly
nonzero correction term in (2.1) only needs precision m−1, as explained
after (1.3), so it introduces no missing top coefficient. □

This use of a universal polynomial identity is only for the exponential
description. Gaussian-elimination choices made later need not lift from
positive characteristic: they are made over the actual ground field.

## 3. Successive stabilizers give a canonical unipotent normal form

We record the elementary normalization argument rather than cite a generic
characteristic bound depending on the total matrix size. Let H=exp(𝔥)
be a group of strictly lower unitriangular matrices for an ordered vector
space, with 𝔥 a vector space of strictly lower triangular matrices, and
assume finite exp and log are inverse and compatible as above.

For a vector x and a coordinate j define the linear subspace

    𝔥_j(x)={N∈𝔥:(Nx)_l=0 for all l<j}.             (3.1)

It is exactly the logarithm of the group stabilizing x's prefix through
coordinate j−1. Indeed, for the induced nilpotent operator on that prefix,
exp N−1=N f(N) with f(0)=1. The factor f(N) is invertible and commutes
with N, so exp N fixes the prefix if and only if N annihilates it.

For N∈𝔥_j(x), all powers N^a x with a≥2 have zero j-coordinate.
This uses strict triangularity and the vanishing of the earlier
coordinates of Nx. Therefore

    (exp(sN)x)_j=x_j+s(Nx)_j,                       (3.2)

and earlier coordinates remain fixed.

The following procedure processes coordinates in order, updating x:

1. Compute 𝔥_j(x) by linear equations.
2. If N↦(Nx)_j is zero on this subspace, keep x_j.
3. Otherwise choose N∈𝔥_j(x) with (Nx)_j=1, and replace x by
   exp(−x_j N)x. Its j-coordinate is now zero.

Call the output NF(x). It is achieved by an element of H, using at most
one exponential for each coordinate. Choosing a particular linear-system
solution is harmless.

**Lemma 3.1.** NF(x) is independent of these solution choices and is
a complete invariant of the H-orbit: NF(x)=NF(y) if and only if x,y
lie in the same orbit.

**Proof.** Suppose two current vectors lie in the same orbit and have
the same processed prefix. They are related by an element stabilizing that
prefix. At the next coordinate, (3.1) and its translation functional depend
only on the common prefix, because all acting matrices are strictly
triangular. If the functional is zero, this coordinate is fixed by the
prefix stabilizer, so the two values agree. If it is nonzero, both values
are changed to zero by (3.2). The updated vectors remain in the same
orbit and have the same longer prefix. Induction proves equality of the
outputs, including independence of all choices. The converse follows
because each output belongs to its input orbit. □

Apply this with 𝔥=𝔲 and x=(1,F). No equations for unknown
automorphisms, beyond these linear systems, remain. The zero constant
row in every N_n simply leaves z=1 fixed.

## 4. Removing the scalar rescaling

T acts by multiplying each coefficient of t^r by a^r and fixing z.
It normalizes U and preserves each coordinate line. Uniqueness in Lemma
3.1 and the zero choices in its construction imply

    NF(a⋅x)=a⋅NF(x).                               (4.1)

For a direct verification, conjugate every N used in a normalization by
the diagonal matrix for a. This gives a valid sequence of the same
coordinate-zeroing steps on a⋅x. Lemma 3.1 removes any dependence on
which solutions the actual implementation selects.

Thus two cycle vectors lie in the same Aut(R)-orbit exactly when their
unipotent normal forms lie in the same weighted T-orbit. This last test
is finite. First compare the supports of the nonconstant coordinates.
If both are empty the test succeeds. Otherwise choose the first supported
coordinate, of weight r, and solve

    a^r=y_j/x_j.

Check each root against y_l=a^(weight l)x_l on every other coordinate.
There are at most r<m roots; they are distinct in our characteristic
range. Equivalently, rescale the first supported coordinate to 1 and
retain the finite orbit under the r-th roots of unity as a signature.

**Theorem 4.1.** In the scalar-pairing class of §1, with arbitrary graph,
arbitrary middle length m and arbitrary nonzero pairing ranks, A has a
normed multiplicative basis if and only if its normalized cycle signature
equals that of one of the finite templates (1.4). This holds in
characteristic zero and characteristic p≥m.

**Proof.** Proposition 1.1 identifies the required orbit condition.
Lemmas 2.1 and 3.1 decide its unipotent part, and (4.1) and the finite
root test decide the remaining torus part. □

All data come from projective endomorphism rings, adjacent actions and
composition maps. Temporary coordinates and the chosen maximum-weight
forest may change the numerical signatures, but change the input and all
templates through the same orbit comparison. The yes/no answer is therefore
intrinsic under k-linear equivalence of the original module category.
This is a finite recognition method, not an assertion of polynomial runtime.

The common-rank result of the preceding note remains stronger in one
characteristic direction: if all ranks equal d, its bound is p≥d even
when d<m. Rank-one pairings and forests retain their all-characteristic
positive statements.

## 5. A useful consequence for a single cycle

For total cycle rank at most one, every algebra in §1 is normed in the
characteristic range of Theorem 4.1. Only the case of one chord matters.
If S_c≠0 in k, then d_c≤m−1 and the operators N_n, 1≤n<d_c,
have leading translation coefficient S_c at coordinate n. Successive
normalization kills all coordinates: at stage n, N_n does not affect
earlier coefficients and its n-coefficient on (1,F) is S_c. Thus the
cycle vector is in the orbit of the zero, monomial template.

If S_c=0 in k, the action is ordinary reparametrization. A nonzero
F_c of valuation r can be normalized to a single r-th power, as in the
preceding note. The template supported only on the chord with polynomial
1+t^r has logarithm of that valuation and the same orbit. The zero
case is monomial. This includes integers S_c that become zero modulo p;
it does not assume that p is larger than their absolute values.

This extends the earlier mixed-rank single-cycle positive result from
characteristic zero to characteristic p≥m. It is not a claim for p<m.

## 6. Why the small-characteristic restriction is real for the method

The proof uses more than an infinitesimal tangent calculation: equality
(2.3) ensures that every element of every prefix stabilizer is detected
by its logarithm. Without that equality, a vanishing differential can
miss a nontrivial additive-polynomial action, and the normalization in
§3 need not describe the orbit.

Similarly, the cycle units themselves always exist, but log need not
identify their group with an additive vector space when p<m. Theorem
4.1 is not promoted to all characteristics by testing the same linear
equations. A different treatment of these unit groups is still required.

## 7. General marked filtered deformations: a reusable gauge elimination

The same linear normalization removes a different choice in the full
recognition program: the splitting of a radical filtration. The following
statement applies to arbitrary finite-dimensional basic algebras, without
uniserial or rank restrictions, but is a classification of *marked*
deformations rather than a normed-basis criterion.

Let B=S⊕B₁⊕⋯⊕B_(L−1) be the radical-graded algebra of a
finite-dimensional split basic algebra with radical J satisfying J^L=0.
Put B_+=⊕_(i≥1)B_i and fix an identification gr A≅B, including S.
Take L≥2 and char k=0 or char k=p≥L. An S-bimodule splitting of the
radical filtration identifies A with B as filtered vector spaces, and
its product on B_+ has the form

    μ=μ₀+w,
    w∈W_B=⊕_(r>0)Hom_(S-S)(B_+⊗_S B_+,B_+)_r.    (7.1)

Here μ₀ is the graded product and the subscript r means raising total
input degree by r. Associativity cuts out a subset of this affine space;
the argument acts on the whole space and hence also on that subset.

The changes of splitting form U_B=1+E_B, where E_B consists of all
S-bimodule endomorphisms of B_+ strictly raising degree. Such maps are
extended by zero on S. They are nilpotent; finite exp and log identify
the group U_B with E_B in the stated characteristic range.

The group acts on products by

    g⋅μ=g μ(g^(-1)−,g^(-1)−).

On k⊕W_B its infinitesimal operator for D∈E_B is

    T_D(z,w)=(0, −z δ_BD + D w
                        −w(D⊗1)−w(1⊗D)),          (7.2)

where δ_BD(x,y)=xD(y)−D(xy)+D(x)y is the Hochschild coboundary
for the graded product. Every term strictly raises internal degree. Thus
the operators T_D are strictly triangular after ordering coefficient
coordinates by internal degree.

Their exponentials give the whole U_B-action. To check the characteristic
bound, D on B_+ has nilpotence index at most L−1. On products of
nonnegative internal degree, the possible output degrees are bounded by
L−1 while both input degrees are positive. Consequently every relevant
finite-exponential identity uses only denominators with prime factors
less than L. The characteristic-zero identities for transport of a
bilinear map therefore reduce over Z[1/(L−1)!], just as in Lemma 2.1.

Applying §3 to (1,w) yields a normal form N_B(μ), computed by linear
stabilizer equations involving (7.2) and finite exponentials. For fixed
graded coefficient coordinates,

    N_B(μ)=N_B(ν)
      ⇔ μ and ν are related by an S-fixing filtered algebra
         isomorphism inducing the identity on B.                 (7.3)

Indeed the group elements in U_B are exactly the filtered S-bimodule
isomorphisms inducing the identity on the associated graded vector space;
transport of multiplication characterizes those that are algebra
isomorphisms. Lemma 3.1 proves completeness of the normal form. Different
filtration splittings give the same value.

No preferred embedding of S into A is required: two lifts of the primitive
idempotents are conjugate by a unit congruent to 1 modulo J. Such
conjugation induces the identity on gr A, since [J,J^r]⊆J^(r+1),
and aligns the two embeddings before applying (7.3).

This gives an explicit way to remove *all* filtration-splitting choices,
at arbitrary Loewy length, using Hochschild coboundaries together with
their integrated action. It does not assert that the ordinary HH² class
alone suffices: the stabilizers are recalculated using the current full
product, and higher coefficients participate in the normalization.

Nor is N_B intrinsically a fixed vector without a marking and coefficient
coordinates. Changing the grading coordinates transports its orbit
classification. For unmarked algebras one must still account for graded
automorphisms of B, and identifying which resulting orbits admit normed
bases remains unresolved. This general gauge elimination is a reusable
tool for that problem, not a redefinition of its completion condition.

## 8. Precise precedent and evidence assessment

J. Böhm and S. Papadakis's Singular library `orbitparam.lib`, version
4.1.1.0 (December 2017), explicitly implements triangular unipotent orbit
parametrization from Lie-algebra generators, using the Chevalley–Rosenlicht
theorem as presented in Corwin–Greenleaf, Theorem 3.1.4. Its `maxZeros`
procedure solves the resulting coordinates successively to obtain an orbit
representative. This is direct precedent for the normalization mechanism
in §3; no claim to invent that mechanism is made.

The original library source was inspected through the versioned
[Debian source archive](https://sources.debian.org/src/singular/1%3A4.1.1-p2%2Bds-3/Singular/LIB/orbitparam.lib),
and saved unchanged as `references/inbox/singular-orbitparam-4.1.1.lib`.
Locators: identity and scope lines 1–29; `tangentGens` lines 75–112;
`parametrizeOrbit` documentation and implementation lines 215–253;
`maxZeros` lines 277–330. Its advertised positive-characteristic bound
uses the total matrix size. We use the more specific filtration bound,
proved in Lemma 2.1 and §7; this is not attributed to the library.
The Corwin–Greenleaf book itself was not inspected in this run, and its
precise theorem is not used as a substitute for the proofs above.

Graph cohomology modulo endpoint units, the ray/stem definitions, and
scalar coordinate normalization retain the precedents recorded in §7 of
the preceding note. The use of Hochschild coboundaries for infinitesimal
changes of multiplication is classical Gerstenhaber deformation theory;
the local source check is recorded in the earlier middle-composition note.

No exact source for the combined scalar-pairing recognition theorem was
identified by the focused searches. This is not an exhaustive priority
audit and does not establish novelty. The full intrinsic-characterization
goal remains open in this program.

## Canonical implications

- Strengthen Claim 97 to arbitrary pairing ranks in characteristic zero
  or characteristic at least the middle length. Preserve its stronger
  common-rank characteristic bound and its previously proved examples.
- Extend Claim 94's mixed-rank single-cycle positive range to p≥m;
  retain the forest statement in all characteristics.
- The weighted coordinate compatibility problem is settled in this range.
  Small characteristic, general middle rings and higher-dimensional
  composition targets remain outside the scalar recognition theorem.
- Preserve §7 as a general gauge-elimination tool, with its marking and
  characteristic restrictions. It does not characterize normed bases or
  settle the residual graded-automorphism and allowable-orbit problems.
