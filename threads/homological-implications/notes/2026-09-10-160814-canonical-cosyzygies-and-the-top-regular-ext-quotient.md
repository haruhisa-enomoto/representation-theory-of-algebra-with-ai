# Canonical cosyzygy support and the top regular-Ext quotient

Date: 2026-09-10T16:08:14+09:00
Agent: /root/fresh_nakayama_route; the derived-quotient support test, finite-core terminal exclusion, and canonical action construction were independently proposed by /root
Status: proved/agent; full proof independently audited by the lead and companion agents, including the finite-stage scope
Scope: basic finite-dimensional algebras over arbitrary fields satisfying a finite-stage Auslander condition; eventual conclusions under the full condition; no termination theorem

## 1. The actual modules and the statement

Use finite LEFT A-modules. Fix an integer N>=1 and assume only that the actual minimal injective resolution of A satisfies pd_A I^q(A)<=q for 0<=q<N. This is the N-Gorenstein condition, whose finite-stage left-right symmetry is a standard input already recorded with HI94. Fix primitive representatives e_1,...,e_r with sum 1, and put

```text
P(i)=Ae_i,
t_i=id_A P(i) in {0,1,...,infinity},
f_<n=sum_{t_i<n} e_i,
h_n=1-f_<n,
B_n=A/Af_<n A                         (n>=1).
```

Let C_0(P)=P and let C_n(P) be the n-th cosyzygy in the ACTUAL minimal injective resolution of P. Thus

```text
0 -> C_(n-1)(P) -> I^(n-1)(P) -> C_n(P) -> 0.
```

Write C_n=C_n(A). Choose the regular resolution as the direct sum of the minimal resolutions of the P(i); this only chooses representatives of its usual isomorphism class. Let P_j(C_n) denote its j-th minimal projective resolution term, with P_j=0 beyond its projective dimension.

The assertions are:

1. For every 1<=n<=N, C_n(P(i)) is zero iff t_i<n. Otherwise it is indecomposable, has projective dimension n, and

   ```text
   Omega_A^n C_n(P(i)) = P(i).
   ```

   The equality denotes an isomorphism of actual modules, not a stable isomorphism. Different surviving i give nonisomorphic C_n(P(i)).
2. For every 1<=n<=N,

   ```text
   P_n(C_n)=Ah_n,
   id_A P_j(C_n)<=j                    (0<=j<n).
   ```

   In particular C_n is basic, and its summands are indexed exactly by t_i>=n. The top term is a direct summand of the original regular module with each surviving primitive projective occurring once.
3. For every 1<=n<=N, with its actual target right A-action and the canonical left A-action induced from the regular initial object,

   ```text
   Ext_A^n(C_n,A) = B_n
   ```

   as A-bimodules. The isomorphism is induced by the Yoneda connecting map for the truncated regular injective resolution.

Under the FULL Auslander condition, take N arbitrarily large. Let f be the full finite-id projective support and let d=id_A(Af)=pd_A T, as in HI125–126. For every n>d these formulas become

```text
Omega_A^n C_n=A(1-f),
Ext_A^n(C_n,A)=A/AfA,
P_j(C_n) in add(Af)                   (j<n).
```

These conclusions permit a fixed nonzero last syzygy for arbitrarily large n. They do not rule it out.

## 2. Projective resolutions obtained from the actual injective sequence

Only the finite-stage bounds are needed. The left hypothesis gives

```text
pd_A I^q(P)<=q                       for projective P and q<N.
```

By finite-stage left-right symmetry, the corresponding right injective terms of right projectives have projective dimension at most their indices j<N. For any finite LEFT injective J, its dual DJ is right projective and duality identifies P_j(J) with D I^j(DJ). Therefore

```text
id_A P_j(J)<=j                       for injective J and j<N.
```

In particular I^q(P(i)) has projective dimension at most q whenever q<N. Every projective term needed to resolve this injective has injective dimension at most its index, since the resolution has length at most q<N. No estimate for arbitrary finite-pd or finite-id modules outside these ranges is used.

For n<=N, inductively construct a projective resolution of C_n(P(i)) by lifting the actual monomorphism C_(n-1)(P(i))->I^(n-1)(P(i)) to projective resolutions and taking its cone. A resolution of the latter injective has length at most n-1. Therefore a cone resolution has length at most n and its degree-n term is exactly the preceding resolution's degree-(n-1) term. Starting at the projective P(i) gives a possibly nonminimal resolution with terminal term P(i).

