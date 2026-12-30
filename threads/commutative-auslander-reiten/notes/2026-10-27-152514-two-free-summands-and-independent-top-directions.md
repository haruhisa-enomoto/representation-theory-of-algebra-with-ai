# Two free coefficient summands and one nonreflexive summand

Date: 2026-10-27 15:25:14 JST
Agent: /root/structural_route; recorded by /root
Status: proved/agent; not independently audited or owner-checked.
No new algebra computation is used.

## 1. Boundary and source inputs

Use the recorded Jørgensen–Şega ring B of dimension eight and its module
L=L_alpha. Write F=B^2, N=F direct_sum L, and let T=top_B L have basis
e1,e2. The existing source inputs used here are

    B_1=span(v,x,y,z),  soc B=B_2,  m_B^3=0,
    m_B^2 L=0,
    End_B(L)=k*id plus Hom_k(T,rad L),
    Hom_B(L,B)_1=span(f,h), f=(v,y), h=(x,z),
    Hom_B(L,B)_2=Hom_k(T,soc B).

In particular End_B(L) is commutative. Every map L->B has image in m_B,
and its degree-two part kills rad L. These facts are in
[the free and nonreflexive coefficient note](2026-10-27-145619-free-and-nonreflexive-coefficient-summands.md).

Take a finite free commutative B-algebra R acting on N, and restrict to
a local component containing L. The [nongraded obstruction](2026-10-27-151302-nongraded-first-mixed-coefficient-obstruction.md) of
/root/dg_realization is used without an independent audit: a possible
rigid output in the p=2,q=1 case must have

    dim_k top_R N=2,
    T contained in rad_R(N/m_B N).                     (1)

Only this remaining boundary is studied below. The residue field is k,
as established in that input. Put Q=N/m_B N=k^2 direct_sum T.
Since Q has dimension four, (1) implies rad_R Q=T exactly.

Write a radical action in coefficient blocks as

    rho(a)=[[A_a,F_a],[G_a,H_a]],       a in m_R.

On Q it consequently has the form

    rho_bar(a)=[[0,0],[g_a,0]],

where g_a:k^2->T. Thus A_a has entries in m_B, H_a has scalar part zero,
and the sum of the images of the g_a is all of T. This uses (1), not a
grading assumption on R.

## 2. Two independent top directions eliminate all L-block curvature

**Theorem.** Under (1), either every map F_a is socle-valued, or there
are a single surjective linear map g:k^2->T, a single nonzero degree-one
map F:L->B^2, and a k-linear functional lambda on m_R such that

    g_a=lambda(a)*g,
    (F_a)_1=lambda(a)*F                        for every a in m_R. (2)

In the second alternative g is an isomorphism. In particular, if the
family {g_a} contains two linearly independent maps, then all F_a are
socle-valued, and

    G_a F_b=0                                  for all a,b in m_R. (3)

Equation (3) is an equality of actual endomorphisms of L, not merely
an equality modulo maps through projectives. Thus the L block is a
strict R-action in this alternative: H_(ab)=H_a H_b.

Proof. Write the degree-one return map uniquely as

    (F_a)_1=u_a*f+w_a*h,                  u_a,w_a in k^2.

The free-to-free block of commutativity is

    [A_a,A_b]+F_a G_b-F_b G_a=0.

The commutator [A_a,A_b] has entries in m_B^2. Taking degree one therefore
gives (F_a)_1 g_b=(F_b)_1 g_a. Since v,y,x,z are four independent linear
coefficient classes, comparison of their coefficient matrices yields

    u_a tensor g_b=u_b tensor g_a,
    w_a tensor g_b=w_b tensor g_a.                    (4)

For example the v and y coefficients are respectively u_a times the
first and second rows of g_b; collecting both rows gives the first
tensor identity. The x and z coefficients give the second.

Suppose u_a is nonzero for some a. Then g_a is nonzero: otherwise (4)
would force every g_b to be zero, contrary to (1). Apply a linear
functional taking value one on u_a to the first identity. It gives
g_b=lambda(b)g_a. Substitution in both identities, using g_a nonzero,
then gives u_b=lambda(b)u_a and w_b=lambda(b)w_a. If the initially
nonzero coefficient is w_a, interchange the two identities. This
proves (2). All images of the g_b lie in im g_a, so (1) makes g_a
surjective and hence invertible in the p=2 case.

If all degree-one return maps vanish, every F_a is socle-valued.
Every B-linear G_a:B^2->L kills (soc B)^2 because m_B^2 L=0. This gives
(3). The same conclusion for general elements of R follows after
subtracting their scalar parts: the identity action has zero cross
blocks. The block multiplication formula now proves the final assertion.

