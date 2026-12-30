# Extension kernels and Mackey descent for mixed transports

Date: 2026-11-01T17:11:36+09:00
Agent: Codex
Status: proved/agent; symbolic constructing-agent proof, not independently
audited or owner-checked. No computational or novelty claim.

## 1. Removing projectivity without losing the extension data

The [projective-quotient theorem](2026-11-01-165413-projective-quotients-and-unobserved-mixed-transports.md)
recognizes invertible/rank-one diagrams in characteristic two when each
monodromy quotient by forced incoming lines is projective. Projectivity
allowed the observed binary form to extend into the whole dual fiber.
Here its role is replaced by kernels of canonical connecting maps into
Ext¹, tested against transitive permutation modules. The proof moves the
extension problem to the usual endomorphism algebra of a permutation
generator, where permutation modules give injective objects regardless
of their projectivity over the group algebra.

This gives an exact criterion for all diagrams over finite posets whose
strict maps are invertible or have rank at most one, in characteristic two.
It removes spanning, output-invariance and projectivity hypotheses and
retains arbitrary incidence scalar twists. Intermediate-rank maps, other
characteristics and general algebras remain outside this theorem. The full
categorical-characterization goal remains unresolved.

## 2. The local homological criterion

Let H be a finite group, k algebraically closed of characteristic two,
V a finite kH-module, and D⊂V an H-permuted independent set. Put W=kD
and Q=V/W. Assume

    0→W→V→Q→0 splits, and Q is an actual permutation module.       (2.1)

Thus V and W are permutation modules as well. Let Ω⊂V* be an H-stable
F₂-form of its k-span S, and assume Ω has F₂-values on D. Group modules
in this note are left modules; the action on V* is contragredient.

For each subgroup K≤H, up to conjugacy, put P_K=k[H/K]. The sequence
0→S→V*→Z→0 gives the canonical connecting map

    δ_K:Hom_kH(S,P_K)→Ext¹_kH(Z,P_K).

Define its kernel

    E_K=ker δ_K
       =im[Hom_kH(V*,P_K)→Hom_kH(S,P_K)].               (2.2)

These are precisely the maps out of S which extend to V*. Equivalently,
they are the maps whose pushout of the displayed extension splits.
Via Ω, the ambient Hom space has the specified F₂-form

    E_K^ambient=Hom_F₂H(Ω,F₂[H/K]).

Say E_K is rational if it is the k-span of its intersection with this
F₂-form. This is equivalent to invariance under the coefficient Frobenius
defined by that form. Only the kernels are required to be rational; no
field form on Z or on its Ext group is part of the condition.

### Theorem 2.1

Under (2.1), there is an H-permuted basis of V containing the actual
vectors D and giving every element of Ω only F₂-values if and only if
every E_K in (2.2) is rational.

The condition uses the canonical short exact sequence and ordinary Hom
and Ext¹, not a choice of a basis of V. It is valid for arbitrary finite
groups, including modular groups of wild representation type.

### Proof: the permutation-generator category

Set F=F₂ and

    P_0=⊕_{K≤H} F[H/K],       Γ_0=End_FH(P_0),
    P=k⊗P_0,                 Γ=k⊗Γ_0=End_kH(P).

One representative of each conjugacy class of subgroups is enough.
The regular module FH occurs at K=1. For a group module X define

    I(X)=D_k Hom_kH(X,P),

as a right Γ-module; there is an analogous functor I_0 over F. The
functor I is covariant. On add(P) it is fully faithful and takes values
in injective right Γ-modules. Indeed Hom(-,P) is the contravariant
equivalence from add(P) to finitely generated projective left Γ-modules,
and vector-space duality takes those projectives to injectives. The same
facts hold over F.

At the regular summand kH, the value of I(X) is naturally X. This uses
the symmetric group-algebra pairing: Hom_kH(X,kH) identifies with D_k X,
so D_k Hom_kH(X,kH) identifies with X. This identification respects maps.

The inclusion S→V* induces I(S)→I(V*). Its image is

    Y=D_k E,       E=⊕_K E_K⊂Hom_kH(S,P).              (2.3)

Because E is an image under restriction, it is stable under postcomposition
by Γ. If every E_K is rational, then E has the Γ_0-stable F-form

    E_0=E∩Hom_FH(Ω,P_0),       Y_0=D_F E_0.

Thus Y_0 is a quotient of I_0(Ω) and k⊗Y_0=Y. At the regular summand,
restriction Hom(V*,kH)→Hom(S,kH) is onto, since kH is injective.
Consequently the regular component of Y_0 is exactly Ω.