For every j<n its degree-j term is a direct sum of the degree-j term in a resolution of I^(n-1)(P(i)) and the preceding cosyzygy resolution's degree-(j-1) term. Both have injective dimension at most j, by the displayed estimate and induction. The degree-zero case has no second summand. Minimalization removes split contractible projective summands, so it cannot increase the injective dimensions of the remaining terms. Consequently

```text
pd_A C_n(P(i))<=n,
P_n(C_n(P(i))) is a direct summand of P(i),
id_A P_j(C_n(P(i)))<=j                (j<n).
```

The same proof may instead minimize after each cone. Its terminal summand remains a summand of the original P(i), and the bounds on injective dimensions persist. No assertion that the cones themselves are minimal is used.

## 3. Essentiality forces the surviving summands and indecomposability

By the definition of injective dimension and a minimal injective resolution, C_n(P(i)) is nonzero exactly when t_i>=n, including t_i=infinity.

Suppose it is nonzero, and let X be any nonzero direct summand. Pull the actual extension

```text
0 -> C_(n-1)(P(i)) -> I^(n-1)(P(i)) -> C_n(P(i)) -> 0
```

back along X->C_n(P(i)). This pullback cannot split. A splitting would embed the nonzero X into I^(n-1)(P(i)) with image disjoint from C_(n-1)(P(i)), contrary to the essentiality of that submodule in its injective envelope. Thus

```text
Ext_A^1(X,C_(n-1)(P(i))) != 0.
```

Successive target dimension shifting through the earlier injective terms gives

```text
Ext_A^n(X,P(i)) != 0.
```

The upper bound from section 2 gives pd_A X=n. In particular the terminal projective term of C_n(P(i)) is nonzero, so its being a summand of the indecomposable P(i) forces it to equal P(i). If C_n(P(i)) had two nonzero direct summands, both would have projective dimension n and would contribute nonzero summands to that terminal term. This is impossible. Hence C_n(P(i)) is indecomposable and its n-th syzygy is P(i).

Minimal projective resolutions are unique up to isomorphism. Therefore C_n(P(i)) and C_n(P(k)) cannot be isomorphic for distinct surviving i,k: their n-th syzygies are the distinct primitive projectives P(i),P(k). Taking the direct sum over the original basic regular module proves statements 1 and 2.

## 4. The top regular Ext as an actual right-module quotient

Fix 1<=n<=N, abbreviate f_n=f_<n and h=h_n, and put Q_n=Ext_A^n(C_n,A). Dualize its actual minimal projective resolution by Hom_A(-,A). Section 2 gives the exact cokernel presentation

```text
P_(n-1)(C_n)^* -> hA -> Q_n -> 0.
```

Every summand of P_(n-1)(C_n) has injective dimension at most n-1, so its label belongs to f_n. Hence its right dual belongs to add(f_n A). The image in hA is therefore contained in hAf_n A.

Conversely, the right f_n-component of Q_n is

```text
Q_n f_n = Ext_A^n(C_n,Af_n)=0,
```

because id_A(Af_n)<n. Thus the image of the preceding differential contains hAf_n, and being a right submodule it contains hAf_n A. Its image is exactly hAf_n A. We obtain

```text
Q_n = hA/hAf_n A = A/Af_n A
```

as right A-modules. The last isomorphism sends ha to its class modulo Af_n A. This argument uses neither a homological-quotient assumption nor higher Tor vanishing. It does not use a separate strong-grade theorem either.

## 5. The Yoneda map and the canonical left action

Let omega_n be the n-extension from the actual truncated regular resolution:

```text
0 -> A -> I^0(A) -> ... -> I^(n-1)(A) -> C_n -> 0.
```

Pushout gives a right A-linear connecting map

```text
delta_n : Hom_A(A,A) -> Ext_A^n(C_n,A).
```

Identify Hom_A(A,A) with A as a RIGHT module by b<->r_b, where r_b(x)=xb. The map delta_n is surjective. Indeed it is the composite of the successive connecting maps

```text
Hom_A(A,A) -> Ext_A^1(C_1,A) -> ... -> Ext_A^n(C_n,A),
```

and at step q the following group Ext_A^(q+1)(I^q(A),A) vanishes because pd_A I^q(A)<=q. The same assertion covers n=1.

Since Q_n f_n=0, right linearity gives delta_n(Af_n A)=0. Section 4 identifies the right-module dimension of Q_n with that of A/Af_n A. Consequently the induced surjection A/Af_n A->Q_n is an isomorphism and

