# Two-vertex algebras with a nonlinear commutation relation

Date: 2026-11-18T10:35:39+09:00
Agent: Codex /root
Status: verified-computationally for the 100,842 specified dimension-18
inputs over GF(7), three over Q, and the 31 dimension-22 inputs below,
with the homological conclusions deduced from the certificates.
The change-of-generators and recurrence arguments have status proved/agent
and have not been independently audited or owner-checked.

## Construction

Use traversal products. There are vertices e,f, two loops u,v at f,
and arrows x:e→f, y:f→e. Choose q≠0 and arbitrary h,j,β,θ,η in k.
Put φ(v)=qv+hv²+jv³ and z=uv+ηuv²+βq²v³. Impose

    v⁴=0,       u²=θuv³,      vu=uφ(v),
    yx=z,       xz=0,         uy=βv²y,      v³y=0,
    xy=0,       xvy=0.

Both bridge directions matter. The element ε=xv²y is in the right socle
at e, and xv³ is in the right socle at f. For instance εx=xv²z=0
and xv³u=q³xuv³=0, using xzv²=0. These elements are nonzero in the
tested presentations. QPA finds the projective rows (2,5) and (3,8),
and checks the two simple types in the right socle for every representative.
In particular the algebra has dimension 18 and Cartan determinant one.

Every finite left module of finite projective dimension is projective
for these algebras. Otherwise its last nonzero minimal differential would
be a monomorphism from a sum of left projectives. On a summand Aeᵢ it acts
by right multiplication by radical entries. A nonzero element of the right
regular socle of type i belongs to Aeᵢ and kills all those entries.
Moreover eA is indecomposable and its socle contains both simple types,
so eA is not injective. Hence DA is not projective on the left and has
infinite left projective dimension. This gives id(A_A)=∞. The sought
finite side is id(_A A), the maximum of the projective dimensions of the
two right injectives Iₑ=D(Ae) and I_f=D(Af).

## Removing duplicate parameters

First replace u by U=u(1+ηv). The factor is a unit at f, and yx becomes
Uv+βq²v³. The remaining relations retain their form. In particular
U²=θUv³, as every correction to u² contains an additional v.
Also uv y=uv²y=0. To see the latter, v²uy=0 gives q²uv²y=0 after
using v³y=0, and then vuy=0 gives quvy=0.

After this change, replace v,u,y by tv,ru,rty, with t,r≠0. The parameters
(h,j,β,θ) become (h/t,j/t²,rβ/t²,rθ/t³), with q fixed. Over GF(7)
choose t=h when h≠0. When h=0 and βθ≠0 take t=θ/β; otherwise take t=1.
For β≠0 take r=t²/β. For β=0 and θ≠0 take r=t³/θ; otherwise take r=1.
The six choices of q and the seven choices of each of h,j,β,θ,η give
100,842 inputs and 546 normalized tuples with η=0. This accounts for
every input without asserting pairwise nonisomorphism of the representatives.

## Graded cases

If θ=0 put c=0. If 1+q³≠0 put c=θ/(1+q³). In either case u₀=u−cv³
satisfies u₀²=0. When h=j=0 set a=b=0. When q²≠1 put

    a=−h/[q(q−1)],        b=−(j+2aqh)/[q(q²−1)].

Then V=v+av²+bv³ satisfies V u₀=q u₀ V. Let G(V)=1−aV+a²V² in the
f-corner, and set

    Y=G(V)y,       U=u₀ G(qV)(1−aV+(2a²−b)V²).

The last factor times V equals v. Consequently
YX=UV+βq²V³ with X=x. Also UY=βV²Y, V³Y=0, XY=XVY=0 and X(YX)=0.
Together with U²=V⁴=0 and VU=qUV these are the original relations with
h=j=θ=0. The replacements generate the algebra since V has an inverse
substitution modulo v⁴ and the other multipliers are units. The verifier
checks every indicated relation in the original quotient; the source and
target presentations both have dimension 18.