### Proof: preserve the incoming vectors

Put W_0=F D and choose any permutation F H-module Q_0 with k⊗Q_0≅Q.
Such a model exists by orbit decomposition. A splitting in (2.1) identifies
V with W⊕Q, hence V* with W*⊕Q*. All three dual modules belong to add(P).

Restriction S→W* is defined over F, since Ω takes F-values on D.
It gives a map Ω→W_0* and hence I_0(Ω)→I_0(W_0*). This map factors
through Y_0. Indeed it factors through Y after scalar extension, by the
projection I(V*)→I(W*); faithful extension of scalars then shows that it
kills the kernel of I_0(Ω)→Y_0. Denote the resulting map by

    a_0:Y_0→I_0(W_0*).

Let K_0=ker a_0. In the actual embedding Y⊂I(W*)⊕I(Q*), the kernel
k⊗K_0 embeds into I(Q*). The finite-field embedding-descent lemma proved
in §4 of the projective-quotient note applies to the finite algebra Γ_0:
since I_0(Q_0*) is injective, K_0 embeds into I_0(Q_0*) over F. Extend
this embedding to b_0:Y_0→I_0(Q_0*) by injectivity. The pair
(a_0,b_0) is injective.

We now have two embeddings of Y into I(W*)⊕I(Q*) with the same first
component a. Their restrictions to ker a in the second component are
conjugate by an automorphism c of I(Q*), since that module is injective.
After this adjustment, their second-component difference vanishes on
ker a and factors through a(Y)⊂I(W*). Extend the factor to a map
h:I(W*)→I(Q*) by injectivity. The block map

    (w,q)↦(w,h(w)+c(q))

is a Γ-automorphism taking the actual embedding to the embedding defined
over F. It preserves projection to I(W*).

Full faithfulness of I on add(P) identifies this automorphism with a
kH-automorphism of V* preserving projection to W*. At the regular
component it takes Ω into the F-form W_0*⊕Q_0*. Its dual automorphism
of V fixes W pointwise. Apply that dual automorphism to the permutation
basis D together with a permutation basis of Q_0. Every element of Ω
has F-values on the resulting basis, and D is unchanged.

### Proof: necessity

Conversely, such a permutation basis defines an F H-form V_0 containing
D, with Ω⊂V_0*. For every K, restriction

    Hom_FH(V_0*,F[H/K])→Hom_FH(Ω,F[H/K])

is F-linear, and scalar extension gives the restriction map over k.
Its image is E_K, proving rationality. This completes the proof. □

The injective-envelope descent and conjugacy statements used above are
proved in the earlier note by socle multiplicities and essentiality. Here
injectivity is over Γ_0, not over FH. That change is what removes the
projectivity hypothesis on Q.
The actual permutation hypothesis remains essential: membership in add(P)
alone would not supply the permutation basis of Q_0 used at the last step.

## 3. Normalized monodromy and incoming splitting

Let M be any finite-dimensional diagram on a finite poset P, with strict
maps invertible or of rank at most one. Zero fibers are allowed. Work over
algebraically closed k of characteristic two and put

    A(P,M)=[k M;0 I(P,k)].

On the positive-dimensional fibers, form the invertible-transport graph.
Choose a base V_C and actual transport tree in each component C. Write
τ_x:V_C→V_x for the tree maps. For an invertible edge define

    A_xy=τ_y^−1 T_xy τ_x,
    λ_xy^d=det A_xy,       h_xy=λ_xy^−1 A_xy,
    d=dim V_C,

with λ_xy=1 on tree edges. Let H_C be generated by the h_xy and all
scalar d-th roots of unity. It is the inverse image in SL(V_C) of
projective monodromy. The earlier note §2 proves the finite necessary
bound |H_C|≤d·d! and the finite character reduction

    χ_C:H_C→μ_d(k),       χ_C(ζI)=ζ^−1.                 (3.1)

For completeness, in a normed basis the incidence cocycle can be made
one on tree edges. Then s_xy A_xy are permutation matrices, of determinant
one in characteristic two. Thus s_xy λ_xy∈μ_d(k), and assignment
χ_C(h_xy)=s_xy λ_xy respects every relation: the only scalar permutation
matrix is the identity. Adjoining scalar roots makes H_C independent of
the determinant-root choices. The closure bound gives a terminating test,
and the finite characters are read from the abelianization of H_C.

