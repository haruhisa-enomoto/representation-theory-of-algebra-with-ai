# Audit of the elementary 336-dimensional little-FDC counterexample

Date: 2026-10-19T11:18:23+09:00
Agent: /root (Codex)

## Verdict and provenance

The supplied twelve-page PDF passes this agent's mathematical audit. Its
square-zero extension criterion, explicit bimodule calculation, and quadratic
presentation establish a 336-dimensional split basic algebra over every
characteristic-zero field with finite modules of projective dimensions
4, 6, 8, ... . The proof does not use the cited derived-category formulas.
Status: `proved/agent`, independently audited against the supplied argument,
not owner-checked or formally verified. Attribution remains to the supplied
document; this audit is not a claim of discovery or priority.

Owner direction (2026-10-19, this PDF audit and thread integration):
Audit the 12-page little-FDC proof and incorporate its mathematical content.

Interpretation (agent): audit the latest downloaded PDF and incorporate its
established mathematical content into existing threads. This is a bounded
audit, not a new campaign or manuscript revision.

Source identity:

- Title: *A module-theoretic proof of infinite finitistic dimension for a
  square-zero extension*. No author or version date is printed.
- Selected original: 12-page PDF (`gamma_trivial_extension_elementary_proof`).- Preserved copy:
  `references/items/papers/gamma-trivial-extension-elementary-proof-20261019/original/paper.pdf`.
- SHA-256:
  `1b3938cb50b6fd9d53fb69a4b9c2d72ed1abb4a9f4dbae006a7c5b82bdd1a2fd`.
- Page-delimited derivative:
  `references/derived/text/gamma-trivial-extension-elementary-proof-20261019.txt`,
  with preparation metadata beside it. Load-bearing formulas on pages 2–12
  were checked visually against rendered pages.

