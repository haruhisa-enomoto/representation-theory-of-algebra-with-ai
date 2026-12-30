# A full-width adjacent ladder and its surviving coefficient deformations

Date: 2026-10-27 17:29:25 JST
Agent: /root and /root/dg_realization; recorded by /root.

Status: `proved/agent`, not independently audited or owner-checked.
Root proposed the three-node ladder using the nilpotent copy operator of
the C3 seed and its offsets. `/root/dg_realization` supplies the signed
all-degree construction, its coefficient splitting, the exact unit
cancellations, and the first-extension obstruction. The source modules
and earlier C3 construction retain their recorded provenance.

The construction below gives an ordinary graded module of dimension 576
over the nonsplit ring of dimension 96. Its support has the full width
five of the ring. Its minimal Betti numbers are 14,20,28,36,..., and all
positive regular-target Ext groups vanish. Nevertheless its first
self-Ext has dimension at least nine. No indecomposability assertion is
made. In particular, this is an exact construction and its rejection,
not an ARC witness. Sections 7--8 also exclude every nonprojective
direct summand as an ARC witness.

## 1. The ring and the adjacent matrix seeds

Work over k=Q. Distinguish the A-direction variables from the coefficient
variables by subscripts when needed. Put D=k[epsilon]/(epsilon^2) and

    A_D=k[u,v,w,z,t,epsilon]/(
      epsilon^2,u^2,v^2,wz,2uw+vw,uz+vz,
      w^2+2ut-vt-epsilon*w,z^2+ut-vt,wt,zt,t^2).

Let B be the JS coefficient ring at alpha=2:

    B=k[v_B,x_B,y_B,z_B]/(
      v_B^2,z_B^2,x_B*y_B,
      v_B*x_B+2*x_B*z_B,v_B*y_B+y_B*z_B,
      v_B*x_B+y_B^2,v_B*y_B-x_B^2).

Set R=A_D tensor_D B, with epsilon mapped to v_B. All displayed ring
generators have degree one. These are the existing nonsplit ring and
coefficient input from canonical notes
[nonsplit ring and tensor complex](2026-10-27-152939-nonsplit-products-and-the-nonflat-coefficient-complex.md)
and [two-sided coupling](2026-10-27-162644-two-sided-torsion-couplings.md). In particular

    dim R=96, H_R=(1,9,28,36,19,3).

The algebra R is finite free and relatively Frobenius over B; the existing
comparison is Ext_R^i(X,R)=Ext_B^i(X,B). This comparison is ungraded here.

Write D(c)=[[u,c*w],[z,v]], T=diag(t,0), and J=E12 in M_2(k). For each
integer s define a complete A_D-free complex, with four generators in
each degree, by

    d_i^(s)=D(2^(s+i-1)) tensor I_2
                 +(-1)^(i-1) T tensor J.                 (1)

Its nonnegative truncation P^(s) resolves

    E_s=coker d_1^(s).

The prior C3 proof applies to every source syzygy U_(2^s): filter by the
two-step J flag, whose factors are the exact source complexes. The same
argument applies to the dual. Thus E_s is totally reflexive over A_D,
D-free of rank 24, and has Hilbert function (4,20,20,4). This uses only
the nilpotent case proved in
[matrix-seed construction](2026-10-27-162846-degree-zero-matrix-seeds.md), not any assertion about
arbitrary matrix parameters.

Put K=I_2 tensor J. Then K^2=0 and

    d_i^(s+1) K = K d_(i+1)^(s).                         (2)

Indeed the D-parameters on the two sides coincide and both C3
correction terms contain J^2. Hence the adjacent degree-one comparison
P^(s)->P^(s+1) has component

    a_i=(-1)^(i-1) K : P_i^(s)->P_(i-1)^(s+1), i>=1.    (3)

Its component on P_0 is zero. Consecutive comparisons multiply to zero
as matrices, not merely as extension classes.

## 2. An explicit three-node ordinary resolution

Let

    L=coker [[v_B,y_B],[2*x_B,z_B]],

and use its B-free resolution Q, with Q_j=B^2 for every j>=0 and

    q_j=[[v_B,y_B],[2^j*x_B,z_B]], j>=1.                 (4)

Its augmentation sends the two generators to e1,e2 in L. Let Q^0 be
the resolution of B concentrated in degree zero, and Q^1=Q^2=Q. The
map g:B->L given by g(1)=e1 has a comparison g_0=(1,0)^tr and no
positive components.

