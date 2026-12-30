# Derived Yamagata trace and internal-helix obstructions

Date: 2026-08-05T04:47:42+09:00
Agent: codex

## Status and conclusion

The statements below are `proved/agent`.  The Yamagata route through the
Krah surface is now closed for every nonzero-rank perfect complex, not only
for coherent sheaves: a twisted-trace splitting forces a self-extension in
orbit degree seven.  This includes the genuinely phantom-sensitive internal
helix of Krah's nonfull exceptional collection, whose members all have rank
one.

A separate locality theorem shows that every fully exceptional derived
object has a finite local ungraded orbit endomorphism algebra.  Thus locality
would not obstruct a future exceptional-object construction.  The exact
remaining geometric stratum is a family of genuinely derived rank-zero
objects with unbounded positive self-extension-free windows.  No such family
is currently known.

## 1. Trace forces a degree-seven return

Let `P` be any perfect complex of rank `r!=0` on a smooth projective variety
over `C`, and let `L` be a line bundle.  Scalar action gives

```text
sigma_q:H^q(L) -> Ext^q(P,P tensor L),
alpha |-> id_P tensor alpha.                              (1)
```

There is a twisted trace

```text
tr_L:RHom(P,P tensor L) -> RGamma(L).
```

The composite `tr_L sigma` is multiplication by the categorical rank `r`.
Since `r` is a nonzero scalar over `C`, every map (1) is split injective.

On the blowup of `P^2` at ten general points,

```text
H^1(X,omega_X^(-2))=C^2.                                (2)
```

Indeed, `|-2K_X|` is empty, `chi(O_X(-2K_X))=-2`, and
`H^2(O_X(-2K_X))=H^0(O_X(3K_X))^*=0`.  Formula (1) therefore gives, for
every nonzero-rank perfect `P`,

```text
Ext_X^1(P,P tensor omega_X^(-2)) != 0.                   (3)
```

Let `R=T(Gamma)` be the symmetric trivial extension from P11 and `X_P` the
ungraded Happel lift.  Its exact self-Ext formula is

```text
Ext_R^n(X_P,X_P)
 ~= direct-sum_(m in Z)
     Hom_X(P,P tensor omega_X^m[n+3m]).                  (4)
```

Taking `m=-2` and `n=7`, equation (3) is a direct summand of (4).  Hence

```text
rank(P)!=0  =>  Ext_R^7(X_P,X_P)!=0  =>  phi(P)<=7.      (5)
```

This has no amplitude, sheaf, indecomposability, or rigidity hypothesis.
Combined with P11's rank-zero sheaf bound `phi<=5`, it improves the uniform
sheaf theorem to `phi<=7` and the resulting dominant-dimension bound to
eight.  Line bundles attain eight.

The orbit equivalence and functor conventions behind (4) are sourced in
P11.  The vanishing of `|-2K_X|` used in (2) is recorded in Mattoo,
arXiv:2510.26107v1, `Arxiv-10.29.25-Submission.tex` lines 205--215.

## 2. Locality for every exceptional derived object

Put

```text
F=(- tensor omega_X)[3].
```

For an exceptional object `E`, consider the orbit algebra

```text
A_E=direct-sum_(m in Z) Hom_X(E,F^m E).                  (6)
```

If the standard cohomology of `E` has width `w`, the summand in orbit degree
`m` vanishes unless `-w<=3m<=w+2`; hence (6) is finite-dimensional.  Its
degree-zero piece is `End(E)=C`.

Let `I` be the sum of the nonzero orbit-degree pieces.  If a product between
degrees `m` and `-m`, with `m!=0`, were a nonzero scalar, the corresponding
maps would split `E` as a retract of `F^mE`.  Both objects are exceptional
and indecomposable, so this would give `E~=F^mE`, impossible because the
shift `[3m]` moves the finite cohomological interval while tensoring by a
line bundle does not.  Thus `I` is a two-sided ideal and `A_E/I=C`.

