# Basis-free radical comparison by faithful split-Morita descent

Date: 2026-08-07T21:34:14+09:00
Agent: codex

## Statement

Let `E` be a finite-dimensional separable `k`-algebra, let `M` be a finite
`E`-bimodule, and put `R=E direct-sum M` with `M^2=0`.  For the basis-free
Leavitt algebra `L=L_E(M)`, there is a natural `B_infinity`
quasi-isomorphism

```text
F^0:C_sg,R,E(R)^opp -> C_E(L).                           (1.1)
```

It is defined using only evaluation, coevaluation, multiplication in `L`,
and the universal derivation.  Under a splitting extension and the standard
full-idempotent Morita equivalence, (1.1) becomes the explicit
Chen--Li--Wang map for the associated split radical quiver.  This is
`proved/agent`.

The construction repairs the naturality gap identified in the earlier
audit.  It does not claim that an unspecified homotopy-transfer recursion is
preserved by Morita equivalence; it defines the Taylor coefficients first
and then uses faithful descent to check their identities.

## 1. Basis-free source and small Leavitt complex

Let

```text
M^vee=Hom_E(M,E),
c in M^vee tensor_E M
```

be the left dual and the coevaluation corresponding to `id_M`.  Define

```text
L=T_E(M^vee direct-sum M)/(m f-f(m), 1-c),
deg(M^vee)=1,       deg(M)=-1.                            (1.2)
```

Tensor--Hom adjunction at every noncommutative-form stage, followed by the
colimit along coevaluation, gives an isomorphism of complexes

```text
rho:C_sg,R,E(R)^opp -> W,
W=Z_E(L) direct-sum s^-1 Z_E(L),                          (1.3)
```

where `Z_E(L)=Hom_(E-E)(E,L)`.  This is the basis-free form of the
parallel-path identification: no decomposition of `E` or basis of `M` is
used.

Consider the two-term complex

```text
P_1=L tensor_E sE tensor_E L  ->
P_0=L tensor_E  E tensor_E L.                            (1.4)
```

Its differential is

```text
d_P(x tensor s a tensor y)
 =(-1)^|x|(x a tensor y-(x a tensor 1)c(1 tensor y)).    (1.5)
```

In dual-basis notation the second term is
`sum_i x a f_i tensor m_i y`.  Centrality of `c` makes (1.5) balanced.
Since `E` is projective over `E^e`, both terms in (1.4) are projective over
`L^e`.

The degree `-1` universal `E`-derivation `D:L->P_1` is determined by

```text
D(m)=-m tensor s1 tensor 1,
D(f)=-1 tensor s1 tensor f,
D(e)=0.                                                   (1.6)
```

The triangle identities for `(M,M^vee)` show directly that (1.6) kills the
evaluation relation and `1-c`.  Thus it is well defined.  The map from the
relative bar resolution to `P` is

```text
pi_0=id,
pi_1(a tensor s z tensor b)=aD(z)b,
pi_n=0  (n>1).                                            (1.7)
```

## 2. Exactness of the small complex

Choose a finite separable extension `K/k` which splits `E`.  Then

```text
E_K=E tensor_k K ~= product_i M_(n_i)(K).
```

Let `e` be the sum of one matrix unit in each factor and put
`E'=eE_K e~=K^r`.  The functor

```text
X |-> eXe                                                     (2.1)
```

is a strong monoidal equivalence from `E_K`-bimodules to
`E'`-bimodules; its inverse is

```text
E_K e tensor_(E') - tensor_(E') e E_K.
```

It preserves duals, evaluation, coevaluation, tensor algebras, and the
relations in (1.2).  Consequently

```text
eL_K e ~= L_(E')(eM_K e),                                  (2.2)
```

and it takes (1.4)--(1.7) to the standard two-term Leavitt resolution and
universal derivation of the split radical quiver.

