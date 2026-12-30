# A nonzero alternating-defect arithmetic model

Date: 2026-08-02T11:43:50+09:00
Agent: codex

## Scope and status

This is an exact numerical model satisfying all currently recorded
orbit-wide filtration, layer, spectral, and adjacent endomorphism-dimension
constraints with a nonzero alternating defect. It is not asserted to be
realized by modules or by a stable equivalence. Its purpose is to refute the
strategy of eliminating the defect in Claim `9` by matrix nonnegativity and
the present scalar inequalities alone.

## The model

Set

`C=[[2,1],[1,6]]`, `d=11`, and `a_r=a=(1,2)^tr` for every `r`.

The Cartan candidate is nonnegative, symmetric and irreducible, has Smith
form `diag(1,11)`, and has Perron--Frobenius radius

`rho(C)=4+sqrt(5)>4`.

Use the two-periodic vectors

`u_0=(2,5)^tr`, `u_1=(2,8)^tr`,

`m_0=(4,14)^tr`, `m_1=(7,8)^tr`.

They satisfy

`u_0+u_1=Ca=(4,13)^tr`,

`m_0+m_1=da=(11,22)^tr`,

and all four vectors dominate `2a`, as required by their disjoint sincere
top and socle layers.

The positive filtration matrices are

`P_0=[[2,9],[3,10]]`, `P_1=[[2,3],[9,10]]`.

Direct multiplication gives

`I+CP_0=u_0m_0^tr`, `I+CP_1=u_1m_1^tr`.

Moreover,

`m_0^tr u_0=m_1^tr u_1=78=1+11*7`,

and `det(P_0)=det(P_1)=-7`. Thus every entry of both filtration matrices is
strictly positive, not merely nonnegative.

Since

`dC^(-1)=[[6,-1],[-1,2]]`,

the Cartan-dual vectors and alternating defects of Claim `9` are

`g_0=(7,8)^tr`, `g_1=(4,14)^tr`,

`y_0=m_0-g_0=(-3,6)^tr`,

`y_1=m_1-g_1=(3,-6)^tr=-y_0`.

In particular, the defect is nonzero. The identities

`dC^(-1)+dP_r=g_rm_r^tr`

and

`d(P_r-P_r^tr)=m_ry_r^tr-y_rm_r^tr`

are verified by the displayed matrices. The congruence in Claim `9` also
holds because

`a^tr C y_0=66=0 mod 11`.

Finally, the adjacent Hom--Ext dimension identities of Claim `7` have
nonnegative numerical solutions. Take

`h_r=a^tr a=5`

for every `r`. Then the proposed endomorphism-radical dimensions are

`q_0=a^tr u_0-h_0=7`,

`q_1=a^tr u_1-h_0=13`.

They are at least the target simple count two, and

`q_0+q_1=20=a^tr C a-2h_0`.

Thus the current lower bounds on the Hom-spaces and two-sided endomorphism
socles do not numerically contradict the model. No multiplication law or
module realization is supplied, so these last numbers are compatibility
data rather than endomorphism algebras.

## Canonical implications

- Strict positivity of every orbit filtration matrix does not force the
  alternating defect to vanish.
- Adding the current layer and adjacent endomorphism-dimension inequalities
  still does not eliminate a nonzero defect.
- Further progress must use a genuinely module-theoretic realizability
  condition or ordinary multiplication, such as the stable orthogonality of
  the complete inverse-image simple-minded system over the local source.
