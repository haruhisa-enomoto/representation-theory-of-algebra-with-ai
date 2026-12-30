# Modular equivariant obstructions and an exact A4 lift

Date: 2026-09-09T20:05:07+09:00
Agent: /root and /root/fresh_arc_route; restriction proof by /root/fresh_nakayama_route; independent audits by /root/fresh_gsc_route and /root
Status: proved/agent, with a source-matched multiplicative spectral sequence
Conventions: finite left modules; G acts by k-algebra automorphisms; a lift means an honest A#kG-module structure, not a projective equivariant structure.

## 1. Statement

Let k be any field, A a finite-dimensional k-algebra, G a finite group acting on A, and N a finite A#kG-module. Write M for its restriction to A and R=End_A(M). Suppose:

1. There is a G-equivariant unital k-algebra homomorphism epsilon:R->k. The scalar map k->R is its section.
2. Ext_A^1(M,M) is one-dimensional and its induced G-action is trivial.
3. Ext_A^q(M,M)=0 for every q>=2.

Then Ext_(A#kG)^n(N,N) is nonzero for at least one n>0. This includes the modular case char(k) dividing |G|. No self-injectivity assumption on either algebra is needed for this obstruction.

In particular hypothesis 1 holds whenever R is local with residue algebra k: its residue map is preserved by every k-algebra automorphism, including the conjugation action supplied by N. For the single Liu--Schulz module, application requires the already established triviality of the induced action on its one-dimensional first Ext. This note proves the implication from those hypotheses; it does not replace their family-specific verification.

The conclusion is failure of full self-orthogonality. It does not assert that the original first extension survives the modular lift.

## 2. The precise multiplicative spectral sequence

Put B=A#kG and H=H^*(G,k). Negron's multiplicative Ext spectral sequence gives

    E_2^(i,j)=H^i(G,Ext_A^j(M,M)) => Ext_B^(i+j)(N,N).

It is a first-quadrant spectral sequence, with differential d_r of bidegree (r,1-r), converging to the associated graded of the Yoneda algebra. This statement applies in arbitrary characteristic: take the Hopf algebra Gamma=kG, whose antipode is bijective.

Exact primary source: Cris Negron, *Spectral Sequences for the Cohomology Rings of a Smash Product*, arXiv:1401.3551v2, local file `references/items/arxiv/1401.3551v2/source/arxiv-source.tex`. The arbitrary-characteristic and group-algebra conventions are at lines 95--107. The cochain-level algebra identification is at lines 1888--1911; the multiplicative Ext spectral sequence and its row/column filtration proof are at lines 1919--1942, label `lastocor`. The source was read directly, including the proof and the identification with the group LHS construction at lines 1944--1955. The source's result is stronger than a vector-space spectral sequence; multiplicativity is essential here.

Choose a nonzero invariant eta in E_2^(0,1). The only nonzero rows are

    E_2^(*,0)=H^*(G,R),
    E_2^(*,1)=H eta.

Here the second equality also identifies the action of scalar group cohomology: multiplication by the scalar image of b in H^i(G,R) sends eta to b eta. This follows from the ordinary coefficient cup product and the fact that the unit of R acts as the identity on Ext_A^1(M,M).

The maps k->R->k induce a split pair of maps on group cohomology; epsilon_* is a graded algebra homomorphism. In particular every scalar class of H remains nonzero when considered in E_2^(*,0). It need not remain nonzero at E_infinity. No augmentation of the derived endomorphism algebra is assumed: epsilon_* is used only on the row-zero E_2 group, after computing the differential there.

## 3. What self-orthogonality would force

Assume for contradiction that Ext_B^n(N,N)=0 for all n>0. On the two-row page the only possible nonzero differential is

    d_2:E_2^(i,1)->E_2^(i+2,0).

There are no later differentials. Set

    delta=d_2(eta) in H^2(G,R),
    e=epsilon_*(delta) in H^2(G,k).

For b in H^i, the derivation rule and the absence of outgoing row-zero differentials give

    d_2(b eta)=(-1)^i b delta.

The equality is on E_2; a scalar class is not being assumed permanent. If r>0, every scalar class a in H^r, viewed in E_2^(r,0), must die. For r=1 no differential can reach it, so

    H^1(G,k)=0.

For r>=2 it must be d_2(b eta) for some b in H^(r-2). Applying epsilon_* gives a=+/-b e. Therefore

    H^r(G,k)=e H^(r-2)(G,k) for every r>=2.          (*)

In particular H^3(G,k)=0. We do not assume e is nonzero, and we do not need to claim that H is a polynomial ring. The equation (*) alone will contradict finite-group cohomology.

If |G| is invertible in k, all positive group cohomology with any coefficients vanishes. Then eta has no possible outgoing differential and survives to Ext_B^1(N,N), already a contradiction. It remains to treat characteristic p with p dividing |G|.

## 4. The integral coefficient obstruction

For every finite group G, each H^r(G,Z) for r>0 is a finite abelian group. Indeed the standard finite-rank bar terms give finite generation in each degree, while averaging over Q makes its rationalization zero.

The coefficient sequence 0->Z --p--> Z->F_p->0 gives, for r>=0,

    0 -> H^r(G,Z)/p -> H^r(G,F_p)
      -> H^(r+1)(G,Z)[p] -> 0.                    (**)

Consequently, for every s>=2,

    H^(s-1)(G,F_p)=H^(s+1)(G,F_p)=0
    implies H^s(G,F_p)=0.                         (***)

To prove this, the first vanishing and (**) imply H^s(G,Z)[p]=0. Since H^s(G,Z) is finite, also H^s(G,Z)/p=0. The second vanishing implies H^(s+1)(G,Z)/p=0, hence H^(s+1)(G,Z)[p]=0. Now (**) in degree s has zero terms on both ends.

Scalar extension gives H^r(G,k)=k tensor_(F_p) H^r(G,F_p), so the same adjacent-degree implication holds over k. Apply it with s=2 to H^1=H^3=0. This forces H^2(G,k)=0, hence e=0. Equation (*) now forces

    H^r(G,k)=0 for every r>0.                     (V)

Thus the hypothesized polynomial-ring pattern is impossible as soon as positive mod-p cohomology is nonzero. The argument below proves that nonvanishing directly and avoids finite generation, support varieties, periodicity, or a classification of periodic groups.

## 5. Positive mod-p cohomology cannot all vanish

Choose a subgroup C_p of G and write h=[G:C_p]. Consider the complex regular representation rho=C[G]. Restricted to C_p it is h copies of its regular representation. Let x in H^2(C_p,F_p) be the reduction of the first Chern class of a faithful complex character. The powers of x are all nonzero: the cyclic group calculation gives H^*(C_p,Z)=Z[t]/(p t) with |t|=2, and x is the reduction of t. For p=2 one may equivalently write x=u^2 where |u|=1 in mod-2 cohomology.

Naturality and the Whitney product formula give the total Chern class after restriction and mod-p reduction:

    res_(C_p)^G c(rho)
      = product_(j=0)^(p-1) (1+j x)^h
      = (1-x^(p-1))^h.

Its highest coefficient is (-1)^h x^((p-1)h), which is nonzero, regardless of whether p divides h. Thus the mod-p Chern class

    c_((p-1)h)(rho) in H^(2(p-1)h)(G,F_p)

is nonzero. This contradicts (V), completing the proof in the modular case.

This is a direct standard Chern-class argument, not an invocation of group-cohomological finite generation. The existence and naturality of integral Chern classes of finite-group representations are documented, for example, in Leonard Evens, *On the Chern classes of representations of finite groups*, Transactions of the AMS 115 (1965), 180--193, DOI 10.1090/S0002-9947-1965-0212099-X, introduction on printed page 180. The regular-representation computation above is supplied in full. The Benson original was read as a rendered page because the preparation tool produced an empty text derivative; no OCR text is used as evidence. Original: `[local literature archive: e/evens/on-the-Chern-classes-of-representations-of-finite-groups.pdf]`; checked image: `references/derived/pages/on-the-Chern-classes-of-representations-of-finite-groups_p1.png`.

## 6. Immediate extension to a single higher extension

The same proof holds if, for some d>=1, Ext_A^d(M,M)=k with trivial G-action and every other positive Ext_A^j(M,M) vanishes. Retain hypothesis 1. The only rows are now 0 and d, and the only possible differential is d_(d+1). If N were self-orthogonal, its projected transgression e in H^(d+1)(G,k) would satisfy

    H^r(G,k)=0 for 1<=r<=d,
    H^r(G,k)=e H^(r-d-1)(G,k) for r>=d+1.

In particular H^d=H^(d+2)=0. Apply (***) with s=d+1 to obtain H^(d+1)=0. Thus e=0, all positive group cohomology vanishes, and Section 5 again contradicts p dividing |G|. In the nonmodular case the invariant extension in degree d survives directly.

## 7. An explicit degree bound

Under the hypotheses of Section 6, the first surviving positive self-extension can be detected in a finite range. If char(k)=p divides |G|, put

    D=2(p-1)|G|/p,
    L=max(d+2,D).

Then

    Ext_B^n(N,N)!=0 for some 1<=n<=L.

If |G| is invertible in k, then Ext_B^d(N,N)=k.

The modular bound was proposed by /root and independently checked here. To prove it, assume only Ext_B^n(N,N)=0 for 1<=n<=L; no vanishing beyond L is used. Row-zero scalar classes in degrees 1 through d have no possible incoming differential, so H^1 through H^d vanish. The only possible incoming differential at (d+2,0) comes from

    E_(d+1)^(1,d)=H^1(G,k) eta=0.

Since d+2<=L, its row-zero scalar classes must also vanish: H^(d+2)(G,k)=0. The adjacent-degree coefficient argument (***) now forces H^(d+1)(G,k)=0, hence the projected transgression e is zero.

Section 5 supplies a nonzero scalar Chern class c in H^D(G,k). Its image under k->R cannot be a d_(d+1) boundary: every such boundary has the form +/-b delta and has augmentation +/-b e=0, whereas the augmentation of the scalar image of c is c!=0. If the potential source has negative horizontal degree, there is simply no incoming differential. Row zero has no outgoing differential, and no other differential can reach it. Thus this class survives in E_infinity^(D,0), which forces Ext_B^D(N,N)!=0. Since D<=L, this contradicts the assumed finite range of vanishing.

For |G| invertible, the spectral sequence is concentrated in horizontal degree zero, so the degree-d invariant extension survives and is exactly k. This proves the nonmodular statement as well.

## 8. Scope and evidence boundary

The argument excludes every finite-group equivariant lift satisfying the stated hypotheses, including modular lifts. A nontrivial one-dimensional G-character on the unique positive Ext does not satisfy the hypotheses; its group-cohomology row need not be the free rank-one H-module used above. An endomorphism algebra without a G-equivariant scalar augmentation also lies outside the proof. Multiple positive Ext rows introduce additional differentials, and no claim about them is made.

The field may be arbitrary; no algebraic closure, finite-constant descent, trace splitting by dimension, or averaging in the modular case is used. Only the scalar augmentation is split. Genuine equivariance is needed to form N and the induced conjugation action entering Negron's spectral sequence.

The full Tachikawa II conjecture remains open. This theorem closes a particular proposed counterexample mechanism. Publication novelty is not asserted. The proof uses no module computation or data output.

## 9. Additional restrictions on modular lifts

Let A be a finite-dimensional k-algebra, G a finite group acting on A by
k-algebra automorphisms, and B=A semidirect G its skew group algebra.
All modules are finite left modules. A B-module N consists of an
A-module M and invertible semilinear maps theta_g satisfying

```text
theta_g(a m)=g(a) theta_g(m),
theta_g theta_h=theta_(gh).
```

### 9.1. The exact degree-one restriction kernel

Put R=End_A(M), with G-action g.r=theta_g r theta_g^(-1). Then

```text
ker[Ext_B^1(N,N) -> Ext_A^1(M,M)] = H^1(G,R).
```

The equality is a natural vector-space identification. It follows
directly from classifying A-split extensions, without a collapse
assumption for a change-of-rings spectral sequence.

Indeed choose an A-linear splitting of such an extension and identify
its middle module with M direct-sum M. The G-action has the form

```text
theta_g^E = [[theta_g, c_g theta_g], [0,theta_g]],
```

where c_g belongs to R. The multiplication law is precisely

```text
c_(gh)=c_g+g.c_h.
```

Changing the A-splitting by t in R replaces c_g by c_g+g.t-t.
Conversely every such cocycle defines a B-module extension, and its
class is split over B exactly when it is a coboundary. Baer addition
corresponds to addition of cocycles. This proves the kernel formula.

More generally, any G-equivariant unital augmentation R->k splits the
scalar inclusion as G-modules. The same cocycle argument therefore
injects H^1(G,k) into Ext_B^1(N,N) under that hypothesis alone.

Suppose now M is indecomposable and R/rad R=k as a k-algebra. Conjugation
preserves rad R and induces the identity on this residue field, so

```text
R=k.1 direct-sum rad R
```

is a G-equivariant vector-space decomposition. Consequently

```text
Hom(G,k_add)=H^1(G,k) -> H^1(G,R) -> Ext_B^1(N,N)
```

is injective. Explicitly a group homomorphism chi:G->k_add gives

```text
theta_g^E = [[theta_g, chi(g) theta_g], [0,theta_g]].
```

If this extension split, a t in R would satisfy
chi(g).1=g.t-t up to sign. Reducing modulo rad R gives chi(g)=0
for every g. Thus every nonzero chi yields a nonzero self-extension.

In characteristic p>0, rigidity of N therefore forces

```text
p does not divide the order of G_ab.
```

For a finite group, Hom(G,k_add) is nonzero exactly when its
abelianization has nontrivial p-primary part. This conclusion only
concerns the abelianization, not the order of G itself. In
characteristic zero Hom(G,k_add)=0, so this particular obstruction
is vacuous.

### 9.2. Eventual self-Ext vanishing forces kG-projectivity

**Theorem.** For an arbitrary finite B-module N, if
Ext_B^i(N,N)=0 for all sufficiently large i, then restriction of N
to kG is projective. No indecomposability or residue-field hypothesis
is required. In particular the conclusion holds for every
self-orthogonal B-module.

**Proof.** For a kG-module V, give V tensor_k N a B-action by

```text
a(v tensor n)=v tensor a n,
g(v tensor n)=g v tensor theta_g n.
```

These actions satisfy the skew relation. Tensoring a group-cohomology
extension of k by k with N therefore defines a characteristic map

```text
H^*(G,k) -> Ext_B^*(N,N).
```

After restriction to kG this is the usual map obtained by tensoring
group extensions with the group module W=Res_(kG) N:

```text
H^*(G,k) -> Ext_(kG)^*(W,W).
```

In particular this is the standard action on the identity of W.
Its kernel equals the annihilator of the resulting action on the
whole self-Ext ring: the action is Yoneda multiplication by the
characteristic class, and the ring contains its identity.

First suppose k is algebraically closed of characteristic p>0.
If Ext_B^i(N,N)=0 for i>=d, every cohomology class of degree at least
d maps to zero after restriction. Hence every positive even class
in H^*(G,k) has a power in the annihilator of Ext_(kG)^*(W,W).
The support variety of W, defined using this annihilator in the even
cohomology ring, is therefore just the origin. The exact classical
support-projectivity criterion cited below implies W is projective.
The zero module is immediate.

For arbitrary k of positive characteristic, extend to its algebraic
closure. Ext base change for finite modules over a finite-dimensional
algebra preserves the eventual vanishing, so the argument makes
kbar tensor W projective over kbar G. Projectivity descends under
this faithfully flat field extension. In characteristic zero, or
whenever the characteristic does not divide |G|, Maschke's theorem
already gives projectivity. QED.

Thus, in characteristic p, the dimension of any such N is divisible
by the order of a Sylow p-subgroup: restriction of its projective
kG-module to that subgroup is free over the local group algebra.

The theorem does not assert that restriction preserves self-Ext
vanishing. It uses only the scalar group-cohomology action after
restriction. It also does not assert projectivity over B.

### 9.3. Exact source for the support step

The local catalog was checked first. The needed result is already in
Maurice Auslander and Jon F. Carlson, *Almost-split sequences and group
rings*, Journal of Algebra 103 (1986), 122--140,
[DOI 10.1016/0021-8693(86)90173-0](https://doi.org/10.1016/0021-8693(86)90173-0).

At the start of Section 5, printed pages 134--135, the authors work
over an algebraically closed field of characteristic p>0 and define
the variety of a module from the annihilator of its full self-Ext
ring in the even group-cohomology ring. Lemma 5.1(iii), printed
page 135, identifies trivial variety with projectivity. This is
exactly the input used above. The field extension and descent are
separate steps in our proof, not an enlargement of that source's
stated convention.

The existing derivative is
`references/derived/text/benson-auslander-carlson-almost-split-sequences-and-group-rings.txt`,
lines 762--787. The load-bearing definition and lemma were also
visually checked against PDF pages 13--14, rendered as

```text
references/derived/pages/auslander-carlson-support-projectivity/
  almost-split-sequences-and-group-rings_p13.png
  almost-split-sequences-and-group-rings_p14.png
```

No collapse of the full skew-group spectral sequence, finite
generation inference by itself, new modular counterexample, or
publication novelty claim is made.

## 10. A modular lift with projective group restriction and infinite self-Ext

Root constructed this family and calculated its self-Ext series. /root/fresh_gsc_route independently checked every group relation, module action and cohomology calculation below.

Let char k=2, let F_4 be contained in k, and choose omega with
omega^2+omega+1=0. Let q in k have infinite multiplicative order and
lambda!=0. Set

    A=k<x,y,z>/(x^2,y^2,z^2,xy-q yx,yz-q zy,zx-q xz),
    M_lambda=A/(x+lambda y)A.

All modules are right modules. A PBW basis gives dim A=8. On the basis
1,y,z,yz of M_lambda the nonzero generator products are

    1x=lambda y,  zx=q lambda yz,
    1y=y,         zy=q^-1 yz,
    1z=z,         yz=yz.

In the last entry the first y is the module basis vector. The parameter
q+q^-1 is nonzero, as are q+1 and 1+q^-2.

We use a LEFT coherent semilinear group action theta_g on the right
A-module. For the standard skew product B=A#G this gives the right
B-action m*(1#g)=theta_(g^-1)(m). This inversion is the right-module
convention; conjugation on End_A(M) is theta_g f theta_g^-1.

### 10.1. Algebra automorphisms and the actual finite group

Put c=1+q^-2. For a in F_4, compose conjugation by 1+a x with the
transvection y -> y+c a^2 zx, fixing x,z. Each is an automorphism.
The transvection preserves the relations because
y(zx)+(zx)y=0, (zx)^2=0, and its other possible added products contain
a repeated x or z. Degree-two radical products are central in this
three-generator cyclic quantum exterior algebra. Thus the two maps
commute, and their composition is

    phi_a(x)=x,
    phi_a(y)=y+a(1+q^-1)xy+c a^2 zx,
    phi_a(z)=z+(q+1)a xz.

Because (1+a x)(1+b x)=1+(a+b)x and a^2+b^2=(a+b)^2,

    phi_a phi_b=phi_(a+b).

Let tau scale x,y by omega and z by omega^2. It preserves the relations,
has order three, and

    tau phi_a tau^-1=phi_(omega a).

For the transvection coefficient the conjugated coefficient is
omega^2 c a^2=c(omega a)^2; the inner-conjugation parameter becomes
omega a. The action of P=F_4^+ is faithful, since the coefficient of
xy in phi_a(y) detects every nonzero a. The resulting group is the
order-twelve group P semidirect C_3, namely A4.

### 10.2. The coherent semilinear module action

Define

    u_a=1+lambda a y+lambda a^2 z+q lambda^2 a^3 yz,
    theta_a(1)=u_a,
    theta_a(y)=y+q lambda a^2 yz,
    theta_a(z)=z+q lambda a yz,
    theta_a(yz)=yz,
    theta_tau=diag(1,omega,omega^2,1).

The semilinearity can be checked at the cyclic generator. The operators
xy and zx on M_lambda are respectively zero and the map taking
1 to q lambda yz and all radical basis vectors to zero. Hence

    u_a phi_a(y)=y+q lambda a^2 yz,
    u_a phi_a(z)=z+q lambda a yz,
    u_a phi_a(x)=lambda y+q lambda^2 a^2 yz.

The first and last identities give u_a phi_a(x+lambda y)=0. Thus
1 -> u_a defines a well-defined phi_a-semilinear map, and its values
on the remaining basis vectors are precisely those displayed above.
For tau the relation generator is merely scaled by omega, so its
diagonal map is tau-semilinear.

Write N_a=theta_a-1. Its only possibly nonzero composite N_a N_b
has value on 1 equal to

    q lambda^2(a^2 b+a b^2)yz.

Since (a+b)^3=a^3+b^3+a^2b+ab^2 in characteristic two, this proves

    theta_a theta_b=theta_(a+b).

The diagonal map gives theta_tau theta_a theta_tau^-1=theta_(omega a),
including the a^3 term because omega^3=1. These are honest group
relations, not a projective action. Therefore the formulas define a
right B=A#A4-module N_lambda.

### 10.3. Group restriction, Frobenius property and nonprojectivity

The four vectors

    1, N_1(1), N_omega(1), N_1 N_omega(1)

are independent. The final vector is q lambda^2 yz, while the y,z
coefficient determinant of the middle two is
lambda^2(omega^2+omega)=lambda^2. The full determinant is q lambda^4.
The cyclic map kP -> M_lambda sending the group-algebra generator
to 1 is therefore an isomorphism. Restriction to P is regular.
Since [G:P]=3 is invertible in k, induction from P and the usual
coset splitting show that N_lambda restricted to kG is projective.

One can see the independence of the group restriction from lambda
even more explicitly in the basis

    1, Y=lambda y, Z=lambda z, W=q lambda^2 yz.

Then theta_a(1)=1+aY+a^2Z+a^3W, theta_a(Y)=Y+a^2W,
theta_a(Z)=Z+aW; tau has the same four diagonal weights as before.

The algebra B has dimension 8*12=96 and is Frobenius, hence
self-injective. An explicit Frobenius functional takes the coefficient
of xyz in the identity-group component. To test nondegeneracy against
a nonzero component a_g#g, multiply by b#g^-1, choosing b so that
the coefficient of xyz in a_g g(b) is nonzero. This is possible by
the Frobenius pairing on A. The other components do not contribute
to the identity coefficient in that test.

No symmetric-algebra assertion is made for B: tau scales xyz by omega,
so the displayed symmetrizing form on A is not G-invariant.

N_lambda is not B-projective. Restriction of a B-projective is
A-projective, whereas M_lambda has dimension four over the local
eight-dimensional algebra A, whose finite projectives are free.

### 10.4. Endomorphisms and their group action

An A-endomorphism is determined by the image of 1, which must annihilate
x+lambda y. Its z coefficient must vanish because

    z(x+lambda y)=lambda(q+q^-1)yz !=0.

Consequently

    R=End_A(M_lambda)=k*1 direct_sum k*epsilon direct_sum k*zeta,
    epsilon(1)=y, epsilon(z)=yz,
    zeta(1)=yz,
    (rad R)^2=0.

Conjugating these operators by the displayed theta maps gives exactly

    a(epsilon)=epsilon+lambda(q+1)a^2 zeta,
    a(zeta)=zeta,
    tau(epsilon)=omega epsilon,
    tau(zeta)=zeta.                                      (1)

Thus R=k direct_sum V as G-modules, with V=k epsilon+k zeta. Invariants
in V are precisely k zeta. It follows already that

    End_B(N_lambda)=k[zeta]/(zeta^2).                     (2)

### 10.5. Group cohomology, including the coefficient extension

Put H^*(P,k)=k[s,t], with s(a)=a and t(a)=a^2 in degree one.
These two characters are independent over k. The usual periodic
resolution for C_2 in characteristic two and its tensor product give
the polynomial cohomology ring. Conjugation by tau acts on cochains
using a -> omega^-1 a; hence

    tau(s)=omega^2 s,       tau(t)=omega t.

As |G/P|=3 is invertible, group cohomology for G is the C_3-invariant
part of the P-cohomology. Therefore

    H^*(G,k)=k[s^3,t^3,st]/(s^3 t^3-(st)^3),
    H_k(z)=(1+z^3)/((1-z^2)(1-z^3)).                    (3)

For V, use the exact sequence 0 -> k zeta -> V -> k epsilon -> 0.
Its P-extension class is d*t, where d=lambda(q+1)!=0, by (1).
Every connecting homomorphism in the long exact cohomology sequence
is multiplication by d*t and is injective on k[s,t]. Thus, as a
graded module via the inclusion of zeta,

    H^*(P,V)=k[s,t]/(t)=k[s].

The weight of its degree-r class s^r zeta is omega^(2r).
The quotient coefficient epsilon has weight omega; this agrees with
the weight of t in the connecting map, so the calculation respects
the C_3-action throughout. Hence

    sum_r dim H^r(G,V) z^r = 1/(1-z^3),
    H^1(G,R)=0.                                         (4)

### 10.6. The actual deformation and the first extension

The formulas above are polynomial in lambda and hold with lambda
replaced by lambda+h over k[h]/(h^2), keeping phi_a and tau fixed.
They therefore supply an actual first-order B-module deformation.
On restriction to A its extension cochain sends the first relation
generator x+lambda y to y, since

    1*(x+lambda y)=h y

in the deformed module. This represents the nonzero standard class
eta in Ext_A^1(M_lambda,M_lambda)=k. The familiar rank-one resolution
also gives Ext_A^j(M_lambda,M_lambda)=0 for j>=2. In particular the
deformation is nonsplit even after restriction to A.

Explicitly, the successive right-free differentials are left
multiplication by x+lambda q^-j y, j=0,1,... . In the Hom complex
their values on 1 and z are respectively
lambda(1+q^-j)y and lambda(q+q^(-j-1))yz; they kill y,yz.
The j=0 image is k yz, and every j>=1 image and kernel is
span(y,yz). Infinite order of q excludes every exceptional zero
coefficient used here. This checks the entire Ext assertion and
identifies eta with the class of y.

The five-term sequence and (4) now give

    Ext_B^1(N_lambda,N_lambda)=k,

with restriction an isomorphism onto k eta. This also proves that
the G-action on the one-dimensional Ext_A^1 line is trivial.

### 10.7. The complete higher self-Ext calculation

Use the multiplicative spectral sequence

    E_2^(p,q)=H^p(G,Ext_A^q(M_lambda,M_lambda))
        => Ext_B^(p+q)(N_lambda,N_lambda).

It has only rows q=0,1. Scalar endomorphisms make every row-one
element a product b*eta for b in H^*(G,k). The lifted extension in
Section 10.6 makes d_2(eta)=0. Row-zero elements have no outgoing d_2,
so the derivation rule gives d_2(b*eta)=0 for every b. There are no
other possible differentials, and the spectral sequence collapses.
Filtration extensions do not change vector-space dimensions.

Combining (3)--(4), the exact Hilbert series is

    sum_(r>=0) dim Ext_B^r(N_lambda,N_lambda) z^r
      =(1+z)(1+z^3)/((1-z^2)(1-z^3)) + 1/(1-z^3).        (5)

The first dimensions are

    2,1,1,4,3,3,6,... .

Every positive degree is nonzero: H^even(G,k) contains a power of
st, so H^r(G,k)+H^(r-1)(G,k) is nonzero for every r>=1.
Thus projectivity of the restriction to kG does not suppress these
self-extensions over the skew algebra.

The multiplicative spectral sequence is source-matched to Cris
Negron, *Spectral Sequences for the Cohomology Rings of a Smash
Product*, arXiv:1401.3551v2, local
`references/items/arxiv/1401.3551v2/source/arxiv-source.tex`:
arbitrary characteristic and group-algebra actions at lines 95--107;
the graded-algebra cochain identification at 1888--1911; and the
multiplicative spectral sequence at 1919--1942. The independent auditor
read these exact passages. Their left-module statement applies to
the present right-module convention by taking opposite algebras.

The result is an audited modular test, not a Tachikawa counterexample.
No computational engine is used.

## Canonical implications

Boundedness claim 106 records the single-positive-degree obstruction and the
modular restriction criteria. Claim 92 now excludes every finite-group lift
of the single Liu--Schulz module, even when the group order is not invertible.
Its tensor assertion for several factors still requires invertible group order.
The explicit A4 family meets the group-projectivity and degree-one kernel
tests but retains self-Ext in every positive degree. Thus those necessary
conditions alone do not produce the desired Tachikawa II witness.

Root proposed the scalar-cocycle and single-extension tests, supplied the
regular Chern-class argument and the finite detection bound, and constructed
the A4 family. /root/fresh_arc_route proved and source-checked Sections 1--8;
/root/fresh_nakayama_route proved the support restriction and independently
checked the scalar cocycles; /root/fresh_gsc_route independently audited the
single-extension argument and the A4 construction. Root checked the complete
proofs, Negron's exact TeX passages, and the support and Chern source images.
These are proved/agent results, not owner-checked proofs or a novelty claim.
The full classical goal, target and resolution counts are unchanged.
