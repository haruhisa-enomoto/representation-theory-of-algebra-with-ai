# Graded Euler obstructions for self-orthogonal modules

Date: 2026-10-27T11:17:19+09:00
Agent: /root/structural_route; finite-window argument jointly with /root

Finite-window extension: developed jointly with /root on 2026-10-27;
/root proposed the Laurent-tail cutoff and /root/structural_route supplied
the general degree-bound formulation and refinements below.
Status: proved/agent, with the rigid-gradability literature input already
checked in the thread. Not independently audited or owner-checked.

These results give necessary conditions for proposed multistage outputs.
They do not resolve commutative Artinian ARC. No novelty claim is made.

## A scalar Euler identity

Let A be a finite-dimensional positively graded k-algebra with A_0=k.
Commutativity and generation in degree one are not required. Let M and N
be finite graded left A-modules. For a graded vector space V, put
H_V(t)=sum_j dim_k(V_j)t^j. Give Hom its usual grading: a map of degree d
sends M_j into N_{j+d}.

If Ext_A^i(M,N)=0 for all sufficiently large i, then

    sum_i (-1)^i H_Ext_A^i(M,N)(t)
       = H_M(t^-1) H_N(t) / H_A(t^-1).                 (1)

The sum on the left is finite by hypothesis. The conclusion is an identity
of rational functions, and its left side is a Laurent polynomial.

Proof. Write a minimal graded free resolution as
P_i=direct sum_a A(-a)^{b_ia}, so its generators have degrees a, and set
B_i(t)=sum_a b_ia t^a. After shifting M, assume its least degree is zero.
Since rad A consists of strictly positive degrees, every generator of
P_i has degree at least i. In each fixed internal degree only finitely
many P_i contribute. The resolution Euler identity is therefore valid
in Z((t)):

    H_M(t)=H_A(t) sum_i (-1)^i B_i(t).

On the other hand,

    H_Hom_A(P_i,N)(t)=B_i(t^-1) H_N(t).

The greatest internal degree in this Hom space tends to minus infinity
as i tends to infinity. Thus its Euler identity is valid coefficient by
coefficient in Z((t^-1)), and equals the Euler series of its cohomology.
Substitution t -> t^-1 in the preceding resolution identity gives (1).
The hypotheses make the cohomology Euler series finite, as required.

For commutative standard graded rings this is the familiar identity used
by Sega in Section 1.2 of *Self-tests for freeness over commutative
artinian rings*, JPAA 215 (2011), 1263--1269. The proof above supplies the
slightly broader connected-graded associative formulation directly; it
does not rely on an OCR transcription of that paper.

## A finite window already forces the Euler identity

There is a finite version of (1), requiring no eventual Ext vanishing.
Suppose A, M, N are supported in degrees [0,s], [0,w], [0,v],
respectively, with nonzero lowest and highest components. If

    Ext_A^i(M,N)=0 for 1 <= i <= s+w+v,                (1a)

then

    H_Hom_A(M,N)(t)=H_M(t^-1)H_N(t)/H_A(t^-1).         (1b)

Proof. The coefficientwise Euler proof above is valid even with
infinitely many Ext groups: the maximum internal degree in Ext^i(M,N)
is at most v-i. Put L=s+w+v and Q=H_M(t^-1)H_N(t)/H_A(t^-1).
Under (1a), the expansion of Q-H_Hom(M,N) at infinity has maximum
exponent at most v-L-1=-s-w-1.

Let A_rev=t^s H_A(t^-1) and M_rev=t^w H_M(t^-1).
Multiplication by A_rev gives a series with maximum exponent at most
-w-1. But this series equals the Laurent polynomial

    t^(s-w) M_rev H_N - A_rev H_Hom(M,N).              (1c)

The first term has minimum exponent s-w, and the second has minimum
exponent at least -w, since a homogeneous map M->N can have degree no
smaller than -w. Thus (1c) has minimum exponent at least -w. The two
support constraints force (1c)=0, proving (1b).

In particular, for a given grading of M of width w,

    Ext_A^{1,...,s+2w}(M,M)=0
       implies dim End_A(M)=(dim M)^2/dim A;           (1d)

and

    Ext_A^{1,...,2s+w}(M,A)=0
       implies H_Hom_A(M,A)=H_M(t^-1)H_A/H_A(t^-1).    (1e)

