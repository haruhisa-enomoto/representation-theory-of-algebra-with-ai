# The Loewy-three anchor exposes its source in the third injective kernel

Date: 2026-10-15T09:02:52+09:00
Agent: assistant (pi)
Status: proved/agent; not independently audited or owner-checked.
Scope: the specified dimension28 regular-row input with a nonzero right
a_0b-action. Its LEFT regular injective dimension is infinite. Its RIGHT
regular dimension is not classified here; this is not a two-sided exclusion.

## 1. The actual algebra and the remaining orientation

Use the construction and notation of
[the coupled-retraction note](2026-10-15-085104-coupled-positive-coordinates-remove-the-reverse-source-lift-exception.md).
Over any field take the right B=S/(a_1b)-module N=U_3 with

    p,s at vertex0; q at vertex1;
    pa_0=q, qb=s, pa_1=0,
    Φp=p+s, Φq=q, Φs=s,
    n=s, u_0=0, u_1=q.

The ordinary crossed context A has dimension28. The displayed GF(5)
probe is one instance. The submodule V=span(q,s) does not split from N,
so the preceding theorem does not apply directly.

This note gives the actual splitting

    bar N is a direct summand of Ω_A³I_1,
    I_1=D(Ae_1),       pd bar N=pd I_1=id(_A A)=∞.        (1)

The other side id(A_A) remains unresolved. A counterexample from this
particular input would therefore have to use A^op as the finite-left-side
orientation. Infinite left regular dimension alone does not exclude it
from the GSC goal.

As before, Q_i=e_iA, P_i=f_iA, and c_0,c_1,d,g,τ are the lower arrows
and forward bridges. Put c=a_0b, t=a_1b, C_i=c_i d, and write v(z),w(z)
for the negative copies of z∈N. In particular

    c_1v(p)=w(p)+w(s), c_1v(q)=w(q), c_1v(s)=w(s),
    dx=v(s), xa_0=0, xa_1=w(q), gx=t, xg=C_1.

One can use v(p) as the sole independent negative quiver generator:
v(q)=v(p)a_0, v(s)=v(p)a_0b, and w(z)=c_0v(z).
All unspecified generator actions in the tables below are zero.

## 2. The source N has infinite projective dimension

The actual map g:P_0→Q_0 is injective on the lower ordinary S-part,
sends x to t, and kills exactly w(N). Its cokernel is the upper e_0B.
Hence

    0→bar N→P_0 --g--> Q_0→bar(e_0B)→0,
    Ω²bar(e_0B)=bar N.                                 (2)

Also the a_1-line in e_0B gives the exact sequence

    0→S_1→bar(e_0B)→bar U_3→0.                         (3)

If bar N=bar U_3 had finite pd, (2) would make bar(e_0B) perfect,
and (3) would make S_1 perfect. This contradicts the uniform upper-simple
obstruction in claim123. Therefore pd bar N=∞.

## 3. The first two injective kernels

The minimal cover P_0→I_1 has kernel H with basis h=w(s), C_0,C_1,
F=c_1-c_0. Its nonzero actions are

    C_0x=C_1x=h,       Fd=C_1-C_0,       Fv(p)=h.

This is the four-dimensional kernel already retained in the preceding
note. The minimal cover P_0⊕P_1→H sends its generators to C_0,F.
Its kernel K has the following basis, written in those two projectives:

    at e_0:
      r=(-x,v(p)), P=(w(p),0), s_0=(w(s),0), s_1=(0,v(s));
    at e_1:
      z_0=(w(q),0), z_1=(0,v(q));
    at f_0:
      L_i=(C_i,0), i=0,1;
    at f_1:
      y_i=(c_i,0), i=0,1.

The nonzero actions are exactly

    ra_0=z_1, ra_1=-z_0, rg=-L_1, Pa_0=z_0,
    z_i b=s_i,
    y_i d=L_i,
    y_0v(p)=P, y_1v(p)=P+s_0,
    L_i x=s_0.                                         (4)

These vectors are independent and in the cover kernel. Their vector
(4,2,2,2) is the difference of the cover vector and that of H, so they
form the entire kernel. Formula (4) also shows that its top consists
of r at e_0 and y_0,y_1 at f_1. Thus its minimal cover is

    Q_0⊕P_1⊕P_1 → K,       generators ↦ r,y_0,y_1.     (5)

## 4. The third kernel and the split source

In the coordinates of (5), let R be its kernel. A full basis is

    at e_0:
      α=(t,v(s),0), β=(0,v(s),-v(s)),
      γ=(0,-v(p)-v(s),v(p));
    at e_1:
      u=(a_1,v(q),0), v=(0,v(q),-v(q));
    at f_0:
      l=(g,0,d), d_0=(cg,0,0), d_1=(tg,0,0);
    at f_1:
      η_i=(a_iτ,0,0), i=0,1.

Direct application of (4) proves that these lie in the kernel. They
are independent and have vector (3,2,3,2), equal to the cover vector
minus (4,2,2,2). Thus there are no omitted coordinates. Their nonzero
actions are

    γa_0=-v, ub=α, vb=β,
    αg=d_1, uτ=η_1,
    lc_i=η_i, η_i d=d_i,
    lx=α-β.                                            (6)

For example, lx=(t,0,v(s))=α-β, and the v(p)-actions of both η_i
vanish because the forward bridges kill K. Formula (6) retains the
primitive x-action, which would prevent the naive projection that
kills u and α.

Define ρ:R→bar U_3 by

    γ↦p,       u↦-q, v↦-q,       α↦-s, β↦-s,

and kill all lower coordinates. The a_0,b-actions in (6) agree with
those of U_3. The only nonzero incoming x-action maps to
ρ(α-β)=0. The bridge and negative-generator actions are also respected.
Thus ρ is A-linear.

Its section is

    p↦γ,       q↦-v,       s↦-β.

Equation (6) checks every arrow, and the composite with ρ is the
identity. Therefore bar U_3 splits from R=Ω³I_1. Together with Section 2
this proves (1), in every characteristic. In particular the dimension
vector of R agreeing with Q_0 is NOT evidence that R is projective:
the explicit splitting proves that it is not.

## 5. Evidence scope and next test

This proof uses the displayed bases, covers and split maps, not bounded
resolution nontermination or a profile-based isomorphism. The initial
exact GF(5) probe used qpa-rust0.2.1 and returned

    right injectives:    [None,None,1,2] through five;
    opposite injectives: [2,2,None,None] through five.

The first unresolved list is now explained structurally by (1). The
second remains only a prefix; no opposite regular infinity or finite
bound follows from it. The script is loewy_three_anchor.py in this
thread's 2026-10-15-independent-regular-lifts scratch directory. No data/
files or durable computational certificate were produced.

## Canonical implications

Record the left regular infinity of this particular Loewy-three input
and its explicit source splitting. The unknown orientation is now the
RIGHT regular dimension of A, equivalently the left regular dimension
of A^op. Keep all four goal tasks pending: no qualifying finite regular
side is established, and no GSC counterexample is proved.
