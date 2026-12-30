# A seven-dimensional left return closes the Loewy-three anchor

Date: 2026-10-15T09:37:08+09:00
Agent: assistant (pi)
Status: proved/agent; not independently audited or owner-checked.
Scope: the regular-row coefficient N=U_3 with λκθ≠0, over every field
and for every α. Both ordinary regular injective dimensions are infinite.
The zero-parameter cases and the changed coefficient in Section 7 are not
classified by this note.

## 1. Algebra, handedness and normalization

Use the regular-row construction of
[the coupled retraction](2026-10-15-085104-coupled-positive-coordinates-remove-the-reverse-source-lift-exception.md).
Thus S=k(0 --a_0,a_1-->1 --b-->0)/(ba_0,ba_1), B=S/(a_1b), and

    N=U_3: p,s at0, q at1; pa_0=q, qb=s, pa_1=0,
    Φp=λp+κs, Φq=λq, Φs=λs,
    n=θs, u_0=αq, u_1=θλq.

The ordinary algebra A=[[S,S],[M,S]] has dimension28. Its upper and lower
vertices are e_i,f_i. Use lower c_0,c_1,d, forward bridges g,τ, and the
primitive x with gx=a_1b, xg=c_1d. The negative rows are w(N),v(N), with
w(z)=c_0v(z).

Assume λκθ≠0. The following actual change of generators normalizes the
parameters to (λ,κ,θ,α)=(1,1,1,0):

    a'_0=a_0, c'_0=c_0, g'=g, τ'=τ,
    a'_1=λ^(-1)a_1, c'_1=λ^(-1)c_1,
    b'=(κ/λ)b, d'=(κ/λ)d,
    v'(p)=(κθ/λ²)v(p),
    x'=(κ/λ²)(x-αw(p)).                              (1)

All factors are units, so the old generators are recovered. For example,

    d'x'=v'(p)a'_0b',
    c'_1v'(p)=c'_0v'(p)+c'_0v'(p)a'_0b',
    x'a'_0=0, x'a'_1=c'_0v'(p)a'_0,
    g'x'=a'_1b', x'g'=c'_1d'.

The bridge, annihilator and base relations transform as well. This is an
isomorphism of the actual ordinary presentations, not a replacement of a
nonzero right a_0b-action by zero.

We henceforth use the normalized parameters. The previous
[third right injective kernel](2026-10-15-090252-the-loewy-three-anchor-exposes-its-source-in-the-third-injective-kernel.md)
already proves id(_A A)=∞. To settle the other side, ALL modules and
syzygies below are LEFT A-modules. Write

    E_i=Ae_i, F_i=Af_i, c=a_0b, t=a_1b, C_i=c_i d,
    I=D(f_0A).

It suffices to prove pd(_A I)=∞. Left multiplication by an arrow is
written on the left throughout the tables. The only independent negative
quiver generator needed is v(p); v(q)=v(p)a_0 and v(s)=v(p)a_0b.

## 2. A lower left regular module and its first three kernels

Let R have one-dimensional spaces at f_1 and f_0, with c_0,c_1 both
sending its f_1 generator to its f_0 generator. All other arrows act by
zero. This is a LEFT module on the LOWER vertices, not one of the perfect
upper right regular sources used elsewhere.

The cover F_1→R has kernel J with basis

    U_i=a_iτ at e_0, Z=τ at e_1, h=c_1-c_0 at f_0.

Its nonzero actions are

    a_i Z=U_i,       gh=U_1-U_0.                       (2)

The cover E_1⊕F_0→J sends generators to Z,h. Its kernel Y has basis

    at e_0: r=(a_0-a_1,g), C=(0,cg), T_0=(0,tg);
    at e_1: B_0=(0,bg);
    at f_0: W=(w(q),0), D_i=(0,C_i);
    at f_1: V=(v(q),0), D=(0,d).

Its nonzero generator actions are exactly

    br=B_0, a_0B_0=C, a_1B_0=T_0,
    xr=D_1-W, v(p)r=V,
    gD_0=C, gD_1=T_0,
    c_iV=W, c_iD=D_i, τD=B_0.                         (3)

Consequently E_0⊕F_1→Y, sending its generators to r,D, is its minimal
cover. The kernel Z_3 has basis

    at e_0: α=(c,-a_0τ), β=(t,-a_1τ);
    at e_1: z=(b,-τ);
    at f_0: h_3=(x+w(p),-c_1), σ=(w(s),0);
    at f_1: υ=(v(s),0).

Its nonzero actions are

    a_0z=α, a_1z=β, gh_3=β,
    xβ=σ, v(p)α=υ, dh_3=υ,
    c_0υ=c_1υ=σ.                                     (4)

