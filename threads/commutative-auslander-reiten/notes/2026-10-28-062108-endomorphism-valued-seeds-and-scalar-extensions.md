# Endomorphism-valued JS seeds and their scalar self-extensions

Date: 2026-10-28T06:21:08+09:00
Agent: /root
Status: `proved/agent`, using the exact polynomial-identity certificate
specified below. Not independently audited or owner-checked. The native
module and extension checks have the stated finite scope. No novelty or
ARC resolution is asserted.

## 1. Construction over an arbitrary coefficient module

Let (B,m,κ) be a commutative Noetherian local ring whose residue field
has characteristic zero. Fix b∈m and put

    R=B[u,v,w,z,t]/(
      u²,v²,wz,2uw+vw,uz+vz,
      w²+2ut−vt−bw,z²+ut−vt,wt,zt,t²).

The [polynomial A-direction construction](2026-10-27-171617-polynomial-matrix-lifts-and-bocksteins.md)
by /root and /root/structural_route makes R finite free of rank twelve
over B, with Gorenstein closed fiber G of Hilbert function (1,5,5,1).
In particular R is a commutative Noetherian local ring. B need not
be Artinian, graded, Cohen–Macaulay or complete.

Let W be any nonzero finite B-module, and take arbitrary

    C,J,K ∈ End_B(W).

These three endomorphisms need not commute. On two copies of R⊗_B W
use the R-linear presentation

    Φ = [ u+tJ     wC  ],       M=M(C,J,K)=coker Φ.          (1)
        [   z      v+tK]

An expression such as tJ means t acting on R and J acting on W.
The results are

    M_B≅W¹²,                                             (2)
    Ext_R¹(M,M)≠0,                                      (3)
    Ext_R^i(M,R)≅Ext_B^i(W,B)¹² for every i≥0.             (4)

There are three independent scalar self-extension directions in (3).
If B contains a characteristic-zero field k, they are k-linearly
independent. Over general B as above, their Q-linear independence
already proves (3). There is no bound on the size of W or on its
endomorphism algebra. In particular passing from scalar matrix entries
to arbitrary coefficient endomorphisms does not make this construction
rigid.

This extends the earlier [C3/C9 normal form](2026-10-27-171617-all-matrix-seeds-and-fiber-ext.md)
by /root/canonical_engineering, based on /root/dg_realization's matrix
construction. In addition to allowing nonfree coefficient modules,
the entry previously written as a scalar c is now the arbitrary
endomorphism C. The source proofs retain their original provenance;
they are not independently audited here.

## 2. A functorial twelve-copy normal form

Write p,q for the two generating copies of W. Thus the relations are

    up+zq+tpJ=0,       wpC+vq+tqK=0.                       (5)

For a label L, the notation LJ means the map W→M sending x to
L(Jx), and similarly for C,K. Use the twelve labels

    p,q,vp,wp,zp,tp,uq,wq,zq,tq,γ=uzp,δ=vtp.

The following table defines the action on their direct sum W¹².
Omitted entries are zero; b acts through W on every copy.

| Label | u | v | w | z | t |
|---|---|---|---|---|---|
| p | −zq−tpJ | vp | wp | zp | tp |
| q | uq | −wpC−tqK | wq | zq | tq |
| vp | −δJ | 0 | 0 | −γ | δ |
| wp | 0 | 0 | δ+bwp | 0 | 0 |
| zp | γ | −γ | 0 | δ | 0 |
| tp | 0 | δ | 0 | 0 | 0 |
| uq | 0 | −γK | (δ+bwp)C/2 | 0 | γ |
| wq | (δ+bwp)C/2 | −(δ+bwp)C | −2γ+bwq | 0 | 0 |
| zq | 0 | 0 | 0 | −γ | 0 |
| tq | γ | 0 | 0 | 0 | 0 |
| γ,δ | 0 | 0 | 0 | 0 | 0 |

The operator identities for this table hold with b central and C,J,K
freely noncommuting. Section 5 gives their exact certificate and the
degree argument extending it to all B,W,C,J,K.

The table satisfies (5), and its twelve copies are generated from p,q.
It therefore gives a surjection from the presented module (1) onto
W¹². Conversely the twelve displayed labels span the presentation.
In degree one eliminate up and vq using (5). Multiplying the relations
gives

    utp=vtq=uwp=uzq=0,       utq=γ,
    uwq=(δ+bwp)C/2,         uvp=−δJ,       uvq=−γK.

