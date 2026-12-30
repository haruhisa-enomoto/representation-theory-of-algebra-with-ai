# Forced kernel saturation and injective quotients

Date: 2026-11-01T17:43:14+09:00
Agent: Codex
Status: proved/agent; symbolic constructing-agent proofs, not independently
audited or owner-checked. No computational or novelty claim.

## 1. Scope

The generated-image criterion recognizes arbitrary ranks in characteristic
two when noninvertible images lie in canonically forced target lines.
This note treats a different boundary: kernels that can be absorbed into
canonically forced source lines. A finite saturation produces a canonical
subdiagram W with injective quotient Q. Normedness forces the actual
extension 0→W→M→Q→0 to split. The existing lattice criterion then
recognizes Q, with the same scalar twist used to normalize the lines of W.

This works over every field. Over an algebraically closed field, in every
characteristic, the remaining monodromy and scalar conditions reduce to
finite character choices, permutation-module multiplicities and one
monomial system. The criterion includes all injective diagrams, but also
noninjective diagrams outside the generated-image class. Saturation can
fail even on a normed algebra, so it is a scope test and not a general
recognition theorem. The original full-scope goal remains unresolved.

Let k be a field, P a finite nonempty poset, B=I(P,k), and M a
finite-dimensional right B-module with transports T_xy:V_x→V_y.
Set A(P,M)=[k M;0 B]. Zero fibers and disconnected posets are allowed.
All statements concern normed multiplicative bases containing primitive
identities and adapted to radical powers.

## 2. Canonical forced lines and saturation

Seed the line family I_x at each vertex with the nonzero images of
rank-one noninvertible transports ending there and with V_x when
dim V_x=1. Close under forward transport by every map, omitting zero
images, and inverse transport by invertible maps. If distinct lines at
some vertex are dependent, A(P,M) has no normed basis: every seed is
a basis line in any such basis, and both propagation operations preserve
basis lines. This is the same necessary test used in the generated-image
notes and is valid in every characteristic.

The test terminates. Either adding a new distinct line gives dependence,
or it increases the cardinality of an independent family, bounded by
the fiber dimension. There are finitely many maps to process. Suppose
the result is independent, and put F_x=Σ_{l∈I_x}l.

For a subspace U⊆F_x, let c_x(U) be the least span of a subset of
I_x containing U. It is intrinsic: in the direct sum F_x=⊕I_x,
include exactly those summands on which the projection of U is nonzero.
If U is not contained in F_x, declare this operation undefined.

Start with W_x=0 at every vertex. Repeatedly enlarge the coordinate
subspaces W_x by the following requirements, taking their coordinate
hulls c_x:

    T_xy(W_x)⊆W_y,
    T_xy⁻¹(W_y)⊆W_x.                                          (2.1)

If a required hull is undefined, the saturation fails. Otherwise each
strict enlargement adds an incoming line, so the process stabilizes
after at most Σ_x|I_x| strict enlargements. At a fixed point W is a
B-submodule and

    T_xy⁻¹(W_y)=W_x.                                          (2.2)

Consequently Q=M/W has injective transports. Write W^sat for this W.
The forward-image requirements never leave F_y, by closure of I; the
inverse-image requirements can do so.

### Lemma 2.1

Saturation succeeds if and only if there is a subdiagram U⊆M such
that each U_x is spanned by a subset of I_x and M/U has injective
transports. On success W^sat is the least such subdiagram. It is
independent of the order in which requirements are processed.

**Proof.** Such a U satisfies both requirements (2.1), with equality
U_x=T_xy⁻¹(U_y) in the second. If the current W lies in U, each
required image or inverse image lies in the corresponding U_x. Its
least coordinate hull therefore also lies there. Induction shows that
every stage lies in every possible U. Thus no stage can fail if such
a U exists. At stabilization (2.1) and (2.2) show that W itself is a
possible U. It is therefore the least one, proving all assertions. □

This is a finite procedure on intrinsic subspaces. There is no search
over unknown bases or over subspaces with undetermined coordinates.

Saturation failure is not a nonnormedness certificate. For the arrow
x<y with V_x=k², V_y=k and T_xy(a,b)=a+b, the standard bases
are pointed, hence give a normed basis of the seven-dimensional algebra
A(P,M). But I_x is empty and ker T_xy is nonzero, so the first
inverse-image hull is undefined. Merging two unforced source vectors
is the elementary case left outside this saturation route.

## 3. Why the canonical extension must split

Assume saturation succeeds, write W=W^sat and Q=M/W, and let

    ξ(M,W)=[0→W→M→Q→0]∈Ext¹_B(Q,W).                            (3.1)

