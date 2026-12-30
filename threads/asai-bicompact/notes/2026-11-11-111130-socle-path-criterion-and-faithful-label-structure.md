# A two-simple criterion along a socle path, and the shape of the faithful-label case

Date: 2026-11-11T11:11:30+09:00
Agent: Claude Fable 5.2
Status: proved/agent; not independently audited or owner-checked

Conventions and inputs are those of the
[faithful-label note](../../brick-semibrick-bicompact/notes/2026-11-11-101731-least-counterexamples-have-a-faithful-label.md):
A is finite-dimensional over an algebraically closed field and basic,
modules are right modules, (T,F) is bicompact with heart H=F[1]*T, and
lambda(X) = length_H(tX) + length_H((X/tX)[1]) for a module X. The
function lambda is subadditive on short exact sequences, and H is a length
category exactly when lambda is finite on all modules.

This note supports the faithful-label route. It does not settle Asai.

## 1. A socle path tests functorial finiteness on two simple modules

A *socle path* is a nonzero p in e_a A e_b with (rad A)p = 0 = p(rad A).
Then kp is a minimal two-sided ideal, Xp is a semisimple submodule of X of
type E_b, and X/X^p is semisimple of type E_a, where X^p={x : xp=0}.

**Proposition 1.** Let p be a socle path from a to b and suppose the
restricted pair over A/kp is functorially finite. Then T is functorially
finite if and only if lambda(E_a) and lambda(E_b) are finite.

Proof. One direction is trivial. Assume both are finite. Every module X is
an extension of X/Xp by Xp, both killed by p, so it suffices that every
simple object of the heart H_p of A/kp has finite length in H. A canonical
label killed by p has length one. Any other simple object in the torsion
part is a relative T-simple V/K with V a lower label, Vp != 0 and
Vp ⊆ K (Lemma 1 of the faithful-label note). The surjection
V/Vp -> V/K is an epimorphism of H_p onto a simple object, so its kernel
K/Vp lies in T, and V/K is a quotient in H of V/Vp. The sequence
0 -> V -> V/Vp -> (Vp)[1] -> 0 is exact in H when E_b is in F, and
Vp = 0 when E_b is in T. So length(V/K) <= 1 + (dim Vp) lambda(E_b).
Dually a simple object Y[1] of H_p with Y a proper submodule of an upper
label W lies in W^p, is a subobject in H of W^p[1], and
length(W^p[1]) <= 1 + dim(W/W^p) lambda(E_a). ∎

**Corollary 2.** In a least-dimensional counterexample, for every socle
path p from a to b one has E_a in T, E_b in F, and E_a or E_b[1] has
infinite heart length.

(The memberships follow from A in F and DA in T, which hold in a least
counterexample by the faithful reduction A/ann(F), A/ann(T): pA is a
submodule of e_aA isomorphic to E_b, and E_a is a quotient of D(Ae_b).)

## 2. Tilting and cotilting objects of the heart

Assume A in F and DA in T. For Z in H,

    Hom_H(A[1],Z) = H^{-1}(Z),   Ext^1_H(A[1],Z) = H^0(Z),
    Hom_H(Z,DA) = D H^0(Z),      Ext^1_H(Z,DA) = D H^{-1}(Z),

and the higher groups vanish. So A[1] is a tilting object of H lying in
F[1], DA is a cotilting object lying in T, both with endomorphism algebra
A, and T is functorially finite if and only if A[1] has finite length
(every object of F[1] is a quotient of a sum of copies of A[1] with
kernel in F[1], and then all relative simples are finite).

**Proposition 3.** Let V be a lower label that is a faithful A-module, of
dimension d, and C_V = End_k(V)/A, the cokernel of the action map. Then
C_V lies in T, Hom_A(C_V,g) = 0 for every lower label g,
Ext^1_A(C_V,W) = W for every upper label W, and

    0 -> V^d -> C_V -> A[1] -> 0

