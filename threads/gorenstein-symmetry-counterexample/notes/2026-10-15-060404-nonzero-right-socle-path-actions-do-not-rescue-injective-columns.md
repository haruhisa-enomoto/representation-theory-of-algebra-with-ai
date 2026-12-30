# Nonzero right socle-path actions do not rescue injective columns

Date: 2026-10-15T06:04:04+09:00
Agent: assistant (pi)
Status: proved/agent; not independently audited or owner-checked.
Scope: all crossed coefficients over the displayed seven-dimensional base
whose negative kernel is a sum of copies of D(e_0C) on the left. The
right coefficient may have Loewy length three. No counterexample is obtained.

The [preceding complete exclusion](2026-10-15-052122-all-branched-injective-columns-have-symmetric-regular-finiteness.md)
requires its right coefficient to factor through the radical-square-zero
algebra C. Allowing the surviving socle path a_0b to act on that coefficient
is a genuine change of hypothesis. It supplies actual perfect upper source
modules that were absent from the old source list, but it still cannot
produce asymmetric regular finiteness.

The proof below extends /root's selected third-syzygy construction and
opposite-side quotient recurrence to the larger right algebra. These are
extensions of those constructions, not an independent audit of the
preceding proof. The earlier results retain their recorded provenance.

## 1. The full right coefficient and all primitive lifts

All modules are right unless explicitly called left; paths multiply in
traversal order. Over any field put

    S=k(0 --a_0,a_1--> 1 --b--> 0)/(ba_0,ba_1),
    c=a_0b,       t_0=a_1b,
    B=S/(t_0),   C=B/(c),   L=D(e_0C).

Thus dim S=7, gl.dim S=2, dim B=6 and dim C=5. The left module L has
w at 0 and v_0,v_1 at 1, with a_i v_j=δ_ij w and bw=0.
Let N be any finite RIGHT B-module, with

    r=dim Ne_0,       s=dim Ne_1.

Unlike in the preceding construction, Nc need not be zero. Choose

    u_0,u_1∈Ne_1,       n∈(soc N)e_0,
    α=u_0b,             δ=u_1b.

Define K=L⊗N and M=K⊕kx, with x in corner (0,0), by the actual actions

    h(x)=t_0,          h(K)=0,
    xa_i=w⊗u_i,        bx=v_0⊗n+v_1⊗δ.                (1)

In particular

    cx=w⊗n,       xc=w⊗α,       t_0x=xt_0=w⊗δ.

