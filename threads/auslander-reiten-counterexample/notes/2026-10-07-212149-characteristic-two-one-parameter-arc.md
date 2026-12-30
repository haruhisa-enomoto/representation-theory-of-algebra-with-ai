# Characteristic-two ARC counterexamples over one transcendental parameter

Date: 2026-10-07T21:21:49+09:00
Agent: /root
Status: proved/agent

## Result and provenance

Let k have characteristic two and contain an element q of infinite
multiplicative order. There are an ordinary finite-dimensional k-algebra
Lambda and a finite nonprojective Gorenstein-projective left module Z with

    Ext_Lambda^a(Z,Z)=Ext_Lambda^a(Z,Lambda)=0 for every a>0.

The construction can moreover satisfy Lambda/rad Lambda=k^8 and
rad(Lambda)^4≠0. It is defined over F_2(q), using H_1=q and H_2=q²,
and persists under every field extension. Thus it already works over
F_2(t) and its algebraic closure. Combined with the
[fourth-root construction](2026-10-07-205211-quartic-twist-arc-construction.md),
this gives ARC counterexamples over every field whose multiplicative
group has an element of infinite order, without a characteristic
restriction.

The proof extends the parameter scope of OpenAI, *An explicit
counterexample to the Auslander–Reiten conjecture*, September 23, 2026.
The frozen source is `openai-math`, commit
`adc7f1241b42e322a6451854ab7e4b4c146bf78a`, under
`preprints/An-explicit-counterexample-to-the-Auslander-Reiten-conjecture-September-23-2026/build/`.
Its stated theorem uses F_2(q,H_1,H_2) with three algebraically independent
parameters. The new assertion here is that independence can be replaced
by the two infinite-order conditions specified below. The construction
and its characteristic-two conversion theorem are credited to that
source. This is a constructing-agent proof, not a new Lean theorem;
independent audit of the extension remains deferred.

## 1. The parameter conditions

We first prove the construction over any characteristic-two field k with

    q≠0, q^n≠1 for every n>0;
    H_1,H_2≠0, (H_1/H_2)^n≠1 for every n>0.                 (1)

No independence between q and the H_i is needed. The proof runs the
construction over this k from the beginning. It does not specialize
arbitrarily chosen matrices from F_2(q,H_1,H_2): there is no field map
from that three-variable field sending H_1 to q and H_2 to q².

The source locations below exhaust the parameter-dependent steps.
The stable-category operations in `01-stable.tex` and the triangular
conversion in `02-conversion.tex:28–59` are stated over a field of
characteristic two and require no transcendence assumptions.

| Stage | Source locator | Scalar condition actually used |
| --- | --- | --- |
| Seed multiplication and radical | `03-algebra.tex:12–61` | Polynomial identities; q(1+q)≠0 |
| Resolution and its dual Hom complex | `04-resolution.tex:13–105` | q≠0 and 1+q^n≠0 for every n>0 |
| Degree-three cochain and its evaluation | `03-algebra.tex:155–212`, `09-cochain.tex:43–126` | Polynomial identities in q; evaluated value q³≠0 |
| Twisted boundary identity | `09-cochain.tex:88–120` | Identity in F_2[q,H]; H≠0 defines the inverse twist |
| Nonzero evaluated bimodule lift | `06-lift.tex:10–284` | H≠0; evaluated top projection H² times a fixed nonzero map |
| Common finite target and fiber | `07-branches.tex:12–131` | Projective/injective lifts over k and normalization by H_i^(−2) |
| All positive comparison maps | `07-branches.tex:137–221` | H_1^(−m)+H_2^(−m)≠0 for every m>0 |

## 2. The seed and all its self-extension degrees

Use the ten-dimensional algebra C with corner bases

    eCe=(e,x,y,z), eCf=(u,v), fCe=(t,j), fCf=(f,n).

The idempotents are orthogonal with sum one. Besides their corner
actions, its nonzero products are

    xy=qz, yx=z, xu=yu=v, tx=j, ty=q²j,
    ut=y+qx, vt=qz, uj=z, tu=(1+q)n, nt=qj, un=v.

