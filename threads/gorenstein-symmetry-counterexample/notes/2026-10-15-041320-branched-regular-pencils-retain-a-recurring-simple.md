# Branched regular pencils retain a recurring simple

Date: 2026-10-15T04:13:20+09:00
Agent: /root
Status: proved/agent; not independently audited or owner-checked.
Scope: an all-field exclusion for crossed data over the seven-dimensional
branched base, including every compatible lift in the specified negative
bimodule class. No GSC counterexample is obtained.

The one-arrow theorem does not apply to a base with two independent arrows.
Nevertheless the regular-pencil construction below also has two infinite
regular dimensions. Its intended finite side fails by actual ordinary
projective-kernel sequences. After removing projective submodules, those
sequences reach the radical of a projective whose simple quotient recurs
in its own second syzygy. The proof does not infer infinity from a bounded
resolution calculation.

## 1. The crossed family and its invariant scope

Work over any field k, with traversal-order path multiplication. Put

    S=k(0 --a_0,a_1--> 1 --b--> 0)/(ba_0,ba_1),
    I=span{a_0b,a_1b},           B=S/I.

The base has dimension seven and global dimension two: the radical of its
right projective at 0 is two copies of the projective at 1, and the radical
of that projective is the simple at 0.

Choose arbitrary β,δ,r_0,r_1 and B_ij in k, i,j∈{0,1}. The use of B_ij
for scalars is distinct from the quotient algebra B. Define an S-bimodule
M with corner bases

    M_00: x_0,x_1,u;       M_01: v,w;
    M_10: z;               M_11: y,η.

Set h(x_i)=a_i b and h=0 on the other six basis elements. The nonzero
arrow actions, including those with possibly zero coefficients, are

    a_0 z=u,       a_0 y=v,       a_0 η=w,
    a_1 y=βw,      a_1 η=δw,
    yb=z,          vb=u,
    bx_i=r_i z,
    x_0 a_j=r_j v+B_0j w,       x_1 a_j=B_1j w.        (1)

All unlisted arrow actions are zero; longer paths act by composition.
These are commuting left and right actions satisfying ba_i=0. For example,
(a_0y)b=a_0(yb)=u, whereas (a_1y)b=a_1(yb)=0. The only potentially
nonzero crossed identities between primitive lifts are

    x_i h(x_j)=h(x_i)x_j=
        r_j u  if i=0,
        0      if i=1.

Thus E=(M --h--> S), in degrees -1,0 with negative products zero, is an
actual dg algebra. Form the ordinary context

    A=[[S,S],[M,S]],                                    (2)

with the pairings determined by h. It has dimension 29.

There is an invariant description of the full scope of (1). Let
T=e_1B⊕L_1, where L_1 is the simple right B-module at 1. Suppose crossed
data have image I, negative cohomology K=ker h, and

    e_0K≅T≅e_1K as right B-modules,
    a_0:e_1K→e_0K an isomorphism.                       (3)

Then they have the form (1), after changes of bases and the replacement
a_1→a_1−αa_0 for a scalar α. Indeed, identify a_0 with the identity.
An endomorphism of T sends z to αz and has
y↦αy+βη, η↦δη at vertex 1. Subtracting αa_0 makes its action on z zero.
The relation ba_0=0 forces left b to annihilate K. Choose lifts x_i in
M_00. Bimodule linearity gives bx_i=r_i z and x_i a_j∈span{v,w}; the
crossed identity fixes the coefficient of v exactly as in (1).
There are no further arrow actions to choose. Thus the theorem includes
every compatible lift with (3), not merely a sampled choice of primitives.

## 2. Ordinary projectives and the first infinite-pd module

Write e_0,e_1 for the upper vertices and f_0,f_1 for the lower vertices
of A. The lower copy of a_0,a_1,b is denoted c_0,c_1,d. The upper-right
copy of S supplies g:e_0→f_0 and t:e_1→f_1. The lower-left arrows include
x_i:f_0→e_0 and y,η:f_1→e_1. In particular,

    v=c_0y,       w=c_0η,       z=yb,       u=c_0yb.

All products retain (1), as well as

    gc_i=a_i t,  td=bg,  gx_i=a_i b,  x_i g=c_i d,
    ty=tη=yt=ηt=0,       ηb=0.

Put Q_i=e_iA, R_i=f_iA, and let L be the right simple at e_1. In vertex
order (e_0,e_1,f_0,f_1), the right projective dimension vectors are

    Q_0=(3,2,3,2),       Q_1=(1,1,1,1),
    R_0=(3,2,3,2),       R_1=(1,2,1,1).                (4)

For later use,

    Q_1 has basis  e_1,b,t,td;
    R_1 has basis  f_1,z,d,y,η.

