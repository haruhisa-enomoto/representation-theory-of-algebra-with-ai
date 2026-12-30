# Bounded singular restriction excludes the column family

Date: 2026-10-07T13:39:33+09:00
Agent: /root
Status: proved/agent

The column-augmented algebra Gamma has both regular injective dimensions
infinite. The obstruction applies more broadly: adding arbitrary lower
columns to its source generator cannot repair either side. A hypothetical
finite coresolution descends through the endomorphism grading, then
contradicts bounded positive Hom after restriction to the original
100-dimensional algebra B.

## A shift obstruction in a triangulated target

Let R be finite-dimensional, H a finite GP generator, and C=stable GP(R).
Suppose an exact functor J:C->D to a triangulated category satisfies

```text
L=J(H) is nonzero,
Hom_D(L,L[j])=0 for all sufficiently large j.
```

Then, for every h>0, H[-h] has no finite exact resolution by add(H),
and H[h] has no finite exact coresolution by add(H) inside GP(R).
The assertion does not require those sequences to be proper.

Indeed let r be the largest nonnegative integer with
Hom_D(L,L[r]) nonzero. This exists because the identity of L is
nonzero. A finite resolution of H[-h] would put L[-h] in the
extension closure of the objects L[i], i>=0. Applying
Hom_D(L,-[r+h]) kills all those constituents, but has nonzero value
on L[-h]. For a finite coresolution, L[h] would instead be in the
extension closure of L[-i], i>=0. Applying Hom_D(-,L[r+h]) again
kills the constituents and has nonzero value on the asserted
extension. Both conclusions are contradictory.

Put T=R semidirect DR, I=T tensor_R -, and G=I(H). Induction is
exact on GP modules, preserves projectives, and commutes with stable
shifts. The [grading descent inequalities](2026-10-07-131056-grading-descent-proves-one-infinite-regular-dimension.md)
therefore imply

```text
G-resdim(G[-h])=G-coresdim(G[h])=infinity,    h>0.           (1)
```

Here and below projective summands in stable representatives do not
affect relative finiteness. In the coresolution inequality the source
sequences are in GP(R), exactly the setting of the preceding argument.

Since T is symmetric and G contains T, the generator-cogenerator
dimension formula at n=0 identifies the two regular injective
dimensions of End_T(G), up to order, with

```text
2+G-resdim(G[-2]),       2+G-coresdim(G[2]).                 (2)
```

G is nonprojective: otherwise quotient tensoring would make H
projective, contrary to J(H) nonzero. Thus (2) is in the nontrivial
case of the formula. Equations (1)--(2) prove that both regular
dimensions are infinite. The source is Chen--Koenig,
*Ortho-symmetric modules, Gorenstein algebras and derived equivalences*,
arXiv:1506.03337v1, Proposition `left-right`, together with its
explicit n=0 extension in the remarks at line 1266 of the local
`source/arxiv-source.tex`. For symmetric T, tau=Omega^2.

## The original simple in the singularity category

Use the frozen OpenAI Tachikawa source, commit
`adc7f1241b42e322a6451854ab7e4b4c146bf78a`. Its notation is

```text
C: the ten-dimensional algebra,       s: its f-simple,
B=C tensor C,                        X=s tensor s,
E=(C semidirect DC) tensor (C semidirect DC).
```

The source's `build/sections/algebra.tex`, Proposition
`a:dual-dimensions`, gives injective dimension at most four for
the regular B-modules on both sides and projective dimension at
most four for the restriction of E on either B-side. The opposite
regular bound follows from the same two-sided bounds for DC and
DB=DC tensor DC.

Proposition `a:resolution` gives Ext_C^i(s,s)=0 for i>0 and an
infinite minimal projective resolution of s. Every differential
has radical image, and all its terms are nonzero. Tensoring the
two resolutions gives

```text
Ext_B^i(X,X)=0 for i>0,       pd_B X=infinity.              (3)
```

For the second assertion one can also restrict a hypothetical finite
B-projective resolution along C->C tensor C: B-projectives become
C-projectives and X restricts to s.

Write Dsg(B)=D^b(B)/per(B). The image of X in Dsg(B) is nonzero
and satisfies

```text
Hom_Dsg(B)(X,X[j])=0 for j>4.                             (4)
```

Here is a direct dimension-shift verification of the upper bound.
Since B is at most four-Gorenstein, Q=Omega_B^4 X is GP. Its stable
category is equivalent to Dsg(B), and X=Q[4] there. For j>4,

```text
Hom_Dsg(B)(X,X[j]) = Ext_B^j(Q,Q)
                  = Ext_B^(j+4)(X,Omega_B^4 X)
                  = Ext_B^j(X,X)=0.
```

The last equality before zero shifts through four projective
short exact sequences in the second variable. Every intervening
Ext into a projective is above degree four, so it vanishes by the
regular injective-dimension bound. This only asserts eventual
positive vanishing; no negative-degree assertion is needed.

It follows that every pair of objects of thick(X) in Dsg(B) has
Hom zero in all sufficiently large positive degrees. To verify
this closure, first fix one argument to X and close the other
under finite sums, summands, shifts, and cones, then do the same
with the two arguments interchanged. Each resulting bound may
depend on the pair of objects.

## Restricting the upper column

Let Lambda=[[E,0],[F,E]] be the source triangular algebra, and
write rho for its upper-component functor followed by restriction
from E to B. This is exact. A Lambda-projective has upper
component in add(E), so its image under rho has finite
B-projective dimension. Consequently rho induces an exact functor

```text
J:stable GP(Lambda) -> Dsg(B).                            (5)
```

Let H be any finite GP Lambda-generator for which J(H) is a nonzero
object of thick(X). Equations (4)--(5) satisfy the hypotheses of
the shift obstruction. With S=Lambda semidirect DLambda, we obtain

```text
End_S(S tensor_Lambda H) has both regular
injective dimensions infinite.                           (6)
```

For the candidate previously under investigation,

```text
H=Lambda direct_sum U direct_sum Z,       U=D_0(X),
```

the source's explicit triples give rho(U)=rho(Z)=X and rho(Lambda)
perfect over B. Thus J(H)=X direct_sum X, nonzero by (3), and (6)
proves that its Gamma has profile {infinity,infinity}.

This also excludes every source augmentation

```text
H'=Lambda direct_sum U direct_sum Z direct_sum
   D_1(Y_1) direct_sum ... direct_sum D_1(Y_t),
```

for arbitrary finite E-modules Y_i. All these lower columns are
GP because E is symmetric and F is projective on both sides;
their upper components vanish. Hence J(H') remains X direct_sum X.
More generally, any augmentation whose upper restriction remains
in thick(X) is covered by (6).

## Canonical implications

Replace the open regular dimension in claim 12 by infinity and retain
the stronger family exclusion (6). The old Ext profile, first kernels,
and finite lower bounds remain valid in their evidence notes; continuing
those particular coresolutions is no longer a campaign discriminator.
Claim 13 remains the general grading descent tool used here.

An induced-generator repair must change the upper restriction enough
to escape this bounded-Hom obstruction. Arbitrary lower-column modules
do not do so. The campaign returns to the intrinsic counit test for
the finitistic-dimension selection complex while keeping changes to
the ordinary realization and other authorized constructions available.
The Gorenstein-symmetry counterexample goal is not achieved.
No data files or algebra-engine calculations were produced.
