# The vertex-one cyclic comparison and its joint degree obstruction

Date: 2026-10-25T03:47:59+09:00
Agent: `/root/field_reductions`.
Coauthor inputs: `/root` selected the vertex-one cyclic source and the
joint comparison; `/root/geometric_orientation` constructs its source
and Cartan border; `/root/graded_realization` supplies the parallel
single-c cyclic comparison and the underlying degree argument.
Status: `proved/agent` over Q, not independently audited or owner-checked.
This note constructs the changed relative comparison and the explicit
joint lifts. It does not transfer the old annihilator reduction to the
new sources.

## 1. Source and the newly visible second coordinate

Keep the identity-domain source

    D=A_C=A/kz_2,       K=B_b,
    B=R semidirect Hom_k(D,K),
    E=U(first)+D(second),       (u,d)theta=(theta(d),0),
    G0=R+Z+S2+E,       n=m+1,       m>0.

The actual attached-row approximation and its coupled annihilator
kernel are constructed in
[A-APPROXIMATION-AND-DEGREE-OBSTRUCTION.md](2026-10-25-032359-the-identity-domain-construction-has-incompatible-projective-dimension-bounds.md).
Write

    Theta:E^n->A,
    C=ker Theta,
    C_A=ker[U^n->A].

As an ordinary R-module, C=C_A+D^n, with the evaluation products
from the j-th D coordinate landing in the copy of K inside the
j-th U coordinate. Thus ann_M C=C_A. The old G0 sources all map
into C_A, but the new cyclic sources need not do so.

For any nonzero vector v in D_i, let

    N(v)=P_i+K,
    (p,k)theta=(0,theta(vp)).                            (1)

Equivalently N(v)=e_iB/(ann_k(v) tensor K), where ann_k(v) is
the hyperplane of functionals on D_i vanishing on v. Consequently

    N(v)M=K,       N(v)/N(v)M=P_i.                       (2)

Every N(v)->inflated Y map therefore factors through P_i. On the
other hand, maps into E have the actual description

    Hom_B(N(v),E)=U_i + k v.                             (3)

Indeed a map e_iB->E is determined by (u,d) in E_i, and descends
exactly when theta(d)=0 for every theta with theta(v)=0. Since
all linear maps D_i->K are available and K is nonzero, this is
equivalent to d being a scalar multiple of v. The corresponding
nonzero-operator map is

    t_v:N(v)->E,       (p,k)->(k,vp).                    (4)

The K in (4) is included in U. Equations (3)--(4) are also the
sourcewise description of a map into C: its second coordinate
in every E copy is a scalar multiple of v. The remaining part
is annihilator-valued.

## 2. The vertex-one source and its full comparison

Take v=f in D_1 and denote N(v) by N1. Its ordinary map

    pi_f:P1->D,       e1->f

sends a' to f at vertex two, c to fx=0, and d to fy=z=0 in
the cut module D. It kills the coefficient ideal. Hence its exact
kernel is

    C_f=J1+kc+kd=J_(1-f)+A.                             (5)

The source and basicness proof is the companion
[CYCLIC-DOMAIN-CUTS-AND-EXACT-MULTI-BORDER.md](2026-10-25-034759-cyclic-domain-cuts-have-an-exact-incidence-corrected-cartan-factor.md).
In this note set G1=G0+N1 and H=Hom_B(G1,-).

Define an actual B-map

    J_f:C_A+N1^n->C,
    (a,(p_j,k_j)_j)->(a+(i_K k_j)_j,(fp_j)_j).           (6)

It is generally not a module epimorphism: its second image is
the path submodule (fR)^n, rather than the whole D^n. It is,
however, full on add(G1). The old sources map into C_A. For an
N1 source, subtract the appropriate scalar multiples of (4) in
the n coordinates; the remaining map lands in C_A by (3).
These are actual lifts through (6).

The literal kernel of (6) is inflated and isomorphic to

    (C_f+K)^n.                                          (7)

The embedding is

    ((ell_j,k_j)_j)
       -> (-(i_K k_j)_j, (ell_j,k_j)_j).                 (8)

Here f ell_j=0 by definition. Thus the N1 action on every
(ell_j,k_j) in (8) is zero, which proves the asserted inflated
structure, not just the underlying ordinary kernel. Applying H
to the full comparison gives the exact sequence

    0 -> H(C_f+K)^n -> H(C_A)+H(N1)^n -> H(C) -> 0.      (9)

## 3. The unchanged full presentations and their consequences

The old minimal approximation Theta:E^n->A remains full for G1:
every new source map to inflated A factors through the ordinary
projective P1 and hence through the old approximation. Right
minimality is a property of Theta itself and is unchanged. Thus

    0 -> H(C) -> H(E)^n -> H(A) -> 0                    (10)

is still a projective-cover sequence. Its kernel is nonzero,
since C contains K^n and H detects it at the old projectives.
In particular H(A) is not projective.

