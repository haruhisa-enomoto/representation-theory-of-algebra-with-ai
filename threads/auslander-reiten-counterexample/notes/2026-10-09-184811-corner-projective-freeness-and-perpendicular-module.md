# Projective-freeness after the ARC corner and a small perpendicular module

Date: 2026-10-09T18:48:11+09:00
Agent: /root
Status: proved/agent for Sections 1–4; verified-computationally for the finite calculation in Section 5

The ordinary ARC dimension record remains 9688 over Q. This note closes
projective-summand cancellation after its factor-swap corner. It also supplies
a concrete family of nonprojective bimodules eligible for the quotient
criterion, provided that they can be embedded in the connecting bimodule.
No sufficiently large embedding is established here.

The proofs are constructing-agent arguments, not independently audited or
owner-checked. Mathematical modules are left modules. The finite QPA
calculation uses right modules and is stated separately.

## 1. Notation and the remaining size requirement

Use the rational construction in
[the dimension-9688 note](2026-10-09-160349-arc-below-ten-thousand.md).
Its original core E has dimension 200, and its connecting E-bimodule F has
dimension 10896. The factor interchange sigma acts equivariantly on both.
Let A_5 be the split basic algebra Morita equivalent to E skew C_2. Its
vertices are

    0=ee+,  1=ee−,  2=m={ef,fe},  3=p=ff+,  4=q=ff−.

Write F_5 for the corresponding bimodule obtained from F skew C_2. Put

    h=e_0+e_1+e_2+e_3,
    E'=h A_5 h,       F'=h F_5 h.

The dimensions are

    dim A_5=232,       dim E'=190,       dim F'=9308.

The standing algebra is Lambda'=[[E',0],[F',E']], of dimension 9688.
The distinguished left simple X is at p. The
[factor-swap proof](2026-10-09-123053-factor-swap-arc-reduction.md)
gives a complete A_5-projective resolution P of X whose terms all lie in
add(A_5 h). Restriction P'=hP is a complete E'-projective resolution.

A quotient by an eligible subbimodule N of F' would have dimension

    dim Lambda'_(F'/N)=9688−dim N.

Thus dim N≥4689 is sufficient for the current strict target below 5000.

## 2. Projective-freeness is preserved by these corners

We first give the relevant general fact. Let R be a split basic weakly
symmetric Frobenius algebra, and let e be a sum of primitive idempotents
fixed by a Nakayama automorphism. If a finite left R-module M has no
projective summand, then eM has no projective summand over eRe.

For such an R one has

    M is projective-free  if and only if  soc(R) M=0.             (1)

Indeed, suppose a primitive socle element z_i in soc(R e_i) acts nontrivially
on m. The map R e_i→M sending e_i to e_i m is nonzero on the simple socle
of R e_i. That socle is essential, so the map is injective. Since R e_i
is injective, the injection splits. Conversely, soc(R) acts nontrivially
on every nonzero indecomposable projective summand.

The restriction of a Frobenius functional to eRe is nondegenerate when
the Nakayama automorphism fixes e. To see the needed support restriction,
for x in eRe the Frobenius identity moves an outer factor 1−e past x
and makes its contribution zero. A nonzero pairing of x with an element
of R can therefore be obtained with an element of eRe. The restricted
Nakayama automorphism fixes the retained primitive idempotents, so eRe
is again weakly symmetric.

Moreover,

    soc(eRe)=e soc(R)e.                                        (2)

The right side is contained in the left, since rad(eRe)=e rad(R)e. At
each retained primitive projective its original one-dimensional simple
socle survives. Weak symmetry of eRe says that these already exhaust its
socle. Equations (1) and (2) now give

    soc(eRe)eM=e soc(R)eM=0,

which proves the fact.

Apply this to the present bimodule. The
[preceding obstruction note](2026-10-09-174708-arc-five-thousand-reduction-obstructions.md)
proves that every F in the specified branch-extension family is
projective-free over E^e. Restricting F skew C_2 to E^e gives a direct sum
of F and a right automorphism twist of F. Both are projective-free. A
projective summand over (E skew C_2)^e would restrict to a nonzero
E^e-projective summand: the larger enveloping algebra is free over E^e.
Consequently F skew C_2 is also projective-free over its enveloping algebra.

The Frobenius functional on E is invariant under sigma. On the skew algebra
take its value on the identity-group coefficient. The Nakayama automorphism
extends that of E and fixes sigma. It fixes the displayed primitive
idempotents, including both characters at ee and ff. The basic algebra A_5
and the corner E' are therefore weakly symmetric Frobenius algebras.

Morita equivalence preserves projective-freeness, so F_5 is projective-free
over A_5^e. Now apply the general fact to

    R=A_5^e,       e=h tensor h^op,       M=F_5.

It follows that F' has no projective E'^e-summand. In particular, merely
removing projective bimodule summands after the corner cannot reduce the
9688-dimensional algebra. The projective-free representative of this
fixed E'^e-stable class already has dimension 9308.

This does not exclude other shifts of that stable class, nonprojective
quotients, changes of the induction object, or different cores.

## 3. A quotient only needs exactness along the chosen resolution

The [previous quotient criterion](2026-10-09-150910-relative-bimodule-quotients-and-small-seed.md)
can be strengthened by replacing separate projectivity of the starting
bimodule F_0 with the two conditions

    F_0 tensor_E P is exact,       Hom_E(P,F_0) is exact.        (3)

