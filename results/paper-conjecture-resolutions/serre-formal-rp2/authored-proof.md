# A 33-element lattice separating combinatorial and actual Serre formality

Date: 2026-09-28, Asia/Tokyo.
Constructing author: `/root/fresh_candidates`.
Evidence: symbolic agent proof together with an author-checked fixed integer
certificate. No independent mathematical audit or owner check has been performed.

## Exact conclusion and source conventions

For every field k of characteristic two, there is a connected incidence
algebra A of a 33-element lattice with the following properties:

1. A has dimension 186 and global dimension 4.
2. Every indecomposable injective has a sign-coherent Coxeter orbit up to its
   first **signed** projective hit, and these hits permute the projectives.
   In fact, the Coxeter transformation has twelfth power equal to the identity.
3. One indecomposable injective I has both H^{-3}(S I) and H^{-4}(S I)
   nonzero. Thus A is not Serre formal.

Here S is the derived Nakayama, or Serre, functor. The example disproves the
converse in the signed interpretation of Marczinzik's appendix conjecture in
Kleinau, *Cambrian lattices are fractionally Calabi--Yau via 2-cluster
combinatorics*, arXiv:2603.23354v1, source `main.tex`, lines 1710--1713.
That interpretation was already explicitly adopted in the repository's
September 3 census, before the present construction.

Two source boundaries are essential. First, the definition at source
1698--1702 prints an unsigned equality C^n[I]=[P], whereas the established
interpretation allows C^n[I]=±[P]. **Our lattice does not satisfy the literal
unsigned definition.** This proof is not an unsigned-definition refutation.
Second, “periodic Serre formal” is understood as Serre formality together
with the stated periodicity condition, consistently with the source's
preceding definition at 1149--1150 and the repository's existing perfection
tests. The conclusion here is the explicit failure of Serre formality;
we do not claim to disprove a separate assertion involving only fractional
Calabi--Yau periodicity while omitting formality.

The counterexample is in characteristic two, including both F₂ and its
algebraic closure. No assertion about actual Serre formality in other
characteristics is needed. The integer Coxeter calculation itself is
independent of the coefficient field.

## The lattice and algebra

Let K be the simplicial complex with vertex set {1,2,3,4,5,6} and the ten
facets

    123, 124, 135, 146, 156, 236, 245, 256, 345, 346.

Here, for example, 123 denotes {1,2,3}. The complex has all fifteen edges.
It is the usual six-vertex triangulation of the real projective plane,
although no recognition theorem for that surface is needed below.

Let F consist of all faces of K, including the empty face 0, together with
a new maximum t. Order the faces by inclusion and place t above them all.
There are

    1 + 6 + 15 + 10 + 1 = 33

elements. Intersections are meets. The join of two faces is their union
when that union is a face, and is t otherwise. These statements also specify
the operations involving t, so F is a lattice. Set L=F^op and A=kL.

We use **right** A-modules, as does the source. Elements continue to be
labelled by F, so comparisons involving faces below are in F unless stated
otherwise. The projective P_x=e_x A has one-dimensional components on the
faces y≤_F x. The injective I_x=D(Ae_x) has one-dimensional components on
the elements y≥_F x. In particular,

    I_t = S_t,     P_0 = S_0,     I_0 = P_t.

This choice of the opposite lattice avoids any implicit conversion between
left and right module conventions.

The number of comparable pairs, hence the dimension of A, is

    (1·1 + 6·2 + 15·4 + 10·8) + 33 = 186.

The lattice is connected, so the algebra is connected. It is split basic
over k and has 33 simple modules.

## The exact integer Coxeter certificate

Order the faces by cardinality, then lexicographically within each
cardinality, and place t last. Let Z be the 33-by-33 integer matrix

    Z_{x,y}=1 if x≤_F y, and 0 otherwise.

In our right-module convention the dimension vectors of the projectives
are the columns of Z; those of the injectives are the rows, regarded as
column vectors. Thus the Coxeter transformation is

    C = −Z^T Z^{-1}.

Equivalently, CZ=−Z^T, which checks precisely C[P_x]=−[I_x]. All vectors
and signs in this calculation belong to the integral Grothendieck group;
they are not reduced modulo the characteristic of k.

The fixed certificate gives the following complete first-hit table.

