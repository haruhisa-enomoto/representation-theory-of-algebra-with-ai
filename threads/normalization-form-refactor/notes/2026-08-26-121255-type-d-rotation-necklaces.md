# Type-D mesh residues are twisted necklaces

Date: 2026-08-26T12:12:55+09:00
Agent: codex
Status: proved/agent

## Result

Let `Δ=D_n`, `n≥4`, let

```text
Γ_s = ℤD_n/⟨τ^s⟩,                 s≥1,
```

and let `C_s` be its scalar-polarized mesh category.  For `d≥3`, let
`D_d` be the degree-`d` mesh correction map: an arrow is changed by a
parallel path of length `d−1`, and the resulting mesh defect has path length
`d`.

Put

```text
q_D = floor((n−2)/2).
```

Then

```text
dim coker D_d = 1
```

exactly when

```text
char(k)=2,        d=4ℓ,        1≤ℓ≤q_D,        2ℓ≡1 mod s.       (1.1)
```

In every other case `coker D_d=0`.  The nonzero line in (1.1) is represented
by the `ℓ`-th power of the four-step necklace which travels from the branch
of `D_n` down one short arm, returns, travels down the other short arm, and
returns.

In particular, for the two periods left by the non-`ψ`-stable configuration
arithmetic when `n=3m`, one gets

```text
s=2m−1:       one residue, in length 4m, and only in characteristic 2;
s=4m−2:       no residue in any characteristic.                         (1.2)
```

This theorem concerns the stable mesh cover.  It does not yet assert that
the line in (1.2) survives every permitted projective configuration or
identify its restriction to the projective corner.

## 1. The correction complex is a twisted trace

Write `S=k^{Γ_0}`, let `V` be the `S`-bimodule spanned by the arrows, and let
`R⊂V⊗_S V` be spanned by the mesh tensors

```text
r_x = Σ_{a:y→x} λ(x,a) · (σa)a.                         (2.1)
```

Thus `C=T_S(V)/(R)`.  Its quadratic cochain differential is

```text
b²: Hom_{S-S}(V,C) → Hom_{S-S}(R,C),
b²f(r_x)=Σ_a λ(x,a)(f(σa)a+(σa)f(a)).                  (2.2)
```

On the homogeneous component where `f` sends an arrow to a path of length
`d−1`, formula (2.2) is exactly the representative-change derivative of
Claim 15.  This is an identity, not merely an analogy with deformation
theory.

There is also a useful quotient description.  Let

```text
Tr_τ(C)= (⊕_x C(τx,x)) /
         ⟨ ap − p τ_λ(a) : all composable a,p ⟩,        (2.3)
```

where `τ_λ` is the arrow translate including the chosen polarization scalar.
Changing the normalization of a mesh pair only conjugates (2.3) by diagonal
scalars.  Sending a relation cochain `h` to the class of
`Σ_x h(r_x)` gives, degree by degree,

```text
coker b² ≅ Tr_τ(C).                                    (2.4)
```

Indeed, the two occurrences of one arrow change in (2.2) become the two
sides of one twisted rotation in (2.3).  Conversely every generator of
(2.3) is one such column of (2.2).  The mesh relations have already been
imposed in `C`, so there is no further quotient.  Formula (2.4) is the
coordinate-free form of the path-rotation incidence calculation.

For `s=1`, translation identifies the endpoints, and (2.3) is the ordinary
necklace quotient `C/[C,C]`.  Equivalently, (2.4) is the degree-two/degree-zero
Poincaré duality in the length-two Koszul complex of a preprojective algebra.

## 2. Pruning necklaces on `D_n`

Use the branch vertex `v` and call the two short leaves `p,q`.  In the doubled
quiver let

```text
x = the excursion v→p→v,
y = the excursion v→q→v,
z = the excursion from v through the first edge of the long arm and back.
```

After harmless arrow rescaling, the three relevant mesh relations give

```text
x²=0,                 y²=0,                 z=x+y.     (3.1)
```

Successively eliminating the remaining vertices of the long arm gives the
branch-corner presentation

```text
e_v C_1 e_v ≅ k⟨x,y⟩/(x²,y²,(x+y)^(n−2)).             (3.2)
```

This elimination is triangular: at an internal long-arm vertex the mesh
relation replaces the turn toward the branch by the turn toward the far
leaf; at the far leaf the final turn is zero.  Hence no relation of length
less than `n−2` is introduced at `v`.  At length `n−2` there is the single
displayed relation.  Thus the alternating words of length below `n−2` are
independent, and at length `n−2` the two alternating words have one relation.

