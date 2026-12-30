# Cycle jets and intrinsic recognition of middle compositions

Date: 2026-11-01T13:17:33+09:00
Agent: Codex
Status: proved/agent; symbolic constructing-agent proofs, not independently
audited or owner-checked. No computational certificate or novelty claim.

This continues the full intrinsic-recognition program beyond auxiliary tensor
products. The result eliminates generator choices for nondegenerate scalar
pairings through a truncated polynomial ring, with arbitrary length and any
number of cycles. Section 3 also treats pairings of any common rank. The
result does not cover arbitrary algebras, varying pairing ranks, or small
positive characteristic. The full goal remains unresolved.

The invariant is obtained from the existing projective composition maps.
It is a graph-cohomology class with coefficients in the radical of the middle
endomorphism ring. A finite normalization of this class gives an exact test;
there is no remaining search over projective Hom bases or tensor products.
The proof also shows why the ray and stem categories lose relevant data.

## 1. Categorical hypotheses and the invariant

Let k be algebraically closed, m≥2, and assume char k=0 or char k=p≥m.
Consider the scalar-pairing class of
[the earlier note](2026-11-01-114314-middle-composition-and-marked-deformation-cones.md),
now with every pairing nondegenerate. Explicitly there is one middle object
v with endomorphism ring R≅k[t]/(t^m), source objects i∈I and sink objects
j∈J with endomorphism rings k, and off-diagonal corners

    A(i,v)=a_i R,       A(v,j)=R b_j,
    A(i,j)=k c_ij for (i,j)∈E⊆I×J.

There are no other off-diagonal corners. Multiplication through v is

    (a_i r)(s b_j)=ℓ_ij(rs)c_ij,

where every ℓ_ij is a Frobenius functional: the bilinear form
(r,s)↦ℓ_ij(rs) is nondegenerate. This is equivalent to ℓ_ij being nonzero
on soc R. Multiplication follows the displayed corner order. The same
data are read from the indecomposable-projective category with the usual
opposite convention for right modules. The vectors a_i,b_j,c_ij are only
temporary coordinates.

Put G=(I⊔J,E), L=rad R, and

    V=H¹(G;k)=k^E/{(x_i+y_j)_(i,j):x_i,y_j∈k}.

This is ordinary graph cohomology after changing the sign at the source
vertices. Disconnected graphs are allowed: all components share R.

Choose any Frobenius functional λ:R→k. There is a unique unit h_e∈R×
such that ℓ_e(r)=λ(h_e r). Let ε:R→k be the residue homomorphism and
write h̄_e=h_e/ε(h_e)∈1+L. Define

    η_A=[(log h̄_e)_e] ∈ V⊗_k L,                  (1.1)
    log(1+x)=Σ_(n=1)^(m−1) (−1)^(n+1)x^n/n.

All denominators are invertible under the characteristic hypothesis.
The finite exponential is its inverse, and log is an isomorphism from
the commutative group 1+L to the additive group L.

**Proposition 1.1.** The class η_A is independent of the temporary
generators and of λ. It is transported naturally by isomorphisms of the
projective category, through the induced maps on G and R. For fixed
labelled G and fixed R, two systems of pairings give isomorphic categories
by an isomorphism fixing R if and only if their classes η agree. Allowing
an automorphism of R replaces equality by its natural action on V⊗L.

**Proof.** Replacing a_i,b_j,c_e by a_iα_i,β_jb_j,γ_ec_e multiplies
h_e by α_iβ_j/γ_e, with α_i,β_j∈R× and γ_e∈k×. Normalization removes
γ_e and all residue scalars. Taking logarithms adds the coboundary
log ᾱ_i+log β̄_j.

Every other Frobenius functional has the form λ'(r)=λ(wr), w∈R×.
Its coefficients are w^(-1)h_e. This subtracts the same log w̄ from
every edge, which is a coboundary: assign that value at every source
vertex and zero at every sink. This also proves naturality under a change
of the middle ring.

Conversely, equality of η means that the logarithms differ by such a
coboundary. Exponentiating supplies the necessary endpoint units; independent
terminal rescalings remove the remaining constants. These changes intertwine
all compositions. Any isomorphism fixing the vertex idempotents and R has
exactly these forms on the free rank-one adjacent corners and the
one-dimensional terminal corners. For an isomorphism inducing σ on R,
first transport one system along σ and apply the preceding argument. □

Complete primitive idempotent systems can be aligned by conjugacy, so this
is a statement about the category, not a restriction to a preferred
idempotent embedding. Relabelling the graph acts on V in the evident way.

