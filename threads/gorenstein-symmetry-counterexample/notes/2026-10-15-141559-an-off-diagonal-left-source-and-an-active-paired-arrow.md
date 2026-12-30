# An off-diagonal left source and an active paired arrow

Date: 2026-10-15T14:15:59+09:00
Agent: assistant (pi)
Status: proved/agent; not independently audited or owner-checked.
Scope: both regular infinities for the doubled-U coefficient of135153;
a changed indecomposable coefficient with an active paired right arrow,
right regular infinity, and a still-unresolved possible finite left side.
The two ordinary algebras have the same dimension48 and Cartan matrix,
but different actual actions.

Subsequent status (2026-10-15T15:02:02+09:00): the partial-reverse
input is now [excluded in characteristic5](2026-10-15-150202-a-certified-third-injective-source-in-characteristic-five.md)
by a certified third injective source. A further
[corrected paired projection](2026-10-15-155256-corrected-paired-projections-and-the-residual-tau-top.md)
(2026-10-15T15:52:56+09:00) closes the same input over EVERY field.
The failure of the second-kernel graph criterion proved below is unchanged.

## 1. The doubled coefficient has a thirteen-dimensional left source

Use precisely (10) of
[135153](2026-10-15-135153-unpaired-matrix-projections-and-the-persistent-left-source.md):
N=U², U=e_0B/k a_2, with p_j a_i=q_ij,q_ij b=s_ij,
Φ_1p_0=s_00,Φ_1p_1=p_1+s_11,
Φ_2p_0=p_1+s_10,Φ_2p_1=p_0,
n=s_00,u_0=q_10,u_1=q_11,u_2=q_01.
Left regular infinity is already proved there.

Let I=D(f_1A), a LEFT injective. Its minimal cover is E_0^4,
E_0=Ae_0, indexed by j=(i,t) for the four functionals v(s_it)^*.
In column j the nonzero images, besides the generator image, are

    b_j ↦ v(q_it)^*,
    (a_i b)_j ↦ v(p_t)^*,
    x_j ↦ d^* if j=(0,0),
    v(s_it)_j ↦ f_1^*.

The other upper cycles and negative basis vectors map to zero.
Consequently H=ΩI has vector (10,0,27,23). Its upper vertex-zero
space is the cycle space with the two equations

    coeff((a_0b)_(0,t))+coeff((a_1b)_(1,t))=0, t=0,1.    (1)

There is no upper vertex-one space. Its lower vertex-zero space consists
of all w(N e_0) in the four columns and the three x_j with j≠(0,0).
The lower vertex-one space is the corresponding negative hyperplane
whose sum of the four diagonal v(s_it) coefficients is zero.

Take j=(0,1) and

    B=(a_1b)_j ∈H.                                    (2)

This is a genuine top at upper0: it is an off-diagonal free coordinate
in (1), while images from lower0 under g have only paired a_2b
coordinates. The submodule it generates has basis B,
v(s_10)_j,v(s_11)_j,w(s_10)_j,w(s_11)_j, with

    xB=w(s_11)_j,
    v(p_0)B=v(s_10)_j, v(p_1)B=v(s_11)_j.

Thus it is the quotient Y of E_0 of vector (1,0,2,2) with

    v(p_0):1↦(1,0), v(p_1):1↦(0,1), x:1↦(0,1),
    c_0=1_2, c_1=diag(0,1), c_2=[[0,1],[1,0]],

and all other radical actions zero. These are left actions, expressed
as maps from the component at an arrow's target to that at its source.

Let T=ker(E_0→Y). A complete basis is

    e_0: a_0b,a_1b,a_2b; e_1: b;
    f_0: h=x-w(p_1), w(s_00),w(s_10),w(s_01),w(s_11);
    f_1: v(s_00),v(s_10),v(s_01),v(s_11).               (3)