```text
ker delta_n=Af_n A.
```

Here is the intrinsic left action on Q_n. Extend r_a:A->A to a chain endomorphism of the actual injective resolution, and let beta_a:C_n->C_n be its induced map. Two choices of extension give maps on C_n differing by a factorization through I^(n-1)(A). To see the precise index, write pi:I^(n-1)->C_n and iota:C_n->I^n. A comparison homotopy in degree n has a component s^n:I^n->I^(n-1); the difference induced on C_n is pi s^n iota. Since pd_A I^(n-1)<=n-1, that difference induces zero on Ext_A^n(-,A).

Thus precomposition by beta_a gives a choice-independent operator a on Q_n. The composition and additivity defects between choices of lifts also factor through I^(n-1). Since r_(ab)=r_b r_a, contravariance makes these operators a LEFT A-action. They commute with the actual target right A-action.

Naturality of pushout and pullback gives

```text
a delta_n(b) = delta_n(ab).
```

Explicitly, pulling back omega_n along beta_a agrees with pushing it out along r_a. Subsequently pushing out along r_b gives pushout along r_b r_a=r_(ab). Postcomposition in the target gives delta_n(b)c=delta_n(bc). Therefore delta_n is A-bimodule-linear for the regular actions on its source, and its kernel calculation proves

```text
Ext_A^n(C_n,A) = A/Af_<n A
```

with the actual outer actions. This left action is the one induced by the regular starting module and the comparison maps of its injective resolution. It is not an arbitrary transferred vector-space action.

## 6. Relation with the original derived-quotient observation

In this section assume the FULL Auslander condition. Let f be the full finite-id projective support and B=A/AfA. Since T lies in thick(Af), B tensor_A^L - kills every I^q(A). The actual cosyzygy triangles consequently give

```text
B tensor_A^L C_n = B[n].
```

Applying ordinary B tensor_A - to a minimal finite projective resolution of C_n gives a bounded minimal complex of B-projectives: radical entries remain radical modulo AfA. Its derived object is B[n]. Uniqueness of a bounded minimal projective representative then forces its only term to be B in homological degree n. Thus all lower projective terms lie in add(Af), and the terminal term contains every projective label outside f with multiplicity one. This is the lead's original support proof.

The actual-cone argument strengthens this to every finite threshold f_<n and identifies precisely when each additional terminal summand disappears. HI126 gives max{t_i:t_i finite}=d, so f_<n=f for every n>d. The stable terminal syzygy and the constant actual top-Ext bimodule in section 1 follow. Neither statement says that the lower resolution terms or the cosyzygies are bounded, periodic, or eventually zero.

## 7. Source and scope boundary

The current HI94–126 notes were checked, as was the local source catalog. The source-matched canonical tilting construction is Iyama–Zhang, *Tilting modules over Auslander-Gorenstein algebras*, arXiv:1801.04738v3, local source `references/items/arxiv/1801.04738v3/source/arxiv-source.tex`, lines 669–725. That passage constructs the canonical tilting module and checks its self-Ext and minimality. It does not explicitly state the threshold-by-threshold projective support and bimodule quotient formulas proved here. Finite-stage left-right symmetry is the established input cited in HI94: the local Klász–Marczinzik survey source `references/items/arxiv/2508.19079v1/source/main.tex`, lines 301–307, states it explicitly for every k>=1 and attributes it to FGR, Theorem 3.7. No stronger new source assertion is being inferred. This was a bounded check of the cited antecedents, not a novelty certification or a broad literature search.

The full projective-support and bimodule proof was independently checked by /root, /root/fresh_arc_route and /root/fresh_gsc_route. The lead identified the finite-stage weakening, and both companion agents independently checked that its finite left-right bounds supply every step used in the argument. The right-module cokernel calculation and the actual comparison-map action were checked separately. No algebra computation is used.

The constant eventual quotient A/AfA is not proved zero. A fixed terminal projective syzygy does not bound the earlier resolution terms or the dimensions of the cosyzygies. Thus these formulas supply no Strong Nakayama, Auslander--Gorenstein, or other unrestricted classical resolution.

## Canonical implications

HI claim 127 records the finite-stage threshold formula, the
indecomposable primitive cosyzygies, and their actual top regular-Ext
bimodule. Under the full Auslander condition, every sufficiently late
canonical resolution ends in the fixed projective A(1-f), and its top
regular Ext is the fixed quotient A/AfA. Nontermination and quotient
vanishing remain unresolved. The classical goal stays active.