If that quiver has sinks, the relation `1-c` first kills the sink
idempotents and then their iterative predecessors.  The corresponding
summands of (1.4) vanish because both adjacent `L`-modules vanish.  What
remains is exactly the Chen--Li--Wang two-term resolution for the sink-free
core.  Hence the image of (1.4) under (2.1) is exact and resolves the
Leavitt algebra.

The Morita equivalence reflects exactness, and `K/k` is faithfully flat.
It follows that (1.4) is a projective `L`-bimodule resolution over `k`.
In particular,

```text
F^0_1=Hom_(L-L)(pi,L) o rho                               (2.3)
```

is a quasi-isomorphism of complexes.

## 3. Definition and descent of all Taylor coefficients

The higher coefficients are defined before base change.  On
`W=Z_E(L) direct-sum s^-1Z_E(L)`, set `F^0_q=0` for `q>=2` whenever one
input lies in `Z_E(L)`.  On inputs `s^-1u_1,...,s^-1u_q`, define the only
nonzero normalized Hochschild arity by the universal insertion formula

```text
F^0_q(s^-1u_1,...,s^-1u_q)(s v)
 =(-1)^epsilon v{s^-1u_1,...,s^-1u_q}',                  (3.1)
```

with the Koszul sign and ordered insertions of the Chen--Li--Wang formula.
Here the primed brace is defined basis-freely by iterating `D`, multiplying
the resulting factors in `L`, and contracting every adjacent
`M`--`M^vee` pair by evaluation.  Thus (3.1) uses only structural maps of
the dual pair.  For `q=1`, it is (2.3).

Strong monoidality of (2.1) takes (3.1) term by term to Chen--Li--Wang,
arXiv:2007.06895v3, Proposition `proposition-Phi` (TeX lines 4047--4081).
It also takes the source brace operations under (1.3) and the target
normalized Hochschild braces to their split formulas.  Therefore every
`B_infinity` identity for `(F^0_q)_(q>=1)` becomes their identity in TeX
lines 4085--4162.

The equivalence (2.1) is faithful on multilinear maps and scalar extension
to `K` is faithful.  These functors therefore reflect the identities, so
`F^0=(F^0_1,F^0_2,...)` is a `B_infinity` morphism over `k`.  By (2.3), it
is a `B_infinity` quasi-isomorphism.  This proves (1.1).

## 4. Compatibility with radical multiplication

If `M=J=rad(Lambda)` for a finite-dimensional algebra with separable
quotient `E`, multiplication `mu:J tensor_E J->J` is a primitive
Maurer--Cartan element.  The formula (2.3) sends it to the CKWW differential
`partial` on `L_E(J)`: after the faithful split-Morita functor this is their
split generator calculation, and both sides are the same contractions of
`mu` with evaluation and coevaluation.  Faithfulness reflects the equality.

Claim 2 therefore twists (1.1) to an actual `B_infinity` morphism

```text
F^mu:C_sg,R,E(Lambda)^opp -> C_E(L_mu).                  (4.1)
```

After split-Morita base change, claim 4 identifies its linear coefficient
with Keller's canonical action.  Keller's construction is natural under
faithful scalar extension and Morita equivalence: both `H=F^!G^*` and `p^*`
are formed from derived tensor, derived Hom, and restriction.  Equality of
the two cohomology maps is therefore reflected back to `k`.  Hence the
linear coefficient of (4.1) induces Keller's canonical map in the relative
model and is a quasi-isomorphism by Keller's smoothness theorem.

## Canonical implications

- The arbitrary-separable radical comparison and its scalar/Morita
  naturality obligation are closed.
- Primitive twisting produces a relative `B_infinity` quasi-isomorphism
  inducing Keller's canonical map for every finite-dimensional algebra with
  separable semisimple quotient.
- The only remaining step for `KSHC_all` is to connect this relative source
  to Wang's absolute singular Hochschild complex in `Ho(B_infinity)`.  The
  comparison must be homotopy-coherent; the strict separability-section map
  is unavailable.