For each displayed kernel, applying the specified cover map gives zero.
The vectors are independent in their indicated projective coordinates.
The tables show that the prescribed generators generate the entire target.
The respective kernel vectors are (2,1,1,0), (3,1,3,2), (2,1,2,1),
equal to domain minus target at every vertex. Thus these are entire
kernels, not just selected submodules. These checks use only unit
coefficients and work in every characteristic.

## 3. The seven-dimensional module T

The minimal cover E_1⊕F_0→Z_3 sends its generators to z,h_3. Its kernel T
has basis

    at e_0:
      ρ=(-a_1,g), ξ=(0,cg), η=(0,tg);
    at e_1:
      ζ=(0,bg);
    at f_0:
      l_0=(-w(q),C_0), l_1=(-w(q),C_1);
    at f_1:
      v=(-v(q),d).

The nonzero actions are

    bρ=ζ, a_0ζ=ξ, a_1ζ=η,
    xρ=l_1, gl_0=ξ, gl_1=η,
    c_0v=l_0, c_1v=l_1, τv=ζ.                        (5)

In particular all v(p)-actions vanish. The vectors above are a full
kernel basis, with vector (3,1,2,1). The cover in Section 2 and this one
give

    J=ΩR,       T=Ω³J=Ω⁴R.                           (6)

The identity xρ=l_1, rather than zero, is essential below.

## 4. An actual two-step return, with all primitive actions retained

The minimal cover E_0⊕F_1→T sends its generators to ρ,v. Its kernel L
has basis

    at e_0: α=(c,-a_0τ), β=(t,-a_1τ);
    at e_1: z=(b,-τ);
    at f_0: h=(x,-c_1), W=(w(p),0), S_0=(w(s),0);
    at f_1: P=(v(p),0), Q=(v(s),0).

Its nonzero actions are

    a_0z=α, a_1z=β, gh=β,
    xβ=S_0, v(p)α=Q, dh=Q,
    c_0P=W, c_1P=W+S_0, c_0Q=c_1Q=S_0.               (7)

Thus E_1⊕F_0⊕F_1→L, with generators sent to z,h,P, is its minimal
cover. Its kernel contains the following copy of T in the first two
projective coordinates:

    ρ=(-a_1,g,0), ξ=(0,cg,0), η=(0,tg,0),
    ζ=(0,bg,0),
    l_0=(-w(q),C_0,0), l_1=(-w(q),C_1,0),
    v=(-v(q),d,0).                                   (8)

The actions are precisely (5), including xρ=l_1. The kernel also
contains the four vectors

    U_i=(0,0,a_iτ), Z=(0,0,τ), j=(-w(q),0,c_1-c_0).   (9)

They have the actions (2): a_iZ=U_i and gj=U_1-U_0; every other
quiver-generator action is zero. In particular the first coordinate
-w(q) in j is retained, not discarded. These vectors give a copy of J.

The eleven vectors (8)–(9) are independent: the third coordinates
first force all coefficients of (9) to vanish, and (8) is an independent
copy of the earlier kernel basis. They lie in the cover kernel, whose
vector is (5,2,3,1), also dimension eleven. Both spans are submodules by
the displayed tables. Therefore there is an ACTUAL direct sum

    Ω²T ≅ T⊕J.                                      (10)

Projection along (9) is a retraction onto (8), and inclusion is its
section. A finite pd for nonzero T is incompatible with (10). Hence
pd T=pd J=pd R=∞.

## 5. The same return is reached from a left injective

We now connect the return to I=D(f_0A), rather than inferring regular
infinity from a nonperfect source alone.

Let λ_0 be the functional w(s)^* on f_0A, supported at e_0, and let μ_0
be C_0^*, supported at f_0. These are independent top generators of I:
the right socle of f_0A is spanned by w(s) and C_0-C_1. Its minimal
left projective cover is

    E_0⊕F_0→I,       generators ↦ λ_0,μ_0.             (11)

For transparency the nonzero images from E_0 are

    e_0↦w(s)^*, c↦w(p)^*, t↦x^*, b↦w(q)^*,
    x↦C_0^*+C_1^*, w(s)↦f_0^*,
    v(p)↦c_1^*, v(s)↦c_0^*+c_1^*.

From F_0 they are f_0↦C_0^*, C_0↦f_0^*, d↦c_0^*.
Thus (11) is surjective in every characteristic. Its kernel K has basis

    at e_0: u=(0,g), C=(0,cg), T_0=(0,tg);
    at e_1: B_0=(0,bg);
    at f_0: W=(w(p),0), H=(-w(s),C_0), D=(0,C_1);
    at f_1: V=(v(p)-v(s),d).

