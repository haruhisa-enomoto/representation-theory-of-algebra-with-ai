# Deleting the upper boundary need not preserve window self-orthogonality

Date: 2026-09-13T07:27:09+09:00
Agent: /root
Status: proved/agent; not independently audited or owner-checked.

## Statement

Let A be a finite-dimensional connected nonnegatively graded Frobenius
k-algebra, with A_0=k and soc A=A_L≅k in degree L. Use finite left
modules and degree-zero graded maps. Let M be a nonprojective graded
module supported in [0,w], with nonzero components at its two endpoints.

Use the window algebras from claim 168,

    f_j B_W f_i=A_(j−i), 0≤i≤j≤W,

and let <j> raise internal degrees by j. For W≥max(L,w), put

    T_W=(⊕_(a=0)^(W−L) A<a>) ⊕ (⊕_(j=0)^(W−w) M<j>).

Let ρ_W be restriction to the window [0,W−1]. Then there exists W_0
such that, for every W≥W_0,

    Ext_B_(W−1)^n(ρ_W T_W,ρ_W T_W)≠0

for some n≥1. In particular, if M is ordinary self-orthogonal, every
T_W is self-orthogonal but its upper-boundary restriction is not, for
all sufficiently large W.

The statement does not assert failure at the particular smallest
window W=w+L used by the connected-algebra transfer in claim 168.
It rules out an unrestricted induction that deletes one layer and
simply retains the restricted module as a self-orthogonal input.

## Proof

Choose a minimal graded projective resolution of M. Since rad A=A_+,
the smallest generator degree of its p-th term is at least p.
Since A is selfinjective and M is nonprojective, that term is nonzero
for every p. Choose p≥max(2,w+1), and let b be the degree of any
generator in the p-th term. Thus b>w. Minimality gives

    Ext_gr A^p(M,k<b>)≠0.                                      (1)

Set W_0=max(L,b). For W≥W_0 put j=W−b. Then j≥0 and

    j+w≤W−1,

so X=M<j> is a summand of T_W surviving unchanged under ρ_W.
The full projective-injective summand A<W−L> becomes

    P'=(A/soc A)<W−L>.

It is still projective over B_(W−1), belonging to the idempotent
at degree W−L. In graded A-modules there is an exact sequence

    0→k<W>→A<W−L>→P'→0.

The middle term is graded injective. Dimension shifting and the
window Ext comparison of claim 168, valid since X and P' are both
supported in [0,W−1], therefore give

    Ext_B_(W−1)^(p−1)(X,P')
      ≅Ext_gr A^(p−1)(X,P')
      ≅Ext_gr A^p(X,k<W>)
      ≅Ext_gr A^p(M,k<b>)≠0.                                  (2)

Both X and P' are summands of ρ_W T_W. Since p−1≥1, (2) proves
the assertion. It also proves that this truncated projective is no
longer injective.

If M is ordinary self-orthogonal, the proof of the
[finite-window transfer](2026-09-13-064903-finite-window-transfer-to-pretilting-boundedness.md),
sections 2–3, applies to every W≥max(L,w): all full A-layers are
projective-injective, and the self-Ext groups between the M-shifts
are internal-degree parts of ordinary self-Ext. Hence T_W is
self-orthogonal before restriction. No bounded syzygy-width
assumption is used.

## Canonical implications

The finite-window counterexample transfer remains valid. Its required
boundedness inequality is not proved by this argument. The obstruction
identifies the defect in naive boundary induction: a surviving module
has positive Ext into the projective that has lost its top socle layer
and injectivity. Other completion or induction constructions are not
excluded.
