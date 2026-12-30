# The signed seed and an obstruction to the original induction lift

Date: 2026-10-07T20:26:06+09:00
Agent: /root
Status: proved/agent

The ten-dimensional seed in OpenAI's ARC and Tachikawa II preprints
survives away from characteristic two. Its simple still acquires a
polynomial self-extension algebra in degree three after taking the
trivial extension. However, the derived-induction bimodule in the
Tachikawa construction has no nonzero evaluated lift from the stated
twists in characteristic different from two. An explicit perfect
factorization proves this obstruction.

These are constructing-agent arguments. Independent audits remain
deferred under standing research conventions. No ARC counterexample is asserted.

## Sources and scope

The starting multiplication table and the architecture of the arguments
come from the frozen checkout `openai-math`, commit
`adc7f1241b42e322a6451854ab7e4b4c146bf78a`:

- *An explicit counterexample to the Auslander–Reiten conjecture*,
  September 23, 2026, `build/03-algebra.tex`, `04-resolution.tex`,
  `06-lift.tex`.
- *A counterexample to Tachikawa's second conjecture*, September 23,
  2026, `build/sections/algebra.tex`, `stable.tex`, `bimodule.tex`.

Their characteristic-two results belong to
`openai-homological-counterexample-audit:1–2`. The signed formulas and
the perfect-factorization obstruction below are the present adaptation;
they are not claims made in those preprints.

The campaign eligibility check also queried the exact ARC title with
`uv run python tools/reference_citations.py
'An explicit counterexample to the Auslander-Reiten conjecture' --json`.
Neither Semantic Scholar nor OpenAlex resolved the exact title; the
tool returned an incomplete lookup. It supplies no evidence of an
absence of follow-up work. The earlier local/source status check found
no non-characteristic-two witness in the audited sources.

## 1. The algebra and the signed resolution

Let k be a field, choose q in k, and require r=−q to have infinite
multiplicative order. In particular q and 1+q are nonzero. Examples
include k=Q, q=2, and k=F_p(q) for any prime p. For the obstruction in
Sections 4–5 we additionally require char k≠2.

Define C by the following corner bases; the left idempotent is first:

| Corner | Basis |
| --- | --- |
| eCe | e,x,y,z |
| eCf | u,v |
| fCe | t,j |
| fCf | f,n |

The idempotents e,f are orthogonal, with sum 1. Besides their indicated
actions, the nonzero products are

    xy=qz, yx=z, xu=yu=v, tx=j, ty=q²j,
    ut=y+qx, vt=qz, uj=z, tu=(1+q)n, nt=qj, un=v.

Every unlisted product is zero. This is an associative algebra in any
characteristic. Give u,t degree 1; x,y,n degree 2; v,j degree 3; z
degree 4. Incompatible corners and total degree greater than 4 give
zero under both bracketings. The remaining radical triples have the
following common products:

| Triple | utu | tut | xut | yut | ntu | unt | txu | tyu | utx | uty | tun |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Product | (1+q)v | q(1+q)j | qz | qz | 0 | qz | 0 | 0 | z | q²z | 0 |

This exhausts associativity by trilinearity. The eight positive-degree
vectors span rad C; its fifth power is zero and (ut)²=q(1+q)z≠0.

Let s be the left f-simple, and s^r the right f-simple. For every
integer i put ell_i=x−r^i y. A projective resolution of s is

    ... → Ce --·ell_1→ Ce --·ell_0→ Ce --·u→ Cf → s → 0.

The map in homological degree i+2 is right multiplication by ell_i.
On the basis (e,x,y,z,t,j) of Ce the two types of maps have values

    a u:     u, v, v, 0, (1+q)n, 0;
    a ell_i: ell_i, −q r^i z, z, 0, (1−r^(i+2))j, 0.

Consequently im(·u)=rad Cf and ker(·u)=<ell_0,z,j>. For i≥0,

    im(·ell_i)=<ell_i,z,j>,
    ker(·ell_i)=<ell_(i+1),z,j>.

Here 1−r^(i+2) is nonzero, and the kernel equation on x,y
coefficients is a_y=q r^i a_x=−r^(i+1)a_x. This proves exactness in
every degree. Since Hom_C(Ce,s)=0,

    Ext_C^0(s,s)=k,     Ext_C^i(s,s)=0 for i>0.

Applying Hom_C(−,C) gives

    fC --u·→ eC --ell_0·→ eC --ell_1·→ eC → ... .

The images of (f,t,j,n) under u· are (u,y+qx,z,v), independently.
On (e,x,y,z,u,v), left multiplication by ell_i has values

    ell_i, −r^i z, qz, 0, (1−r^i)v, 0.

At i=0 its kernel is <qx+y,z,u,v>=im(u·), and its image is
<ell_0,z>. At every i≥1 its kernel is <ell_(i−1),z,v> and its
image is <ell_i,z,v>. Thus

    Ext_C^i(s,C) = s^r if i=2, and 0 otherwise.

