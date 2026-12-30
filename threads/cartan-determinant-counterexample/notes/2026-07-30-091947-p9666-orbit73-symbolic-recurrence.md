# P9666 orbit 73 has an exact second-syzygy recurrence

Date: 2026-07-30T09:19:47+09:00

Agent: codex, with independent implementation and mathematical audits by
internal agents

Status: verified-computationally

## Exact scope

Work over `GF(2)`, with left-to-right path multiplication and right modules.
Consider profile

```text
D36-S042-(2,4)-P9666
Cartan matrix       ((8,9),(9,10))
radical layers      (2,4);(3,4);(3,2);(2,2);(2,2);(2,2);(2,1);(0,1).
```

The homogeneous family is the exact census fingerprint
`P9666_ORBIT73_HOMOGENEOUS_SIGNATURE`. It has 40 same-parity tail
coordinates, homogeneous raw weight `120,960`, trivial stabilizer, and
minimal-relation counts

```text
(0,0),(5,4),(0,0),(0,0),(0,0),(0,0),(0,1),(1,0),(0,0).
```

Every one of its `2^40` raw tails is outside the profile or defines an
algebra of infinite global dimension.

## Exact flat chart

Linear flatness through degree six leaves 26 parameters. The first nonlinear
condition occurs in degree seven. Its active/inactive decomposition has
dimensions 17 and nine, and the complete active rank distribution is

```text
residual rank       active states
10                         256
11                       6,656
12                      38,656
13                      85,504.
```

The target residual rank is ten. The 256 successful states form a coordinate
graph on eight Boolean parameters, of algebraic-normal-form degree at most
two. Adding the four free degree-eight tail coordinates gives 21 parameters.

One symbolic quotient calculation through degree nine checks `157,271`
relation multiples, selects `37,412` pivot rows, and reduces all `119,859`
dependent rows to zero, including `9,747` nonconstant residuals. The quotient
has dimension 36 and the required radical layers. Hence the exact flat locus
has `2^21` points.

## Actual presentation and recurrence

Let

```text
M=M_x1,   dim M=(1,1),
x0=0, x1=1, y0=y1=y2=y3=0.
```

The degree-two quotient has dimension three, the image of `x0W` has
dimension two, and the automatic lexicographic complement is `x1*y1`.
Claim 60 therefore gives the fiberwise actual minimal presentation

```text
F:e0A direct_sum e1A -> e0A,
F(b0,b1)=x1*y1*b0+x0*b1.
```

The maintained verifier also checks this directly: the source has dimension
vector `(17,19)`, the image has dimension vector `(7,8)`, the generator
images annihilate `M`, and the kernel lies in the source radical and has
dimension vector `(10,11)`. Thus

```text
ker F=Omega^2(M).
```

Exact Boolean unit-pivot reduction of Claim 57's coordinate blocks gives

```text
C ~ I8,       D ~ I9,       T ~ I18.
```

The multiplicity of `M` in `Omega^2(M)` is consequently

```text
rank(T)-rank(C)-rank(D)=1
```

on every flat tail. Therefore `M_x1` has infinite projective dimension and
every flat algebra in the family has infinite global dimension.

## Independent checks and verification

The source-faithful QPA engine checks the homogeneous family member. It
confirms quotient dimension 36, `dim End(M)=1`,
`dim Omega(M)=(7,8)`, `dim Omega^2(M)=(10,11)`, Hom dimensions `(2,2)`,
and composition-pairing rank one.

The maintained verifier is

```text
experiments/cartan-determinant-counterexample/
  p9666-orbit73-recurrence/verify.py
```

The complete recorded run took `30.80` seconds. Commands, software,
conventions, output, completion-safe work limits, and the verification
boundary are recorded in
[`p9666-orbit73-symbolic-recurrence.md`](../../../results/cartan-determinant-counterexample/p9666-orbit73-symbolic-recurrence.md).

## Canonical implications

- Strengthen Claim 56 from eight to nine exact P9666 homogeneous orbits.
- Register the exact fingerprint as an additive pre-tail closure under
  presentation schema `v19`; no schema bump is required.
- Reduce the uncertified P9666 homogeneous-orbit remainder from 67 to 66.
