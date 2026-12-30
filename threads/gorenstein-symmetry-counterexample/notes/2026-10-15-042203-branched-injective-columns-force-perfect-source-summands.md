# Branched injective columns force perfect source summands

Date: 2026-10-15T04:22:03+09:00
Updated: 2026-10-15T05:04:34+09:00
Agent: assistant (pi)
Status: proved/agent; not independently audited or owner-checked. The
source-rank argument below also closes the 61-dimensional input: both
regular dimensions are infinite.

## 1. Actual crossed data with two independent arrows

Work over any field k, with traversal-order path multiplication. Set

    S=k(0 --a_0,a_1--> 1 --b--> 0)/(ba_0,ba_1),
    c=a_0b,  t_0=a_1b,
    B=S/(t_0),       C=S/(c,t_0).

Thus dim S=7, gl.dim S=2, dim B=6 and dim C=5. Indeed
rad(e_0S)≅(e_1S)² and rad(e_1S) is the simple at 0, giving the stated
global dimension. The algebra C has radical square zero. Let L=D(e_0C) be the LEFT C-module with basis w at 0 and
v_0,v_1 at 1, and actions

    a_i v_j=δ_ij w,       b w=0.

Let N be a finite RIGHT C-module. Write r=dim Ne_0 and s=dim Ne_1.
Choose

    u_0,u_1∈Ne_1,       n∈(soc N)e_0,
    α=u_0b,             δ=u_1b.

Put K=L⊗_k N with these actual left and right actions. Adjoin x in corner
(0,0), define h(x)=t_0 and h(K)=0, and prescribe

    x a_i=w⊗u_i,
    b x=v_0⊗n+v_1⊗δ.                                  (1)

All other actions are those of K or consequences of the S-bimodule rules.
In particular

    c x=w⊗n,     x c=w⊗α,
    t_0 x=w⊗δ=x t_0.                                  (2)

