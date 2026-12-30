# Tensor defects, the path carrier, and the corrected ordinary kernel

Date: 2026-10-25T00:44:05+09:00
Agent: /root/graded_realization
Recorded by: /root
Constructing attribution: /root/graded_realization.
Contributing construction: /root selected the proper-image correspondence
and proposed adjoining its actual path carrier. The source and operator
inputs are the constructing-agent notes cited below. Status: proved/agent
under the stated hypotheses, not independently audited or owner-checked.
No computation is used in this symbolic construction.

This note replaces the insufficient vector-space rank argument by actual
tensor maps and a complete ordinary kernel. Adjoining the carrier repairs
a precisely calculated Hom defect. The new kernel still depends on the
coefficient embedding; no termination is inferred from that repair.

## 1. Source and notation

Let T be a finite-dimensional augmented k-algebra, I=ker epsilon. Let
x,y in I generate T as a unital algebra, with x nonzero. Let u,v in T
satisfy xu=xv=0. Use the associative source R with directed arrows
a,b:0→1 and a',c,d:1→2, coefficient ideal Jc²=0, coefficient positions
T except Jc20=I, and actions

```text
left b=L_x, c=L_u, d=L_v;       right b=0,c=R_x,d=R_y;
a,a' are identity transports;  bc=z02(1),bd=z02(y).
```

The directed quotient has bc=bd=0. Assume the specified bimodule and
cocycle construction, as in the preceding source notes. Set

```text
J1=(T,T,T),       X=(I,T,T),
U=(I tensor_k P0)⊕P1,       K=ker(U→X),
Y=P0/aP1,       Z=(0,k,k;a'=1,c=d=0).
```

Thus 0→Z→Y→S0→0 is exact. The strict left T action on U gives a
vertexwise left-T splitting of 0→K→U→X→0. For a right T-module A
write K_A=A tensor_T K, and similarly U_A,X_A. The ordinary coefficient
module A is not an R-module until one of these constructions is applied.

The general strict pushout gives

```text
U_A ≅ P0^(rank m_A) ⊕ Y^(dim ker m_A)
                       ⊕ P1^(dim coker m_A),
m_A:A tensor_T I→A,        a tensor i↦ai.       (1)
```

Here ker m_A=Tor_1^T(A,k_epsilon). This is an actual R-module
decomposition, with choices of vector-space complements, proved in
`2026-10-24-235531-nonprojective-augmentation-tor-and-the-actual-coefficient-pushout.md`.
The general evaluation-intertwiner theorem is supplied by
`2026-10-24-235531-evaluation-operators-are-controlled-by-a-split-coefficient-inclusion.md`.

The T6 proper-image correspondence that motivates the present work is
`2026-10-25-001427-independent-left-actions-remove-the-simple-summand-and-give-a-stable-coefficient-quotient.md`.
The arguments below do not require its special endomorphism phi.

## 2. Actual coordinates of every K_A

Put V_A=A tensor_T I. There are coefficient rows A tensor_k J1,
two copies B(V_A),B'(V_A) at vertices one and two, and terminal
copies C(A),D(A) at vertex two. These are a direct vector-space
decomposition of K_A. The coefficient rows have their usual right
R action. The remaining products are

```text
B_z a'=B'_z,
B_z c=m_A(z) tensor 1,
B_z d=m_A(z) tensor y,
B_z z1j(t)=m_A(z) tensor xt,
B'_z z2j(t)=m_A(z) tensor xt,
C_a z2j(t)=a tensor ut-ax tensor t,
D_a z2j(t)=a tensor vt-ay tensor t.             (2)
```

The outputs in (2) lie in the indicated coefficient row. Other directed
terminal products vanish. These coordinates come by tensoring the
strict-source vectors B_i=i tensor b,
C(r)=delta(r) tensor ac-rx tensor aa'+epsilon(r)c and the analogous
D(r). The coefficient rows are a split left-T submodule before
tensoring; no unproved injectivity is hidden in this description.

The a map at vertex zero and the a' map at vertex one of K_A are
injective. Every element of ker m_A gives an actual Z submodule via
B_z,B'_z. A choice of complement to ker m_A gives an R-retraction,
since all its c,d and coefficient products are zero. Therefore

```text
K_A ≅ K(A;AI) ⊕ Z^(dim Tor_1(A,k_epsilon)),      (3)
```

where K(A;W), for a subspace W of A, is the module with coefficient
rows A tensor J1, terminal copies C(A),D(A), and B,B' indexed by W,
with m_A in (2) replaced by the inclusion W→A. The instances below
have W a right T-submodule. Formula (3) is an actual, generally
noncanonical, R-direct sum.