Propagate the incoming image lines and outgoing functional lines under
H_C, obtaining I_C and F_C. Necessarily I_C is independent and
|F_C|≤2^d−1. For each character candidate, require line stabilizers to
act trivially on the corresponding lines of V_C^χ. Choose equivariant
vectors w_Cl on those lines, with one free scale β_Co per orbit o.
Put W_C=Σ I_C and Q_C=V_C/W_C. Require

    [0→W_C→V_C→Q_C→0]=0 in Ext¹_kH_C(Q_C,W_C),
    Q_C^χ is an actual permutation module.              (3.2)

Vanishing is unchanged by twisting. Permutation type is decided by the
nonnegative integer Krull–Schmidt multiplicity equation over all modules
k[H_C/K], K≤H_C. Subgroups of even order must now be retained. Neither
projectivity nor representation finiteness of kH_C is assumed.

Zero fibers supply no group or observed-form data. Every map involving
one is zero and imposes no pointedness condition. The incidence scalar
equations still range over the whole poset, including its zero fibers.

## 4. Binary forms and the additional finite scalar equations

Fix a character choice passing (3.2). The functional matroid of F_C
must be binary. Its projective uniqueness gives a reference form
Ω_C=⊕_a Ω_Ca, where a ranges over matroid components. Require that a
component rescaling make Ω_C stable under the twisted H_C-action.
This is the finite monomial equation (3.1) of the earlier note:
if h*(Ω_Ca)=κ_ha Ω_C,σh(a), then

    α_Ca χ_C(h)κ_ha=α_C,σh(a).

If no such rescaling exists, reject the character choice. Otherwise choose
one and absorb its constants into the representatives, so that Ω_C is
now stable. Let A range over H_C-orbits of matroid components, and put

    Ω_CA=⊕_{a∈A} Ω_Ca.

These are F₂H_C-submodules. Every remaining stable binary normalization
is exactly

    Ω_C,θ=⊕_A θ_CA Ω_CA,       θ_CA∈k×.                 (4.1)

Indeed two stable normalizations have scale ratios equal along every
permutation of matroid components. The orbits A give precisely those
equalities. Write d_e f_e for the reference normalized representative of
each functional line, and A(e) for its component orbit.

Keep the scalar equations for actual transport coefficients. They become

    θ_C,A(e) β_C,o(l) d_e f_e(w_Cl)=1                 (4.2)

for all nonzero incoming evaluations, and

    s_xy λ_xy=χ_C(h_xy)                               (4.3)

for invertible maps. For a nonzero noninvertible map, factor its original
map in tree coordinates as c_xy f_e(−)w_Dl and impose

    s_xy c_xy=θ_C,A(e) d_e β_D,o(l).                   (4.4)

For every strict triple, including zero-map triples, impose

    s_xy s_yz=s_xz.                                    (4.5)

It remains to impose Theorem 2.1. Fix C, put S=kΩ_C⊂(V_C^χ)* and
Z=(V_C^χ)*/S. For each subgroup K≤H_C compute the canonical kernel

    E_CK=ker[Hom(S,k[H_C/K])→Ext¹(Z,k[H_C/K])].         (4.6)

All Hom and Ext here are over kH_C. Identify its ambient space with
k⊗U_CK, where

    U_CK=Hom_F₂H_C(Ω_C,F₂[H_C/K])
        =⊕_A Hom_F₂H_C(Ω_CA,F₂[H_C/K]).

Choose an F₂-basis of U_CK respecting these summands. This is a basis
of a specified finite-field Hom space, not an unknown basis of a corner
of A. In it, write p_CK,J for the Plücker coordinates of E_CK and
choose a nonzero pivot p_CK,J0. Let w_A(J) count the chosen basis vectors
from summand A occurring in J. For every nonzero coordinate impose

    ∏_A θ_CA^{w_A(J)−w_A(J0)}=p_CK,J0/p_CK,J.          (4.7)

There is no effective condition for a zero or full kernel. To verify the
formula, identifying Ω_C,θ with the abstract reference Ω_C precomposes
a map with multiplication by θ_CA on its domain summand A. Thus the
coordinates of the restriction image are multiplied by θ_CA, and their
exterior coordinates by ∏θ_CA^{w_A(J)}. The subspace is defined over
F₂ exactly when all its nonzero Plücker coordinates agree up to a common
scalar. The converse follows by row reduction at a nonzero pivot, as in
the earlier coinvariant note. This proves (4.7), including its sign of
the exponents, which differs from changing a basis of the domain space
in that earlier application.

Equations (4.2)–(4.5) and (4.7) form one finite monomial system in θ,
β and s. It is soluble exactly when its constants multiply to one on
every integer relation among the exponent vectors. This is checked on
generators of the relation lattice; divisibility of k× proves sufficiency.
The finite list of character choices is the only disjunction. There is
no search for a k-basis of V_C or its dual.