Here E is selfinjective and P is the specified complete projective
resolution of a finite nonprojective module X. Form the triangular cone
module from v:X→F_0 tensor_E X and a cycle injection X→I, as in that
criterion. Suppose that this cone module is an ARC witness.

If N is an E-subbimodule of F_0 such that

    N tensor_E P,
    Hom_E(P,N),
    Hom_E(P,N tensor_E X)                                      (4)

are exact, then F_0/N and the quotient of v give a nonprojective
Gorenstein-projective ARC witness. All complete self-Ext groups of the
two cone modules agree.

Here is the argument under the weaker hypothesis. Since each term of P
is projective, tensoring 0→N→F_0→F_0/N→0 with P gives a short exact
sequence of complexes. Conditions (3) and (4) make (F_0/N) tensor P exact.
Applying Hom(P,−) gives exactness of Hom(P,F_0/N) as well. The two column
complexes of the triangular algebra are therefore totally acyclic, exactly
as in Section 1 of the previous criterion.

Exactness of (F_0/N) tensor P gives Tor_1(F_0/N,X)=0, hence

    0→N tensor X→F_0 tensor X→(F_0/N) tensor X→0.

The third condition in (4) identifies the complete cross-Hom groups.
The diagonal groups are unchanged. Naturality of composition identifies
the comparison maps for the two cones, so their complete self-Ext groups
agree. The upper component remains X, proving nonprojectivity, and total
acyclicity proves positive regular-Ext vanishing. No separate projectivity
of either starting or quotient bimodule was used.

For F' in Section 1, (3) holds for P'. Indeed its terms are supported on h,
so tensoring with F' identifies with h(F_5 tensor_(A_5) P), which is exact.
Likewise Hom_(E')(P',F') identifies with Hom_(A_5)(P,F_5 h), which is exact
because F_5 is left-projective. Thus this strengthened criterion applies
directly after the corner.

## 4. The deleted projective gives eligible nonprojective factors

Define

    J=h A_5 q       as a left E'-module,
    J_r=q A_5 h     as a right E'-module.

Both have dimension 18 and dimension vector (2,6,8,2). The resolution P
from Section 1 gives an identification of complexes

    Hom_(E')(P',J)=Hom_(A_5)(P,A_5 q).

The right side is exact because A_5 q is injective. Thus J is perpendicular
to X in every complete Ext degree. This is an all-degree argument from
the supported resolution, not an extrapolation from a finite test.

The Frobenius identification, and the Nakayama automorphism fixing h and q,
give D J isomorphic to J_r with a removable Nakayama twist. In particular

    (D J) tensor_(E') P' = D Hom_(E')(P',J)

is exact. The finite calculation below gives top J=soc J=S_m. Since X is
the distinct p-simple, Hom_(E')(X,J)=0 and (D J) tensor X=0.

For any finite projective left module Q and finite projective right module
Q_r, each of the following E'-bimodules satisfies all three conditions (4):

    J tensor_k D J,       Q tensor_k D J,       J tensor_k Q_r.  (5)

For the first two, tensoring P' is a finite vector-space tensor product
with D Hom(P',J), hence is exact. Their Hom complexes are sums of
Hom(P',J) or Hom(P',Q), and their tensor with X is zero. For the last,
Q_r tensor P' is exact by projectivity; its Hom complexes are sums of
Hom(P',J), including after tensoring with X. Finite direct sums and direct
summands of (5) retain these properties.

The first module in (5) has dimension 324. For indecomposable Q, the four
dimensions of Q tensor D J are respectively

    972, 900, 1152, 396.

The same list occurs for J tensor Q_r. These supply explicit eligible
abstract bimodules. An embedding of a sufficiently large one, or a suitable
sum, into F' remains an additional requirement. Neither an arbitrary
submodule nor an arbitrary quotient of the modules in (5) is automatically
eligible. No such large embedding is claimed here.

## 5. QPA materializes the small core and detects an obstruction for J

Python QPA over Q constructs E' directly inside the factor-swap skew algebra.
It verifies a four-vertex, thirteen-arrow presentation with 508 border
relations. The relation list is not asserted to be minimal. Its Cartan matrix
in order ee+,ee−,m,p is

    [[20,12,16,6],
     [12,20,16,2],
     [16,16,24,8],
     [ 6, 2, 8,6]].

The right projective dimensions are (54,50,64,22); their socles are their
corresponding simples. The program also constructs all arrow matrices of
J_r and checks

    dimvec J_r=(2,6,8,2),       top J_r=soc J_r=S_m,
    J_r is not projective,
    dim Ext_(E')^n(J_r,J_r)=(0,0,1,0,0,0),       1≤n≤6.

The nonzero degree-three group excludes J_r itself as an ARC witness.
Duality gives the same finite self-Ext dimensions for J. This failure does
not affect the perpendicular property in Section 4, which concerns maps
from X rather than self-extensions of J.

The [computation manifest](../../../results/auslander-reiten-counterexample/factor-swap-core-corner.md)
contains the exact scope, versions, command and local output hash. The
certificate includes every relation, the corner embedding, and the module's
arrow matrices. It does not materialize F', the 9688-dimensional triangular
algebra, or its 110-dimensional ARC witness.

## Canonical implications

The dimension-below-5000 goal remains active and unresolved. Ordinary
projective cancellation is now excluded after the factor-swap corner as
well as before it. The strengthened quotient criterion applies to F', and
Section 4 supplies a concrete nonprojective perpendicular module for testing
eligible subbimodules. Existence of an eligible N of dimension at least 4689
is still open. The standing ARC and Tachikawa dimension claims do not change.
