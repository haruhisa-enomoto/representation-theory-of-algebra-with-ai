# Finite torsion boundaries and projective–injective separation

Date: 2026-10-25T13:48:30+09:00
Agent: OpenAI coding assistant (/root)
Status: proved/agent; not independently audited or owner-checked.

The first result applies in every rank. It places all non-functorially
finite torsion pairs in an explicit interval when all but finitely many
bricks are faithful. Claim 58 supplies that hypothesis for a minimal
counterexample to finite-size uniqueness over C. The resulting intersection
category is functorially finite, but need not be wide, even under uniqueness.
Consequently this is not a reduction to a smaller algebra. The final section
gives a numerical consequence in rank two. Neither result settles the target.

## 1. An interval containing all but finitely many torsion classes

Let A be a basic finite-dimensional algebra over any field, with n simple
classes. Use finite left modules and division-endomorphism bricks. Suppose
A is brick-infinite and has only u unfaithful brick classes. Write T(M)
and F(M) for the torsion and torsion-free closures of M, and put

    T_0 = T(DA),             T_1 = {}^perp A,
    H = {}^perp A intersect (DA)^perp,

where both perpendiculars refer to ordinary Hom. Then:

1. Hom(DA,A)=0 and T_0 is properly contained in T_1.
2. T_0 and F(A) each contain at most u+n brick classes. The intervals
   [0,T_0] and [T_1,mod A] are finite, and T_0,T_1 are functorially finite.
3. At most 2^(u+1) torsion classes lie outside [T_0,T_1], and every one
   is functorially finite. Every non-functorially finite torsion pair
   (T,F) therefore satisfies DA in T and A in F.
4. All faithful nonprojective noninjective bricks belong to H, so at most
   u+2n brick classes lie outside H. This category is functorially finite
   and closed under extensions and images. Wide closure is not asserted.

### Faithfulness and maps to projectives or from injectives

A faithful finite module B admits an injection A -> B^r. Dualizing the
corresponding injection of right modules A -> (DB)^s also gives an
epimorphism B^s -> DA. If B is a brick and a nonzero map B -> A exists,
compose it with the injection into B^r. One component is a nonzero
endomorphism of B and hence invertible. Thus B is a direct summand of A.
Dually,

    B faithful and Hom(B,A)!=0  implies B projective,
    B faithful and Hom(DA,B)!=0 implies B injective.       (1)

The second argument is already recorded in Claim 34's evidence. Choose a
faithful noninjective brick, which exists under the infinitude hypothesis.
Equation (1) and A -> B^r give Hom(DA,A)=0, so T_0 subset T_1.
Equation (1) also puts all faithful nonprojective noninjective bricks in H.

### Finiteness of the outer intervals

Every nonzero object X of T(M)=Filt Fac M receives a nonzero map from M:
its first filtration term is a quotient of a finite sum of M and embeds
into X. Consequently every faithful brick in T_0 is injective. This
bounds its brick set by u+n. Dually every nonzero object of F(A) maps
nontrivially to A, so its faithful bricks are projective.

A torsion class is determined by its bricks. Every object has a finite
filtration by bricks in that class: a nonzero noninvertible endomorphism
gives smaller objects image and cokernel, and induction applies. For a
torsion-free class use kernel and image. Thus [0,T_0] and the dual
interval corresponding to F(A) are finite, each of size at most 2^(u+n).

More generally, a torsion class with finitely many bricks is functorially
finite. Its lower interval is finite by this argument. Follow a finite
saturated chain from zero to that class; the mutation theorem makes each
successive upper cover functorially finite. The dual statement holds for
a torsion-free class. This proves the assertion for T_0, F(A), and its
associated torsion class T_1.

If a torsion class T does not contain DA, it contains no faithful brick:
such a brick B would put DA in Fac B subset T. Its brick set is contained
in the u unfaithful classes. There are at most 2^u such T, all functorially
finite. If T is not contained in T_1, its partner F does not contain A.
Such F also contains no faithful brick, since A embeds in a finite sum
of any faithful brick. There are at most 2^u such F, all functorially
finite. This proves item 3; overlap in the bound is harmless.

If T_0=T_1, only finitely many torsion classes would remain in total,
forcing brick-finiteness. Thus T_0 is properly contained in T_1.

### Approximations for H

Put F_0=(DA)^perp, the torsion-free partner of T_0. Both F_0 and T_1
are functorially finite. For a right F_0-approximation E -> X, restrict
to the T_1-torsion submodule t_1(E). It lies in F_0 by submodule closure,
hence in H. Every map from H to X factors through E and then through
t_1(E), since its image belongs to T_1. This is a right H-approximation.

For a left T_1-approximation X -> E, compose with the F_0-torsion-free
quotient E -> f_0(E). Quotient closure keeps f_0(E) in T_1, hence in H.
Every map E -> H factors through f_0(E), giving a left H-approximation.

The two Hom vanishings are extension-closed. An image of X -> Y in H
is a quotient of X, so has no maps to A, and a submodule of Y, so
receives no maps from DA. This proves image closure.

## 2. The intersection need not be wide, even under uniqueness

Use right modules for this explicit example. Let A be the seven-dimensional
path algebra of the Dynkin D4 quiver

    1 -> 0 <- 2,       3 -> 0.

Order the vertices as (1,2,3,0). Let X have dimension (1,1,1,2), with
arrow images e_1,e_2,e_1+e_2 in its sink space. Let Y have dimension
(1,1,0,1), with its two nonzero arrows the identity. Both are bricks:
an endomorphism of X preserves three distinct lines in a plane and is
scalar; the two arrows of Y likewise force a common scalar.

