# Opposite-target and sink repair for the existence form

Date: 2026-09-01T09:55:49+09:00
Agent: codex

## Scope and result

Let `k` be a field and let `Lambda=E direct-sum J` be a finite-dimensional
split basic algebra, where `E=k^r` and `J=rad(Lambda)`.  Retain the actual
associative multiplication

```text
mu:J tensor_E J -> J
```

and put `A=Lambda^op`.  This note repairs the existence-form proof at the
scope fixed by the owner.  It proves, with status `proved/agent`, that there is
an isomorphism

```text
C_sg,L^*(A,A) ~= C^*(S_dg(A),S_dg(A))
```

in `Ho(B_infinity)`.  No assertion is made here that the induced cohomology
map is Keller's specified morphism.

There are two changes from the rejected manuscript proof.

1. In CKWW's grading the relative Leavitt target is
   `C_E^*(L_mu^op,L_mu^op)`, not `C_E^*(L_mu,L_mu)`.
2. Quivers with sinks are handled by one-point-coextension induction on the
   algebra, not by claiming that the no-sink path map descends through sink
   deletion.

The primitive sign, the signed graded opposite, the right-cup sign, and the
small-resolution evaluation sign are fixed below.

## 1. The two Leavitt gradings and the actual algebra opposite

Let `L_CLW` denote the square-zero Leavitt algebra in the grading

```text
|alpha|=1,       |alpha^*|=-1,
```

used by Chen--Li--Wang.  Let `L=L_E(J)` denote the CKWW-graded Leavitt
algebra

```text
|m|=-1,          |f_m|=1.
```

Write `D=L^op` for the **graded** opposite, so

```text
x dot_D y = (-1)^(|x||y|) yx.
```

The convention change is the graded algebra isomorphism

```text
vartheta:L_CLW -> D,
vartheta(e_i)=e_i,
vartheta(alpha)=f_alpha,
vartheta(alpha^*)=-m_alpha.                              (1.1)
```

Indeed, for arrows `alpha,beta`, both of odd parity,

```text
vartheta(alpha) dot_D vartheta(beta^*)
  = f_alpha dot_D (-m_beta)
  = m_beta f_alpha
  = delta_(alpha,beta)e_t(alpha),

sum_alpha vartheta(alpha^*) dot_D vartheta(alpha)
  = sum_alpha f_alpha m_alpha
  = e_i.
```

Thus (1.1) carries both Cuntz--Krieger relations to those of `D`.  It is
degree preserving and invertible.  The unsigned word reversal used in the
rejected manuscript is only an ungraded anti-isomorphism; it is not an
isomorphism to the graded opposite.

Let

```text
S_0=C_sg,R,E^*(Lambda_0,Lambda_0),
Lambda_0=E direct-sum J,       J^2=0.
```

Chen--Li--Wang's square-zero construction gives a `B_infinity`
quasi-isomorphism

```text
F_CLW:S_0^opp -> C_E^*(L_CLW,L_CLW).                    (1.2)
```

Transport along (1.1) gives the correctly typed map

```text
G_0:S_0^opp -> C_E^*(D,D).                              (1.3)
```

No `B_infinity` opposite remains at the target of (1.3).

## 2. The primitive in the opposite source

Let `a=s mu_bar` be the tensor-length-one Maurer--Cartan primitive that
deforms `S_0` to the relative singular complex of `Lambda`.  If `star_opp`
is the product in the opposite tensor bialgebra, then for homogeneous `x`

```text
[-a,x]_(star_opp)=[a,x]_star.                            (2.1)
```

This follows directly from
`x star_opp y=(-1)^(|x||y|)y star x` and `|a|=1`.
Consequently

```text
(S_0^a)^opp=(S_0^opp)^(-a).                              (2.2)
```

The primitive in the domain of (1.3) is therefore `-a`, not `a`.

We now compute its image.  Write

```text
mu(alpha_2 alpha_1)=sum_beta lambda_(alpha_2 alpha_1,beta) beta.
```

At form stage zero, Chen--Li--Wang's path-to-cochain identification has sign

```text
(-1)^((2-0)0+(2-0)(2-0+1)/2)=-1.
```

Hence `mu_bar` corresponds in the suspended parallel-path summand to

```text
-sum lambda_(alpha_2 alpha_1,beta)
   s^(-1)(alpha_2 alpha_1,beta).                         (2.3)
```

Their small path map sends the indicated basis vector to
`s^(-1)beta^*alpha_2alpha_1`, and their linear bar comparison satisfies

```text
Phi(s^(-1)u)(s gamma)=-gamma u.                          (2.4)
```

Equations (2.3)--(2.4), followed by the first Cuntz--Krieger relation, give