### Lemma 3.1

If A(P,M) has a normed multiplicative basis, then ξ(M,W)=0.

More generally the conclusion holds for any subdiagram W whose fibers
are forced coordinate subspaces in the putative basis and whose quotient
has injective transports.

**Proof.** Align primitive identities with the displayed presentation.
The incidence vectors of the normed basis are s_xy b_xy, with
s_xy s_yz=s_xz. The maps s_xy T_xy are pointed in the fiber bases.
Since W_x is a span of forced basis lines, the other basis vectors span
a complement C_x to W_x.

A basis vector v∈C_x has nonzero class in Q_x. Injectivity of the
quotient transport implies that the class of s_xy T_xy(v) in Q_y
is nonzero. Its actual image is a single target basis vector, so this
vector belongs to C_y. Thus all C_x form a subdiagram for the scaled
maps, and also for the original maps, since the scalars are nonzero.
They give M=W⊕C as B-modules. □

The conclusion is about the actual extension class, not the vanishing
of the entire Ext group. It is unchanged by tensoring the whole diagram
with a rank-one local system, which is an exact autoequivalence.

## 4. Exact recognition after successful saturation

For the injective quotient Q, form its transport lattices L_x: the
least subspace lattices containing 0,Q_x and closed under all transport
images and inverse images. If they are distributive they are finite.
For a nonzero join-irreducible p∈L_x, let p⁻ be its unique lower
cover and let h(p) count the join-irreducibles below p. Put

    L_(x,p)=p/p⁻,
    (F_dQ)_x=Σ_{h(p)≤d}p,
    G_d=F_dQ/F_(d−1)Q.                                        (4.1)

The transport poset E has objects (x,p) and relations
(x,p)≤(y,q) exactly when x≤y and the quotient transport takes p
onto q. The spaces L_(x,p) form a local system L on E, with projection
π:E→P. These are the canonical constructions of the
[injective-diagram note](2026-11-01-150852-transport-lattices-extension-classes-and-graphic-kernels.md),
§§2–3. In particular the canonical classes

    ξ_d(Q)=[0→F_(d−1)Q→F_dQ→G_d→0]∈Ext¹_B(G_d,F_(d−1)Q)       (4.2)

vanish exactly when that filtration splits.

Write J_x⊆I_x for the lines spanning W_x, and choose a temporary
nonzero w_xl on each l∈J_x. If T_xy(w_xl)≠0, closure gives a
unique m∈J_y and c_xy,l∈k× such that

    T_xy(w_xl)=c_xy,l w_ym.                                    (4.3)

### Theorem 4.1

Over any field k, after the independent-line test and successful
saturation, A(P,M) has a normed multiplicative basis if and only if:

1. ξ(M,W)=0;
2. every L_x is distributive and every ξ_d(Q) is zero;
3. there are nonzero scalars s_xy and q_xl satisfying

       s_xy s_yz=s_xz,
       s_xy c_xy,l q_xl=q_ym whenever (4.3) is nonzero,          (4.4)

   such that the local system L⊗π*ψ has permutation monodromy on
   every component of E, where ψ has transports s_xy.

The same ψ is used on W and on every quotient layer. These conditions
are independent of the incidence identification and temporary vectors.

**Necessity.** Lemma 3.1 proves (1). The complement C in that proof
has bases carried injectively to bases by s_xy T_xy, so its identified
quotient Q has such bases for the same scalar cocycle s. The proof of
the injective-diagram theorem gives the distributive transport lattices,
the splitting of (4.2) and permutation monodromy of L⊗π*ψ. The actual
basis vector on each forced line is q_xl w_xl, giving (4.4).

**Sufficiency.** Split M=W⊕Q using (1). Equations (4.4) give pointed
bases q_xl w_xl of W for the scaled transports. By (2), split the
canonical filtration of Q. Choose transported permutation bases on its
local-system layers using (3), as in the injective-diagram theorem, to
give bases of Q on which these same scaled transports are injective
maps of bases. Their union with the W bases, transferred through the
splitting, is pointed under every s_xy T_xy. The incidence cocycle
then gives a multiplicative basis of A(P,M).

Every radical-power corner from the new vertex is a sum of images of
composite transports, all coordinate in the constructed bases. Incidence
corners are already radical-adapted, so the basis is normed. The
necessity argument uses the actual normed basis and the sufficiency
argument works for every temporary choice, proving invariance. □