All other products are zero. These are polynomial associative
multiplication rules. The grading with degrees 1 on u,t, 2 on x,y,n,
3 on v,j, and 4 on z identifies the radical. The f-simple s has
resolution

    ... → Ce --·(x+qy)→ Ce --·(x+y)→ Ce --·u→ Cf → s → 0.

At index i≥0 write ell_i=x+q^i y. Right multiplication by ell_i
has image <ell_i,z,j> and kernel <ell_(i+1),z,j>. The only
nontrivial scalar needed for the j-coordinate is 1+q^(i+2).
Right multiplication by u has image rad(Cf) and kernel
<ell_0,z,j>, using 1+q≠0. Thus (1) gives exactness in every degree.

The dual Hom complex has the exceptional map ell_0· and, for i≥1,

    ker(ell_i·)=<ell_(i−1),z,v>,
    im(ell_i·)=<ell_i,z,v>.

Here the required coefficient is 1+q^i. Consequently

    Ext_C^i(s,s)=0 for i>0,
    Ext_C^i(s,C)=s^r for i=2 and zero otherwise,

where s^r is the right f-simple. These formulas are over k and use
no H parameter.

Put T=C⋉DC. It is symmetric, of dimension 20, with trace
(a,phi)↦phi(1). As in `04-resolution.tex:123–199`, the coefficient
sequence gives a derived triangle

    s[2] → T⊗_C R → s --tau→ s[3].

Induction–restriction adjunction identifies maps from the middle
complex to s[a] with k in degree zero and zero otherwise. Its long
exact sequence identifies multiplication by tau as an isomorphism
Ext_T^(a−3)(s,s)→Ext_T^a(s,s) for a≥2. Therefore
Ext_T^*(s,s)=k[tau], |tau|=3. This proves the all-degree assertion
directly under (1), rather than by specializing generic cohomology.

The source's 179-entry cochain p realizes tau up to a nonzero scalar:
it evaluates to q³ on the cycle q²[t|x|J]+[t|y|J], where J is the
basis vector dual to j. All cochain coefficients lie in F_2[q].
Closure and the twisted boundary identity are polynomial identities.
In particular, their validity does not depend on q,H being independent.
The [finite verification](../../../results/auslander-reiten-counterexample/characteristic-two-polynomial-identities.md)
checks these identities exactly; the infinite resolution is justified
by the displayed formulas, not by that computation.

Put A=T⊗_k T and X=s⊗_k s. Then A is symmetric of dimension 400,
X is one-dimensional and nonprojective, and

    H^a=stableHom_A(X,X[a]),
    H^{3m}=P_m for m≥0,  P=k[tau_1,tau_2],
    H^(−3m−1)=D(P_m) for m≥0,

with all other degrees zero. Here P_m denotes total exponent m,
so its cohomological degree is 3m. Tensor resolutions prove the
positive polynomial algebra; symmetric stable duality proves the
negative groups and their multiplication actions. These operations
are valid over any k satisfying (1).

## 3. The auxiliary maps are available over the smaller field

Let P_T be the normalized relative bar resolution of T and use the
comparison map of p to form

    K=Cone(p:P_T[−3]→P_T) ⊗_k Cone(p:P_T[−3]→P_T).

With R=A^e, put C_1=coker(K_2→K_1). This is a finite bimodule,
projective separately on the left and right, and its stable shift
mathcal C=C_1[1] represents the two-cone object. This is the finite
construction in `05-cones.tex:93–190`. The cone calculation there uses
the exact polynomial Koszul sequence and its dual, so works over k:

    W^a=stableHom_A(X,mathcal C X[a])
       =k for a=0,3 and zero otherwise;
    W^3 → H^(−1) is an isomorphism via the top projection.      (2)

Fix any H∈k^×. The automorphism h_H fixes C and scales DC by H.
Set U_H=A_(h_H⊗h_H). The source constructs

    f_H:U_H → mathcal C[3]

with nonzero evaluation for every such H. The following facts verify
this quantifier over the present k.

First, the twisted trace-dual tensor is

    xi_H = sum_w h_H(w)⊗w*.

Its product is zero because the row and column dimensions of C are
6 and 4, both even. Thus its external square takes values in Omega A.
After tensoring with X it sends 1 to H²(f*⊗f*), which is nonzero.
The symmetric socle calculation in `06-lift.tex:267–279` excludes
factorization of this evaluated map through a projective module.