```text
F_CLW,1(-mu_bar)(s beta)
 =-sum_(alpha_2,alpha_1)
   lambda_(alpha_2 alpha_1,beta) alpha_2 alpha_1.        (2.5)
```

For a length-two path, (1.1) gives

```text
vartheta(alpha_2 alpha_1)
 = f_alpha_2 dot_D f_alpha_1
 =-f_alpha_1 f_alpha_2.
```

Thus transport of (2.5) is

```text
G_0,1(-mu_bar)(s f_beta)
 =sum_(alpha_2,alpha_1)
   lambda_(alpha_2 alpha_1,beta)f_alpha_1f_alpha_2
 =partial_+(f_beta).                                    (2.6)
```

The image is a unary Hochschild Maurer--Cartan cochain, hence a square-zero
degree-one `E`-derivation of `D`.  A derivation of the Leavitt algebra is
determined by its values on `J^vee`: differentiating the first
Cuntz--Krieger relation determines its values on `J`.  CKWW's uniqueness
calculation is unchanged after graded opposite.  Therefore (2.6) implies

```text
G_0,1(-mu_bar)=partial_D,                                (2.7)
```

where `partial_D` is the differential on

```text
D_mu=(L_mu)^op.
```

This is the correctly typed version of CKWW's identity `Psi(mu)=partial`.

## 3. Primitive twisting and the no-sink comparison

The primitive-twisting lemma applied to (1.3), (2.2), and (2.7) gives a
`B_infinity` morphism with unchanged Taylor coefficients

```text
G_mu:C_sg,R,E^*(Lambda,Lambda)^opp
       -> C_E^*(D_mu,D_mu).                              (3.1)
```

The target twist is exactly the internal Hochschild differential of the dg
algebra `D_mu`; the cup faces and braces are unchanged.

Assume in this section that the radical quiver has no sinks.  Let `P_mu` be
the certified finite relative semi-free `L_mu`-bimodule resolution and

```text
pi_mu:Bar_E(L_mu) -> P_mu
```

the surjective dg quasi-isomorphism from the earlier resolution notes.  The
graded opposite functor is an exact dg equivalence

```text
dgMod-(L_mu^e) -> dgMod-(D_mu^e).
```

It uses the symmetric graded braiding to exchange the two actions.  It sends
`P_mu` to a finite relative semi-free resolution `P_mu^op` of `D_mu`, and it
sends `pi_mu`, its dg section, and its bar homotopy to

```text
pi_D:Bar_E(D_mu) -> P_mu^op.                             (3.2)
```

Here the bar identification reverses the two exterior factors and the bar
word with the Koszul sign of that permutation.  Hence (3.2) is again a
surjective dg quasi-isomorphism and a deformation retract.

Use Chen--Li--Wang's signed evaluation convention on the suspended cell:

```text
phi |-> (-1)^|phi| s^(-1)phi(1 tensor s1 tensor 1).      (3.3)
```

Transporting their square-zero factorization by (1.1), then twisting, gives

```text
G_mu,1=(pi_D)^* rho_D,                                  (3.4)
```

where `rho_D` is a graded vector-space isomorphism from the no-sink
parallel-path model to `Hom_(D_mu^e)(P_mu^op,D_mu)`.  The Taylor coefficients
and (3.4) are unchanged as graded maps by primitive twisting.

Since `G_mu` is a `B_infinity` morphism, `G_mu,1` is a cochain map.  Since
`pi_D` is surjective, `(pi_D)^*` is injective on cochains; (3.4) therefore
forces `rho_D` to be a cochain map.  It is already a graded isomorphism, so it
is a chain isomorphism.  Finally, `(pi_D)^*` is a homotopy equivalence by the
transported deformation retract.  Thus `G_mu,1` is a quasi-isomorphism, and
(3.1) is a `B_infinity` quasi-isomorphism.

This argument is noncircular: it uses the explicit dg resolution and does not
invoke Keller's cohomological invertibility theorem.

## 4. The two remaining sign conventions

The right cup formula must use the compensated block interchange

```text
br_corr=(-1)^(rq) br_graded,                             (4.1)
```

where `br_graded` moves `q` suspended output factors across `r` suspended
inputs.  The displayed composite then evaluates with Chen--Li--Wang's sign

```text
(-1)^(rt+pq),
```

rather than the erroneous `(-1)^(rt+rq+pq)`.  The parity test
`r=t=q=1,p=0` gives `-1`, as required.  Ordered braces require no correction.

The small cochain model uses (3.3), not signless evaluation.  Equivalently,
one may use signless evaluation only after conjugating the small differential,
path map, and all Taylor coefficients by the degree sign on the suspended
summand.  The proof above fixes (3.3) once and makes no such silent
conjugation.

## 5. Absolute assembly in the no-sink case

Let `A=Lambda^op`.  The left--right comparison gives

