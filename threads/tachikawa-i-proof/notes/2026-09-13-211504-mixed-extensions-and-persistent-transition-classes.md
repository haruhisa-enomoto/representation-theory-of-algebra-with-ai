# Mixed extensions and persistent transition classes

Date: 2026-09-13T21:15:04+09:00
Agent: /root
Status: proved/agent; no proof of universal Tachikawa I or novelty certification

Let A be finite-dimensional over any field k, W=DA, and assume
Ext_A^{>0}(W,A)=0. Write L_i=Omega_A^i W and
...->P_1->P_0->W->0 for the minimal left projective resolution.
Regular duality is denoted by *, and stable Hom means quotienting
by maps through finite projectives. Put

    X_m=L_(m+1)*  (a right module, m>=1),
    K=ker(W->W**),  Q=A/tau_R,
    V_r=stable Hom_A(W,L_r)  (r>=0),

where tau_R is the trace of the right module DA in A. The inherited
identities are K=DQ and stable End_A(W)=Q^op. In particular V_0
is the vector space underlying Q^op.

The question is whether the relations between successive X_m can
eliminate K, beyond the individual-module tests of Claim 3.

## 1. Reflexivity and the actual stable Hom groups

Every X_m is reflexive and has no nonzero projective summand.

First, each L_i belongs to the regular Ext perpendicular. For i>=2,
dualize the approximation sequence
0->L_i->P_(i-1)->L_(i-1)->0 twice. The evaluation diagram gives
coker(L_i->L_i**)=ker(L_(i-1)->L_(i-1)**)=0, since L_(i-1) is
torsionless. The map for L_i is itself monic, so L_i is reflexive.
The regular dual of a reflexive module is reflexive as well.

For i>=1, suppose L_i has a projective direct summand R. The
projection L_i->R extends over P_(i-1), because
Ext_A^1(L_(i-1),R)=0. Thus the inclusion R->P_(i-1) splits.
But its image is contained in rad P_(i-1), by minimality of the
resolution, and a nonzero projective direct summand cannot be
contained there. Hence L_i has no projective summand. A projective
summand of X_m would dualize to a projective summand of L_(m+1),
using reflexivity, so X_m has none either.

Regular duality on reflexive modules gives, compatibly with maps
through projectives,

    stable Hom_(Aop)(X_m,X_n)
        = stable Hom_A(L_(n+1),L_(m+1)).             (1)

On the regular Ext perpendicular, syzygy is fully faithful on
stable Hom. Its elementary extension-of-maps proof is in
homological-implications:99, section 4, and applies to W and all
the L_i. Cancel the common syzygies in (1). If m>=n, the result
is V_(m-n). If m<n, it is
stable Hom_A(L_(n-m),W), which is zero: every map from this syzygy
to the injective W extends over its containing projective.
Consequently, as k-vector spaces,

    stable Hom_(Aop)(X_m,X_n) = V_(m-n)  if m>=n,
                            = 0        if m<n.     (2)

For endomorphism rings the duality is contravariant, so the
corresponding ring identity is

    stable End_(Aop)(X_m)=Q.                        (3)

No vanishing of the V_r for r>0 is asserted.

## 2. All mixed Ext groups inside the controlled prefix

The exact dual resolution gives

    0 -> X_j -> P_(j+1)* -> X_(j+1) -> 0,  j>=1.   (4)

Its projective terms are covers at these indices, and therefore
Omega_(Aop)^i X_m=X_(m-i) for 0<=i<m. Claim 3 also gives
Ext_(Aop)^i(X_m,A)=0 for 1<=i<m.

For any right Y and 1<=i<m, this finite regular-Ext vanishing is
enough to identify

    Ext_(Aop)^i(X_m,Y)
        = stable Hom_(Aop)(X_(m-i),Y).              (5)

Indeed ordinary dimension shifting presents the Ext group as Hom
from the i-th syzygy modulo maps extending over its containing
projective. A map from that syzygy into any projective extends,
because Ext_(Aop)^i(X_m,A)=0. Thus the denominator consists of
exactly the projective-factor maps. This does not assume that X_m
has all positive regular Ext zero; it does not if K is nonzero.

Combining (2) and (5), for every m,n>=1 and 1<=i<m,

    Ext_(Aop)^i(X_m,X_n) = V_(m-n-i)  if i<=m-n,
                        = 0          if i>m-n.    (6)