## 3. Higher tensor homology has a fixed R-module carrier

For every r≥1 the actual R-modules in tensor homology are

```text
Tor_r^T(A,U)=Tor_r^T(A,I) tensor_k Y,
Tor_r^T(A,X)=Tor_r^T(A,I) tensor_k S0,
Tor_r^T(A,K)=Tor_r^T(A,I) tensor_k Z.           (4)
```

For U, use the strict pushout
0→I tensor P1→(I tensor P0)⊕(T tensor P1)→U→0.
It splits as a left T sequence using a vector-space complement to
aP1 in P0. The positive Tor map is the injection induced by a, so
its cokernel is the displayed Y tensor. For X, only its vertex-zero
I contributes positive Tor. The induced map from U to X is the
top map Y→S0. The left-T-split source sequence then identifies its
kernel with Z, proving the final equality of R-modules in (4).

Thus the nonzero Tor is not discarded. It is concentrated in a fixed
ordinary path module Z. Equivalently, Tor_r(A,I)=Tor_(r+1)(A,k_epsilon)
for r≥1 by the augmentation sequence.

## 4. Tensoring one actual coefficient extension

Take an exact sequence of right T-modules

```text
0→D --i→ N --p→ J→0.                           (5)
```

Define the vector space

```text
V=ker(D tensor_T I→N tensor_T I).
```

The diagrams for multiplication m show V⊂ker m_D. The coordinate
description (2) gives the exact R-module sequence

```text
0→V tensor_k Z→K_D→K_N→K_J→0.                 (6)
```

The first map places V in the B,B' coordinates. Every other coordinate
is tensored from a free left T module, so no other kernel appears.
In particular V tensor Z is an actual direct summand of K_D, by the
same projection as in (3). Put

```text
A0=K_D/(V tensor Z)=ker(K_N→K_J).              (7)
```

Even though K_N→K_J is an ordinary epimorphism, applying a relative
Hom functor need not preserve that epimorphism. Its exact defect is
computed next.

## 5. The full Hom defect and the Z correction

Fix any finite coefficient family C_i and the balanced generator

```text
G=R_inflated ⊕ direct sum_i E_(C_i) ⊕ Z,
H=Hom_B(G,-),
B=R⋉Hom_T(X,K),       E_C=U_C(first)⊕U_C(second).
```

The same statements hold if the final Z is temporarily omitted.
Every target K_A in this section is inflated. A map E_C→K_A factors
through X_C(first)⊕U_C(second).

At vertex one, a B-coordinate in a Jc-annihilated image must belong
to ker m_A: multiplying it by z1j(1) gives m_A(z) tensor x, and
x is nonzero. The surjectivity of a' on X_C then excludes independent
C,D terminal images. Consequently the actual first-component maps are

```text
Hom_R(X_C,K_A)
 = Hom_T(C,A tensor_k T)
   ⊕ Hom_T(C,k_epsilon) tensor_k ker m_A.       (8)
```

The first right T action is on the T factor, not on the vector-space
index A. The first part of (8) lifts along K_N→K_J by any k-linear
section N→J used on the coefficient-row index; this is an R-linear
row lift and does not assert a tensor-balanced section of p.
The second part lifts exactly on the image of
Tor_1(N,k_epsilon)→Tor_1(J,k_epsilon).

For the second source component U_C, the projective summands in (1)
lift through the ordinary epimorphism. Hom_R(Y,K_A)=0 because a is
injective on K_A at vertex zero. Thus no further defect arises.
Old R-projective sources lift. Retained Z sources have the same two
types as (8): coefficient-row maps lift, and their B-coordinate
defect is the same Tor cokernel.

Set

```text
A = coker[Tor_1(N,k_epsilon)→Tor_1(J,k_epsilon)].                 (9)
```

Choose representatives sigma:A→ker m_J. Inserting sigma in the
B,B' coordinates gives actual maps A tensor Z→K_J. The map

```text
q:K_N ⊕ (A tensor_k Z)→K_J,
q(k,z)=(p tensor K)k+sigma(z)                 (10)
```

is onto on Hom from EVERY summand of G, by the preceding calculation.
It therefore gives an exact sequence

```text
0→H(L)→H(K_N)⊕H(Z)^(dim A)→H(K_J)→0,
L=ker q.                                      (11)
```

The source H(K_N) is not asserted projective. Thus (11) is a full
source-surjective step with an explicitly known correction; it is
not yet a projective resolution. The retained H(Z) summands are
projective.

## 6. The complete corrected kernel