Use the three diagonal nodes

    E_0 tensor_D B,
    (E_1 tensor_D L)(1),
    (E_2 tensor_D L)(2),                                (5)

where (h) means that all generator degrees are increased by h. For
n>=0 define

    F_n= direct_sum over s=0,1,2 and i+j=n
                       P_i^(s) tensor_D Q_j^s.          (6)

All summands are free R-modules. On the diagonal use the standard
tensor differential

    d_i^(s) tensor 1 + (-1)^i 1 tensor q_j.

Add precisely these two lower-triangular components, for i>=1:

    node 0 (i,0) -> node 1 (i-1,0):
                      (-1)^(i-1) K tensor g_0;
    node 1 (i,j) -> node 2 (i-1,j):
                      (-1)^(i-1) K tensor I_2.           (7)

These formulas specify every matrix in every homological degree. The
linear cross terms in d^2 vanish by (2), and the coefficient-resolution
terms cancel because g and the identity are chain maps. The only
possible quadratic cross term contains K^2=0. Consequently F is an
actual complex without further corrections.

Filter by the terminal nodes. Its three successive quotient complexes
are the diagonal tensor resolutions in (5). They are exact in positive
degrees: the P^(s) resolve D-free modules and are split exact as
augmented D-complexes. Their tensor products with Q^s therefore resolve
the displayed modules even though L is not D-free. The finite
filtration gives positive-degree exactness of F. Thus

    M=coker(F_1->F_0)                                   (8)

is an ordinary finite R-module with the filtration factors (5).

The offsets make (7) homogeneous of degree zero: the adjacent comparison
has internal degree -1, and the next node has offset one greater. The
first coefficient map g has degree zero. Therefore (8) is graded, with

    H_M(t)=2 H_A(t)+2t H_V(t)+2t^2 H_V(t)
          =4+40t+144t^2+224t^3+140t^4+24t^5,             (9)

where H_A=(2,16,40,32,6) and H_V=(4,28,52,12) are the previously
normalized Hilbert functions of U tensor_D B and U tensor_D L.
In particular dim M=576 and its graded width is five.

## 3. Exact cancellation of the constant entries

The free rank in (6) is

    rank_R F_n=4+16(n+1)=16n+20.                         (10)

Modulo the maximal ideal of R, every diagonal differential is zero.
Only the constant cross components (7) remain. In degree n>=1 the first
has rank two. The second has n separate summands, each of rank four,
indexed by j=0,...,n-1. Their source and target blocks are distinct, so

    rank_k(k tensor_R d_n)=4n+2.                        (11)

Since this is a complex, its homology computes Tor_R(k,M). Consequently

    beta_0(M)=14,
    beta_n(M)=8n+12 for every n>=1.                     (12)

More precisely the minimal generators of F_0 after cancellation have
degrees 0,1,2 with multiplicities 4,6,4. In homological degree n>=1 the
minimal generators have degrees n,n+1,n+2 with multiplicities

    2, 4n+6, 4n+4.                                    (13)

Equations (11)--(13) are symbolic ranks of the explicit constant blocks,
not extrapolations from a finite calculation. They exhibit substantial
unit cancellation while leaving unbounded Betti numbers. This note does
not assert that the resulting linear part is exact or indecomposable.

## 4. A coefficient-splitting lemma

The following elementary argument controls the underlying B-module; it
does not invoke the earlier graded tensor-ring descent theorem.

Suppose P^(s) are nonnegative free A_D-resolutions of D-projective modules
E_s, and Q^s are free B-resolutions of coefficient modules N_s. On the
finite direct sum of the tensor complexes, add a strictly triangular
perturbation satisfying d^2=0, every component of which lowers the
P-homological degree by one and preserves the Q-homological degree.
Then its degree-zero homology, restricted to B, is

    direct_sum_s E_s|_D tensor_D N_s.                  (14)

To prove this, split each augmented P^(s) over D and choose a D-linear
section i_s:E_s->P_0^(s). The complex E_s tensor_D Q^s embeds in the
tensor complex via this section. Its image is preserved by the diagonal
differential. Every perturbation term vanishes on that image because
the image has P-degree zero. Hence the direct sum of these images is a
B-subcomplex of the perturbed complex.

The quotient has the finite node filtration. Its diagonal quotients are
(P^(s)/i_s(E_s)) tensor_D Q^s, which are contractible: the augmented
D-splitting gives a contraction of P^(s)/i_s(E_s), and tensoring its
contraction, with the usual signs, still contracts the total complex.
The quotient is therefore acyclic. The inclusion induces the asserted
isomorphism on H_0. The construction works over a coefficient parameter
ring as well, with the same sections i_s; it is compatible with reduction
of that parameter.