The actions include

    gh=a_2b, dh=v(s_00),
    x a_0b=w(s_10), x a_1b=w(s_11), x a_2b=w(s_01),
    v(p_t)a_0b=v(s_0t), v(p_t)a_1b=v(s_1t),
    v(p_t)a_2b=0.

On the negative socle vectors c_0 is identity, c_1 kills copy0 and
fixes copy1, and c_2 interchanges the copies. These specify all nonzero
actions together with a_i b. The vector of T is (3,1,5,4).

## 2. Actual section and retraction in the whole second kernel

Choose the next minimal cover of H to include E_0^B→H, generator↦B.
The inclusion of T into that E_0 coordinate is a section into ΩH,
because T is exactly the kernel of E_0^B→AB≅Y.

For a retraction from the whole ΩH, retain the E_0^B coordinate,
send x to h=x-w(p_1), kill w(p_0),w(p_1), and retain every other
coordinate of (3). The E_0 identity coefficient is zero by minimality.
Both v(p_0),v(p_1) coefficients are also zero on ΩH, as follows.

The chosen upper top B is the unique upper cover coordinate that can
produce v(s_10)_j or v(s_11)_j. Other upper tops can be chosen with
zero B coefficient in (1). There is no E_1 cover, since e_1H=0.
Lower F_0 cover coordinates contribute under d only v(s_00) in their
respective columns, never these two vectors. Lower F_1 top representatives
can be chosen with both coefficients zero, because the two vectors are
already radical images of B. Hence reading these two coordinates in the
cover equation forces both selected v(p_t) coefficients to vanish.

The proposed retraction is therefore A-linear on the WHOLE kernel.
A c_i could enter a deleted w(p_t) coordinate only from an absent
v(p_t) coordinate. The g,d actions kill w(p_t), and x of an upper cycle
lies in the retained negative socle. The remaining actions in (3) are
unchanged. Its composite with the section is1_T. Thus

    T | Ω²D(f_1A),
    Euler_left(T)=(3,-1,-3,5)/4.                       (4)

The last row is computed using C_48^t, where C_48 is exactly the matrix
in135153. It is nonintegral, so pd T=∞ and id(A_A)=∞. Together with
the earlier matrix graph this excludes the doubled-U input on BOTH sides,
over every field. No indecomposability test or resolution prefix is used
as the infinity proof, and no scalar is inverted in the section.

## 3. Changed coefficient with a partial reverse action

Keep the same three-arrow S and B, but take the following right B-module:

    N e_0=<p_0,p_1,p_2,s_0,s_1,s_2>,
    N e_1=<q_0,q_1,q_2,q_3>,
    p_i a_0=q_i, p_i a_1=q_(i+1),
    q_i b=s_i for i<3, q_3 b=0,
    p_0 a_2=q_3, p_1 a_2=p_2 a_2=0.                  (5)

Other actions vanish. The paired right arrow is now NONZERO, while its
b-product is zero as B requires. Define two radical B-endomorphisms by

    J_0p_i=s_i, J_1p_i=s_(i+1 mod3),

and zero on the q_i,s_i. Set

    Φ_0=1, Φ_1=1+J_0, Φ_2=1+J_1,
    n=s_0, u_0=q_3, u_1=u_2=q_0, h(x)=a_2b.           (6)

The paired compatibility is Φ_2n=s_0=u_2b. The unpaired products are
not imposed as additional Peiffer identities. In the ordinary presentation
v(p_0)a_1=v(p_1)a_0 and v(p_1)a_1=v(p_2)a_0 are retained, as is
v(p_0)a_2=v(p_2)a_1. The reverse lift is dx=v(p_0)a_0b.

The ordinary regular-row construction is finite-dimensional:
dim S=9, dim N=10, dim M=21, and dim A=3dim S+dim M=48.
Its right projective vectors are again

    (4,3,4,3),(1,1,1,1),(7,4,4,3),(6,4,1,1).           (7)

Equal vectors do not identify this algebra with the excluded doubled-U
algebra: (5) has an active right a_2, a one-dimensional kernel of right b,
and an indecomposable coefficient.

