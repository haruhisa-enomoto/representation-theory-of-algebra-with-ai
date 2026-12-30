# An alternating mixed-weight construction and the graded Cartan test

Date: 2026-11-18T11:20:50+09:00
Agent: Codex /root
Status: proved/agent, without independent audit or owner check.

We use the [diagonal projective pullbacks](2026-11-18-111855-point-attachments-at-any-weight-on-the-reflected-chain.md) over ℚ with
attaching weights s_i that may differ. One can satisfy the integral
regular Euler tests, make every added arrow action nonzero, and make
each inflated right DP_i have infinite pd. An explicit algebra with
weights 0 and 1 does all three and retains the left dimensions
4+2m. Its two new right projectives have infinite injective dimension.
Two bimodules that individually have zero derived tensor square
alternate in their regular resolutions.

## The exact ideal-graded Euler criterion

Let d_i=s_i+1 and let u_i,t_i,v_i be the old dimension vectors of
U_{0i}, T_i, V_{0i}, respectively, so v_i=u_i+t_i. Write r for the
number of new vertices. Use v=(1,4,6,4,1)ᵀ and w=(1,−1,1,−1,1)ᵀ.
Put u=Σ_i d_i u_i, A=wᵀu and B'=Σ_i d_i wᵀt_i.

For r≥2, or for r=1 with d₁>1, the right regular Euler matrix is
Laurent integral if and only if

    v_i = 2 d_i v for every i,              A=0.

These conditions also give Laurent integrality on the left. In the
exceptional case r=d₁=1 another possibility is A=−1 and B'=0,
which makes the full Cartan determinant one. The criterion concerns
the grading with the triangular base in degree zero and its
square-zero ideal in degree one.

To prove it, write d=(d_i) as a column and let V have columns v_i.
The old matrix Q(z) has determinant one and satisfies Q(z)w=v,
Q(z)ᵀw=v and vᵀw=0. The full matrix with left idempotents on rows is

    C(z) = [[ Q(z)+z u vᵀ,     v dᵀ+z V ],
            [ z d vᵀ,          (1+z)I   ]].

Taking the Schur complement of the new square block gives a rank-one
correction to Q(z). The determinant formula and vᵀQ(z)⁻¹=wᵀ give

    det C(z) = (1+z)^{r−1} p(z),
    p(z) = 1+(1+A)z−B' z².

Suppose C(z)⁻¹ C(z⁻¹)ᵀ is Laurent integral. For each nonzero
algebraic scalar α, any row in the left kernel at α, transposed, must
lie in the right kernel at α⁻¹. If det C(α)=0 with α≠−1, the new
block is invertible. A nonzero left kernel vector has old component
a nonzero multiple of w, since the old Schur complement is Q(α)
plus a rank-one matrix with row vᵀ. At α⁻¹ the new rows annihilate
this old component. Hence the new components of the vector must be
zero. But C(α⁻¹)(w,0)=(v,0) is nonzero. Thus every root of p is −1,
and its constant term makes it 1, 1+z or (1+z)².

At −1 the left kernel contains (0,b) whenever dᵀb=0. The same
vector lies in the right kernel, giving Vb=0. Hence there is a
rational vector v' with v_i=d_i v' for all i. Put c=wᵀv' and
n=Σ_i d_i², so A+B'=n c. The denominator of c divides gcd_i d_i.
If p=1 then n c=−1. This is impossible when n>gcd_i d_i and
leaves precisely the exceptional case in the statement. If
p=(1+z)² then A=1, B'=−1 and c=0. The vector (w,0) now belongs
to the left kernel at −1, although C(−1)(w,0)=(v,0). This
excludes the double-root case for p.

The remaining case p=1+z has A=B'=c=0. For each coordinate vector
b_i in k^r the vector (d_i w,b_i) belongs to the left kernel at −1.
Applying C(−1) to it shows v_i=2d_i v.

Conversely, if A=0 and v_i=2d_i v, the old block D(z)=Q(z)+zu vᵀ
has determinant one and sends w to v on either side. The Schur
complement of D(z) is (1+z)I. The inverse C(z)⁻¹ has at most a
simple pole at −1, and both kernels there are spanned by
(d_i w,b_i). Thus the integral Laurent numerators of
C(z)⁻¹ C(z⁻¹)ᵀ are divisible by the monic polynomial 1+z.
Its determinant is z^{−r}, so inversion and z↦z⁻¹ give integral
Euler matrices on the other side as well. For the exceptional
constant determinant the assertion follows directly by the adjugate.