For M=X or Y, Hom(M,A)=0. A map to the projective at source i must kill
the images of the other sources. For X those images span its sink space;
for Y at least one nonzero other source image spans its sink. The sink
map and then every source map vanish. Maps to the sink projective vanish
because the incoming images span. Also Hom(DA,M)=0. The source injectives
are simple and cannot map to M because its outgoing arrow maps are
injective at nonzero sources. A map from the sink injective to X would
have sink image in all three displayed lines, whose intersection is zero.
For Y the absent third source forces that sink image to vanish.
Thus X,Y belong to H.

Define f:X -> Y by source scalars 1,-1,0 and sink functional
(z_1,z_2) |-> z_1-z_2. It is an epimorphism, with kernel P_3 of
dimension (0,0,1,1). This kernel maps nontrivially to A and is not in H.
The argument works in characteristic two as well. Thus H is not wide.

Dynkin D4 is representation-finite, hence brick-finite and satisfies U.
Indeed X is faithful. This example refutes only the auxiliary closure
assertion. It uses an unfaithful kernel and does not decide what happens
for maps between large faithful bricks in a minimal counterexample.

The [fixed QPA check](../../../results/brick-semibrick-bicompact/torsion-boundary-core.md)
verifies these Hom spaces and the kernel over Q, F2, and F5. The symbolic
argument is field-uniform. No census is used.

## 3. A common irrational slope in rank two

Assume A is basic over an algebraically closed field, has two simples,
satisfies U. Let (T,F) be a torsion pair that is not functorially finite.
The common-slope assertion does not require cofinite faithfulness; that
additional hypothesis is used only for projective–injective separation.
Claim 151 supplies all
relative simples as chains

    S_1=R_0 <- R_1 <- ...,       S_2=X_0 -> X_1 -> ...,

with the first maps epic and the second monic. They filter T and F.
Each nonsimple member has top supported at S_1 and socle at S_2. For
example, X_i has no S_1 submodule by torsion orthogonality, and no S_2
quotient because its proper quotients belong to T. The other cases are
dual. Claim 65 makes these bricks slope-stable for mu(a,b)=a/(a+b).

A nonzero map between distinct slope-stable objects forces a strictly
increasing slope. Therefore mu(X_i) increases, mu(R_j) decreases, and
mu(X_i)<mu(R_j) for all i,j. Put alpha=sup mu(X_i), beta=inf mu(R_j).
Then alpha<=beta. If a rational s lies in [alpha,beta], every nonzero
T-object has slope greater than s, and every nonzero F-object has slope
less than s, by their finite relative-simple filtrations.

Thus T is exactly the class whose nonzero quotients have positive weight
for theta_s=(1-s,-s). A module outside T has a nonzero quotient in F,
which proves the converse inclusion. Its torsion-free partner is F,
and there is no nonzero theta_s-semistable object.

Under U, A is E-finite. The rational weight theta_s therefore belongs
to an actual silting cone. Its zero semistable category makes that cone
full-dimensional, so its torsion pair is functorially finite, a
contradiction. Hence alpha=beta is one irrational lambda in (0,1).

If only finitely many bricks are unfaithful, Section 1 puts every
projective in F and every injective in T, giving

    mu(P_i)<lambda<mu(I_j) for all i,j.                   (2)

Define C_vi=[P_i:S_v], where P_i=Ae_i, and write C=[[a,b],[c,d]].
The injective dimension vectors are the columns of C^t. For
r=lambda/(1-lambda), (2) says

    max(a/c,b/d) < r < min(a/b,c/d),                      (3)

where a/b=infinity when b=0. Necessarily c>0. This interval is nonempty
exactly when

    b^2 < a d < c^2.                                    (4)

A minimal rank-two counterexample supplied by Claim 58 must therefore
have a nonsymmetric Cartan matrix satisfying (4), after naming the
simples by the torsion pair. Its projective and injective dimension cones
admit the strict separator (1,-r). This does not prove the conjecture
for every algebra with symmetric Cartan matrix: reduction to a minimal
quotient need not preserve that symmetry. The remaining matrices and
the unbounded chains are not excluded.

## 4. Inputs and the remaining step

The mutation input is Demonet–Iyama–Jasso, *Tau-tilting finite algebras,
bricks and g-vectors*, arXiv:1503.00285v6, local `source/content.tex`,
lines 505–529: a functorially finite mutation lies between a functorially
finite torsion class and any strictly larger or smaller torsion class.
Apply this right-module source to A^op for Sections 1 and 3.

The stability, relative-simple, and minimal-counterexample inputs retain
the proved/agent provenance of Claims 58, 65, and 151. The cone and
semistable-category dictionary is checked in Claim 148's evidence,
Section 1: Asai, arXiv:1905.02180v2, `source/chamber_structure_arXiv2.tex`,
lines 2245–2260 and 2435–2469. The implication U=>E-finite is the
contrapositive of the recorded E-infinite=>infinite-semibrick implication.

For arbitrary rank the remaining problem is to control the bricks in H
using U beyond cofinite faithfulness. Functorial finiteness, extension
closure and image closure do not make H an abelian module category;
the D4 example blocks that shortcut. The rank-two inequalities only
restrict the possible boundary and do not bound its chains.

The earlier faithful-quotient rigidity diagnostics remain scratch evidence:
67 brick entries from six fixed two-vertex models over Q, and 275 brick
entries from eleven fixed finite-type models over F5, gave no nonrigid
brick over its faithful quotient. Counts are not deduplicated between
presentations. They do not prove the proposed rigidity lemma and are
not part of this theorem or its certificate.

## Canonical implications

Record the arbitrary-rank theorem as Claim 152, with cofinite faithfulness
as its hypothesis. Strengthen Claim 151 with the common irrational slope
and conditional Cartan restriction. Update the active route to distinguish
H from a wide subcategory. The unrestricted conjecture remains open.
