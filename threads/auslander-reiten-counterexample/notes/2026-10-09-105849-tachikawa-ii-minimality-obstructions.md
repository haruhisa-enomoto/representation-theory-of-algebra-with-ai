# Projective cancellation does not shrink the current Tachikawa II construction

Date: 2026-10-09T10:58:49+09:00
Agent: /root
Status: proved/agent, using the finite Python-QPA calculations specified below

## Result and scope

This attempt does not improve the current 60,896-dimensional rational
Tachikawa II algebra. It closes a substantial part of the remaining
minimization problem inside the present construction:

- The 29,648-dimensional bimodule V_3 representing I[−2] is already
  projective-free over E^e.
- Every extension 0→V_3→F→U_2⊕U_4→0 is projective-free over E^e.
  In particular, changing the normalized lifts in the existing construction
  cannot reduce its connecting dimension 30,048 by removing projectives.
- A minimal first syzygy of F has dimension 60,896. A minimal first
  cosyzygy has dimension at least 31,072. Neither adjacent shift improves
  the connecting dimension.
- The natural smaller seed (C⊗C)^{S_2}, of dimension 55, fails the required
  selforthogonality: its ff-simple has one-dimensional Ext^3 with itself.

The first three statements apply to the fixed rational core and extension
family below. They are not lower bounds for arbitrary Tachikawa II
counterexamples, other cores or triangles, more distant shifts, or alternative
symmetric transfers. The last statement excludes this invariant algebra as a
direct replacement for the exceptional seed; it does not exclude every
construction using that algebra.

The argument and its inherited counterexample proof have not been
independently audited or owner-checked. The finite module calculations are
over Q. No GAP call is used. The large final bimodule and symmetric algebra
remain unmaterialized.

## 1. Setup

Retain the [controlled-cosyzygy construction](2026-10-09-095909-bounded-tachikawa-algebras.md):

    B=C⊗C,   E=B⋉(DB)_(beta⊗beta),   R=E^e,
    I=E⊗_B^L E,   U_H=E_(sigma_H).

Here C has dimension 10, E has dimension 200, and sigma_H scales the
square-zero dual ideal by H. The core vertices are ordered ee, ef, fe, ff.
The algebra E is split basic and weakly symmetric: its Nakayama permutation
fixes every vertex. Its Cartan matrix and indecomposable projective dimensions
are

    G = [[32,16,16,8],           p=(72,48,48,32).
         [16,16, 8,8],
         [16, 8,16,8],
         [ 8, 8, 8,8]]

The previous construction supplies a bimodule V_3, projective separately
on both E-sides, representing I[−2], of dimension 29,648. Every pair of
lifts used there determines an extension

    0→V_3→F→U_2⊕U_4→0,                              (1)

so dim F=30,048. The associated symmetric algebra has dimension
2(2 dim E+dim F)=60,896.

Write S_i^r for the right simple at i and, for a left-projective bimodule V,
put

    T_i(V)=S_i^r⊗_E V.

This is a right E-module, the i-component of the top on the left. All small
modules in the computation use QPA's right-module convention. Stable [1]
means cosyzygy, and “projective-free” means having no nonzero projective
direct summand.

## 2. Detect projective bimodule summands from four small modules

For every left-projective E-bimodule V, the multiplicity of
E e_i⊗e_j E in its R-projective part equals the multiplicity of e_j E
in the projective part of T_i(V).

One direction follows by applying T_i to an R-projective summand. For the
converse, choose a nonzero zeta_i in e_i soc(E)e_i. Left projectivity and
weak symmetry show that multiplication by zeta_i induces an isomorphism
of right E-modules

    T_i(V) → zeta_i V.                               (2)

Indeed this holds on each indecomposable left projective E e_l, and both
sides are zero unless l=i. Let e_j E be a projective summand of T_i(V).
Lift its inclusion through the surjection e_i V→T_i(V), using right
projectivity of e_j E. The lift induces a bimodule map

    E e_i⊗e_j E → V.

