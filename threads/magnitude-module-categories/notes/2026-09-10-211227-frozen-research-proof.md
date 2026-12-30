# Frozen research proof of the magnitude conjecture

Date: 2026-09-10T21:12:27+09:00
Agent: Codex (GPT-6)
Version: F1, frozen for an independent mathematical audit
Status: `proved/agent`; independent audit and formalization of this assembly are pending.

## Scope of the frozen version

This document assembles the research proof of Børve--Horiatakis--Kalck
Conjecture A, including the September 10 simplifications, in mathematical
dependency order. It is the fixed audit target. It supplies the arguments
rather than requiring a reader to combine successive repair notes.
The literature inputs are stated explicitly in Section 2 and located in
Appendix A. Ordinary finite-dimensional module theory, almost-split
sequences, Auslander--Reiten duality, and elementary finite-poset theory are
assumed. The audience is a representation theorist familiar with these topics.

The proof is distinct from the live manuscript and its Lean development.
Their earlier reviews or formal results do not certify the replacements
assembled here. Historical evidence and authorship are listed in Appendix B.
The substantive research inputs are those recorded through commit `075ed60d`;
the preparation began from repository commit
`28fd9fbb9ff3d9e7f12fe24070073eab90e7daee`.

After this version is committed, corrections should be written separately,
identifying the affected proposition or equation. F1 itself should remain
unchanged so that independent reports refer to the same text. Audit scope is
mathematical correctness and applicability of the stated literature inputs,
including the transitions between them. No audit verdict is presumed.

## 1. Statement, conventions, and the AR count

**Theorem.** Let k be algebraically closed and let A=kQ/I be a basic
finite-dimensional representation-finite algebra with n simple modules.
Then

```text
chi(mod A) >= n,
chi(mod A) = n  if and only if A is special biserial.       (1.1)
```

All modules are finite-dimensional right modules unless a left module is
specified. For a locally bounded k-category C, right modules mean finite-
dimensional contravariant k-linear functors, and the right representable at
x is C(-,x). Duality D_k=Hom_k(-,k) exchanges the two module sides. It
transposes the Hom-dimension matrix, so the magnitude is unchanged by
passing to the opposite algebra.

Write ind A for one representative of each indecomposable module, N(A) for
its cardinality, n(A) for the number of simples, and a(A) for the number of
AR arrows. An arrow count always includes multiplicity: the number from X
to Y is dim_k Irr_A(X,Y), where Irr=rad/rad^2 in the module category.
A mesh is an almost-split sequence. The right mesh at a nonprojective X is

```text
0 -> tau X -> theta X -> X -> 0.
```

At a projective X use theta X=rad_A X and tau X=0. The left versions use
tau^- and theta^-; at an injective X the source map is X -> X/soc X.

Let H_A have entry dim_k Hom_A(X,Y) in row X, column Y. The magnitude
chi(mod A) means the magnitude of ind A: when H_A is invertible it is
1^T H_A^(-1)1. This agrees with the module-category magnitude in [BHK].
Let Phi_A have column X equal to

```text
e_X - sum_Y [theta X:Y]_oplus e_Y + e_(tau X),
```

with the last term omitted at projectives. Hom exactness of the mesh, or
of the radical inclusion at a projective, gives H_A Phi_A=Id. The final
cokernel is Hom(-,X)/rad(-,X), of dimension one at X and zero elsewhere:
End(X)/rad End(X)=k. Thus H_A is invertible and

```text
sigma(A) := chi(mod A)-n(A)
          = 2(N(A)-n(A))-a(A).                           (1.2)
```

There are N(A)-n(A) meshes. Equivalently, with

```text
rho_A(X)=2[X is nonprojective]-indeg_A(X),
```

one has sigma(A)=sum_X rho_A(X). The similarity matrices are block diagonal
for products of algebras, so magnitude, rank, and sigma are additive over
connected components. The zero algebra has sigma=0.

A module is **thin**, or composition-multiplicity-free, if its dimension
at each primitive vertex is at most one. An algebra is representation-
directed if its indecomposables have no cycle of nonzero nonisomorphisms;
the composite around a putative cycle need not be nonzero. An algebra is
biserial if the radical of every indecomposable projective on both sides is
a sum of two uniserial submodules with simple or zero intersection.
Special biserial means that a bound-quiver presentation has at most two
arrows entering and leaving each vertex and each arrow has at most one
nonzero continuation on either side. These properties are componentwise.

## 2. Literature inputs used in this version

The following are imported results. Their mathematical content, including
module sides and finiteness conditions, is part of the audit target. Exact
locators are in Appendix A. All subsequent lemmas are proved in this document.

**I1: tau-factor theorem.** A factor of a tau-category by the ideal through
a full additive subcategory is a tau-category. In the factor species, the
middle terms are obtained by deleting those indecomposable summands. For a
surviving endpoint, a surviving ambient translate remains its translate
when the middle term has a surviving summand. A translate may disappear
when the entire middle term disappears. We use Iyama II, Section 1.4, and
its restatement in Iyama IV. Strictness is obtained below from I2, rather
than assumed merely from this factor statement.

A right tau-sequence tau^+ X -> theta^+ X -> X supplies a minimal weak
kernel followed by a minimal right almost-split map; the left definition
is dual. In a tau-category a nonboundary right sequence is also the left
sequence at its first term. The maps tau^+ and tau^- are mutually inverse
between the nonprojective and noninjective tau-boundaries. Strictness means
the first map of a right sequence is monic and the last map of a left
sequence is epic in the category. These are categorical properties.

**I2: Iyama realization.** Suppose C is equivalent to the category of finite
projectives over an Artin algebra. If C is a tau-category admitting a
positive integral additive function d with

```text
d^- = ind_0^- C,
```

then C is strict and is additively equivalent to mod_sp R for an Artin
algebra R. Here mod_sp means modules with projective socle,
phi^±=1-theta^±+tau^±, an additive function satisfies d(phi^±X)>=0
with equality outside the appropriate tau-boundary, d^- is the set where
d(phi^-X)>0, and ind_0^- C is the set where theta^-X=0.
This is Theorem 3.4(5) => (3),(4) of Iyama IV, with its opposite-side
version when needed. An arbitrary abstract realization is enough; its
concrete Yoneda form is proved in Section 4.

**C1: standard forms and universal coverings.** A connected representation-
finite algebra A has a connected standard form Abar with the same full AR
translation quiver, including multiplicities and both boundary sets. In
particular n and sigma agree. The standard form has a Galois universal
cover C -> Abar with free covering group G acting freely on objects. The
category C is locally bounded, locally representation-finite, and mod C is
directed. Local representation-finiteness means that only finitely many
indecomposables are nonzero at any prescribed object. Pushdown induces a
bijection between G-orbits of indecomposables of C and indecomposables of
Abar, and preserves the AR multiplicities and projectivity through this
orbit description. The group G is free, hence torsion-free.

**C2: covering functors on modules.** For the cover in C1, pushdown is exact,
sends representables to representables and simples to simples, and
preserves radicals of finite-dimensional modules. The Hom decomposition
and preservation of AR arrows and projectivity also apply to the covering
after deletion of an entire object orbit when the resulting pushdown is
dense on indecomposables. Section 10 verifies this density; the deleted
cover need not be connected. The corresponding statements hold for the
opposite covering.

**B1: multiplicity-free biseriality.** A finite-dimensional algebra over k
whose indecomposable modules are all composition-multiplicity-free is
representation-finite and biserial. This is Pogorzały--Skowroński,
Proposition 1. We apply it only to finite-dimensional support quotients.

**B2: the two-sided AR criterion.** For a representation-finite algebra,
let beta_R be the maximum number of nonprojective middle occurrences in a
right-module AR sequence, and define beta_L using left modules. Then