is exact in H; it is the universal extension of A[1] by V. So T is
functorially finite if and only if C_V has finite heart length.

Proof. End_k(V) is V^d as a right module, a module in T, and A is in F,
so the triangle A -> V^d -> C_V gives the sequence. Apply Hom_A(-,g) and
Hom_A(-,W) to 0 -> A -> V^d -> C_V -> 0, using Hom(V,g) = 0 for g != V,
Hom_A(V^d,V) -> Hom_A(A,V) bijective, and Hom(V,W) = 0 = Ext^1(V,W). ∎

Dually, for a faithful upper label W of dimension d, with
C_W = End_k(W)/A, the sequence 0 -> tC_W -> A[1] -> W[1]^(d') -> 0 is
exact in H for some d' <= d, and T is functorially finite if and only if
tC_W has finite heart length.

## 2a. Necessary conditions on a boundary epimorphism

Let A -> E be a ring epimorphism of finite-dimensional algebras such that
all canonical labels are E-modules, K the class of modules killed by
- tensor_A E, and Θ_E = Tor_1^A(E,E), an E-bimodule. For an E-module Z the
base-change spectral sequence gives Tor_1^A(Z,E) = Z tensor_E Θ_E; call
this right exact endofunctor Φ. Write fZ for the torsion-free part of Z.

**Proposition 4.** Let X in K be nonzero and X = X_0, X_1, ... the tower
of Lemma 5 of the faithful-label note, with Θ_k = Tor_1^A(X_k,E). Then
fΘ_(k+1) is a nonzero quotient of Φ(fΘ_k) for every k. Hence Φ^k(fΘ_0)
has a nonzero torsion-free quotient for all k, and no tensor power of Θ_E
over E vanishes.

Proof. The Tor sequence of 0 -> fΘ_k -> X_(k+1) -> X_k -> 0 reads
Φ(fΘ_k) -> Θ_(k+1) -> Θ_k -> fΘ_k -> 0, the last map being the
projection. So the cokernel of Φ(fΘ_k) -> Θ_(k+1) is the torsion module
tΘ_k, and every torsion-free quotient of Θ_(k+1) is a quotient of the
image of Φ(fΘ_k). Lemma 5 gives fΘ_(k+1) != 0. ∎

**Corollary 5.** (a) If A -> E is injective and not surjective, then
dim E/A >= 2. (b) If the canonical labels form a semibrick with faithful
sum over a non-semisimple algebra, the Ext^1_A-quiver of the upper labels
(an arrow W -> W' when Ext^1_A(W,W') != 0) has an oriented cycle, and
dually for the lower labels.

Proof. (a) If E = A + kx, then C = E/A is a simple bimodule, simple on the
right at a vertex i and on the left at a vertex j != i (because
C tensor_A C = 0), and E_i lies in K. From E_i tensor_A E = 0 one gets r
in e_i(rad A)e_j with rx = e_i, and then every s in e_i(rad A)e_j equals
r(xs) with xs in e_jAe_j. So Ext^1_A(E_i,E_j) has dimension one,
Tor_1^A(E_i,C) is dual to it, and Tor_1^A(E_i,E) = 0, against Lemma 5.
(b) Here E is semisimple, Φ(g) is the sum of the labels g' with
multiplicity dim Ext^1_A(g,g'), and Ext^1_A(V,W) = 0 for V lower and W
upper. A nonzero torsion-free quotient of Φ^k of a sum of upper labels
needs a path of length k among upper labels. ∎

## 3. Status of the faithful-label case

A least counterexample has: A in F, DA in T; a canonical label that is a
faithful brick; for every socle path an end simple of infinite heart
length; and an infinite relative simple all of whose parents are faithful.
The cycle argument needs a second length heart in which a proper quotient
of a faithful lower label is visible as a non-simple object. Quotient
algebras do not supply one. Attempts with the hearts of A/J for ideals J
inside the two-sided socle produce only subobjects of finite colength of
the required objects, which the cycle argument cannot use. This is the
open step.
