# Quotients making the periodic endpoint projective retain infinite Tor

Date: 2026-09-10T21:40:31+09:00
Agent: /root/fresh_nakayama_route
Status: proved/agent; independently audited
Scope: the actual squaring-family algebra of HI135, finite left modules and ordinary quotient algebras
Provenance: this agent supplied the endpoint quotient, the universal quotient criterion, and the full Tor and syzygy calculations. /root/fresh_arc_route independently passed the universal quotient and all-depth Tor argument in outline. The separate endomorphism-algebra construction is treated in the linked enlargement note.

## 1. The attempted bridge and the exact negative result

Let k have characteristic different from two. The algebra A has basis
1,a,b,c,w0,w1 and products ac=ba=w0, bc=ca=w1, with all other radical
products zero. Write J=rad A. For t in k the three-dimensional module
M_t has basis e,f,g and

    ae=tf,       be=f+tg,       ce=g,       Jf=Jg=0.

Set x(t)=a-tb+t^2c. HI135 proves the actual minimal resolution

    P_i=A,
    d_i=r_(x(t^(2^(i-1)))) for i>=1,
    Omega M_t=M_(t^2).

If t has exact order 2^h, then Omega^h M_t=M_1 and M_1 is
one-periodic. All M_t have infinite projective dimension over A.

A possible finite-dimensional bridge would make M_1 projective over
a quotient algebra while transporting the preceding resolution. The
following theorem rules out that bridge for EVERY nonzero ordinary
quotient of this A.

**Theorem.** Let C=A/K be a nonzero quotient algebra. If the ordinary
base change C tensor_A M_1 is projective over C, then C is a quotient
of the three-dimensional radical-square-zero local algebra

    B=k[p,q]/(p,q)^2,

and for every primitive 2^h-th root t in k,

    Tor_i^A(C,M_t) is isomorphic to the left regular C-module
    for every i>h.                                      (1)

In particular, no such quotient preserves even eventual exactness of
the projective resolution of M_t. Every such C has little finitistic
dimension zero. Thus this operation cannot turn the squaring transient
into arbitrarily large finite projective dimensions, nor yield a finite
homological quotient preserving this family.

This is an obstruction to the specified ordinary quotient construction.
It is not a resolution of FDC, Wakamatsu, Nakayama, or another conjecture.

## 2. The endpoint ideal and every permissible quotient

Put

    I=A x(1)=span_k(a-b+c,w0,w1).

The displayed equality follows from the syzygy calculation. It is a
TWO-SIDED ideal: left multiplication preserves it, and right multiplication
of x(1) by any radical generator lies in J^2, while J^2 J=0. Hence

    M_1 is isomorphic to A/I as a left A-module.           (2)

In B=A/I one has a=b-c and J^2=0. With p=bar b, q=bar c, the basis
is 1,p,q and every product of p,q is zero. This gives the asserted
commutative presentation of B.

For a nonzero quotient C=A/K, C is local and

    C tensor_A M_1 = C/(image I).                        (3)

The image of I is contained in rad C, so (3) is nonzero and cyclic.
If it is projective, projectivity over a finite-dimensional local algebra
makes it free. Its simple top has multiplicity one, so its free rank is
one. Comparing dimensions in the epimorphism C->C/(image I) then forces
image I=0. Consequently

    C tensor_A M_1 projective  ==>  I contained in K.      (4)

Conversely I contained in K makes (3) equal to C, so (4) is an exact
criterion, not only a necessary condition. In particular all possible
quotients in the theorem factor through B. No choice of a larger
annihilator avoids this conclusion.

Every nonzero finite-dimensional local algebra has little finitistic
dimension zero on both sides. For completeness, in a finite minimal
left projective resolution with positive length, a nonzero vector from
the last nonzero radical layer of one final free summand is killed by
the radical entries of the last differential. This contradicts its
injectivity. The semisimple case is immediate. This applies to each C.

## 3. The complete Tor tail, with its actual left C action

Tensor the displayed minimal LEFT A-projective resolution of M_t by
the right A-module C. Each term becomes the left regular C-module;
the differentials are RIGHT multiplication by the images of
x(t^(2^(i-1))). These maps are left C-linear.

For i>=h+1 the parameter is 1. By (4), x(1) maps to zero in C.
Therefore every differential in degrees i>=h+1 is the zero map C->C.
For i>h both the outgoing differential d_i and the incoming differential
d_(i+1) at the i-th chain term are zero. Its homology is exactly C,
proving (1) with its full left action.

The conclusion is stronger than the failure of Tor_1 vanishing: the
derived base change has a nonzero projective homology module in EVERY
degree past h. Replacing it by its ordinary zeroth homology discards an
infinite tail. Making the endpoint ordinary-projective therefore does
not make its actual derived image perfect or concentrated in degree zero.

## 4. Exact lower Tor and ordinary syzygies for the largest quotient

Take C=B=A/I. In B,

    bar x(s)=(1-s)[p-(s+1)q].                            (5)

For i<=h, the parameter s=t^(2^(i-1)) is different from 1; thus d_i
is nonzero right multiplication by a radical element. It has rank one,
image a line in rad B, and kernel rad B, of dimension two. For i>=h+1
the map is zero. Consecutive nonzero images lie in the common kernel.
It follows that

    dim_k Tor_i^A(B,M_t) = 1,       1<=i<h,
                          2,       i=h,
                          3,       i>h.                 (6)

As B-modules the first line consists of copies of its simple S, the
second is S^2, and the last is the regular module B. At h=1 the first
range is empty; Tor_1=S^2 and all later groups equal B.

The ordinary base change Y_t=B tensor_A M_t is two-dimensional because
t!=1. Indeed I M_t is the line k(f-g), since x(1)e=(t-1)(f-g), so on
the basis bar e,v=bar f=bar g one has

    p bar e=(1+t)v,       q bar e=v,       (rad B)v=0.

Its projective cover B->Y_t has kernel the line
k[p-(1+t)q], which is S. Since Omega_B S=S^2, its entire minimal
syzygy sequence is

    Omega_B^n Y_t = S^(2^(n-1)),       n>=1.              (7)

Thus Y_t has infinite projective dimension. The underived quotient
does not preserve the squaring recursion: its resolution immediately
enters the exponentially growing semisimple sequence (7), while the
lost derived information is the nonzero Tor tail (6).

## 5. Exact scope and next decision

HI135 already supplied the finite Auslander bounds, and HI107/78
already close the finite-replicate semi-Gorenstein-projective and fixed
symmetric-host routes. Those results are not counted again. This note
tests a distinct ordinary quotient that makes the periodic endpoint
projective, and proves that EVERY quotient with that endpoint property
has the same unavoidable infinite Tor tail.

The general finite-pd comparison guards in HI92 do not by themselves
identify which endpoint quotients can occur. Criterion (4) and the
regular homology tail (1) are the concrete additional calculation here.
The result does not rule out a genuinely different finite-dimensional
construction, and says nothing about the separate endomorphism-algebra
construction. An additional attack must retain and control the actual derived
tail or use a different construction; truncating it is not a transport
of the ordinary module or its exact resolution.

The proof uses the displayed resolution and quotient maps; no numerical computation is required.

## Independent review

The [audit record](2026-09-10-214031-endomorphism-quotient-and-delooping-proof-audits.md) preserves the independent checks, their authors, and the corrected coefficient in the injective-generator proof. The evidence status is proved/agent; publication novelty and owner verification have not been certified.