## 5. Recognition theorem

### Theorem 5.1

Over algebraically closed k of characteristic two, let M be a diagram on
any finite poset P with all strict maps invertible or of rank at most one.
Then A(P,M) admits a normed multiplicative basis exactly when:

1. every normalized group passes the finite bound, the incoming lines are
   independent, and the observed functional matroids are binary;
2. some finite character choice (3.1) makes the incoming stabilizers trivial,
   satisfies the splitting and permutation conditions (3.2), and admits a
   stable binary normalization;
3. the combined scalar system (4.2)–(4.5), (4.7) satisfies its integer
   character relations.

There are no spanning, projectivity, output-invariance, nonzero-fiber or
incidence-cohomology restrictions beyond the rank condition stated above.

**Necessity.** A normed basis gives the finite normalized group and character
data, as in §3. Its incoming basis lines span a split permutation submodule,
and its remaining vectors give a permutation quotient. Normalize the
functional lines to their unique nonzero 0–1 representatives. These form
a stable binary form, hence one of (4.1). Incoming evaluations, actual
map coefficients and incidence products give (4.2)–(4.5). In each component
the normed basis also supplies Theorem 2.1's basis. Consequently every
kernel (4.6) is rational for the same Ω_C,θ. The Plücker calculation
gives (4.7).

**Sufficiency.** Choose the characters and solve the scalar system. In
each component put D_C={β_C,o(l) w_Cl:l∈I_C}. These are independent
and permuted by the twisted H_C-action. The sequence splits and Q_C^χ
is permutation. The normalized form Ω_C,θ is stable, has binary values
on D_C, and makes all kernels (4.6) rational. Theorem 2.1 gives a
permutation basis containing D_C with binary output values. Transport
it to the fibers along the chosen tree. Equations (4.3) and (4.4) make
the scaled invertible and rank-one maps pointed. Zero fibers use the empty
basis, and zero maps impose no condition.

By (4.5), the rescaled incidence vectors multiply correctly. Together with
the fiber bases and new identity they form a multiplicative basis of A(P,M).
Every M-corner of each radical power is a sum of images of composite
transports, all coordinate in these bases. The incidence corners are already
radical-adapted, so the basis is normed. □

The group and scalar tests are invariant under the temporary trees,
representatives and normalizations by this equivalence. The extension
kernels are intrinsic to the observed submodule in the dual monodromy
module. They retain the connecting maps, not just dimensions of Ext groups.

### Corollary 5.2: cyclic 2-group monodromy

In Theorem 2.1, suppose H=C_(2^r), generated by g, and put N=g−1 on
V*. Its connecting-kernel condition is equivalent to requiring that the
following subspaces be rational relative to Ω:

    B_a=S∩N^(2^a)V*,       0≤a≤r.                     (5.1)

Thus for cyclic 2-group monodromy the general mixed-transport criterion
needs only a finite flag of intersections with radical powers. Outputs
need not be invariant and Q need not be projective. The splitting,
permutation and coefficient tests of Theorem 5.1 are still required.

**Proof.** Write R=k[N]/(N^(2^r)). Its transitive permutation modules
are R_m=k[N]/(N^m) with m=2^a. For such m, restriction has image

    E_m=Hom_R(S/(S∩N^m V*),R_m)
        ⊆Hom_R(S,R_m).                               (5.2)

Every restriction kills S∩N^m V*. Conversely a map killing that subspace
defines a map from a submodule of V*/N^m V* to R_m. The ring R_m is
self-injective: its associative pairing given by the coefficient of N^(m−1)
in a product is nondegenerate. Thus the map extends to V*/N^m V*, proving
(5.2).

If S∩N^m V* is rational, the Hom space (5.2) is rational by extension
of scalars. Conversely, R_m is an injective cogenerator for finite
R_m-modules. Hence the common kernel in S of all maps in E_m is exactly
S∩N^m V*. If E_m is rational, this intersection is computed from linear
maps over F₂ and is rational as well. This proves the equivalence. □

The final member B_r is zero. The corollary explains why the invariant
coinvariant-flag criterion extends to noninvariant observations for cyclic
2-groups: the required flag lies in the observed dual module and retains
its nilpotent action, not merely its dimension or fixed subspace.
For a normalized cover with cyclic 2-group projective image, first factor
the odd scalar subgroup, which acts trivially after the prescribed twist.
The scalar-fixed part of each transitive permutation target is a permutation
module of that quotient, defined over F₂ by the scalar-orbit sums. Thus
the same flag test applies to such normalized covers as well.