```text
A biserial  iff  max(beta_R(A),beta_L(A))<=2.
```

Moreover every representation-finite biserial algebra is special biserial.
These are the Skowroński--Waschbüsch criterion and finite-type structure
result. A maximum over no meshes is zero. No implication from a bound on
one side alone is used.

**B3: socle reduction and rejection.** If A is representation-finite and
biserial, let U be the sum of its nonuniserial indecomposable projective-
injectives. Its socle is a two-sided ideal and B=A/soc U is representation-
finite with at most two middle occurrences in each AR sequence. Successive
Drozd--Kirichenko rejections remove precisely the indicated projective-
injective vertex and its two incident AR arrows; the rank is unchanged.
Thus sigma(B)=sigma(A). The reduction to two middle terms is from
Skowroński--Waschbüsch; the rejection statement and its magnitude consequence
are recorded before the special-biserial theorem in [BHK].

The proof order is Sections 3--8 (finite directed deletion), Sections 9--11
(localization, averaging, and the general inequality), Section 12 (equality
implies special biseriality), and Section 13 (the converse). The general
inequality does not use B1--B3 or either direction of the equality claim.

## 3. The primitive factor and its additive function

Until Section 9, assume A is basic, representation-finite, and
representation-directed. Fix a simple E and its primitive idempotent e.
Put

```text
B=A/AeA,       J=AeA,       D=(mod A)/[mod B],
P=P_A(E),     I=I_A(E),     d_X=[X:E].
```

The notation [mod B] means the ideal of maps factoring through B-modules.
The indecomposables of D are precisely the indecomposables of A with d_X>0.
Indeed, each indecomposable A-module has endomorphism ring k: any nonzero
noninvertible endomorphism would give a directedness cycle. Its identity
survives the quotient exactly when it is not a B-module. Thus the surviving
endomorphism ring is again k. The finite additive quotient is Krull--Schmidt:
its additive generator has a finite-dimensional basic endomorphism algebra,
and the surviving primitive idempotents give all projective summands.
D is directed, since nonzero radical maps in the quotient lift to nonzero
nonisomorphisms between the same ambient indecomposables.

Maps from P through a B-module vanish, and

```text
F(X):=D(P,X)=Hom_A(P,X) ~= Xe.                            (3.1)
```

If a map f:X -> Y is zero on Xe, then it kills XJ and factors through the
B-module X/XJ. Conversely every map through B is killed by evaluation at e.
Consequently F is a faithful functor on D. Maps through B also vanish into
I, so D(X,I)=Hom_A(X,I) has dimension d_X. Each surviving indecomposable
receives a nonzero map from P and maps nontrivially to I. Directedness makes
P the unique source and I the unique sink of D.

Apply I1. For an ambient mesh ending at X, composition additivity gives

```text
d_X-d_(theta_A X)+d_(tau_A X)=0.                         (3.2)
```

Deleting summands with d=0 does not change this equation. If X and tau_A X
both survive, (3.2) forces a surviving middle summand, so the translate is
retained. If the translate is deleted, its value was zero. For an ambient
projective X, its radical inclusion instead gives

```text
d_X-d_(rad_A X)=[top X:E]=[X=P].
```

The dual computation uses injectives modulo their socles. In D, therefore,

```text
d(phi^+ X)=[X=P],        d(phi^- X)=[X=I].               (3.3)
```

The function d is positive on all indecomposables of D. Its negative defect
set is {I}, which is also ind_0^- D because I is the unique sink. A finite
additive generator realizes D as finite projectives over an Artin algebra.
I2 applies and gives strictness and an abstract equivalence

```text
D ~= mod_sp R.                                          (3.4)
```

No multiplicity bound on any boundary object has been used in obtaining
(3.4). That bound will be proved from (3.4), before the poset realization.

## 4. Faithful reconstruction and the unit boundary

### 4.1 Recover the full projective generator

Start with any realization (3.4), using the appropriate module side.
For an Artin algebra R over a commutative Artin ring K, put

```text
I_0 = direct_sum_(S projective simple) I_R(S),
a=ann_R(I_0),          R'=R/a.
```

Every finite module has essential socle. Hence each module with projective
socle embeds in a finite sum of copies of I_0 and is annihilated by a.
Old projective simples remain projective over R', since exactness of their
Hom functors restricts to the full category annihilated by a.

The R'-module I_0 is faithful. Take finitely many K-generators v_1,...,v_s
of I_0. Centrality of K makes

```text
R' -> I_0^s,             r |-> (v_1r,...,v_sr)
```

injective: an element in its kernel annihilates all of I_0. It is a right
R'-module map. Therefore the regular R'-module has socle made of old
projective simples. Conversely every projective simple over R' is a direct
summand of R', hence embeds in I_0^s and is an old projective simple.
For modules annihilated by a, the submodule lattices and socles over R and
R' coincide. Inflation consequently identifies

```text
mod_sp R'=mod_sp R,
```

and this category contains all projective R'-modules. Central K-generators,
not arbitrary right R'-generators, were used in the faithful embedding.

In Fcal=mod_sp R', an indecomposable projective X has minimal right
almost-split map rad X -> X and zero tau term. Conversely, let X be
nonprojective in Fcal and let f:V -> X be its minimal right almost-split
map. A nonsplit projective cover of X lies in Fcal and factors through f,
so f is epic as a module map. Its nonzero kernel lies in Fcal by submodule
closure. The kernel inclusion represents the weak kernel and is minimal,
so it is the nonzero tau term. Thus the tau-projectives of D correspond
exactly to all indecomposable projectives over R'.

Let U be the sum of one representative of each tau-projective of D and
put Lambda=End_D(U), with multiplication ab=a composed with b. Morita
equivalence now identifies the original restricted Yoneda functor

```text
H=D(U,-):D -> mod_sp Lambda                              (4.1)
```

as an equivalence onto the indicated category. Its right action is
h.a=h composed with a. There is no opposite algebra in this convention.
If the original abstract equivalence was only additive, its ring
isomorphism on endomorphisms transports the central k-action; on (4.1),
h.(lambda id_U)=lambda h. Thus Lambda is a finite-dimensional basic
k-algebra and (4.1) is the actual k-linear Yoneda functor.

### 4.2 Maps to a Schur injective

We use the following elementary lemma over an infinite field k.

**Lemma 4.2.** Suppose Q is projective, J_0 is injective with simple socle,
and End(Q)=End(J_0)=k. If the submodules of J_0 have only finitely many
isomorphism classes, then dim_k Hom(Q,J_0)<=1.

Every nonzero submodule of J_0 has simple essential socle and is
indecomposable. If nonzero maps f,g:Q -> J_0 have isomorphic images,
injectivity extends an isomorphism of their images to an endomorphism of
J_0. That extension is a nonzero scalar, so Im f=Im g as submodules.
Projectivity then lifts f through g:Q -> Im g, giving f=g h with h scalar.
Thus distinct points of the projective space of Hom(Q,J_0) give distinct
isomorphism classes of images. A Hom space of dimension at least two has
infinitely many such points, a contradiction. This proves the lemma.

Under (4.1), the source P becomes the unique projective simple
S=e_s Lambda. Indeed, a nonsimple projective receives its nonzero radical
inclusion, and a simple projective has no incoming radical maps. Every
source is tau-projective, so there are no additional projective simples.
Let J_0=I_Lambda(S). It and all its submodules belong to mod_sp Lambda.
This category has finitely many indecomposables. Each of its indecomposables,
including J_0 and every e_Q Lambda, has scalar endomorphisms because of
(4.1) and Section 3. Lemma 4.2 gives

```text
dim Hom_Lambda(e_Q Lambda,J_0)<=1.
```

Since J_0=D_k(Lambda e_s),

