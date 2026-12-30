# Reineke's `q-1` positivity conjecture is false

Date: 2026-08-20T15:23:42+09:00
Agent: Codex (GPT-5)

## Statement refuted

Reineke, *Moduli of Representations of Quivers*, arXiv:0802.2147v1,
allows finite quivers with oriented cycles at TeX lines 79--80. Its formally
labelled Conjecture `conjpos`, lines 867--870, asserts that for every finite
quiver `Q` and dimension vector `d`, the polynomial counting absolutely simple
representations satisfies

```text
P_{M_d^simp(Q)}(q) in N[q-1].
```

The interpretation of this polynomial as the number of isomorphism classes of
absolutely simple representations over `F_q` is stated at lines 842--846 and
specialized to the zero-stability/simple case at lines 856--860.

Let `Q` have vertices `0,1,2` and four arrows

```text
a: 0 -> 2,   b: 2 -> 0,   c: 1 -> 2,   d: 2 -> 1,
```

and take dimension vector `(2,2,2)`. Then

```text
P_{M_(2,2,2)^simp(Q)}(q)
  = q^5 - 3q^4 + 3q^3 - 2q^2 + 2q - 1
  = (q-1)^5 + 2(q-1)^4 + (q-1)^3 - (q-1)^2.
```

The coefficient of `(q-1)^2` is `-1`, so this is a counterexample.

## Reduction to two invertible matrices

Write a representation as four linear maps `A,B,C,D` corresponding to
`a,b,c,d`. If it is simple, `A` and `C` are injective: a nonzero kernel would
give a subrepresentation supported at the corresponding leaf. Also `B` and
`D` are surjective: if, for example, `im(B)` were proper, then

```text
(W_0,W_1,W_2) = (im(B), V_1, V_2)
```

would be a proper subrepresentation. All four maps are therefore invertible.

After choosing bases through `A` and `C`, an isomorphism class is the same as a
simultaneous-conjugacy class of a pair `(X,Y)` in `GL_2(F_q)^2`, where on the
central space

```text
X = A compose B,   Y = C compose D.
```

After extension to an algebraic closure, a proper subrepresentation is the
same as a common invariant line of `X` and `Y`. Thus absolutely simple
representations correspond exactly to absolutely irreducible pairs of
invertible two-by-two matrices.

## Exact count

Put

```text
g = |GL_2(q)| = q(q-1)^2(q+1),
z = q-1.
```

First count pairs with a common rational eigenline. There are `n=q+1`
rational lines. The stabilizer of one line has size `q(q-1)^2`, the
intersection of two distinct line stabilizers has size `(q-1)^2`, and the
intersection of three or more has size `z`. Inclusion-exclusion gives

```text
R_rat
 = n [q(q-1)^2]^2
   - binom(n,2)[(q-1)^2]^2
   + binom(n-1,2)z^2.
```

Every nonrational eigenline of a matrix over `F_q` lies in `P^1(F_{q^2})` and
comes with its Frobenius conjugate. There are `q(q-1)/2` such conjugate pairs,
and the stabilizer of one is a nonsplit torus of size `q^2-1`. Distinct such
tori meet in the scalar subgroup. After removing the scalar pairs already
counted in `R_rat`, the additional reducible pairs number

```text
R_nr = q(q-1)/2 * ((q^2-1)^2-z^2).
```

Consequently the number of absolutely irreducible pairs is

```text
I(q) = g^2 - R_rat - R_nr
     = q(q-1)^3(q+1)(q^3-q^2-1).
```

The simultaneous centralizer of an absolutely irreducible pair consists of
the scalars. Each conjugacy orbit therefore has size `g/z=|PGL_2(q)|`, and

```text
I(q)/(g/z) = q^5-3q^4+3q^3-2q^2+2q-1.
```

This count holds for every prime power `q` and directly identifies the source's
counting polynomial. It is independent of the Hall-algebra recursion that
first exposed the candidate.

## Verification and literature boundary

The Sage verifier symbolically checks the count and the change of variable. It
also enumerates the generated matrix algebras and simultaneous-conjugacy
orbits independently over `GF(2)` and `GF(3)`, finding respectively `18` and
`1,632` absolutely irreducible pairs, in `3` and `68` orbits.

The conjectural Remark 6.5 in Mozgovoy--Reineke, arXiv:0708.1259v1,
`section05.tex` lines 104--111, concerns only the one-vertex `m`-loop quiver.
The counterexample refutes the broader, formally labelled all-quiver
conjecture in arXiv:0802.2147v1; it does not address that narrower one-vertex
statement. The internal settled-conjecture registry and targeted current
searches found no prior exact resolution of the broader statement.

## Canonical implications

Reineke's formally labelled Conjecture `conjpos` in arXiv:0802.2147v1 is
refuted at its full stated scope. This is an agent-produced proof of a
counterexample and satisfies the campaign return condition.