Let H=rad Q_1=ΩL. It has one-dimensional components at e_0,f_0,f_1,
with g and d acting as the identity into its f_0-component; all other
arrows act by zero. Its projective cover is

    Q_0⊕R_1 → H,          (b,t).                       (5)

The element η in the R_1 summand belongs to the kernel, is annihilated
by every arrow, and is not in the radical of the kernel. To see the last
assertion, the e_0-component of the kernel is spanned by a_0b,a_1b in
Q_0 and z in R_1; all are killed by a_0,a_1. Its f_1-component is
spanned by a_0t,a_1t in Q_0, both killed by y,η. These are all arrows
entering e_1. Hence kη is a direct simple summand of the kernel. Thus

    Ω²L contains L as a direct summand,    pd L=pd H=∞. (6)

This holds for every parameter in (1).

## 3. A dual regular summand reaches a small module

Let J=D(Ae_0), an indecomposable injective RIGHT A-module. Its dimension
vector is (3,1,3,1). At e_0 use the dual basis ε,ρ_0,ρ_1 of
e_0,a_0b,a_1b; at e_1 use b*. At f_0 use χ_0,χ_1,ω dual to x_0,x_1,u;
at f_1 use ζ dual to z. The relevant actions are

    ρ_i a_j=δ_ij b*,       b*b=ε,       ρ_i g=χ_i,
    ωc_0=ζ,               ζd=r_0χ_0+r_1χ_1,
    ωx_0=r_0ρ_0+r_1ρ_1,   ωx_1=0,
    χ_i x_j=δ_ij ε,       ζy=b*.

The unlisted actions are zero. If r=(r_0,r_1)≠0, choose a linear
combination ρ of ρ_0,ρ_1 independent of r_0ρ_0+r_1ρ_1. The generators
ρ,ω give a minimal cover Q_0⊕R_0→J. If r=0, use ρ_0,ρ_1,ω and the
cover Q_0²⊕R_0→J.

Put s=1 in the first case and s=2 in the second. The actual kernels give

    ΩJ ≅ Q_1^(2s) ⊕ N.                                (7)

Here N has dimension vector (s,1,s,1). Write its bases as X_l at e_0,
U at e_1, V_l at f_0, and C at f_1. Its only nonzero actions are

    X_l g=V_l,       X_l a_j=T_lj U,
    Cd=V_*,          Cy=βU,       Cη=δU,                (8)

where V_* is V_1 for s=1 and the vector corresponding to x_1 for s=2.
For s=1, T is the row (B_10,B_11); for s=2, T is the matrix (B_ij).

Here is a direct kernel description proving (7). The summand N is spanned
by x_1,w,c_1d,c_1 in the R_0 source when r≠0, and by
x_0,x_1,w,c_0d,c_1d,c_1 when r=0. Formula (1) shows that these spans are
submodules with (8). For each upper source generator ρ_l and each j,
the element

    (a_j in its Q_0 copy) − λ_lj(c_0y in R_0)

is a kernel generator at e_1, where ρ_l a_j=λ_lj b*. Its products by
b,t,td supply a copy of Q_1. The 2s copies are independent: their upper
components contain the distinct paths a_j,a_jb,a_jt,a_jbg. They are
disjoint from the displayed N, and (4) gives the full kernel dimension.
This proves the direct sum, including the degenerate r=0 case.

## 4. N has infinite projective dimension

If δ=0 and all T_lj and β vanish, U is a direct summand L of N, so (6)
applies immediately. Otherwise N is generated at e_0 and f_1, with
minimal cover Q_0^s⊕R_1→N sending the generators to X_l,C.

First suppose δ=0. The element η in its R_1 source lies in the kernel.
It is killed by all arrows and cannot be an incoming radical image.
Indeed, the kernel at e_0 consists of the upper socle paths and the lower
z, all killed by a_j; its f_1-component consists of upper a_jt, all
killed by y,η. Thus ΩN has a direct summand L and pd N=∞.

Now suppose δ≠0. In the cover kernel take, for each l,j,

    μ_lj=(a_j in the l-th Q_0) − (T_lj/δ)η in R_1.

Their products by b,t,td give an injective copy of Q_1^(2s), since their
upper components are the distinct paths a_j,a_jb,a_jt,a_jbg. The quotient
is a module Z of dimension vector (1,1,1,0), giving an exact sequence

    0→Q_1^(2s)→ΩN→Z→0.                                (9)

The three quotient generators can be represented by

    z in R_1,
    y−(β/δ)η in R_1,
    d in R_1 − g in the Q_0 copy indexed by V_*.

They lie at e_0,e_1,f_0 respectively. Call them z_0,z_1,z_f. The only
nonzero actions in the quotient are

    z_1 b=z_0,        z_f x_i=r_i z_0.                 (10)