The right B-action on K is retained, including any nonzero action of c.
Since Nt_0=0 and n,α,δ lie in the right socle at 0, these formulas give
an S-bimodule and satisfy the crossed identity mh(m')=h(m)m'. Its only
nontrivial check involving two primitive lifts is t_0x=xt_0.
Set

    E=(M --h--> S),        A=[[S,S],[M,S]].

The ordinary context has its actual h-pairings and dimension

    dim A=22+3(r+s).                                  (2)

These formulas exhaust the right actions and lifts at this fixed left
kernel type. Indeed End_S(L)=k. If a crossed map has image kt_0 and
its left kernel belongs to add L, its kernel is L⊗N for a right
S-module N. The identity Kt_0=0 forces N to factor through B, not
necessarily C. Choose a corner-(0,0) lift x of t_0. Write xa_i=w⊗u_i
and bx=v_0⊗n+v_1⊗n'. Commuting b past xa_i makes n,n' socle vectors;
the crossed identity for x makes n'=u_1b. Thus (1) is the full normal
form, with all its data transported together.

Write P_z=zA and Q_z=Az for right and left projectives. The upper
vertices are e_0,e_1, the lower ones f_0,f_1. Lower arrows c_0,c_1,d
copy a_0,a_1,b, and the forward bridges are g and τ. The identities used
below are

    gc_i=a_iτ,       τd=bg,       gx=t_0,       xg=c_1d.

A right B-module inflated through the upper quotient A→B is denoted
by a bar. The distinction B≠C is essential throughout this note.

## 2. A stronger split source in the third injective syzygy

Put I_1=D(Ae_1), a RIGHT injective, and assume s>0. Let π:N→T be an
actual split B-module projection. If π(n) and π(δ) are linearly
dependent, then

    bar T^s is a direct summand of Ω_A³ I_1.          (3)

The preceding source projection required both projected vectors to
vanish. Here a scalar functional on the kernel suffices.

### Selected projectives and the actual differential

The left socle of Ae_1 consists of w⊗Ne_1 at f_0 and possibly a
subspace of span{a_0,a_1} at e_0. Hence the minimal cover of I_1 is

    P_e0^a ⊕ P_f0^s → I_1,       0≤a≤2.

The lower generators are dual to a basis of w⊗Ne_1. Their c_0 and
c_1 images are independent at f_1, so the first kernel has no lower
c_i component there. Its s lower c_0d vectors lie in the kernel and
are independent top classes at f_0. Incoming d-images have only upper
components; a g-image inside a lower P_f0 can use xg=c_1d but cannot
have a c_0d component. Select the corresponding s copies of P_f0 in
its minimal cover.

Their c_0,c_1 vectors give 2s independent top classes of the second
kernel at f_1. No identity coefficient occurs in these selected P_f0
components of that kernel, and incoming τ-images cannot reach the
selected lower c_i components. Select the resulting 2s copies of P_f1
in the next cover.

For each selected P_f0, the negative parts of its two selected P_f1
covers have the actual differential

    N^4 → N,       (z_0,z_1,z_2,z_3) ↦ z_0+z_3.       (4)

The four coordinates are the v_0,v_1 parts of the c_0-cover followed
by the v_0,v_1 parts of the c_1-cover. No selected P_f1 identity
coefficient occurs in the third kernel: such a coefficient would
produce an uncancelled selected lower c_i component. Complementary
top generators and radical images cannot reach those components.

None of these assertions requires Nc=0. The cover computations use
the left L-action, the lower S-relations and the two bridge pairings.
All right B-actions stay in the selected N coordinates.

### The scalar functional and its section

Choose scalars a,b, not both zero, with

    aπ(n)+bπ(δ)=0.

On the selected negative block define

    (z_0,z_1,z_2,z_3) ↦ aπ(z_0)+bπ(z_1),             (5)

and kill every other component of the third kernel. This commutes with
B, including the c-action. The only remaining incoming actions into a
selected negative part come from its lower d vector through

    dx=v_0⊗n+v_1⊗δ.

Their image under (5) is zero in the first P_f1 and is zero by definition
in the second. Also dc_i=0, d kills w⊗N, and there is no lower identity
from which a negative generator can enter the selected part. Thus (5)
is A-linear on the kernel.

Let ι:T→N be the given section. If b≠0, a section of (5) inside the
kernel of (4) is

    z ↦ (0,b^(-1)ι(z),0,0).

If b=0, use

    z ↦ (a^(-1)ι(z),0,0,-a^(-1)ι(z)).

These are B-linear sections and therefore maps of upper inflated
A-modules. Repeating in the s selected blocks proves (3).
For a direct sum decomposition N=⊕T_j, the sections and retractions
for the different T_j are mutually orthogonal, since π_jι_l=0 for
j≠l. Consequently, if every (soc T_j)e_0 has dimension at most one,

    bar N^s is a direct summand of Ω_A³ I_1.          (6)

## 3. Every right B-module has the needed source decomposition

We give the matrix-pencil argument over the actual field; no passage
to an algebraic closure or classification of band parameters is needed.
For the actual arrow maps of N write

    A_i:Ne_0→Ne_1,       B_0:Ne_1→Ne_0.

The relations say that im B_0 lies in ker A_0∩ker A_1 and that
B_0A_1=0, where compositions here are described as maps. Put Z=im B_0.
A complement to Z in ker A_0∩ker A_1 splits off as copies of L_0,
the simple at 0. After removing it, choose Ne_0=P⊕Z. The pair

    A_0,A_1:P→Ne_1

has zero common kernel. The remaining datum is a surjection

    γ:coker A_1→Z.                                   (7)

Conversely this pair and (7) give the B-module by making A_i kill Z
and defining b by γ after the quotient Ne_1→coker A_1.

Apply the ordinary all-field Kronecker reduction to the pair
(A_0,A_1). Only the following blocks can have nonzero coker A_1:

- P_m, m≥0, with dimension (m,m+1), bases p_0,...,p_(m-1) and
  z_0,...,z_m, and A_0p_i=z_i, A_1p_i=z_(i+1);
- R_m, m≥1, with dimension (m,m), A_0=1 and A_1 the nilpotent
  shift z_i↦z_(i+1), with its last value zero.

Each contributes one cokernel coordinate, represented by z_0. The
other regular blocks have invertible A_1, and the preinjective blocks
have surjective A_1. The removed common kernel accounts for the simple
at 0. This is the usual matrix-pencil normal form, valid over any field.

Here are the changes of basis needed for (7), not just its dimension
profile. Prefix inclusions P_m→P_n for m≤n induce a nonzero map of
the displayed cokernel lines. Sending z_i to the i-th nilpotent shift
of z_0 gives such a map P_m→R_n for every m,n. The quotients
R_m→R_n for m≥n do so as well. Repeated identical blocks admit all
scalar matrix changes of their copies.

Order the P_m blocks by increasing m, followed by the R_m blocks by
decreasing m. These explicit maps realize every lower triangular
transvection on the total cokernel coordinate space. Together with
changes among identical copies, they give a subgroup containing its
full lower triangular group. Ordinary elimination therefore moves
ker γ to the span of a subset of these coordinate vectors. Choose a
basis of Z given by the images of the remaining coordinates.

The actual B-module now splits block by block. A block whose coordinate
is in ker γ keeps b=0. To each other block attach one new socle vector
at 0 and send its distinguished z_0 to that vector by b; all its other
b-images vanish. Its socle at 0 is exactly this one-dimensional space.
The unextended blocks have zero socle at 0, and each previously removed
L_0 has one-dimensional socle there. We have proved

    N=⊕T_j with dim (soc T_j)e_0≤1.                   (8)

This is a decomposition of the given N. The vectors n,u_i are carried
through the same isomorphisms; they are not reset or independently chosen.
Equation (6) consequently holds for every finite right B-module N with
s>0 and every compatible lift.

## 4. The whole source cannot be perfect under regular finiteness

The right Cartan matrix of A is

    H=[ 3    2   3  2 ]
      [ 1    1   1  1 ]
      [ r+1  s   3  2 ]
      [ 2r   2s  1  1 ].

Put

    F=[ 2-r    2-s ]
      [ 1-2r  1-2s ],       det F=3(r-s).             (9)

The unimodular old block T=[[3,2],[1,1]] gives

    row_Z(H)={ (z,z') : z'-z∈row_Z(F) },
    row_Z(H^t)={ (z,z') : z'-z∈row_Z(F^t) }.

Thus finite pd of bar N requires (-r,-s)∈row_Z(F). For r≠s its
unique rational coefficient row is

    (-r,-s)F^(-1)=(-1/3,2/3),                        (10)

which is not integral. Hence bar N has infinite pd when r≠s.
If r=s, the rational row spaces of F and F^t differ: the first is
spanned by (1,1), while equality would require 2-r=1-2r, hence r=-1.
Claim101 therefore excludes either finite regular dimension in that case.

If id(_A A) were finite with s>0, I_1 would have finite pd. Equations
(6) and (8) would make bar N perfect, contradicting (10) or the singular
Cartan alternative. We have proved, over every field,

    Ne_1≠0 ⇒ id(_A A)=∞.                             (11)

The denominators and congruences concern integer Euler lattices, not a
restriction on the characteristic of k.

## 5. A lower left module and its quotient recurrence

For the opposite side let F_L be the LEFT A-module on the lower
vertices with basis w at f_0 and v_0,v_1 at f_1, actions
c_i v_j=δ_ij w, and all other radical actions zero.
Define the actual linear map

    Δ:(Ne_0)^3→(Ne_1)^2,
    Δ(z_1,z_2,z_3)=(z_1a_1+z_3a_0, z_2a_0-z_3a_1).

The quotient recurrence from Section 4 of the preceding complete
C-coefficient proof extends to B:

    F_L^(dim coker Δ) is a direct summand of Ω²(_A F_L). (12)

For completeness the maps that matter for the extension are as follows.
The cover Q_f1²→F_L has kernel of dimension (4,2,3,0); its cover is
Q_e1²⊕Q_f0³. The three lower generators are

    (c_1,0),       (0,c_0),       (c_0,-c_1).

In the second kernel the selected negative part is
F_L⊗(Ne_1)². The incoming K-actions from the upper relations have
image F_L⊗im Δ. The primitive x-actions on the three upper relations
are w⊗η_j-c_1d_j, where

    η_1=(u_1,0),       η_2=(0,u_0),       η_3=(u_0,-u_1).

Project to the cokernel of Δ and choose a linear section. Extend the
projection on this negative part by

    d_j↦v_1⊗[η_j],       c_0d_j↦0,       c_1d_j↦w⊗[η_j],

and by zero on the upper components. It kills the displayed x-images
and the K-images of Δ. Upper radical consequences through a bridge
have zero negative product. The remaining identities are exactly the
left L-action. This gives the retraction in (12); the section lies
inside the selected negative part.

The source projectives here are Q_e1 and Q_f0. Their upper e_1 columns
contain only the a_i vectors and their upper bridge consequences.
Allowing Nc≠0 therefore introduces no extra incoming term in the
selected negative part: the a_i products are already the full map Δ,
and a product through a bridge is killed by h(K)=0. In particular
(12) needs no zero-right-cycle hypothesis.

## 6. Opposite infinity for the nonsincere socle at 0

Suppose the right socle of N is only at 0. Then b:Ne_1→Ne_0 is
injective. Since a_1b=0, this forces Na_1=0. Choosing bases for a_0,
for the injection b and for their kernels gives the actual decomposition

    N=U_3^a ⊕ V^v ⊕ L_0^w,
    r=2a+v+w,       s=a+v,                            (13)

where V=e_1B has basis q,qb, and U_3 has basis p,c at 0 and q at 1,
with pa_0=q, qb=c and pa_1=0. This elementary decomposition follows
by splitting im a_0 in Ne_1, its b-image in soc N, and a complement
to Ne_1b in soc N. All its maps are the displayed arrow maps.

If a=0, N is a C-module and the preceding complete exclusion applies.
Assume a>0. Then F_L splits from a first LEFT-injective syzygy:

    F_L is a direct summand of Ω(_A D(f_1A)).          (14)

Here is a projection that retains the nonzero c-action. Write
W=(soc N)e_0 and Ne_0=P⊕W, where P is spanned by the top p vectors
of the U_3 summands. Take one such p, its socle vector z_*=pa_0b,
and a functional ℓ on Ne_0 with ℓ(p)=1 and ℓ(W)=0. Choose μ∈DW
with μ(z_*)=1 and extend it to be zero on P.

The minimal cover of J=D(f_1A) is

    Q_e0^(2 dim W) ⊕ Q_f0^ε → J,

where ε=1 if n=δ=0 and ε=0 otherwise. Its upper generators are
indexed by λ=(λ_0,λ_1)∈DW², extended by zero on P. On the negative
part of the Q_e0 summands in the cover kernel define

    λ⊗v_i⊗z ↦ λ_0(z_*)ℓ(z)v_i,
    λ⊗w⊗z   ↦ λ_0(z_*)ℓ(z)w,                        (15)

and kill every other component.

The selected upper identity coefficients cannot occur in the kernel
of a minimal cover. Products of negative generators with upper b or
socle paths have their N-coordinate in Ne_1b⊂W. The extra primitive
products involve n,α,δ∈W. They are all killed by ℓ. This includes the
previously absent products Kc: their N-coordinates lie in W too.
The left c_i actions commute with (15), while bridge products of K
vanish. The optional Q_f0 summand is killed throughout. These checks
prove A-linearity of (15).

A section puts the three basis vectors of F_L into the copy indexed
by λ=(μ,0), with source vector p. Its injective image is zero: μ(p)=0
for the v_i components, and d(w⊗p)=0 for the w component. Equation
μ(z_*)ℓ(p)=1 makes the composite the identity. This proves (14).

In (13), Δ has rank 2a, so its cokernel has dimension 2v. If v>0,
(12) makes F_L recur and gives infinite left pd. Equation (14) then
forces id(A_A)=∞.

It remains to consider v=0. The regular Cartan condition itself forces
w=1. To see this, put d=r-s=a+w>0. In (9) write F=[[A,B],[C,D]] and
k=B-C=3a+2w+1. Direct multiplication gives

    F^t F^(-1)-1 = k/(3d) [ C  -A ; D  -B ].

The gcd of A,B,C,D is g∈{1,3}. Equality of the integral row lattices
requires 3d|kg. If g=1, subtracting 3d from k forces 3d|1-w,
so w=1 by size. If g=3, then a≡2 and w≡1 modulo 3, and the
condition is d|1-w. Again |1-w|<d, so w=1.

At r=2a+1,s=a, the LEFT projective Euler row of F_L is

    (1/(a+1),-1/(a+1),-1/(a+1),1/(a+1)).             (16)

It is nonintegral for a>0. Thus F_L has infinite left pd in the only
remaining Cartan case, and (14) again forces id(A_A)=∞. This completes
the right-socle-at-0 case without assuming Nc=0.

## 7. The other supports and the complete conclusion

If the right socle of N is sincere, the right socle of K is sincere.
Claim89 says that a hypothetical perfect left dual would be E[-1].
But H^0(DE)=DB has sincere left socle, whereas H^0(E[-1])=K has
left socle only at 0. Thus the left dual is not perfect, and claim88
gives id(A_A)=∞.

If the right socle is only at 1, then Nb=0. In particular Nc=0 and
N is a right C-module. The complete C-coefficient theorem applies
with the same actions and proves opposite infinity. The remaining
right-socle support is Section 6. Combining with (11) gives

    Ne_1≠0 ⇒ id(_A A)=id(A_A)=∞.                     (17)

If Ne_1=0, the primitive dg corner e_1Ee_1 is k. The exceptional-corner
case of claim93 makes the two dual-perfection tests symmetric; claim88
transports them to A. No assertion that either regular dimension is
finite is needed. Thus EVERY crossed context with image kt_0 and
left kernel in add L satisfies GSC.

## 8. An actual perfect Loewy-three source, and why it did not help

The larger right coefficient does contain genuinely useful perfect
sources. The actual upper module Q from the earlier two-arrow cone
has, for every N considered here, the resolution

    0→P_f1→P_e1⊕P_f0²→P_e0²→bar Q→0,                (18)

with maps

    z↦(τz,-c_0z,-c_1z),
    (z,z_0,z_1)↦(a_0z+gz_0,a_1z+gz_1).

The bridge identities make the composite zero. The first map is
injective: τ detects the lower S-part and c_0,c_1 are jointly injective
on the negative row. After killing the two bridge images in the last
cokernel, one obtains the injective B-projective map
(e_1B)→(e_0B)² given by (a_0,a_1). Its cokernel has dimension six;
dimension counting then proves middle exactness in (18).

In convenient right B-bases Q has p_0,p_1,c at 0 and z_0,z_1,z_2 at 1,
with

    p_0a_0=z_0,       p_0a_1=p_1a_0=z_1,
    p_1a_1=z_2,       z_0b=c,

and all other radical actions zero. These are the earlier Q-bases
p_0=v,p_1=-u,c=w,z_2(new)=-z_2(old); this identifies the modules,
not just their dimension vectors. Thus Qc≠0 and pd_A(bar Q)≤2.

The attempted N=Q⊕L_0, with n the extra simple generator and
u_0=z_2,u_1=2z_1 over GF(5), has (r,s)=(4,3) and ordinary dimension43.
Its regular Cartan lattices agree, and Q really is perfect. Nevertheless
(17) proves both regular dimensions infinite for every field and every
compatible lift on this N. The first-injective failure can also be seen
by an explicit split-simple construction.

If n generates a direct simple summand of N and r>1, let X have one
basis vector at f_0 and one at e_0, joined by the reverse arrow x;
all other radical actions are zero. Then

    X^(r-1) divides Ω_A D(Ae_0),       Ω_A²X=bar N³.   (19)

Choose a B-linear projection π:N→kn with π(n)=1. For a functional
λ∈D(Ne_0) annihilating n, put the two X basis vectors into λ⊗c_0d
and λ⊗(w⊗n) in the P_f0 part of the injective cover. Both are in its
kernel and c_0d x=w⊗n gives the actual X-action.
For a basis vector β of ker π at 0, retract by reading λ(β) times
π on the w⊗N part and λ(β) times the c_0d coefficient at f_0.
Kill primitive x, c_1d and the other cover components. The kernel has
no lower identity or c_i component. The only incoming g-product is
xg=c_1d, which is killed; right multiplication by x sends c_0d to
w⊗n and c_1d to w⊗δ, with π(δ)=0. The other actions commute with π.
Dual bases of ker π give all r-1 mutually orthogonal sections.
Finally P_f0→X has kernel generated by c_0,c_1. Its cover P_f1²
has the negative differential (4) and injective lower S-part, proving
the second formula in (19). This retains the actual recurring coefficient.

A further changed input used N=U_3⊕V², n=c in U_3,
u_0=q_0,u_1=q_1 in the two V summands. It also has dimension43 and
Cartan determinant3. Its socle is only at 0, so the old sincere-socle
argument did not apply. Sections 5–6 now prove its opposite infinity;
the third-syzygy source projection proves its left infinity.
It is not an unresolved finite-right candidate.

## 9. Exploratory calculations and provenance

The proofs above are written module, matrix-pencil and integer-lattice
arguments. No infinity statement is inferred from a resolution prefix
or a dimension-vector match. All inherited results are used at their
recorded constructing-agent evidence levels, without an independent audit.

Exact exploratory QPA work used release 0.2.1 over GF(5) and GF(7).
Algebras, modules, syzygies and decompositions were constructed by QPA;
SymPy was used only for integer/rational Cartan arithmetic. Files are
ignored scratch under

    .research-scratch/gorenstein-symmetry-counterexample/
      2026-10-15-branched-injective-columns/

The C-coefficient pilot N=T_2⊕V with zero right-cycle action and an
active left lift over GF(7) returned right-injective pds
[None,None,1,2] through four. Its first I_0 syzygy had dimensions
(15,15,11,4), and every computed indecomposable summand failed its
integer Euler test. The parallel complete C-theorem subsequently
covered this input; those outputs were not promoted as certificates.

For the new B-coefficient script loewy_three_right.py, N=Q⊕L_0,
both zero lifts u_i and the displayed crossed endpoint pair over GF(5)
returned [None,None,1,2] through four. The crossed I_0 syzygy had
vector (20,13,10,2), top (11,2,4,0), and summand profiles

- one (2,2,1,0);
- three (4,3,1,0);
- three (1,0,1,0);
- one (3,2,3,2).

All eight Euler rows were integral. Formula (19), not these profiles,
identifies the three X-summands and explains the obstruction. The script
eliminates the linear generator v_0(n)=dx before forming the quotient,
and retains the nonzero right a_0b-action.

For loewy_three_socle_zero.py, N=U_3⊕V² and the displayed lift over
GF(5), all four right and all four opposite injectives were tested
through four. The answers were respectively

    [None,None,1,2],       [2,2,None,None].

The complete run took about66.1 seconds. These were bounded unknowns,
not infinity certificates. Equations (11) and (17) now give the all-field
exclusion. No data/ files were produced.

## Canonical implications

Strengthen claim122 from right C-coefficients to arbitrary right
B=S/(a_1b)-coefficients, equivalently to every crossed map with this
pairing image and left kernel in add D(e_0C). Nonzero right a_0b-actions
and perfect upper source modules do not reopen this left-kernel type.
Preserve the preceding first-syzygy, relation-rank and complete C proofs
with their provenance and filenames.

The larger family still has two infinite regular dimensions whenever
Ne_1≠0, and satisfies GSC in the exceptional-corner remainder. A new
attempt must change the actual left coefficient, pairing family, base
or dg amplitude. The separately recorded single-path regular-row
construction uses a different left coefficient and is not excluded by
this theorem. No goal task is completed and no finite asymmetric
regular side is established.
