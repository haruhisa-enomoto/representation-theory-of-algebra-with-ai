# Binary circuit homology and recognition of rank-one transports

Date: 2026-11-01T15:24:21+09:00
Agent: Codex
Status: proved/agent; symbolic constructing-agent arguments, not independently
audited or owner-checked. Classical matroid inputs are identified in §8.
No novelty claim and no computational claim.

## 1. Scope and categorical input

The [graphic-kernel criterion](2026-11-01-151335-kernel-line-generation-and-intersection-obstruction.md)
leaves higher-dimensional kernels unresolved. In characteristic two, the
opposite end of the rank range has a useful answer: rank-one maps can have
arbitrarily large kernels, but their outgoing linear forms are recognized
by binary matroids. This yields a complete criterion for all one-point
extensions of incidence algebras whose nonidentity module transports have
rank at most one. The poset and all fiber dimensions are unrestricted.

The criterion uses circuit homology, incoming image lines, and a finite
integer-character obstruction. It involves no auxiliary product on modules
and no existential choice of compatible Hom bases. The input is the given
projective composition configuration. It is still a proper class of
algebras and does not resolve the general characterization program.

Let k be algebraically closed of characteristic two, P a finite nonempty
poset, B=I(P,k), and M a finite-dimensional right B-module. Write

    V_x=M_x,       T_xy:V_x→V_y,       T_yz T_xy=T_xz,
    A(P,M) = [ k  M ]
             [ 0  B ].

Assume rank T_xy≤1 for every strict relation x<y. Identity transports
are excluded from this rank restriction. In A, the new vertex * satisfies
e_*Ae_x=V_x, and multiplication by the incidence vector b_xy is T_xy.
These are Hom spaces and composition maps between indecomposable projectives.

At a vertex y, let I_y be the set of distinct nonzero image lines of
T_xy for x<y. Choose a nonzero vector w_yl on each l∈I_y, as a
temporary representative. For each nonzero T_xy there is a unique
nonzero functional λ_xy∈V_x* such that

    T_xy(v)=λ_xy(v) w_y,l(xy),       l(xy)=Im T_xy.

For each x let E_x be the set of its nonzero outgoing transports and
let N_x be the linear matroid of their indexed functional lines. Scaling
a functional does not change this matroid. Its rank is

    r_x = rank(V_x → ⊕_{y:(x,y)∈E_x} Im T_xy).

More generally its rank on a subset is the rank of the corresponding
combined transport map. Thus its entire dependence data is intrinsic.

## 2. Circuit homology detects binary matroids

For a finite matroid N on E define

    H_circ(N;F₂) = F₂^E / ⟨Σ_{e∈C} e : C a circuit of N⟩.

A circuit is a minimal dependent subset. This quotient is the mod-two
version of the first homology group defined by Igusa; it is not Hochschild
homology or an Ext group of A. We use the subscript to make that distinction
explicit. A matroid is binary if it has a representation over F₂.

### Lemma 2.1

For a matroid N of rank r,

    dim_F₂ H_circ(N;F₂) ≤ r,

with equality if and only if N is binary.

**Proof.** For any matroid basis B and e∉B, the fundamental circuit
C_e⊆B∪{e} expresses the class of e as the sum of the other classes
in C_e. Hence the classes of B span H_circ, proving the bound.

If equality holds, the classes of every matroid basis form a vector-space
basis. Every independent subset therefore maps to an independent subset,
whereas every dependent subset contains a circuit whose sum maps to zero.
The map e↦[e] is a binary representation of N.

Conversely, in a binary representation every circuit has its unique
dependence with all coefficients one. The representation factors through
H_circ and has rank r. The bound is therefore an equality. □

This proves the precise classical homology criterion used here. It gives
a finite test from the ranks of combined transports: determine their
circuits and compute the rank of the circuit-incidence matrix over F₂.
No efficiency bound or performed computation is asserted.

### Lemma 2.2: binary normalization in characteristic two

Suppose nonzero vectors f_e over k represent a binary matroid N. There
are scalars d_e∈k× such that Ω=span_F₂{d_e f_e} has F₂-dimension r,
where r=dim_k span_k{f_e}, and k⊗_F₂ Ω identifies with that k-span.