The surviving class is represented by v; vf=v and vt=qz is a
boundary, so this identification includes the right C-action.

## 2. The dual regular modules still have projective dimension two

Write D=Hom_k(−,k). The coefficient-of-z pairing eC × Ce → k is
nondegenerate: its nonzero matched products are ez, xy, yx, ze, uj,
vt, with coefficients 1,q,1,1,1,q. Consequently D(eC)≅Ce and
D(Ce)≅eC on the indicated single sides.

The remaining dual summands have resolutions

    0 → Cf --·t→ Ce --·ell_(−2)→ Ce --e↦j*→ D(fC) → 0,
    0 → fC --u·→ eC --ell_0·→ eC --e↦v*→ D(Cf) → 0.

For the first surjection the images of (e,x,y,z,t,j) are
(j*,t*,q²t*,0,qn*,f*); its kernel is <ell_(−2),z>.
Right multiplication by ell_(−2)=x−q^(−2)y has this image and kernel
<y+qx,z,t,j>. Right multiplication by t sends (f,u,v,n) to
(t,y+qx,qz,qj), a basis of that kernel.

For the second surjection the images of (e,x,y,z,u,v) are
(v*,u*,u*,0,n*,f*); its kernel is <ell_0,z>. The preceding kernel
is <y+qx,z,u,v>, the image of u· computed in Section 1. This proves
the two sequences, so DC has projective dimension at most 2 on both
sides. The nonzero Ext_C^2(s,C) also shows the bound is attained.

## 3. The polynomial self-extension algebra survives, with tensor signs

Put T=C⋉DC. This is symmetric of dimension 20, with trace
(a,phi)↦phi(1). Inflate s from C to T. If R is the resolution above,
evaluation identifies DC⊗_C R with D Hom_C(R,C); it has homology s
in homological degree 2 only. Tensoring 0→DC→T→C→0 with R therefore
gives a derived triangle

    s[2] → J=T⊗_C R → s --tau→ s[3].

All complexes here have bounded homology. J is a bounded-below
homological complex of finite projectives, so it computes derived
maps out of itself. Induction–restriction adjunction gives
Hom_D(T)(J,s[i])=k for i=0 and zero otherwise. Applying Hom(−,s[i])
to the triangle shows that multiplication by tau induces

    Ext_T^(i−3)(s,s) → Ext_T^i(s,s)

as an isomorphism for every i≥2; degree 1 is zero as well. At i=3
the identity maps to tau. Thus every tau^m is nonzero and

    Ext_T^*(s,s)=k[tau],    |tau|=3

as an associative graded algebra. This statement does not assert graded
commutativity or a Hochschild lift.

For E=T⊗_k T and X=s⊗_k s, the tensor product resolution gives

    Ext_E^*(X,X)=k<tau_1,tau_2>/(tau_2 tau_1 + tau_1 tau_2),
    |tau_1|=|tau_2|=3.

The sign is the ordinary Koszul interchange sign. Ordered monomials
tau_1^a tau_2^b are a basis. In particular the subalgebra generated by
tau_1²,tau_2² is an ordinary polynomial algebra in degree 6, and the
full algebra is free of rank four over it. Existence of these squares
does not establish that they come from HH^6(E).

When char k≠2, no class in HH^3(T) evaluates to a nonzero multiple
of tau. Indeed Hochschild cohomology is graded commutative, so an
odd-degree class p satisfies p²=0. Evaluation is an algebra map,
whereas tau²≠0. This rules out the original ordinary degree-three
Hochschild operator; it does not rule out even-degree operators.

## 4. A perfect factorization of the character map

Let chi_C:C→k be the f-character and put d=−e/2+f. This section
requires char k≠2. The corner-dimension matrix of C is

    [[4,2],[2,2]].

For any c in C,

    tr_k(L_d R_c)=chi_C(c).

For c=e,f the respective traces are −4/2+2=0 and −2/2+2=1.
For c in rad C the commuting operators L_d and R_c have nilpotent
product, so the trace is zero. These elements span C.

Now set B=C⊗C, chi_B=chi_C⊗chi_C, and d_B=d⊗d. Tensor-product
traces give tr(L_(d_B)R_b)=chi_B(b) for every b in B. With a basis
(b_i) and its dual (b_i*), define ordinary bimodule maps

    alpha:B→DB⊗_k B,   alpha(1)=sum_i b_i*⊗d_B b_i,
    beta:DB⊗_k B→DB,  beta(lambda⊗b)=lambda b.

The outer bimodule structure is understood. To check alpha is
bimodule-linear, identify DB⊗B with Hom_k(B,B); alpha(1) corresponds
to the right-linear map L_(d_B), and the central-element condition
is precisely right linearity. Beta is bimodule-linear by the dual
action. Their composite satisfies

    (beta alpha)(1)(b)=tr(L_(d_B)R_b)=chi_B(b).

