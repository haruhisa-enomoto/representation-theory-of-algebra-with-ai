# Quotients of the connecting bimodule and a smaller signed seed

Date: 2026-10-09T15:09:10+09:00
Agent: /root
Status: proved/agent for Sections 1–4; verified-computationally for the finite rational calculation in Section 5

The ARC dimension target below 10000 remains unresolved. The established
bound is still 28476. This note gives a sufficient criterion for deleting a
subbimodule from the connecting bimodule without losing the counterexample.
It permits quotients that need not be projective on either side. No subbimodule
large enough to improve the dimension has yet been constructed.

The note also excludes a new 51-dimensional seed: its distinguished simple
has a degree-five self-extension and degree-two regular Ext. This calculation
does not exclude other modules over that algebra.

The proofs below are constructing-agent arguments, not independently audited
or owner-checked. Mathematical modules are left modules; the finite QPA
calculation in Section 5 uses right modules.

## 1. Exactness along one complete resolution is sufficient

Let E be a finite-dimensional selfinjective algebra, let X be a finite
nonprojective E-module, and fix a complete projective resolution P of X.
Thus P is an exact complex of finite projectives with X as a specified
cycle, and Hom_E(P,E) is exact. Let F be a finite E-bimodule. Write FX for
F tensor_E X, and form

    Lambda_F = [[E,0],[F,E]].

A left Lambda_F-module is a triple (M,L,u), with u:F tensor_E M→L.
The standard projective induction functors are

    D_0(M)=(M,FM,id),       D_1(M)=(0,M).

For this particular X, assume only

    F tensor_E P is exact,              Hom_E(P,F) is exact.       (1)

Then D_0(P) and D_1(P) are totally acyclic complexes of Lambda_F-projectives.
In particular D_0(X) and D_1(X) are Gorenstein-projective. Separate
projectivity of F on both E-sides is sufficient for (1), but is not required.

Here is the verification. D_0(P) is termwise Lambda_F-projective. It is
exact componentwise by (1) and exactness of P. Its specified cycle is D_0(X):
exactness of the tensor complex implies Tor_1^E(F,Z)=0 for every cycle Z
of P, so tensoring the cycle sequences identifies their kernels correctly.
The complexes of maps to the two projective generators are

    Hom_Lambda(D_0(P),D_0(E)) = Hom_E(P,E),
    Hom_Lambda(D_0(P),D_1(E)) = 0.

Both are exact. The complex D_1(P) is always exact and termwise projective;
its corresponding two Hom complexes are

    Hom_Lambda(D_1(P),D_0(E)) = Hom_E(P,F),
    Hom_Lambda(D_1(P),D_1(E)) = Hom_E(P,E).

They are exact by (1). Testing these generators tests every finite
projective. This proves the assertion.

## 2. The comparison sequence under these weaker hypotheses

Choose an E-map v:X→FX and take a cycle injection i:X→J from P, with J
finite projective over E. Put

    Z_F=(X,(FX direct-sum J)/im(v,i),u),                         (2)

where u is the inclusion of FX followed by the quotient. Equivalently,

    0→D_1(X) --(v,i)→ D_0(X) direct-sum D_1(J) → Z_F→0.

Under (1), D_1(i) is an admissible injection of Gorenstein-projectives:
its cokernel is a cycle of the totally acyclic complex D_1(P). Adding
the component v preserves admissibility, by the pushout axiom of this
Frobenius exact category. Thus Z_F is Gorenstein-projective. It is
nonprojective: its upper component is X,
whereas the upper component of every Lambda_F-projective is E-projective.
Consequently its positive Ext against the regular algebra vanishes.

Let [a] denote suspension in the stable Gorenstein-projective category,
and define

    H^a = stableHom_E(X,X[a]),
    V_F^a = completeExt_E^a(X,FX).

Here V_F^a is computed by the degree-a cohomology of Hom_E(P,FX), with
P normalized at X. The standard complete
resolutions in Section 1 give

    stableHom_Lambda(D_jX,D_jX[a]) = H^a       (j=0,1),
    stableHom_Lambda(D_0X,D_1X[a]) = 0,
    stableHom_Lambda(D_1X,D_0X[a]) = V_F^a.                     (3)

Composition with v defines a comparison

    Delta_F^a : H^a direct-sum H^a → V_F^a,
    (a_0,a_1) ↦ a_0 v − v[a] a_1.                              (4)

In (4), the a_j are the corresponding maps between D_jX and its shift in
(3). This definition does not assume that F induces a functor on the whole
stable E-module category.

There is an exact sequence, for every integer a,

    H^a direct-sum H^a --Delta_F^a→ V_F^a
      → completeExt_Lambda^(a+1)(Z_F,Z_F)
      → H^(a+1) direct-sum H^(a+1) --Delta_F^(a+1)→ V_F^(a+1).  (5)

For a chain-level proof, lift v to a map D_1(P)→D_0(P). Its cone represents
Z_F in the stable category. In the endomorphism complex of this cone the
block Hom(D_0(P),D_1(P)) is zero termwise. The other blocks are the two
diagonal endomorphism complexes and Hom(D_1(P),D_0(P)), shifted down by
one. Their short exact sequence of complexes has connecting map the
commutator with v. Taking cohomology gives (5). Complete projective
resolutions identify these cohomology groups with (3).