If all original transports are injective, saturation stops at W=0.
The theorem therefore contains the entire previous injective-diagram
criterion over arbitrary fields. Its terminal-poset specialization remains:
when all original maps are injective and P has a greatest element,
distributivity alone suffices. No such simplification is asserted for a
general nonsplit M in the present larger class.

## 5. Finite monodromy and monomial recognition in every characteristic

Suppose now that k is algebraically closed. The remaining existence
condition in Theorem 4.1 has a finite character and scalar test, without
a restriction on the characteristic or on the fundamental groups.

For each connected component of E, choose a base fiber U of dimension
r>0 and actual transport tree maps τ_a:U→L_a. For every strict edge
a≤b in E lying above x<y, write

    A_ab=τ_b⁻¹ L_ab τ_a,
    λ_ab^r=det A_ab,
    h_ab=λ_ab⁻¹ A_ab.                                         (5.1)

Choose λ_ab=1 on tree edges. Let H⊆SL(U) be generated by all h_ab
and the scalar matrices μ_r(k). It is the full inverse image in SL(U)
of the projective monodromy image and is independent of determinant-root
choices. Twisting by any rank-one system leaves that projective image
unchanged.

### Lemma 5.1

A scalar twist making this local system permutation forces

    |H|≤r·r!,
    χ:H→μ_2r(k),        χ(ζI)=ζ⁻¹ for ζ∈μ_r(k),                (5.2)

for a character χ such that U^χ, with action χ(h)h, is an actual
permutation module. Conversely, after such a character is chosen, its
compatibility with the common cocycle s is exactly the existence of
nonzero vertex scalars t_a satisfying

    s_xy λ_ab t_a=χ(h_ab)t_b for every a≤b above x<y.            (5.3)

**Proof.** Given transported permutation bases for the twisted system,
their expression along the actual tree is t_a τ_a times a fixed base
basis. Thus the matrices

    (s_xy t_a/t_b)A_ab

are permutation matrices. In their base basis the projective monodromy
embeds in the permutation group on r letters, since the only scalar
permutation matrix is the identity. Its inverse image in SL(U) has
kernel μ_r(k), giving the bound r·r!.

Set χ(h_ab)=s_xy λ_ab t_a/t_b and χ(ζI)=ζ⁻¹. A relation among
the generators gives a product of permutation matrices which is scalar;
it must be the identity. Therefore the assignments satisfy every relation
and define χ. Since h has determinant one and χ(h)h is a permutation
matrix, χ(h)^r is 1 or −1. Hence χ(h)^(2r)=1, giving the finite
codomain in (5.2). This sign is the extra factor of two compared with
the characteristic-two normalization.

Conversely choose a permutation basis for U^χ. Use t_a τ_a times
this basis at a. Equation (5.3) makes every scaled matrix exactly the
permutation matrix χ(h_ab)h_ab. This proves the assertion. □

Close H under its generators and inverses, stopping with failure once
the size exceeds r·r!. If it stabilizes, enumerate the finite characters
(5.2) and test actual permutation type by nonnegative Krull–Schmidt
multiplicity combinations of k[H/K], K≤H. No semisimplicity or
projectivity assumption is required. The dimension bounds the possible
orbit multiplicities.

For each finite collection of successful character choices, combine
(5.3) with the two types of equations in (4.4). All constants are
known and all unknowns s,q,t are nonzero scalars. This is a finite
monomial system. Over algebraically closed k its solution exists exactly
when the constants multiply to one on every integer relation among the
exponent vectors, because k× is divisible. Thus Theorem 4.1 gives a
finite recognition criterion over algebraically closed fields in every
characteristic. No complexity bound or performed computation is asserted.

For non-algebraically closed k, Theorem 4.1 remains the exact criterion,
but this last divisibility test and determinant-root construction are not
asserted without additional field hypotheses.

## 6. Examples and the extension obstruction

### A normed example outside the generated-image class

Take the chain u<x<y, with V_u=k, V_x=V_y=k³, and

    T_ux(1)=e_1,
    T_xy=diag(0,1,1),
    T_uy=0.

The only forced line at x is ke_1 and there are none at y. Saturation
gives W_u=k, W_x=ke_1, W_y=0. The quotient maps are injective:
0→k²→k³. The extension splits, and standard bases give a normed basis.
The noninvertible rank-two map T_xy has image outside the forced
target span, which is zero. Thus the generated-image theorem does not
cover this example. The incidence algebra has dimension six, M has
dimension seven and A(P,M) has dimension fourteen.

### A nonsplit obstruction in every characteristic

