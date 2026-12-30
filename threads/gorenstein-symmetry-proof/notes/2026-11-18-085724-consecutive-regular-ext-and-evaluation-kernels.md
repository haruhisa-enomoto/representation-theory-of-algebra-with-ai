# Opposite-side tests on consecutive regular Ext groups

Date: 2026-11-18T08:57:24+09:00
Agent: Codex /root
Status: proved/agent, without independent audit or owner check.

Let A be a finite-dimensional algebra over an arbitrary field k with
id(_A A)=2. For a finite right module N, write

    E_j = Ext^j_right-A(N,A),       K_j = ker(E_j → E_j**).

Here E_j is a left module by multiplication on the target. A star
denotes the ordinary regular dual on the appropriate side. A module
is torsionless if it embeds in a finite projective module, equivalently
if its evaluation into its regular bidual is injective. Write D for
k-duality, V=Ext²_right-A(DA,A), and Q=V ⊗_A DA with its usual two
actions. For j≥2 there are natural isomorphisms of left modules

    E_j** ≅ Hom_left-A(Q,E_(j+1)) ≅ Hom_left-A(Q,K_(j+1)).     (1)

Thus if E_j and E_(j+1) are torsionless, E_j=0. More precisely,

    dim E_j ≤ dim K_j + (dim Q) dim K_(j+1).                    (2)

All dimensions are over k. For j≥3, every direct summand of E_j of
finite left Gorenstein-projective dimension is Gorenstein-projective.

## The finite injective resolution controls the opposite Ext groups

More generally, let n=id(_A A) be finite, with n≥2. Take a
resolution of N by finite right projectives P_j and put
C^j=Hom_right-A(P_j,A), in degrees j≥0. Take a left injective
resolution A→I^• in degrees 0 through n. In total degree t use the
terms Hom_left-A(C^j,I^p) with p−j=t. There are at most n+1 terms
on any diagonal.
Computing first in p gives Hom_left-A(C^j,A) in
degree p=0 by projectivity of C^j. The remaining differential is
the original projective resolution under termwise evaluation, up to
the signs of totalization. Thus the total cohomology is N in degree
zero and vanishes elsewhere. Computing first in j, injectivity of
I^p gives the spectral sequence

    E₂^(p,−j) = Ext^p_left-A(E_j,A)  ⇒  H^(p−j)(Tot).

Both filtrations converge because each diagonal is finite and the p-range
is fixed. For j≥1 the term at (0,−j) has no incoming differential
and its limit is zero. Its r-th differential goes to a subquotient
of Ext^r_left-A(E_(j+r−1),A), for 2≤r≤n. Its dimension on page two
is the sum of the ranks of these outgoing differentials. Together
with the injection E_j/K_j→E_j** this gives

    dim E_j ≤ dim K_j + (dim A) Σ_(r=2)^n dim Ext^r_left-A(E_(j+r−1),A).    (4)

Indeed dim E_j**≤(dim A) dim E_j*. In particular E_j=0 if it is
torsionless and E_(j+r−1) is an (n−r+1)-st left syzygy for each
2≤r≤n. Dimension shifting gives the required vanishing in degree
n+1. Here an m-th syzygy can be taken in any resolution by finite
projectives. For N=A/J³ a single such interval with j at or above
the threshold of claim 80 forces id(A_A)=n. For N=A/J² the
right side of (4) tends to infinity in a counterexample over any field.

Now specialize to n=2. The only possible differential
after E₂ goes from (0,−j) to (2,−j−1). For j≥2 both terms have
negative total degree. There are no incoming differentials at the
source and no outgoing ones at the target. The middle column has no
higher differential at all. It follows that

    Ext¹_left-A(E_j,A)=0,                                      j≥2,
    Hom_left-A(E_j,A) ≅ Ext²_left-A(E_(j+1),A),                j≥2.   (3)

These maps respect the right action from the regular target by
naturality. One can choose comparison lifts for right multiplications
on the left injective resolution. They induce the usual action on E₂
independently of the lifts.

By [claim 76](../CLAIMS.md#76-top-ext-grade-two-projectivity-and-canonical-defects),
the right regular dual of Ext²_left-A(H,A) is Hom_left-A(Q,H).
This gives the first isomorphism in (1). The same claim gives
Hom_left-A(Q,A)=0. Since E_(j+1)** embeds in a finite free module,
every map Q→E_(j+1) factors uniquely through K_(j+1). This proves
(1). Apply (1) to the image of the evaluation of E_j to obtain (2).

## Summands of finite Gorenstein-projective dimension

Fix j≥3 and a direct summand H of E_j. By (3), Ext¹_left-A(H,A)=0
and Z=Ext²_left-A(H,A) is a direct summand of E_(j−1)*. In particular
the right module Z is torsionless.

Suppose H has finite Gorenstein-projective dimension. Then its
second syzygy L is Gorenstein-projective. Indeed positive regular
Ext of L vanishes by dimension shifting. One can shorten any finite
resolution ending in a Gorenstein-projective syzygy down to L. At
each step, if 0→G→P→W→0 has P projective, G Gorenstein-projective
and Ext¹(W,A)=0, then W is Gorenstein-projective. Push out G→P
along a complete-resolution step G→P' with Gorenstein-projective
cokernel G'. The resulting extension of G' by P splits, as does
the extension of W by P'. Thus W is a summand of P⊕G'.

In a presentation 0→L→P_1→P_0→H→0, write u:L→P_1 for the
inclusion. Dimension shifting gives Z=coker(P_1*→L*) and hence
Z*=ker(u**). The evaluation of L is an isomorphism by
Gorenstein-projectivity, so u** is injective and Z*=0. Since Z
is torsionless, Z=0. Now all positive regular Ext of H vanishes,
and the same shortening argument shows that H is Gorenstein-projective.
In particular every non-torsionless indecomposable summand of E_j
has infinite left Gorenstein-projective dimension.

## Application to the regular module

Let J=rad A and suppose id(A_A) is infinite. Take N=A/J².
By [the radical-quotient test](2026-11-18-084145-the-third-socle-layer-and-regular-ext.md),
dim E_j tends to infinity. Hence dim K_j + dim K_(j+1) tends to
infinity by (2), over every field. With N=A/J³, the same proof gives
divergence over any algebraic extension of a finite field. Over an
arbitrary field the test still gives E_j≠0 in every sufficiently
high degree for this N. Thus every sufficiently high consecutive
pair contains a non-torsionless indecomposable left summand of
infinite Gorenstein-projective dimension.

In particular, two consecutive torsionless groups for N=A/J³ force
symmetry whenever the first degree satisfies both j≥2 and the
threshold in claim 80. A bounded sum of consecutive evaluation-kernel
dimensions along any unbounded sequence of degrees for N=A/J² also
forces symmetry. The assumption on the left injective dimension
controls the bidual in (1). It leaves its evaluation kernel
uncontrolled for a general algebra.

## Canonical implications

Claim 81 records the syzygy test for all finite n≥2 and the
consecutive-degree identities and growth obstruction at n=2.