The ideal `I` is nilpotent.  In any nonzero homogeneous word, all partial
orbit degrees lie in the finite support of (6).  If two partial degrees
coincided, the intervening nonzero subword would have degree zero and the
same splitting argument would identify two distinct `F`-translates.  The
partial degrees are therefore distinct, which uniformly bounds the length
of a nonzero word.  Consequently

```text
A_E is finite-dimensional local.                          (7)
```

The stable identity survives under Happel's equivalence.  After removing
projective summands, `X_E` is therefore indecomposable and nonprojective.
For any exceptional family with `phi(E_j)->infinity`, the algebras

```text
End_R(R direct-sum X_(E_j))
```

would automatically be connected nonselfinjective 14-simple algebras with
dominant dimension `phi(E_j)+1`.  Locality is no longer a separate gate.

## 3. Mutation and helix families that fail

Mutation inside a fixed strong exceptional pair cannot create growing
return time.  Such a pair generates a hereditary Kronecker category, so
every indecomposable exceptional object is, up to shift, a cone between
finite sums of the two fixed objects and has uniformly bounded standard
width.

For the concrete three-arrow pair `(O_X,O_X(H))`, repeated mutation has

```text
[E_(n+1)]=3[E_n]-[E_(n-1)],
rank(E_n)=1,1,2,5,13,34,...,
```

but width at most one.  Riemann--Roch gives `phi(E_n)<=6` for `n>=2`, while
the first two line bundles have `phi=7`.  Thus unbounded rank and mutation
length do not help.

A full ambient helix is an orbit of

```text
S_X^(-1)=(- tensor omega_X^(-1))[-2],
```

so its `phi` is constant.  The same holds for every autoequivalence orbit by
uniqueness of the Serre functor.

The only genuinely phantom-sensitive candidate from this audit was the
internal helix of Krah's nonfull exceptional subcategory

```text
B=<O_X,O_X(D_1),...,O_X(D_10),O_X(F),O_X(2F)>,
H_(j,n)=S_B^(-n)(L_j).
```

Writing `i:B->D^b(X)`, one has

```text
S_B^(-1)=i^* S_X^(-1)i.                                  (8)
```

Thus iteration repeatedly reprojects an anticanonical translate and can
insert phantom correction terms; it is not an ambient autoequivalence orbit.
Since `K_0(B)~=K_0(X)` and the two Serre functors have the same Euler action,

```text
[H_(j,n)]=[L_j tensor omega_X^(-n)].                     (9)
```

In particular every `H_(j,n)` is exceptional of rank one.  The trace theorem
(5) therefore gives

```text
phi(H_(j,n))<=7 for all j,n.                             (10)
```

This closes the internal helix without having to classify its potentially
large phantom corrections.  Krah's open same-class exceptional-object
problem (arXiv:2211.07724v2, source lines 1195--1231 and 1257--1261) remains
interesting, but cannot affect Yamagata through this family.

## 4. Exact surviving scope

Equation (5) closes all nonzero-rank perfect complexes.  P11 closes every
rank-zero coherent sheaf.  Full helices, autoequivalence orbits, fixed-pair
mutation sequences, and the nonfull Krah helix are therefore exhausted.

A surviving object must be a genuinely derived rank-zero complex.  To make
dominant dimension grow, a family must have self-extension-free orbit windows
of unbounded length; if the objects are exceptional, P24's width estimate
also forces unbounded intrinsic amplitude.  Numerically phantom objects have
the required rank-zero profile, but all explicit projected objects in
P5, P10, P16, and P22 have first self-extensions.  There is no concrete
surviving family at present.

## Canonical implications

- Replace P11's sheaf bounds by `phi<=7` and `domdim<=8`.
- Exclude every nonzero-rank derived object, including all internal and
  ambient helices, from the Krah/trivial-extension Yamagata route.
- Treat locality as solved for exceptional derived inputs.
- Reopen Yamagata only after constructing a genuinely derived rank-zero
  family with demonstrably growing orbit-return time.