## 2. The finite list to be recognized

Let R₀=k[T]/(T^m). For each array

    δ=(δ_(e,r)) ∈ {0,1}^(E×{1,…,m−1}),

form the graph-cohomology-valued polynomial

    Ψ_δ(T)=[(log(1+Σ_(r=1)^(m−1) δ_(e,r)T^r))_e]
              ∈ V⊗rad R₀.                         (2.1)

These form a finite list determined by G,m,k. The construction only uses
graph cohomology and truncated polynomials; it is not a list of bases for
Hom spaces of the input algebra.

**Theorem 2.1.** A has a normed multiplicative basis if and only if η_A
is carried to one of the Ψ_δ by an isomorphism R≅R₀. Section 3 replaces
this isomorphism-orbit condition by a finite, explicit signature test.

**Proof.** First suppose A is normed. Align its primitive idempotents
with the displayed ones. The corner R then has a normed basis. A basis
element u of valuation one has nonzero powers of all valuations below m;
these exhaust its basis, giving 1,u,…,u^(m−1).

A basis element a'_i outside A(i,v)L generates its free rank-one
corner. Its products a'_i u^r have distinct valuations and exhaust that
corner. The same argument gives u^r b'_j on the outgoing corners. Each
terminal corner has a single basis vector c'_e. Nondegeneracy implies
that the moment at u^(m−1) is nonzero and hence equals 1. All lower
moments belong to {0,1}. Relative to the functional extracting the
coefficient of u^(m−1), the resulting h_e therefore has the form

    1+Σ_(r=1)^(m−1) δ_(e,r)u^r,    δ_(e,r)∈{0,1}.

Proposition 1.1 gives the stated condition on η_A.

Conversely, choose a uniformizer u realizing equality with Ψ_δ.
Use the coefficient-of-u^(m−1) functional. The normalized logarithmic
edge coefficients differ from those in (2.1) by a coboundary. Endpoint
units obtained by exponentiation remove this difference; terminal
rescalings make the constant coefficient of every h_e equal to 1.
All moments are now 0 or 1. The powers of u, the adjacent module powers,
and the terminal generators are therefore closed under products up to zero.
All nonidentity elements span the radical. Each radical power is spanned
by products of these elements and hence by a subset of the same basis.
The basis is normed. □

The orbit condition in Theorem 2.1 alone would still leave a continuous
choice of uniformizer. The next step removes that choice rather than
declaring the orbit formulation to be the finished recognition test.

## 3. Normalized signatures: eliminating reparametrization

Choose a spanning forest and an ordering of the remaining edges of G.
The associated fundamental cycles identify V with k^β, β=β₁(G).
These are combinatorial coordinates, not bases of projective Hom spaces.
Changing them transports the input and the finite template list together.

Let 0≠η∈V⊗L. Define r by

    η∈V⊗L^r,        η∉V⊗L^(r+1),    1≤r<m.

Let j be the first cycle coordinate with valuation r, and let q∈L^r
be this coordinate of η. Choose a uniformizer u of R with

    u^r=q.                                         (3.1)

Such a root exists: in temporary coordinates q=t^r c(1+w), c≠0;
choose an r-th root of c and solve for an r-th root of 1+w by successive
coefficients. Every coefficient equation has nonzero leading coefficient r.
Only coefficients below degree m−r are required. Our characteristic bound
ensures r is invertible.

There are unique v_s∈V such that

    η=Σ_(s=r)^(m−1) v_s u^s.                       (3.2)

The j-coordinate of v_r is 1 and that of each v_s, s>r, is zero.
Define the signature of η to be r,j and the finite orbit of the tuple
(v_r,…,v_(m−1)) under

    (v_s)_s ↦ (ζ^(−s)v_s)_s,       ζ^r=1.           (3.3)

The zero class has a separate zero signature.

**Lemma 3.1.** This signature is independent of the root in (3.1) and
is a complete invariant for the action of Aut_k(R) on V⊗L, with V fixed.

**Proof.** If u' is another uniformizer root, then u'=u z for a unit z,
and z^r=1 modulo L^(m−r). Since r is invertible and k algebraically
closed, z=ζ modulo L^(m−r) for an r-th root of unity ζ. This follows
either by factoring z^r−1 into its distinct linear factors or by
successive coefficients. Hence

    u'=ζu mod L^(m−r+1).

