# Binary transport monodromy and a splitting criterion for mixed ranks

Date: 2026-11-01T16:02:11+09:00
Agent: Codex
Status: proved/agent; complete symbolic constructing-agent argument, not
independently audited or owner-checked. No computational or novelty claim.

## 1. Scope and the new interaction

The [rank-one criterion](2026-11-01-152421-binary-circuit-homology-and-rank-one-transports.md)
recognizes diagrams in which every strict transport has rank at most one.
The [injective criterion](2026-11-01-150852-transport-lattices-extension-classes-and-graphic-kernels.md)
uses transport lattices, splitting classes and local-system monodromy.
This note combines binary normalization with monodromy to handle diagrams
containing both invertible maps of arbitrary rank and noninvertible
rank-one maps. It requires an explicit spanning condition on their observed
functional or image lines. The unobserved directions outside that condition,
proper injective maps of rank greater than one, and general higher-rank
noninvertible maps remain unresolved here.

The resulting test uses finite projective-line closures, binary matroids,
integer characters, a finite F₂-group representation, and the vanishing of
a specified Ext¹ class. It neither chooses an auxiliary module tensor product
nor searches over compatible k-bases. It is a positive recognition result
in a proper class, not completion of the general program.

Let k be algebraically closed of characteristic two, P a finite poset,
and M a right I(P,k)-module with fibers V_x and transports T_xy. Set

    A(P,M) = [ k  M ]
             [ 0  I(P,k) ].

Assume each strict T_xy is either invertible or has rank at most one.
Classify invertible maps first: an isomorphism between one-dimensional
spaces belongs to the invertible family. Write G for the graph whose
edges are the invertible strict transports. Paths in G may traverse
edges in either direction, using inverse maps. Fiber dimensions are
constant on its connected components. Zero fibers are allowed and all
conditions on them are vacuous, apart from the incidence scalar equations.

## 2. Finite observed line systems and the spanning hypothesis

Start with the following sets of projective lines:

- at a target y, the image lines of the nonzero noninvertible transports;
- at a source x, the functional lines defining the nonzero noninvertible
  rank-one transports.

Close the first family under all invertible transports and their inverses;
call the resulting family at x I_x. Close the second under dual invertible
transports and their inverses; initially call it F_x.

These closures need not be finite for an arbitrary input. However, normed
basis existence implies

    |I_x|≤d_x,       |F_x|≤2^{d_x}−1,       d_x=dim_k V_x.       (2.1)

Indeed scaled invertible transports permute the corner basis. An incoming
line is a basis line, and a rank-one outgoing functional is proportional
to a nonzero 0–1 row in that basis. In characteristic two there are only
2^{d_x}−1 such rows. Propagation preserves these respective kinds of lines.

Thus the closure process is a finite rejection test: repeatedly propagate
all newly obtained lines; if a bound is exceeded, A is not normed. Otherwise
the process terminates after finitely many additions. Also reject if the
distinct incoming lines are linearly dependent. This is necessary because
they would be distinct basis lines.

Augment F_x by the following intrinsic lines when available:

1. If I_x consists of d_x independent lines, add for each l∈I_x the
   covector line annihilating all the other incoming lines.
2. If d_x=1, add its unique nonzero covector line.

The first addition uses the dual coordinate lines of a decomposition
already forced by the incoming lines; it does not choose vectors on them.
These added families are themselves preserved by the invertible transports,
so the augmented F_x remain transport-stable. Retain the same notation.
The bound in (2.1) remains necessary after augmentation.

The scope hypothesis for the recognition theorem is

    span_k F_x = V_x* for every x.                         (2.2)

Failure of (2.2) is not a nonexistence test. It places the input outside
this theorem. In particular the theorem does not subsume arbitrary
rank-one diagrams with a common functional kernel, nor arbitrary local
systems with no observed lines. The earlier criteria retain those scopes.

## 3. Binary normalization and the normalized invertible maps

Choose a nonzero representative f_xe for each line e∈F_x. Let N_x be
their linear matroid. Impose the binary test

    dim_F₂ H_circ(N_x;F₂)=d_x,
    H_circ(N;F₂)=F₂^{F_x}/⟨Σ_{e∈C}e : C a circuit⟩.         (3.1)

By the elementary lemmas in the rank-one note, (3.1) is equivalent to
binary representability. It supplies scalars d_xe such that

    Ω_x=span_F₂{d_xe f_xe:e∈F_x},
    k⊗_F₂ Ω_x ≅ V_x*.

