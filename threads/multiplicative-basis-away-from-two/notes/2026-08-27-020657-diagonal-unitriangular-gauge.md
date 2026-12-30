# Diagonal characters and the genuine unitriangular gauge

Date: 2026-08-27T02:06:57+09:00
Agent: codex
Status: proved/agent

## Result

For `B=kP`, the legal ray-preserving gauge of Claim 16 has a canonical split

```text
G_P = U_P ⋊ D_P.                                           (0.1)
```

Here:

- `D_P` consists of multiplicative scalar characters of the nonzero ray
  products; and
- `U_P` consists of the ray-preserving automorphisms whose leading
  coefficient on every ray is one.

The unitriangular group has a finite radical-depth filtration

```text
U_P=U_1⊇U_2⊇⋯⊇1.                                          (0.2)
```

Every quotient `U_n/U_(n+1)` embeds additively into the degree-`n` graded
ray-preserving derivations of `gr_rad B`.  Its image is the space of
**genuinely integrable symbols** at that layer.  The image is not silently
replaced by the whole tangent space in positive characteristic.

Thus scalar contour gauges and lower-ray gauges are cleanly separated, and
the filtered carrier problem has a correct group-level interface.

## 1. Leading coefficients are ray characters

For `ψ∈G_P` and a nonzero ray `s`, write

```text
ψ(b_s)=c_s b_s + (terms in R(s)),       c_s∈k×.            (1.1)
```

If `st≠0`, then multiplication in the standard ray basis and preservation of
the ray filtration give

```text
c_st=c_s c_t.                                               (1.2)
```

Indeed, the leading term of `ψ(b_s)ψ(b_t)` is
`c_sc_t b_st`, while this product equals `ψ(b_st)` and its leading
coefficient is `c_st`.  Put `c_(e_x)=1`.

Conversely, any function `c` satisfying `(1.2)` defines a ray-preserving
automorphism

```text
d_c(b_s)=c_s b_s,
d_c(e_x)=e_x.                                               (1.3)
```

For a zero ray product both sides remain zero; for a nonzero product `(1.2)`
is exactly multiplicativity.  Let `D_P` be the group of all automorphisms
`d_c`.

Given `ψ`, the automorphism

```text
u=d_c⁻¹ψ                                                    (1.4)
```

has leading coefficient one on every ray.  Let `U_P` be the subgroup of all
such `u`.  The factorization `(1.4)` is unique.  Conjugating a unitriangular
map by a diagonal character remains unitriangular, so `U_P` is normal and
`(0.1)` follows.

## 2. Radical depth of a ray

Claim 9 says that every power `rad^m B(x,y)` is a tail of the ray chain.
For a nonzero ray `s`, define

```text
d(s)=max{m:b_s∈rad^m B}.                                    (2.1)
```

Then

```text
U(s)=rad^d(s)B(x,y)∩U(s),
R(s)=rad^(d(s)+1)B(x,y)∩U(s).                               (2.2)
```

For the second equality, endpoint-radical multiplication puts `R(s)` in
`rad^(d(s)+1)`.  Conversely that radical power is a proper endpoint
submodule of the uniserial module `U(s)`, hence lies in its unique maximal
submodule `R(s)`.

It follows from `(1.1)` with `c_s=1` that every `u∈U_P` satisfies

```text
(u−id)(rad^m B)⊂rad^(m+1)B.                                (2.3)
```

## 3. The genuine filtration

For `n≥1`, define

```text
U_n={u∈U_P:(u−id)(rad^m B)⊂rad^(m+n)B for every m}.         (3.1)
```

Nilpotence of `rad B` makes this filtration finite.  The identity

```text
uv−id=(u−id)+(v−id)+(u−id)(v−id)                           (3.2)
```

shows that every `U_n` is a subgroup and that it is normal in `U_P`.
The same degree count, applied to inverses and commutators, gives

```text
[U_p,U_q]⊂U_(p+q).                                         (3.3)
```

In particular, every consecutive quotient in `(0.2)` is abelian.

## 4. Initial symbols are derivations

For `u∈U_n`, define its degree-`n` initial symbol on `gr_rad B` by

```text
δ_u([a]_m)=[u(a)−a]_(m+n).                                 (4.1)
```

Condition `(3.1)` makes `(4.1)` independent of the representative.  From
multiplicativity,

```text
u(ab)−ab=(u(a)−a)b+a(u(b)−b)+(u(a)−a)(u(b)−b).             (4.2)
```

The last term has depth at least `deg(a)+deg(b)+2n`, hence disappears in
degree `deg(a)+deg(b)+n`.  Therefore

```text
δ_u(ab)=δ_u(a)b+aδ_u(b).                                   (4.3)
```

Thus `δ_u` is a homogeneous graded derivation.  Since `u` preserves every
ray, its initial symbol lowers each ray only inside the corresponding ray
tail.

Equation `(3.2)` gives

```text
δ_(uv)=δ_u+δ_v,                                            (4.4)
```

and `δ_u=0` exactly when `u∈U_(n+1)`.  Hence

```text
U_n/U_(n+1) ↪ Der_ray^n(gr_rad B)                          (4.5)
```

is an injective homomorphism into the additive group of degree-`n`
ray-preserving derivations.

## 5. Integration guard

Denote the image of `(4.5)` by `V_n`.  Its members, and only its members, are
the degree-`n` derivation symbols which come from actual legal automorphisms
at that stage.  In characteristic zero, or in a separately proved smooth
port component, one may be able to identify `V_n` with a vector subspace or
with the entire tangent solution.  No such identification is automatic in
positive characteristic.

In particular, a formal solution of the linear derivation equations cannot
be used as a correction column until it is lifted to `U_n`.  Repeated-power
maps such as

```text
r↦r+c r^(d+1)
```

are explicit actual lifts and may be used directly; their action on `r^q`
has coefficient `q` as in Claim 17.  The remaining carrier theorem must show
that the needed symbols lie in integrable tree components, with the sole
nonunit terminal block the repeated square.

## Canonical implications

- Diagonal scalar exactness and unitriangular additive normalization are
  separate problems.
- Every filtered linear correction must come from the genuine image `V_n`,
  not merely from the derivation tangent space.
- The radical-depth filtration provides the finite order needed for later
  nonlinear assembly without assuming smoothness of the full gauge group.