Second, the correction of the top-cell map uses the explicit cochain

    z_H(a)=Hqa for a∈{u,v,t,E,X,Y,Z,U,V}, and 0 otherwise.

Capital letters denote dual basis vectors. The identity

    sum_w p(a,b,h_H(w))w*
       =a z_H(b)+z_H(ab)+z_H(a)h_H^(−1)(b)                 (3)

is verified coefficientwise in H in the source appendix. Both its
constant and linear coefficients are identities in F_2[q]. It therefore
holds after H=q or H=q², as well as for every other nonzero H in k.

Third, after (3), all remaining homotopy components are obtained by
lifting through surjections from the exact bar resolution. In
`06-lift.tex:206–223`, G_1 lifts z_H through P_0→T and each G_i lifts
a map into a kernel through the next differential. The domains are
projective R-modules. These lifts exist over k itself; they are not
obtained by substituting into lifts chosen over a larger field.
Their top projection remains the explicitly prescribed xi_H⊗xi_H.
Thus (2) proves nonzero evaluation without a generic-rank argument.

To make the target finite, use the canonical embedding of any finite
left R-module M into Hom_k(R,M), with m↦(r↦rm), and let Sigma_R M
be its cokernel. Since R is symmetric, this is a projective-injective
embedding. Define

    mathcal Y=Sigma_R^4 C_1.

This finite bimodule represents mathcal C[3] and is projective on
both A-sides. Passing the preceding tail maps through four cosyzygies
gives actual representatives into mathcal Y. Only finite-dimensional
k-spaces are involved. The two H-values are treated separately in the
same target; no condition on their relation to q enters this step.

Normalize the two representatives by H_i^(−2) to get

    g_i:U_(H_i)→mathcal Y,

whose evaluated stable maps both equal one fixed nonzero w∈W^3.

## 4. The finite witness and the comparison in every degree

Let Q_R=R⊗_k mathcal Y with its action surjection pi_R. Define

    F=ker((g_1,g_2,pi_R):U_(H_1)⊕U_(H_2)⊕Q_R→mathcal Y).

This is a finite bimodule, projective on each A-side because the
surjection splits separately on those sides. Its evaluated triangle is

    FX → X⊕X --(w,w)→ mathcal C X[3] → FX[1].

Put V^a=stableHom_A(X,FX[a]). By (2) and the long exact sequence,

    V^0=k v, with projections of v equal to (1,1);
    V^a ≅ (H^a)^2 by projection for every a>0.                (4)

The degree-one endpoint in (4) follows from surjectivity of
k²→W^3, (c,d)↦(c+d)w. It does not require an additional hypothesis.

Tensoring with U_H acts on H^{3m}=P_m by H^(−m). This follows
from the weight −1 of the simple-valued degree-three cocycle and
preservation of Yoneda products (`07-branches.tex:147–174`). Hence

    delta^a:(H^a)^2→V^a,  (g,j)↦F(g)v+v[a]j

is surjective with one-dimensional kernel in degree zero. In degree
3m>0, its matrix under (4) is

    [[H_1^(−m),1],[H_2^(−m),1]] ⊗ id_(P_m).                (5)

Its determinant is nonzero by (1). In the other positive degrees
both spaces are zero. Thus delta^a is an isomorphism for every a>0.

For an actual map v_0 representing v, embed X in the finite projective
A-module Q_X=A(f⊗f) by i(1)=f*⊗f*. Define the ordinary algebra and module

    Lambda=[[A,0],[F,A]],
    N=(FX⊕Q_X)/{(v_0(x),i(x)):x∈X},
    Z=(X,N,inclusion of FX).

The last expression is a left triangular module: an element
[[a,0],[f,b]] acts on (x,n) as (ax, inclusion(f⊗x)+bn).
All constituent vector spaces are finite. This defines the witness
over k, including the finite kernels, cokernels, and map choices.

Apply the characteristic-two triangular conversion proposition. Its
complete projective resolution P_Z is the cone of the lifted map
between the two projective column complexes. Its dual into Lambda
is exact, proving Gorenstein-projectivity and Ext^(>0)(Z,Lambda)=0.
Its endomorphism cohomology fits into

    0→coker delta^(a−1)→H^a End(P_Z)→ker delta^a→0.

