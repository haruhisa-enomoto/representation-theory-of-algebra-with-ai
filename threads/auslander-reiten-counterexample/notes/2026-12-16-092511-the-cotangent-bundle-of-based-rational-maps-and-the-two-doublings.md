# Why the commutator is a cotangent bundle and the comparison is a fixed point problem

Date: 2026-12-16T09:25:11+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

Start with a rational function H(z) realized by a finite linear system. There are two ways to double its length, H(z²) and H(z)². A delay zⁿ is a coincidence of the two maps in every characteristic. A geometric problem with just these two maps is visible already in the dimensions. For scalar input, the source has dimension 2n+1 and the target has dimension 4n+1. The [commutator used in the all-field proof](2026-12-12-111932-one-commutator-compares-the-lengths-over-every-field.md) supplies exactly the missing directions, as **cotangent vectors to the based rational map** H−H(0).

Three facts make this observation useful.

* In the scalar case the first doubled system gives birational coordinates on the enlarged source. The inverse is even and odd separation of the numerator and denominator. The zero section is the locus of even presentations. This works integrally, including in characteristic two.
* Insertion of one delay preserves the tautological one-form. At fixed initial value it is the unique cotangent extension with two specified normal evaluations zero. The two second-power tests in the deletion proof are precisely these evaluations, up to sign.
* The two derivatives give a matrix pencil. If the two weights are x and y and d=|x−y|, its determinant in the normalization below is, up to an overall sign,

      det(dR − t dD) = 1 − 2t                  if d=0,
                        t^(2d) (1 − t)         if d>0.

  Here we keep the input framing fixed, before dividing out the change of root basis. At different weights that change of basis accounts for the entire factor 1−t. At equal weights 2 is the derivative of squaring. The result measures all twists of the comparison at once.

## 1. The two spaces and two maps

Work with finite free modules E (the root) and B (the state) over a commutative ring, with column vectors. The assertions local for changes of bases extend to finite projectives. Write

    W = (r,b;c,d) : E ⊕ B → E ⊕ B,       H(z) = r + z b(1−zd)⁻¹c.

Require W invertible. A state change of basis acts on d by conjugation, c on the left and b on the right by the inverse. We keep E fixed. Call the system minimal on the open set where the columns dⁱc generate and the rows bdⁱ jointly give a split injection locally. There the state quotient has elementary charts. Choose a basis among the input columns and use it as coordinates. There is no state stabilizer, and the choice gives a local product with GL(B). All length marks used below belong to this open set.

A covector on the space with r fixed has the form

    λ = tr(P δd) + tr(m δc) + tr(δb Z).

The condition that it vanish on all state changes with infinitesimal generator L is

    0 = tr(L ([d,P] + cm − Zb))    for all L.