Decompose Ω_x=⊕_a Ω_xa according to the matroid's connected components.
Every alternative normalization is obtained by replacing each Ω_xa with
α_xa Ω_xa for a nonzero k-scalar α_xa. This is the projective uniqueness
of binary representations, with its constructing proof in the earlier note.

An invertible T_xy pulls F_y bijectively to F_x. It therefore permutes
matroid components; write σ_xy(a) for the component at x corresponding
to a at y. There is a unique κ_xy,a∈k× such that

    T_xy*(Ω_ya)=κ_xy,a Ω_x,σ_xy(a).                       (3.2)

Existence follows by applying the normalization-uniqueness lemma to the
labelled pullback representation on that component. For uniqueness, a
nonzero scalar preserving an F₂-form of its k-span must be one: in an
F₂-basis, its scalar matrix has entries in F₂.

Normalize the restriction of T_xy* on Ω_ya by κ_xy,a⁻¹, and take the
direct sum over a. This is an F₂-linear isomorphism Ω_y→Ω_x. Its dual
is an isomorphism

    B_xy:U_x→U_y,       U_x=Hom_F₂(Ω_x,F₂).                (3.3)

These maps are fixed before solving any scalar equations. They compose
on every invertible triangle. Indeed the scalars in (3.2) multiply with
the indicated permutation of components, by their uniqueness, and the
original transports compose. The same argument applies to inverse paths.

For a connected component C of G, transport U_x to one base vertex along
a spanning tree. The remaining edge maps generate a finite group

    H_C ≤ GL(U_C) ≅ GL(d_C,F₂).                            (3.4)

This is the monodromy group of the normalized binary transports. Changing
the base vertex, tree or F₂-coordinates only changes its displayed
representation by isomorphism. It need not have odd order.

## 4. Incoming vectors and the scalar compatibility equations

Choose representatives w_xl∈l for l∈I_x and F₂-bases ω_xaj of Ω_xa.
Require that the vector

    (ω_xaj(w_xl))_j

have all its nonzero entries equal. Write β_xla for their common nonzero
value; a zero vector imposes no condition. This is equivalent to that
component of the evaluation vector being proportional to an F₂-vector,
and is invariant under changing the F₂-basis.

For a nonzero noninvertible map T_xy, let e(xy)∈F_x be its functional
line and l(xy)∈I_y its image line. Define c_xy∈k× by

    T_xy(v)=c_xy f_x,e(xy)(v) w_y,l(xy).                    (4.1)

Introduce nonzero variables q_xl, α_xa, and s_xy for all strict relations
x<y, including zero transports. Impose

    q_xl α_xa β_xla = 1                                    (4.2)

for all defined β, and

    s_xy c_xy = q_y,l(xy) α_x,a(e(xy)) d_x,e(xy)             (4.3)

for all nonzero noninvertible transports. For every invertible transport
and each component a at y impose

    s_xy α_ya κ_xy,a = α_x,σ_xy(a).                         (4.4)

Finally impose

    s_xy s_yz=s_xz                                         (4.5)

for every strict triple in P, whether or not its module transports vanish.

This finite monomial system is tested by the same integer-character rule
as in the rank-one theorem: after writing the equations z^{m_j}=c_j,
the constants must satisfy ∏c_j^{u_j}=1 for every integer relation
Σu_j m_j=0. This is sufficient because k× is divisible. No numerical
search for scalar solutions is used in the proof.

Suppose these equations are solvable. Define η_xl∈U_x by specifying
its evaluation coordinates on Ω_xa: divide a nonzero component evaluation
by β_xla, and leave a zero component zero. These are fixed F₂-vectors,
independent of the particular scalar solution. The solution identifies
U_x with the F₂-subspace of V_x defined by

    v ↦ (α_xa ω_xaj(v))_a,j ∈ F₂^{d_x}.                    (4.6)

Under this identification q_xl w_xl corresponds to η_xl. Consequently
the η_xl are linearly independent, and the normalized B_xy permute their
sets: by (4.4), B_xy is the map induced by s_xy T_xy, which maps each
incoming line to its corresponding incoming line. The two nonzero
F₂-vectors on the same k-line must coincide.

Transport this distinguished set to the base vertex in each component.
It is an H_C-stable independent set D_C⊂U_C. Put

    W_C=span_F₂ D_C,       Q_C=U_C/W_C.                    (4.7)

The module W_C has its specified permutation basis D_C. The remaining
condition will concern its embedding in U_C, not just its isomorphism type.

## 5. The homological and permutation tests

Let ξ_C be the class of the canonical sequence

    0→W_C→U_C→Q_C→0

