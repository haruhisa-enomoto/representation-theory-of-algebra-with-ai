# Singular elliptic inputs and primitive tail corners

Date: 2026-09-23T09:04:22+09:00
Agent: /root
Status: proved/agent, with the literature inputs checked below

## Result and remaining gap

There are explicit localized algebras A^+ and A^± over C, of dimensions
37 and 36, whose augmentation brick B has an infinite, open, non-functorially
finite wide category Filt(B). Its complete local model Lambda is a
noetherian domain, but has infinite global dimension. A two-by-two
square-zero matrix over Lambda has nonzero trace modulo the square of
its radical. Thus the finite-global-dimension hypothesis in the trace
step of Claim 130 cannot be replaced by noetherianity and the domain
property alone.

This is a new construction input, not a bicompact torsion pair. No full
campaign node is resolved. A further necessary condition is proved below:
if B is a canonical lower label, some receiving upper label has an
indecomposable tail summand L_i with dim Hom(rad B,L_i)>=2. This excludes
all tails with at most one such map per indecomposable summand, without
assuming finite global dimension of the complete model.

## An explicit quadratic elliptic ring

Use the smooth genus-one curve E and its infinite-order translation sigma
from the [checked cubic input](2026-09-23-023558-a-generic-cubic-sklyanin-augmentation-input.md):

    E: 5 x_0 y_0 x_1 y_1
       +3(x_0^2 y_1^2+y_0^2 x_1^2)
       -2(x_0^2 x_1^2+y_0^2 y_1^2)=0

in P^1 x P^1. The automorphism sends (p_0,p_1) to (p_1,p_2), where

    y_0 y_1 x_2+x_0 y_1 y_2+3y_0 x_1 y_2+2x_0 x_1 x_2=0,
    x_0 x_1 y_2+y_0 x_1 x_2+3x_0 y_1 x_2+2y_0 y_1 y_2=0.    (1)

The earlier note proves smoothness and verifies two good-reduction cycles
of orders 8 and 10 at primes 11 and 13, excluding finite order over C.
The smoothness and infinite-order arguments are used here; no assertion
about a Veronese subalgebra is needed.

Let M be the degree-two line bundle from the first projection, and put
L=M tensor sigma^*M. Its degree is four. Let

    R=B(E,L,sigma)

be the twisted homogeneous coordinate ring, with multiplication
f*g=f tensor (sigma^n)^*g for f of degree n. The four sections

    s=x_0 x_1, t=x_0 y_1, u=y_0 x_1, v=y_0 y_1             (2)

form a basis of R_1. For example, restriction from P^1 x P^1 uses
0->O(-1,-1)->O(1,1)->O_E(1,1)->0, and both H^0 and H^1 of
O(-1,-1) vanish. Riemann--Roch gives dim R_n=4n for n>=1.

The ring has the following quadratic presentation:

    ts-su=0,             tt-sv=0,
    vs-uu=0,             vt-uv=0,
    uu+sv+3ut+2ss=0,
    vu+tv+3uv+2su=0,
    st+us+3su+2uv=0,
    sv+uu+3tu+2vv=0.                                     (3)

The first four identities identify equal products of sections. The last
four are (1) multiplied respectively by x_1 and y_1. They are linearly
independent: the first four have the unique terms ts, tt, vs, vt;
among the last four one may use ut, tv, st, tu. Multiplication
R_1 tensor R_1 -> R_2 is surjective, and dim R_2=8. Thus (3) is a
basis of its eight-dimensional kernel. Polishchuk's quadraticity theorem
for a line bundle of degree at least four on an elliptic curve with a
translation proves that these generate the entire relation ideal.
This last assertion is a literature theorem, not an inference from a
finite computation of the degree-two part.

The standard embedding in C(E)[z;sigma^*] makes R a domain. The
sigma-ampleness theorem and the Artin--Van den Bergh theorem make it
left and right noetherian and identify its category of tails with
coherent sheaves on E. The exact source conventions are recorded below.

## Only the augmentation finite-dimensional simple

Suppose that T is a finite-dimensional simple right R-module other than
the augmentation. Then T R_1=T. Form the graded module

    G=direct-sum_(n>=0) T z^n,
    (t z^n) r=(tr) z^(n+d) for r in R_d.

It is generated in degree zero and has nonzero constant Hilbert function.
Multiplication by the bookkeeping variable gives an isomorphism between
G and its shift in the category of tails. Under the equivalence with
coherent sheaves on E, G corresponds to a nonzero torsion sheaf: a
positive-rank sheaf would have a Hilbert function of positive linear
growth, since deg L_n=4n. A shift tensors by an invertible sheaf and
pulls back or pushes forward along sigma, according to the module-side
convention. Its finite nonempty support would therefore be invariant
under sigma. An infinite-order translation has no finite orbit. This
contradiction proves the assertion.

