# An infinite orthogonal exceptional family from the Xi algebra

Date: 2026-09-01T20:05:30+09:00
Agent: codex

## Statement

Fix a prime `p`, put `k=F_p`, `K=F_p(t)`, and take `F(T)=T^p` in the
Xi--Zhang construction. Let `A=A_F`. For every positive integer `q` not
divisible by `p`, set

```text
a_q = t^q,             E_q = N_{a_q}=A/Ah_{a_q}.
```

Then, in `D_sg(A)`,

```text
Hom(E_q,E_r[d]) = K    if q=r and d=0,
Hom(E_q,E_r[d]) = 0    otherwise.
```

In particular, the `E_q` form an infinite pairwise orthogonal family of
exceptional objects. For every `s>=1`, the direct sum of any `s` distinct
members is a basic presilting object with exactly `s` indecomposable
summands. The same fixed local algebra therefore has basic presilting objects
with arbitrarily many summands.

Evidence status: `proved/agent`.

## Input from Xi--Zhang

The calculation uses the following source facts from Xi--Zhang,
arXiv:2608.29044v1.

1. TeX lines 224--235 give
   `Omega(N_a) isomorphic to N_{F(a)}`.
2. TeX lines 238--385 show, for distinct parameters `a,b`, that

   ```text
   stableHom(N_a,N_b) = K    if a=F(b),
   stableHom(N_a,N_b) = 0    otherwise.
   ```

3. TeX lines 461--583 compute the transition on the one-dimensional
   consecutive-orbit Hom space. Its scalar contains `F'(a)`, and hence the
   transition is zero for `F(T)=T^p`.

For all shifts at once, use the stabilization description in Kvamme,
arXiv:1808.03511v3, TeX lines 434--476. In the present notation it gives

```text
Hom_Dsg(N_a,N_b[d])
  = colim_m stableHom(Omega^m N_a, Omega^(m-d) N_b),
```

where `m` is sufficiently large.

## Stable endomorphisms

The published stable-Hom lemma assumes distinct parameters, so degree zero
also needs a short calculation. Suppose `F(a) != a`. An endomorphism of
`N_a` is determined by the image of `1`, and has the form

```text
alpha times identity + f_r,       alpha in K, r in E/Kh_a.
```

The same factor-through-projective calculation as in Xi--Zhang's proof shows
that `f_r` is projective precisely modulo `Ker(mu_a)`. Moreover,

```text
mu_a(h_a)=F(a)-a != 0.
```

Thus `E=Kh_a+Ker(mu_a)`, every radical endomorphism factors through the
projective module `A`, and

```text
stableEnd(N_a)=K times identity.                         (1)
```

Syzygy sends the identity to the identity, so the direct limit of the spaces
in (1) is `K`.

## Orthogonality proof

Write

```text
a_(q,m)=F^[m](a_q)=t^(q p^m).
```

If `q` and `r` are distinct positive integers not divisible by `p`, then

```text
a_(q,i) != a_(r,j)       for every i,j>=0.               (2)
```

Indeed equality would give `q p^i=r p^j`; removing all factors of `p`
forces `q=r` and then `i=j`. Hence the forward Frobenius orbits of the
chosen parameters are pairwise disjoint.

For `q!=r`, every term in the stabilization system for
`Hom(E_q,E_r[d])` is zero. The two parameters at that term are orbit points;
they are distinct by (2), and Xi--Zhang's stable-Hom criterion could make the
space nonzero only if the source were `F` of the target, which would again
identify two points of the disjoint orbits. This proves cross-orthogonality in
every shift.

Now fix `q=r`.

- For `d<0`, a stabilization term maps an earlier orbit point to a later one.
  It is zero by the stable-Hom criterion and the fact that the orbit has no
  repetitions.
- For `d>=2`, the two orbit points have a gap of at least two, so the same
  criterion again gives zero.
- For `d=1`, every stabilization term is one-dimensional, but every
  transition is zero because `F'(T)=0`. Its direct limit is zero.
- For `d=0`, (1) gives a constant system `K` with identity transition, whose
  direct limit is `K`.

This proves the displayed statement. It also proves that every `E_q` is
nonzero and indecomposable in the singularity category.

## Method significance

The derivative-zero mechanism is essential. Without it, the self-Hom system
in shift one has invertible transitions and each `E_q` fails to be
presilting, exactly as in Xi--Zhang. Orbit separation supplies the new
cross-orthogonality, while derivative zero supplies self-orthogonality.

This result is transfer machinery, not yet a counterexample to another open
conjecture. Any target using it must impose a conjectural bound or completion
property on such collections in a scope that includes this non-Gorenstein
singularity category. Statements requiring a silting object, smoothness,
Gorensteinness, or ordinary Ext-vanishing do not automatically apply.

## Canonical implications

- The published single presilting object extends, in one fixed algebra, to an
  infinite orthogonal exceptional family.
- The number of indecomposable summands of a basic presilting object in this
  singularity category is unbounded.
- The next target screen should prioritize exact conjectures about exceptional
  or presilting collections in non-Gorenstein singularity categories, or
  quotient/recollement statements that preserve this family.