| Injective | Number | First signed hit n | C^n[I_x] |
|---|---:|---:|---|
| I_0 | 1 | 0 | [P_t] |
| I_t | 1 | 2 | [P_0] |
| I_f, with f a nonempty face of K | 31 | 11 | −[P_f] |

For every nonempty face, the signs at powers 0 through 11 are

    +, +, −, −, +, +, −, −, +, +, −, −.

Each sign means that all nonzero entries have that sign. The first-hit map
exchanges 0 and t and fixes every nonempty face, so it is a permutation.
Every orbit closes after twelve steps. Since the injective vectors form a
Z-basis, this also proves C^12=Id.

For clarity, write u for the sum of the basis vectors of the 31 nonempty
faces, and write 1 for the all-ones dimension vector. The two extreme
orbits can also be read without a matrix:

    [I_t]=e_t  →  u  →  e_0  →  −1  →  e_t,
    [I_0]=1    →  −e_t  →  −u  →  −e_0  →  1.

The machine-readable certificate specifies K, every face, Z, C, and all
33 orbits through power 12. Its fixed verifier performs the following
finite checks, without searching over any other lattice:

- the stated face list, size, incidence count, and lattice property;
- the identity CZ=−Z^T, independently of the generator's triangular
  inversion formula;
- all 396 integer transitions, sign coherence, first-hit minimality,
  and the projective-target permutation;
- orbit closure at power 12;
- the absence of any unsigned projective hit in a full period for each
  of the 31 nonempty-face injectives.

Thus this is a certificate of the signed condition for **all** injectives
of this one explicitly specified algebra. It is not evidence merely from
a sampled subset of injectives or an interrupted search.

## An explicit projective resolution and its Ext interpretation

We give the homological argument symbolically; it is not inferred from
the Coxeter calculation.

More generally, fix y in F. There is a projective resolution of S_y whose
term R_n, for n≥1, is

    R_n = ⊕_{y>x_1>⋯>x_n} P_{x_n},        R_0=P_y.

The comparisons here are strict comparisons in F. The differential is the
alternating sum of deleting an x_j. When j<n, this is the identity map on
P_{x_n} into the corresponding summand; when j=n, use the canonical map
P_{x_n}→P_{x_{n−1}}, with x_0=y. The augmentation P_y→S_y is canonical.
The usual cancellation of pairs of deletions gives d²=0.

To see exactness, evaluate at a vertex z. If z is not below y all terms
are zero. At z=y the augmentation is an isomorphism and the higher terms
vanish. For z<y, a basis of R_n(z) is the set of chains

    y>x_1>⋯>x_n≥z.

Together with R_0(z)=k these form the augmented simplicial chain complex
of the interval [z,y), with a degree shift. This interval has minimum z,
so its order complex is a cone. Its augmented chain complex is exact.
Exactness at every vertex proves the claimed projective resolution.

Apply Hom_A(−,S_0) with y=t. Since

    Hom_A(P_x,S_0) = k for x=0, and 0 otherwise,

the surviving basis vectors in cochain degree n are exactly the chains

    t>x_1>⋯>x_{n−1}>0.

These are the simplices of the order complex of (0,t), with cochain degree
shifted by two. The degree-one term corresponds to the empty simplex and
supplies the reduced augmentation. The last-vertex differential vanishes
after applying Hom, while the other deletions are the simplicial coboundary.
Consequently, for i≥1,

    Ext_A^i(S_t,S_0) ≅ H̃^{i−2}(Δ(0,t); k).

The open interval (0,t) is the poset of nonempty faces of K. Its order
complex is the barycentric subdivision of K, so it has the same reduced
cohomology. Equivalently, the right-hand side is H̃^{i−2}(K;k).

All strict chains in F have length at most four. The resolutions just
constructed therefore prove gldim(A)≤4. The nonzero Ext in degree four
computed next will give equality.

## The characteristic-two obstruction

We compute the required cohomology by an explicit argument over any field
k of characteristic two.

The simplicial chain groups C_0(K;k), C_1(K;k), C_2(K;k) have dimensions
6, 15, and 10. The one-skeleton is the complete graph on six vertices,
so the boundary C_1→C_0 has rank five.

