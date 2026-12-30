# A nonmonomial global-dimension-five terminal gate

Date: 2026-09-08T20:41:23+09:00
Agent: /root/boundedness_construction; audited by /root/gsc_n2 and /root
Status: proved/agent; independent audit passes over every field. Novelty unchecked.

## Algebra and result

Over any field k take right modules for the traversal-order presentation

    a,c:0->1,   b,d:1->0,
    A=kQ/(cb, ad, ba, d(a+c), bcd).

Put v=a+c, P_i=e_iA and K=P_0/vP_1. This algebra has dimension twelve,
Cartan matrix [[3,4],[2,3]], and global dimension five.

For every N with pd N=q>=2, there are u>0,w>=0 such that

    Omega^(q-1)N = K^u direct-sum P_1^w,
    Ext^q(N,Y) = coker(Y_0 --v--> Y_1)^u.

Consequently every self-orthogonal U has pd U<=1 or id U<=1, and has
at most two nonisomorphic indecomposable summands. The proof below
resolves the mixed-projective cancellation issue: the common-annihilator
argument used for monomial algebras does not apply literally here.

This is an extension to one explicit nonmonomial host, not general
Boundedness or a theorem for all Orlov algebras. Its projective-dimension-
two scope is already covered by the broader square-zero theorem in
claim 63, after choosing suitable Kronecker arrows. The new content is
the universal terminal gate and all-degree self-orthogonality argument.

## Path basis, finite global dimension, and source

The following is a basis, grouped by path length:

    e_0,e_1;
    a,c,b,d;
    ab,cd,bc,da;
    abc,cda.

Here dc=-da; the extra zero relation dab follows from d(a+c)b and
cb=0. A terminating rewriting system, with degree-lexicographic order
c>a, is

    cb,ad,ba,bcd,dab -> 0,    dc -> -da.

The overlaps involving the nonmonomial rule are adc, dcb and bcdc;
they reduce respectively through -ada, -dab and -bcda to zero.
All other overlaps are monomial zero reductions. The irreducible
paths are exactly the displayed basis. Every length-four path is zero,
and every path with two backward arrows vanishes.

Thus P_0 has basis e_0,a,c,ab,cd,abc,cda, and P_1 has basis
e_1,b,d,bc,da. Their Loewy lengths are four and three. Multiplication
by v gives an injection P_1->P_0, with images

    v, ab, cd, abc, cda.

The principal ideals give exact minimal sequences

    0 -> vA (=P_1) -> P_0 -> dA -> 0;
    0 -> dA -> P_1 -> aA -> 0;
    0 -> aA direct-sum cdA -> P_0 -> bA -> 0;
    0 -> bA -> P_1 -> cA -> 0,

with cdA isomorphic to dA by multiplication by c. Hence the respective
projective dimensions of dA,aA,bA,cA are 1,2,3,4. Since
rad P_0=aA direct-sum cA and rad P_1=bA direct-sum dA, the simple
projective dimensions are five and four. This proves global dimension
five over every field, independently of the source's infinite-field
standing assumption.

This is the configuration C=ka direct-sum kc,

    V_1=ka, W_1=kc, V_2=k(a+c), W_2=ka

in Dmitri Orlov, *Smooth DG algebras and twisted tensor product*,
arXiv:2305.19799v2, https://arxiv.org/abs/2305.19799v2.
Versioned local source:
`references/items/arxiv/2305.19799v2/source/arxiv-source.tex`, lines
1521--1541 for the relations, 1670--1700 for the intersection-quiver
criterion and global dimension. The source imposes all BCB cubic
relations; in this configuration only bcd remains independent.

The algebra cannot have a monomial two-vertex presentation: the
classification in claim 64 would make its global dimension five
require five nonempty arrow blocks, while its Gabriel quiver has
only four arrows. This distinction is presentation-independent.

## A terminal-kernel lemma

Let F:P_0^u direct-sum P_1^w -> P_0^t direct-sum P_1^h be radical,
and suppose its kernel is projective and contained in the radical
of its domain. Suppose the kernel is nonzero. Then u>0 and, after
an automorphism of the domain,

    ker F = vP_1^u inside P_0^u.

This is exactly the situation of the penultimate differential in a
minimal finite projective resolution of length at least two.

First, a projective submodule of the radical cannot contain P_0,
whose Loewy length is four. Thus ker F is isomorphic to P_1^s for
some s>0. Every radical map from P_0 to a projective kills its
vertex-zero radical span{ab,cd}: maps to P_0 have coefficients ab,cd,
and maps to P_1 have coefficients b,d, all of which kill ab,cd.
Hence ker F contains a 2u-dimensional vertex-zero space and s>=u.
Conversely, any radical map P_1^s->P_0^u direct-sum P_1^w sends
the 2s-dimensional socle spanned by bc,da into the 2u-dimensional
span of abc,cda in P_0^u. Its P_1 components vanish there.
Injectivity gives s<=u. Consequently s=u>0, and the kernel's whole
vertex-zero component is exactly span{ab,cd}^u. Likewise its socle
maps onto span{abc,cda}^u.

