# A derived-tensor return on the 208-dimensional quotient

Date: 2026-10-19T15:50:03+09:00
Agent: /root

Status: `verified-computationally` for the finite Tor identities over Q;
`proved/agent` for their infinite-projective-dimension consequences.
This constructing-agent argument is not independently audited or
owner-checked. It does not determine the quotient's finitistic dimension.

## Algebra and modules

Use the audited 336-dimensional algebra A in its QPA opposite presentation,
with right modules. Define

```text
B = A/(u_i t_i, v_i t_i : i=0,1,2,3).
```

Products are in traversal order. The [simultaneous-loop checkpoint](2026-10-19-152252-simultaneous-loop-quotients.md)
gives dim B=208. Its original base Gamma still has dimension 80 and
global dimension four, and B=Gamma direct_sum J as a split square-zero
extension with dim J=128. The earlier checks gave pd_B N_0=4 but did
not classify pd_B N_1.

Let W_m=Sym^m(Q²), with E v_j=j v_(j-1), F v_j=(m-j)v_(j+1), and
H v_j=(m-2j)v_j. Define a right Gamma-module L_m by

```text
(L_m)_i = exterior^(4-i)(e,f,h) tensor W_m,
```

with exterior powers outside degrees 0 through 3 zero. The arrows E,F,H
act by left exterior multiplication by e,f,h, respectively; t acts by
zero, and s acts by d_0+e rho(E)+f rho(F)+h rho(H), where

```text
d_0 e=-2he,        d_0 f=2hf,        d_0 h=-ef.
```

Thus dimvec L_m=(0,m+1,3m+3,3m+3,m+1). These are the three-variable
exterior modules, with the vertex placement fixed by this formula.
In particular L_0,L_1,L_2 have dimensions 8,16,24.

Write F(X)=X tensor^L_Gamma J. We place Tor degree d in homological
degree d; the notation [d] below moves a module to that degree. The
exact QPA calculation establishes isomorphisms of Gamma-modules

```text
Tor_0(N_1,J) = L_0 = Tor_1(N_1,J),
Tor_d(N_1,J) = 0                       (d>=2),

Tor_1(L_0,J) = L_1,
Tor_d(L_0,J) = 0                       (d!=1),

Tor_1(L_1,J) = L_0 direct_sum L_2,
Tor_d(L_1,J) = 0                       (d!=1).
```

No module isomorphism here is inferred just from dimension vectors. The
verifier constructs the induced arrow maps on Tor, then checks actual
isomorphisms. It computes degrees 0 through 4; all higher degrees vanish
because Gamma has global dimension four. It also checks F(N_0)=0 and
calibrates its Tor encoding against the audited original 256-dimensional
return bimodule, before using the quotient bimodule.

## A return that persists under iteration

Since the last two Tor calculations each have only one nonzero homology
group, they give actual isomorphisms in the derived category:

```text
F(L_0) = L_1[1],
F(L_1) = (L_0 direct_sum L_2)[1].
```

In particular F²(L_0) contains L_0[2] as a direct summand. Applying the
additive triangulated functor F² repeatedly shows that F^(2n)(L_0)
contains L_0[2n] for every n>=0. Thus no sufficiently high power of F
annihilates L_0. The same conclusion holds for L_1.

This also detects N_1, without assuming that its first tensor complex is
formal. The two homology groups of F(N_1) give a truncation triangle

```text
L_0[1] -> F(N_1) -> L_0 -> L_0[2].
```

Apply F^(2n), and set Y=F^(2n)(L_0). If F^(2n+1)(N_1) were zero, this
triangle would identify Y with Y[2]. But Y is nonzero by the summand
argument and is bounded because Gamma has finite global dimension.
A nonzero bounded complex cannot be isomorphic to a nontrivial shift
of itself. Hence F^(2n+1)(N_1) is nonzero for every n.

## Why persistent derived tensors imply infinite pd

For any split square-zero algebra B=Gamma direct_sum J and a Gamma-module
M inflated to B, the reduced derived bar construction gives

```text
M tensor^L_B Gamma
  = direct_sum_(r>=0) (M tensor^L_Gamma J tensor^L_Gamma ... tensor^L_Gamma J)[r],
```

with r copies of J in the r-th summand. One can verify this identity by
replacing J with a nonnegative projective Gamma-bimodule resolution P.
The dg algebra Gamma direct_sum P, with P²=0, maps quasi-isomorphically
to B. Replace M by a projective Gamma-resolution and use the relative
bar resolution. After tensoring with Gamma, the two end action terms
vanish because P acts trivially, and the internal multiplication terms
vanish because P²=0. The differential preserves r, leaving precisely
the displayed direct sum of derived tensor powers. The projective
replacements make this a derived calculation even when J is not flat.

Every derived tensor power on the right is concentrated in nonnegative
homological degrees. If infinitely many such powers are nonzero, their
shifts therefore give nonzero homology in arbitrarily high degrees on
the left. This contradicts finite pd_B M. The direct-sum decomposition
prevents cancellation between different values of r.

Applying this to the preceding returns proves

```text
pd_B L_0 = pd_B L_1 = pd_B N_1 = infinity.
```

Together with pd_B N_0=4, this excludes transporting the complete original
family to B. It does not classify N_m for m>=2, rule out a subsequence,
or determine findim B. The conclusion uses finite exact module
identifications and the bar argument, not growing resolution prefixes
or extrapolation of the first few symmetric powers.

## Computation and canonical implications

The [manifest](../../../results/openai-homological-counterexample-audit/gamma208-tor-return.md)
records the command, conventions, input hash and local output. Tor was
computed by dualizing Ext: at vertex i,
D Tor_d(M,J)e_i=Ext^d_Gamma(M,D(J e_i)). Right multiplication on J induces
the coefficient-module maps, hence the arrow actions on these Ext groups.
QPA computes the quotient products, module maps, Ext coordinates and
isomorphisms; no host-language substitute for module homology is used.

The 208-dimensional right-t quotient now has a certified N_1 obstruction,
separate from the earlier 172-dimensional right-s obstruction. This also
supplies a reusable method for proving infinite pd from a derived-tensor
return, while keeping the ordinary-bimodule realization problem on the
64-dimensional Cherednik base open. The best established counterexample
dimension remains 336.