Every finite-dimensional R-module consequently has an augmentation
filtration and is annihilated by some power of R_+. Write

    Lambda=lim R/R_+^n.

It is a radical-adically complete local algebra with residue C and
finite radical quotients. Its associated graded ring is R. The leading
term argument makes Lambda a domain. It is noetherian: lift finitely
many homogeneous generators of the initial ideal of an arbitrary
one-sided ideal, and remove leading terms successively. Completeness
makes the coefficients converge, expressing every element as a finite
linear combination of those lifts.

## A square-zero matrix with nonzero linear trace

In the graded skew quotient ring choose a rational trivialization of M,
write a=y_0/x_0, and write b for the section s in degree one. Then

    s=b, t=ba, u=ab, v=aba.

These identities follow from the multiplication rule and the two
successive projections. Hence

    N=[[-t,s],[-v,u]]
     = column(1,a) row(-ba,b),
    N^2=0,                trace N=u-t.                    (4)

One can also multiply (4) using just the first four relations in (3).
Since u and t are independent in R_1, trace N is nonzero in R_1 and
in rad Lambda/(rad Lambda)^2. Every additive commutator in Lambda
has zero linear part, because the residue algebra is C. Therefore
trace N is not in [Lambda,Lambda].

Lenzing's nilpotent-trace theorem, in the precise noetherian
finite-global-dimension form checked in the
[regular-completion proof](2026-09-23-083202-regular-completions-exclude-localized-augmentation-labels.md),
now implies that Lambda has infinite left global dimension. Applying
the same argument to its opposite gives infinite right global dimension.
The example concerns the trace criterion; it does not refute Claim 130
or establish that its conclusion fails without regularity.

## The two finite-dimensional encodings

Let A^+ have vertices 1,2,3 and arrows e_i,s_i,t_i,u_i,v_i,z_i:i->i+1
for i=1,2. Impose the eight relations (3) across the two steps and

    e_1 a_2-a_1 e_2=0          for a=s,t,u,v,z,
    z_1 e_2-s_1 e_2-s_1 z_2=0.                            (5)

Let A^± additionally impose z_1 s_2-s_1 z_2=0. All relations have
path length two. The fourteen, respectively fifteen, displayed
relations are independent. Indeed, the five e_1 a_2 terms first
separate the commutation relations, z_1 e_2 separates the inverse
relation, and z_1 s_2 separates the optional last relation; the
remaining eight were checked above. There are three vertex paths,
twelve arrows and thirty-six paths of length two, so

    dim A^+=37,             dim A^±=36.                   (6)

In either algebra let B have dimensions (1,1,1), e_i=1, and all
other arrows zero. The subcategory in which e_1 and e_2 are invertible
is exactly Filt(B). To see this, identify the three vector spaces
using those arrows. Relations (3) give a finite-dimensional R-module;
(5) then has the unique solution

    z=s/(1-s)=s+s^2+...,

since s is nilpotent on every such module. The optional commutator
holds automatically. Conversely these formulas produce every module
in this open locus, and an augmentation filtration becomes a
B-filtration. The same formulas identify the complete model with
Lambda, by formal elimination of z.

The endomorphisms of B are scalar. Its projective-cover kernel K is
generated at vertex 2 by s_1,t_1,u_1,v_1,z_1. A map to V=rad B
can assign arbitrary scalars to the first four generators and must
assign to z_1 the same scalar as to s_1. Thus

    Ext_A^1(B,B)=Hom_C(K,V)=C^4,

where C is the six-arrow Kronecker algebra on vertices 2,3. Every
nonzero such map is epic. The equality with Ext follows by applying
Hom(-,B) to the projective cover; its scalar endomorphism restriction
to K is zero. In particular B is open but not ordinarily rigid.

Filt(B) is not functorially finite. Any finite potential projective
generator or injective cogenerator is annihilated by a fixed power
R_+^r. Its finite sums and their subquotients retain that bound,
whereas R/R_+^n has unbounded Loewy length. A functorially finite
wide category has a finite projective generator and injective
cogenerator, so neither can exist here.

The QPA verifier checks (6), End(B), Ext^1(B,B), the four matrix
identities in (4), the projective dimensions, and the dimensions and
images of Hom(K,V), over Q. The arguments above establish the claims
over C independently of scalar-extension inference from that run.

## Primitive tail corners still restrict an upper label

Here is a general addition to Claim 130. Retain its hypotheses on A,
B=P_1/K, V, C and the complete local model Lambda, but replace
noetherianity and finite global dimension by:

    Lambda has no nonzero nilpotent element.               (7)

Suppose U is an open brick with Hom(B,U)=Ext^1(B,U)=0. Decompose
its tail as L=direct-sum L_i, where the L_i are indecomposable and
repeated isomorphic summands are allowed. If

    dim Hom_C(V,L_i)<=1 for every i,                       (8)

then every composite K->V->L is zero. In particular, if some K->V
is epic, any such U receiving V must violate (8).