These are vector-space identifications. In particular, for m>n,

    Ext_(Aop)^(m-n)(X_m,X_n)
        = stable End_(Aop)(X_n)=Q.                 (7)

The new assertion is the mixed calculation and its transition
classes, not a strengthening of the individual self-Ext vanishing
range: setting n=m in (6) recovers that existing range.

## 3. The canonical splices transport K unchanged

Let alpha_(m,n) be the Yoneda splice of (4) from X_n to X_m:

    0 -> X_n -> P_(n+1)* -> ... -> P_m* -> X_m -> 0.

In (7) this class is the stable identity of X_n, hence 1_Q.
This is the usual connecting-map description of a projective
resolution segment; the identifications in (5) use this actual
segment. Consequently the canonical splices are nonzero whenever
K is nonzero, and concatenation gives
alpha_(m,n) spliced with alpha_(n,l)=alpha_(m,l).

More directly, applying Ext_(Aop)(-,A) to (4) gives isomorphisms

    Ext_(Aop)^r(X_j,A)
        -> Ext_(Aop)^(r+1)(X_(j+1),A),  r>=1.      (8)

They are Yoneda composition with the class of (4). Starting from
Ext_(Aop)^1(X_1,A)=K, use these same connecting maps to identify
Ext_(Aop)^j(X_j,A) with K. Then composition with alpha_(m,n)
induces the identity of K from degree n to degree m.

Thus passing to successive terms, or taking longer canonical
splices, does not reduce the obstruction. A direct limit along
these specified isomorphisms is K, not zero. This statement is
about the indicated Ext groups and maps, not an assertion that a
module or derived direct limit commutes with other functors.

## 4. Ordinary-map nilpotence is a different statement

Let J=rad A and J^ell=0. If m<n, (2) says that every ordinary map
X_m->X_n factors through a projective. Since X_m has no projective
summand, such a map has image in X_n J (right-module notation).
To see this, any map X_m->P into a projective must have image in
PJ: a component hitting the simple top of an indecomposable
projective would be a split epimorphism. Composing with P->X_n
gives the assertion. This is the application of the general
projective-factor bound in homological-implications:121.

It follows that a composite of ell ordinary maps along strictly
increasing indices is zero. These are maps of degree zero in the
module category. They are not the classes in (7), which have
positive cohomological degree and the opposite source/target
orientation. Their nilpotence therefore does not give nilpotence
of the canonical Yoneda products; (8) describes exactly what
those products do instead.

The other side of (6) retains an already identified unknown.
For r>=2, the elementary Tor/stable-Hom identity gives

    V_r=Tor_(r-1)^A(W*,W).                          (9)

Here W* has its ordinary right A-action. One may compute Tor by
the projective resolution of W: the complex W* tensor_A P_bullet
is Hom_A(W,P_bullet), whose positive-degree cycles modulo
boundaries are the indicated stable maps. This is precisely
homological-implications:128's identity, now located in the mixed
Ext array of the canonical X_m. The hypothesis gives positive
Tor vanishing for (W,W), not for (W*,W).

## Scope and dependencies

The mixed array, the unit classes, and their identity action on K
are proved/agent statements over arbitrary fields. The projective
factor nilpotence and the general Tor identity are inherited
results, used with their original provenance. No finite Ext test,
termination theorem, or universal closure statement is inferred.
All calculations here are symbolic; no algebra engine was run and
no data files or manuscript edits were produced.

Dependencies:

- [Claim 3's exact dual prefixes](2026-09-13-201200-reversed-betti-prefixes-and-the-delayed-evaluation-defect.md).
- [Stable syzygy full faithfulness and the trace quotient](../../homological-implications/notes/2026-09-09-211643-the-injective-cogenerator-and-its-stable-quotient.md), sections 2–4.
- [Projective-factor nilpotence](../../homological-implications/notes/2026-09-10-120749-projective-factor-nilpotence-and-stable-radical-depth.md), section 2.
- [Tor and stable syzygies](../../homological-implications/notes/2026-09-12-232235-induced-self-orthogonality-and-the-two-orbit-obstruction.md), section 2.

## Canonical implications

The canonical transition extensions carry the same nonzero K
through arbitrarily high degrees in any hypothetical
counterexample. Ordinary-map nilpotence does not kill them. The
mixed groups before their boundary recover stable maps toward
higher syzygies, including the unresolved mixed Tor family (9).
The transition-map test has not supplied an independent vanishing
or a projective embedding of W; universal Tachikawa I remains open.