For every s≥r, the difference between (u')^s and ζ^s u^s lies in
L^(m+s−r)=0. The coefficient tuples therefore differ precisely by
(3.3). In particular no unrecorded continuous root ambiguity remains.

An automorphism of R transports q and its roots, so preserves the
signature. Conversely, if two signatures agree, adjust a chosen root by
ζ so that their coefficient tuples agree. The ring isomorphism sending
one uniformizer to the other then carries one η to the other by (3.2).
The integers r and j are invariant because a change of uniformizer
rescales the entire leading vector by a common nonzero scalar. □

**Corollary 3.2 (finite intrinsic recognition).** Compute the signature
of η_A and of the finitely many Ψ_δ in (2.1). Then

    A is normed ⇔ its signature equals a template signature.      (3.4)

The test uses the original composition maps, graph linear algebra,
truncated logarithms, and one root extraction of degree at most m−1.
The remaining ambiguity is the finite group of r-th roots of unity.
It searches over neither Hom bases nor continuous uniformizer parameters.
It can be expensive: no polynomial-time assertion is made.

For β=0 the class vanishes. For β=1 every nonzero class is equivalent
to T^r for its valuation r. A Boolean template supported at one non-tree
edge with polynomial 1+T^r has logarithm of valuation r, so supplies
every such signature. Thus all algebras in this nondegenerate class are
normed when β≤1, also in characteristic p≥m. For larger β the relative
coefficients of the other cycles remain genuine invariants.

### Pairings of a common smaller rank

The same recognition test applies if every pairing has rank d, for any
1≤d≤m. Its characteristic requirement is char k=0 or char k=p≥d,
regardless of m. Put R_d=R/(rad R)^d and I=(rad R)^(m−d). The
coefficients h_e relative to a Frobenius functional on R all generate I.
Choose one generator ξ of I and write

    h_e=ξ u_e,       u_e∈R_d×.

The unit u_e is unique in R_d. Its normalized logarithmic edge class
η_A∈H¹(G;k)⊗rad R_d is independent of ξ: another choice multiplies
all u_e by the same unit, giving a coboundary. Changes of λ and of
adjacent and terminal generators have exactly the effects in Proposition
1.1. The quotient R_d and the ideal I are intrinsic.

If d≥2, use the template list (2.1) and the signatures of §3 with d in
place of m. This is again necessary and sufficient for a normed basis.
Indeed, in a normed power basis with uniformizer u the highest nonzero
moment on every edge has degree d−1, and all moments of larger degree
vanish. Relative to the coefficient-of-u^(m−1) functional, the coefficient
is therefore

    u^(m−d)(1+Σ_(r=1)^(d−1) δ_(e,r)u^r).

The common factor u^(m−d) is precisely a choice of ξ and disappears
from graph cohomology. Conversely, lift the uniformizer of R_d supplied
by the signature test to a uniformizer of R, and lift the endpoint units
from R_d to R. Use ξ=u^(m−d). The proof of Theorem 2.1 then gives
moments in {0,1} through degree d−1 and zero thereafter, so all corner
power bases are multiplicative. No logarithm of length m is needed.

For d=1, every functional factors through the residue field, and terminal
rescalings directly give a normed basis in every characteristic. Thus this
case has a single, zero signature.

This extension includes uniform degeneracy. It does not settle varying
ranks: factoring h_e then introduces different powers of the middle
uniformizer, whose effects no longer cancel on every cycle.

### The remaining coordinate action for varying ranks

There is still an exact reduction of this case to cycle units, in every
characteristic. Let the rank on edge e be d_e, set s_e=m−d_e, and choose
coordinates h_e=t^(s_e)u_e with u_e a unit modulo t^(d_e). Normalize
the residue of each u_e to 1. Choose a maximum-weight spanning forest,
giving edge e the integer weight d_e. If c is a non-tree edge, every
forest edge on its fundamental cycle has weight at least d_c: exchanging
a lighter forest edge for c would increase the total forest weight.
Thus the alternating product

    Q_c=∏_(e in cycle c) u_e^(ε_(c,e)) mod t^(d_c),
    S_c=Σ_(e in cycle c) ε_(c,e)s_e,               (3.5)

is well-defined, with signs ε_(c,e) alternating and positive on c.
It is unchanged by endpoint units and terminal scalings. Changing the
Frobenius functional multiplies every edge coefficient by the same unit;
there are equally many positive and negative edges, so this also cancels.

The Q_c form a complete invariant of these unit changes for the fixed
uniformizer: root each forest component, recursively normalize its edge
units to 1 using the surjections between truncated unit groups, and the
remaining unit on chord c is exactly Q_c. Hence equality of all Q_c
allows two systems to be normalized to the same coefficients. All unused
coefficients beyond d_e have no effect on the functionals.

If t'=t v is another uniformizer and v̄=v/v(0), their transformation,
as elements of the truncated ring, is

    Q'_c=Q_c v̄^(−S_c) mod t^(d_c).                (3.6)

Indeed each coefficient unit acquires the factor v̄^(−s_e), apart
from the common factor from changing the Frobenius functional; multiply
around the cycle. To express Q'_c in the new coordinate, one must also
substitute t as a series in t'. When all d_e are equal, all S_c=0,
and this is exactly the reparametrization removed by the signatures above.
For varying ranks the truncation lengths differ and some S_c can be
nonzero. Removing this simultaneous weighted action is the precise next
obstruction within the scalar-pairing class. Equations (3.5)–(3.6) are
a reduction, not a claim that the varying-rank recognition problem is solved.

## 4. A second-order obstruction with an explicit exact parameter set

Take m=3 and G=K_(2,3). Relative to the coefficient-of-t² functional,
set

    h_11=h_12=h_13=h_21=1,
    h_22=1+t,       h_23=1+q t².                    (4.1)

Here char k≠2, within the theorem's characteristic range. Choose cycle
coordinates

    [f] ↦ (f_22−f_12−f_21+f_11,
            f_23−f_13−f_21+f_11).

Then

    η_A=(1,0)t+(−1/2,q)t².                         (4.2)

For a Boolean template write its edge coefficients as δ_e,ε_e∈{0,1},
and D=[δ], E=[ε]∈k². Its logarithm is

    D T+(E−D/2)T²,

since δ_e²=δ_e. A uniformizer u=a t+b t², a≠0, realizes this template
exactly when

    aD=(1,0),
    bD+a²(E−D/2)=(−1/2,q).                         (4.3)

Write d_j=δ_2j−δ_1j∈{−1,0,1}; then
D=(d_2−d_1,d_3−d_1). The first equation requires D₂=0 and D₁≠0.
The possible nonzero D₁ are ±1 and ±2, interpreted in k; all are
realized with D₂=0. The second coordinate of E can independently take
any value in {−2,−1,0,1,2}, because ε is independent of δ. Equation
(4.3) therefore requires

    q=E₂/D₁².

Every such value suffices: take a=1/D₁ and solve the first coordinate
of the second equation for b. Consequently the exact test is

    A_q is normed ⇔ q∈{0, ±1, ±2, ±1/4, ±1/2}.     (4.4)

The set is interpreted in the ground field, so some values can coincide
in positive characteristic. This is an exhaustive symbolic derivation,
not a sampled or computer-enumerated test.

These algebras have dimension 29. In characteristic zero A_0 is normed
and A_3 is not. Their first-order classes η modulo V⊗L² agree, so the
dual-number obstruction by itself misses the difference. Their associated
graded algebras agree and are normed. Their ideal lattices are distributive:
every corner has a chain of subbimodules, and sums and intersections of
two-sided ideals are componentwise in these chains.

## 5. Ray and stem categories do not retain the invariant

For every algebra in §1, not just (4.1), the ray and stem categories
depend only on G and m. This statement holds in every characteristic;
it does not use logarithms.

The adjacent corner subbimodules are a_i t^r R and R t^s b_j.
Their product spans k c_ij exactly when

    r+s≤m−1,                                       (5.1)

because ℓ_ij is nonzero on t^(m−1). Otherwise their product is zero.
The local and adjacent actions are just addition of valuations, with
truncation at m. These are all the nontrivial products in the stem
category, so it is independent of every h_e.

For ray composition, use the standard definition: the product of the
rays of μ,ν is zero when νμ belongs to ν(rad R)μ; otherwise it is
the ray of νμ. In the present multiplication convention the analogous
subspace is (a_i t^r)(rad R)(t^s b_j). If r+s<m−1 this subspace
is all of k c_ij, so the ray product is zero. If r+s=m−1 this
subspace is zero and the actual product is nonzero. If r+s≥m the
actual product is zero. Thus the incoming-outgoing ray product is
nonzero exactly when

    r+s=m−1.                                       (5.2)

Again all remaining products are determined by valuations. The rays
themselves are the same finite sets indexed by valuations. This proves
the assertion for the whole categories, including their compositions.

In particular A_0 and A_3 from §4 in characteristic zero have isomorphic
ray categories and isomorphic stem categories, while only A_0 is normed.
No property of those two unmarked categories, even taken together, can
recognize normed bases throughout the distributive class. This does not
exclude retaining additional lifting data from the original category.

## 6. Obstructions can occur at any order of the cycle invariant

For any m≥3 in the theorem's characteristic range, again use K_(2,3)
and put h_22=1+t, h_23=1+q t^(m−1), all other h_e=1. Then

    η_A=(log(1+t), q t^(m−1)).

The first coordinate has valuation one, so its canonical uniformizer
in §3 is u=log(1+t). Since t=u+terms of degree at least two,

    η_A=(u, q u^(m−1)).                             (6.1)

There is no root-of-unity ambiguity when r=1. Hence distinct q give
distinct labelled normalized signatures. The finite template list implies
that only finitely many q can give normed algebras. The allowable q lie
in the prime field: a template that could match (6.1) has first-coordinate
valuation one, and expressing its other coordinate in that first coordinate
uses formal inversion with nonzero linear coefficient in the prime field.
Every resulting coefficient remains in that field.

Thus any q outside the prime field is a non-normed example, whereas q=0
is visibly normed. For fixed m these examples have identical η modulo
V⊗L^(m−1), identical associated graded algebras, and identical ray and
stem categories. Their dimension is 6m+11. The obstruction is invisible
through all preceding orders of this cycle invariant.

They also have identical proper radical truncations. Their radical power
J^(m+1) is precisely the direct sum of terminal corners, and J^(m+2)=0.
Indeed each c_e is the nonzero product a_i t^(m−1)b_j up to a scalar;
all other corners have maximal path lengths at most m. Quotienting by
J^(m+1) removes every terminal composition and leaves a fixed normed
algebra with monomial zero relations. Its further radical truncations are
also fixed and normed. This concerns quotients A/J^s with 1≤s≤m+1;
it is not a claim about all proper quotients.

## 7. Literature comparison and remaining scope

The graph-cohomology mechanism is classical. Chad Couture,
*Skew-Zigzag Algebras*, SIGMA 12 (2016), 062,
[arXiv:1509.08405v2](https://arxiv.org/abs/1509.08405v2), treats
vertex-fixing graded isomorphisms through H¹(G;k×), and arbitrary graded
isomorphisms by a further graph-automorphism quotient. Local source:
`references/items/arxiv/1509.08405v2/source/sigma16-062.tex`, identity
lines 132–143, section assumptions line 475, and the vertex-fixing theorem
and proof lines 782–832. His coefficient group and algebra class differ
from ours. This is precedent for cycle products modulo vertex changes,
not a source for the normed-basis recognition theorem here.

The normalization of a scalar power series by a coordinate change is also
classical. Nguyen Hong Duc, *The right classification of univariate power
series in positive characteristic*,
[arXiv:1210.2868v1](https://arxiv.org/abs/1210.2868v1), local
`source/arxiv-source.tex`, lines 78–87, defines right equivalence and
explains the elementary characteristic-zero normalization by solving for
the coordinate coefficients. Our finite-root proof specifies why the
argument works for truncated rings when p≥m, and keeps the simultaneous
remaining cycle coordinates. No small-characteristic classification is
imported from that paper.

For stem and ray categories, Bongartz,
[arXiv:1301.4088v2](https://arxiv.org/abs/1301.4088v2), local
`source/arxiv-source.tex`, lines 215–245, recalls their definitions and
credits Kupisch and BGRS respectively. Equations (5.1)–(5.2) compute those
definitions directly. The foundational normed-basis convention remains
BGRS, §1.1, as checked in the earlier thread records.

Focused source discovery did not identify the exact finite-signature test
or parameter set (4.4). It was not an exhaustive priority audit; no claim
of novelty or literature-certified open status follows.

The positive result still depends on special composition structure:
one uniserial middle ring, free rank-one adjacent modules, scalar targets,
and pairings of a common rank. General local rings, higher-dimensional
targets, varying pairing ranks and small characteristic remain outside it. The
counterexamples show that passing only to ray/stem categories cannot bridge
this gap. The useful mechanism is to retain composition coefficients as
intrinsic cohomology and remove its coordinate action explicitly.

## Canonical implications

- Add the finite intrinsic cycle-signature criterion in its full stated
  arbitrary-length and arbitrary-graph scope, with the good-characteristic
  restriction, including the extension to any common pairing rank d with
  the bound p≥d rather than p≥m.
- Retain the dual-number mixed-rank theorem and the forest/single-cycle
  theorem: neither is subsumed because of their different rank and
  characteristic scope.
- Record the exact 29-dimensional family and the failure of the pair of
  ray and stem categories to recognize normed bases, even for distributive
  algebras with identical normed associated graded algebras.
- Keep the full characterization goal active. No auxiliary-product
  reconstruction or special-class result is counted as its completion.
