# Universal extensions and the trace-quotient syzygy

Date: 2026-09-14T00:25:04+09:00
Agent: /root
Status: proved/agent; a finite-approximation construction and its obstruction

Let A be finite-dimensional over any field, W=DA, and assume
Ext_A^{>0}(W,A)=0. Put L_i=Omega_A^i W using minimal projective
resolutions, Q=A/tr_(Aop)(W,A), and B=A/rad A. Write

    V_s=stable Hom_A(W,L_s)  for s>=1,
    F=Thick_mod A(proj A union inj A).

The projective-stable endomorphism ring of each L_i, i>=1,
is Q^op. Endomorphism rings use ordinary composition, and Ext
in its first argument is a right module over that ring by
pullback. Thus right Q^op-modules below can equivalently be
viewed as left Q-modules.

The test is whether finite universal extensions can produce
the finite approximation required by Claim 8. They can remove
individual Ext degrees, but the next correction has a precisely
identified lower-degree defect over Q.

## 1. The first universal extension

For every finite M, choose a k-basis of Ext_A^1(W,M), represented
by one extension

    0 -> M -> E_0 -> W^t -> 0.

The connecting map Hom_A(W,W^t)->Ext_A^1(W,M) is onto: the
coordinate identities recover the chosen basis classes.
Since W is injective, Ext_A^{>0}(W,W)=0. The long exact
sequence therefore gives

    Ext_A^1(W,E_0)=0,
    Ext_A^r(W,E_0) ~= Ext_A^r(W,M) for every r>=2.             (1)

The cokernel belongs to F and every module here is finite.
Equation (1) is exact control, not all-degree vanishing. Repeating
this operation after the first group is zero does not remove
the higher groups.

## 2. A minimal correction in degree i+1

Fix i>=1 and a finite M satisfying

    Ext_A^r(W,M)=0 for 1<=r<=i.

Set Z=Ext_A^(i+1)(W,M), a finite right Q^op-module. There is an
exact sequence

    0 -> M -> E -> U -> 0,        U in add(L_i),               (2)

whose effect is

    Ext_A^r(W,E) ~= Ext_A^r(W,U)       for 1<=r<i,
    Ext_A^i(W,E) ~= Omega_(Q^op) Z,
    Ext_A^(i+1)(W,E)=0,
    Ext_A^r(W,E) ~= Ext_A^r(W,M)       for r>i+1.              (3)

Here Omega_(Q^op) means the kernel of a minimal projective
cover in right Q^op-modules. In particular the correction
preserves vanishing in degree i exactly when Z is projective
over Q^op. For U a summand of L_i^a, the groups in the first
line of (3) are corresponding summands of V_(i-r)^a. Their
vanishing is not part of the Tachikawa hypothesis.

To construct (2), set S_i=End_A(L_i) and let J_i be its ideal
of maps through projectives. The following inherited facts
are used with their proved/agent status:

- L_i has no projective summand and S_i/J_i=Q^op.
- Each L_i is self-orthogonal.
- For every finite N and r>0,
  Ext_A^r(W,N)=stable Hom_A(L_r,N), naturally in N.

The first assertion, including the no-projective-summand proof,
is in the [mixed-extension note](2026-09-13-211504-mixed-extensions-and-persistent-transition-classes.md),
section 1, using homological-implications:99. The last assertion
is the dimension-shifting comparison in
[Claim 8's proof](2026-09-14-000405-the-complete-resolution-of-the-semisimple-module.md),
section 1. For self-orthogonality, shift the first argument to
obtain Ext_A^r(L_i,L_i)=Ext_A^(r+i)(W,L_i), then shift the
second argument through its projective resolution using the
Tachikawa hypothesis; the result is Ext_A^r(W,W)=0.

Since L_i has no projective summand, J_i lies in rad S_i.
For example, if f in J_i and 1-f were noninvertible, Fitting
decomposition would give a nonzero invariant direct summand on
which f is invertible. That summand's identity would factor
through a projective, a contradiction. The same argument applies
to gf for every g in S_i, which is the radical criterion.
Thus J_i is nilpotent, and idempotents lift from S_i/J_i.
It follows that every finite projective right Q^op-module is
of the form stable Hom_A(L_i,U) for some U in add(L_i).

Identify Z with Ext_A^1(L_i,M) by dimension shifting. The
pullback action factors through S_i/J_i, since pulling an
extension back along a projective-factor map gives zero.
Choose its projective cover

    p: stable Hom_A(L_i,U) -> Z.

Additive Yoneda on add(L_i) realizes p by a class in
Ext_A^1(U,M): compose p with the quotient of ordinary Hom,
then use the usual evaluation description of an additive
contravariant functor on add(L_i). Let (2) represent this class.
Its connecting map

    Ext_A^i(W,U) -> Ext_A^(i+1)(W,M)

is exactly p under the natural stable-Hom comparisons. Also
Ext_A^r(W,U)=0 for r>i, by target dimension shifting to W.
The long exact sequence of (2), together with the assumed
vanishing for M, now gives all four lines of (3). For r<i,
cancellation of common stable syzygies gives the description
in terms of V_(i-r). This proves the construction and its
boundary compatibility.

## 3. The first two corrections of the semisimple module

Apply section 1 to M=B=A/rad A, obtaining B->E_0. Then apply
section 2 with i=1 and M=E_0, obtaining E_0->E_1. The composite
is a monomorphism B->E_1 whose finite cokernel belongs to F:
it is an extension of W^t by U in add(L_1), and L_1 belongs
to F. The middle term satisfies

    Ext_A^1(W,E_1)
        ~= Omega_(Q^op) Ext_A^2(W,B),
    Ext_A^2(W,E_1)=0,
    Ext_A^r(W,E_1) ~= Ext_A^r(W,B) for r>=3.                  (4)

Thus after arranging the desired finite cokernel, preservation
of the first vanishing at the second correction is equivalent
to projectivity of Ext_A^2(W,B) over Q^op. That projectivity
has not been established. Even if it holds, (4) retains the
higher tail. This is a conditional boundary calculation, not
an actual Tachikawa example in which the first group reappears.

In a hypothetical counterexample, the minimal projective
resolution of W is infinite and every term is nonzero.
Applying Hom_A(-,B) makes every differential zero, so
Ext_A^r(W,B)!=0 for every r>0. Consequently the finite
construction (4) cannot already be a Gorenstein-injective
approximation: its Ext tail against W remains nonzero.
The point is not a new existence claim for counterexamples,
but the exact behavior this construction would have on one.

## Canonical implications

This records why replacing all-degree control of the middle
term in Claim 8 by a finite first-Ext correction does not close
the argument. At the next step the obstruction is a projective
syzygy over the canonical trace quotient, and in higher steps
the stable-map groups V_s can also reappear in lower degrees.
Neither their vanishing nor termination of the corrections
has been established. The construction does not change the
universal target or resolve it. No computation engine, data
files, manuscript edits, or new literature inputs were involved.