in Ext¹_F₂H_C(Q_C,W_C). Require

    ξ_C=0,       Q_C is a permutation F₂H_C-module.         (5.1)

Here permutation means an actual direct sum of transitive modules
F₂[H_C/K]. Merely being a direct summand of a permutation module,
usually called a 2-permutation module, is not the stated condition.

Both tests are finite and intrinsic to these group modules. Splitting is
equivalent to solving the linear equations for an H_C-equivariant section
of U_C→Q_C. For the second, list subgroups K≤H_C up to conjugacy and
decompose the finitely many modules F₂[H_C/K] and Q_C into indecomposables.
Let m_K and m_Q be their vectors of Krull–Schmidt multiplicities. The test is

    m_Q = Σ_K n_K m_K,       n_K∈Z_{≥0}.                   (5.2)

Necessity follows by decomposing a finite H_C-set into orbits. Sufficiency
follows from Krull–Schmidt uniqueness. This argument works over F₂
without a splitting-field assumption and without semisimplicity. There is
no complexity bound claimed for these finite group and module operations.

### Lemma 5.1

For a finite group H acting on a finite-dimensional F₂-space U and an
H-stable linearly independent set D⊂U, there is an H-permuted basis
of U containing D if and only if the sequence for W=span D splits and
U/W is a permutation module.

**Proof.** Such a basis has H-stable complement to D as a set; its span
splits W and identifies the quotient as a permutation module. Conversely,
an equivariant splitting embeds a permutation basis of U/W as a basis of
a complement to W. Adjoin D. □

## 6. Recognition theorem and proof

### Theorem 6.1

Suppose the maps satisfy the rank restriction in §1. Exceeding either
bound in (2.1), or dependence among the incoming lines, proves that A(P,M)
has no normed multiplicative basis. Otherwise, under the spanning hypothesis
(2.2), A(P,M) has a normed multiplicative basis if and only if all of the
following hold:

1. the circuit-homology equalities (3.1);
2. the componentwise evaluation condition of §4;
3. the integer-character test for (4.2)–(4.5);
4. the splitting and permutation conditions (5.1) on every component of G.

All choices in forming these tests leave their simultaneous truth unchanged.

**Necessity.** Align the primitive identities of a normed basis with those
displayed. Each old incidence basis vector becomes s_xy b_xy, and its
products force (4.5). The scaled invertible maps permute the bases of the
V_x, which proves the finite closure bounds and image independence.

Every propagated functional line has a unique nonzero representative with
0–1 coordinates in the corresponding dual basis. The added dual lines
from a full incoming decomposition are coordinate covectors of the same
basis. As F_x spans V_x*, these representatives span the entire dual
F₂-form, of dimension d_x. Hence N_x is binary and its normalization
differs from the chosen one only by component scalars α_xa.

The basis vector on an incoming line is q_xl w_xl. Its evaluations in
this dual F₂-form yield the evaluation condition and (4.2). The fact that
each scaled rank-one map has its nonzero coefficients equal to one gives
(4.3). A scaled invertible map identifies the dual F₂-forms, giving (4.4).
Thus the scalar system is solvable.

In the normalized coordinates (4.6), the original corner bases are F₂-bases
of U_x: they are k-bases whose evaluations all lie in F₂. The binary
monodromy permutes them and they contain all η_xl. Lemma 5.1 proves (5.1).

**Sufficiency.** Solve the monomial system. In each component C, apply
Lemma 5.1 to obtain an H_C-permuted basis containing D_C. Transport it
to every vertex using B along paths. The set obtained is independent of
the chosen path because the loop action permutes the basis.

Use (4.6) to regard these as k-bases of V_x. Each incoming vector
q_xl w_xl is in the basis. Equation (4.4) makes every s_xy T_xy for
an invertible map a permutation of bases. Equation (4.3) writes every
nonzero noninvertible scaled map as the tensor of an incoming target
basis vector and an F₂-valued source functional. It therefore sends
every source basis vector either to that target basis vector or to zero.
Zero transports already have the required property.

Use s_xy b_xy for the old incidence basis. Equation (4.5) preserves its
multiplicative table. Together with the new corner bases and identities,
this gives a multiplicative basis of A. It is normed: every transport
image is coordinate in its target basis. The M-corner of each radical
power is a sum of images of composites through the appropriate number
of old radical factors, hence coordinate. The old incidence radical
powers are already coordinate. This proves both directions. □