```text
dim Hom_Lambda(e_Q Lambda,J_0)
 =dim J_0 e_Q=dim e_Q Lambda e_s
 =dim Hom_Lambda(S,e_Q Lambda)=dim D(P,Q)=d_Q.
```

Every Q survives, so d_Q>0. We obtain

```text
d_Q=1 on all tau-projectives and all tau-injectives.     (4.2)
```

The second assertion follows by applying the same argument to A^op and
D_k E. In particular d_P=d_I=1.

### 4.3 The zero-end estimate

For an ambient almost-split sequence 0 -> X -> Y -> Z -> 0, if d_X=0
and d_Z>0, I1 makes Z tau-projective in D. Equation (4.2) gives d_Z=1.
The case d_Z=0 is immediate, and duality gives the other implication:

```text
d_X=0 => d_Z<=1,          d_Z=0 => d_X<=1.               (4.3)
```

Every surviving ambient projective is tau-projective in D, so it also has
d=1; the same holds for ambient injectives. These bounds use no Euler-form,
Coxeter, or sincere-support calculation.

## 5. The concrete poset realization and mesh grading

### 5.1 The boundary incidence category

Faithfulness of F and (4.2) inject each Hom space between tau-projectives
into Hom_k(k,k). Composites of nonzero boundary maps remain nonzero, because
they induce nonzero maps between lines. Directedness makes the nonzero-Hom
relation a partial order. Choose bases in their F-spaces and normalize the
nonzero maps by those bases; all composition constants become one.

Remove P and put the opposite order on the other boundary objects:

```text
T={tau-projectives of D} minus {P},
s<=t  iff  D(p_t,p_s)!=0.                                (5.1)
```

Write p for the total number of tau-projectives and m=|T|=p-1. A restricted
Yoneda module is a representation of this incidence category with a
distinguished greatest vertex P: its coordinates V_t map compatibly to V_P.
Its socle is projective exactly when every map V_t -> V_P is injective.
For necessity, the kernels form a subrepresentation with zero P-coordinate;
if nonzero it has a simple submodule away from P. For sufficiency, injective
maps to P exclude every such simple submodule. Identifying coordinates with
their images in V_P gives precisely the category T-Sp of finite vector
spaces W with W_s subset W_t whenever s<=t, with subspace-preserving maps.

For normalized nonzero u_t:P -> p_t, the equivalence is specifically

```text
X |-> (F(X); F_t(X)),
F_t(X)=Im[D(p_t,X) -> D(P,X)],       g |-> g u_t.         (5.2)
```

The displayed map is injective: F(u_t) is an isomorphism of lines, and
F is faithful. Fullness and essential surjectivity of (5.2) follow from
(4.1) and the incidence description, rather than from an unspecified
realization functor. Write K_V for the one-dimensional object whose nonzero
subspaces are indexed by an upward-closed subset V of T. Then P=K_empty
and I=K_T. For I, each D(p_t,I) is nonzero of dimension d_(p_t)=1,
so its subspaces are indeed all of F(I)=k.

### 5.2 Construct a mesh presentation directly

**Lemma 5.3.** A k-linear Hom-finite Krull--Schmidt strict tau-category C
with finitely many indecomposables, no cycles of nonzero nonisomorphisms,
and End_C(X)=k for each indecomposable has a homogeneous mesh presentation.
One can choose representatives of its irreducible arrows, with each arrow
of degree one, so that all relations are quadratic mesh relations.

Let Q_C be the finite acyclic irreducible quiver. Process vertices X in a
topological order of their targets. At a tau-projective X, choose components
of its minimal right almost-split map theta X -> X as the incoming arrows;
there is no relation at X.

At a non-tau-projective X, its right sequence is also the left sequence
starting at tau X. All outgoing arrows of tau X end at summands Y of theta X,
and every such Y is earlier than X. Their representatives have therefore
already been chosen. Collect them into f:tau X -> direct_sum Y. Components
forming bases of outgoing Irr give a minimal left almost-split map: the
radical of the finite category is nilpotent, and expansion modulo rad^2
expresses radical maps as sums of paths, hence as maps factoring through f.
For minimality, h f=f forces h to be the identity on the multiplicity
spaces modulo the radical, so h is invertible.

Uniqueness of minimal left almost-split maps identifies f, with source
fixed, with the first map of the actual sequence ending at X. Transport
that sequence by the isomorphism of middle objects. Its second map g has
components forming bases of incoming Irr at X; choose these components as
the incoming arrows. Then g f=0 gives

```text
r_X=sum_(a:tau X -> Y) b_a composed with a=0,             (5.3)
```

where b_a:Y -> X is matched with the corresponding component of f.
Parallel-arrow occurrences are matched individually. No previously chosen
arrow changes, since the newly chosen arrows all end at X.

It remains to prove that no additional relations are needed. Set
M=kQ_C/(r_X:tau X!=0). For a fixed source vertex Z, induction on X compares

```text
M(Z,tau X) -> direct_sum_(b:Y -> X) M(Z,Y)
           -> rad_M(Z,X) -> 0                           (5.4)
```

with the corresponding exact sequence in C from its weak-kernel and
right-almost-split properties. The first term is zero at tau-projectives.
To prove (5.4) itself, factor each positive-length path by its last arrow.
A relation ending before X, followed by a positive path to X, is already
zero in its predecessor summand. The remaining relations ending at X are
r_X precomposed with paths Z -> tau X, exactly the image of the first map.
Acyclicity excludes a positive suffix from X back to X. This proves (5.4).

All first and middle targets are earlier than X, so induction identifies
those Hom spaces and maps with the ones in C, and hence identifies their
cokernels. For Z!=X the radicals are the full Hom spaces; for Z=X both
endomorphism spaces are k with the same identity. The functor M -> ind C
is fully faithful and the identity on vertices. Additive completion gives
an equivalence, proving the lemma. Both left and right tau-sequence data
were used; acyclicity alone would not prove a quadratic presentation.

### 5.3 Purity of the grading

Apply Lemma 5.3 directly to D and transport path length to its actual Hom
spaces. Each D(P,p_t) is one-dimensional, so u_t in (5.2) is homogeneous.
Every F_t(X) is therefore a graded subspace of F(X). Projection onto a
single degree preserves those subspaces; fullness of (5.2) lifts it to an
endomorphism of X, and faithfulness makes the lift idempotent. For
indecomposable X it must be zero or identity. Thus F(X) occupies exactly
one degree, denoted g(X), with g(P)=0.

A nonzero homogeneous map X -> Y of degree q acts nontrivially under F,
so g(Y)=g(X)+q. Every irreducible raises g by one and every nonzero mesh
has g(X)-g(tau X)=2. Since the mesh category is generated in degree one,
rad^q is the sum of degrees at least q. A nonzero morphism between two
indecomposables has radical depth exactly their grade difference.

Put L=g(I). The nonzero maps P -> X -> I show 0<=g(X)<=L; the degree-zero
part consists only of scalar identities, so P and I are the only vertices
at grades 0 and L. When L=0 the category consists of P=I alone. The grading
was constructed in D itself; an ambient standardness theorem and a
homogeneous quotient of an ambient mesh category are not used.

## 6. Intrinsic nonnegativity and equality to thinness

Let h and a_D be the numbers of indecomposables and arrows of D. Define

```text
epsilon(D)=2h-a_D-p-1.                                  (6.1)
```

### 6.1 Count the grading slices

For each j, let v_j count vertices of grade j and a_j count arrows from
j to j+1. Let p_j and i_j count tau-projective and tau-injective vertices
in grade j. By (3.3) and (4.2), each tau-projective other than P has exactly
one incoming arrow and each tau-injective other than I exactly one outgoing
arrow, with multiplicity one: its unit value is the sum of the positive
values of these middle occurrences.

For 1<=j<L, translation and its arrow correspondence give