These conclusions force the Euler identity, not vanishing of all later
Ext groups. An alternating tail can have zero Euler series.

One can also make (1d) independent of a chosen grading, at the cost of
a much larger bound. If an ordinary m-dimensional A-module M satisfies

    Ext_A^i(M,M)=0 for 1 <= i <= s(2m-1),              (1f)

then (3) below holds. For s=0 this is immediate since A=k. For s>0,
rigidity and the A--O theorem give gradings on the indecomposable
summands after algebraic closure. In a graded indecomposable summand,
successive nonzero support degrees cannot have a gap greater than s:
such a gap would split the module into its parts below and above the
gap, because A has no element of degree greater than s. A summand of
dimension m_j therefore has width at most s(m_j-1). Shift each summand
to minimum degree zero. The combined grading has width at most
s(m-1), so s+2w <= s(2m-1) and (1d) applies. Field extension preserves
the dimensions in question.

This uniform bound is a bound for detecting a failed dimension identity,
not an ARC bound. It does not prove that a module satisfying (3) is
self-orthogonal or projective.

## Dimension tests, including ungraded rigid modules

If Ext_A^{>0}(M,M)=0, equation (1) gives

    H_End_A(M)(t) H_A(t^-1)=H_M(t^-1) H_M(t),           (2)
    dim_k End_A(M) = (dim_k M)^2 / dim_k A.             (3)

If also Ext_A^{>0}(M,A)=0, then

    H_Hom_A(M,A)(t)=H_M(t^-1)H_A(t)/H_A(t^-1),         (4)
    dim_k Hom_A(M,A)=dim_k M.                          (5)

In particular dim A divides (dim M)^2. The stronger test is (3), not just
its integrality consequence. Polynomial divisibility and nonnegative
integer coefficients in (2) and (4) give further necessary tests when a
grading is explicit.

Equations (3) and (5) also hold for an ordinary, initially ungraded module
with the stated vanishing over any field k. Indeed pass to an algebraic
closure K. Ext and Hom commute with this field extension, using finite
free resolutions. Self-orthogonality makes K tensor M rigid, so it admits
a grading by the Amiot--Oppermann theorem already used in the thread.
Apply (3) and (5) there; vector-space dimensions are unchanged by field
extension. No assertion that M itself is gradable over k is needed.

Literature dependency: Amiot--Oppermann, arXiv:1010.1129v1,
source/arxiv-source.tex lines 478--497, especially the rigid-module
gradability corollary. Algebraically closed field convention and the
left-module application are spelled out in Xia,
arXiv:2609.24007v1/source/ARCforqci.tex lines 266--270. These are the
same inputs as the thread's 2026-10-27-101830 graded-twist note, not an
independent audit of that note.

The connected grading hypothesis A_0=k matters. One cannot replace A by
an arbitrary product algebra and retain (3) with total dimensions. For
example, over k x k, the first simple module is projective but has
dimension one while the algebra has dimension two. Product rings require
separate application to their local graded factors.

If M is graded and only eventual self-Ext vanishing is known, (1) still
implies dim A divides (dim M)^2, because the finite alternating sum of Ext
dimensions is an integer. Eventual vanishing alone does not justify
gradability of an initially ungraded module.

## Which syzygy tests are redundant

Let d=dim A and m=dim M. A finite free presentation gives

    dim Omega M = b d-m.

Hence (dim Omega M)^2 is congruent to m^2 modulo d. Repeating the length
divisibility test on syzygies creates no new restriction. Adding free
summands also leaves the residue of m modulo d unchanged. The graded
Hilbert polynomial of a syzygy satisfies

    H_Omega M=H_A B_0-H_M,

so its divisibility by the factors of H_A brings no new restriction
beyond the original one. These repetitions should not be counted as
independent progress or separate search filters.

Nevertheless, once d does not divide m^2, this one obstruction excludes
all modules whose dimensions arise from m by taking syzygies and adding
free summands. This uses the dimension congruence, without asserting that
the initial module is self-orthogonal or that its Ext pattern transports.

## Application to the 15-dimensional endomorphism algebra

The certified algebra E=(End_Lambda Z)^op has nine degree-one generators
a,b,c1,...,c4,d1,d2,d3 and homogeneous quadratic relations

    ab=ba;
    all ordered quadratic monomials except ab,ba,ac1,...,ac4 vanish.