Its nonzero actions are

    bu=B_0, a_0B_0=C, a_1B_0=T_0, xu=D,
    gH=C, gD=T_0,
    c_0V=W+H, c_1V=W+D, τV=B_0.                      (12)

The cover E_0⊕F_1→K sends its generators to u,V. Its kernel K_2 has basis

    at e_0: α=(c,-a_0τ), β=(t,-a_1τ);
    at e_1: z=(b,-τ);
    at f_0: W'=(w(p),0), S'=(w(s),0);
    at f_1: P'=(v(p),0), Q'=(v(s),0).

The nonzero actions are

    a_0z=α, a_1z=β, xβ=S', v(p)α=Q',
    c_0P'=W', c_1P'=W'+S', c_0Q'=c_1Q'=S'.            (13)

Its minimal cover E_1⊕F_1→K_2 sends its generators to z,P'. The entire
kernel is spanned by

    (0,a_0τ), (0,a_1τ), (0,τ), (-w(q),c_1-c_0).       (14)

The actions in (14) are exactly (2). Consequently

    Ω³I≅J,       Ω⁶I≅T,       Ω⁸I≅T⊕J.              (15)

All kernel claims here follow by the same independent-coordinate and
surjectivity checks as above. In order, the vectors are (3,1,3,1),
(2,1,2,2), and (2,1,1,0). No comparison is based merely on equal vectors.
Equations (10) and (15) prove pd(_A I)=∞, hence id(A_A)=∞.
Together with the earlier right-injective proof and normalization (1),
this proves both regular infinities for every λκθ≠0 and every α.

## 6. Computation was discovery, not the infinity argument

Exact qpa-rust0.2.1 probes first found Ω³I≅ΩR over GF(5), and an actual
summand isomorphic to Ω⁴R inside Ω⁶R. Constructor checks over Q and
GF(2), GF(3), GF(5), GF(7) found an invertible composite of Hom-basis
maps in every instance. These field checks alone would not prove the
all-field assertion. The basis calculations (1)–(15) do so without
computational assumptions or omitted differentials.

Scratch logs are in 2026-10-15-independent-regular-lifts/:

- loewy-three-anchor-GF5-opposite-regular-source.jsonl;
- loewy-three-anchor-GF5-opposite-source-returns.jsonl;
- loewy-three-anchor-GF5-opposite-source-split.jsonl;
- loewy-three-anchor-GF5-opposite-small-decompositions.jsonl;
- loewy-three-anchor-opposite-return-fields.jsonl.

The bounded lists through twelve in the discovery logs are not the
infinity certificate. No data/ files or durable computational package
are needed or claimed for the symbolic proof above.

## 7. Changed coefficient after the exclusion

A genuinely changed regular-row input is now

    N=U_3⊕R_0,
    pa_0=q, qb=s, ra_0=z, all a_1-actions zero, zb=0,
    Φp=r, Φr=s, Φq=z, Φs=Φz=0,
    n=s, u_0=0, u_1=z.                               (16)

Here R_0 is the RIGHT B-module with a_0=1,a_1=b=0; it is not the
lower LEFT module R of Section 2. The endomorphism Φ has nilpotency
index three, and its action on Ne_1 is nonzero. Compatibility holds
because Φn=u_1b=0. The right a_0b-action still sends p to s, and V=e_1B
cannot split: every map N→V kills Ne_1=Na_0. Thus neither the split-V
obstruction nor normalization (1) applies.

The actual context has dimension32, from dim S=7 and dim N=5. Its
projective vectors are (3,2,3,2), (1,1,1,1), (4,2,3,2), (3,2,1,1).
The exact presentation is implemented by loewy_three_chain.py in the
same scratch directory. It retains two negative generators v(p),v(r),
with c_1v(p)=c_0v(r), c_1v(r)=c_0v(p)a_0b, dx=v(p)a_0b,
xa_0=0 and xa_1=c_0v(r)a_0.

Over GF(5), the upper right source with a_0=a_1=1 has pd2 by the actual
regular-source resolution (1-Φ is invertible). Both relevant regular
sides remain unresolved: right injective pds are [None,None,1,2] and
opposite injective pds [2,2,None,None] through eight. These are diagnostic
prefixes, not proofs of infinity. The log is
loewy-three-chain-dim32-GF5-bound8.jsonl. Neither the left nor the right
return above is transferred to this changed algebra.

## Canonical implications

Close the nonzero-λκθ U_3 family on BOTH sides, rather than leaving its
opposite orientation open. Retain the normalization and the actual
seven-dimensional return as proof evidence. Zero-parameter U_3 contexts
remain outside this result. The current changed input (16) needs a
qualifying finite regular certificate and the opposite obstruction.
No counterexample is established, and all four goal tasks remain pending.
