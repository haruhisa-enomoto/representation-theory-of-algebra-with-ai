# The quantum-pencil dg model and small orbit subcategories

Date: 2026-09-09T00:58:44+09:00
Agent: /root/gsc_n2 and /root/boundedness_construction; independently audited by /root; ternary-operation audit by
/root/gsc_n2/tau_orbit_transport_audit; annihilated-baseline argument by
/root, independently audited by /root/gsc_n2 and
/root/boundedness_construction
Status: proved/agent; independently audited. No novelty claim.

## 1. Setup and the exact small dg model

Use the quantum pencil algebra and modules from Boundedness claim 83,
with any field k, q∈k× of infinite order, and three distinct head scalars.
Choose nonzero parameters

```text
μ₀=μ,       μ₁=μ/q²,       μ₂=μ/q⁴.
```

The cochain model below works for every finite set of nonzero parameters;
the displayed three-colour spacing is first used in Section 2.
All modules are right modules, and paths multiply in traversal order.
The canonical host note is
`threads/boundedness-counterexample/notes/2026-09-09-002438-rigid-heads-twisted-tails-and-terminal-tor.md`.
Its exact projective resolution P_i has P_i,0=Q₁, P_i,1=Q₂ and
P_i,n=Q_o for n≥2, with

```text
d_i,1=a−c_i b,
d_i,2=z_i r_(μ_i/q),
d_i,n=r_(μ_i/q^(n−1)) for n≥3,
r_ν=x+νy,       xy=−qyx.
```

For each ordered pair i,j and p≥2, define a degree-p cochain H_p^{ij}
between these resolutions, with components P_i,n+p→P_j,n:

```text
H_p,0=bz_j,
H_p,1=(−1)^p z_j,
H_p,n=(−1)^(pn) for n≥2.
```

For each ordered pair i,j and e≥2, put β_e=(−1)^(e+1)/q and define

```text
S_e,0=bz_j y,
S_e,1=β_e z_j y,
S_e,n=β_e^n y for n≥2.
```

The graded Hom differential is D(F)=d_jF−(−1)^|F| Fd_i. Direct
substitution at n=0,1 and in the common tail gives

```text
D H_p^{ij}=κ_p(i,j) S_(p+1)^{ij},
κ_p(i,j)=(−1)^p(μ_j−μ_i/q^p),
D S_e^{ij}=0.
```

The first two checks use (a−c_jb)z_j=bz_jr_(μ_j), so the head scalars
do not enter the coefficient. Products are strict cochain equalities:

```text
H_d^{jk} H_p^{ij}=(−1)^(dp) H_(d+p)^{ik},
H_d^{jk} S_e^{ij}=β_e^d S_(d+e)^{ik},
S_e^{jk} H_p^{ij}=(−1)^(ep) S_(e+p)^{ik},
S_f^{jk} S_e^{ij}=0.
```

Here juxtaposition of cochains means ordinary composition, with the
right-hand factor applied first. These formulas also verify the dg
Leibniz rule. For example the coefficient of D(H_d H_p) is

```text
(−1)^(dp+d+p)(μ_k−μ_i/q^(d+p)),
```

and the two terms of (D H_d)H_p+(−1)^d H_d(D H_p) sum to precisely
that coefficient.

Include all H_p, all S_e except S₂^{ii}, and the three strict identities.
This is a sub-dg-category of the resolution endomorphism category:
products of positive cochains have degree at least four, so no omitted
diagonal S₂ occurs. Its cohomology equals the exact Ext table in the
host note, including degrees zero and one. Indeed H_p is closed exactly
at μ_j=μ_i/q^p, and S_e is a boundary exactly when the preceding
κ_(e−1) is nonzero; off-diagonal S₂ survives. Its inclusion is therefore
a quasi-isomorphism on every morphism complex.

## 2. Cohomology and a complete ternary calculation

Besides the three identities, cohomology has the following basis:

```text
g_ij=[S₂^{ij}] in degree 2, for i≠j;
t₀₁=[H₂^{01}], t₁₂=[H₂^{12}] in degree 2;
t₀₂=[H₄^{02}] in degree 4;
h₀₁=[S₃^{01}], h₁₂=[S₃^{12}] in degree 3;
h₀₂=[S₅^{02}] in degree 5.
```

