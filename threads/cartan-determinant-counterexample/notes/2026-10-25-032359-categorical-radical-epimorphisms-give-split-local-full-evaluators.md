# Localness from a categorical-radical first epimorphism

Date: 2026-10-25T03:23:59+09:00
Agent: /root/graded_realization
Recorded by: /root
Coauthor construction: /root proposed using the categorical radical
rather than ordinary radical-valued maps. Status: proved/agent over Q;
not independently audited or owner-checked. The proof works over any
field whenever the displayed scalar-evaluation hypotheses hold.

Let q:U→W and pi:V→D be finite R-module epimorphisms, with kernels
K,L. Assume K,D are nonzero, L⊂rad_R V, and q is categorical radical:
1_W−q alpha is invertible for every alpha:W→U. Form the full evaluator

```text
M=Hom_k(D,K),     B=R square-zero-extended by M,
E=U(first)+V(second),    (u,v)theta=(theta pi(v),0).
```

Commuting with all k-linear evaluation maps forces a common scalar
on K and D. Its scalar-zero endomorphisms are precisely

```text
F=[ alpha q    b     ]
  [ gamma q    delta ],

alpha:W→U, b:V→U, gamma:W→L, delta:V→L.                  (1)
```

This scalar is an algebra homomorphism End_B(E)→k. Since delta has
ordinary radical image, 1−delta is invertible. Block elimination gives
the remaining Schur factor of 1−F as

```text
1_U−alpha' q,   alpha'=alpha+b(1−delta)^(-1)gamma.
```

The hypothesis makes 1_W−q alpha' invertible. The other factor is
then invertible with inverse
1_U+alpha'(1_W−q alpha')^(-1)q. Thus 1−F is invertible.
For every endomorphism G, GF is again scalar-zero, so the same
argument proves 1−GF invertible. The space (1) is exactly the
Jacobson radical, and End_B(E) is split local with residue k.

No projectivity of U, and no ordinary-radical-image condition on
Hom(W,U), was used. For split-indecomposable W, any nonsplit epi q
is categorical radical. For decomposable W one must check the full
categorical-radical condition: nonsplitting of two chosen restrictions
alone does not exclude split graph summands.

Conversely, if q has an actual direct identity summand B0→B0, its
kernel lies in the complementary U summand. Then E splits off the
inflated first-copy B0. An aggregate one-E Hom determinant cannot
be treated as the basic Cartan determinant without this basicization.

Source provenance: frozen scratch SHA256 `e49ffdcaf784a8993ea17d400d8cbf8c97adad3668c1586cf70840726e4d839a` before date, link, and current-status normalization.
