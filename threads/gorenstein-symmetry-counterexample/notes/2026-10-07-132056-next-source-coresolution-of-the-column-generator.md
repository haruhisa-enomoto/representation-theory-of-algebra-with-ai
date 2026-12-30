# The next source coresolution of the column generator

Date: 2026-10-07T13:20:56+09:00
Agent: /root
Status: proved/agent

For the candidate Gamma, the undecided regular injective dimension is
at least seven, allowing infinity. The
[grading descent inequality](2026-10-07-131056-grading-descent-proves-one-infinite-regular-dimension.md)
reduces this additional obstruction to one approximation in the stable
GP category of Lambda. It also gives an explicit next source object
for testing whether that side can be finite.

## The next left approximation

Keep C=stable GP(Lambda), H=Lambda direct_sum U direct_sum Z, and
the [first cokernel](2026-10-07-124304-first-relative-kernels-of-the-column-generator.md)

```text
L=L_P=cone(a^t:U[4]->Z^2),
```

where the entries of a^t are a basis of Hom_C(U[4],Z).
Write i:U->Z for the source cone inclusion. The previously computed
groups are

```text
Hom_C(U,U[a])=Hom_C(U,Z[a])=H^a,
Hom_C(Z,U[a])=R^a,
Hom_C(Z,Z[a])=k for a=-1,0 and zero otherwise.
```

In particular R^0=R^(-1)=k, while H^(-5)=H^(-6)=0.
Every map Z->U[a] restricts to zero along i. This follows from
injectivity of the map f^a in the original cross-Hom calculation.
Applying Hom_C(-,U) to U[4]->Z^2->L therefore gives

```text
Hom_C(L,U)=k^2,       Hom_C(L,Z)=0.                         (1)
```

The second equality was already established in the first-cokernel
note. Choose a basis f_1,f_2 of the first space, and put

```text
f=(f_1,f_2):L->U^2,       L'=cone(f).                      (2)
```

Equation (1) says that f is a stable left add(U direct_sum Z)
approximation. Supplement it by an embedding L->Q into a projective
Lambda-module with GP cokernel. This is available from a complete
resolution. Every map from L through a projective extends through
Q, because Ext^1 of that GP cokernel into a projective vanishes.
Thus the supplemented map is a proper left add(H)-approximation
in GP(Lambda); its cokernel represents L'.

## The new cokernel cannot terminate

The two negative-degree groups are

```text
Hom_C(L,U[-1])=k^2,       Hom_C(L,Z[-1])=k^2.               (3)
```

Indeed they identify with Hom_C(Z^2,U[-1]) and
Hom_C(Z^2,Z[-1]), respectively, since the adjacent H^(-5) and
H^(-6) terms vanish. Postcomposition with i[-1] identifies the
two spaces in (3). To see this last assertion, use the cone model
Z=A_0 direct_sum B_0[1] from the source: R^(-1) and
Hom_C(Z,Z[-1]) are both the cross-block cohomology V^(-2)=k,
and inclusion into Z induces the identity on that block. The
source's invertible Delta^(-1) removes all additional diagonal
classes.

Let r be the rank of

```text
Hom_C(U^2,U[-1]) -> Hom_C(L,U[-1])
```

induced by f. The analogous map with target Z[-1] has the same
rank, by postcomposition with i[-1]. Both its source and target
have dimension two, so 0<=r<=2. Apply Hom_C(-,U) and Hom_C(-,Z)
to L->U^2->L'. The degree-zero map with target U is an
isomorphism by the basis choice; with target Z its target is zero.
The resulting exact sequences give

```text
dim Hom_C(L',U)=2-r,
dim Hom_C(L',Z)=4-r.                                      (4)
```

No value of r is needed. Every object in add(U direct_sum Z)
has equal Hom dimensions into U and Z, since each of the four
degree-zero Hom spaces between U and Z is one-dimensional.
Equation (4) excludes L' from that additive category. Consequently

```text
H-coresdim(L_P)>=2.                                       (5)
```

Relative Schanuel justifies using this particular approximation:
if the coresolution dimension were at most one, its cokernel
would belong to add(H).

## Consequence over the symmetric algebra

With I=S tensor_Lambda -, claim 13 and (5) give
G-coresdim(I(L_P))>=2. The first two proper coresolution steps
of P[3] have successive cokernels P[4] and I(L_P), as recorded
in the first-cokernel note. Applying Hom_S(-,G) and using
projective dimension along those two exact sequences gives

```text
G-coresdim(P[3])>=4.
```

It follows that the still undecided entry in

```text
{infinity,3+G-coresdim((P direct_sum M)[3])}
```

is at least seven. A finite proper coresolution of the source
object L' in (2) remains necessary for finite dimension on that
side. This test avoids assuming that the next approximation over
S consists solely of induced maps.

## Canonical implications

Strengthen the lower bound in claim 12 and retain L' as the next
explicit source coresolution object. The infinite regular
dimension is unchanged. No data files or algebra-engine
calculations were produced.