These define an actual S-bimodule M=K⊕kx. For the mixed b,x,a_i identity,
(n a_i,δ a_i)=(0,0), since n is in the socle and ba_i=0. The other mixed
identities follow from the coordinate projections defining L and the
C-action on N. The crossed identity is zero if either input is in K;
for x,x it is the last equality in (2). Thus h is bimodule-linear and
m h(m')=h(m)m'. No action in (1) is freely chosen after constructing M.

Let E=(M→S) in degrees -1,0, with negative products zero, and let

    A=[[S,S],[M,S]]

have the actual pairings determined by h. Then

    dim A=22+3(r+s).                                    (3)

We distinguish upper vertices e_0,e_1 from lower vertices f_0,f_1 in A.
Write P_z=zA and S_z for their right projectives and simples. The upper
arrows are a_0,a_1,b, the lower arrows are c_0,c_1,d, and the regular
forward bridge is g:e_0→f_0, τ:e_1→f_1. The retained identities include

    g c_i=a_i τ,       τ d=b g,
    g x=a_1b,          x g=c_1d.                        (4)

The quotient A→C kills the lower vertices and takes the upper S to C.
A right C-module inflated along this map is denoted by a bar. In particular
bar N is an actual A-module, with the forward bridge and lower vertices
acting as zero.

The [finite-base conversion](2026-10-13-170816-finite-base-conversion-and-an-ordinary-seventeen-dimensional-model.md)
identifies finite id(_A A) with right perfection of DE, and finite id(A_A)
with left perfection of DE. If soc N has both vertices, the latter is
impossible: the RIGHT socle of K is sincere, so a perfect left dual would
be E[-1] by the opposite
[sincere-socle theorem](2026-10-13-171207-socle-extremes-and-the-failure-of-directional-negative-coefficients.md).
But H^0(DE)=DB has sincere LEFT socle, whereas H^0(E[-1])=K has left socle
only at 0. Thus

    soc N sincere  ⇒  id(A_A)=∞.                        (5)

The cited conversion and socle results are used at their recorded agent
proof levels, not independently audited here.

## 2. A source summand occurs in the first injective syzygy

Assume (α,δ)≠(0,0). Take β=δ when δ≠0, and β=α otherwise.
Let T be a direct summand of N such that

    (soc T)e_0=0.                                      (6)

Because C has radical square zero, (6) implies Tb=0. Such T includes the
Kronecker summands generated at 0 with socle at 1, and the simple L_1.
Let I_0=D(Ae_0), a right injective A-module.

**Source-summand theorem.** The actual inflated bar T is a direct summand of
Ω_A I_0. Consequently

    id(_A A)<∞  ⇒  pd_A(bar T)<∞.                       (7)

Here and below Ω is the syzygy from a minimal projective cover.

### The actual cover

The left socle of Ae_0 consists of:

- w⊗Ne_0 at lower vertex f_0;
- the subspace of k c⊕k t_0 at upper vertex e_0 whose coefficient pair
  annihilates (α,δ).

There is no other left-socle component. For example, the two a_i maps are
jointly injective on v_0⊗Ne_0⊕v_1⊗Ne_0; x is not in the socle because
left g takes it to t_0; and the upper b is not in the socle.

Put a=2-rank_k(α,δ), which is zero or one because β≠0. The projective cover
of I_0 is therefore

    P_e0^a ⊕ (D(Ne_0)⊗_k P_f0) → I_0.                 (8)

For ℓ∈D(Ne_0), its lower generator is the functional λ_ℓ with
λ_ℓ(x)=0 and λ_ℓ(w⊗z)=ℓ(z). If a=1 and δ≠0, write α=qδ and take c*
as the additional upper generator; it is nonzero on the socle vector
c-q t_0. If δ=0, take t_0* instead.

For clarity, some images of the lower generator are

    λ_ℓ x=ℓ(α)c*+ℓ(δ)t_0*,
    λ_ℓ c_i=(v_i⊗-)^*ℓ,
    λ_ℓ c_1d=ℓ(δ)x*,
    λ_ℓ(w⊗z_0)=ℓ(z_0)e_0*,
    λ_ℓ(w⊗z_1)=ℓ(z_1b)b*.                             (9)

These show directly that (8) is onto, also using t_0*g=x* when the
additional upper generator is t_0*. Denote its kernel by Z.

### A split projection onto bar T

Choose a C-linear projection π:N→T. Both n and δ have zero projection to
T, by (6). On the K-part in the lower projectives of (8), define

    ℓ⊗(w⊗z) ↦ ℓ(β)π(z).                               (10)

Set this map to zero on primitive x-components, the lower S-components,
and the upper projective summand. Restricted to Z, (10) is A-linear.
Here are the potentially nontrivial checks.

1. An x-component of a vector in Ze_0 has coefficient functional ξ with
   ξ(β)=0. If δ≠0, read its t_0*-coefficient in (9): K-components contribute
   only e_0*, and the possible upper cover contributes c*. If δ=0, read
   the c*-coefficient instead; the upper cover contributes t_0*. Thus the
   u_i terms in x a_i have zero image under (10).
2. A vector in Zf_0 has no lower identity component: the λ_ℓ in (8) are
   independent on w⊗Ne_0. Its lower components are combinations of
   c_0d,c_1d. Their x-products are w⊗n,w⊗δ, killed by π. The upper bridge
   components remain in the upper projective and are also killed.
3. A vector in Zf_1 has no lower c_i-component, because their images in
   (9) are an independent basis of D(v_0⊗Ne_0⊕v_1⊗Ne_0). Its remaining
   components lie in the upper bridge, which kills all K-generators.
4. On K, the upper arrows commute with π because π is C-linear; the
   forward bridge kills K. These checks account for all arrow actions.

Choose ℓ with ℓ(β)=1 and ℓ(Te_0)=0. Such ℓ exists because β≠0 lies in
the complementary summand of Ne_0. Then

    T → Z,       z ↦ ℓ⊗(w⊗z)                           (11)

is an A-linear inclusion: (9) vanishes on it, using ℓ(Te_0)=0 and Tb=0.
The composite of (11) with (10) is the identity. This proves the theorem,
with both the inclusion and projection retained.

In particular, when T≠0 the same assumptions make soc N sincere:
β supplies vertex 0 and soc T supplies vertex 1. Thus (5) already supplies
the opposite regular infinity; finite pd of bar T is a necessary condition
on the intended finite side, not a sufficient one.

## 3. Two source modules recur in their own resolutions

Put U=e_0C and V=e_1C, inflated as right A-modules. The following kernel
calculations hold for the data (1), even without δ≠0.

### The upper simple at 1

The radical of P_e1 has basis b,τ,bg, with bg=τd. Its projective cover is

    P_e0⊕P_f1 → rad P_e1,       (z,z')↦bz+τz'.          (12)

The kernel is generated by

- the two projective submodules a_0A,a_1A in the first component;
- K in the second component, which is bar N²;
- ρ=(g,-d).

The only attaching maps of ρ that can reach the source summands are

    ρ c_i=(a_iτ,0),
    ρ x=(a_1b,-v_0⊗n-v_1⊗δ).                          (13)

For a summand T satisfying (6), the second entry of ρx has zero T-projection.
Hence projecting the second component onto T² and killing the remaining
generators gives an actual split projection. Therefore

    bar T² is a direct summand of Ω_A² S_e1.            (14)

If N contains L_1, take T=L_1. Then S_e1 occurs in its own second syzygy
and has infinite pd.

### The upper projective of the radical-square-zero quotient

The cover P_e0→bar U has kernel generated by c and g. Its next cover is

    P_e0⊕P_f0 → Ω_A(bar U),       (z,z')↦cz+gz'.        (15)

The kernel is generated by a_0A⊕a_1A in the first component, K=bar N in
the second, and ρ'=(g,-c_0d). Here

    ρ' c_i=(a_iτ,0),
    ρ' x=(a_1b,-w⊗n).                                 (16)

Projection of the second component onto T again kills the attaching term.
Thus

    bar T is a direct summand of Ω_A²(bar U).           (17)

These generators exhaust the kernels, not just submodules: a_iA≅P_e1,
and dimensions in (12) and (15) give respectively 9+2 dim N and 9+dim N
for their kernels, exactly the dimensions of the displayed independent
source pieces and one attaching generator. The covers are minimal because
the top generators in (12) and (15) lie at distinct indicated vertices.

If N contains U, take T=U in (17). It proves pd_A(bar U)=∞. Combined with
Section 2, we obtain the uniform exclusion

    (α,δ)≠(0,0) and N containing L_1 or e_0C
    ⇒ id(_A A)=id(A_A)=∞.                              (18)

This is why deleting direct simple summands alone did not repair the first
branched construction: replacing them by the quotient projective e_0C
leaves a different recurring source summand.

## 4. Closed 34- and 43-dimensional inputs

For N=e_1C⊕L_1², take generators q at 1 and qb at 0 for e_1C, with the
two simple generators z_1,z_2 at 1. For example, over any field set

    u_0=2q+z_1,       u_1=q+z_2,       n=qb.

Here δ=qb≠0, so (18) proves both regular dimensions infinite. The dimension
is 34. The same exclusion holds for every choice of u_0,u_1,n with
u_1b≠0, not just these scalar values.

For N=e_0C⊕(e_1C)², use p at 0 for e_0C and q_0,q_1 at 1 for the other
two generators. Taking

    u_0=q_0,       u_1=q_1,       n=θ q_0b

gives the 43-dimensional changed coefficient. It has no direct L_1
summand, but (18) applies through e_0C, for every field and θ. In particular
its intended finite side is also structurally infinite. Adding components
of the e_0C-socle to u_0,u_1 does not evade (18).

A separate preceding 34-dimensional probe used the semisimple
N=L_0⊕L_1³. Here δ=0, so Section 2 does not apply. Nevertheless its first
injective cover is P_e0²⊕P_f0→I_0, generated by c*,t_0*,w*. In its kernel,
the three copies of L_1 in the lower K-part receive incoming radical images
only from the primitive x, namely span{u_0,u_1}. The lower c_i-components
cannot occur in the kernel at f_1, and the upper bridge kills K. A complement
of span{u_0,u_1} therefore splits off a copy of S_e1. Formula (14) supplies
the recurring S_e1, so this intended finite side is infinite as well.
Its opposite infinity follows from (5). This argument covers all u_i and
n for this fixed semisimple N; it is not a conclusion from the eight probes.

## 5. The actual two-arrow perfect cone

There is also a useful positive finite-pd object; it is not a finite regular
side. For every input in Section 1 the following is an actual projective
resolution of an upper B-module Q:

    0 → P_f1 → P_e1⊕P_f0² → P_e0² → Q → 0,

    z ↦ (τz,-c_0z,-c_1z),
    (z,z_0,z_1) ↦ (a_0z+gz_0,a_1z+gz_1).              (19)

Equation (4) makes the adjacent composite zero. The first map is injective:
τ detects the lower S-part, and c_0,c_1 are jointly injective on K's row at
1. The cokernel is obtained from B-projectives by imposing
u a_0+v a_1=0, so it has dimension vector (3,3,0,0). Dimension counting then
proves exactness in the middle.

More explicitly, Q has u,v,w at upper 0 and z_0,z_1,z_2 at upper 1, with

    u a_0=-z_1,   u a_1=z_2,
    v a_0=z_0,    v a_1=z_1,
    z_0 b=w,

and all other radical actions zero. Thus pd_A Q≤2. There is an actual
short exact sequence

    0→S_e0→Q→bar T_2→0,                               (20)

where S_e0 is kw and T_2 is the Kronecker module of dimension (2,3).
Consequently bar T_2 has finite A-pd iff S_e0 does. The surviving arrow
matrices in (19) cannot be reduced to the one-arrow splitting of claim119.
This is a genuine finite object, but it does not resolve DA.

## 6. Source Euler integrality precedes another resolution search

The actual right Cartan matrix, ordered e_0,e_1,f_0,f_1, is

    C_A = [ 3    2    3  2 ]
          [ 1    1    1  1 ]
          [ r+1  s    3  2 ]
          [ 2r   2s   1  1 ].

Put

    F = [ 2-r   2-s  ]
        [ 1-2r  1-2s ],        det F=3(r-s).

Because the source Cartan [[3,2],[1,1]] is unimodular, the row lattice of
C_A consists exactly of pairs (z,z') with z'-z in the row lattice of F.
The transpose has the analogous description using F^t. Thus equality
of the regular Cartan lattices is equivalent to equality of these two
smaller row lattices. A source module T of dimension vector (m,n) can have finite A-pd
only if (-m,-n) lies in that latter integral lattice. The
[regular Cartan-lattice obstruction](2026-10-14-072344-cartan-lattices-close-the-initial-deletion-and-isolate-a-third-cosyzygy.md)
is only a necessary test: equality of those lattices alone does not test
this required source module.

Let T_m be the Kronecker module with basis p_0,...,p_(m-1) at 0 and
z_0,...,z_m at 1, defined by

    p_i a_0=z_i,      p_i a_1=z_(i+1),      z_i b=0.

Take N=T_m⊕V^v with v≥1, so r=m+v and s=r+1. Direct inversion gives

    (-m,-m-1) F^(-1)=((2v-1)/3,(2-v)/3).              (21)

The regular Cartan-lattice test in this family requires 3|r: entries of
F^t F^(-1) include 1+r(2r-1)/3 and r(2r+1)/3, and all entries become
integral when 3|r. The source condition (21) requires v≡2 mod 3.
Jointly they require m≡1 mod 3.
In particular the 43-dimensional N=T_2⊕V passes the regular lattices but
fails the source test with row (1/3,1/3). By Section 2, every such input
with δ≠0 has infinite left regular dimension; (5) gives the other infinity.
The bounded simple-at-0 probe did not establish this conclusion.

The smallest m allowed by these two tests is m=1 with v=2, already excluded
by (18). The next is m=4,v=2. This observation is a necessary-condition
filter, not a proof of finite pd or a claim of a minimal possible counterexample.

## 7. Relation-space rank forces a larger source to recur

Let T be a nonzero direct summand of N, with (soc T)e_0=0, generated at
vertex 0. Put p=dim Te_0 and q=dim Te_1. Write A_i:Te_0→Te_1 for its
actual two arrow maps and

    R=ker[(A_0,A_1):(Te_0)²→Te_1],      t=dim R=2p-q.

The map is onto because T is generated at 0. In a chosen basis of R,
write its coordinate projections as C,D:R→Te_0. Put

    ℓ=dim(im C+im D),       κ=2t-ℓ.

**Relation-rank theorem.** If κ>0, then pd_A(bar T)=∞. In particular,
2t>p, equivalently 2q<3p, suffices. This assertion does not require
(α,δ)≠(0,0); that hypothesis is needed only to put T into Ω I_0.

### Removing the projective relation modules

The cover P_e0^p→bar T sends its generators to a basis of Te_0. Each
relation (C_j,D_j)∈R gives a map P_e1→Ω(bar T) with generator

    ∑_h(C_jh a_0+D_jh a_1) in the h-th copy of P_e0.

Together these maps embed P_e1^t. Injectivity follows on each of the
four basis elements e_1,b,τ,bg from the independence of the relation
vectors. Let H be their cokernel. Thus

    0→P_e1^t→Ω(bar T)→H→0.                             (22)

This is a projective kernel, not a claim that Ω(bar T) splits. The actual
module H has vertex spaces

    H_e0=Te_1,    H_e1=0,
    H_f0=Te_0⊕Te_1,    H_f1=Te_1.

Its nonzero arrow actions are

    c_i: (z,z')↦A_i(z),       d:z'↦(0,z'),
    g:z'↦(0,z'),             x:(z,z')↦A_1(z).          (23)

All K-generators act as zero. These formulas follow from the quotient in
(22), and retain the actual maps A_0,A_1.

A minimal cover of H uses P_f0^p and P_e0^a, where
 a=q-rank A_1. Let Z be its kernel. The part of the top of Z at f_1 is
exactly R, represented by

    σ_j=∑_h(C_jh c_0+D_jh c_1)

in the P_f0^p part of this cover. The remaining f_1-vectors are the upper
bridges in P_e0^a; they are generated by its upper a_i-vectors and do not
belong to the top. No lower f_0-identity component is in Z, because those
components map independently to Te_0⊂H_f0.

Consequently a minimal cover of Z contains P_f1^t mapping to the σ_j.
Let W be its kernel, so W=Ω² H. Its projection to the identity components
of P_f1^t is zero. Indeed the σ_j are independent in the lower c_i part
at f_1, whereas all images at f_1 from the other projective summands lie
in the UPPER bridge. For an upper generator this uses x a_iτ=0 and Kτ=0;
for a lower f_0-generator it uses (c_i d)c_j=0. Thus no other component
can cancel a nonzero combination of the σ_j there.

### The retained split summand in W

The K-part of P_f1^t is N^(2t). On this part the map to Z is precisely

    Δ_N:N^(2t)→N^p,
    (z_j0,z_j1)_j ↦ (∑_j C_jh z_j0+D_jh z_j1)_h.      (24)

It is the scalar relation-projection matrix tensored with the actual
right C-module N. Its kernel contains bar T^κ. Choose a constant linear
retraction onto the kernel of that scalar matrix and the C-linear
projection N→T. Their composite on the P_f1 K-components, zero on all
other components, defines a retraction W→bar T^κ.

This map is A-linear, not merely a vector-space retraction. On K it
commutes with the C-action. There are no P_f1 identity components in W.
The only other P_f1 components can be multiples of d; their x-products
are v_0⊗n+v_1⊗δ, whose T-projections vanish by (6), and d c_i=0. Hence
no arrow entering the K-components violates the projection. The natural
inclusion of the scalar kernel tensored with T lies in W by (24), and
the composite is the identity. This proves

    bar T^κ is a direct summand of Ω² H.                (25)

If d=pd_A(bar T) were finite, (22) would give
pd H≤max{d-1,1}. The nonzero summand (25) would require pd H≥2 and
 d≤pd H-2≤d-3, a contradiction. This proves the relation-rank theorem.

For T=T_m with m≥2, t=m-1 and ℓ=m, so κ=m-2. In the model (23),
there is no P_f1 d-component in W either; thus in this particular case
bar N^(m-2) itself splits off. Only the T-summand is needed above.
In particular every T_m with m≥3 occurring in N is excluded, independently
of the endpoint couplings. Increasing m does not evade the obstruction.

## 8. The remaining source types and the uniform active-cycle exclusion

First, finite pd_A S_e0 is incompatible with either regular side being
finite, for every input of Section 1. If r=s, the rows of F lie on the
line k(1,1), so (-1,0) is not even in their rational span. If r≠s,
finite pd S_e0 would require

    (-1,0)F^(-1)=((2s-1)/(3(r-s)),(2-s)/(3(r-s)))

to be integral. The two numerators combine to 3, so |r-s|=1 and s≡2
mod 3. Modulo 3 the row space of F is then span(1,0), while that of F^t
is span(2,1) or span(1,2). The two integral lattices differ, excluding
both finite regular sides by the regular Cartan-lattice obstruction.
This is a congruence of integer Euler lattices, not a characteristic-three
assumption. The same conclusion follows from finite pd_A S_f0, since
its required difference vector is (1,0) instead of (-1,0).
In view of (20), an occurrence of T_2 in Section 2 therefore also
contradicts finite id(_A A), without restricting the other source summands.

Here is an elementary relation-space decomposition which completes the
source analysis without assuming an algebraically closed field. For an
indecomposable T generated at 0 with socle only at 1, put
 U_0=im C+im D⊂Te_0. If U_0 is proper, choose Te_0=U_0⊕J. Because
R⊂U_0² and Te_1=(Te_0)²/R, this is an actual module splitting

    T ≅ (U_0,U_0²/R) ⊕ (e_0C)^(dim J).

Indecomposability therefore forces T=e_0C, unless U_0=Te_0. In the
latter case ℓ=p≤2t. If equality holds, the two coordinate projections
R⊕R→Te_0 give a vector-space isomorphism; a basis of R then splits T
into t copies of the module with two generators and the single relation
p a_0+q a_1=0. This is T_2. Indecomposability gives t=1. In every other
case κ=2t-p>0 and Section 7 applies.

Finally, any C-module decomposes as follows. Split b:Ne_1→Ne_0 into its
nonzero isomorphism part; because all length-two paths vanish, this gives
summands (e_1C)^v. On the remaining b=0 part, split off the common kernel
of a_0,a_1 at 0 and a complement to their images at 1. These give simple
summands L_0 and L_1. The rest is generated at 0 with socle only at 1,
and can be decomposed into indecomposables. All splittings described here
are splittings of the actual modules, not dimension-vector identifications.

It follows that

    (u_0b,u_1b)≠(0,0) and soc N sincere
    ⇒ id(_A A)=id(A_A)=∞.                              (26)

Indeed a nonzero socle at 1 supplies L_1 or one of the T-types just
classified. Section 2 forces it perfect under a hypothetical finite left
regular dimension; Sections 3, 7 and the T_2 Euler argument contradict
that. Equation (5) supplies the opposite infinity.

For example, over F_5 take N=T_4⊕V² and

    u_0=q_0+z_4,       u_1=q_1+z_0,       n=2 q_0b.    (27)

This actual 61-dimensional context has equal regular Cartan lattices and
its required T_4 has integral projective Euler row (-1,0,1,0). Nonetheless
(25) puts T_4² in Ω² H, so both regular dimensions are infinite. The
nonterminating prefix was not its infinity proof. The same exclusion holds
for every field and compatible coupling with a nonzero right cycle action
and sincere right negative socle, not only this parameter value.

This theorem does not cover the cases u_0b=u_1b=0 or a right socle supported
only at 0. Those cases lose respectively the split injective projection
or the fixed opposite-socle obstruction. A new attempt must change one of
these mechanisms or the base/left coefficient, rather than enlarge the
Kronecker source in the excluded class.

### A separate one-sided obstruction when n is proportional to δ

Suppose r>0 and n=θδ. In the cover (8), with both c*,t_0* included if
α=δ=0, each lower projective has the kernel vector

    c_0d-θc_1d.

It is killed by x,c_0,c_1. The projection which reads its c_0d coefficient
and kills the other components is A-linear on the cover kernel. No lower
c_i-component occurs in that kernel at f_1, as in Section 2; right g on
a primitive x produces c_1d, not c_0d. Thus

    S_f0^r is a direct summand of Ω I_0.                (28)

If id(_A A) were finite, S_f0 would have finite pd, contradicting the
regular Cartan-lattice implication proved above. Hence

    r>0 and n∈kδ  ⇒  id(_A A)=∞.                       (29)

This conclusion is one-sided; it does not assert the opposite infinity
when soc N is nonsincere.

A changed input over F_5 uses N=T_3, n=0, u_0=z_3, u_1=2z_0. Its
right cycle actions vanish and its right socle is only at 1, so (26)
does not apply. The row e_0M is the actual nonsplit regular Kronecker
pencil (I,J), J^4=2I, containing N with one-dimensional quotient. Its
ordinary context has dimension 43 and equal regular Cartan lattices.
But (29) already makes its LEFT regular dimension infinite. The right
regular dimension is not established; the possible opposite orientation
would require an actual finite resolution, not a longer unknown prefix.
Do not replace that full row by N plus a simple module.

## 9. Computation scope and provenance

The proofs above are written module arguments and do not depend on QPA.
The exact probes used qpa-rust 0.2.1; the session preflight passed. The
shared guide still displayed the 0.2.0 pin, and this session changed no
backend or dependency. SymPy was used only for integer Cartan lattices.
All scripts and outputs are disposable under

    .research-scratch/gorenstein-symmetry-counterexample/
      2026-10-15-branched-injective-columns/

The completed scopes were:

- Eight specified GF(2) semisimple-N couplings, r=1,s=3, testing right
  injectives 0 and 1 through four. All sixteen answers were None.
- One GF(5) 34-dimensional nonsemisimple-N input, with right injective
  pds [None,None,1,2] through four. Its first I_0-syzygy decomposed into
  S_f0, S_e1² and a module of dimension vector (2,2,3,2).
- One GF(5) 43-dimensional N=U⊕V² input, with the same bounded right
  injective pd list. Its first I_0-syzygy contained U³. The simple at 0
  and two other syzygy-summand types had no finite pd through five.
- One GF(5) N=T_2⊕V input, with no finite simple-at-0 pd through six.
- The exact GF(5) 61-dimensional input (27), testing bar T_4 through four.
  A later exact decomposition of Ω² H from (23) returned two summands
  isomorphic to T_4; this used QPA's isomorphic_to, not just profiles.
  The all-field proof is (24)–(25), not that finite decomposition.
- The changed zero-cycle T_3 input over GF(5), with the two injective lists
  [None,None,1,2] and [2,2,None,None] through four. Its first right
  injective syzygy contains S_f0³, in agreement with (28). An opposite
  injective syzygy was decomposed as a diagnostic, without a right regular
  infinity conclusion. Equal profiles were not treated as isomorphisms.
- Six single-simple sources over GF(5), all of dimension 25: N=L_0 with
  n=0 or its basis vector, and N=L_1 with (u_0,u_1)=(0,0),(1,0),(0,1),(1,1).
  Both injective lists were computed through five. None gave a certified
  finite regular side. These six prefixes do not classify all zero-cycle data.

The initial semisimple-N pilot completed all four right injectives and
three left injectives before timing out at 120 seconds. Its interrupted
opposite list is not a completed batch. A separate lazy-resolution probe
computed six nonzero projective terms, degrees 0–5, for its first right
injective. Neither observation proved infinity. An initial scalar-syntax
error was corrected to the documented scale_left API before obtaining any
algebra result; its metadata-only output was preserved.

No data/ files were produced. No independent mathematical audit was run.

## Canonical implications

Record the source-summand theorem and the uniform exclusion (26) as one
branched-family result. The 34-dimensional inputs, both specified
43-dimensional families, and the 61-dimensional endpoint-coupled input
have two infinite regular sides. No larger Kronecker source or change of
couplings within (26) can rescue them. Retain (19) as an actual finite
projective resolution, not as control of a regular dual.

The rank mechanism retains an actual projective kernel, relation matrix,
and split syzygy projection; it is not an inference from equal module
profiles. The zero-right-cycle and one-vertex right-socle cases remain
outside the uniform exclusion, as do other bases and left coefficients.
No qualifying finite regular side is known; all four counterexample-goal
tasks remain pending.