By (2), this map is injective on the simple socle of its source. That
socle is essential, so the map is injective. Its source is R-injective,
so it splits. Repeating this argument proves the multiplicity statement.
Consequently four small right modules determine the complete R-projective
part of a potentially much larger bimodule.

## 3. The four tops of V_3

The previous corner calculation gives the following dimension vectors for
T_i(V_3):

    [[66,40,40,24],
     [48,34,32,24],
     [48,32,34,24],
     [48,32,32,18]].                                 (3)

To identify these modules stably, take a minimal projective B-resolution
P_i of S_i^r restricted to B. Form

    c_i=coker(P_(i,6)⊗_B E → P_(i,5)⊗_B E),
    G_i=Omega_E^(−3)c_i,

using three minimal injective envelopes for the cosyzygies. Since the left
B-projective dimension of E is at most four, c_i represents
(S_i^r⊗_B^L E)[−5]. Hence G_i represents its shift [−2].

The functor T_i on left-projective bimodules preserves the relevant stable
triangles: their short exact sequences split on the left, and R-projectives
map to E-projectives. It follows that

    T_i(V_3) ≅ G_i stably.

The [finite certificate](../../../results/auslander-reiten-counterexample/tachikawa-bimodule-minimality.md)
constructs these G_i and verifies that they are projective-free. Their
computed dimension vectors are exactly (3). Stable uniqueness of the
projective-free part and equality of dimensions therefore give actual
isomorphisms T_i(V_3)≅G_i. Section 2 proves that V_3 is projective-free.

The data used for the further conclusions are:

| i | dim G_i | top G_i | soc G_i | dimvec Y_i, where Y_i=Omega^(−1)G_i |
|---|---:|---|---|---|
| ee | 170 | (3,2,2,1) | (2,1,1,1) | (38,24,24,16) |
| ef | 138 | (2,1,1,2) | (1,2,1,2) | (48,38,32,24) |
| fe | 138 | (2,1,1,2) | (1,1,2,2) | (48,32,38,24) |
| ff | 130 | (1,2,2,0) | (1,2,2,0) | (48,32,32,22) |

In each row the component at i of soc Y_i→top Y_i is zero. Thus Y_i
has no direct summand isomorphic to S_i^r. The dimensions of
Hom_E(S_i^r,Y_i) are respectively 1,2,2,1.

These calculations involve modules of dimension at most 470 in the
cokernel-and-cosyzygy construction. The finite projective terms used to
obtain the initial cokernels have dimension at most 1,240. They do not
require matrices for V_3 or F.

## 4. No extension in (1) acquires projective bimodule summands

We use a small module lemma. Let A be selfinjective, let G be projective-free,
and let S be a simple with projective cover P. Suppose Omega^(−1)G has
no summand S. Then every extension

    0→G→L→S^r→0                                    (4)

is projective-free.

To prove this, suppose an indecomposable projective Q is a summand of L.
Its map to S^r cannot vanish, since that would put Q inside G, where
injectivity would split it off. Thus Q≅P, the map has simple image, and
Q∩G=rad P. Extend the inclusion rad P→P across G using injectivity of P.
If the resulting map G→P has image outside rad P, Nakayama's lemma makes
it onto, contradicting projective-freeness of G. Its image therefore lies
in rad P, giving a retraction G→rad P. Hence rad P is a summand of G.
Taking minimal cosyzygies gives a summand S in Omega^(−1)G, a contradiction.

Apply T_i to (1). Left projectivity makes it exact, and sigma_H fixes every
simple, so it becomes

    0→G_i→T_i(F)→(S_i^r)^2→0.

The computations in Section 3 supply both hypotheses of the lemma. Thus
every T_i(F) is projective-free, for every extension class in (1).
Section 2 now shows that F is R-projective-free. Its dimension 30,048
is therefore the smallest dimension of a representative of its stable
class. The same dimension conclusion applies for every allowed pair of
normalized lifts in this fixed triangle.