```text
C_sg,L^*(A,A) ~= C_sg,R^*(Lambda,Lambda)^opp.            (5.1)
```

The split triangular normalization of claim 5 compares the absolute source
in (5.1) with its `E`-relative version.  Since a no-sink Leavitt algebra does
not kill any vertex idempotent, `E=k^r` embeds in `D_mu`; ordinary separable
normalization gives

```text
C_E^*(D_mu,D_mu) ~= C^*(D_mu,D_mu).                      (5.2)
```

CKWW use left dg modules and prove

```text
S_dg(Lambda) ~= per_dg(L_mu).                            (5.3)
```

The regular left `L_mu`-module has endomorphism dg algebra `L_mu^op=D_mu`.
Keller's dg-Morita invariance therefore gives

```text
C^*(D_mu,D_mu)
 ~= C^*(per_dg(L_mu),per_dg(L_mu))
 ~= C^*(S_dg(Lambda),S_dg(Lambda)).                     (5.4)
```

Under the module-side identification used throughout,
`S_dg(Lambda)` is the category denoted `S_dg(A)` in Keller's right-module
convention.  Combining (3.1) and (5.1)--(5.4) proves the required existence
statement whenever the radical quiver has no sinks.

## 6. Sink vertices by one-point-coextension induction

It remains to cover every finite radical quiver.  Suppose `e` is a sink
vertex and put `f=1-e` and `B=fLambda f`.  An arrow starting at `e`
corresponds to a summand of `Je`; hence the sink condition is exactly

```text
Je=0.
```

Therefore `fLambda e=0`, `eLambda e=k`, and, in the block order `(e,f)`,

```text
Lambda = [ k          eLambda f ]
         [ 0          B         ].                       (6.1)
```

Thus `Lambda` is a one-point coextension of `B` by the finite-dimensional
right `B`-module `eLambda f`.  Moreover,

```text
rad(B)=fJf,
```

so `B` is again split basic and its radical quiver is obtained by deleting
the sink `e`, with its actual induced radical multiplication.

Chen--Li--Wang prove that a finite-dimensional algebra satisfies the
existence form of Keller's conjecture if and only if any one-point
coextension does.  On the two sides, their proof supplies respectively a
strict `B_infinity` quasi-isomorphism of singular Hochschild complexes and a
quasi-equivalence of dg singularity categories, followed by Hochschild
dg-Morita invariance.  Hence the desired existence statement holds for
`Lambda` if and only if it holds for `B`.

Induct on the number of primitive idempotents.  If the radical quiver has no
sinks, Section 5 applies.  If it has a sink and more than one vertex, use
(6.1) and the induction hypothesis for `B`.  If it consists of one sink
vertex, then `J=0` and `Lambda=k`; both singular sides are acyclic and the
statement is immediate.  This proves the theorem for every finite radical
quiver without extending the no-sink path map beyond its valid scope.

## Source locators

- Chen--Li--Wang, arXiv:2007.06895v3:
  - graded `B_infinity` opposite/transpose and the Hochschild opposite:
    TeX lines 986--1103 and 1488--1519;
  - path-to-cochain sign and the no-sink path model: lines 3195--3290 and
    3474--3518;
  - signed evaluation and the linear bar formula: lines 3768--3882;
  - square-zero `B_infinity` theorem and its Morita orientation: lines
    3138--3164;
  - one-point dg-category and singular-cochain invariance: lines 476--508,
    2302--2468, and 3102--3127.
- Chen--Keller--Yu Wang--Zhengfang Wang, arXiv:2109.11278v3:
  - dg Leavitt differential and its uniqueness: TeX lines 438--620;
  - left-module perfect-category convention and generator opposite: lines
    789--791 and 918--934;
  - `End_SY(E)=L_mu^op` and `S_dg(Lambda)~=per_dg(L_mu)`: lines 1604--1613
    and 1764--1768;
  - deformation identity `Psi(mu)=partial`: lines 1840--1855.
- [Certified corrected dg Leavitt
  resolution](2026-08-31-083206-general-corrected-dg-leavitt-resolution.md).
- [Finite relative semi-free realization and bar
  retract](2026-08-31-084137-semifree-dg-leavitt-resolution.md).
- [Primitive-twisting lemma](2026-08-07-011534-primitive-twisting-route.md).
- [Split triangular normalization](2026-08-07-215444-separable-triangular-normalization-and-proof.md).

## Canonical implications

- Claim 4 is repaired at the correct CKWW-oriented target and returns to
  `proved/agent`.
- The existence form for every split basic finite-dimensional algebra with
  arbitrary radical multiplication is `proved/agent`.
- The sink case is obtained by one-point-coextension induction and no longer
  depends on an unproved descent of the path map or its Taylor coefficients.
- Claim 6 remains open: this proof does not identify the resulting
  cohomology isomorphism with Keller's specified morphism.
