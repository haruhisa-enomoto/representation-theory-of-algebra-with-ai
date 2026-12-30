# A hyperplane carrier gives the separated Hall inequality

Date: 2026-08-25T14:07:43+09:00
Agent: codex

## Purpose

Claim 16 turns the terminal problem into a search for quotient spaces with too
few endomorphisms. This note constructs the first such spaces uniformly.

Several mutually separated quotient lines are coupled by taking the
all-coordinate hyperplane in their direct sum. Although the ambient object is
a direct sum, preservation of the hyperplane forces every residue scalar to be
the same. All remaining endomorphisms are radical and act only by graph
translations. Finite constrainedness then yields an exact Hall-type inequality.

The theorem handles separated line families completely. The remaining
realization problem is therefore concentrated at nonzero comparabilities among
quotient lines.

## Separated quotient lines

Let

`0→L→M→Q→0`                                         `(68.1)`

be exact over a finite Hom-finite Krull–Schmidt category, and assume

`rad 𝒞·L=0`.

Choose pairwise nonisomorphic indecomposable objects

`X₀,…,X_r`,  with `r≥1`,

and nonzero vectors `u_i∈Q(X_i)`. Call these quotient lines **separated** if

`Q(a)u_i=0`                                         `(68.2)`

for every `i≠j` and every morphism `a:X_i→X_j`.

For each `i`, put

`N_i={a∈rad End(X_i) | Q(a)u_i=0}`.                 `(68.3)`

Let `X=⊕_{i=0}^r X_i`. Choose scalars `c_i∈k×` and identify the direct sum of
the lines `ku_i` with `k^{r+1}`. Define

`V_c={v=(v₀,…,v_r) | ∑ᵢc_iv_i=0}`

and let

`Z_c=(V_c,u_c,X)`

be the injective `Q`-space whose structure map is the inclusion

`u_c(v)=⊕ᵢv_iu_i`.

### Proposition 68 — Separated hyperplane carrier

The space `Z_c` is a translation carrier. More precisely,

`End_Q(Z_c)=k1_{Z_c}⊕J_c`,                          `(68.4)`

where

`J_c=⊕ᵢN_i ⊕ ⊕_{i≠j}𝒞(X_i,X_j)`.                  `(68.5)`

Every element of `J_c` has zero action on `V_c` and zero action on `L(X)`.
Consequently, if `(M,L)` is finitely constrained, then

`r∑ᵢ dim L(X_i)
 ≤∑ᵢ dim N_i+∑_{i≠j}dim 𝒞(X_i,X_j)`.               `(68.6)`

If the inequality fails, the graph lifts over `Z_c` contain an affine family
of pairwise nonisomorphic indecomposable avoiding spaces.

#### Proof

Write an endomorphism `a` of `X` as a block matrix `(a_{ji})`. By separation,
every off-diagonal block kills the chosen input line in the quotient. Write

`a_{ii}=λ_i1_{X_i}+r_i`,  `r_i∈rad End(X_i)`.

Suppose that `a`, together with `φ∈End(V_c)`, defines an endomorphism of
`Z_c`. Then `Q(a)u_c(V_c)⊂u_c(V_c)`. For every `i` there is a vector
`v∈V_c` with `v_i≠0`. Looking at the `X_i`-component of `Q(a)u_c(v)` shows
that `Q(r_i)u_i` belongs to `ku_i`. Since `r_i` is radical in a local
finite-dimensional algebra, `Q(r_i)` is nilpotent. Its eigenvalue on the
invariant line `ku_i` is therefore zero, so `r_i∈N_i`.

The induced map on the coordinate lines is now the diagonal matrix
`diag(λ₀,…,λ_r)`. It preserves the hyperplane `ker(c₀,…,c_r)` precisely when
the row `(c₀λ₀,…,c_rλ_r)` is a scalar multiple of `(c₀,…,c_r)`. Since every
`c_i` is nonzero, this says

`λ₀=⋯=λ_r=λ`.

Its induced action on `V_c` is `λ1_{V_c}`. Conversely, a common scalar,
arbitrary diagonal blocks from the `N_i`, and arbitrary off-diagonal blocks
all preserve `u_c(V_c)` and induce the asserted action. This proves
`(68.4)`–`(68.5)`.

The objects `X_i` are pairwise nonisomorphic, so every off-diagonal block is
radical; the diagonal blocks in `N_i` are radical by definition. Hence
`J_c⊂rad End_𝒞(X)`. The terminal assumption gives `L(J_c)=0`, while the
calculation above gives zero domain action. Thus `Z_c` satisfies the definition
of a translation carrier.

Now `dim V_c=r` and

`dim L(X)=∑ᵢdim L(X_i)`.

Claim 16, or equivalently Proposition 64 applied to this translation carrier,
gives

`r dim L(X)≤dim J_c`,

which is exactly `(68.6)`. If it fails, Proposition 64 gives the final affine
family statement. ∎

## Interpretation as a Hall inequality

For a separated family of `r+1` quotient lines, the left side of `(68.6)` is
the number of independent graph directions created by coupling the lines with
one hyperplane. The right side counts all radical morphisms which are invisible
on those lines and can therefore translate the graph.

Singleton local surjectivity is the first member of this pattern. Proposition
68 supplies a simultaneous inequality for every separated family. A failed
terminal circuit supported on such a family is therefore excluded as soon as
its flag rank exceeds the available annihilating radical maps.

If `(68.6)` does not fail, the right side names the only possible reason: extra
radical maps annihilating the chosen quotient lines. These maps must be used to
absorb the circuit or to connect its support to a shallower radical layer.

## Exact remaining case

The unresolved carriers have nonzero quotient comparabilities between some of
their chosen lines. Those comparabilities can tie residue scalars, but they can
also introduce extra nilpotent domain actions. The next step is to choose a
spanning forest of nonzero line transports and contract it. After contraction:

- separated components are governed by Proposition 68;
- ordinary closed transport should give a free signed-cycle coordinate and a
  nonpositive Tits vector; and
- the unique transport reversal should give the unbalanced order-two fold of
  Claim 15.

This is now a line-transport problem, not an arbitrary represented-matroid
problem.

## Canonical implications

- An all-coordinate hyperplane makes a separated family of quotient lines
  translation-rigid.
- Finite constrainedness imposes the exact simultaneous inequality `(68.6)`
  on every separated family.
- Failure of `(68.6)` supplies an affine family automatically.
- Any surviving terminal circuit must be paid for by explicit annihilating
  radical maps or by nonzero transport among its quotient lines.