Choose a basis a of A and lift sigma(a) from J tensor I to a vector
tilde_sigma(a) in N tensor I. Its multiplication lies in D; denote
this element by d_a. Its class modulo DI is exactly the connecting
map from (9) into D/DI. In particular these classes are independent,
and the augmentation long exact sequence gives

```text
DI+span{d_a}=D∩NI.                             (12)
```

Let L_Z=ker(P1→Z), with coefficient row J1 and terminal generators
c,d. Its products are c z2j(t)=ut and d z2j(t)=vt. It is isomorphic
to the radical-P0 kernel K0 through the explicit row identification
in the source notes. The lift of sigma(a):Z→K_J to P1→K_N sends
e1 to B_(tilde_sigma(a)). Its restriction to L_Z lands in A0 and is
the actual map

```text
F_a:L_Z→A0,
j↦d_a tensor xj,
c↦d_a tensor 1,
d↦d_a tensor y.                               (13)
```

The relation checks use xu=xv=0; all outputs in (13) lie in coefficient
rows. Thus L has the complete pushout presentation

```text
L=(A0⊕P1^(dim A))/im{(F(z),z):z in L_Z^(dim A)}.                (14)
```

For signs, the map from the numerator to the kernel of (10) is
(a0,p0)↦(a0-beta(p0),pi(p0)), where beta is the chosen P1 lift and
pi:P1→Z is its top path quotient. This kills exactly the displayed
positive graph. Hence (14) proves, without a dimension argument,
the exact sequence 0→A0→L→Z^(dim A)→0.

There is also a useful full coordinate reduction. In A0, the B-index
space is (D tensor I)/V. Each newly attached P1 adds a B generator
whose coefficient product is d_a. Thus the combined B map is

```text
((D tensor I)/V)⊕k^A → D,
(z,(lambda_a))↦m_D(z)+sum lambda_a d_a.         (15)
```

Its image is D∩NI by (12). Since the d_a are independent modulo DI,
its kernel is precisely (ker m_D)/V. Splitting that kernel as a
vector space splits actual Z modules by (2). Therefore

```text
L ≅ K(D;D∩NI) ⊕ Z^(dim ker m_D-dim V).         (16)
```

This is an actual R-module isomorphism, with a choice of complement
in (15). The nonprojective part depends on the embedding D⊂N. It
cannot be replaced automatically by K_D, whose B-index image is DI.

## 7. Minimal coefficient covers lead to a full-row kernel

If N→J in (5) is a minimal projective cover over the coefficient
algebra, then D⊂N rad(T)⊂NI: every augmentation kills rad(T).
Thus (16) becomes, modulo retained Z summands, K(D;D), including
for nonlocal T. More generally the same conclusion applies to any
coefficient epimorphism whose kernel satisfies D⊂NI.

There is an exact ordinary interpretation of this module. Put
R(A)=(A,A,A), with a,a' identities, b=0,c=R_x,d=R_y and Jc acting
zero. The ordinary projective cover

```text
A tensor_k P0→R(A),       a tensor e0↦a
```

has kernel K(A;A). Indeed its coefficient rows are A tensor J0,
its B,B' coordinates are indexed by all of A, and its terminal
relations are a tensor ac-ax tensor aa' and a tensor ad-ay tensor aa'.
Their products are exactly (2). Thus

```text
K(A;A)=ker[A tensor_k P0→A tensor_T J1].         (17)
```

The fixed T–R bimodule K(T;T) is left-T free. Consequently A↦K(A;A)
is an exact tensor functor, unlike A↦K_A in general. At A=T there is
also the actual inclusion and quotient

```text
0→K→K(T;T)→Z→0,                               (18)
```

obtained by enlarging the B-index I to T. The quotient has only the
one-dimensional B,B' path, because all products of the new generator
land in the retained coefficient rows.

Equations (11), (16), and (17) are the precise next-step information
after adjoining the Tor carrier. They identify which coefficient
connecting map changes the ordinary kernel, and when that kernel
is a full-row projective-cover kernel. They do not show that the
full-row relative approximation is exact, that H(K_N) has finite
projective dimension, or that iterations terminate. Those are the
remaining obligations for a coefficient algebra of finite global
dimension as well as for the original T6 source.

## Canonical implications

This supplies the stated stage or boundary in the encoded balanced
construction. The eleven-simple outputs have determinant minus one. The original
nilpotent-action version is now excluded by a new-vertex loop; the
idempotent-action repair has open global dimension. Finite global dimension of a coefficient
input is not finite global dimension of that output. Symbolic arguments
remain proved/agent, unaudited and not owner-checked.

Source provenance: frozen scratch SHA256 `3c8027ed0b029f7c2e2766bfe6ed983b3653cd1a8811aca59c8ee64a2dc7547f` before date, link, and
record normalization.