## 6. An explicit connecting map detects the old obstruction

The [39-dimensional family](2026-11-01-161601-coinvariant-lattices-and-unobserved-directions.md#82-a-39-dimensional-family-with-a-lattice-position-obstruction)
has old monodromy V=ku⊕k{a,b}, with g fixing u and interchanging a,b,
and invariant forms

    f_1=u*,       f_2=t u*+a*+b*,       f_3=f_1+f_2.

Its binary form Ω has basis f_1,f_2 and connected functional matroid,
so only one common rescaling remains. Work with C_2; the odd central
scalar factor of normalized monodromy cancels under its forced character
and does not change this calculation. Let S=span{f_1,f_2}. Then S is
trivial, V*/S≅k, and choosing a* as a lift of the quotient generator gives

    (g−1)a*=a*+b*=t f_1+f_2.

Thus the canonical extension has class t f_1+f_2 in Ext¹_kC₂(k,S)≅S.
For the transitive permutation module k, its connecting map is

    δ_t:Hom_kC₂(S,k)→Ext¹_kC₂(k,k),
    δ_t(x,y)=t x+y,

where (x,y) are values on f_1,f_2 and Ext¹(k,k)≅k. Therefore

    E_k=ker δ_t=k(1,t).

This line is defined over F₂ exactly when t=0 or 1. A common rescaling
of Ω cannot change its projective coordinates. Thus (4.7) recovers the
exact obstruction from a canonical Ext¹ connecting map. At t=0,1 the
displayed original bases are normed, giving sufficiency directly as well.

All Hom and Ext dimensions in this calculation are constant in t.
It is the position of the kernel, determined by the extension and its
actual observed forms, that varies. This is a symbolic computation, not
a finite-field experiment or a claim of a new counterexample family.

## 7. Precedents and assessment

The permutation-generator algebra is classical. Tomoyuki Yoshida,
*On G-functors (II): Hecke operators and G-functors*, J. Math. Soc. Japan
35 (1983), 179–190, Theorem 4.3, printed p. 185 with proof continuing on
p. 186, identifies cohomological G-functors with additive functors on the
category of permutation modules. The introduction states the scope over
a commutative coefficient ring. The original text was consulted at
[J-STAGE](https://www.jstage.jst.go.jp/article/jmath1948/35/1/35_1_179/_pdf).
Peter Webb's [A Guide to Mackey Functors](https://www-users.cse.umn.edu/~webb/Publications/GuideToMF.pdf),
§7, Theorem 7.1, printed p. 21, explicitly gives the equivalent module
category of End(⊕_K F[H/K]). Our right-module convention differs by an
opposite algebra or duality; the elementary Hom-dual construction above
specifies the convention and proves the properties used.

The local catalog had no matching Mackey source. No source artifact was
downloaded. A screenshot of the original Yoshida page was unavailable;
the theorem and scope were read from its text and the explicit formulation
in Webb. No new permutation-generator category or general Mackey theorem
is claimed. Binary normalization and character extension retain the
precedents identified in the rank-one evidence. The finite-group reduction
and finite-field injective descent were proved in the preceding note.

The present argument identifies the precise extra data needed beyond
permutation monodromy and binary output dependence: rationality of the
restriction image, equivalently the Ext¹ connecting kernels. Passing to
the classical permutation-module functor category makes those data sufficient.
No exact published normed-basis criterion with this entire statement was
established; the result is proved/agent without a novelty claim.

This remains a theorem about a proper class of algebras in characteristic
two. General intermediate-rank maps have no intrinsic family of individual
functional lines to initiate the binary normalization. Other characteristics
also lack the special uniqueness of binary representations and the
single-nonzero-coordinate Plücker test. Those gaps prevent treating this
as the requested full-scope characterization.

## Canonical implications

- Replace the projective-quotient criterion by the general mixed-transport
  criterion, including zero fibers. Projectivity is no longer a scope
  condition; the incoming extension must split, and the new connecting-kernel
  condition handles the nonprojective complement.
- Absorb the separate observed mixed-transport catalog entry into this
  general theorem. Its proof and easier finite-F₂ formulation remain in the
  historical evidence as a useful specialization.
- Retain the constrained coinvariant-lattice result for its independently
  useful structural-algebra description, explicit lattice and cyclic flag
  tests. Retain the rank-one result's circuit mechanism, simpler two-level
  specialization and different-characteristic obstruction.
- Renumber the affected current catalog entries and present-facing references.
  Keep historical evidence filenames and mathematical statements unchanged.
- Keep the full categorical-characterization goal active and unresolved.
