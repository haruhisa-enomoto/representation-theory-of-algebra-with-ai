# All kernel forward seeds of the ordinary bimodule shortcut

Date: 2026-10-10T06:50:47+09:00
Agent: /root; constructing proof by /root/cotilting_construction
Constructing agent: /root/cotilting_construction
Status: proved/agent, using the existing rational first inverse-Serre
certificate for one source-object discriminator. No new computation.
Not independently audited or owner-checked.

## 1. Both evaluation maps must be distinguished

Use the ordinary species Gamma_F, quotient a, induction J and complete
mirror seeds of `2026-10-10-063836-ordinary-bimodule-shortcut-and-complete-return-tests.md`.
The argument works for n>=2; the A25 construction uses n=4. Write

    T_F=DF tensor_A^L -,
    C_F=Cone(F tensor_A^L DF --mu--> DA),
    Ctilde_F=Cone(DF tensor_A^L F --eta--> DA).           (1)

These are different ordered evaluations. For ordinary representatives,
mu(x tensor phi)(a)=phi(a x), whereas
eta(phi tensor x)(a)=phi(x a). Their derived maps are obtained using
perfect resolutions with these actual evaluation pairings. The earlier
triangle for the Serre image of the quotient column uses C_F. The
forward images of the kernel columns use Ctilde_F. Neither evaluation
may silently be replaced by the other.

Let P_x denote the vertex-projective induction functor from Db(A) to
Db(Gamma_F); let z denote inflation at the new simple vertex i. Denote
the Serre functor of Gamma_F by S, and retain S_A for A.

## 2. Two elementary inflations and their actual connecting maps

Let x be inflation at d0 with zero i-coordinate, and let t be the
ordinary two-vertex disk on d0,d1, again with zero i-coordinate. Let J0
be induction of the initial line stalk. There are exact derived
triangles of functors

    z(F tensor_A^L -) -> J0 -> x,
    z(F tensor_A^L -) -> P_d0 -> t.                     (2)

Each first map is the inclusion of the i-coordinate. These formulas
remain valid if F is not projective: the displayed derived tensor
is retained.

The already established identities give

    a S z=T_F[n],
    a S J0=S_A[n],
    a S P_d0=S_A[n].                                  (3)

For the last identity, S P_d0 is the injective d0-column, namely x DA;
its totalization is DA[n]. Applying aS to either first map in(2) gives
the actual morphism eta:DF tensor_A^L F->DA, shifted by n. Indeed the
map z(F)->P_d0 lifts along P_i->z to the projective-column map
P_i(F)->P_d0. Its Serre transform, in the d0-coordinate, is precisely
the evaluation eta. The J0 case has the same d0-coordinate and map.
Consequently

    a S x=Ctilde_F tensor_A^L - [n],
    a S t=Ctilde_F tensor_A^L - [n].                    (4)

Thus (4) is an actual cone calculation, not a dimension comparison.

## 3. Every disk column

For the first two disks,

    S P_d0=x S_A,       S P_d1=t S_A.

For r>=2, the injective dr-column is the preceding ordinary projective
disk with coefficient DA:

    S P_dr=P_d(r-1) S_A.

Every injective disk-column with index at least1 is killed by a.
Combining these facts with(4) gives the complete list

    a S^2 P_d0=Ctilde_F tensor_A^L DA tensor_A^L - [n],
    a S^2 P_d1=Ctilde_F tensor_A^L DA tensor_A^L - [n],
    a S^2 P_dr=0,                         2<=r<=n-1.    (5)

In particular, all four disks in the actual n=4 construction are
accounted for. Composing each formula with the individual A-projective
columns gives every ordinary indecomposable kernel-disk seed.

## 4. The remaining kernel generator z(A)

Apply S to P_s->P_i->z. The injective s-column is the three-vertex
representation on d(n-1),i,s with coefficient DA and both arrows Id;
call it Z' DA. The injective i-column has coordinates DF at d0 and DA
at i, with the evaluation arrow. The induced map

    Z' DA -> S P_i