Every full ordinary presentation of an inflated target used in
the prior proof also stays full: new source maps factor through
P1, and that ordinary projective lifts through the presentation.
In particular the following supplied full maps and literal
kernel summands remain valid:

    P1^2 -> R0:       kernel C_f,
    P1^2+S2 -> K:     kernel C_f,
    U_X+Z+S2^d -> X: kernel contains R0,
    P_W -> U:        kernel X+J_(1-f)+S2^(m-1).           (11)

The second line is the graph-kernel construction in
[FULL-BB-COVER-AND-ATTACHED-ROW-KERNEL.md](2026-10-25-032359-the-current-first-action-kernel-has-a-full-attached-row-cover.md).
The old coupled extension is likewise H-exact:

    0 -> H(R0)+H(Ytilde) -> H(C_A) -> H(U)^m -> 0,
    pd H(Ytilde)<=1.                                    (12)

For completeness, fullness of the right map in (12) on N1 follows
by factoring N1->U through P1 and lifting P1 through P_W->U;
the explicit graph lift in the prior construction then lifts
that map to C_A. Fullness of the ordinary P2^m cover of Ytilde
is preserved by the same ordinary-projective lifting argument.

Suppose now that End_B(G1) had finite global dimension, and put

    a=pd H(A),       r=pd H(R0),       u=pd H(U).

Equation (10) gives a>=1 and pd H(C)=a-1. Since C_f contains A,
the first two presentations in (11) give

    r>=a+1>=2,
    pd H(C_f)=r-1,
    pd H(K)=r.                                         (13)

The other two presentations in (11) imply

    pd H(X)>=r+1,       u>=r+2.                         (14)

The possible nonminimality of those presentations causes no
change in (14), because their displayed nonprojective kernel
summands already have the stated positive projective dimensions.

The left term of (12) has projective dimension r, while its right
term has projective dimension u>=r+2. The long exact Ext sequence
therefore gives

    pd H(C_A)=u.                                        (15)

But the left term of (9) has projective dimension r by (13), its
right term has dimension a-1<=r-2, and H(N1) is projective.
The middle-term inequality applied to (9) gives

    pd H(C_A)<=max(r,a-1)=r,                            (16)

contradicting (14)--(15). The single N1 adjunction consequently
has infinite global dimension. The proof accounts for its
nonzero second-coordinate maps; it does not replace H(C) by
H(C_A).

## 4. Joint Nc and N1, and a finite cyclic family

Let Nc=N(c), with c the attached terminal head in D_2. The
companion source constructs

    C_c=ker[P2 --c-->D]=J_(1-f)+S2_z.                   (17)

The single-Nc comparison has the same formula as (6), with c
in place of f, and literal inflated kernel (C_c+K)^n. Its
construction and degree argument are the parallel work of
`/root/graded_realization`, frozen in
[CYCLIC-DOMAIN-COMPARISON-AND-C-RETURN.md](2026-10-25-034759-cyclic-domain-cuts-have-full-comparisons-with-explicit-action-kernels.md);
the joint lifts below are additional.

There is an explicit B-map

    b_f:N1->Nc,
    (p,k)->(J21(f)p,k).                                 (18)

Its compatibility follows from c J21(f)=f. Composing (18)
with the canonical Nc->C map gives exactly the canonical
N1->C map. Thus the single-Nc comparison remains full after
adjoining N1. Its literal kernel does not change.

More generally retain Nc and any finite collection N(v_j),
where every v_j is a nonzero vector of cR at some vertex i_j.
Choose an actual element p_j in e2 R e_(i_j) with c p_j=v_j.
Then

    b_j:N(v_j)->Nc,       (p,k)->(p_jp,k)                (19)

is B-linear. Every second-coordinate component of a map
N(v_j)->C is a scalar multiple of v_j by (3), so it lifts through
(19). The remaining part factors the C_A summand. Therefore
the Nc comparison is full for the entire enlarged generator:

    0 -> H(C_c+K)^n -> H(C_A)+H(Nc)^n -> H(C) -> 0.      (20)

All ordinary full presentations and (12) remain full because
(2) holds for every additional source. Minimality of Theta
is unchanged. Under finite global dimension, (13)--(15) still
apply. Equation (17) gives pd H(C_c)<=r-1, since J_(1-f) is
a summand of C_f and S2 is retained. Hence the left term of
(20) has projective dimension r, again forcing (16). This
proves infinite global dimension for every such finite cyclic
enlargement containing Nc, including the actual negative-unit
joint source G0+Nc+N1.

This last conclusion does not assume that an arbitrary list of
the N(v_j) is basic; repeated or isomorphic summands do not affect
the exact comparison argument. It makes no assertion about
cyclic vectors outside cR, for which the lift (19) is unavailable.

## Provenance

Promoted by /root from the frozen constructing-agent return. Original SHA256: `837ceccb34a156ad1accbba37a1ccfb901e9b0aed96fe1018f920ed4807c5d7a`. No independent mathematical audit was performed.
