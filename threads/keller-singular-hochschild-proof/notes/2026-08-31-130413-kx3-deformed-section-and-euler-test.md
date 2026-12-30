# Explicit deformed bar section and Euler-class test for `k[x]/(x^3)`

Date: 2026-08-31T13:04:13+09:00
Agent: codex

## Scope and result

This is the first stratum of the reopened strong-canonicality campaign.  Let

```text
Lambda=k[x]/(x^3),  E=k,  a=x,  b=x^2,
alpha=a^vee,        beta=b^vee.
```

The dg Leavitt algebra has

```text
partial(alpha)=0,       partial(beta)=alpha^2,
partial(a)=alpha b,     partial(b)=0,
```

and relations

```text
a alpha=1,  a beta=0,  b alpha=0,  b beta=1,
alpha a+beta b=1.
```

The corrected small resolution has

```text
d_P(u)=v-alpha v a-beta v b+alpha u alpha b.
```

The result of this stratum is `proved/agent` at this example:

1. the suspended cell has a finite explicit dg lift to the ordinary
   direct-sum normalized bar resolution;
2. the lift contains one nonzero arity-two correction, so the existential
   section cannot be treated as the old square-zero section; and
3. after imposing the correct signed suspended coordinate, the canonical
   Euler derivation class agrees with the primitive-twisted small comparison.

The third statement is a check on one load-bearing odd class, not a proof of
strong canonicality for all classes of this algebra or for general split
basic algebras.

## 1. A finite deformed lift of the cell `u`

Write

```text
[z_1|...|z_n]
 =1 tensor s z_1 tensor ... tensor s z_n tensor 1
```

in the normalized relative bar resolution of `L_mu`.  Define

```text
B=-[alpha]a-[beta]b-[alpha|alpha]b.                       (1.1)
```

The unchanged bar projection satisfies

```text
pi([z])=D(z),       pi([z_1|z_2])=0,
D(alpha)=-u alpha,  D(beta)=-u beta.
```

Consequently

```text
pi(B)=u(alpha a+beta b)=u.                               (1.2)
```

We now check the differential using the bar signs in CLW TeX lines
1420--1435.  The arity-one part gives

```text
d(-[alpha]a-[beta]b)
 =1 tensor 1-alpha tensor a-beta tensor b
  -[alpha]alpha b+[alpha^2]b.                            (1.3)
```

Since `partial(alpha)=0` and `partial(b)=0`, the arity-two term has

```text
d(-[alpha|alpha]b)
 =-alpha[alpha]b+[alpha]alpha b-[alpha^2]b.              (1.4)
```

Adding (1.3) and (1.4) yields

```text
d(B)=1 tensor 1-alpha tensor a-beta tensor b-alpha[alpha]b.
```

The Leavitt relations `a alpha=1` and `b alpha=0` give

```text
alpha B alpha b=-alpha[alpha]b.
```

Therefore

```text
d(B)
 =iota(v-alpha v a-beta v b)+alpha B alpha b
 =iota(d_P(u)).                                          (1.5)
```

Together with the canonical arity-zero inclusion, (1.1) defines a dg
`L_mu`-bimodule section on `P_mu`.  Equations (1.2) and (1.5) verify it
directly.  The additional term `-[alpha|alpha]b` is dual to the reduced
coproduct `Delta(beta)=alpha tensor alpha`; it is the first finite
bar--cobar correction caused by the nonzero multiplication `a^2=b`.

## 2. The signed small coordinate

Let `phi:P_mu->L_mu` be homogeneous of degree `d`, with suspended coordinate
`s^(-1)w` in the CLW convention.  Then

```text
phi(u)=(-1)^d w.                                         (2.1)
```

For the pulled-back Hochschild cochain `F=phi pi`, graded bimodule
linearity and `|a|=|b|=-1` give

```text
F([m])=phi(D(m))=-m w                         (m=a,b),
F([f])=phi(D(f))=-(-1)^d w f                  (f=alpha,beta).
                                                               (2.2)
```

Thus the familiar primal-arrow formula remains unsigned precisely because
the degree sign in (2.1) cancels the graded left-linearity sign.  Evaluating
`F` on (1.1), and using that `F` has no arity-two component, gives

```text
F(B)=(-1)^d w=phi(u),                                    (2.3)
```

as required.  This is a consistency check on the repaired coordinate
convention; it is not yet a comparison with an independently constructed
Keller representative.

## 3. Independent Euler-class comparison

Assume only for this paragraph that the coefficient field permits the usual
one-parameter scaling argument; the displayed derivations themselves are
integral.  The algebra derivation

```text
delta(a)=a,       delta(b)=2b
```

is represented in the relative singular complex by the sum of the two
degree-one `J`-output basis cochains.  Formula `rho` gives

```text
w=alpha a+2 beta b.
```

Since `d=1`, the corresponding small map has

```text
phi(v)=0,         phi(u)=-w.                              (3.1)
```

Its pullback is the strict dg derivation `q` of `L_mu` determined by

```text
q(a)=-a,          q(b)=-2b,
q(alpha)=alpha,   q(beta)=2beta.                          (3.2)
```

Indeed, (2.2) gives these four values, and direct substitution shows
`q partial=partial q`.  The scaling automorphisms

```text
a |-> lambda a,       b |-> lambda^2 b
```

preserve the multiplication `a^2=b`.  The CKWW cobar and localization
constructions are equivariant for this action.  After the fixed
right-module/opposite convention, differentiating the induced action on the
dg Leavitt model gives (3.2).  Hence Keller's derived tensor action sends the
Euler class to the Hochschild class of `q`.

The representative `q` has only Hochschild arity one, so its evaluation on
the explicit lift (1.1) is

```text
q(B)=-q(alpha)a-q(beta)b
    =-alpha a-2beta b
    =-w=phi(u).                                           (3.3)
```

Thus the deformed higher bar term causes no correction for this canonical
odd class, and the signed primitive-twisted comparison agrees with Keller's
map on it.

## 4. General mechanism exposed by the test

The formula (1.1) is not accidental.  For

```text
C=E direct-sum J^vee,      T=Omega_E C,
```

the semi-free resolution used in the campaign is the two-sided twisting
complex

```text
T tensor_tau C tensor_tau T -> T.
```

Its canonical coalgebra map into `Bar_E(T)` expands a reduced coalgebra
element through its iterated coproducts.  Conilpotence makes the expansion
finite.  Base change through `T->L_mu` produces an explicit finite candidate
for the formerly existential map `P_mu->Bar_E(L_mu)`.  In the present
example, `Delta(beta)=alpha tensor alpha` produces exactly the last term of
(1.1).

The next stratum is to formulate this relative two-sided twisting complex
and its base-changed bar map for general `J`, then trace Keller's bimodule
action through that *same* Koszul--Moore and localization kernel.  That would
address the missing comparison at its source rather than merely calculate
more examples.

## Canonical implications

- Claim 6 remains `open`.
- The `k[x]/(x^3)` test is favorable: the required deformed section is finite,
  its first higher term is controlled by the reduced coproduct, and the
  corrected comparison agrees with Keller's map on a canonical odd class.
- The test also confirms that a proof cannot silently use the old
  square-zero section: the arity-two term in (1.1) is nonzero.
- The next credible route is the general two-sided twisting-complex
  comparison, not an uncontrolled perturbation series.