The only nonzero products of positive classes are

```text
t₁₂ t₀₁=t₀₂,
h₁₂ t₀₁=h₀₂,
t₁₂ h₀₁=q⁻² h₀₂.
```

In particular every g_ij annihilates the whole positive ideal on both
sides. Products with a baseline class either contain two S cochains and
vanish strictly, or are multiples of a socle cochain in a nonresonant
degree and vanish in cohomology. The exact table, not a dimension-only
argument, establishes this annihilation.

Choose the evident projection and inclusion of the displayed cohomology
basis. On exact socle cochains choose the contracting homotopy

```text
h(S_n^{ij})=κ_(n−1)(i,j)⁻¹ H_(n−1)^{ij},
```

and let h be zero on every other basis cochain. This is a contraction
relative to k³. The only potentially nonzero normalized m₃ has three
degree-two inputs and output h₀₂ in degree five. Any larger input degree
would give output degree at least six, where cohomology vanishes.

There are exactly five composable degree-two triples from 0 to 2.
Their intermediate vertex sequences are

```text
(0,1,0,2): first arrow g₀₁ or t₀₁;
(0,2,0,2): all three arrows baseline;
(0,2,1,2): last arrow g₁₂ or t₁₂.
```

The three all-baseline triples have both adjacent strict products zero,
so their transferred m₃ is zero. Put

```text
c=κ₃(0,0)⁻¹=−1/[μ(1−q⁻³)].
```

Using chronological input order (first displayed arrow applied first),
and the transfer convention m₃(x,y,z)=p(h(yx) followed by z −
x followed by h(zy)) on these even-degree inputs, the remaining values
are exactly

```text
m₃(t₀₁,g₁₀,g₀₂)=c h₀₂,
m₃(g₀₂,g₂₁,t₁₂)=q⁻¹ c h₀₂.
```

For the first, g₁₀t₀₁=S₄^{00} and the other adjacent product is zero.
For the second, t₁₂g₂₁=q⁻²S₄^{22}; its null-homotopy is
q⁻²κ₃(2,2)⁻¹H₃^{22}, and H₃^{22}S₂^{02}=−q⁻³S₅^{02}.
The transfer sign and κ₃(2,2)=q⁻⁴κ₃(0,0) give the stated second value.

These nonzero transferred values are removable; a nonzero representative
does not itself establish nonformality. Define a normalized degree-minus-one
bilinear map b₂, in chronological order, by

```text
b₂(g₁₀,g₀₂)=c h₁₂,
b₂(g₀₂,g₂₁)=−q c h₀₁,
```

and zero on all other basis pairs. On even-degree inputs its Hochschild
coboundary, in chronological multiplication notation, is

```text
(δb₂)(x,y,z)=x b₂(y,z)−b₂(xy,z)+b₂(x,yz)−b₂(x,y)z.
```

For the first exceptional triple only the first term survives and equals
c h₀₂. For the second only the last term survives and equals
q c·q⁻²h₀₂=q⁻¹c h₀₂. On all other triples the output degree or
composability forces zero; the three all-baseline cases also vanish
because a positive socle class times a baseline class is zero.
Thus δb₂=m₃, not merely a match for one Massey-product representative.
The corresponding relative strictly unital gauge kills m₃.

Every normalized m_n for n≥4 has output degree at least
2n+2−n=n+2≥6, even after the gauge, and must vanish identically.
Therefore the three-colour dg algebra is A∞-formal, equivalently formal
up to a dg quasi-isomorphism zigzag. Its nonzero positive binary products
remain exactly the three listed above.

## 3. Why the complete baseline excludes every non-stalk presilting object

Here is the precise stronger form of the previous square-zero argument.
Let E be a finite-dimensional nonnegatively graded algebra with zero
differential, E⁰=k^m, E¹=0, no positive diagonal corners, and positive
ideal J. Suppose it contains
one distinguished degree-two arrow in every ordered off-diagonal corner;
write B for their span. Choose a homogeneous k^m-bimodule projection
from J onto B which kills J²; such a projection exists exactly when
B∩J²=0. Assume

```text
BJ=JB=0,       and the projection J²→B is zero.
```