The proof also establishes independence from representatives, binary
normalizations and transport trees. In particular the finite representation
in (3.4) is not an extra structure chosen to make the criterion work: it
is extracted from the observed projective composition maps.

## 7. Small examples separate the two final tests

All examples below are over an algebraically closed field of characteristic
two and are specified symbolically, not by a bounded computation.

Start with the four-element crown x_1,x_2<y_1,y_2. Put k² at its four
vertices. Three of its four maps are the identity; put R on x_2→y_2.
Adjoin z above y_1, with V_z=k and T_y1,z=f=(1,0). The maps x_i→z
are forced to be f. The five-element poset has seven strict comparisons,
so dim I(P,k)=12 and dim M=9. Thus dim A(P,M)=22.

First take

    R(e_1)=e_2,       R(e_2)=e_1+e_2.

It has order three. Propagating f around the invertible crown gives all
three nonzero F₂ covector lines on k². Their matroid is binary and spans
the dual. There are no incoming image lines at the crown vertices, while
the target z has its single image line. All scalar constants can be one.
The normalized monodromy is C_3 acting nontrivially on F₂². Here W=0,
so the extension splits, but Q is not a permutation module: a two-element
C_3-set has trivial action. The algebra is therefore not normed. This
shows that binary descent and scalar compatibility do not remove the
permutation test.

Next take

    R(e_1)=e_1,       R(e_2)=e_1+e_2.                     (7.1)

The two propagated covectors are f and f+e_2*, which span the dual.
The binary monodromy swaps their dual basis vectors e_1+e_2 and e_2.
Thus Q is a permutation module and the algebra is normed. Explicitly,
use this same basis at all four crown vertices and 1 at z. The map R
swaps the two basis vectors, while f takes their values 1,0.

Finally add a new vertex s<y_1 with V_s=k and T_s,y1(1)=e_1, retaining
(7.1). The forced map s→z is the identity. There are now six vertices
and nine strict comparisons, so dim I(P,k)=15, dim M=10, and dim A=26.
The invertible component containing s,z is one-dimensional. In the crown
component the incoming image family consists of the invariant line ke_1.
All closure, binary, evaluation and scalar tests still hold. Its binary
distinguished vector is the sum of the two permuted basis vectors.

Thus U=F₂[C_2], W is its one-dimensional fixed space, and Q is trivial.
Both U and Q are permutation modules, but

    0→F₂→F₂[C_2]→F₂→0

does not split: any one-dimensional invariant complement would be fixed,
whereas the fixed space is exactly W. The algebra is not normed. This
shows why the actual extension class, rather than just the permutation
types of U,W,Q, is necessary.

These algebras have radical fourth power zero and global dimension at
most three, by their directed four-level structure including the new
one-point-extension vertex. No higher-rank theorem is inferred from their
small dimensions.

## 8. Literature and canonical consequences

The binary normalization and circuit-homology mechanisms are classical;
their exact Igusa and binary-representation precedents, together with
direct proofs, are recorded in the rank-one note. The present argument
uses those lemmas rather than claiming a new matroid theorem.

For the group-theoretic distinction, the local catalog was checked before
consulting Caroline Lassueur, *A Tour of p-Permutation Modules and Related
Classes of Modules*, Jahresbericht der Deutschen Mathematiker-Vereinigung
125 (2023), 137–189, [published text](https://doi.org/10.1365/s13291-023-00266-y).
Observation 3.3 gives the orbit decomposition into transitive permutation
modules. Proposition-Definition 4.2 distinguishes p-permutation modules
from actual permutation modules by the direct-summand condition. Those
parts were checked in the published HTML. We do not import the survey's
splitting-field hypotheses into our F₂ test: (5.2) is proved directly
from orbit decomposition and Krull–Schmidt over F₂.

Splitting an exact sequence by vanishing of its Ext¹ class is standard.
The point here is the specific sequence extracted from the normalized
transport data and the distinguished incoming vectors. No exhaustive
priority audit was performed, and no novelty claim is made.

## Canonical implications

- Add a recognition result for the mixed invertible/rank-one class under
  (2.2). It combines binary circuit homology, scalar characters, finite
  monodromy and a specified splitting class without auxiliary tensor data.
- Retain Claims 104–106: they cover unframed injective or rank-one diagrams
  and kernel-generated stars not subsumed by this theorem.
- The genuinely new remaining issue is the unobserved part when (2.2)
  fails, together with noninvertible maps of intermediate rank. Merely
  choosing extra functional lines to force (2.2) would reintroduce an
  existential basis choice and is not asserted to solve that issue.
- Keep the full categorical-characterization program active and unresolved.