## The mixed-projective calculation

Use column vectors for multiplicity coordinates. Write the four
blocks of F as follows; displayed coefficient matrices are linear
maps between the multiplicity spaces:

    P_0^u -> P_0^t : ab L + cd M;
    P_0^u -> P_1^h : b B + d D;
    P_1^w -> P_0^t : a R + c S + (terms of length three);
    P_1^w -> P_1^h : (terms of length two).

In particular R,S:k^w->k^t, L,M:k^u->k^t and B,D:k^u->k^h.

At vertex zero, modulo the already known kernel span{ab,cd}^u,
the domain has coordinates z in the top of P_0^u and f,g in the
b,d parts of P_1^w. Its images have respective coordinates

    Bz, Dz in the b,d parts of P_1^h;
    Lz+Rf, Mz+Sg in the ab,cd parts of P_0^t.

This map is injective because no additional vertex-zero kernel is
possible. In particular R and S are injective.

At vertex one, a kernel vector has zero P_1-top coordinate: its
image in the a,c components of P_0^t would otherwise be (Rz,Sz),
and R,S are injective. Quotient out the automatic kernel
span{abc,cda}^u. The remaining domain coordinates can be written

    ax+cy in P_0^u,   bc f+da g in P_1^w.

The exact kernel equations are

    By=0, D(x-y)=0,
    Ly+Rf=0, M(x-y)+Sg=0.                         (1)

Define

    E_B={y:By=0 and Ly lies in im R},
    E_D={z:Dz=0 and Mz lies in im S}.

Injectivity of R,S makes f,g unique. Thus the kernel modulo its
socle is naturally E_B direct-sum E_D, with y the first coordinate
and z=x-y the second. Its dimension is u, since ker F is P_1^u.

Multiplication by da from the top of P_1^u to its socle is injective.
For the kernel vector in (1), multiplication by da has image
cda y, because ada=0 and the P_1-socle coordinates are killed.
Consequently projection E_B direct-sum E_D -> E_B must be
injective. This forces E_D=0 and dim E_B=u, so E_B=k^u.
It follows that B=0 and L=R L_0 for a unique L_0:k^u->k^w.

All top kernel vectors therefore have the form

    (v y, -bc L_0 y).

Their radical and socle spans are already the full spans of
ab,cd and abc,cda in the P_0 part. Apply the elementary domain
automorphism (x,z) |-> (x,z+H(x)), where
H:P_0^u->P_1^w is multiplication by b with coefficient L_0.
Since bv=bc, this removes the mixed coordinate. It does not change
the P_0-radical kernel because b kills ab,cd,abc,cda. The kernel
becomes exactly vP_1^u inside P_0^u, proving the lemma.

The shear is necessary. Ignoring the P_1-socle coordinates in (1)
would wrongly forbid possible cancellation of length-three terms
in the P_0 target. Exactness first forces R,S injective and then
reduces precisely those cancellations to the removable b-shear.

## Terminal Ext and the opposite gate

For a module N with finite projective dimension q>=2, apply the
lemma to Q_(q-1)->Q_(q-2) in its minimal resolution. This gives

    Omega^(q-1)N = (P_0/vP_1)^u direct-sum P_1^w,
    Ext^q(N,Y) = coker(Y_0 --v--> Y_1)^u.

The algebra has an anti-involution swapping the vertices and acting
on arrows by

    sigma(a)=-a, sigma(c)=a+c, sigma(b)=d, sigma(d)=b.

The four quadratic relations map to the same four relation lines;
the cubic maps to b(a+c)d, which vanishes by ba=0 and bcd=0.
Also sigma squared is the identity and sigma(v)=c. Thus the
corresponding exact duality sends the v-surjectivity gate to
injectivity of c for the original module.

If U is self-orthogonal with pd U,id U>=2, v:U_0->U_1 is onto
and c:U_0->U_1 is injective. Hence the two vertex dimensions agree
and both maps are isomorphisms. The relations cb=0 and dv=0 force
b=d=0. Therefore U inflates from the two-arrow Kronecker algebra
on a,c and has equal, positive vertex dimensions. Its Kronecker
Euler self-pairing is zero, while its endomorphism space is nonzero,
so its first self-Ext is nonzero. A nonsplit Kronecker extension
remains nonsplit after inflation. This contradiction proves the
claimed projective/injective dimension dichotomy and summand bound.

## Limits

The gate is proved only for this explicitly presented nonmonomial
algebra. The calculation identifies a reusable way to control mixed
projective summands, but no classification of analogous terminal
kernels for general rank-two algebras is asserted. No QPA computation
or finite census is a proof dependency. No publication-novelty check
has been completed.

## Canonical implications

The explicit nonmonomial algebra above satisfies Boundedness and admits
classical tilting or cotilting completion for every self-orthogonal module.
Its terminal-kernel lemma supplies a direct argument beyond the monomial
classification. No other nonmonomial host is covered by this calculation,
and the classical resolution count is unchanged.
