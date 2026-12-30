# Exact finite-field counts of minimal semisimple resolutions

Date: 2026-10-24T03:15:57+09:00
Agent: /root/geometric_orientation (constructing proof); /root (integration)
Status: proved/agent for the deductions below, not independently audited or
owner-checked. Exact integer calculations are disposable formal-table tests.
No field-wide CDC theorem is obtained. This note closes a specific proposed
asymptotic-count mechanism, not every possible Hall-algebra approach.

## 1. Scope and sources

Claim 29 and [its evidence](2026-07-24-061213-f4-k1-hall-building-boundary.md)
already exclude raw Hall cardinality positivity using
separate ordinary and derived examples. The calculation here instead uses
actual bounded minimal projective resolutions of objects in an ordinary
finite-length heart simultaneously.

Local catalog lookup found and was followed by reading:

- Toën, *Derived Hall algebras*, arXiv:math-0501343v4,
  `references/items/arxiv/math-0501343v4/source/arxiv-source.tex`, lines
  128–155: Hall coefficients and homotopy groups expressed through
  automorphism and Ext groups.
- Gorsky, *Semi-derived Hall algebras and tilting invariance of
  Bridgeland-Hall algebras*, arXiv:1303.5879v2, local TeX lines 90–95,
  131–136, and 474–546: bounded-complex/acyclic-complex framework and the
  multiplicative Euler form. These are context, not a claimed published
  source for the proposition below.

The orbit formula below is constructed directly from uniqueness and comparison
of minimal projective resolutions. No new literature download was needed.

## 2. Notation, including nonsplit finite fields

Let A be a basic finite-dimensional algebra of finite global dimension over
`F_q`. Its simple modules are `S_1,...,S_n`, their projective covers are P_i,
and `End_A(S_i)=F_(q^(d_i))`. Put `D=diag(d_i)` and let C be the Cartan matrix
in the repository's left-module convention. Then

`H_ij=dim_(F_q) Hom_A(P_i,P_j)=d_i C_ij`, so `H=DC`.

Fix minimal projective resolutions P(S_i), placed in nonpositive cohomological
degrees. Let B_k have column i equal to the multiplicity vector of the degree
`-k` projective term of P(S_i). Thus

`B_0=I`, and `sum_k (-1)^k B_k=C^(-1)`.

For a nonnegative integer vector m, put

`M(m)=direct_sum_i S_i^(m_i)`,
`beta_k=B_k m`,
`P_k(m)=direct_sum_i P_i^(beta_(k,i))`.

All sums below are finite. Define matrices

`R = sum_k B_k^T (H-D) B_k`,
`N = sum_(k<l) (-1)^(l-k-1) B_k^T H B_l`,
`L = R-N`.

The letter L here denotes a capacity matrix, not a new conjecture or an
orientation line.

## 3. The all-pairs necessary inequalities

For every actual A as above,

`N_ij >= 0` and `L_ij >= 0` for every i,j.

Proof. Consider the cochain Hom complex from P(S_i) to P(S_j). Its negative
cohomology vanishes, since these complexes resolve modules concentrated in
degree zero. Its degree `-r` term has dimension

`sum_k (B_k^T H B_(k+r))_ij` for r>0.

The exact negative-degree part therefore gives

`dim B^0 Hom(P(S_i),P(S_j)) = N_ij`.

Here B^0 is the space of nullhomotopic degree-zero chain maps, so N_ij is
nonnegative. Every component of such a map is of the form `d h+h d`.
Minimality says that every differential has image in the radical of its
target projective. Consequently each component of a nullhomotopic map is a
radical morphism between projectives. The space of all graded radical maps
between these two resolutions has dimension R_ij, because removing the
semisimple quotient of Hom(P_u,P_v) subtracts `delta_uv d_u`.
Thus the nullhomotopic maps inject into an R_ij-dimensional space, proving
`N_ij<=R_ij`. This proves the inequalities.

This is an elementary consequence of negative-Hom exactness and minimality.
It is not asserted to strengthen the repository's complete cell-flow or
external-Hom gates. In particular it is not a new sign theorem.

It does not follow from the Euler identity alone: formally take C=I,
B_0=I, B_1=B_2=T nonzero, and all other B_k zero. Then the alternating sum is
I, but R=0 and N=T^T T, so L has a negative diagonal entry. This formal toy
is already excluded by elementary minimality over a semisimple algebra and
does not show independence from the existing stronger gates.

## 4. Exact orbit-count theorem

Fix the actual projective terms P_k(m). Let `X_m(F_q)` be the set of
differential tuples making them a minimal complex with H^0 isomorphic to
M(m) and every other cohomology zero. The isomorphism with M(m) is not part
of the data. Then

`|X_m(F_q)|`
` = q^(m^T L m) product_(k>=1,i) |GL_(beta_(k,i))(F_(q^(d_i)))|`.       (1)

This theorem includes nonsplit finite-field algebras. For a split A over F_q,
the same formula with q replaced by Q holds after every extension
`F_q subset F_Q`. In the nonsplit case it holds with the same indices and
d_i after extensions whose degrees are coprime to every d_i; these provide
an unbounded sequence of field sizes. At other extensions one may apply
the theorem again with the actual split-orbit indices of the extended
algebra.

Proof. Minimal resolutions of one module are unique up to chain isomorphism.
Thus the graded automorphism group

`G=product_k Aut_A(P_k(m))`