Applying (14) to (6)--(7) gives an ungraded B-isomorphism

    M|_B = B^24 direct_sum L^48.                        (15)

The isomorphism is asserted for B-modules, not for R-modules. Combining
(15), the established Ext_B^{>0}(L,B)=0, and relative Frobenius
adjunction proves

    Ext_R^i(M,R)=0 for every i>0.                      (16)

## 5. Every first-order deformation of L survives

Let O=k[h]/(h^2). A class eta in Ext_B^1(L,L) is the same as an O-flat
first-order deformation L_eta with its identified reduction L. Take an
O-flat free resolution Q_eta over B tensor_k O. Such a resolution is
obtained by successively lifting the original free covers; the kernels
remain O-flat. Choose a lift of e1 in L_eta. It gives a comparison
g_eta:B tensor O->Q_eta supported in degree zero, just as above.

Replace both occurrences of Q by the same Q_eta in (6), replace g by
g_eta, and retain the identity comparison between the two deformed
coefficient resolutions. Every equation proving d^2=0 is unchanged:
the only composable cross product still contains J^2. The finite
filtration proves exactness in positive degrees and O-flatness of the
resulting ordinary module M_eta. Its reduction is the module M in (8).

The parameter-compatible form of (14) identifies its restriction as

    M_eta|_(B tensor O)=(B tensor O)^24
                             direct_sum L_eta^48.      (17)

Fix the B-isomorphism (15) supplied by the sections used above. Under
the restriction map on first Ext, the deformation class of M_eta maps
to zero on the B-free block and to the diagonal matrix with 48 copies
of eta on the L-block. This diagonal map is injective: projection onto
any one L-to-L component recovers eta. There is no trace or division by
48 in this argument.

The canonical all-degree computation of the coefficient module gives
dim_k Ext_B^1(L,L)=9. Since every such class has a lift M_eta,

    dim_k Ext_R^1(M,M) >= 9.                            (18)

The construction of a lift need not be made into a distinguished
linear section: the linear image of restriction already contains the
entire nine-dimensional diagonal subspace. Thus (18) follows without
choosing a universal coefficient family.

For a concrete one-dimensional member, one can instead replace L by

    L_beta=coker [[v_B,y_B],[beta*x_B,z_B]]

with beta near 2 and use coefficient differentials
[[v_B,y_B],[beta*2^(j-1)*x_B,z_B]]. Their consecutive products vanish
identically. The original exactness and flatness lift formally from
beta=2; g_beta(1)=e1 and the identity map remain available. The
nine-dimensional argument above is stronger and does not rely solely
on this one parameter.

## 6. The reusable finite-ladder criterion and its boundary

The coefficient-splitting argument applies to any finite triangular
diagram of these adjacent E_s comparisons, including longer ladders.
Whenever the coefficient diagram itself lifts through a first-order
deformation of a common L input, that deformation produces a self-
extension of the final module whose restriction is the corresponding
diagonal coefficient deformation. If L occurs with positive multiplicity,
its nonzero class cannot disappear after restriction.

In particular, diagrams using scalar matrices between copies of L,
arbitrary fixed maps between free coefficient modules, and maps from a
free coefficient module to L always lift: choose lifts of the finitely
many image vectors. If all compositions are killed independently by
the strict J^2=0 fiber factor, there are no additional coefficient
relations to check. Such finite ladders retain at least nine first
self-extensions when all L copies are deformed together.

One can also lift an individual return map L->B through every first-
order deformation of L. Its obstruction is the pushout of eta in
Ext_B^1(L,B), which is zero. More explicitly, a morphism from the
self-extension representing eta to the split self-extension of B with
both outside maps equal to the given return map is precisely an O-linear
lift. This observation extends the preceding criterion to return maps
when all compatibility equations between coefficient maps are already
annihilated by J^2. It does not assert that an arbitrary coefficient
endomorphism of L, or arbitrary nontrivial coefficient relations, lifts.

Thus the new strict nilpotent ladder reaches full width and genuinely
changes the minimal resolution, but it does not constrain the coefficient
deformation. To escape this particular obstruction, a subsequent stage
must impose coefficient-map compatibility that obstructs some L
deformation, introduce terms changing the coefficient-resolution degree,
or otherwise leave the coefficient-splitting hypothesis. The nonzero
curvature and derived coefficient-homotopy interfaces recorded earlier
remain relevant for that purpose. No conclusion is made about arbitrary
mixed actions or arbitrary modules over R.

