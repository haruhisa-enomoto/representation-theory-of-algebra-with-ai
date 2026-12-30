# Projective negative columns force a semisimple corner

Date: 2026-10-13T23:30:13+09:00
Agent: assistant (pi)
Status: proved/agent; not independently audited or owner-checked.

## 1. The obstruction

Let E be a finite-dimensional dg algebra concentrated in degrees -1,0,
with split basic degree-zero algebra and radical differential image.
Put B=H^0(E), K=H^(-1)(E). Let e be a primitive degree-zero idempotent,
and suppose that, as an ACTUAL B-bimodule,

    K ≅ B e ⊗_k N                                     (1)

for a finite right B-module N. If N e≠0 and DE is right-perfect, then

    dim_k N e = 1,       eBe ≅ k.                      (2)

In particular, a nonsemisimple ordinary corner eBe excludes right-dual
perfection in (1), for arbitrary nonformal extension data. This is not
merely an Euler-space test and does not assume that E is formal.

## 2. The actual base-change triangle

The dg quotient E→B has kernel (E^(-1)→d(E^(-1))). Inclusion of K in
degree -1 gives a quasi-isomorphism from K[1] to this kernel, as an
E-bimodule. The actions on K factor through B: the crossed identity
annihilates K by differential boundaries, and products of negative
coefficients are zero. Thus there is an actual bimodule triangle

    K[1] → E → B → K[2].                               (3)

Take the right injective dg summand F=D(Ee), and assume it is perfect.
Then

    X=F⊗_E^L B ∈ perf(B),

so X has bounded finite-dimensional cohomology. Tensoring (3) with F and
using derived associativity, followed by the left-projective description
(1), gives

    (X e⊗_k N)[1] → F → X → (X e⊗_k N)[2].             (4)

This triangle retains the actual connecting map; no vanishing or formality
is imposed on it. Its first term follows from

    F⊗_E^L K ≅ X⊗_B^L K ≅ X e⊗_k N.

## 3. Extremal degrees and the corner action

Set n=dim N e>0 and a=dim eBe>0. Restrict (4) to e. With Z=Xe one
obtains, first as a triangle of vector-space complexes,

    Z^n[1] → F e → Z → Z^n[2].                         (5)

Here Fe has cohomology D(eBe) in degree zero and D(eKe) in degree one,
of dimensions a and an. In particular Z is nonzero.

Let g and t be the least and greatest degrees of H(Z). Since Z is
bounded, the top of (5) forces t≤1: if t>1, its nonzero H^t(Z) has
neither a nonzero H^t(Fe) mapping onto it nor a possible H^(t+2)(Z)^n
to map into. At the bottom, if g<1, the nonzero H^g(Z)^n in degree g-1
of Z^n[1] has no incoming H^(g-2)(Z) and maps into H^(g-1)(Fe)=0.
This is impossible. Thus

    H(Z) is concentrated in degree 1.

The cohomology sequence of (5) now gives

    dim H^1(Z)=an,       a=n·dim H^1(Z)=an².

Hence n=1.

There is also a module constraint, not just a dimension equality. The
actual degree-zero map of (4), restricted to e, gives an isomorphism of
right eBe-modules

    H^1(Xe)⊗_k N e ≅ D(eBe).                           (6)

The right corner action on the tensor in (6) is the action on N e, not an
invented diagonal action involving Xe. Since N e is one-dimensional and
eBe is split local, its radical acts by zero. Equation (6) makes D(eBe)
semisimple. Dualizing, the left regular eBe-module is semisimple; hence
eBe=k. This proves (2), already from perfection of D(Ee).

The argument does not apply when N e=0, or when K is only left-projective
without the specific bimodule factorization (1). Those cases are not
excluded by this statement.

## 4. Application to a non-Gorenstein-corner construction

An attempted replacement for the bounded-quotient-dual models used

    S=k(0 --a_0,a_1--> 1 --b--> 0)/(ba_0,ba_1),
    B=S/(a_1b),       c=a_0b,
    N=e_0B⊕L_0,       K=B e_0⊗_k N.

Here dim S=7, gl.dim S=2, dim B=6, dim N=5 and dim K=15.
Adjoin a primitive x∈M_00 to K, set h(x)=a_1b, h(K)=0, and define

    b x=0,
    x a_i=λ_i (c⊗a_1),       i=0,1.                    (7)

The tensor-product actions on K are retained. The coefficient c⊗a_1 is
annihilated by left b and right b. Consequently the arrow actions on x
commute, h is bimodule-linear, and the Peiffer comparisons are zero.
This gives an actual 16-dimensional crossed M and an ordinary context

    A=[[S,S],[M,S]],       dim A=37.                    (8)

The kernel has sincere right socle, since e_0B has socle at both vertices;
its left socle is supported only at 0. The opposite sincere-socle theorem
excludes the left dual already by the dimensions dim B=6 and dim K=15,
so id(A_A)=∞. The dg Euler matrix is

    [ -4 -2 ]
    [ -2 -1 ],

whose row and column spaces agree. The primitive local corners are not
Gorenstein: their cohomology dimensions in degrees 0,-1 are (2,6) and
(1,2), respectively, so the local dual-shift condition cannot hold.

Nevertheless (2) excludes the intended finite side immediately: N e_0
has dimension three, and e_0Be_0=k[c]/(c²) is nonsemisimple. The finite-base
conversion gives id(_A A)=∞. Thus (8) has two infinite regular dimensions
for every field and λ. It is not an unresolved candidate.

The four GF(2) parameter inputs were probed at bound 6 using qpa-rust
0.2.1 and each returned [None,None,1,2] for the four right injectives.
The script `non_gorenstein_corners.py` and its JSON-lines output remain
under `.research-scratch/gorenstein-symmetry-counterexample/2026-10-13-active-bar-tail/`.
These prefixes are not the infinity proof and are not durable certificates.
No data/ files were produced.

## 5. Scope over the same base

More generally, keep this S and B, and take ANY crossed extension with
image h(M)=k a_1b and kernel B e_0⊗N. If N e_0≠0, the intended finite
right dual is impossible, independently of the extension coordinates,
by e_0Be_0≠k. This closes the projective-left-column replacement, not just
the displayed 37-dimensional member. With a sincere right socle of N,
the opposite dual is excluded as well: the negative left socle is supported
only at 0, whereas D(B) has sincere left socle, so the forced identification
from the opposite sincere-socle theorem cannot occur.

## Canonical implications

Merely changing both primitive local corners to non-Gorenstein ones is not
sufficient. A projective negative column of the form (1) still exposes the
actual corner dual through (4), and the module action in (6) rules out a
finite side over a nonsemisimple corner. A new attempt must change this
factorization, not just enlarge N or its corner dimensions. Nonprojective
left coefficients with coupled actions, genuinely multicolumn coefficients,
and higher-amplitude dg mechanisms remain possible. No ordinary GSC
counterexample has been obtained.