Thus it is a connected positively graded algebra with Hilbert series
1+9t+5t^2 and dimension 15. The certificate and presentation provenance
are in results/commutative-auslander-reiten/witness-endomorphism.md.

Since

    112^2 = 12544 = 4 mod 15,
     19^2 =   361 = 1 mod 15,

there is no self-orthogonal E-module of dimension 112 or 19, over Q or
over any field where this presentation has the displayed dimension.
This holds for every module action of those dimensions, not just the
certified evaluation and Hom actions. For right modules use E^op, which
has the same connected grading and dimension.

Neither taking syzygies nor adding free E-summands can repair these two
dimension residues. In fact 15 is squarefree, so any self-orthogonal
E-module must have dimension divisible by 15. This is only a necessary
condition; modules of dimension 15q have not been shown to work.

The finite form (1f), with s=2, makes the obstruction explicit: every
112-dimensional E-module has a nonzero self-Ext in some degree at most
446, and every 19-dimensional E-module has one in some degree at most
74. These are uniform bounds for all module actions in the two dimension
strata. They are not claimed sharp; the particular certified W already
has nonzero first self-Ext.

The earlier certificate already detects first-Ext failure for the
particular Hom module W. This new argument is an all-degree exclusion
for the entire dimension strata, not a replacement audit of that
calculation.

## Semidualizing modules and a top-coefficient obstruction

Now assume R is commutative with R_0=k and finite-dimensional. Let C be
a finite graded semidualizing module, meaning that the homothety
R -> End_R(C) is an isomorphism and Ext_R^{>0}(C,C)=0. The homothety is
degree-preserving, so (2) becomes

    H_C(t)H_C(t^-1)=H_R(t)H_R(t^-1).                   (6)

In particular dim C=dim R. Normalize the smallest degree of C to zero.
Let s=deg H_R, r=dim R_s, and c=dim C_0. Comparing the extreme powers
in (6) shows that deg H_C=s and

    (dim C_s)c=r.                                    (7)

Suppose also Ext_R^{>0}(C,R)=0. Put
R_rev(t)=t^s H_R(t^-1), C_rev(t)=t^s H_C(t^-1).
Equation (4) reads

    R_rev(t) H_Hom_R(C,R)(t)=C_rev(t)H_R(t).           (8)

The right side has least degree zero, while R_rev has nonzero constant
coefficient r. Therefore H_Hom(C,R) also has least degree zero.
Comparing constant coefficients in (8), then using (7), gives

    dim Hom_R(C,R)_0=(dim C_s)/r=1/c.

This is a positive integer, so necessarily c=1. This proves:

    If a graded semidualizing C has dim C_0>1 after normalization,
    then Ext_R^i(C,R) is nonzero for at least one positive i.

This does not prove freeness when c=1: C can have additional minimal
generators in higher degrees. Nor is it a restriction on arbitrary
nongraded deformations of R.

There is also a finite bound. Since C has width s, vanishing of
Ext_R^i(C,R) for 1 <= i <= 3s suffices to deduce (8), by (1e), and hence
the same contradiction when c>1. Therefore

    dim C_0>1 implies Ext_R^i(C,R) != 0
    for some 1 <= i <= 3s.                            (9)

This uses the grading width furnished by semidualizing identity (6).
It is not a statement about an arbitrary ungraded semidualizing module
over an arbitrary Artinian ring.

For precision, a generator-degree refinement is available. Let g be the
greatest degree of a minimal homogeneous generator of C. Any nonzero
homogeneous map C->R has degree at least -g, so the same proof needs
only vanishing through 2s+g. If C is nonfree, its semidualizing property
makes it indecomposable: End(C)=R is local. Thus every map C->R has
image in rad R, since a surjective map would split off R and force
C=R. Its degree is consequently at least 1-g. In (1c), specialized
to M=C,N=R,w=s, the first term has minimum degree zero. The difference
therefore has minimum degree at least min(0,1-g), giving the improved
bound

    2s+max(g-1,0).                                   (10)

The unrestricted bound (9) is the simplest one to use. Formula (10)
must not be used without controlling the degrees of all minimal
generators; the vector-space width alone does not give g=0.