Let Q_0 be the six-element crown with minimal a_1,a_2,a_3 and maximal
b_1,b_2,b_3, with a_i<b_i and a_i<b_{i+1}, indices modulo three.
Put k³ at its six vertices. Use identity maps except on a_2<b_3,
where the transport is

    g(e_1)=e_1,       g(e_2)=e_2+e_1,       g(e_3)=e_3.          (6.1)

Adjoin u<b_1 and b_1<z, including the forced comparisons u<z and
a_1,a_3<z. Put V_u=k, V_z=k² and take

    T_u,b1(1)=e_1,
    T_b1,z(v_1,v_2,v_3)=(v_2,v_3).

All remaining maps to z are the composites; in particular T_uz=0.
There is a unique intermediate b-vertex in each forced comparison, so
the diagram identities hold.

Incoming closure gives the line ke_1 at every crown vertex, the whole
line at u, and no lines at z. Saturation gives precisely those crown
and u lines as W, with W_z=0. The quotient has k² at every crown
vertex and at z, zero at u, and identity maps between nonzero fibers.
All its transports are injective. Its transport lattices are distributive,
its canonical filtration splits, and its layer monodromy is trivial.
The fixed lines of W also normalize with s=q=1. Thus every condition
of Theorem 4.1 other than ξ(M,W)=0 holds.

That class is nonzero. A splitting, restricted to the crown, would give
a monodromy-invariant complement C of ke_1 in k³. The action on the
quotient is the identity, so g would be the identity on C. It is also
the identity on ke_1, and would therefore be the identity on k³,
contradicting (6.1). This argument works in every characteristic.
Lemma 3.1 consequently proves that A(P,M) has no normed basis.

The poset has eight vertices and eleven strict comparisons: six in the
crown, u<b_1, b_1<z, u<z and the two comparisons a_1,a_3<z.
Hence dim B=19 and dim M=6·3+1+2=21, giving dim A=41.
Both W and Q separately have pointed bases for the same incidence
normalization. Replacing g by the identity splits the extension and
gives a normed algebra with the same poset, fiber dimensions and map ranks.
This is a symbolic family comparison, not a computational claim or a
minimal-dimension claim.

## 7. Literature, assessment and remaining boundary

The new reduction uses an elementary but restrictive fact: a pointed
map with injective quotient cannot send a complementary basis vector
into the coordinate subobject. The resulting splitting concerns the
actual Ext¹ class. Kernel saturation constructs the least subobject
to which this fact can apply using only the already forced lines.

The quotient criterion retains the classical simultaneous-coordinate
theorem for distributive subspace lattices. The original text of Lutz
Hille, *Koszul algebras and distributive lattices*, WS 2005/06, p. 2,
was consulted at
<https://www.math.uni-bielefeld.de/birep/activities/topics/files/ws05-hille-koszul-algebras-and-distributive-lattices.pdf>.
It states the theorem and attributes it to Grätzer, *Lattice theory*
(1971), §2.7, Theorem 19. The source also gives the subspace-quiver
interpretation. This is a precedent for the lattice ingredient, not for
Theorem 4.1. The web-readable original was inspected; no new local
derivative or page-image verification was produced. The earlier transport
note supplies the full quotient-filtration and monodromy argument used here.

A local monomorphism-title catalog search found literature on
monomorphism categories, but none of those catalog entries was treated
as evidence for this criterion. In particular, injectivity of individual
transports is not being identified with conventions requiring injectivity
of a direct sum of all incoming arrow maps. No exact published counterpart
of the full criterion has been established and no novelty is asserted.

Lemma 5.1 extends the determinant-normalized finite-group reduction to
arbitrary characteristic; the sign of permutation determinants accounts
for μ_2r. The underlying monodromy, permutation-module and character
extension mechanisms are classical. It does not assume that the original
fundamental group or its scalar monodromy is finite.

Saturation fails when some required preimage has a component outside the
forced line span. The seven-dimensional merge example shows that this
is compatible with normedness. Those unforced identifications, together
with higher-dimensional composition corners outside incidence extensions,
remain unresolved. The criterion removes the generated-image restriction
on this new class and the characteristic restriction throughout that
class; it does not solve the full goal.

## Canonical implications

- Strengthen Claim 104 from injective diagrams to successful forced-kernel
  saturation with its canonical Ext¹ splitting test and injective quotient.
- Preserve the original arbitrary-field injective criterion and its
  greatest-element specialization inside the strengthened statement.
- Record the finite determinant-normalized character test in every
  characteristic as part of this stronger recognition criterion.
- Retain Claims 108–109: they recognize merging phenomena outside the
  saturation class, while saturation covers examples outside their
  generated-image hypothesis. The full characterization remains open.