is identity at i and zero elsewhere. It has kernel P_d(n-1) DA,
image z DA, and cokernel x DF. Factoring through this image and taking
the octahedral triangle yields

    P_d(n-1) DA[1] -> S z -> x DF -> P_d(n-1) DA[2].

Since a S P_d(n-1)=0 for n>=2, applying aS and then(4) gives

    a S^2 z=Ctilde_F tensor_A^L DF tensor_A^L - [n].     (6)

The connecting map in the octahedral triangle is not assumed zero;
its neighboring disk term is actually annihilated by the functor.
Equations(5)-(6) cover the FULL kernel of a.

## 5. How this enters the complete ordinary forward seed

Let P=B0^perp and l:Db(A)->P be the left adjoint of its inclusion.
The complete initial forward seed is fW=l a S^2 H_F. The first disk
is literally a summand of H_F, so (5) supplies the compulsory summand

    l(Ctilde_F tensor_A^L DA)[n].                       (7)

Because DA generates Perf(A), its thick image generates
l(Ctilde_F tensor_A^L Perf(A)). Formula(6) contributes no larger
category. Thus this single disk controls all kernel contributions.

For completeness, define the actual quotient-column functor
J_F=a S^2 a^R. Applying aS to the earlier C_F triangle gives

    S_A T_F[n] -> J_F -> T_F(C_F tensor_A^L -)[n]
                  -> S_A T_F[n+1].                    (8)

Its connecting map is the one obtained from the actual induction
counit/evaluation triangle, not a freely chosen zero map. The full
forward-seed category is generated by the kernel category from(7)
and l J_F(B0). This follows from the quotient triangle and
thick(H_F)=a^(-1)(B0). It retains both ordered evaluation defects.

## 6. A compulsory survivor for every radical-ideal choice F=DI

Now take A=A25 and an ordinary two-sided ideal I contained in rad(A),
and set F=DI. Then T_F=I tensor_A^L -. In the fixed vertex convention,
e1 rad(A)=0, so

    F tensor_A P1=D(e1 I)=0.

Equation(1) therefore gives the exact object identity

    Ctilde_F tensor_A^L P1=DA tensor_A P1=I1=S1.        (9)

The simple S1 does not belong to B0. One direct certificate uses the
existing first inverse-Serre calculation: RHom_A(DA,E/F/G) is
concentrated in degree2, with module dimension vectors
(2,5,12), (4,12,33), (21,66,187). Since I1=S1, this says

    RHom(S1,E/F/G) has only degree2, of dimensions(2,4,21).

The formal dg algebra of the exceptional sequence has identities in
degree0 and all nonidentity arrows in degree2. A module with cohomology
in just one degree has all positive-input minimal module operations
zero by degree. Thus the proposed contravariant Yoneda module of S1
would split as the direct sum of these full-support augmentation simples.
If S1 were in B0, full faithfulness and idempotent completeness would
split the exceptional object S1 nontrivially, a contradiction. Hence
l S1 is nonzero.

The exact finite input and rational source are already durable in
`results/gorenstein-symmetry-counterexample/liu-shen-inverse-serre.md`;
the dimension-vector deduction uses its first vertex, not a new test.

By (9), l(Ctilde_F tensor_A^L -) is therefore a nonzero functor on
Perf(A). Since DA generates, the actual compulsory summand(7) is
nonzero. This holds for every radical ideal I, including I=0; whether
its later U-orbit vanishes is a separate question.

The adjoint construction strand proves that U=l(I tensor_A^L -)j[n]
is conservative whenever e2 I e1 is nonzero. Combining that constructing
result with the explicit nonzero seed(7) proves that the RIGHT regular
injective dimension of every such mirror is infinite. Conservativity
alone was not used as a substitute for the seed calculation. This note
does not infer the left-side outcome; that requires the corresponding
adjoint orbit test from the other strand.

## Canonical implications

The complete forward test for the arbitrary ordinary bimodule shortcut now retains both ordered evaluation cones. Every kernel column is accounted for. The compulsory disk seed is nonzero for all radical-ideal parameters; its later mortality is governed by the actual return.
