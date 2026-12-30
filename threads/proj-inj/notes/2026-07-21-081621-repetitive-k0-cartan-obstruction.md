# Repetitive K0 and the Cartan obstruction for good Wakamatsu modules

Date: 2026-07-21T08:16:21+09:00
Agent: codex

## Statement

Let `T_A` be a basic **good** Wakamatsu tilting module over an Artin
algebra, in the sense that its Wakamatsu bimodule represents a counter
equivalence between complete hereditary cotorsion pairs. Put
`Gamma=End_A(T)`. Then:

1. The shift-equivariant stable Grothendieck modules of the repetitive
   algebras of `A` and `Gamma` are isomorphic.
2. If the Cartan matrix of `A` has nonzero determinant, then

   ```text
   |A| <= |Gamma|=|T|.
   ```

3. If the Cartan matrix of `Gamma` has nonzero determinant, then

   ```text
   |T|=|Gamma| <= |A|.
   ```

Consequently, if both Cartan matrices are nonsingular, then PIC holds for
`T`. In particular, any negative-defect good Wakamatsu witness must be based
on a Cartan-singular algebra.

Depending on left/right conventions, the cited repetitive equivalence uses
`Gamma` or `Gamma^op`. This does not affect the statement: the two algebras
have the same number of simples, and opposite Cartan matrices have the same
determinant and the same determinant-polynomial breadth used below.

## The repetitive Grothendieck module

Let `E_A=mod(hat A)` be the Frobenius category of finite-support modules over
the repetitive algebra, and let `sigma` be its degree-shift automorphism. Put

```text
R=Z[t,t^{-1}],
G_A=K_0(underline(E_A)),
```

where `t` acts through `sigma`. Choose indecomposable projectives `P_1,...,P_n`
and corresponding indecomposable injectives `I_1,...,I_n`, with `n=|A|`.
Let `C_A^P` and `C_A^I` be their composition-multiplicity matrices in the
simple basis.

The simple repetitive modules in one degree freely generate all simple
classes under the degree shift, so

```text
K_0(E_A) = R^n.
```

An indecomposable projective repetitive module has `P_j` in one degree and
the corresponding `I_j` in the adjacent degree. Passing from the exact
Grothendieck group to the stable Grothendieck group kills precisely the
projective classes. Up to replacing `t` by `t^{-1}`, this gives the finite
presentation

```text
G_A = coker_R(C_A^P + t C_A^I).                 (1)
```

For a split algebra, `C_A^I=(C_A^P)^T`. Over a general Artin base, the
injective matrix is the Cartan matrix of the opposite algebra after matching
simples by duality. If `D=diag(d_i)`, where `d_i` is the length over the
commutative Artin base of the division endomorphism ring of the `i`th simple,
then the usual valuation calculation gives, after compatible indexing,

```text
C_A^I = D^{-1}(C_A^P)^T D.
```

In particular,

```text
det(C_A^I)=det(C_A^P).                           (2)
```

Only the equality and simultaneous nonsingularity in (2) are used below.

## Shift-equivariance for a good Wakamatsu module

Wei constructs from a good Wakamatsu bimodule an equivalence between the
stable repetitive categories of `A` and `Gamma`. Chen--Wei prove that the
corresponding functor on stable graded trivial-extension modules is a triangle
equivalence. Under the standard identification of graded trivial-extension
modules with repetitive modules, it is the same repetitive equivalence.

The construction commutes with the external degree shift. Concretely, Wei's
functors are defined componentwise from `Hom_A(T,-)`, tensor with `DT`, and
componentwise cotorsion-pair approximations. Fixing one approximation for each
module makes the approximation of a shifted repetitive complex the shift of
the original approximation. All defining formulas are invariant under
translation of the component index. Thus the induced triangle equivalence
`F` has a natural isomorphism

```text
F sigma_A = sigma_Gamma F.
```

It follows that `F` induces an isomorphism of `R`-modules

```text
G_A = G_Gamma.                                  (3)
```

## Fitting-ideal proof of the inequalities

For a Laurent polynomial, let `br(f)` be the difference between its largest
and smallest exponents. From (1), the zeroth Fitting ideal of `G_A` is

```text
Fitt_0(G_A) = (q_A(t)),
q_A(t)=det(C_A^P+t C_A^I).
```

The module isomorphism (3) gives

```text
(q_A(t))=(q_Gamma(t)).                           (4)
```

When these polynomials are nonzero, (4) says that they differ by a unit
`+/- t^r`, hence have the same breadth.

If `det(C_A^P)` is nonzero, the constant coefficient and the degree-`n`
coefficient of `q_A` are both nonzero by (2). Therefore

```text
br(q_A)=n=|A|.
```

Writing `m=|Gamma|`, every exponent of `q_Gamma` lies between `0` and `m`, so
`br(q_Gamma)<=m`. Equality of breadths now gives `|A|<=|Gamma|`.

The same argument with `A` and `Gamma` reversed proves the other inequality
when the Cartan matrix of `Gamma` is nonsingular. If both are nonsingular,
the two inequalities give `|A|=|Gamma|=|T|`.

## Sources and scope

- Wei, *Repetitive equivalences and good Wakamatsu-tilting modules*,
  arXiv:1601.01390v1: repetitive algebras, their degree shift, and their
  Frobenius stable categories at TeX lines 571--637; good Wakamatsu modules at
  lines 699--726; the componentwise construction at lines 1081--1164; and the
  final repetitive equivalence at lines 2843--2854.
- Chen--Wei, *Wakamatsu's equivalence revisited*, arXiv:1610.09649v1:
  Wakamatsu's functor is a triangle equivalence at TeX lines 419--425, and the
  graded/repetitive version with the grading shift at lines 436--441.

The Cartan/Fitting argument is the agent proof above. It does not prove that
all Wakamatsu tilting modules are good, and it loses the number of simple
modules when the Cartan determinant vanishes: then the determinant polynomial
can have breadth strictly below the matrix size or can vanish identically.
Thus the singular-Cartan case is a genuine remaining boundary of this route.

## Canonical implications

- Add the good-Wakamatsu Cartan criterion as `proj-inj:6`, status
  `proved/agent`.
- A negative-defect search inside the good Wakamatsu class may be restricted
  to Cartan-singular base algebras.
- If both the base and endomorphism Cartan matrices are nonsingular, reject the
  candidate without further Ext computation: the repetitive invariant forces
  rank equality.
- The route does not yet control arbitrary Wakamatsu modules or the
  Cartan-singular good subclass.