These eliminate the remaining quadratic labels. The cubic fiber
monomial uvt kills p and q, and the ring's twelve-element B-basis
then leaves no further generators. The resulting B-linear map
W¹²→M is inverse to the preceding surjection, since their composite
fixes the twelve labels. This proves (2), functorially in the data.

To prove (4), lift a Frobenius functional from G to a B-linear
functional R→B. Its multiplication pairing has invertible determinant
modulo m, hence over B. Thus Hom_B(R,B)≅R as R-modules. Restricting an
R-free resolution to B and applying adjunction gives
Ext_R^i(M,R)≅Ext_B^i(M,B). Now use (2).

## 3. Scalar translations give nontrivial relative self-extensions

For α,β,γ∈Q replace the three parameters over B[τ]/τ² by

    C+τα·1_W,       J+τβ·1_W,       K+τγ·1_W.                (6)

The construction and normal form work over this coefficient ring as
well. Hence (6) gives an exact sequence

    0 → M → M_(α,β,γ) → M → 0                            (7)

that splits over B. The underlying coefficient module in its middle
is (W⊕W)¹². In particular these extension classes restrict to zero
in Ext_B¹(M,M); they do not depend on surviving coefficient self-Ext.

Let d=dim_κ W/mW, which is positive. Reduction of the B-split sequence
(7) modulo m stays exact. Its endpoints are the graded G-module
F with linear presentation

    A = [uI+tJ̄    wC̄  ],                               (8)
        [  zI      vI+tK̄]

where the bars are d-by-d matrices on W/mW. The same normal form
gives H_F=2d+8dt+2dt². Its displayed linear relations are a minimal
set: the u and v coefficients provide independent pivots.

Suppose the reduced extension splits. Since it is graded, taking
the degree-zero part of an ordinary splitting gives a graded
splitting. Lifting that infinitesimal trivialization to the minimal
presentation gives constant matrices S,T with

    SA−AT = [tβI  wαI],                                  (9)
            [ 0    tγI]

up to a common harmless sign. Comparing u and v first forces S,T
to be block diagonal, with equal corresponding blocks. Comparing z
then makes both equal to diag(H,H). The w and t coefficients say

    [H,C̄]=αI_d,       [H,J̄]=βI_d,       [H,K̄]=γI_d.

Taking traces yields dα=dβ=dγ=0 in κ. Characteristic zero gives
α=β=γ=0. Therefore the three scalar directions are independent, and
no nonzero combination of (7) splits over R. The same argument works
with α,β,γ in any characteristic-zero coefficient field k⊂B.

Fixing numerical values for C,J,K does not remove these extensions:
the ring R is unchanged throughout (6). This construction must be
modified so that the acting ring imposes additional compatibility
conditions if it is to remove these directions.

There is a quantitative version that does not require characteristic
zero. Suppose instead that B has coefficient field k=B/m of
characteristic different from two, and put E=End_B(W). Assume its
semisimple quotient is split:

    E/rad E≅∏_i Mat_(r_i)(k).

Write C_i,J_i,K_i for the three residue matrices and c_i for the
dimension of their common centralizer. Then

    dim_k Ext_R¹(M,M) ≥ Σ_i (2r_i²+c_i) > 0.              (10)

To prove this, vary C,J,K by arbitrary elements of E, rather than
only scalars. The table is affine in these parameters, so it gives
a k-linear map E³→Ext_R¹(M,M) whose extensions all split over B.
If a class splits over R, its splitting is a matrix in Mat₁₂(E).
Reducing that matrix modulo rad E and applying the standard column
representation to each matrix factor gives a splitting of the
corresponding 12r_i-dimensional graded fiber extension. The same
presentation comparison as (9), without its scalar restriction,
therefore implies

    (ΔC_i,ΔJ_i,ΔK_i)=([H_i,C_i],[H_i,J_i],[H_i,K_i]).

Consequently the kernel of the parameter-to-Ext map is contained
in the inverse image of these simultaneous commutator subspaces.
Its image thus surjects as a k-vector space onto the direct sum of
their quotients. Each quotient has dimension
3r_i²−(r_i²−c_i)=2r_i²+c_i, proving (10).

This argument uses only a quotient of E, not a decomposition of W
or flatness of E over B. For W=N^r with End_B(N)/rad=k, the bound is
2r²+c, where c is the common centralizer dimension of the residual
triple. The construction and certificate also work in this scope:
all universal coefficients lie in Z[1/2], and vanishing over Q of
their free polynomial coefficients proves their vanishing over
Z[1/2] and hence after every odd-characteristic specialization.
The polynomial ring basis and its fiber Frobenius pairing use the
same formulas. Characteristic two is outside this normal form;
it is not excluded from the campaign.