Now take any positive closed path in the doubled `D_n` quiver.  Since the
underlying graph is a tree, rotate the path until its successive turns are
visible.  The long-arm mesh relations move every turn toward `v` or toward
the far leaf.  A necklace which never reaches `v` is moved to the far-leaf
zero relation.  Otherwise it becomes a cyclic word in `x,y,z`.  Replace
`z` by `x+y`.  By `x²=y²=0`, an odd cyclic word vanishes, while an even one
is a scalar multiple of the cyclic class of

```text
c_ℓ=(xy)^ℓ,                 path length(c_ℓ)=4ℓ.       (3.3)
```

The range in which (3.3) is nonzero is exactly

```text
1≤ℓ≤floor((n−2)/2),                                  (3.4)
```

by the alternating normal form in (3.2).

Finally, powers of `z` rotate along the long arm to the far-leaf relation,
so `[z^(2ℓ)]=0` in the necklace quotient.  But (3.1) and alternation give

```text
0=[z^(2ℓ)]
  =[(x+y)^(2ℓ)]
  =[(xy)^ℓ]+[(yx)^ℓ]
  =2[c_ℓ].                                               (3.5)
```

The normal form (3.2) shows that these are the only relations on the classes
in (3.4).  Therefore the positive necklace quotient is a direct sum of one
copy of `k/2k` in each path length `4ℓ` in (3.4).  This proves the
characteristic assertion in (1.1).

This is also a short reconstruction of the type-`D` part of the Koszul
calculation of Berger--Taillefer: their positive `HK²` classes are
`γ_ℓ`, `1≤ℓ≤floor((n−2)/2)`, with `γ_ℓ` sending the branch relation to
the length-`4ℓ` path `c_ℓ`; they occur precisely in characteristic two.

## 3. The covering congruence

Orient the tree once.  In the repetition quiver, give every arrow in the
chosen orientation height `0` and every reverse arrow height `1`.  Every
mesh relation has height `1`.  The four-step necklace `c_1` contains two
reverse arrows, so

```text
height(c_ℓ)=2ℓ.                                         (4.1)
```

A path representing a mesh defect in `Γ_s` must have the same endpoints as
its mesh relation.  Therefore `c_ℓ` lifts to such a path exactly when

```text
height(c_ℓ)≡height(r_x) mod s,
```

which is the congruence `2ℓ≡1 mod s`.  Twisted rotation identifies all deck
translates of one lift, leaving one line, not `s` lines.  The pruning proof
of Section 2 is height-homogeneous, so it introduces no further class and
kills no eligible `c_ℓ`.  This proves (1.1).

For `n=3m` and `s=2m−1`, the unique solution in the range (3.4) is `ℓ=m`:
the next possible odd multiple of `s` already exceeds `2 floor((3m−2)/2)`.
For `s=4m−2`, the left side of the congruence is even and the right side is
odd, so there is no solution.  This proves (1.2).

## 4. Exact audits and source comparison

The general quadratic identity (2.2) agrees with Berger--Taillefer,
*Koszul calculus of preprojective algebras*, arXiv:1905.07906v2:

- their Theorem `w3iszero` proves that the preprojective Koszul complex has
  length two (source lines 950--1030);
- their type-`D` basis gives the positive classes `γ_ℓ` only in
  characteristic two (source lines 1610--1755); and
- their higher differential displays the same intrinsic coefficient `2`
  (source lines 1855--1880).

As a regression check, the literal-path program

```text
uv run python -u \
  .research-scratch/normalization-form-refactor/mesh-rotation-probe/probe.py
```

gave:

```text
D6/τ:    one class in degrees 4 and 8 over GF(2);
D6/τ²:   no class;
D6/τ³:   one class in degree 8 over GF(2);
D6/τ⁴:   no class;
D9/τ⁵:   one class in degree 12 over GF(2);
```

and zero in the corresponding odd characteristics.  The computation is not
used to extend the proof beyond the symbolic argument above.

## Canonical implications

- The remaining mesh obstruction is no longer an unspecified balanced
  rotation cycle: on a stable Dynkin cover it is a twisted necklace.
- In the only selfinjective configuration periods not cleared by the easy
  length argument, the sole possible residue is the single type-`D` class
  `γ_m`, with coefficient two and path length `4m`.
- The next exact task is to extend this class across the permitted projective
  configuration and identify its projective-corner restriction with the
  completed order-two fold of Claims 11--12.
