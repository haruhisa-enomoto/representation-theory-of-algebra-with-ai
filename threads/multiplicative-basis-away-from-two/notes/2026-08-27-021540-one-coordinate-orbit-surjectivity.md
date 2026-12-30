# Nonzero one-coordinate port actions are surjective

Date: 2026-08-27T02:15:40+09:00
Agent: codex
Status: proved/agent

## Result

Let `k` be algebraically closed.

1. Every nonzero polynomial group homomorphism

   ```text
   f:(k^m,+)→(k,+)
   ```

   is surjective.
2. Every nontrivial Laurent-monomial character

   ```text
   χ:(k×)^m→k×
   ```

   is surjective.

Consequently a one-dimensional defect block acted on by a connected additive
port parameter or a diagonal torus character is either fixed identically or
has one orbit equal to the whole coordinate line.  A zero differential caused
by Frobenius does not by itself obstruct normalization: a nonconstant
additive polynomial is still surjective on algebraically closed points.

For a repeated corner power, the first-layer action is multiplication by the
integer multiplicity `q`.  It is identically zero exactly when
`char(k)` divides `q`.  Thus, once the carrier theorem reduces the legal
action to one-dimensional blocks, all characteristic dependence comes from
actual repeated-power multiplicities.

## 1. Additive polynomial maps

Write `x=(x₁,…,x_m)`.  Additivity gives

```text
f(x)=f(x₁e₁)+⋯+f(x_me_m).                                  (1.1)
```

Put `f_i(t)=f(te_i)`.  If `f` is nonzero, some univariate polynomial `f_i`
is nonzero.  It cannot be constant: additivity forces `f_i(0)=0`, and a
constant additive polynomial is zero.

For any `a∈k`, the polynomial

```text
f_i(t)−a
```

is nonconstant.  Algebraic closedness supplies a root, so `a` lies in the
image of `f_i` and hence of `f`.  This proves surjectivity.  The familiar
polynomials

```text
t, t^p, t^(p²), …
```

in characteristic `p` illustrate why a zero tangent map need not mean a
zero group action.

## 2. Torus characters

A Laurent-monomial character has the form

```text
χ(x₁,…,x_m)=x₁^n₁⋯x_m^n_m,
```

with integers `n_i`.  If it is nontrivial, choose `i` with `n_i≠0` and set
all other coordinates to one.  For every `a∈k×`, algebraic closedness gives
a nonzero solution of

```text
t^|n_i|=a                 or                 t^|n_i|=a⁻¹,
```

according to the sign.  Hence `χ` is surjective.

## 3. Repeated powers

For the explicit legal corner change

```text
r↦r+c r^(d+1),
```

Claim 17 gives at the first affected layer

```text
r^q ↦ r^q+q c r^(q+d).                                    (3.1)
```

Thus its action on that one-dimensional defect coordinate is the additive
map `c↦qc`.  This map is surjective when `q` is nonzero in `k` and is
identically zero when the characteristic divides `q`.

Higher terms may define a nonconstant inseparable additive action at a later
layer; Section 1 shows that such an action is still surjective.  Therefore a
genuine current-layer residue requires the complete current action to be
zero, not merely its ordinary derivative at one parameter value.

## Canonical implications

- One-dimensional connected port and torus actions need no smoothness
  assumption for orbit clearing.
- The carrier theorem only has to distinguish zero actions from nonzero
  actions; nonzero polynomial actions are automatically onto.
- Excluding repeated powers `q≥3` is the exact remaining step needed to make
  `2` the sole possible characteristic coefficient.
