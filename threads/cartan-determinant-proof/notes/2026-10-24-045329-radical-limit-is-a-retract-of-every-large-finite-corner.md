# The radical limit is a retract of every sufficiently large finite corner

Date: 2026-10-24T04:53:29+09:00
Agent: /root
Status: proved/agent; not independently audited or owner-checked.

Let A be a split basic finite-dimensional algebra over an arbitrary field k,
and let P be the direct sum of its indecomposable projectives. Write R for
the categorical radical of mod A. For a full additive subcategory C with a
finite additive generator, containing P and closed under summands, put

    B_C = direct_sum_r rad_C^r(P,P)/rad_C^(r+1)(P,P),
    B_inf = direct_sum_r R^r(P,P)/R^(r+1)(P,P).

Take opposites consistently if required by the left-module convention.
Each B_C has dimension dim A and semisimple degree zero S=k^n. The algebra
B_inf may have smaller dimension: the lost subspace is
I=R^infinity(P,P). No finite-global-dimension assumption on A is needed
for the following theorem.

**Theorem.** There is a finite full additive subcategory C_0 containing P
such that, for every finite full additive C containing C_0, there are
graded augmented algebra homomorphisms

    B_inf --s--> B_C --p--> B_inf,    p s=id.

The kernel of p is a nilpotent homogeneous ideal of dimension dim I, with
the same projective Peirce dimensions as I. Consequently, for all i,
Tor_i^(B_inf)(S,S) is a graded direct summand of Tor_i^(B_C)(S,S), and

    gldim B_inf <= gldim B_C.

In particular, a singular limit makes every sufficiently large finite
enlargement singular, over any field. This is stronger than the earlier
finite-field dimension-cap criterion: it supplies one finite witness for
all higher Tor groups at once, without a global-dimension bound.

## 1. Finite witnesses for the radical layers

For fixed finite modules X,Y and integer r, each element of R^r(X,Y) is a
finite sum of composites of r radical maps through finitely many modules.
Choose a basis of this subspace of Hom_A(X,Y), together with such an
expression for each basis vector. Take all indecomposable summands of all
intermediate modules, along with X and Y. Their full additive closure is
a category with a finite generator.

For any finite full C containing these objects,

    rad_C^r(X,Y)=R^r(X,Y).

Indeed the chosen factorizations give one inclusion and inclusion into the
ambient category gives the other. Intrinsic and ambient radicals agree on
the objects of a full additive subcategory closed under summands; only the
higher powers can differ through missing intermediate objects.

Thus for each integer h there is a finite full C(h) realizing these
equalities for all projective pairs and all r<=h+1. Every larger C gives
the same homogeneous components as B_inf through degree h, and the same
products whenever their total degree is at most h. This is the earlier
fixed-degree argument with finite factorization witnesses in place of full
dimension caps. It works over infinite fields as well.

## 2. The degree gap gives a multiplicative section

The descending chain R^r(P,P) eventually stabilizes at I, since it lies in
a finite-dimensional vector space. Hence B_inf has finite support. Let m
be the largest degree with (B_inf)_m nonzero; allow m=0.

Choose C_0=C(2m). For every C containing C_0, the canonical identifications
from Section 1 give

    (B_C)_r = (B_inf)_r for 0<=r<=2m,
    (B_C)_r = 0 for m<r<=2m.

Set L=direct_sum_(r<=m)(B_C)_r and J=direct_sum_(r>m)(B_C)_r.
The subspace J is a homogeneous ideal because all degrees are nonnegative.
The subspace L is a unital subalgebra: the product of two of its homogeneous
elements has degree at most 2m, and a product of degree greater than m
vanishes by the displayed gap. In degrees at most m, multiplication agrees
with B_inf. Therefore L is canonically isomorphic to B_inf and

    B_C = L direct_sum J

as a graded vector space, with projection onto L an algebra map. This is
the claimed split extension. If m=0 the same argument holds without a
nonempty intervening gap, since L is the degree-zero semisimple algebra.