Thus the moment equation is [d,P]=Zb−cm. On the stated open locus modulo state bases this is exactly the relative cotangent bundle over the r-coordinate, by the local products. We have chosen the lift of the tautological form with no δr term. There is also the usual framed Jordan quiver description with two copies of E as framing, i=(c,Z), j=(m,−b), so [d,P]+ij=0. Reachability implies the ADHM stability condition and observability implies its dual. For the classical complex ADHM convention see [Szabo, § on the ADHM quiver](https://arxiv.org/abs/1507.00685v2), local TeX `references/items/arxiv/1507.00685v2/source/arxiv-source.tex` lines 923–956. The elementary calculation here needs no instanton correspondence.

Write W₁ and W₂ for W on E and the indicated copy of B in E⊕B⊕B. The following two maps to doubled systems use the same covector. Put

    V = Zr + Pc,     w = rm + bP,       p : E → E ⊕ B ⊕ B,
    R(e,s,t) = (r(e+ms)+bt−ws, c(e+ms)+dt, s),
    C = W₂W₁,          D = C + Cp m π₁ C + i₁ V p*,

where p,p* and i₁,π₁ are inclusions and projections of the root and first state. Restrict to the open of invertible doubled systems wherever necessary. R is always invertible, by solving first for s and then applying W⁻¹. On the zero section R realizes H(z²) by alternating the two states, and D realizes H(z)² by feeding one output into the next. Thus specifying a state isomorphism R→D gives their equalizer on the minimal locus. Allowing an invertible map g on E as well gives the isomorphism j=g⊕J of the unpinned comparison, with jR=Dj. The ordinary pinned comparison puts g=1. The dg comparison retains the equations as relation cells.

## 2. The first map gives coordinates

Take E of rank one and B of rank n. Use u=1/z and put

    q(u)=det(u−d),   p(u)=r q(u) + b adj(u−d)c,   H(1/u)=p(u)/q(u).

Here p denotes a polynomial. The scalar state quotient is the open of monic degree-n q and degree ≤n p with unit resultant and p(0) a unit. In fact c is cyclic, so we can use the power basis of the quotient by q, with c=1 and d multiplication by u. For a row h the map h ↦ h adj(u−d)c is an isomorphism to polynomials of degree <n, by expansion at infinity in the cyclic basis. The kernel of observability over a field gives cancellation of a denominator factor by passing to a smaller realization. Conversely if the denominator reduces to degree <n its recurrence kills a nonzero vector of the form f(d)c seen by none of the rows bdⁱ. This proves the resultant test on all fibres. The formula p(0)=(−1)ⁿ det W gives the other open condition. At fixed r the quotient uses precisely the based rational map (p−rq)/q sending infinity to zero. For classical coordinates on this space see [Finkelberg–Matviichuk–Polishchuk](https://arxiv.org/abs/2011.11220v2), local `source/twelza-v2.tex` lines 495–505. We use the tautological cotangent form on its cotangent bundle, without using the symplectic form on the based map space itself.

On this locus m and w are completely free coordinates on the cotangent fibre. To prove this with no division by n, take traces against dⁱ in the moment equation. They give

    b dⁱ Z = m dⁱ c,      0 ≤ i < n.

Observability solves for Z. Prescribe bP=w−rm, and recursively prescribe

    b d^(i+1) P = (b dⁱ P)d + b dⁱ (Zb−cm)

up to the row with i+1=n−1. These rows determine P. The error [d,P]−Zb+cm is killed on the left by all rows through n−2 and hence has form v h, where b dⁱ v=δ_(i,n−1). Its traces against every dⁱ vanish. The columns v,dv,…,d^(n−1)v form a basis, by pairing with the observable rows in reverse order. Thus h=0. For n=0 all these coordinates are empty.

Write M=m adj(u−d)c, N=w adj(u−d)c. The numerator and monic denominator of R before any cancellation are

    p_R(u) = p(u²) − u N(u²),            q_R(u) = q(u²) − u M(u²).       (1)

Indeed the two state equations for a transfer at u give s=u(u²−d)⁻¹c(e+ms) and t=s/u. Substitution gives (1), and the determinant lemma applied to u²−d−u c m gives the displayed denominator. These polynomial identities also follow in formal Laurent series over the base ring.

Consequently on the open where R is minimal we can recover W and the whole covector from its doubled rational function. Separate both polynomials into even and odd powers, reconstruct W from the even parts, and take the two rows determined by the odd parts. The inverse is defined exactly on the open where the even parts give the original minimal invertible system, with the further open D condition if imposed. It contains the point H=zⁿ, λ=0, so gives a birational identification. Even-odd separation here is a direct sum over the ring of polynomials in u². Averaging over two roots of unity would miss characteristic two.

In these coordinates the second map D is a rational self-map of the space of degree-2n rational functions, on the open where both systems are minimal and invertible. On p(u²)/q(u²) it is simply (p(u)/q(u))². In particular the monomial is a fixed point. Section 4 computes its linearization and the maps between different degrees.

## 3. Insertion as extension by zero on two normal directions

Let F add one final delay, so F(W)(e,s,v)=(v,ce+ds,re+bs). In the scalar description (p,q) goes to (p,u q). This is the locus r′=0, q′(0)=0 on the next minimal space. In matrix rank use r′=0 and r̄′=0, where the bar denotes the root entry of the inverse. Indeed b′c̄′=1 splits the state as ker b′ plus im c̄′, and W′ sends the last summand identically to the root. In these coordinates W′=F(W).

Use i,τ for the two state inclusions into B′=B⊕E with projections π,ρ. Put

    U₊ = (d,b)ᵗ,   c₊ = (c,r)ᵗ,      (U₋;c₋) = (U₊,c₊)⁻¹,

where the last inverse is written by rows. Thus b′=ρ, c′=c₊, d′=U₊π. Fix r on the old space and r′=0 on the new one. The two extra base directions modulo changes of state are variations of c′ by τa and of d′ by c₊b₀ρ, with a,b₀ arbitrary endomorphisms of E. The former varies old r. The latter gives δr̄′=−b₀ by differentiating the inverse matrix. To see completeness, first use state basis changes to keep b′=ρ, then use changes taking τ into iB to kill the U₊ component of δd′τ. Once these slots have been cleared the remaining changes are just old state changes and the remaining entries are exactly δc₊ and δU₊. This argument works also between two different systems via rectangular blocks.

There is a unique extension of each old cotangent vector which kills both of these extra directions. It is

    Z′=U₊Z,     m′=mπ,     P′=iPπ+iZρ+τwU₋.                             (2)

Indeed direct multiplication gives [d′,P′]−Z′b′+c′m′=i([d,P]−Zb+cm)π. The two normal evaluations are m′τ and ρP′c₊, both zero. On the old variations the trace is

    tr(m′ δc₊) + tr(P′ δU₊ π) = tr(m δc)+tr(P δd)+tr(δb Z).

This identity still holds when r varies. In particular F preserves the tautological one-form and, on a fixed r slice, the symplectic form.

For a general covector over W′ write α=m′τ and β=ρP′c₊. The first and second forward root entries of R′ are 0,−β, since w′=b′P′. The corresponding inverse entries are 0,−α, as is seen by solving R′ on a root input twice. The two second entries of D′ and its inverse are zero. Here are details for the latter fact. The root row of D′ equals that of C′ since r′=0, and that row kills i₁. In the inverse direction write K′=1+m′c′ and γ′=K′(1+b̄′V′)−m′V′. The Schur complement in C′⁻¹D′ gives

    p*D′⁻¹ = γ′⁻¹(K′p*C′⁻¹ − m′π₁).

Moreover D′⁻¹p=C′⁻¹p since r̄′=0 and D′C′⁻¹p=p. Now π₁C′⁻¹p=0 and C′ has two final delays up to a state change. This proves the inverse assertion. Consequently any comparison even with arbitrary invertible g forces the two omitted cotangent coordinates to vanish.

Under (2) the two maps R,D commute with insertion in the form R F ≅ F² R and D F ≅ F² D. In the order (e,s,t,u,v) on input, the two changes of basis are

    (e,s,t,u,v) ↦ (e,s,t,u−wt,v−wU₋(s,u)ᵗ),
    (e,s,t,u,v) ↦ (e,s,cu+dt,ru+bt,v).

These are the two coordinate changes of the [insertion calculation](2026-12-12-111932-one-commutator-compares-the-lengths-over-every-field.md#adding-a-delay), obtained by applying the two matrices to a vector. Thus on scalar doubled rational functions the self-map of §2 intertwines multiplication by z² in consecutive degrees, wherever the maps are defined.

## 4. The derivative pencil

Take the length-x system W on a line with transfer zˣ, with zero covector, and similarly length y. Use one off-diagonal variation from the first to the second in their direct sum. This computes the corresponding block of the tangent space after dividing out **only state** changes. All kernels and cokernels used in the following argument split over the integers. Put s=x+y.

The gate variation is an arbitrary polynomial A(z) of degrees 0 through s, by differentiation of the transfer. The entries in the root row give degrees 0 through x and a variation at the first target state from input state j gives y+j. The root column gives the intervening powers, including the endpoint when x=0. State changes are injective by reachability and killed by the transfer. This proves exactness by dimension on each fibre, hence also the split assertion over ℤ. The covectors are dual to the reverse variations with δr=0, so have rank s. In the target the variation is a polynomial of degree ≤2s. Use the unique state identifications of the doubled monomials. This defines the square pencil in the statement.

For clarity the derivatives on a gate variation alone are

    dR(A)=A(z²),           dD(A)=(zˣ+zʸ)A(z).

On a covector, write B_x(z)=(1,z,…,z^(x−1))ᵗ, L_y(z)=(z^(y−1),…,1), with empty lists for zero length. The formulas are

    dR = z(z^(2y)m−w)B_x(z²),
    dD = z^(2y)m B_x(z) + z^(y+1)L_y(z)V.                               (3)

They follow by using ms as an extra root input and −ws as an extra output in R. In D the first state is read after its update, so its input has no extra factor of z. Outputs at the first state pass through the second copy of W.

If x,y are both positive, insertion of the preceding pair identifies the smaller source with the subspace A(0)=[z^s]A=0 and m_x=w₁=0. These four coordinates are the two endpoint gate values and the two normal evaluations of §3, since c₊ is now the first state and τ the last. The target subspace consists of polynomials divisible by z² of degree ≤2s−2. On these subspaces the two maps are the preceding maps multiplied by z², by insertion. On the quotient take as rows the degrees 0,2s,1,2s−1. Then dR is diagonal by units, while dD can only take the first two inputs to the last two rows. This follows at once from (3). Hence this step contributes a unit independent of t.

If x=0<y, the y columns V=Z in dD give powers y+1,…,2y, and dR on them is zero. Modulo those columns the gate variation gives A(z²)−tA(z) modulo z^(y+1). The constant contributes 1−t and the other diagonal entries are −t. For y=0<x, m gives powers 0,…,x−1 and w=m so dR on these columns is again zero. Reversing all polynomials gives the preceding argument. Finally x=y=0 gives exactly 1−2t. This proves the determinant formula.

For distinct lengths the gauge polynomial zˣ−zʸ maps by both derivatives to z^(2x)−z^(2y). Both are primitive. After quotienting by these lines the determinant is a unit times t^(2d). Thus no invertible scalar twist can produce an intersection of different weights. On one weight the derivative of the rational self-map in §2 has characteristic polynomial T^(4n)(T−2), since dR is invertible. The invariant line is variation of the amplitude of zⁿ, on which the map is squaring at amplitude 1. The derivative on the quotient is nilpotent, even over ℤ. The fixed point equation is transverse at this point over every field.

## Scope

The ADHM space in this calculation precedes the equation jR=Dj. We have not identified an instanton moduli space with the final ARC algebra. The calculation determines an open geometric model and the two linearized maps, including the rectangular blocks needed for derived orthogonality. Passing from marked objects to a single returning bimodule on a finite ambient algebra is a separate step.