We use the part of the regular-completion proof preceding Lenzing's
theorem; it does not require either of its ring-theoretic hypotheses.
Put E=End_C(L), W=Hom_C(V,L), and w=dim W. There is a natural algebra
homomorphism

    beta:E -> Mat_w(Lambda)

whose constant term is the action on W. For q:K->V, the linear
coefficient of trace beta(a) along q is the section trace lambda_q(a).
An open brick makes the section derivative E->Hom(H,W) surjective,
where H=Hom_C(K,L). If precomposition i_q:W->H is nonzero, the
nondegenerate pairing trace(F i_q) makes lambda_q nonzero.

Let p_i be the projection of L onto L_i. The idempotent beta(p_i)
has constant rank r_i=dim Hom(V,L_i). Over a complete local ring,
its image and kernel are finite free modules: choose bases modulo
the radical and lift, or pass compatibly through the finite local
quotients. Consequently it is conjugate to diag(I_(r_i),0).
Matrix trace modulo additive commutators is unchanged by conjugation,
and those commutators have zero linear part.

If r_i=0, beta(p_i)=0. If r_i=1, the corner
beta(p_i) Mat_w(Lambda) beta(p_i) is isomorphic to Lambda. The
finite-dimensional algebra p_i E p_i=End_C(L_i) is local with
residue C (or k in the general algebraically closed field case).
Every element of its radical is nilpotent, so its image in this
corner is zero by (7). Its remaining scalar part is a multiple of
beta(p_i), whose trace has zero linear part. Thus all diagonal
corners have zero linear trace under (8).

Each off-diagonal p_i a p_j, i!=j, is the commutator
[p_i,p_i a p_j]. Its image has zero linear trace too. Hence every
trace beta(a) has zero linear part. This makes every lambda_q zero,
contradicting openness whenever i_q!=0, and proves the assertion.
This proof works in arbitrary algebraically closed characteristic.

For the two encodings above, Lambda is a domain and K->V is epic.
If B were a canonical lower label, its nonzero proper submodule V
would lie in the torsion-free class and map to an upper label.
That open upper label must therefore have an indecomposable tail
summand receiving at least two independent maps from V. This is
the current remaining construction stratum; it is not excluded here.

## Literature checks

1. A. Polishchuk, *Noncommutative two-tori with real multiplication as
   noncommutative projective varieties*, arXiv:math/0212306v1,
   `source/arxiv-source.tex`, lines 1067--1091 and 1301--1315.
   The examples explicitly specialize the quadraticity and Koszul
   criterion to a line bundle on an elliptic curve and a translation:
   degree at least four suffices. Here the line bundle has degree four,
   and the section algebra and multiplication have that exact form.
   The general theorem's positivity hypotheses hold because
   Hom(O,F^n O)=H^0(L_n) has dimension 4n for n>0, where
   F=(tensor L) sigma^*; F^n O is never O.
2. A. Chirvasitu, R. Kanda and S. P. Smith, *Maps from Feigin and
   Odesskii's elliptic algebras to twisted homogeneous coordinate
   rings*, arXiv:1908.06525v3, `source/3-twst.tex`, lines 1527--1621.
   The Artin--Van den Bergh theorem gives the noetherian and tails
   conclusions for a sigma-ample line bundle; the Keeler theorem
   gives sigma-ampleness for every ample bundle when the action on
   the Neron--Severi group is quasi-unipotent. For an elliptic curve
   that group is Z and sigma acts as the identity. Lines 1541--1568
   explicitly describe the shift functor and use left modules.
   The opposite-ring formula earlier in that source, or the same
   argument with inverse sigma, gives the right-module statement.
3. Rogalski--Sierra--Stafford, arXiv:1308.2216v2,
   `source/arxiv-source.tex`, lines 477--508: multiplication convention,
   section-product surjectivity and generation in degree one. The
   degree-four bundle satisfies the stated hypotheses.
4. The explicit curve, its translation and infinite order were proved
   in the linked cubic-input note. The Lenzing statement and its
   noetherian and matrix hypotheses were checked in the linked
   regular-completion proof. Those checks are not replaced by a
   general claim that traces of nilpotent matrices vanish in domains.

The newly fetched source archives are version-pinned. SHA-256:

    math/0212306v1: e3ef3fe9c8334f863dc727d226752000cb8d1f3dec3230230398ff984a370691
    1908.06525v3: 2c76e0f5b7ba03061280cd0563f036f62ac5e7f6fbd29a06a131cfebe3796bbc

## Canonical implications

Claim 130 gains the primitive-corner restriction for complete models
without nonzero nilpotents. The singular elliptic construction is
recorded separately: it supplies a noetherian domain model outside
the finite-global-dimension hypothesis and two explicit finite
encodings. A bicompact pair retaining B remains to be constructed
or excluded. All eight full campaign nodes remain open.