```text
v_(j+1)-v_(j-1)=p_(j+1)-i_(j-1),
a_j-a_(j-1)=p_(j+1)-i_(j-1).                            (6.2)
```

The first compares non-tau-projectives at j+1 with non-tau-injectives at
j-1. The second compares the arrows into those non-tau-projectives with
the arrows out of their translates; the unmatched arrows are precisely the
unit boundary occurrences. Hence v_j+v_(j+1)-a_j is constant. At the first
slice v_0=1, and every grade-one vertex is tau-projective joined once to P,
so that constant is one. Summing the L slice equalities, using v_L=1,
yields

```text
a_D=2h-L-2,           epsilon(D)=L-m,       m=p-1.       (6.3)
```

For L=0, h=p=1 and a_D=m=0, so the same formulas hold. No tree assertion
about the intermediate slices is required.

### 6.2 A chain of rank-one supports

Choose any saturated chain of upward-closed subsets

```text
empty=U_0 subset U_1 subset ... subset U_m=T,
U_j=U_(j-1) union {t_j}.
```

The nonzero inclusions f_j:K_(U_(j-1)) -> K_(U_j) compose to the nonzero
map K_empty -> K_T. Write delta_j for the radical depth of f_j. By
Section 5.3 it is the grade difference and is at least one. Therefore

```text
sum_j delta_j=L,
epsilon(D)=sum_j(delta_j-1)>=0.                          (6.4)
```

We next prove the implication from equality needed in the theorem. Suppose
u,t,v are pairwise incomparable, with u already in U and v outside
V=U union {t}, for two consecutive supports U,V in the chain. On k^2 take
three distinct lines A_0=k e_1, C_0=k e_2, B_0=k(e_1+e_2). Define a
T-space X by

```text
X_s = A_0  if s in U and s<=u,
      k^2  if s in U and s is not <=u,
      C_0  if s=t,
      B_0  if s outside V and v<=s,
      0    otherwise.                                  (6.5)
```

These subspaces respect the order. Within U and its complement this follows
from upward closure and the displayed conditions. A conflicting inclusion
between the three distinct lines would force v<=u, v<=t, or t<=u, excluded
by incomparability. Crossings through a full or zero space cause no problem.
The maps

```text
K_U -> X,       1 |-> e_1,
X -> K_V,       e_1 |-> 1,   e_2 |-> -1
```

preserve all subspaces and compose to the inclusion. End(X)=k, since an
endomorphism preserves its three distinct distinguished lines. Thus X is
indecomposable of total dimension two. Neither map splits, so f belongs
to rad^2 and its delta is at least two. The construction also works in
characteristic two.

For any three-element antichain in T, consider the middle of its three
elements in the chosen chain of supports. The other two lie on opposite
sides at that step, so (6.5) applies. Consequently epsilon=0 forces
width(T)<=2. The finite chain-cover theorem (Dilworth) expresses such a
poset as a union of at most two chains. The subspaces on these chains are
two filtrations of the same total space and admit a common adapted basis.
For completeness, include 0 and the total space in both filtrations;
choose successively complements in F_i intersect G_j to
(F_(i-1) intersect G_j)+(F_i intersect G_(j-1)). Their bases together give
a basis adapted to both filtrations, as follows inductively from the
intersection formula for the two preceding terms. Each indexed subspace
is a coordinate subspace in this basis. All additional order inclusions
between the chains are consequently respected by every basis line.
Every T-space splits into one-dimensional T-spaces.

By (5.2), we have proved the required statement

```text
epsilon(D)>=0,
epsilon(D)=0 => [X:E]=1 for every surviving indecomposable X.   (6.6)
```

The reverse implication and the full irreducibility classification of
support inclusions are not needed in this frozen proof of (1.1).

## 7. Boundary compensation by ordinary Ext

For indecomposable B-modules X,Y define

```text
a_X=dim Ext_A^1(E,X),       b_Y=dim Ext_A^1(Y,E),
c_XY=dim Irr_B(X,Y)-dim Irr_A(X,Y),      c=sum_XY c_XY.
```

Because mod B is full in mod A, their radical spaces on these objects
agree, whereas rad_B^2 is contained in rad_A^2. Thus there is a canonical
surjection Irr_B(X,Y) -> Irr_A(X,Y), and c_XY>=0 is its kernel dimension.
There is no assumed canonical injection in the other direction. Let r be
the number of B-meshes not inherited from A. We prove c>=r.

### 7.1 Directedness and the two Ext dimensions

For indecomposable A-modules V,W,

```text
Hom_A(V,W)!=0 => Ext_A^1(V,W)=0.                         (7.1)
```

Otherwise AR duality supplies a nonzero map W -> tau_A V. Along with
V -> W and the two maps through a middle summand of the AR sequence
ending at V, this forms a cycle of nonzero nonisomorphisms. Identity steps
can be omitted; the AR steps ensure a nonempty cycle. This contradicts
directedness.

AR duality, with its correct quotients, gives

```text
D_k Ext_A^1(E,X) = underline_Hom_A(tau_A^- X,E),
D_k Ext_A^1(X,E) = overline_Hom_A(E,tau_A X),             (7.2)
```

where the underline quotients maps through projectives and the overline
quotients maps through injectives. The first group is zero when X is
injective, and the second when X is projective. For p=tau_A^- X, a nonzero
map p -> E cannot factor through projectives: a nonzero component through
P(E) would force p -> P(E) to hit the simple top, hence be epic and split,
contrary to indecomposability and nonprojectivity of p. Dually, a nonzero
map E -> q=tau_A X cannot factor through injectives: its component through
I(E) gives a map I(E) -> q nonzero on the essential simple socle, hence
monic and split, contradicting noninjectivity of q. Thus the quotients in
(7.2) are the ordinary Hom spaces. Applying (4.3) to B endpoints gives

```text
a_X=dim Hom_A(tau_A^- X,E) in {0,1},
b_X=dim Hom_A(E,tau_A X) in {0,1},                       (7.3)
```

with the stated boundary conventions.

### 7.2 Relative almost-split sequences

Use the usual adjoints to mod B:

```text
R(Z)={z in Z:zJ=0},            L(Z)=Z/ZJ,       J=AeA.
```

The category mod B is closed under submodules, quotients, and extensions.
In particular Z/R(Z) has no nonzero B-submodule: its inverse image would
be an extension of B-modules and a larger B-submodule of Z.

For a B-nonprojective N, take its ambient sequence

```text
0 -> q -> V -> N -> 0,          q=tau_A N.
```

Adjunction makes R(V) -> N right almost split and not a retraction. A
nonsplit B-projective cover factors through it, so it is epic. Its kernel
is R(q). This kernel is nonzero: a nonzero B-extension ending at N remains
nonzero over A, and AR duality supplies a nonzero map from a B-module into
q, whose image lies in R(q).

Set Q_0=q/R(q). Orthogonality gives Hom_A(N,Q_0)=0; AR duality gives

```text
D_k Ext_A^1(Q_0,q)=underline_Hom_A(N,Q_0)=0.
```

Applying Hom_A(-,q) to 0 -> R(q) -> q -> Q_0 -> 0 shows that restriction is
surjective onto Hom_A(R(q),q)=End_A(R(q)). It is a quotient of the local
ring End_A(q), so R(q) is indecomposable. A nonminimal summand of the epic
right-almost-split map R(V) -> N would split its kernel; the alternative
that the minimal part has zero kernel would make the map a retraction.
Thus it is minimal and the relative sequence is

```text
0 -> R(q) -> R(V) -> N -> 0.                            (7.4)
```

The dual argument applies L to the ambient source sequence at a
B-noninjective M.

For a new B-mesh 0 -> M -> U -> N -> 0, set p=tau_A^- M and q=tau_A N.
Then