Consequently the source's character map

    eta:B→DB,   eta(a)=chi_B(a)chi_B

equals beta alpha. Since DC has finite left projective dimension,
DB has left projective dimension at most 4; the outer bimodule DB⊗B
has projective dimension at most 4 over B^e. This is therefore a
factorization through a perfect B^e-object.

In characteristic two the source proves eta does not have such a
factorization. Outside two its actual conclusion is reversed, not
merely unsupported by the parity calculation.

## 5. The original induction bimodule has zero evaluated lifts

Retain B⊂E and X, and let I be the stable image of
E⊗_B^L E. There is a finite bimodule Y representing I[−1],
projective separately on both E-sides. Here E has projective dimension
at most 4 on each B-side by Section 2. The signed bar construction
therefore has bounded homology and eventually side-projective
cokernels; taking four finite bimodule cosyzygies of its fifth
cokernel gives such a Y, exactly as in the source with bar signs
restored. Since E^e is symmetric, these cosyzygies preserve separate
projectivity.

For H in k^× let h_H fix C and scale DC by H, and put
sigma_H=h_H⊗h_H and U=E_(sigma_H). Then UX=X. We prove:

    Every bimodule map U→Y evaluates to zero in the stable
    E-module category.

Let m:I→E be induced by multiplication, S=Hom_k(X,X)=k with its
character bimodule structure, pi:E→S the character, and phi=pi m.
Write zeta=f*⊗f* in E. The ordinary bimodule maps S→U are spanned
by b_0(1)=zeta: the common left/right character socle is this line.
The twists preserve the character and fix B pointwise.

The derived map b_0 pi m:E⊗_B^L E→U corresponds by derived
induction–restriction adjunction to

    B→Res_(B^e) U,    b↦chi_B(b)zeta.

The latter is eta followed by the inclusion DB=DC⊗DC→Res U.
Section 4 makes it factor through a perfect B^e-object. Applying
derived induction and then the counit makes b_0 pi m factor through
a perfect E^e-object: induction sends a finite B^e-projective to a
finite E^e-projective. Thus b_0 phi=0 stably.

Symmetric stable duality over E^e identifies the transpose of

    phi_*: stableHom_(E^e)(U[1],I) → stableHom_(E^e)(U[1],S)

with b↦b phi from stableHom_(E^e)(S,U) to
stableHom_(E^e)(I,U). The latter map is zero, because its source is
spanned by b_0 or a quotient of that line. Hence phi_*=0.

Stable tensor–Hom adjunction for the side-projective source U[1]
identifies this with vanishing of the composite after evaluation

    X[1] → IX --mX→ X.

For clarity, this adjunction is valid in any characteristic. An
E^e-projective factorization evaluates to an E-projective
factorization. Conversely embed the side-projective source in a
finite E^e-projective-injective; the embedding splits on the right,
so it remains monic after evaluation. A factorization of the
evaluated map through an E-projective extends over that monomorphism
by injectivity, and ordinary adjunction gives a bimodule-projective
factorization.

Finally mX induces an isomorphism

    stableHom_E(X,IX[−1]) → stableHom_E(X,X[−1])=k.

Here is a short verification that does not assume away the tensor
signs. Evaluate I using J⊗J from Section 3 and put L=IX[−4]. The
tensor of the two triangles supplies three successive levels

    X,    X[−2]⊕X[−2],    X[−4],

with top projection equal to mX after shifting. Let L_1 be the
lower two levels. The degree-three attaching row has entries
±tau_1, ±tau_2. Hence the map from k² to Ext_E^3(X,X)=k²
is an isomorphism. The groups in degrees 1,2,4,5 are zero by
Section 3. The first triangle now gives
stableHom_E(X,L_1[3])=stableHom_E(X,L_1[4])=0.
The second triangle L_1→L→X[−4] therefore identifies
stableHom_E(X,L[3]) with stableHom_E(X,X[−1]). The latter is
one-dimensional by symmetric stable duality and stableEnd_E(X)=k.

Every evaluated map U→Y has zero composite under this isomorphism,
so it is zero. Thus the fixed induction bimodule cannot furnish the
nonzero branch maps used in the characteristic-two construction,
for any H. Other bimodules, other seeds, and even-degree Hochschild
constructions remain outside this obstruction.

## Computation and canonical implications

The exact QPA checks over Q, q=2 are recorded in
[the computation manifest](../../../results/auslander-reiten-counterexample/signed-seed-Q-q2.md).
They check all 100 table products, both dual projective dimensions,
the base Ext groups through degree 8, and the trivial-extension
self-Ext dimensions through degree 9. They do not replace the
all-degree proofs above.

The reusable seed is claim 1 of this thread. The obstruction to the
original degree-three/induction lifts is claim 2. The campaign target
remains open; no Ext-vanishing witness has been constructed.