Thus surjectivity of Delta_F^0 and bijectivity of Delta_F^a for all a>0
give an ARC witness (2), without assuming side projectivity of F. These
are still all-degree conditions; a finite Ext window is not sufficient.

## 3. A quotient criterion preserving an existing witness

Suppose now that F is projective separately on both E-sides and that Z_F
in (2) is the existing ARC witness. Let N be an E-subbimodule of F. Assume
the following three complexes are exact:

    N tensor_E P,
    Hom_E(P,N),
    Hom_E(P,N tensor_E X).                                     (6)

Put F'=F/N, let v' be the composite X→FX→F'X, and use the same i:X→J
in (2) to define Z_F'. Then Z_F' is a nonprojective Gorenstein-projective
ARC witness over Lambda_F'. More precisely, all complete self-Ext groups
of Z_F and Z_F' are isomorphic.

To prove this, tensor 0→N→F→F'→0 with each projective term of P. This is
a short exact sequence of complexes. The first condition in (6), and
right projectivity of F, imply exactness of F' tensor_E P. Applying
Hom_E(P,−) instead, the second condition and left projectivity of F imply
exactness of Hom_E(P,F'). Section 1 therefore applies to F'.

Exactness of F' tensor_E P implies Tor_1^E(F',X)=0, so there is a short
exact sequence

    0→N tensor_E X→FX→F'X→0.                                   (7)

The third condition in (6), applied to (7), makes

    V_F^a → V_F'^a

an isomorphism for every integer a. The maps on the two diagonal groups
H^a in (5) are identities. The comparison squares commute: one can apply
the algebra quotient Lambda_F→Lambda_F' to the standard complete
resolutions and the lifted map v. Its effects are D_0(P)→D'_0(P) and the
identity on D_1(P). This also proves naturality of the cross-group map
with both compositions in (4). Comparing (5) now gives the claimed
isomorphisms of complete self-Ext groups. Section 2 gives regular-Ext
vanishing and nonprojectivity.

Conditions (6) concern the one specified complete resolution. They do
not require N to be a projective bimodule or a bimodule direct summand.
If N tensor_E X=0, the third condition is automatic, but the first two
must still be proved. In particular an arbitrary annihilator quotient
is not licensed by this criterion.

## 4. Quantitative application and the remaining construction problem

Apply Section 3 to the original rational triangular construction with

    dim E=200,       dim F=30048.

It would give an ordinary ARC algebra of dimension

    dim Lambda_F' = 400 + dim(F/N) = 30448 − dim N.

Consequently a subbimodule satisfying (6) and dim N≥20449 would meet the
target dim Lambda_F'<10000. This is a sufficient route before applying
the optional factor-swap corner; it is not a necessary characterization
of smaller ARC counterexamples.

The earlier projective-freeness theorem does not exclude such an N,
because it only excludes projective bimodule direct summands. No N
satisfying the numerical bound and (6) has been found. This note therefore
changes the permissible reduction mechanism, not the dimension record.

## 5. The mixed-character 51-dimensional seed fails

Retain the rational seed C at q=2 and let sigma interchange the two factors
of B=C tensor C. In B skew C_2 choose

    h_a=(e tensor e)(1−sigma)/2,
    h_b=e tensor f,
    h_c=(f tensor f)(1+sigma)/2,
    h=h_a+h_b+h_c,       B_-=h(B skew C_2)h.

This differs from the 55-dimensional invariant seed by using the negative
character at ee and the positive character at ff. Its Cartan matrix is

    [[10,8,1],
     [ 8,12,4],
     [ 1,4,3]],

so dim B_-=51. Its Gabriel quiver has three vertices and seven arrows.
The finite presentation certificate contains 94 relations; no minimality
of that relation list is asserted.

Python QPA over Q computes the minimal resolution of the right h_c-simple
S through degree five. Writing P_a,P_b,P_c for its projectives, the terms
are

    P_c, P_b, P_a+P_b, P_a+2P_b, P_a+5P_b, P_a+10P_b+P_c.

Minimality and simplicity therefore give

    dim Ext^i_(B_-)(S,S) = (1,0,0,0,0,1),    0≤i≤5.

The first two regular-Ext rows, against P_a,P_b,P_c respectively, are

    Ext^1: (0,0,0),       Ext^2: (0,1,1).

Thus this simple neither supplies the required exceptional seed nor is
itself an ARC witness. The obstruction holds over Q, not merely a finite
specialization. The
[computation manifest](../../../results/auslander-reiten-counterexample/mixed-character-seed.md)
records the construction, generator, certificate, versions and exact scope.

## Canonical implications

The best established ARC dimension remains 28476. The target below 10000
is still active and unresolved. The signed corner in Section 5 joins the
55- and 44-dimensional failed direct seed replacements. Sections 1–3 give
a new sufficient criterion for reducing the connecting bimodule by a
quotient; finding a sufficiently large subbimodule satisfying its three
all-degree exactness conditions is open.