```text
R(q)=M,       L(p)=N,       [p:E]=[q:E]=1.               (7.5)
```

For example, if q were a B-module, extension closure would put the whole
ambient sequence in B, and the mesh would be inherited. Hence q survives,
and (4.3) makes its value one; the p statement is dual. Composition
additivity splits the ambient middle ending at N as

```text
V=V_0 direct_sum Z,      V_0 in mod B,      [Z:E]=1,
U=V_0 direct_sum R(Z).                                  (7.6)
```

Here Z is a single indecomposable occurrence. The multiplicities of X in
R(Z) are exactly c_XN, by minimality in (7.4). The dual description of the
ambient source gives multiplicities c_MY at the other end.

### 7.3 Each new mesh has one unit of Ext dimension

Let T_0=q/M. It has no nonzero B-submodule and [T_0:E]=1. Its socle is
therefore exactly E. Applying Hom_A(E,-) gives

```text
0 -> Hom_A(E,q) -> Hom_A(E,T_0)
  -> Ext_A^1(E,M) -> Ext_A^1(E,q).                       (7.7)
```

The middle Hom space has dimension one. If Hom_A(E,q)=0, it injects into
a space of dimension at most one by (7.3), so maps isomorphically onto it.
If Hom_A(E,q)!=0, (7.1) gives Ext_A^1(E,q)=0, and the first Hom map is an
isomorphism. In either case (7.7) gives

```text
a_M+b_N=1,
Ext_A^1(E,M) -> Ext_A^1(E,q) is zero.                    (7.8)
```

Dually, Ext_A^1(N,E) -> Ext_A^1(p,E) is zero. The alternatives in (7.8)
are obtained from module exactness, without an incidence identification of
p with q or a Nakayama pairing.

### 7.4 Each new arrow carries at most one unit

First let Z be indecomposable with [Z:E]=1 and Hom_A(Z,E)!=0. Its trace
ZJ is generated by its one-dimensional e-component and has simple top E.
Restriction Hom_A(Z,E) -> Hom_A(ZJ,E) is an isomorphism of lines.
By (7.1), Ext_A^1(Z,E)=0. The Hom--Ext sequence of
0 -> ZJ -> Z -> L(Z) -> 0 therefore gives

```text
Ext_A^1(L(Z),E)=0.                                     (7.9)
```

Suppose c_XY>0 and a_X=1. An ambient injective B-module has source map
X -> X/soc X entirely in B, so cannot start a new arrow. The ambient
source at X consequently has the form

```text
0 -> X -> V_0 direct_sum Z -> p -> 0,
V_0 in mod B,       [Z:E]=1,       p=tau_A^- X.
```

A middle summand outside B is necessary for a new arrow; its uniqueness
and value follow from (4.3). Applying L gives a left-almost-split map with
target V_0 direct_sum L(Z). Its minimal part is the B-source map. Since
all old B-irreducible multiplicities survive, c_XY>0 forces Y to occur in
L(Z). This uses only minimalization and remains valid if X is B-injective.

By (7.3), a_X=1 gives Hom_A(p,E)!=0. Applying Hom_A(-,E) to the ambient
sequence, and using Hom_A(X,E)=Hom_A(V_0,E)=0, gives Hom_A(Z,E)!=0.
Equation (7.9) then forces b_Y=0. We have proved

```text
c_XY>0 => a_X+b_Y<=1.                                  (7.10)
```

### 7.5 Sum the injections from the new meshes

For a new mesh, Hom_A(E,N)=0 makes

```text
Ext_A^1(E,M) -> Ext_A^1(E,U)
```

injective. Its component toward V_0 in (7.6) factors through M=R(q) -> q,
so vanishes by (7.8). The injection therefore lands entirely in the new
summands. The dual statement follows from Hom_A(M,E)=0 and the dual of
(7.8). Hence

```text
Ext_A^1(E,M) -> direct_sum_X Ext_A^1(E,X)^(c_XN),
Ext_A^1(N,E) -> direct_sum_Y Ext_A^1(Y,E)^(c_MY)          (7.11)
```

are injective. Different meshes have distinct terminal terms and distinct
initial terms. Summing dimensions in (7.8), (7.11), and (7.10) gives

```text
r = sum_new_meshes(a_M+b_N)
 <= sum_new_meshes(sum_X c_XN a_X + sum_Y c_MY b_Y)
 <= sum_XY c_XY(a_X+b_Y)
 <= sum_XY c_XY = c.                                    (7.12)
```

This proves boundary compensation. No selection of a particular arrow from
an Ext-detected summand is needed.

## 8. The finite directed deletion identity

Let H={X in ind A:[X:E]>0}, h=|H|, and let z count ambient AR arrows crossing
between H and ind B. Arrows internal to H have the same multiplicities as
arrows of D: an ideal map through a deleted indecomposable is in rad_A^2
between surviving indecomposables, so passing to D does not change Irr.
Denote this internal arrow count by a_D, as above.

The quotient B has N(A)-h indecomposables and n(A)-1 simples. Partitioning
ambient arrows into internal, crossing, and deleted parts yields

```text
sigma(A)-sigma(B)
 =2(h-1)-(a_D+z-c)
 =epsilon(D)+(p-1+c-z).                                (8.1)
```

To count z, take a crossing arrow M -> Y with M in B and Y in H. Its
source M is not ambient injective: an irreducible map from an injective is
epic, whereas a quotient of M still vanishes at e. In the mesh starting
at M, composition additivity and (4.3) show that its other endpoint is in
H with value one, and exactly one **middle occurrence adjacent to M**
belongs to H. Assign the crossing arrow to this mesh at its B endpoint.
Dually, assign an arrow Y -> N with N in B to the mesh ending at N; N
cannot be ambient projective, since an irreducible into a projective is
monic and Y cannot embed into a module vanishing at e.

Each mesh with translation endpoints on opposite sides has exactly one
such assigned arrow, adjacent to its endpoint in B. This gives a
multiplicity-preserving bijection, so the number of these meshes is z.
It does not assert that the whole mesh contains only one crossing arrow:
other crossing arrows in it are assigned to meshes at their own B endpoints.

The meshes with both translation endpoints in H are precisely the h-p
meshes retained by D. Meshes with both endpoints in B have their whole
middle in B by extension closure and remain almost split there. Thus the
number of inherited B-meshes is

```text
(N(A)-n(A))-(h-p)-z.
```

Subtract it from the total number (N(A)-h)-(n(A)-1) of B-meshes. This gives

```text
r=z-(p-1),
sigma(A)-sigma(B)=epsilon(D)+c-r.                       (8.2)
```

Combining (6.6), (7.12), and (8.2) proves:

**Directed deletion theorem.** For representation-directed A,

```text
sigma(A)>=sigma(A/AeA),
sigma(A)=sigma(A/AeA)
 => [X:E]=1 whenever X is indecomposable and [X:E]>0.    (8.3)
```

The proof so far is finite and makes no appeal to a covering theorem.

## 9. Finite locality and support quotients

Let C be a locally bounded, locally representation-finite k-category, and
write I_C for its indecomposable finite-dimensional modules. For an object
set S, mod(C/(S)) is the full exact subcategory of modules vanishing on S.
Its indecomposables are exactly the survivors in I_C, and their Hom spaces
are unchanged. Extend the density of a nonsurvivor by zero, and write

```text
rho_S(Y)=2[Y nonprojective in mod(C/(S))]-indeg_(C/(S))(Y)
```

when Y survives. Define the finite incoming Hom set

```text
Pcal(Y)={Z in I_C:Hom_C(Z,Y)!=0}.
```

It is finite: a nonzero map has a nonzero component at an object in the
finite support of Y, and only finitely many indecomposables are nonzero at
each such object.

### 9.1 The density is determined by incoming Hom data