acts transitively on X_m. Its stabilizer is the chain automorphism group of
one chosen resolution P(m). The comparison theorem and minimality give an
exact sequence of finite groups

`1 -> 1+B^0 End(P(m)) -> Aut_Ch(P(m)) -> Aut_A(M(m)) -> 1`.

Indeed every automorphism of M(m) lifts to a chain map. A lift of its inverse
is a homotopy inverse. Since a nullhomotopic map between minimal complexes
is radical in every degree, each component of a homotopy equivalence is
invertible; hence the lift is a chain automorphism. The kernel consists
exactly of identity plus nullhomotopic maps. These form a nilpotent ideal in
the algebra of chain endomorphisms, since they sit in the radical of the
finite-dimensional graded endomorphism algebra. Thus every identity-plus-
boundary is invertible, and the kernel has cardinality `q^(m^T N m)`.

For each projective term,

`|Aut_A(P_k(m))|`
` = q^(beta_k^T(H-D)beta_k)`
`   product_i |GL_(beta_(k,i))(F_(q^(d_i)))|`.

The radical kernel accounts for the q-power, and the displayed general
linear groups are the units in the semisimple quotient of its endomorphism
algebra. Also

`|Aut_A(M(m))|=product_i |GL_(m_i)(F_(q^(d_i)))|`.

Since beta_0=m, these factors cancel exactly against the k=0 factors of G.
Orbit–stabilizer now gives (1). The exponent is nonnegative by section 3.
Scalar extension preserves minimality and the fixed resolutions in the
stated split/non-splitting regimes, so the same proof gives the extension
formulas.

For clarity, this is a count of actual differentials on fixed projective
terms, not merely a derived groupoid cardinality. If an augmentation to a
fixed M(m) is included as part of the data, multiply (1) by |Aut(M(m))|.

## 5. Asymptotics do not orient the Cartan matrix

Using

`|GL_b(F_(Q^d))|=Q^(d*b*(b-1)/2) product_(r=1..b)(Q^(dr)-1)`,

equation (1) becomes an explicit polynomial with leading coefficient one.
For every real Q>1 it is strictly positive. That positivity follows already
from L being entrywise nonnegative; no determinant sign appears.

At Q->1 from above its vanishing order is

`sum_(k>=1,i) beta_(k,i)`,

and the coefficient after removing that power of Q-1 is the positive number

`product_(k>=1,i) d_i^(beta_(k,i)) * beta_(k,i)!`.

At Q=0, after stripping the q-power factor, its sign is

`(-1)^(sum_(k>=1,i) beta_(k,i))`.

This is linear parity in m, not the Cartan determinant. It can be negative
for an actual determinant-one algebra: the nonprojective simple of the
one-arrow hereditary algebra has resolution count Q-1. Thus positivity at
finite field sizes does not extend to the interval 0<Q<1 in the needed way.

All these assertions concern this specific resolution-count polynomial.
They do not exclude a genuinely additional signed/cohomological invariant.

## 6. Exact formal tests

The program `experiments/cartan-determinant-proof/check_resolution_orbit_counts.py` performs only integer matrix
arithmetic on the already recorded formal tables. It constructs no algebra,
does not invoke QPA, and is not a counterexample search.

For Claim 12's formal negative table, it gives

`N=[[137,117],[115,103]]`,
`L=[[34,110],[112,44]]`.

For Claim 48's formal negative table, it gives

`N=[[5453,5529],[2168,4858]]`,
`L=[[4801,2085],[5446,4162]]`.

Both N and L are entrywise nonnegative. Consequently both tables give
positive candidate polynomials (1) for every nonnegative multiplicity
vector m, despite their Cartan determinants being -1. These tables are
already excluded by other canonical conditions; no actual resolution
varieties are asserted for them. Their role here is only to show that the
newly isolated all-pairs inequalities and every asymptotic positivity
consequence of formula (1) do not orient the sign by themselves.

## 7. Keeping determinant characters instead of cardinalities

In the split case, the scalar automorphisms `(t_i)` of `direct_sum S_i`
act on chosen direct sums of their minimal resolutions. On the top of the
j-th projective type in degree -k their determinant character is

`product_i t_i^(B_k(j,i))`.

Taking the alternating tensor product over degrees therefore gives the
torus character matrix

`sum_k (-1)^k B_k=C^(-1)`.

Thus the full determinant-character information retains exactly the Cartan
comparison, with determinant `det C^(-1)=det C`. Varying multiplicities
does not turn this into an orientation: it gives repeated copies and tensor
powers of the same characters. Passing to cardinalities removes their
oriented exponent-lattice determinant and produces (1); retaining the top
exterior character restores the existing sign detector.

The exact count formula therefore closes the proposed ordinary-resolution
asymptotic mechanism. A further Hall route would have to introduce and
justify an additional orientation/vanishing structure beyond these orbit
counts, rather than infer it from their positive leading coefficients.

## Canonical implications

The actual minimal-resolution orbit count is explicit, including nonsplit
finite-field algebras. Its positivity and standard asymptotics follow from
the displayed nonnegative capacity matrix and do not orient the Cartan sign.
Keeping determinant characters instead returns the existing Cartan comparison.
This closes that specific counting mechanism while leaving additional signed
or cohomological Hall constructions open. It does not prove a field-wide case.

The two formal checks can be repeated with:

    uv run python experiments/cartan-determinant-proof/check_resolution_orbit_counts.py

They use only integer matrix arithmetic and produce no data/ files.
