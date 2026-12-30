Date: 2026-07-16T05:56:37+09:00
Agent: codex
Type: theory
Campaign: representation-directed-op-algebraically-closed
Strand: common-core-operators
Related strands: acyclic-branch-interaction, hammocks

# Exterior cross-effect realization of the fork term

## Outcome

The coefficient-one quadratic fork feature is not merely a dimension formula.
It is the Euler characteristic of a canonical two-term complex obtained by
applying the second exterior cross-effect to the inclusion of every fibre
channel into its common-top channel.  This supplies, at the channel level,
basis-independent objects, maps, signs, coefficient-one normalization, and
coherent assembly under insertion of new branch labels.

The construction does **not** prove OP.  It does not yet give the cross-shore
chain pairing or the universal linear-channel operator needed for filtered
partial inverses.  It moves the exact gap from “invent the quadratic term” to
“identify these relative exterior complexes with an AR/hammock boundary and
pair the Q and S complexes.”

The permanent computation is also extended to the first recorded actual
three-branch control at the first possible size, the `n=11` commutative-square
core `1934`.  Its labelled linear channel is already full `13/13`; the all-fork
operator remains full and has checked two-sided partial inverses.  Thus this
control exhibits no new cubic defect.

## 1. The second exterior cross-effect

Let `I` be a finite label set and let `V=(V_i)_(i in I)` be a family of
finite-dimensional vector spaces.  Define

    Cr_2(V)
      = Lambda^2(direct_sum_i V_i) / direct_sum_i Lambda^2(V_i).

The direct-sum decomposition gives a natural, permutation-equivariant
isomorphism

    Cr_2(V)  ~=  direct_sum_{ {i,j} subset I, i != j } V_i tensor V_j.    (1.1)

The quotient definition avoids choosing an order on `I`; (1.1) may use either
order inside each unordered pair, with the canonical tensor swap identifying
the choices.  In particular

    dim Cr_2(V) = e_2((dim V_i)_i)
                = sum_{ {i,j} } dim(V_i) dim(V_j).                       (1.2)

If `W_i subset V_i` for every `i`, exterior functoriality induces

    Cr_2(W) -> Cr_2(V).                                                  (1.3)

This map is injective: under (1.1) it is the direct sum of the tensor products
`W_i tensor W_j -> V_i tensor V_j`, all injective over a field.  Put

    K_2(W subset V) = [ Cr_2(W) -> Cr_2(V) ],                            (1.4)

with the source in degree zero and the target in degree one.  Then

    chi K_2(W subset V) = e_2(dim W)-e_2(dim V).                         (1.5)

This statement and proof work in every characteristic.

## 2. Application to a common-core fibre

Fix a common core `K` and a Q-state `A` with `j(A)=K`.  Since `j` is an
extensive closure, `A subset K`, hence `J_A subset J_K`.  Composition of
categorical ideals is monotone.  For every prefix label `x`, middle
indecomposable `m`, and source indecomposable `s`, there is therefore a
canonical inclusion

    V^Q_{x,m,s}(A)=(L_A J_x)(s,m)
       subset (L_K J_x)(s,m)=V^Q_{x,m,s}(K).                             (2.1)

For fixed `(x,m)`, apply (1.4) to the source-labelled family in (2.1), and
take the direct sum over `(x,m)`:

    K_Q(A)=direct_sum_{x,m}
           K_2(V^Q_{x,m,*}(A) subset V^Q_{x,m,*}(K)).                   (2.2)

Its Euler characteristic is exactly the coefficient-one top-centred fork
feature from the experiment:

    chi K_Q(A)
      = sum_{x,m} e_2((dim(L_A J_x)(s,m))_s)
        - sum_{x,m} e_2((dim(L_K J_x)(s,m))_s)
      = Phi_Q(A).                                                        (2.3)

Dually, for an S-state `B`, the inclusions

    (J_y R_B)(m,t) subset (J_y R_K)(m,t)                                (2.4)

give a target-labelled complex `K_S(B)` with

    chi K_S(B)=Phi_S(B).                                                 (2.5)

Euler characteristic is multiplicative under tensor product of bounded
finite-dimensional complexes.  Therefore the rank-one correction matrix has
the categorical realization

    Phi_Q(A) Phi_S(B) = chi(K_Q(A) tensor K_S(B)).                       (2.6)

Thus the correction's coefficient, sign, and basis independence are forced by
the relative exterior construction.  No choice of the crossing control enters
(2.1)--(2.6).

## 3. Why a branch rectangle pairs to one

For a dimension vector `z=(z_i)`, let

    delta_i f(z)=f(z)-f(z-e_i)

whenever the displayed vectors are nonnegative.  From

    e_2(z)=e_2(z without i)+z_i sum_{h != i} z_h

one obtains, for distinct labels `i,j`,

    delta_i delta_j e_2(z)=1.                                           (3.1)