## 5. Adjacent shifts also fail to improve the dimension

Shifting a connecting bimodule can be useful in principle. If F is replaced
by a side-projective representative of F[n], replace the lower comparison
object X by X[n] and transport v:X→FX to X[n]→F[n]X. Embed X[n] in an
E-injective to form the triangular module, just as before. Stable Hom and
composition identify its comparison sequence with the original one. Thus
the inherited complete self-Ext calculation is unchanged. This observation
authorizes a size comparison; it does not predict that a shift is smaller.

For the present F, all possible extension classes on a given row are
represented by maps (S_i^r)^2→Y_i. The certificate forms a pair spanning
Hom_E(S_i^r,Y_i), completing with a zero map when that space has dimension
one, and computes its pullback extension. Its top is

    top G_i ⊕ (S_i^r)^2.

The connecting map on tops is therefore zero for this universal pair.
Linearity makes it zero for every pair. Consequently the R-top multiplicity
matrix of every F in (1) is

    [[5,2,2,1],
     [2,3,1,2],
     [2,1,3,2],
     [1,2,2,2]].

Weighting entry (i,j) by p_i p_j gives a projective cover of dimension
90,944. Thus

    dim Omega_R F = 90944−30048 = 60896.              (5)

For the other shift, let r_i be the rank of the chosen two maps in
Hom_E(S_i^r,Y_i). Essentiality of G_i inside its injective envelope shows
that the R-socle multiplicity matrix of F is the socle matrix from Section
3 plus diag(2−r_i). Since r_i≤(1,2,2,1)_i, its injective envelope has
dimension at least

    54912 + 72² + 32² = 61120.

It follows that

    dim Omega_R^(−1) F ≥ 61120−30048 = 31072.          (6)

The bound need not be attainable by global bimodule lifts. Only the lower
bound is used. The corresponding symmetric-algebra dimensions are 122,592
for the first syzygy and at least 62,944 for the first cosyzygy. Both exceed
60,896. More distant shifts have not been excluded.

## 6. A smaller invariant seed fails in degree three

Another possibility is to replace B=C⊗C by its invariants under interchange
of the two tensor factors:

    B_sym=(C⊗C)^{S_2}.

Over Q this algebra has dimension 55. Its primitive vertices are

    e⊗e,   e⊗f+f⊗e,   f⊗f.

The [second certificate](../../../results/auslander-reiten-counterexample/symmetric-square-seed-obstruction.md)
gives its three-vertex, seven-arrow presentation by finite rational formulas
and verifies the Cartan matrix

    [[10,8,3],
     [ 8,12,4],
     [ 3,4,3]].

For its right ff-simple s, the minimal projective resolution begins

    P_0=P_ff,
    P_1=P_m,
    P_2=P_m²,
    P_3=P_m³⊕P_ff.

The term dimensions are 10,24,48,82. Minimality makes the differentials
zero after applying Hom(−,s), so

    Ext_(B_sym)^1(s,s)=Ext_(B_sym)^2(s,s)=0,
    dim Ext_(B_sym)^3(s,s)=1.

This violates the exceptional-simple hypothesis of the current construction.
No Gorenstein-dimension claim or unrestricted Ext pattern for B_sym is
inferred from this prefix. The computation is over Q, not a finite-field
specialization.

## Canonical implications

The best established rational Tachikawa II construction in this thread
remains the eight-vertex algebra of dimension 60,896. The preceding open
possibility of removing projective summands from its connecting bimodule is
now closed: the kernel and every connecting extension in this family are
already projective-free. The two adjacent stable shifts are also larger.

The owner's present focus is minimizing Tachikawa II. A further reduction
must change a structural ingredient, or investigate shifts beyond the two
settled here. The 55-dimensional invariant seed is not a direct substitute.
The Tachikawa I construction and its previous bound are retained without
further work on that transfer. No manuscript or independent audit has been
undertaken.