The tensor argument itself works with B^p in place of B^2 whenever the
R-radical of the coefficient top is exactly T and its free-to-free
top block is zero. The p=2 assumption makes the common surjection an
isomorphism. No characteristic restriction is introduced beyond the
existing infinite-order alpha hypothesis.

## 3. Explicit commuting return maps at the remaining boundary

The theorem does not say that independent top directions are impossible.
There are exact two-sided actions with independent top directions and
nonzero return maps, but their returns have degree two and their L-block
curvature vanishes.

Let pi:B^2->L be the natural cover, with pi sending the standard basis
to e1,e2. Choose a nonzero b in soc B, and a nonscalar matrix C in M_2(k).
Let ell:L->B^2 be the B-linear map sending e_j to b times the jth standard
basis vector and killing rad L. Define

    S=[[0,ell],[pi,0]],
    T=[[0,C ell],[pi C,0]].                            (5)

Here ell pi=b*I_2 and pi ell=0. Therefore

    S^2=b*id_N,
    ST=TS=[[b*C,0],[0,0]],
    T^2=[[b*C^2,0],[0,0]].                            (6)

Every product of three of S,T is zero. Their top directions are I_2
and C, so they are independent and generate all of T, with top dimension
two. The free-to-free products in (6) can be nonzero even though every
G_a F_b is zero. This distinguishes free-block multiplication from the
specific L-block curvature ruled out in Section 2.

For instance, with C=diag(1,0), these formulas give a concrete commuting
pair in every characteristic. A truncated polynomial cover acts, but
such a cover alone is already excluded as an ARC-producing operation by
the existing relative complete-intersection result. Equations (5)–(6)
are a calibration of the compatible block data, not a new candidate.

## 4. A finite-free Frobenius realization of two independent top directions

For completeness the top-generation requirement can also be realized
over a small relative Frobenius algebra whose fiber is not a complete
intersection. Let C_5 have basis 1,s,t,u,omega and multiplication

    s^2=t^2=u^2=omega,
    st=su=tu=0,
    omega*s=omega*t=omega*u=omega^2=0.

This is a commutative local Frobenius algebra: its socle is k*omega,
and the coefficient-of-omega functional gives a nondegenerate pairing.
Its Hilbert function is (1,3,1). Its defining ideal has five independent
quadrics, so it is not a complete intersection of embedding dimension
three. Set R=B tensor_k C_5, which is finite free Frobenius of rank five
over B.

Take any nonscalar C in M_2(k) and let

    rho(s)=[[0,0],[pi,0]],
    rho(t)=[[0,0],[pi C,0]],
    rho(u)=rho(omega)=0.                               (7)

All products of the displayed actions are zero, so these are honest
R-actions. Their images on Q span T, and top_R N has dimension two.
They are two genuinely independent off-diagonal directions. Thus a
finite-free Frobenius condition by itself does not prevent the required
top behavior. This construction has zero return maps and is already
inside the closed fixed-tensor/graded branch; it is not proposed as an
ARC witness.

The module in (7) is indecomposable. Indeed let X be an R-endomorphism
and write it in the same B-block form. Commuting with rho(s) gives
F_X pi=0 and H_X pi=pi A_X. Surjectivity of pi forces F_X=0.
Since every endomorphism H_X of L has scalar top a*I_2, the second
identity gives bar(A_X)=a*I_2. Hence on the coefficient top X has the
matrix [[a*I_2,0],[g,a*I_2]]. The map X->a is a surjective algebra map
End_R(N)->k. Its kernel acts nilpotently: modulo m_B it is strictly
lower block triangular, so its square sends N into m_B N; the sixth
power sends N into m_B^3 N=0. The kernel is a nilpotent ideal, proving
that End_R(N) is local.

## Canonical implications and remaining compatibility

There are now two distinct possibilities for further engineering at
p=2,q=1.

* Nonzero L-block curvature allows only one common full-rank top
  direction. Additional algebra generators must enter through higher
  parts or diagonal blocks, rather than supplying a second independent
  map from the free tops to T.
* Two independent top directions force the L block to be a strict
  action and every return map to be socle-valued. Higher free-block
  commutators and the products F_a G_b remain and can be nonzero.

Neither alternative is excluded in full. The examples show that the
top condition and commutativity alone are compatible, including a
finite-free Frobenius realization. A useful next realization must escape
the existing graded and complete-intersection closures and specify ring
multiplication whose relations interact with these higher return maps.
Treating GF=0 as if the entire mixed module were a direct sum, or as if
all free-block products vanished, would discard the surviving data in
(6). Conversely a new independent top map cannot supply the missing
nonzero GF curvature in this minimal p=2,q=1 boundary.