For a=1 the left term vanishes by the separate degree-zero surjectivity;
for a>1 both comparison maps are isomorphisms. Thus
Ext_Lambda^a(Z,Z)=0 for every a>0. The upper-component functor takes
Lambda-projectives to A-projectives, while X is not projective.
Therefore Z is not projective.

Finally A/rad A=k^4, so Lambda/rad Lambda=k^8. The quotient maps
Lambda→A→T→C and (ut)²=q(1+q)z≠0 give rad(Lambda)^4≠0.

## 5. One parameter and extension to every eligible field

Take H_1=q and H_2=q². For every m>0 the determinant in (5) is

    q^(−m)+q^(−2m)=q^(−2m)(q^m+1)≠0.                     (6)

The same infinite-order hypothesis makes every coefficient
1+q^n in the seed resolution nonzero. Equation (6) covers all positive
m, including even m. These two checks establish (1), and Sections 2–4
construct the witness over F_2(q).

For completeness, any nonzero element algebraic over F_2 lies in a
finite field and has finite multiplicative order. Conversely, a
finite-order element satisfies a polynomial x^n−1. Thus the given q
is transcendental, and t↦q defines an embedding F_2(t)→k.

Let (Lambda_0,Z_0) be the construction over F_2(t). Extension along
this embedding gives finite objects over k. Finite-term projective
resolutions give, in every degree,

    k⊗Ext_(Lambda_0)^a(M,N)
       ≅ Ext_(k⊗Lambda_0)^a(k⊗M,k⊗N).

This preserves both Ext vanishings and the Hom-exactness of the
complete resolution. For nonprojectivity, take a nonsplit finite
projective presentation of Z_0. Its nonzero Ext^1 class remains
nonzero by faithful scalar extension, so the extended module is
nonprojective. The split semisimple quotient and nonzero fourth radical
power also persist. This proves the theorem for every stated k.

## 6. Compatibility with the Frobenius-twist construction

There is also one algebraic template encompassing the two characteristics.
In the earlier fourth-root construction, the positive construction uses
iota²=−1 and alpha(c)=iota^deg(c)c; it does not require alpha to have
order exactly four. In characteristic two take iota=1, so alpha=id,
T=C⋉DC, and the Nakayama automorphism is the identity.

The signed-seed note already proves its resolution and the two finite
dual resolutions in arbitrary characteristic when −q has infinite
order. In characteristic two this is just the hypothesis on q. The
skew-polynomial relation becomes the commutative polynomial relation.
The positive Koszul sequence, finite bar tail, and signed triangular
cone remain valid with their signs interpreted in k.

The weighted corner traces in Section 5 of the fourth-root note reduce
to 4,2,2,2, respectively, all zero in k. Its perfect-factorization
obstruction therefore holds with gamma=id. The Frobenius-duality lift
in its Section 6 becomes the symmetric-duality lift and still works
for every H≠0. Its comparison determinant becomes precisely (6).
All finite projective and injective choices can again be made over k.
Thus the same derived-induction variant also constructs a characteristic-two
witness under the one-parameter hypothesis. The explicit-cochain proof
above separately establishes the field result from the ARC source.

In characteristic different from two, adjoining iota if needed costs
a finite extension of degree at most two. Restricting scalars then
preserves the underlying ring, module, projectivity, and Ext groups.
If q has infinite order then −q does too: (−q)^n=1 would imply
q^(2n)=1. Choosing H_1=q and H_2=q² therefore supplies the common
field hypothesis in every characteristic.

## Canonical implications

The follow-up campaign is complete at proved/agent level. Claim 3 is
strengthened to every field containing an element of infinite
multiplicative order. This includes every characteristic-zero field
and, in characteristic p>0, exactly the fields not algebraic over F_p.
Finite fields and their algebraic extensions remain outside this result.

The narrower OpenAI theorem and its Lean verification retain their
source scope and evidence grade. This note does not attribute the
one-parameter strengthening to that theorem, and does not extend the
separately recorded symmetric Tachikawa construction. The existing
field-preserving implication theorems may use the strengthened ARC
claim at its new scope.