The value rho_S(Y) is determined by which members of Pcal(Y) survive and
by their fixed module and map data. For arrows, the radical spaces between
survivors are unchanged, while

```text
rad_S^2(Z,Y)=sum_(W surviving) rad_C(W,Y) rad_C(Z,W).
```

Every nonzero contribution uses W in Pcal(Y). The relevant radical
quotients and hence the indegree are determined by these survivors.

For projectivity, form b_Y with one component for each member of a basis
of rad_C(Z,Y), for each surviving Z in Pcal(Y). It is a finite map to Y.
If Y is projective, b_Y cannot be epic: a splitting would express id_Y as
an element of its radical. If Y is nonprojective, a nonsplit projective
cover of Y has all its indecomposable components radical and factors
through b_Y, so b_Y is epic. Thus nonprojectivity is detected by epimorphy
of this fixed-data map, checked on the vector spaces of Y. This proves
the locality assertion, including after arbitrary earlier deletions.

For one object x put

```text
H_x={Z in I_C:Z(x)!=0},
W_x={Y in I_C:Hom_C(Z,Y)!=0 for some Z in H_x},
V_x=union_(Y in W_x) Pcal(Y).
```

These are finite by local representation-finiteness and the same support
argument for outgoing Hom. They all contain H_x. Toggling x can change
rho_S(Y) only for Y in W_x, since otherwise no member of Pcal(Y) is
removed. For x not in S, define the finite change

```text
Delta_x(C/(S))=sum_(Y in W_x)(rho_S(Y)-rho_(S union {x})(Y)).   (9.1)
```

It depends on S only through its intersection with the union of supports
of V_x. No sum of all densities on the infinite cover is used.

### 9.2 Localize by quotienting outside a finite support

For a finite set K of objects, define

```text
A_K=C/[objects outside K],                              (9.2)
```

discard zero objects and take the algebra of the remaining finite category.
Local boundedness makes this a finite-dimensional algebra. Inflation
identifies mod A_K with the full exact category of C-modules supported on K:
precisely these modules annihilate every map factoring through an object
outside K. Hom spaces, indecomposability, and the entire submodule lattice
are unchanged. This is an object quotient, not the full subcategory on K;
no convexity assumption or extension-by-zero claim for a nonconvex full
subcategory is used.

The algebra A_K is representation-finite: every indecomposable supported
on K is nonzero at one of its finitely many objects. Directedness and
thinness of mod C, when assumed, pass to mod A_K. Object deletions commute:

```text
A_K/(S intersect K)=C/[objects outside K union S].
```

Take K to contain the supports of V_x, and let A'=A_K/(S intersect K).
The incoming Hom data for every surviving Y in W_x agree on the C and A'
sides. Their survival and epimorphy tests agree as well. Conversely, a
density change inside A' must involve a module nonzero at x mapping to its
target, so that target already lies in W_x. All modules in H_x have been
included. Therefore

```text
Delta_x(C/(S))=sigma(A')-sigma(A'/(x)).                  (9.3)
```

If mod C is directed, (8.3) applies to the finite algebra A', proving

```text
Delta_x(C/(S))>=0,
Delta_x(C/(S))=0
 => dim Y(x)=1 for every surviving indecomposable Y with Y(x)!=0.   (9.4)
```

In particular this applies to C and to every object-deleted category used
below. The local theorem has now been reduced to the proved finite case.

## 10. A finite positive average on the universal cover

### 10.1 The finite averaging lemma

Let G act freely on sets I and O, with finitely many orbits on I and one
orbit on O. Suppose functions f_Y(S), for Y in I and S subset O, have
finite dependency sets K_Y subset O and satisfy

```text
f_Y(S) depends only on S intersect K_Y,
K_(gY)=gK_Y,           f_(gY)(gS)=f_Y(S).
```

Fix x in O and representatives R_0 for I/G. Put

```text
W={Y in I:x in K_Y},
T=(union_(Y in W) K_Y) minus {x},     m=|T|,
D_x(S)=sum_(Y in W)(f_Y(S)-f_Y(S union {x})).
```

The sets W and T are finite: for a fixed representative Z, its relevant
translates correspond to the finitely many elements g with g^(-1)x in K_Z.
Then

```text
sum_(Y in R_0)(f_Y(empty)-f_Y(O))
 =sum_(S subset T) |S|!(m-|S|)!/(m+1)! D_x(S).           (10.1)
```

To prove this, for y in K_Y let a(Y,y) be the expected decrease of f_Y
when y is inserted in a uniformly random ordering of K_Y. Telescoping
in each ordering gives f_Y(empty)-f_Y(O)=sum_(y in K_Y)a(Y,y).
Equivariance gives a(gY,gy)=a(Y,y). Freeness gives the bijection

```text
{(Y,y):Y in R_0, y in K_Y} -> W,
(Y,gx) |-> g^(-1)Y.
```

Hence the left side of (10.1) equals sum_(Z in W)a(Z,x). Choose a uniform
ordering of the single finite set T union {x}. Its restriction to any K_Z
is uniform. If S consists of the elements preceding x, the summed decrease
at x is D_x(S), and the probability of this particular S is
|S|!(m-|S|)!/(m+1)!. Taking expectations proves (10.1). All sums are finite;
there is no probability measure on infinite deletion sets and no limiting
argument. Each weight is positive, and grouping by |S| shows their sum is
one. In particular the empty-set weight is 1/(m+1).

### 10.2 Apply it to the standard form

Let Abar be connected, standard, and representation-finite. Use C1 for
C -> Abar with group G, and fix x above a primitive vertex e. Put O=Gx,
I=I_C, and f_Y(S)=rho_S(Y). Section 9 supplies equivariant dependency sets

```text
K_Y=O intersect (union_(Z in Pcal(Y)) supp Z).            (10.2)
```

The set W in the lemma is W_x, and we may take

```text
T=(O intersect (union_(Z in V_x) supp Z)) minus {x}.     (10.3)
```

The action on indecomposables is free. If g stabilizes a nonzero finite-
support module, some power of g fixes an object of its support. Object
freeness and torsion-freeness of G force g=1. There are finitely many orbits
by C1. The orbit descriptions of arrows and projectivity give

```text
sum_(Y in R_0) rho_empty(Y)=sigma(Abar).                 (10.4)
```

For the other endpoint, every indecomposable Abar/Abar e Abar-module is
an indecomposable Abar-module and has an indecomposable lift by C1. Its
e-coordinate is the direct sum of the lift's coordinates over O. Since it
is zero, the lift vanishes on O. Conversely, any lift vanishing on O
pushes down to a module over this quotient. The restricted cover is
therefore dense on indecomposables. Its surviving module orbits are
precisely those in the quotient, with the same arrow and projectivity
correspondence by C2. With zero densities assigned to nonsurvivors,

```text
sum_(Y in R_0) rho_O(Y)=sigma(Abar/Abar e Abar).          (10.5)
```

Equations (10.1), (10.4), and (10.5) give the exact identity

```text
sigma(Abar)-sigma(Abar/Abar e Abar)
 =sum_(S subset T) w(S) Delta_x(C/(S)),
w(S)=|S|!(m-|S|)!/(m+1)!,          m=|T|.               (10.6)
```

Each C/(S) is locally bounded, locally representation-finite, and directed:
its module category is the full category of survivors in mod C. Thus
(9.4) makes every summand nonnegative. We conclude

```text
sigma(Abar)>=sigma(Abar/Abar e Abar).                   (10.7)
```

If equality holds, all summands vanish, and in particular the positive
empty-set weight gives Delta_x(C)=0. Hence

```text
dim Y(x)=1 whenever Y is indecomposable and Y(x)!=0.     (10.8)
```