Then every nonzero presilting object of perf(E) is P_i[s]^r.

Take a finite minimal twisted-complex model, and project its differential
δ to the B entries to obtain δ_B. These entries run from shift s to
s+1. They define an auxiliary finite twisted complex over k^m⊕B,
because B²=0. Every B-valued Hom cochain is a cocycle for the original
δ. The B projection of any boundary is exactly the boundary generated
by the scalar part of that cochain and δ_B: products of two positive
entries have zero B projection.

If δ_B≠0, decompose its finite layered-quiver representation into
indecomposables and choose a non-stalk component. The extremal proof in
the [square-zero classification](2026-09-09-002438-presilting-classification-in-the-degree-two-category.md), Sections 2–3, produces a
positive-degree B-valued self-cocycle which is not a scalar boundary on
that component. Extend it by zero to the other components. Since δ_B
is block diagonal, no cross-component scalar map changes its diagonal
boundary block. Thus it is not a B projection of an actual boundary,
and survives in the original self-Hom. Hence presilting forces δ_B=0.

If two distinct vertices occur in the underlying model, the two baseline
directions between them have degrees 2+s−t and 2+t−s. One is positive.
With δ_B=0 neither can be a boundary, so presilting permits only one
vertex. Since its positive diagonal corner vanishes, δ=0. Different
shifts of that vertex are incompatible by the identity map. This proves
the classification.

The result covers perfect retracts as well. Cancel invertible scalar
differential entries in a finite twisted complex. In a minimal model
the degree-zero boundary ideal has entries in the nilpotent ideal J,
so idempotents lift to strict closed idempotents. Their images are finite
graded-projective dg modules. A finite graded projective over E decomposes
as a direct sum of shifted e_iE: lift a homogeneous basis of its quotient
modulo J and apply graded Nakayama plus projectivity. The induced
differential still vanishes modulo J. Thus every retract again admits
a finite minimal model, as required. This argument uses nilpotence,
not the stronger square-zero assumption on the whole positive ideal.

The formal algebra of Section 2 satisfies these hypotheses. Therefore
every nonzero presilting object in thick(X₀,X₁,X₂) is X_i[s]^r.
The entire three-colour category, not just a chosen cone, supplies no
new presilting type. This does not assert finite projective dimension
for any X_i or a resolution of Boundedness for the ambient algebra.

## 4. Every two-colour subcategory is also closed

Take any two distinct head colours. If their nonzero parameters lie in
different q^Z-orbits, the preceding square-zero model applies directly.
Otherwise relabel them so that μ_j=μ_i/q^d with d≥0. When d=0 or d=1
the cohomology is again the complete off-diagonal degree-two algebra.
For d≥2 it has the two baseline degree-two classes, one extra forward
class in degree d and one extra forward class in degree d+1. There is
no positive diagonal cohomology, so every binary positive product is
zero: each composable pair returns to its initial colour.

Use the relative strictly unital transfer and the strict baseline
cochains S₂ above. Any higher operation on baseline inputs alone
vanishes because every transfer tree has a bottom product of two S₂
cochains, and those products are strictly zero. An operation of arity
a≥3 using an extra class has output degree at least d+a>d+1, beyond
the cohomology support. Hence all higher operations vanish for every
orbit gap. The resulting formal radical-square-zero algebra satisfies
Section 3, with B the two baseline classes. Every nonzero presilting
object in thick(X_i,X_j) is copies of one shifted X_i or X_j.

This two-colour calculation and its signed representatives were proved
independently by /root/boundedness_construction and /root.

## Canonical implications and next case

Claim 82 now includes the annihilated degree-two ideal criterion, so
the whole positive radical need not have square zero. Claim 88 applies
it to every two-colour subcategory and the orbit triple (0,2,4).
These statements allow arbitrary finite cones and perfect retracts;
they do not resolve Boundedness for the ambient algebra.

The smaller remaining orbit pattern is (0,1,3), rather than a large
nonformal example. Its cohomology ends in degree four and is therefore
formal by degrees. The baseline class for a single q-step followed by
the top class has a nonzero product into the degree-four socle class.
Thus its complete degree-two baseline is not annihilated by the positive
radical, and the criterion above does not decide its presilting objects.