The page-1 footnote credits the lowering mechanism of Andy Jiang,
*Another Counterexample to Little Finitistic Dimension Conjecture*,
[Hexagon 2610.00232v1](https://hexagonmath.org/2610.00232v1), October 14,
2026. That public record was checked for identity and provenance only. It
identifies a different document and describes its own representation-theory
inputs as unchecked. Neither its theorem nor its external inputs are used
here. The anonymous local PDF must not be attributed to Jiang merely on
the strength of that footnote. No arXiv or published version of the local
document has been established. The evidence grade therefore records the
checked agent argument, rather than a published-source attribution.

## Conventions and exact conclusion

Let k have characteristic zero. Section 2 and Appendix A use left modules
over A_l, with path products composed right to left. The algebra has vertices
0,...,4, downward arrows E_i,F_i,H_i,t_i,s_i: i+1 -> i, and return arrows
u_i,v_i: i -> i+1. Its 97 quadratic relations are exactly Appendix A,
pages 11–12. The [verification program](../../../experiments/openai-homological-counterexample-audit/verify_gamma336.py)
encodes every relation explicitly in QPA traversal order.

The conclusion in the repository's left-module convention is

```text
dim A_l = 336,     A_l/rad A_l = k^5,     Loewy length(A_l) = 7,
dim N_m = 16(m+1),     pd_(A_l) N_m = 4+2m       (m >= 0).
```

Here A_l=Gamma_l ⋉ J_l, dim Gamma_l=80, gldim Gamma_l=4, dim J_l=256,
and J_l^2=0. Thus little and big left finitistic dimensions are infinite.
The PDF's final algebra A=A_l^op has the same conclusion for right modules.
Passing to the opposite is a change of module convention, not vector-space
duality and not a claim of left/right finiteness symmetry for A_l.

## General criterion: Theorem 1.1, pages 2–4

For a finite-dimensional algebra Gamma and finite bimodule J over any field,
put A=Gamma ⋉ J. A bar denotes inflation of a right Gamma-module along
A -> Gamma. Assume nonzero finite modules M_m and an integer d>=1 satisfy

```text
pd_Gamma M_0 = d,     pd_Gamma M_m <= d,
Tor_i^Gamma(M_0,J) = 0                         (i >= 0),
M_m tensor_Gamma J ~= M_(m-1) ~= Tor_1^Gamma(M_m,J)  (m >= 1),
Tor_i^Gamma(M_m,J) = 0                         (i >= 2).
```

All isomorphisms are of right Gamma-modules; Tor_0 is the tensor product.
Then pd_A bar(M_m)=d+2m. The argument checks as follows.

First, a length-d projective complex, exact except for homology N in
degree 1 and its augmentation X in degree 0, has pd X=pd N+2 whenever
d<=pd N=p<infinity. Indeed its degree-1 boundaries B_1 have pd<=d-2
(B_1=0 for d=1). The sequence 0 -> B_1 -> Z_1 -> N -> 0 gives
pd Z_1=p. Two sequences with projective middle term then give pd X=p+2.
The assumption p>=1 is essential for these exact equalities and is present.

For induction, P tensor_Gamma A is projective whenever P is Gamma-projective.
For a resolution P_* of M, the positive homology of P_* tensor_Gamma A
is the inflated module Tor_*^Gamma(M,J), including the A-action. A cycle's
Gamma component can be removed by a boundary, leaving a representative
in P_* tensor J, which is annihilated by J. Also

```text
0 -> bar(M tensor J) -> M tensor A -> bar(M) -> 0
```

is exact, since A=Gamma direct_sum J as a left Gamma-module. The base
resolution remains minimal: rad A=rad Gamma direct_sum J, and its last
projective stays nonzero. Thus pd_A bar(M_0)=d.

For m>=1, write p=pd_A bar(M_(m-1)). The preceding complex argument gives
pd_A(M_m tensor A)=p+2. In the displayed short exact sequence the kernel
has projective dimension p; the standard two
inequalities force pd_A bar(M_m)=p+2. No splitting of a tensor complex,
flatness of J, or finite global dimension of Gamma is assumed.

## Auxiliary algebra and resolutions: (E1)–(E4), pages 5–6

Put g=sl_2 direct_sum kt and Lambda=exterior(g*), with dual basis e,f,h,z.
The graded derivation d_0 is given by

```text
d_0 e=-2he,  d_0 f=2hf,  d_0 h=-ef,  d_0 z=0.
```

Checking on these generators gives d_0^2=0. The algebra E is obtained by
adjoining s of degree one, with s^2=0 and sx+xs=d_0x. Its normal form is
E_r=Lambda^r direct_sum Lambda^(r-1)s. Spanning follows by moving s right;
independence follows from the representation on Lambda direct_sum Lambda s
displayed on page 5, applied to 1. Thus dim E_r=binomial(5,r), including
r=5. Gamma_l has corner epsilon_i Gamma_l epsilon_j=E_(j-i) for i<=j,
so its dimension is 80. Strict descent along vertices bounds global
dimension by four.

For any finite g-module W, set epsilon_i N(W)=Lambda^(4-i) tensor W.
The four exterior arrows act by left wedge multiplication; s acts by
d_W=d_0+sum_x x wedge rho_W(x-dual). Expanding d_W^2 shows cancellation
between the three sl_2 commutators and d_0. The proposed projective
differential is p tensor w |-> ps tensor w - sum_x px tensor rho_W(x-dual)w.
Its square is zero, with the order of coefficient matrices reversed on
composition as required. On E_r tensor W its s coefficient is a+b c_W,
giving rank at least binomial(4,r) dim W. Adjacent lower bounds sum to
the intermediate dimension, proving exactness. The augmentation has the
same kernel by the normal form. Every entry is radical and the degree-4
projective is nonzero for W!=0. Therefore pd_Gamma_l N(W)=4.

## Bimodule and Tor: (E5)–(E13), pages 6–8

The two-dimensional coefficient space U has matrices

```text
C_e=-e21, C_f=-e12, C_h=diag(-1,1), C_z=I,
D_e=2e12, D_f=2e21, D_h=diag(1,-1), D_z=I.
```

The C matrices satisfy the sl_2 relations and have t acting as 1. The
maps phi(x)=xI and phi(s)=sI+sum_x x C_x respect all relations of E.
The degree-minus-one phi-derivation delta(x)=D_x, delta(s)=0 also respects
them: exterior relations cancel termwise; for the three nontrivial
s relations the commutators in (E5) cancel the d_0 terms; s^2 and sz+zs
give zero. These checks use ordinary matrix order, not its transpose.

Let

```text
F_i=(U tensor epsilon_(i-1) Gamma_l) direct_sum (U tensor epsilon_i Gamma_l),
Q_i=E_(5-i) tensor U tensor epsilon_4 Gamma_l.
```

The first summand of F_0 is absent. Call the generators w_i,b_i. The map
partial_i(a tensor u)=w_i(phi(a)u)-b_i(delta(a)u) is injective: for i>=1
its first component is triangular invertible on E_(5-i) tensor U; for
i=0 the coefficient of efhs in delta(efhzs) is -I. The left actions (E7)
respect the relations by the homomorphism and derivation identities.
The identity x partial(a)=-partial(xa) proves equivariance with (E8).
Thus 0 -> Q -> F -> J_l -> 0 is a right-projective bimodule presentation.
Its row dimensions are (60,104,64,24,4), summing to 256.

For V=U tensor W define

```text
B_W = 2I - sum_x D_x tensor rho_W(x-dual).
```

The commutators [B_W,C_x tensor I+I tensor rho_W(x-dual)] vanish by
the sl_2 brackets. Tensoring the above right-projective presentation
with N(W) computes Tor, so higher Tor vanishes without any formality claim.
At vertex i put r=5-i. In normal-form coordinates a=alpha+beta s the map is

```text
(alpha,beta) |-> (alpha+beta c_V, -D alpha-T beta).
```

Here D contracts a form with D_x and T has the ordered coefficients
D_x rho_V(y-dual). Reversing that order would be incorrect. The identity
sum_x D_x C_x=-2I gives

```text
D(beta c_V)=T beta+(-1)^r beta B_W.
```

Changing alpha to alpha+beta c_V and adding D times the first output
reduces the map to diag(I,(-1)^r B_W). This is valid at i=0 too:
Lambda^5=0, so only the second block remains.

The module identifications also check. Cokernel classes have representatives
in the b_i summands, with exterior action and s=d_V. A kernel element is
beta s-beta c_V, where beta has coefficients in ker B_W. Its exterior
actions are -x wedge beta and its s action is -d_V beta. Rescaling at
vertex i by (-1)^(4-i) removes these signs. Consequently

```text
J_l tensor_Gamma_l N(W) ~= N(coker B_W),
Tor_1^Gamma_l(J_l,N(W)) ~= N(ker B_W),
Tor_j^Gamma_l(J_l,N(W)) = 0                  (j >= 2).
```

These are isomorphisms of left Gamma_l-modules, not just dimension matches.

## The infinite family: Section 2.4, pages 8–9

On W_m with basis v_0,...,v_m use

```text
E v_j=j v_(j-1),   F v_j=(m-j)v_(j+1),
H v_j=(m-2j)v_j,   t v_j=-m v_j.
```

In U tensor W_m, set a_j=u tensor v_j and b_j=v tensor v_(j+1),
0<=j<m. The displayed B acts by

```text
B a_j=2(j+1)a_j-2(m-j)b_j,     B b_j=-B a_j.
```

The two endpoint vectors have eigenvalue 2(m+1). Every two-dimensional
block has rank one and kernel a_j+b_j. On these kernel vectors E,F,H,t
act exactly as on W_(m-1). Moreover B^2=2(m+1)B, so the equivariant
projection I-B/(2m+2) identifies coker B with ker B. At m=0, B=2I.
Combining this with the Tor calculation and the criterion proves the
all-m projective-dimension formula. No classification of sl_2 modules or
semisimplicity theorem is needed.

Characteristic zero is used essentially for all these denominators at once.
For positive characteristic p, the displayed argument fails when m+1=0
in k (and already at the base case in characteristic two). The earlier
every-field witness in claim 5 is a different construction.

## Quadratic presentation: Section 2.5 and Appendix A, pages 9–12

The 45 downward relations, 40 mixed relations, and 12 consecutive-return
relations total 97. Replacing the b generators by b=zw+wz recovers
exactly the eight mixed relations at each vertex. Equation (E15) follows
by expanding x(zw+wz), using xz+zx=0 and bz=zb.

The square-zero argument checks also at the upper endpoint. In interior
degrees, expand x w_(i+1)(u) w_i(v)=0 twice using the mixed relation.
At the top, start with w_4(u)w_3(v)x=0 and use
w_4(phi_x u)=b_4(D_x u). Both give

```text
b_i(D_x u)w_i(v)=w_i(u)b_(i-1)(D_x v).
```

Taking x=z first equates bw and wb. Writing B_i(u,v)=w_i(u)b_(i-1)(v),
the remaining equations give B_i(D_xu,v)=B_i(u,D_xv). D_h kills the two
off-diagonal entries; D_e and D_f kill the diagonal entries. Thus wb=bw=0,
and bb=0 follows from b=zw+wz. Reordering downward arrows then kills
every path with two returns.

Paths with one return reduce to w_i(a)+b_i(c). The upper endpoint relations
generate partial_i(Q_i), because multiplying on the left by x carries
partial_i(a) to -partial_(i-1)(xa). Their quotient dimension is at most
256. The constructed Gamma_l ⋉ J_l satisfies every quadratic relation,
is generated by the original arrows, and has dimension 336. The resulting
surjection and this upper bound prove the claimed isomorphism.

The Hilbert series is

```text
5 + 28q + 70q^2 + 100q^3 + 85q^4 + 40q^5 + 8q^6.
```

Hence rad^7=0 and rad^6!=0. All generators of the relation ideal have
degree two, so the ideal is admissible. The exact rational QPA checks
are recorded separately in the [computation manifest](../../../results/openai-homological-counterexample-audit/gamma336-verification.md).
They test finite instances and the algebra presentation; they do not
replace the preceding all-m proof.

## Canonical implications

- Retain the general criterion and this explicit characteristic-zero witness
  as distinct claims 6 and 7 in this thread. Claim 5 remains necessary:
  its every-field scope is not subsumed by this smaller explicit example.
- Add navigation in the homological implication map without creating a new
  logical arrow or changing previously established truth statuses.
- The structural survey's claim 4 applies to A_l: injective left modules
  do not generate D(A_l-Mod), and a nonzero bounded-below object is
  orthogonal to D A_l in every shift. This is an application of that
  existing source-matched theorem, not a direct calculation of the object.
- No opposite-side value of findim A_l, ARC/Tachikawa witness, ordinary
  Gorenstein-symmetry refutation, dimension-minimality assertion, or new
  formal-verification claim follows from this audit.