The ideal J is nilpotent because it is positively graded in a
finite-dimensional algebra. For sufficiently large r the ambient radical
space is I, while the finite-category radical eventually becomes zero.
Alternatively, subtract the total Peirce dimensions of B_inf from those
of B_C. Either description shows that J has precisely the Peirce dimensions
of I. No canonical identification of its multiplication with that on I
is asserted.

## 3. Split maps on Tor

All algebras have their degree-zero augmentations to S=k^n. Their
normalized relative bar complexes have degree-i term

    (B_+) tensor_S ... tensor_S (B_+)   (i factors).

Functoriality of this complex sends s and p to chain maps whose composite
is the identity. Therefore the map on Tor induced by s is split injective
in every homological and internal degree, simultaneously. This proves the
Tor assertion without estimating any homological bound.

For a finite-dimensional split algebra, a minimal resolution of the direct
sum S of all simples has zero differentials after tensoring with S.
Consequently its global dimension is the largest nonvanishing Tor degree,
or infinity if those degrees are unbounded. The split injection gives
gldim B_inf<=gldim B_C.

The construction permits any prescribed finite starting category to be
included in C_0. Thus the singularity conclusion holds beyond a finite
enlargement of every such seed. It does not assert that smaller successful
corners cannot exist. No finite-global-dimension A with singular B_inf
is constructed in this note.

## 4. Why category inclusion supplies no termination order

The theorem is not based on monotonicity of global dimension under
enlargement; neither direction of that monotonicity holds, even over F_2.

For an increase, take the 15-dimensional source A in
[2026-10-24-042301-full-dimension-caps-raise-global-dimension-from-two-to-three.md](2026-10-24-042301-full-dimension-caps-raise-global-dimension-from-two-to-three.md).
All its defining relations are homogeneous of path length two. Thus for
C=proj A, the radical-graded corner is gr_rad A, which is isomorphic to A
and has global dimension two. The finite full category D containing all
indecomposables of dimension at most N over F_2, for N>=8, contains C but
has corner global dimension three by the recorded constructing proof.
This example does not impose an original-simple-syzygy seed condition on C.

For a decrease, take the fourteen-object and fifteen-object categories in
[2026-10-24-042812-one-projective-map-image-repairs-the-graded-corner.md](2026-10-24-042812-one-projective-map-image-repairs-the-graded-corner.md).
The larger category adjoins one indecomposable image; the certified corner
global dimensions change from infinity to four.

Even a universal direction of augmented algebra degeneration is excluded.
Fix a radical Peirce vector space J and the split quotient S, and vary the
associative nilpotent multiplication on J. In this affine parameter space
the normalized bar complexes have fixed terms and polynomial differentials.
The vanishing of Tor_(g+1)(S,S) is open, by the rank criterion for exactness
of two consecutive matrices. It equals the locus gldim<=g. Hence a special
fiber cannot have smaller global dimension than an isotrivial generic fiber.
The two examples exclude both proposed universal degeneration directions
between nested corners in this natural augmented setting.

This last semicontinuity mechanism is classical; see A. H. Schofield,
"Bounding the Global Dimension in Terms of the Dimension," Bull. London
Math. Soc. 17 (1985), 393-394, https://doi.org/10.1112/blms/17.4.393.
The publisher record confirms its identity, and the local Happel-Zacharia
survey arXiv:1209.2093v1, source/Happel-Zacharia-global.tex lines 802-813,
records this method and the fixed-dimension bound. The exact augmented
openness used above is proved directly; the retraction theorem does not
use that source or a uniform bound.

## 5. Scope and provenance

The fixed-degree mechanism is taken from
[2026-10-24-032233-capped-radical-limit-and-tor-obstruction.md](2026-10-24-032233-capped-radical-limit-and-tor-obstruction.md), with its
constructing-agent provenance. The new arbitrary-field finite witnesses,
degree-gap section, simultaneous Tor retraction and nonmonotonicity
deductions are by /root. The two examples retain their recorded proof and
computational statuses; no independent audit is performed.

This strengthens Claim 82 and replaces its finite-field finite-table
argument at the current frontier. It is a necessary obstruction to
cofinal success of finite enlargements, not a proof that a good corner
exists, a converse, or a proof of CDC. No computation or data output is used.