## Source locators and scope of the checkpoint

The ring, its source complete resolution, and the nonflat tensor
interface are in canonical notes
[nonsplit ring and tensor complex](2026-10-27-152939-nonsplit-products-and-the-nonflat-coefficient-complex.md)
and [two-sided coupling](2026-10-27-162644-two-sided-torsion-couplings.md). The nilpotent C3
seed proof is in
[matrix-seed construction](2026-10-27-162846-degree-zero-matrix-seeds.md), sections 1--2.
The coefficient resolution, regular-target vanishing, and exact
nine-dimensional first-Ext calculation are in
[coefficient End and Ext calculation](2026-10-27-135032-endomorphisms-and-self-extensions-of-the-nonreflexive-input.md).
That note records the underlying literature locators in
`references/items/arxiv/math-0410257v2/source/arxiv-source.tex`, lines
297--320, 426--445, and 483--544; its new End/Ext calculations retain
the canonical agent's constructing provenance.

No native calculation or data file supports this note; the formulas are proved in every stated homological degree. The result is a new explicit
construction-level obstruction, not a resolution of commutative ARC.

## 7. Nonfree coefficient summands retain the obstruction

Constructing provenance for this strengthening: root supplied the idempotent-compression argument below. It is a new `proved/agent` argument, not an independent audit.

Let Q be any R-direct summand of the constructed module M. By
Krull--Schmidt over B, its restriction has the form

    Q|_B = B^a direct_sum L^b

for some a,b>=0. If b>0, then

    dim_k Ext_R^1(Q,Q) >= 9.                            (19)

Here is why the nine-dimensional obstruction survives taking this
summand, without any assertion that its idempotent lifts through a
deformation. For N=B^p direct_sum L^q, the vanishing of all three
non-L/L blocks gives

    Ext_B^1(N,N)=M_q(Ext_B^1(L,L)).

The radical of End_B(L) annihilates Ext_B^1(L,L) on both sides. Indeed
the radical endomorphisms have internal degree one, whereas the whole
first-Ext space has degree zero and has no degree-one component. The
action of End_B(N) on this Ext space therefore factors through its
L-isotypic semisimple quotient M_q(k). In particular, for every eta the
class I_q tensor eta is central for the left and right End_B(N) actions:
both actions of a matrix A give A tensor eta. The other blocks do not
contribute, since Ext_B^1(B,L), Ext_B^1(L,B), and Ext_B^1(B,B) vanish.

For each eta, section 5 supplies a class xi_eta in Ext_R^1(M,M) whose
restriction is precisely this diagonal class on the L-block. Let e be
the R-idempotent with image Q. Pulling back and pushing out xi_eta along
the inclusion and projection of Q gives e xi_eta e in Ext_R^1(Q,Q).
Restriction to B commutes with these operations, so its restricted
class is the compression of I_48 tensor eta by the same idempotent.

Choose a B-decomposition of M adapted to Q. Centrality makes the
diagonal class invariant under this change of decomposition. Its
compression is consequently I_b tensor eta on Q's L-block and zero
on the B-free block. When b>0, projection onto one diagonal L/L entry
recovers eta. Thus the restriction image from Ext_R^1(Q,Q) contains a
nine-dimensional subspace, proving (19).

The same proof applies to every finite ladder covered by section 6
whose coefficient-deformation lifts restrict to the full diagonal
Ext_B^1(L,L) subspace. It excludes obtaining a rigid module by extracting
any summand with nonfree coefficient restriction. It makes no claim
about R-summands that are B-free, and no idempotent-lifting theorem is
used.

## 8. B-free summands have bounded Betti numbers and cannot be witnesses

Constructing provenance: root supplied this further argument, adapting
the bounded-rigid-syzygy mechanism in
[the bounded rigid-syzygy argument](../../homological-implications/notes/2026-09-13-050726-one-noncyclotomic-factor-and-rigid-self-ext-detection.md),
section 1. That earlier statement assumes self-injectivity. The
adaptation here instead assumes both ARC vanishings, proves that they
pass to syzygies, and requires no self-injectivity of the algebra.
The new argument is `proved/agent`, not independently audited.