## 4. An explicit noncommuting rational instance

Take the [rational positive-gap module N](2026-10-28-051808-rational-positive-gap-inputs.md)
at a=1/6859 over B₈, renaming its coefficient variables b,x,y,s.
Let f,u₁,u₂,u₃ be its recorded generators. Define

    g_i(f)=u_i,       g_i(u_j)=0,

    H(f)=0,
    (H(u₁),H(u₂),H(u₃))
      = (−6b, 2(a+4)x, (2−a)y)f.

These are B₈-endomorphisms. Set

    W=N,       C=1+g₁,       J=H,       K=g₂.

The native calculation constructs M over the 96-dimensional ring R
and checks its action relations. It has dimension 240 and coefficient
restriction N¹². The commutator of C and J has rank seven, so the
coefficient parameters actually do fail to commute. All positive
Ext_R(M,R) vanish by (4) and the existing all-degree proof for N.
M is nonfree, since otherwise N¹², and hence its direct summand N,
would be free over the local coefficient ring.

This particular M is absolutely indecomposable. Modulo rad End_B₈(N),
the parameter triple becomes (1,0,0), so its multiplicity module is
the absolutely indecomposable JS module U₁. The map
End_R(M)→End_G(U₁) has nilpotent kernel, and its image is a unital
subalgebra of a local algebra with scalar residue. Thus it is local;
the argument persists after field extension. The nonfree summand
alternative cannot rescue this particular instance.

The program also constructs the three middle terms in (7), each of
dimension 480, and checks their injections, surjections and exactness
natively. Their independence is the trace argument above. No exact
value of dim Ext_R¹(M,M) or finite-to-infinite Ext extrapolation is
claimed.

## 5. Universal operator certificate and finite scope

The standalone program is
`experiments/commutative-auslander-reiten/endomorphism_valued_js_seeds.py`;
its [manifest](../../../results/commutative-auslander-reiten/endomorphism-valued-js-seeds.md)
records commands, versions, hash and output path.

For the universal table check put

    T=Q[e]⊗_Q Q⟨C,J,K⟩,
    S=T/(all monomials of total degree at least four).

Here e is central, but no relation is imposed among C,J,K. The
program constructs S natively; its dimension is 58 and its Hilbert
function is (1,4,13,40). Use the faithful regular S-module as a
coefficient module over Q[e]/e⁴, with C,J,K acting by multiplication.
The table gives a 696-dimensional module over the 48-dimensional
specialization of R, and QPA checks all its defining relations.

Every entry of a fiber operator in the table is one of 0, a scalar,
C,J,K,e,eC. The only degree-two entry, eC, has target wp, whose
outgoing entries have degree at most one. Consequently every entry
of every product of two fiber operators has coefficient degree at
most three; e times the w operator has the same bound. The program
checks these bounds from the block positions. Thus every defining
operator identity has degree at most three in T. The projection
T→S is injective on that degree range. Faithfulness of the regular
representation therefore turns the native vanishing in S into an
identity in T, valid for every central e and every endomorphism triple.
This is a bounded-degree identity proof, not extrapolation from
chosen scalar matrices. It proves the construction used in Sections
1–3 over every Q-algebra B, and the integral-coefficient observation
following (10) gives its stated odd-characteristic extension.

The separate 240-dimensional example and its three 480-dimensional
extensions have exactly the rational specialization scope above.
All algebra and module computations use native QPA. The normal-form,
trace and indecomposability arguments are constructing-agent proofs.

## Canonical implications

Claim 82 records the End-valued construction and its unavoidable
relative self-extensions. It includes nonfree coefficient inputs,
arbitrary noncommuting endomorphisms and arbitrary multiplicities,
so replacing scalar seed entries by the full coefficient End algebra
does not by itself remove first self-Ext. The explicit rational
instance is indecomposable and has all positive regular-target Ext
zero, but at least three independent first self-extensions. The
split-End version gives the quantitative bound (10) in every
characteristic other than two.

The theorem concerns these modules themselves. It does not exclude
all direct summands of every parameter triple, arbitrary further
commuting actions, changed presentations, or other intermediate
constructions. The general commutative Noetherian local ARC target
remains unresolved.