**Proof.** Normalize on a matroid basis to a matrix [I|D]. Its support
is determined by the fundamental circuits. Since N is binary, replacing
the nonzero entries of D by one gives a matrix D₀ such that [I|D₀]
represents N over F₂ and over k.

The bipartite support graph has row vertices and nonbasis-column vertices.
On a chordless cycle, the corresponding square submatrix has exactly two
determinant terms. Its determinant is zero over F₂. The associated
replacement of basis columns is therefore a nonbasis of N, so the same
minor of D is zero. In characteristic two this says that the alternating
product of its entries around the cycle equals one. Splitting cycles
along chords gives the same identity for all cycles.

Normalize entries to one along a spanning forest by row and column
scalings. The cycle identities make every remaining nonzero entry one.
Compensate row scalings by scalings of the identity columns. The resulting
matrix represents individually scaled original vectors in a new basis
and has entries in F₂. This proves the assertion. □

This is the characteristic-two case of classical projective uniqueness
of binary representations. The argument also gives a way to construct
the scalars; it does not quantify over unknown compatible algebra bases.

### Lemma 2.3: the remaining freedom

Partition E into the connected components of its matroid, with coloops
as singleton components. The k-spans S_a of the components form a direct
sum. If d_e and d'_e are two normalizations as in Lemma 2.2, then

    d'_e/d_e = α_a       for e in component a

for some α_a∈k×. Thus every possible F₂-form supplied by a normalization
is ⊕_a α_a Ω_a, where Ω_a=span_F₂{d_e f_e:e∈a}.