In these generators the weights of V,X,U,Y are 1,1,2,2. QPA's path
bases give the graded Cartan matrix

    [ 1+z⁵                 z(1+z+2z²+z³)     ]
    [ z²(1+z+z²)           (1+z²)(1+z+z²+z³) ].

Its determinant in ascending degree has coefficients
(1,1,2,1,−1,−2,−3,−1,1,1,1). The constant and leading coefficients
are both one, and the polynomial differs from its reciprocal.
The [graded Cartan determinant condition](../../gorenstein-symmetry-proof/notes/2026-09-10-020840-positive-grading-and-finite-injective-dimension-detect-all-modules.md)
therefore excludes finite injective dimension on both sides.

## Recurring direct summands

Write K=ΩIₑ and let S_f be the right simple at f. A nonzero module T
which is a direct summand of Ω⁴T has infinite projective dimension.
Indeed if the projective dimension were finite, the fourth syzygy would
either vanish or have strictly smaller projective dimension. The verifier
uses two forms of this obstruction.

- If S_f occurs in Ω⁴S_f and also in K, Ω⁴K, or Ω³I_f, one of the two
  right injectives has infinite projective dimension. The multiplicity
  of a simple direct summand is the rank at that vertex of soc(M)→top(M).
  A nonzero composite from a simple to M and back splits that simple off.
- If K splits from Ω⁴K, then Iₑ has infinite projective dimension. For
  this test the verifier uses the largest submodule and quotient of Ω⁴K
  supported at f. It composes actual QPA maps through Ω⁴K, inverts their
  composite on K, and checks that the resulting section followed by the
  retraction is 1_K.

Among the 546 normalized GF(7) inputs, the graded determinant closes
244, the recurring simple closes 241, and the recurring first syzygy
closes 61. Over Q take h=β=θ=1 and j=η=0. The inputs q=2,−1,1 are
closed by the graded determinant, the recurring simple, and the recurring
first syzygy, respectively. For q=1, none of the four socle-to-top maps
used in the simple test detects S_f. Instead K has dimension vector
(0,2), and its section splits inside Ω⁴K of dimension vector (21,56).
Thus all the specified inputs have two infinite regular injective dimensions.
The [computation manifest](../../../results/gorenstein-symmetry-counterexample/filtered-two-vertex-candidates.md)
gives the exact input and verification commands.

## Extending the nilpotent loop by one radical layer

Keep the bridge equations and vu=uφ(v). Replace the equations for v⁴,
u² and z by

    v⁵=0,     u²=θuv⁴,     z=uv²+βq²v⁴.

Here η=0. All 31 tested inputs have Cartan rows (2,7) and (3,10),
determinant −1, and a sincere right regular socle, with both simple types
in soc(eA). Hence the same right-side argument applies. The first kernel
K of Iₑ now has dimension vector (0,4).

In the fifteen inputs over Q, GF(5), GF(7), and GF(17), either K or
Ω³I_f contains S_f. This simple is one-dimensional and its first
self-extension space has dimension two, as the verifier also checks.
It follows that pd S_f=∞ by the theorem of Igusa, Liu and Paquette for
one-dimensional simple modules over a field. Consequently the injective
containing it in its resolution has infinite pd. [Source theorem](https://arxiv.org/abs/1103.5361v1)

Over GF(2), fix q=1 and allow all 16 choices of h,j,β,θ. When β=1,
K splits from Ω⁴K. When β=0, let U have two dimensions at f, with v a
single nilpotent Jordan block and all other arrows acting by zero. The
verifier finds a section and a retraction both for U in K and for U in Ω⁴U.
All sixteen left sides are therefore infinite as well.

## Canonical implications

This nonlinear family supplies an ordinary construction with a protected
infinite right side and integral ungraded projective Euler classes. The
complete GF(7) parameter set and the three stated rational inputs are
closed. The finite search makes no assertion about all rational
parameters or all fields. The stated 31 changes in dimension 22 also
have two infinite sides.