All upper paths a_jb,a_jt,a_jbg have vanished in the submodule in (9),
so this assertion retains the actual lift actions, including arbitrary T.

The projective cover Q_1⊕R_0→Z sends the generators to z_1,z_f. Left
multiplication by c_0 embeds R_1 into its kernel: its five basis images
are c_0,u,c_0d,v,w, which are linearly independent. Therefore

    0→R_1→ΩZ→Y→0,              dim Y=(2,0,2,2).        (11)

Use the following representatives for Y:

    at e_0: x_i in R_0 − r_i b in Q_1,  i=0,1;
    at f_0: td in Q_1, c_1d in R_0;
    at f_1: t in Q_1, c_1 in R_0.

Only g and d act nontrivially. The d-matrix is the identity, and the
g-matrix is

    [−r_0  0]
    [−r_1  1].                                        (12)

In particular its rank is at least one. Simultaneous basis changes at
f_0,f_1, together with a basis change at e_0, split Y into at least one
copy of H from (5), with any remaining summands supported on a single
arrow or vertex. Consequently pd Y=∞ by (6).

In an exact sequence with projective kernel, the middle and quotient
modules have finite projective dimension simultaneously. Apply this first
to (11), then to (9). It follows that pd Z=∞ and pd N=∞ also when δ≠0.
Equation (7) now gives pd J=∞ for every parameter. Hence

    id(_A A)=∞.                                        (13)

The argument uses no parameter enumeration and no bound on a resolution.

## 5. The opposite regular dimension and numerical filters

The right socle of K is sincere: u,z give its vertex-0 part, and w,η
give its vertex-1 part. The opposite form of the
[negative-socle theorem](2026-10-13-171207-socle-extremes-and-the-failure-of-directional-negative-coefficients.md)
would force DE≃E[-1] on the left if DE were left-perfect. That is
impossible: H^0(DE) has dimension dim B=5, whereas H^0(E[-1]) has
dimension dim K=6. Thus the left dg dual is nonperfect. Since S has
finite global dimension, the
[ordinary conversion theorem](2026-10-13-170816-finite-base-conversion-and-an-ordinary-seventeen-dimensional-model.md)
gives

    id(A_A)=∞.                                         (14)

These two previously recorded theorems are used at their constructing-agent
evidence levels; they have not been independently re-audited here.

The algebra has Loewy length four: every radical word of length four
vanishes, while c_0yb=u is nonzero. Its Cartan matrix has the rows in
(4), rank three and determinant zero. Both integral Cartan row lattices
are exactly

    {(a,b,a,c):a,b,c∈Z}.

Thus the existing Cartan-lattice and Loewy-length restrictions do not
exclude this family. Its closure uses the actual kernel sequences above.

## 6. Remaining construction and computation scope

The displayed pencil is an arbitrary endomorphism of T=P_1⊕L_1 on the
left, but its right module T has only the b-action. The theorem does not
cover two regular Kronecker pencils acting on both sides, other negative
right modules, or larger crossed bases.

One separate actual construction has K_ij=k^r at all four corners, left
a_0 and right a_0 the identity, left a_1=C and right a_1=D for commuting
r-by-r matrices C,D. Both b-actions vanish. Choose lifts x_i of a_i b
with bx_i=x_i a_0=0 and x_i a_1 specified by two vectors in K_01.
The crossed identities are zero and all actions commute. Its ordinary
context has dimension 23+4r. The r=2 version passes the integral Cartan
test: its right Cartan matrix is

    [3 2 3 2]
    [1 1 1 1]
    [4 2 3 2]
    [2 2 1 1],

with determinant one. No finite regular side has been established. This is a surviving
construction interface, not a counterexample or a finite-side theorem.

Exploratory QPA work used qpa-rust 0.2.1. The regular-pencil pilot and the
192 specified F_2 parameter choices were bounded resolution diagnostics;
six two-pencil rational examples were also tested through degree six.
Those prefixes are not evidence of infinite projective dimension. The
theorem above has its all-field proof independently of those computations.
Disposable programs and outputs are under
.research-scratch/gorenstein-symmetry-counterexample/2026-10-15-branched-pencils/.
No new data/ output is required or produced by this proof checkpoint.

The earlier coupled-envelope flag over Q with retention {2,3,4,5} was
stopped during its bound-10 exploratory test before the first injective
answer. That case remains undecided by that run; stopping it is not an
infinity result. Its earlier scratch inputs remain available.

## Canonical implications

- Close every crossed input satisfying (3), over every field and for all
  lift parameters, with both ordinary regular dimensions infinite.
- Preserve the two-arrow base as a possible source with other negative
  bimodules; the one-arrow theorem and this theorem do not classify it.
- A continuation through the two regular pencils must establish an actual
  finite dual resolution. No such resolution or GSC counterexample is
  supplied here.