The argument uses neither residual finiteness nor intermediate finite
covers. It does use the standard universal cover and its module-orbit
properties. It asserts primitive-deletion monotonicity for Abar; it makes
no such assertion for an arbitrary nonstandard presentation of A.

## 11. The general inequality

We prove sigma(A)>=0 for every representation-finite A by strong induction
on its rank. The zero-rank case is immediate. Disconnected algebras split
into products of smaller positive ranks, so additivity reduces to connected
A. Let Abar be its standard form. The common AR translation quiver gives

```text
sigma(A)=sigma(Abar),            n(A)=n(Abar).
```

For any primitive e of Abar, the algebra B=Abar/Abar e Abar is
representation-finite of rank n(A)-1. Induction applies to B itself,
through its own standard form if necessary. Equation (10.7) therefore gives

```text
sigma(A)=sigma(Abar)>=sigma(B)>=0.                     (11.1)
```

This proves the inequality in (1.1). Neither the quotient's standardness
nor either equality implication has been assumed, in any characteristic.

## 12. Equality implies special biseriality

Suppose first that A is connected and sigma(A)=0. For every primitive e
of Abar, (11.1) forces equality in its deletion. For any lift x above e,
(10.8) gives thinness at x. Varying e and x shows that every indecomposable
finite-dimensional C-module is thin.

### 12.1 The covering category is biserial

Fix a right representable P_x=C(-,x). Its support K is finite. In the
finite quotient A_K of (9.2), it remains the same representable: a map
into x factoring through an object z outside K is zero because C(z,x)=0.
Every indecomposable A_K-module is thin by inflation into mod C. B1 makes
A_K biserial. Thus, in mod A_K,

```text
rad P_x=U+V,       U,V uniserial,       U intersect V simple or zero.   (12.1)
```

Inflation preserves the full submodule lattice, so this is also a
biserial decomposition in mod C. Finite-dimensional duality carries the
thinness hypothesis to C^op; the same support-quotient argument applies
to the left projectives. Hence C is biserial on both sides. Only the
actual finite support of each projective was used.

### 12.2 Push down the projective radicals

Let F_lambda denote covering pushdown. By C2 it is exact, preserves
radicals, sends simples to simples, and sends P_x to the corresponding
projective over Abar. It preserves uniseriality by induction on length:
the radical of a uniserial module is uniserial, its pushdown is the radical
of the pushdown, and the top pushes down to a simple top. Any proper
submodule of a finite-length module with simple top lies in its radical;
otherwise Nakayama's lemma would make it the whole module. Thus the
inductive statement for the radical makes the whole module uniserial.

Apply pushdown to the two inclusions in (12.1) and to their sum sequence

```text
0 -> U intersect V -> U direct_sum V -> rad P_x -> 0.
```

Exactness identifies the two images as uniserial submodules of the
projective radical over Abar, with intersection F_lambda(U intersect V),
which is simple or zero. The opposite covering gives the same result for
left projectives. Therefore Abar is biserial.

### 12.3 Transfer both beta invariants

For a right-module mesh with middle terms Y_1,...,Y_t, define

```text
b_p=number of nonprojective Y_i,
b_i=number of noninjective Y_i,
```

including all multiplicities. Then beta_R(A)=max b_p and beta_L(A)=max b_i:
duality bijects the right meshes with the left meshes and turns injectives
into projectives. The full AR translation quiver records both boundary
sets, as the loci where tau and tau^- are undefined, and all middle
multiplicities. The standard-form isomorphism consequently gives

```text
beta_R(A)=beta_R(Abar),       beta_L(A)=beta_L(Abar).    (12.2)
```

Biseriality of Abar and B2 give both bounds at most two. Equation (12.2)
and B2 make A biserial, and the finite-type structure result in B2 makes
it special biserial. No one-sided comparison of the beta invariants is
required. For disconnected A, each component has nonnegative sigma by
Section 11; a zero total forces a zero on each component, and the result
applies componentwise.

## 13. The converse from the weighted upper bound

Let S be the sum of one representative of every simple A-module and put

```text
t_X=dim Hom_A(X,S)=length(top X).
```

Applying Hom_A(-,S) to the left almost-split sequence starting at X gives

```text
0 -> Hom_A(tau^- X,S) -> Hom_A(theta^- X,S)
  -> rad_(mod A)(X,S) -> 0.
```

This uses left exactness and the almost-split factorization property. At
an injective X use X -> X/soc X and tau^- X=0; the same assertion holds.
Since dim rad(X,S)=t_X-[X simple], dimensions give

```text
t_X-t_(theta^- X)+t_(tau^- X)=[X simple].
```

Sum over all indecomposables. Translation bijects noninjectives with
nonprojectives, and each arrow into Y contributes t_Y to the middle sum:

```text
n(A)=sum_Y(1+[Y nonprojective]-indeg(Y))t_Y.
```

Every indecomposable projective has t_Y=1. If ell denotes the number of
arrows entering projectives and alpha(Z) the total middle multiplicity in
the mesh ending at a nonprojective Z, this becomes

```text
sum_(Z nonprojective)t_Z(2-alpha(Z))=ell.
```

Subtracting from (1.2) yields the weighted identity

```text
sigma(A)=sum_(Z nonprojective)(t_Z-1)(alpha(Z)-2).       (13.1)
```

In particular, for every representation-finite B with alpha(B)<=2,

```text
sigma(B)=-sum_(alpha(Z)=1)(t_Z-1)<=0.                   (13.2)
```

Every nonzero module has a nonzero top. If there are no meshes the sum
is empty. The derivation of (13.2) is independent of Section 11.

Now let A be representation-finite and special biserial; in particular it
is biserial. Use B3 with U the sum of its nonuniserial projective-injectives
and B=A/soc U. Then alpha(B)<=2 and sigma(A)=sigma(B). Each rejection
preserves this equality by (1.2): one vertex and two arrows are removed,
while the rank is unchanged. Combining the independently established
lower bound of Section 11 with (13.2),

```text
0<=sigma(A)=sigma(B)<=0.
```

Thus sigma(A)=0. This proves the converse and completes (1.1).
The argument uses the inequality half after it has been proved for all
representation-finite algebras, not the equality characterization. It
requires no explicit classification of string modules or string-arrow
bijection.

## Appendix A. Source identities and exact interfaces

These locators identify the imported statements, rather than certifying the
assembled proof by citation. The external hypotheses in Section 2 should be
checked against them. The local TeX and page-delimited derivatives are in the
repository's ignored reference workspace; bibliographic identities and
section/page locators remain usable without those local files. Earlier source
checks are recorded in the evidence notes in Appendix B. Preparing F1 is not
a new independent source audit.

**[I-II]** Osamu Iyama, *tau-Categories II: Nakayama Pairs and Rejective
Subcategories*, Algebras and Representation Theory 8 (2005), 449--477.
Section 1.4(2)--(3), printed p. 454, is the factor-species input I1, including
the disappearance of the translate when the middle term is deleted.
Local derivative,
lines 426--436. The strict rejective-factor theorem is not a separate input
to this assembly; Section 3 obtains strictness from I2.

**[I-IV]** Osamu Iyama, *The relationship between homological properties and
representation theoretic realization of artin algebras*, arXiv
math/0307392v1. Versioned local TeX:

- Lines 379--401 give the tau-sequence axioms, uniqueness, and the
  identification of nonboundary left and right sequences used in Lemma 5.3.
- Lines 403--405 define additive functions and their defect sets.
- Lines 707--736 give Theorem 3.4, including (5) => (3),(4) and the
  opposite-side statements used in I2.
- Lines 1296--1300 restate the factor-species rule used in I1.

The source writes the composite of X --f--> Y --g--> Z as fg. This document
uses ordinary function composition g composed with f. The concrete functor
(4.1), the unit-boundary argument, and Lemma 5.3 are proved here; they are
not attributed to the bare statement of Theorem 3.4.