**Proof.** Binary representations of the same labelled matroid over F₂
are uniquely linearly isomorphic: fix a matroid basis, and the fundamental
circuits determine every other column. The isomorphism between the two
normalized F₂-spans extends to a k-linear automorphism L of their common
k-span with L(f_e)=(d'_e/d_e)f_e.

On any circuit, apply L to its minimal dependence. Subtract one
eigenvalue times the original dependence. Minimality forces all its
eigenvalues to agree. This propagates along matroid components. Conversely,
each component may be scaled independently. Their spans form a direct sum
because a minimal dependence crossing different spans would be a circuit
joining those components. □

## 3. Local tests at each vertex

The first two conditions are:

    (L1) The distinct lines in I_x are linearly independent in V_x.
    (L2) dim_F₂ H_circ(N_x;F₂)=r_x.

Assuming (L2), apply Lemma 2.2 to the outgoing functionals λ_xy. Fix one
normalization d_xy and write Ω_xa for the F₂-spans of the matroid
components. Choose an F₂-basis ω_xaj of each Ω_xa.

For each incoming line l∈I_x and each component a, form the evaluation
vector

    (ω_xaj(w_xl))_j.

The third condition is:

    (L3) In each such vector, all its nonzero entries are equal.

For a nonzero evaluation vector, call this common entry β_xla∈k×.
A zero evaluation vector creates no β or constraint.

Condition (L3) means that each nonzero evaluation vector is proportional
to an F₂-vector. It is independent of the chosen F₂-basis: an invertible
F₂ matrix takes a vector βu with u∈F₂^d to another such vector with
the same β. It is also unaffected by changing normalization, because
Lemma 2.3 only scales each component, and by scaling w_xl. The constants
β change predictably; the equations below absorb those changes.

## 4. The scalar obstruction

Introduce nonzero scalar variables

    α_xa   for each outgoing matroid component at x,
    q_xl   for each incoming line at x,
    s_xy   for each strict relation x<y, including zero transports.

If T_xy≠0, let a(xy) denote the component containing λ_xy. Impose

    q_xl α_xa = β_xla⁻¹                              (4.1)

whenever β_xla is defined,

    s_xy q_y,l(xy)⁻¹ α_x,a(xy)⁻¹ = d_xy               (4.2)

whenever T_xy≠0, and

    s_xy s_yz s_xz⁻¹ = 1                             (4.3)

for every strict chain x<y<z. There is no equation (4.2) for a zero
transport. Its incidence basis vector still participates in (4.3).

This is a finite monomial system z^{m_j}=c_j, with integer exponent
vectors m_j and nonzero constants c_j. Define its integer relation group

    R=ker(Z^{equations} → Z^{variables}),
    (u_j) ↦ Σ_j u_j m_j.

Its exact solvability criterion over algebraically closed k is

    (S)  ∏_j c_j^{u_j}=1 for every u∈R.              (4.4)

It suffices to test a Z-basis of R. Necessity follows by multiplying
equations. Conversely, (4.4) makes m_j↦c_j a well-defined character on
the subgroup generated by the m_j. It extends to the ambient free
abelian group because k× is divisible: in Smith normal form, the required
extensions are roots of nonzero scalars, which exist in k. Those values
solve the system. This is an elementary character-extension test, not a
choice of basis for A.

## 5. Recognition theorem

### Theorem 5.1

Under the hypotheses in §1, A(P,M) has a normed multiplicative basis
if and only if (L1), (L2), (L3), and (S) hold.

**Necessity.** Conjugate a normed basis to align its primitive identities
with the displayed vertices. Its old corner vectors are c_xy=s_xy b_xy.
Their nonzero products force (4.3). Each nonzero rank-one transport has
image a target basis line. Distinct such image lines must therefore be
independent, giving (L1). Write the target basis vector on that line as
q_yl w_yl.

For every outgoing edge at x, the functional

    (s_xy/q_y,l(xy)) λ_xy

has values in {0,1} on the chosen source basis. These functionals give
a binary representation, so (L2) holds. Their F₂-span has dimension r_x,
since a matrix over F₂ has the same rank over F₂ and k. Lemma 2.3
compares this normalization with the fixed d_xy: on component a its
ratio is one scalar α_xa. This is (4.2).

Every incoming basis vector q_xl w_xl has values in {0,1} under all
forms in ⊕_a α_xa Ω_xa. Hence each original evaluation vector has all
nonzero entries equal, giving (L3); their normalization gives (4.1).
The resulting solution proves (S).

**Sufficiency.** Choose a solution of (4.1)–(4.3). At vertex x put
Ω'_x=⊕_a α_xa Ω_xa, and prescribe the incoming vectors q_xl w_xl.
By (L1) these are linearly independent. By (L3) and (4.1), every form
in Ω'_x takes an F₂-value on each prescribed vector.

We claim that these prescribed vectors extend to a k-basis of V_x on
which every form in Ω'_x takes values in F₂. To prove this, evaluate
an F₂-basis of Ω'_x to obtain a surjection V_x→k^{r_x}. Its kernel
is C_x, the common kernel of the outgoing maps. The prescribed vectors
map into F₂^{r_x}. Their F₂-span and k-span have the same dimension.
Extend a basis of that F₂-span to F₂^{r_x} and lift the added vectors
to V_x. Finally, if U is the k-span of the prescribed vectors, add a
complementary basis to U∩C_x inside C_x. The prescribed vectors, the
new quotient lifts, and these kernel vectors form the required basis.

Use this basis at every vertex. For a nonzero edge, α_x,a(xy)d_xy λ_xy
belongs to Ω'_x and therefore has only zero or one as its values on
the source basis. Equation (4.2) says precisely that s_xy T_xy sends
a source basis vector to zero or q_y,l(xy)w_y,l(xy), its designated
target basis vector. Zero transports impose no further condition.
By (4.3), the c_xy=s_xy b_xy form a multiplicative incidence basis.
Together with the vertex bases and e_*, this gives a multiplicative
basis of A(P,M).

It is adapted to all radical powers. Each old incidence corner of J^n
is zero or its entire one-dimensional space. For n≥1,

    e_*J^n e_y=(M rad(B)^{n−1})_y.

For n≥2 this is a sum of transport images along strict chains of length
n−1. Each nonzero image is one of the designated incoming basis lines.
For n=1 it is V_y. Thus every J^n is coordinate. □

All temporary choices are harmless. Scaling w_yl by u scales the
corresponding incoming evaluations by u, replaces λ_xy by u⁻¹λ_xy,
and allows d_xy to be replaced by u d_xy. Replacing q_yl by u⁻¹q_yl
preserves the equations. A change of binary normalization scales Ω_xa,
β_xla, and d_xy by a common factor on each component, absorbed by the
inverse change of α_xa. F₂-basis changes preserve (L3) and β. Scaling
the initial incidence basis by a cocycle changes the s variables by
its inverse. Hence the criterion is independent of coordinates and of
the incidence identification, within its stated categorical class.

### A simpler criterion for two-level posets

If P has no strict chain x<y<z, then (L1) and (L2) alone suffice.
No vertex has both an incoming and an outgoing strict edge, so (L3)
and (4.1) are empty. There are no equations (4.3), and each (4.2) can
be solved independently. Therefore normed-basis existence is exactly:

- independence of the distinct incoming image lines at every vertex;
- binary outgoing functional matroids, equivalently full-rank circuit
  homology, at every vertex.

For a star c<y_i the first condition is automatic. Thus arbitrary
rank-at-most-one maps V→W_i, with unrestricted source, target and kernel
dimensions, are recognized by one equality

    dim_F₂ H_circ(N;F₂) = rank N.

This result does not require higher kernels to be generated by observed
kernel lines. It is a different recognition mechanism from Claim 105.

## 6. Why dependence data alone fails outside characteristic two

Let k be any algebraically closed field and t∈k\{0,1}. Take an outward
star with five leaves, source V=k³, and all target spaces k. Use the forms

    f₁=x,  f₂=y,  f₃=x+y,  f₄=z,  f₅=x+t y+z.

Write A_t for its one-point extension. It has dimension
1+(6+5)+(3+5)=20 and J³=0. The outgoing functional matroid is independent
of t: its unique dependent triple is {1,2,3}, and all pairs are independent.
The other triple determinants are nonzero constants, ±t or ±(t−1).
Thus the ranks of every combined subfamily of transports are the same.

Nevertheless the exact normed-basis condition is

    (t+1)(t−2)(2t−1)=0.                              (6.1)

In characteristic two there is no allowed solution. In every other
characteristic there are both normed and non-normed members with this
same dependence data. The proof below is symbolic in every characteristic.

### Projective recognition for rank-one star maps

Over any field, such a star algebra is normed exactly when its functional
lines can be taken by a linear isomorphism into the projective points
represented by nonzero 0–1 vectors. Indeed a rank-one map taking basis
vectors to basis vectors or zero has a functional proportional to a 0–1
row. Conversely choose target vectors independently and absorb each
functional scalar into its arrow or target vector. Radical-square
adaptation follows from the one-dimensional images. We use this observation
to prove (6.1), not as a proposed full-scope recognition criterion.

In rank three the nonzero 0–1 vectors give seven distinct points

    A=(1,0,0), B=(0,1,0), C=(0,0,1), G=(1,1,1),
    D=(1,1,0), E=(1,0,1), F=(0,1,1).

If char k≠2, their collinear triples are exactly

    ABD, ACE, BCF, AFG, BEG, CDG.                    (6.2)

The four points A,B,C,G form a projective frame. The remaining three
are its diagonal points, so every permutation of the frame extends to
a projectivity of this seven-point configuration. This also verifies the
list without a census: no three frame points are collinear; two frame
points contain their one diagonal point; one frame point and two diagonal
points are independent (check one such determinant, then permute the
frame); and the determinant of D,E,F is −2.

Each frame point lies in three triples of (6.2), and each diagonal point
in two. Two frame points share one triple; a frame and a diagonal point
share one; two diagonal points share none. A five-point subset therefore
has exactly one collinear triple precisely when its omitted pair consists
of two frame points. All six such subsets are projectively equivalent.
A representative is {C,D,G,E,F}, with unique collinear triple C,D,G.

For our five forms, let R be the intersection of the line joining f₄,f₅
with the line containing f₁,f₂,f₃. Its coordinates in the basis f₁,f₂
are (1,t). Thus t is the parameter of the fourth point R relative to
the three collinear points (1,0),(0,1),(1,1). Permuting those three
points changes t by the group generated by t↦1/t and t↦1−t. Swapping
the two off-line points does not change R.

For the representative {C,D,G,E,F}, the identity E+F=2C+D gives
parameter t=1/2. Its orbit under the two transformations is

    {1/2, 2, −1}.

These parameter values are necessary for normedness. They are sufficient:
for t=1/2 the invertible map on the functional space defined by
x↦C, y↦D, z↦−E/2 sends the five lines to C,D,G,E,F. The two
parameter transformations come from permuting the collinear triple and
renormalizing the off-line points, so the other orbit values give
projectively equivalent configurations. To justify that no extra
parameter is involved, after fixing the collinear triple, fix the first
off-line point as (0,0,1). The second can be normalized to (1,t,1)
by scaling that third coordinate. The intersection point R determines t.
This proves (6.1) when char k≠2, including characteristic three where
the three values coincide.

In characteristic two the three diagonal points D,E,F form one additional
collinear triple. All seven points now lie on three triples each, and each
pair lies on one. Deleting any two points leaves exactly two collinear
triples. Our five forms have exactly one, so they cannot be equivalent
to five 0–1 points. Hence no A_t is normed in this characteristic,
in agreement with (6.1).

One can also see the binary obstruction directly. The circuits of this
common matroid are 123, 2345, 1345, 1245. In H_circ their relations
kill the classes of 1,2,3 and identify 4 with 5, leaving dimension one.
The matroid has rank three, so Lemma 2.1 excludes binary representability.

## 7. What the new criterion resolves and what it does not

Theorem 5.1 handles arbitrary poset height and arbitrary fiber dimensions,
but only rank-at-most-one strict transports and characteristic two.
It replaces the search for bases by finite dependence, evaluation and
integer-character tests on the original composition data. The two-level
case needs only image-line independence and circuit-homology dimensions.

The harmonic family shows that those dependence invariants cannot simply
be used in other characteristics. Continuous projective position matters,
even with fixed ranks of every subfamily and radical cube zero. For
higher-rank transports, their images no longer designate individual
target basis lines, and their row spaces do not designate individual
outgoing functional lines. The binary-normalization argument therefore
does not recover the simultaneous choices needed there. This is the
remaining precise obstruction to extending this route, not a claim that
the full characterization is impossible.

## 8. Literature comparison

The local catalog was checked before focused public searches. Two primary
sources were fetched as versioned arXiv TeX:

- Kiyoshi Igusa, *Families of regular matroids*,
  [arXiv:0911.2014v2](https://arxiv.org/abs/0911.2014v2).
  Source `references/items/arxiv/0911.2014v2/source/arxiv-source.tex`,
  lines 504–537, defines the circuit-relation homology and states the
  rank characterization of binary matroids, phrased using its dual
  cohomology. Lines 481–488 prove uniqueness of F₂ representations.
  Lemma 2.1 is this classical criterion, with a short direct proof.
- Rhiannon Hall, Dillon Mayhew and Stefan H. M. van Zwam,
  *The excluded minors for near-regular matroids*,
  [arXiv:0902.2071v3](https://arxiv.org/abs/0902.2071v3).
  Source `references/items/arxiv/0902.2071v3/source/NearRegularV11.tex`,
  lines 881–924, Proposition `binuniq`, states uniqueness of normalized
  binary representations and supplies the support-cycle argument.
  It attributes the field case to Brylawski–Lucas. Lemma 2.2 is a
  characteristic-two specialization, not a new uniqueness theorem.

The scalar character-extension argument is the same elementary mechanism
already used in the thread's thin-composition criteria. The projective
frame and harmonic-parameter calculations in §6 are proved explicitly.
Focused searches did not establish an exact prior source for the whole
rank-one-diagram criterion or its application to A_t. This is not an
exhaustive priority audit and gives no basis for a novelty claim.

## Canonical implications

Record the characteristic-two rank-one-diagram criterion and its simpler
two-level form. Retain the injective-diagram and graphic-kernel criteria:
their all-characteristic and higher-rank scopes are independent of this
result. Record the harmonic family as the exact characteristic boundary
of recognition from dependence data. The full categorical program stays
active and unresolved; no auxiliary-tensor reformulation is being counted
as completion.