Every affine-linear function has zero mixed second difference.  More
generally, if the two branch steps have deficits `a` and `b`, the corresponding
mixed difference of `e_2` is `ab`.  Hence `Cr_2` is the first exterior term
which detects a two-branch rectangle, and unit branch steps force pairing one.

On crossing, the exact linear null relations are the recorded four-term
rectangles inside six-state blocks.  Of seven nonzero fork summands on each
shore, precisely the Q label `(x,m,s_1,s_2)=(0,0,3,4)` and the S label
`(y,m,t_1,t_2)=(8,8,11,12)` have nonzero mixed difference.  Both pairings are
one, exactly as (3.1) predicts.

## 4. Higher cross-effects and coherent source insertion

The construction has a forced higher hierarchy.  Let `Cr_r(V)` be the
square-free multidegree part of
`Lambda^r(direct_sum_i V_i)`.  Equivalently,

    Cr_r(V) ~= direct_sum_{S subset I, |S|=r} tensor_{i in S} V_i,
    dim Cr_r(V)=e_r((dim V_i)_i).                                       (4.1)

For distinct labels in `T subset I`, iterating the preceding calculation gives

    (product_{i in T} delta_i)e_r(z)
       = e_{r-|T|}(z with the T-coordinates removed).                   (4.2)

In particular an `r`-dimensional unit branch cube pairs to one with `e_r` and
to zero with every polynomial of degree below `r`.

Put `Cr(V)=direct_sum_{r>=0} Cr_r(V)`, with `Cr_0(V)=k`.  If the labels split
as `I=I_1 disjoint_union I_2`, then the exterior direct-sum formula gives a
natural graded isomorphism

    Cr(V) ~= Cr(V|I_1) tensor Cr(V|I_2).                                (4.3)

Thus inserting sources or hammock branches assembles the full hierarchy
associatively, with the usual Koszul symmetry supplying the signs.  Degree two
is the observed all-fork correction.  If higher interacting branch cubes occur,
(4.2) identifies the minimal additional exterior degree rather than requiring
new empirical label fitting.

Equation (4.3) is an assembly theorem for the **feature objects**.  It is not
an OP assembly theorem: it does not identify the Q and S relative complexes.

## 5. Extended exact control

The permanent experiment now has the following exact ranks:

| core | relative dimension | linear rank | all-fork rank | inverses |
|---|---:|---:|---:|---|
| crossing `7961` | 19 | 18 | 19 | yes |
| loop with two exits `1991` | 7 | 7 | 7 | yes |
| mixed hereditary D5 `519186` | 41 | 41 | 41 | yes |
| `n=11` three-branch commutative square `1934` | 13 | 13 | 13 | yes |

For every state in all four fibres, the script verifies every coordinatewise
inclusion (2.1) and (2.4).  For every square full block it verifies both inverse
products over `F_1000003`.  The commutative-square result is a finite mechanism
control, not an unbounded theorem or a new census.

## 6. Exact remaining gate

The following are now constructed canonically:

- the fork objects `Cr_2` and all higher square-free exterior cross-effects;
- their inclusion differentials relative to a common top;
- the coefficient-one normalization and cubical signs;
- their order-independent assembly under insertion of branch labels; and
- the tensor-complex Euler characteristic producing the observed scalar
  rank-one correction.

The unresolved target is to construct a natural cross-shore chain pairing

    K_Q(A)  <-->  K_S(B)

together with the degree-one representation-labelled channel, and prove that
its decategorification gives filtered partial inverses on every acyclic AR
common core.  Candidate input is the source/coideal--ideal decomposition of a
representation-directed hammock.  Mere equality of Euler characteristics or
finite full rank would still be target-strength, not completion.

## Reproduction

- Script:
  `experiments/op-invariance/representation_labelled_tensor_channel_operator.py`
- Command:
  `bash tools/uv-run python experiments/op-invariance/representation_labelled_tensor_channel_operator.py`
- Certificate:
  `data/op-invariance/representation_labelled_tensor_channel_operator.json`
- Summary:
  `results/op-invariance/representation_labelled_tensor_channel_operator.md`
- Recorded run: `2026-07-16T05:56:14+09:00`

## Proposed ledger changes

1. Promote the exterior-cross-effect realization (1.1)--(2.6) as a
   `proved/agent` structural refinement of claim 72.
2. Record that objects, inclusion maps, signs, coefficient-one normalization,
   and branch-order coherence are no longer the open part of the fork term.
3. Replace the active P1 obstruction by the missing natural Q/S chain pairing
   and universal degree-one companion, with AR/hammock identification as the
   next discriminator.
4. Extend the exact mechanism-control scope to the `n=11` three-branch
   commutative-square core `1934`, where the linear channel is already full
   `13/13`; retain `verified-computationally` scope.