First the B-isomorphism in section 4 is compatible with the finite
node filtration: apply its same chosen sections to every terminal-node
subcomplex. Thus the filtration of M with factors (5) is split over B,
including its successive short exact sequences. Reducing modulo m_B
therefore gives a genuine filtration over

    G=R/m_B R=A_D/(epsilon)

with factors E_0/epsilon E_0, two copies of E_1/epsilon E_1, and two
copies of E_2/epsilon E_2. Each of these E_s fibers has its exact
minimal G-free resolution of constant rank four, obtained by reducing
(1). The horseshoe bound consequently gives

    beta_n^G(M/m_B M) <= 4+8+8=20 for every n>=0.        (20)

Let Q be an R-direct summand of M that is free over B. Its reduction
Qbar is a G-direct summand of M/m_B M, so its G-Betti numbers also
satisfy (20). Every short exact sequence in a minimal R-free resolution
of Q splits over B: the initial target Q is B-free, and induction makes
each kernel a projective, hence free, B-module. Reducing this resolution
modulo m_B is thus exact. It remains minimal over G, because every
entry in m_R reduces to an element of m_G. Therefore

    beta_n^R(Q)=beta_n^G(Qbar)<=20 for every n>=0.       (21)

For completeness, the following general lemma explains why (21) is
sufficient.

**Bounded Betti ARC lemma.** Let C be a finite-dimensional algebra over
a field and let X be a finite C-module with bounded dimensions of its
minimal projective terms. If

    Ext_C^i(X,X)=Ext_C^i(X,C)=0 for every i>0,           (22)

then X is projective.

Write 0->Omega X->P->X->0 with P projective. Dimension shifting gives
Ext_C^i(Omega X,C)=0. Moreover, for i>=1,

    Ext_C^i(Omega X,Omega X)=Ext_C^(i+1)(X,Omega X)=0:

the last vanishing follows from the long exact sequence in the second
variable and the vanishings of Ext_C^i(X,X) and Ext_C^(i+1)(X,P).
Thus (22) passes to every syzygy, and in particular every syzygy is
rigid. Their dimensions are bounded because each is a submodule of a
bounded-dimensional projective term.

Over an algebraically closed field there are only finitely many rigid
module isomorphism classes of each fixed dimension: their orbits are
open in the representation schemes, which have finitely many
irreducible components. This is the representation-scheme argument
preserved in the cited source note. Bounded dimensions hence force
Omega^a X isomorphic to Omega^b X for some a<b.

If X were nonprojective, none of these syzygies could be projective.
Indeed finite positive projective dimension together with
Ext_C^{>0}(X,C)=0 would split the last nonzero step of a minimal
projective resolution: its last projective term lies in add(C), so
the corresponding identity extends to the preceding projective term.
This contradicts minimality.

Now put Y=Omega^a X and p=b-a>0. There is an isomorphism
phi:Omega^p Y->Y. Its class in Ext_C^p(Y,Y) is nonzero. If it were zero,
phi would extend to the preceding projective term in the resolution of
Y. Composing this extension with phi inverse would retract that term
onto Omega^p Y, making Y projective. This contradiction proves the
nonzero class, whereas (22), already propagated to Y, says it vanishes.

For an arbitrary ground field, extend scalars to an algebraic closure.
Both vanishings and the existence of a bounded-dimensional projective
resolution persist. Minimalization only removes projective summands,
so the required bound persists as well. The conclusion descends by
faithful scalar extension. This proves the lemma without a Gorenstein
or self-injectivity hypothesis.

Apply the lemma to the B-free summand Q using (21). Its regular-target
vanishing already follows from (16) by additivity. If all its positive
self-Ext groups vanished, it would therefore be projective. Together
with section 7 this proves:

    Every R-direct summand Q of M satisfying
    Ext_R^{>0}(Q,Q direct_sum R)=0 is projective.        (23)

The nonfree coefficient summands have the stronger first-degree lower
bound nine. For the B-free summands, the present argument excludes
all-degree self-orthogonality of a nonprojective summand; it does not
claim a first-degree lower bound. No classification or computation of
the actual R-summands is needed.

## Canonical implications

The adjacent-parameter ladder changes the minimal resolution and reaches the full graded width, but every nonprojective direct summand is excluded as an ARC witness. The coefficient deformation survives on summands with a nonfree coefficient part; B-free summands have bounded projective ranks. The same arguments apply to the finite triangular class of Section 6 whenever all coefficient deformation classes lift and the node fibers have bounded projective ranks. Arbitrary coefficient compatibility equations and perturbations changing coefficient-resolution degree are outside this class.