The right socle of N contains the three s_i at0 and q_3 at1. The
[sincere-socle test](2026-10-13-171207-socle-extremes-and-the-failure-of-directional-negative-coefficients.md)
therefore obstructs LEFT perfection of D(M→S): it would force
D(M→S)≅(M→S)[-1] on that side, hence DB≅K as left modules.
But soc(_B K)=w(N) lies only at0, while soc(_B DB) meets both vertices.
The ordinary conversion gives

    id(A_A)=∞.                                        (8)

Thus the possible finite side here is LEFT, in the original orientation.

## 4. Why the full matrix graph criterion does not settle the new input

Every B-endomorphism of N in (5) is scalar on the top p-space, the
q-space and the s-space. Indeed equality of the a_0 and a_1 images at
q_1,q_2 forces the top matrix to be scalar; the endpoint equations force
the remaining off-diagonal entries to vanish. Then b determines the
s-space matrix. The only freedom is an arbitrary map from the p-space
to the s-space. The a_2 action is compatible with all these maps. Hence

    End_B(N)=k1⊕Hom_k(<p_0,p_1,p_2>,<s_0,s_1,s_2>),

with square-zero radical. In particular N is indecomposable over every
field. The maps J_0,J_1 are independent, already by their values at p_0.

Here W=N⊗D(Ne_1)=N^4 and the operators of claim136 are
Δ_1=J_0⊗1, Δ_2=J_1⊗1. If a map T→W admits a left inverse then
T is a sum of copies of N, by Krull–Schmidt. For maps f_i:N^t→N^4,
write each component as scalar plus radical. Since radical products
vanish, Δ_1 f_1+Δ_2 f_2=0 forces every scalar component of both f_i
to vanish, by independence of J_0,J_1. Therefore no πf_j can be an
identity on a nonzero T. The graph criterion cannot extract a source here.

This is an eligibility result, NOT a converse to claim136 and NOT a
finite-side certificate. Other summands or positive-coordinate attachments
in the actual injective kernels still have to be analyzed.

## 5. Exact probes and current target

For the doubled-U algebra, the actual first left kernel was computed over
GF(5) as (10,0,27,23), top (7,0,3,10); its decomposition returned one
indecomposable. Its integral Euler row (7,-4,3,-6) was inconclusive.
The source in (3) was then independently constructed. Exact QPA0.2.1
checks over Q, GF(2), GF(3), GF(5), GF(7) verified T≅ΩY and invertible
Hom composites into the second left injective kernel. The written maps
prove (4) over all fields; the finite list is only a check.

For (5)–(6), the implemented field is GF(5). The actual first RIGHT
I_1 kernel has vector (25,15,12,8), top (13,0,0,8), socle (12,3,8,0).
Thus its obvious lower P_0 tops and upper S_1 tops are absent in this
probe. Right injective pds through six are [None,None,1,2]. Neither
those cancellations nor these bounded outputs give a finite LEFT regular
bound. The subsequent 150202 certificate, not these bounded outputs,
excludes GF(5). No opposite run was needed for the structural obstruction (8).

Ignored scripts in 2026-10-15-independent-regular-lifts/:
three_arrow_double_U5.py, three_arrow_double_U5_left_source.py,
and three_arrow_partial_reverse_preprojective.py. The new source module
is distinct from the closed dimension44 projective-plus-two-simple input,
the full-reverse preprojective scratch input, and the doubled-U input.
No data/ files or durable computational package were produced.

## Canonical implications

Close the doubled-U dimension48 input on both sides. The replacement
(5)–(6) retained an unresolved possible finite LEFT side at this checkpoint;
150202 subsequently closes characteristic5, and155256 closes every field.
The latter changes the actual paired right-arrow action for a new input;
its earlier certificate must not be transferred by dimension alone.
No qualifying finite regular side, GSC counterexample, or completed goal
task is established.