Each edge belongs to exactly two of the displayed triangles. The graph
whose vertices are triangles and whose edges are shared edges is connected.
For example, a spanning tree is given by the following nine pairs:

    (123,124), (123,135), (123,236),
    (124,146), (124,245), (135,156),
    (135,345), (236,256), (236,346).

In characteristic two, the condition that a linear combination of facets
has zero boundary says that the coefficients on two triangles sharing
an edge are equal. Connectedness therefore forces every coefficient to
be equal. Conversely, the sum of all ten facets is a cycle, since every
edge appears twice. Thus ker(C_2→C_1) has dimension one and this boundary
map has rank nine. It follows that

    dim H_2(K;k)=1,
    dim H_1(K;k)=15−5−9=1.

Duality of finite-dimensional chain complexes over a field gives the same
dimensions for H² and H¹. Since I_t=S_t and P_0=S_0, the preceding
resolution identifies

    Ext_A^3(I_t,P_0) ≅ k,
    Ext_A^4(I_t,P_0) ≅ k.

In particular gldim(A)=4. The regular module is the direct sum of the
P_x, so both Ext_A^3(I_t,A) and Ext_A^4(I_t,A) are nonzero.

For a finite-dimensional algebra of finite global dimension, the Serre
functor on the bounded derived category of finite-dimensional right modules
is

    S(X)=D RHom_A(X,A).

Duality is exact over k, hence

    H^{-i}(S(I_t)) ≅ D Ext_A^i(I_t,A).

The cohomology in degrees −3 and −4 is therefore nonzero. A shift of a
module has nonzero cohomology in only one degree. Thus S(I_t) is not a
shift of a module, proving that A is not Serre formal. This finishes the
counterexample to the established signed characterization. ∎

## Literal unsigned boundary and the unsuccessful product extension

For each nonempty face f the full Coxeter period contains the projective
vector −[P_f] and no positive projective vector. Consequently the original
33-element example fails the printed unsigned antecedent, rather than
refuting that different antecedent's converse.

A useful general constraint explains why merely waiting longer need not
repair this. Suppose the first signed projective hit of I_i is
C^n[I_i]=−[P_j]. The next iterate is [I_j]. If every injective eventually
has a first positive projective hit, the first positive target of I_i is
therefore the same as that of I_j. A bijective first-positive-target map
forces i=j. But then the orbit has returned to its starting vector without
any positive projective hit, so no such hit can ever occur. Hence a
bijective unsigned first-hit condition actually requires every first
signed hit to have positive sign.

A single exploratory product with the four-element chain was checked.
All 132 injectives do eventually reach positive projective vectors through
sign-coherent orbits, but their first positive hits have only 130 distinct
targets. This product is not a counterexample to the unsigned assertion and
is not part of the load-bearing certificate. No larger product sweep was
undertaken.

## Reproduction and evidence scope

The preserved verifier is intended for

    experiments/paper-conjecture-resolutions/serre-formal-rp2/verify_certificate.py

and its default output is

    data/paper-conjecture-resolutions/serre-formal-rp2/certificate.json.

From the repository root, regenerate and check it with:

```sh
uv run python experiments/paper-conjecture-resolutions/serre-formal-rp2/verify_certificate.py generate
uv run python experiments/paper-conjecture-resolutions/serre-formal-rp2/verify_certificate.py check
```

The author generated the fixed certificate and then separately checked
the saved JSON using explicit scratch paths. Both commands returned PASS.
The engine was Python 3.12.11 with arbitrary-precision integers. No QPA
backend was used or required: the program performs only finite-poset and
integer-matrix checks. In particular it does not implement a module
category, compute resolutions, or compute Ext; those assertions follow
from the symbolic argument above. The generator timestamp is incidental
metadata, so regeneration changes the byte hash without changing the
mathematical certificate.

The original certificate SHA256 is

    f242f867f99ffb9afac9792fd8b85f35f57925852e455e8ed3995b6aa2502ac9.

The finite computational scope is exactly one 33-element lattice, its
33 injectives, and 396 integer Coxeter transitions. The field-wide
characteristic-two Ext obstruction is established by the proof, not by a
finite-field computational extrapolation. The repository's earlier census
through fifteen elements was used only to avoid repeating prior discovery;
none of its results is a premise of this counterexample.