**[BG]** Klaus Bongartz and Pierre Gabriel, *Covering spaces in
representation-theory*, Inventiones Mathematicae 65 (1982), 331--378.
Section 1.6 supplies the height function on a simply connected translation
quiver; Theorem 2.9 supplies the representation-theoretic realization of the
universal translation-quiver cover. These give the directed locally
representation-finite covering category in C1. The free fundamental group
is Section 4.2, its theorem and corollary. For C2, Section 3.1 treats the
induced covering after object deletion; Section 3.2, printed pp. 344--345,
gives exact pushdown, representables, radical preservation, and projectivity.

- Main local derivative:
  lines 478--502 (height), 1394--1408 (Theorem 2.9), and 1518--1624
  (object quotients and Section 3.2).
- Section 4 derivative:
  lines 233--250 (free fundamental group).
- Previously checked page images for Section 3.2:
  p. 344
  and p. 345.

**[BrG]** Otto Bretscher and Pierre Gabriel, *The standard form of a
representation-finite algebra*, Bulletin de la Société Mathématique de
France 111 (1983), 21--40. Section 3.1, printed pp. 36--37, defines the
standard form, records its common AR quiver, and describes its universal
Galois covering. This is the standard-form part of C1.
Local derivative,
lines 892--960. No finite convex enlargement theorem from this paper is
used in Sections 9 or 12.

**[G]** Pierre Gabriel, *The universal cover of a representation-finite
algebra*, in *Representations of Algebras*, Lecture Notes in Mathematics
903, Springer (1982), 68--105. Theorem 3.6(a)--(d), printed pp. 89--90,
gives the AR-sequence, quotient-quiver, multiplicity, and dense-pushdown
statements under freeness on indecomposable isomorphism classes. It is
used in C1--C2 and at both endpoints of (10.6).
Local derivative of original PDF pages 14--28,
lines 963--1034, contains the statement and its multiplicity convention.
The similarly named derivative without `pages14-28` has different line
numbers; these locators refer specifically to the linked file.
The freeness hypothesis is verified in Section 10.2, including after
orbit deletion, because the surviving indecomposables form a G-stable
subset. No characteristic-zero restriction is imported from later
corollaries in this source.

**[PS]** Zygmunt Pogorzały and Andrzej Skowroński, *On algebras whose
indecomposable modules are multiplicity-free*, Proceedings of the London
Mathematical Society (3) 47 (1983), 463--479. Proposition 1, printed
pp. 464--466, supplies B1. Theorem 2, printed p. 466, states the
special-biserial presentation for representation-finite biserial algebras
used in B2, explicitly including the two arrow and continuation bounds.
Local derivative:
lines 94--98 for Proposition 1 and the following proof; the Theorem 2
statement appears on the page-delimited p. 466. These results are used for
finite-dimensional algebras, never directly for an infinite category.

**[SW]** Andrzej Skowroński and Josef Waschbüsch, *Representation-finite
biserial algebras*, Journal für die reine und angewandte Mathematik 345
(1983), 172--181. Printed p. 172 defines beta as the maximum of its left
and right versions. The corollary to Theorem 1 on p. 173 gives B2.
The first paragraph of Section 2 on p. 178 gives the socle reduction in B3.
Local derivative:
lines 15--29, 53--69, and 382--387, respectively. Previously checked
source images are
p. 172,
p. 173,
and p. 178.
The source uses left modules. Apply its opposite-side version for the
right-module socle quotient in Section 13; alpha is unchanged by duality.

**[BHK]** Erlend D. Børve, Daniel Horiatakis, and Martin Kalck,
*Magnitude of module categories*, arXiv:2607.07555v1.
Versioned local TeX:
lines 253--280 define the similarity matrix and magnitude; lines 338--359
identify the module-category magnitude and its product behavior;
lines 526--545 state Drozd--Kirichenko rejection; lines 571--585 prove its
magnitude and rank consequence for a sum of projective-injectives.
These rejection inputs precede the special-biserial magnitude theorem in
the source. That theorem's conclusion is not an imported premise here.
The AR count and weighted identity are derived in Sections 1 and 13.

## Appendix B. Evidence provenance and audit boundaries

The theorem is the repository's magnitude-thread Claim 21. This document
freezes its current simplified argument, not the stronger auxiliary claims
in the full catalog. Its proofs are assembled from the following records:

| Part of F1 | Research evidence |
| --- | --- |
| Section 3 and the unit boundary, Section 4.2--4.3 | [Schur-image boundary argument](2026-09-10-113511-zero-end-boundary-from-schur-images.md) |
| Sections 4.1, 5.1, and the degree projections in 5.3 | [Faithful quotient and concrete reconstruction](2026-09-10-095630-faithful-quotient-and-concrete-realization.md) |
| Section 5.2 | [Direct mesh construction](2026-09-10-173409-direct-mesh-grading-of-the-primitive-factor.md) |
| Section 6 | [Slice recurrence and support inclusions](2026-09-10-093756-intrinsic-term-and-thin-support-inclusions.md) |
| Section 7 | [Ordinary Ext boundary compensation](2026-09-10-091708-boundary-compensation-by-ext-exact-sequences.md) |
| Section 8 | [Direct vertex--arrow--mesh count](2026-08-26-104221-direct-count-and-local-directed-deletion.md), with the independently recorded crossing correction, Section 1 |
| Sections 9.1 and 10 | [Incoming-Hom locality and finite deletion-order average](2026-09-10-085127-deletion-order-average-without-finite-covers.md) |
| Sections 9.2, 12.1, and 12.3 | [Finite support quotients and two-sided equality transfer](2026-09-10-122636-finite-support-quotients-and-two-sided-equality.md) |
| Section 11 and the overall theorem assembly | [Earlier complete proof](2026-08-26-112321-simplified-complete-proof.md), with the replacements written out above |
| Section 12.2 | [Projective-radical descent](2026-08-26-105655-projective-descent-equality-transfer.md), Section 2 |
| Section 13 | [Weighted upper bound and biserial converse](2026-09-10-130616-biserial-converse-from-weighted-upper-bound.md) |

The September 10 replacement notes are by Codex (GPT-6). The August 26
assembly, direct count, and projective descent are by Codex (GPT-5.6).
The linked August 27 correction preserves the separate auditor's provenance
in its own record. Their mathematical content has been integrated here;
older incidental claims about which dependencies remain are not part of F1.
In particular, the superseded ambient-standardness, quadratic zero-end,
Nakayama matching, finite intermediate cover, convex enlargement, one-sided
beta comparison, and explicit string-count arguments are not hidden inputs.

A mathematical audit can cite section and equation numbers directly. The
most consequential interfaces are:

1. I1--I2 applied before boundary multiplicity is known, followed by the
   faithful projective reconstruction in Section 4.1.
2. Both Schur hypotheses and finiteness of the submodule classes in Lemma
   4.2; the coordinate identities used to deduce (4.2).
3. Compatibility of arrow choices and the no-additional-relations induction
   in Lemma 5.3, followed by fullness in the purity argument.
4. Relative minimality, the stable-Hom quotients, and vanishing of the
   inherited components in (7.11).
5. The assignment to the B endpoint in Section 8; the stronger whole-mesh
   uniqueness assertion is expressly absent.
6. Uniform incoming-Hom locality, use of an object quotient in (9.2),
   freeness on module isomorphism classes, and the deleted endpoint (10.5).
7. Both projective sides in Section 12, and the inequality-before-converse
   order in Section 13.

These are pointers to the places where hypotheses meet, not a substitute
for reading the whole proof. An audit should distinguish a false assertion,
a missing argument, an incorrect source match, and a request for further
explanation. The file is frozen for the owner's manually arranged audit;
no reviewing agent has been launched by this session.