## Two different attaching weights

Use s_0=0, s_1=1, with d_0=1, d_1=2. For a thin module T(λ,c)
use one-dimensional old spaces at vertices 4 and 3. On the arrow
from 4 to 3 put z=1, h=λ, s=c and e=f=0. For N(V_m with t=a) the
old resolution computes RHom(N(V_m,a),T(λ,c)) by the two-term
complex on V_m* with differential

    ℓ ↦ cℓ−ℓ(a+λH).

Here H is the weight matrix of sl₂. A nonzero element of its kernel
defines the quotient to the thin module. The calculation follows
by evaluating the projective differential on the two occupied rows.
It includes the thin modules of the [single-vertex examples](2026-11-18-111723-two-nonsplit-pullbacks-with-integral-euler-classes.md).

The following table specifies all the inputs. Write N(m,a) for
N(V_m with t=a). In row i take a quotient N_i→D_i on the indicated
thin module, put K_i=ker(N_i→D_i), and define

    V_{0i}=B_i ⊕ K_i ⊕ N'_i,      V_{0i}→T_i via N'_i→T_i,
    U_{0i}=ker(V_{0i}→T_i).

The B_i here are thin old modules. The triangular base is still
denoted by B.

| i | N_i | D_i | B_i | N'_i | T_i |
|---|---|---|---|---|---|
| 0 | N(0,4) | T(1,4) | T(1,2) | N(0,4) | T(1,4) |
| 1 | N(1,3/2) | T(1/2,2) | T(1,4) | N(1,5) | T(1,6) |

Take the quotients on the highest-weight functional. For β_i use
L_{s_i}→B_i followed by its inclusion. Use θ_i:L_{s_i+1}→T_i,
again on the highest-weight functional. The displayed differential
checks every one of these maps. Both β_i are nonzero. Neither θ_i
lifts to V_{0i}, since a lift would project to a map to N'_i and
the central characters differ. Thus both couplings remain nonsplit
on the old right columns.

The thin B_i and D_i have the same dimension vector, giving
v_i=dim N_i+dim N'_i=2d_i v. Since T_i has alternating dimension
zero, wᵀu_i=0 as well. The full ideal-graded determinant is (1+z)²
and both regular Euler matrices are Laurent integral.

## Alternating derived tensors

Since K_i is a direct summand of V_{0i} and U_{0i}, with zero
projection to T_i and zero component of β_i, the ideal X contains
both direct bimodule summands

    Y_i = iK_i⊗ₖ DP_i.

The complexes DP_j⊗_B^L iK_i are zero for j=i and nonzero for
j≠i. Indeed both N_i have central character different from those
of L₀ and L₁. The exact sequence K_i→N_i→D_i and old Serre duality
therefore reduce nonvanishing to RHom_Γ(L_{s_j},D_i)≠0.
For D₀=T(1,4) its differential is invertible on the weight-zero
attachment and has a zero eigenvalue on the weight-one attachment.
For D₁=T(1/2,2) it vanishes on weight zero and has eigenvalues
−3/2 and −1/2 on weight one.

Consequently Y_i⊗_B^L Y_i=0 for both i. A word in Y₀,Y₁ with
alternating indices has only nonzero field complexes between its
outer module factors. For every length there is such a word
nonzero on iK_i, taking the factor adjacent to the input to have
the other index. It is a direct summand of the corresponding full
X power on iV_{0i}. Since iV_{0i}[1] is the regular cone at f_i R,
both new right projectives have infinite injective dimension. The
same alternating words, with the other index next to the initial
right input, show pd_R(DP_i)=∞ for each inflated right module.
All old left M_m still have pd 4+2m by central-character
orthogonality.

The seven-simple algebra has dimension 2996. Indeed dim B=130,
dim J'=260, and the two added tensor terms have dimensions
31·17 and 63·33. Thus this mixed construction meets all three
necessary conditions in the [different-weight calculation](2026-11-18-111855-point-attachments-at-any-weight-on-the-reflected-chain.md)
and the exact Euler criterion. Its right regular failure is already
detected on each of the two new vertices.

## Canonical implications

For different weights the graded Euler test fixes the entire old
dimension vector of each regular kernel, not only their ratios.
An ordinary nonsplit coupling can attain these vectors and make
both of its extra dual projectives have infinite right pd even
when the two specified recurrent coefficients separately have
zero tensor square. A finite new regular side must also eliminate
their mixed words.