There is nevertheless an automatic one-degree improvement on g in the
case c>1. The indecomposable C has no simple direct summand. Indeed C
cannot itself be k: its faithful homothety would then force R=k and
c=1. For any finite module over a local ring, an element of soc C
outside rad C splits off a copy of k: choose a functional C/rad C -> k
which is nonzero on that element and use the element for a section.
Thus soc C is contained in rad C. Since C_s lies in soc C, it contributes
no minimal generator, and g <= s-1. Formula (10) therefore gives

    dim C_0>1 implies Ext_R^i(C,R) != 0
    for some 1 <= i <= 2s+max(s-2,0).                 (11)

For s>=2 this bound is 3s-2. For s=1 it is 2. The more transparent
3s bound (9) does not use this indecomposability refinement.

For the canonical module C=D(R), take the usual dual grading and shift
so its minimum degree is zero. Then dim C_0=dim R_s=r. Consequently:

    If dim R_s>1, then Ext_R^i(D(R),R) is nonzero for some i>0.

The proof is characteristic-independent and does not require R to be
standard graded or level. In particular every connected positively
graded commutative algebra with Hilbert series 1+18t+27t^2+2t^3 is
excluded from the canonical-module ARC construction, even if its graded
multiplication is varied. The coefficient obstruction is 1/2. This is
useful for the canonical-deformation strand, whose A48 seed has this
Hilbert series. It is still only a special-class obstruction and not a
general proof of commutative Tachikawa or ARC.

The finite form strengthens the displayed conclusion to 1 <= i <= 3s.
Thus for every graded commutative algebra of Hilbert series
1+18t+27t^2+2t^3, some Ext_R^i(D(R),R) with 1 <= i <= 9 is nonzero.
Using the indecomposability refinement (11) improves 9 to 7 without any
additional hypothesis.
If it is additionally known that the entire socle equals R_3 (for
example, if its total Cohen--Macaulay type is two), D(R), after the
normalizing shift, is generated in degree zero. Then g=0 in (10), so
the bound improves to 6. The Hilbert series by itself does not imply
this level/type condition; lower-degree socle elements can occur.

## A separate direct bicharacter-twist obstruction

Over an algebraically closed field let R be a finite-dimensional
commutative algebra with a Z^r-grading, and let R^chi be a bicharacter
twist. Write 1=sum e_i for its primitive central idempotents.
The grading torus (k^x)^r acts on the finite set of the e_i. Since the
torus is connected, this action is trivial; hence every e_i has
multidegree zero. The radical is torus-stable and therefore homogeneous.

Because chi(0,g)=chi(g,0)=1, multiplication by each e_i is unchanged by
the twist, on either side. Thus the e_i remain central orthogonal
idempotents. The homogeneous radical remains nilpotent: every twisted
product of homogeneous elements is a nonzero scalar multiple of the
corresponding original product. The quotient R/rad R=k^n is concentrated
in multidegree zero, so its multiplication is unchanged. Consequently
each factor e_i R^chi is local.

It follows that a connected bicharacter twist of a finite-dimensional
commutative algebra is local. The same applies to a sequence of such
twists with the same multigrading. This excludes a direct bicharacter
untwist of the connected, split basic Lambda5376 with eight simple
modules. The source inputs about Lambda retain their recorded
provenance; they are not independently audited here.

This observation differs from the existing single Zhang-twist
projective-dimension obstruction: an arbitrary grading-preserving
automorphism in a Zhang twist can permute commutative factors, whereas a
bicharacter uses grading scalings and fixes the degree-zero idempotents.
The statement does not cover finite-group cocycle twists, arbitrary
Zhang twists permuting factors, or intervening End/dg/corner operations.
It also does not assert the scalar dimension formula for a nonlocal
commutative untwist. No End-dimension preservation under twisting is
needed for this argument.

## Remaining gap

The simultaneous self-Ext and regular-target hypotheses give strong
graded Euler constraints, but this calculation does not manufacture a
module or force all admissible modules to be free. A potentially useful
next input is a genuinely nongraded deformation whose generic fiber
retains a nonfree semidualizing module while making every regular-target
Ext degree vanish. Graded deformations of the A48 Hilbert type cannot
provide that input; the canonical-module coefficient obstruction above
already excludes them.
