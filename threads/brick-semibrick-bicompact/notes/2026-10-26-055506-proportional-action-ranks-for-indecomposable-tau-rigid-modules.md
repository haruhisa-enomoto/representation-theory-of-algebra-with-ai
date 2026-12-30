# Proportional action ranks for indecomposable tau-rigid modules

Date: 2026-10-26T05:55:06+09:00
Agent: OpenAI coding assistant (/root)
Status: proved/agent; not independently audited or owner-checked

Use finite left modules. The fixed-quotient statements work over any
field. The uniform bounds and geometric finiteness consequences use an
algebraically closed field of arbitrary characteristic. All dimensions
are vector-space dimensions.

The quotient-size and action-rank bounds of Claim 59 extend from bricks
to indecomposable tau-rigid modules. The argument is different: reduction
modulo an ideal preserves tau-rigidity over the quotient algebra, and
indecomposability bounds the multiplicities of its finitely many possible
quotient summands. This controls the size of the tau-rigid module itself,
without comparing its dimension to that of its associated brick.

## 1. Reduction modulo an ideal

Let I be any two-sided ideal and B=A/I. If M is tau-rigid over A, then

```text
M/IM is tau-rigid over B.                              (1)
```

Take a minimal projective presentation d:P_1 -> P_0 of M. Tau-rigidity
means that Hom_A(d,M) is surjective. Reduction modulo I gives a projective
presentation over B,

```text
P_1/IP_1 --dbar--> P_0/IP_0 -> M/IM -> 0.
```

Every map P_1/IP_1 -> M/IM lifts to a map P_1 -> M, by projectivity of
P_1. That lift factors through d; reducing the factorization modulo I
shows that Hom_B(dbar,M/IM) is surjective. Removing contractible and
redundant projective summands from this presentation preserves the
surjectivity for its minimal-presentation part, proving (1).

The presentation criterion used here is Adachi--Iyama--Reiten,
*tau-tilting theory*, arXiv:1210.1036v4, local
`source/TAUTILTING5.tex`, lines 685--705, Proposition
`no common summand`, parts (b)--(c). The source uses left modules.
The passage to M/IM in (1) is proved above; it is not being inferred
from a result that assumes I already annihilates M.

## 2. A bound from a tau-rigid quotient

Suppose B=A/I is brick-finite. Let H_1,...,H_t be its finitely many
indecomposable tau-rigid modules, inflated to A. Choose projective
surjections over A onto them, with kernels Omega_A H_j, and put

```text
c_tau(A,I)=1+sum_j (dim H_j)(dim Omega_A H_j).
```

If M is indecomposable and 0!=N is a submodule such that Y=M/N is
tau-rigid over B, then

```text
dim M <= c_tau(A,I) dim N.                            (2)
```

Indeed write Y=direct-sum H_j^(b_j). In the extension class of
0 -> N -> M -> Y -> 0, the b_j coordinates in Ext_A^1(H_j,N) must
be linearly independent over the field. Otherwise a scalar change of
basis among the copies of H_j makes one coordinate zero and splits
H_j off M. This contradicts indecomposability: since N!=0, a summand
of Y cannot be isomorphic to M itself. Consequently

```text
b_j <= dim Ext_A^1(H_j,N)
    <= (dim Omega_A H_j)(dim N).
```

Summing dim H_j times this bound, then adding dim N, proves (2).
Taking N=IM and using (1) gives

```text
dim M <= c_tau(A,I) dim(IM)                           (3)
```

for every indecomposable tau-rigid A-module with IM!=0. No bound on
pd_A M is required. The case B=0 has c_tau(A,I)=1.

## 3. Uniformity in the algebra dimension

Let D bound dim A. The recorded finite-fan theorem
[brick-conjectures:6](../../brick-conjectures/CLAIMS.md#6-brick-finiteness-in-families-and-uniform-bounds)
supplies a bound T_D on the dimension of every basic support tau-tilting
module over a brick-finite algebra of dimension at most D. The passage
from its finite g-vector sets to T_D, including nonbasic algebras, is
already given in
[the uniform-constant part of Claim 59's evidence](../../brick-conjectures/notes/2026-09-28-222528-brick-finite-quotients-bound-brick-dimensions-and-action-ranks.md#a-uniform-constant-in-bounded-algebra-dimension).
Retain that input at its recorded proved/agent status and put

```text
c_D=1+D T_D^2.
```

The same c_D works in (2)--(3) for all such A,I and algebraically
closed fields. Only the distinct H_j actually occurring in Y need
be included in the sum in Section 2. Their direct sum is a basic
tau-rigid B-module and completes to a support tau-tilting module,
so the sum of their dimensions is at most T_D. A free A-cover gives
dim Omega_A H_j<=D dim H_j. Thus

```text
sum_(H_j in Y) (dim H_j)(dim Omega_A H_j)
    <= D sum_(H_j in Y) (dim H_j)^2
    <= D T_D^2.
```

The constants are existential, not numerical search cutoffs.

## 4. Consequences when all proper quotients are brick-finite

Assume A is over an algebraically closed field and every nonzero proper
quotient is brick-finite. If M is faithful, indecomposable and tau-rigid,
then, for every nonzero a in A,

```text
rank_k(a:M -> M) >= dim M/(D c_D).                    (4)
```

Apply (3) to I=AaA. Faithfulness gives IM!=0, and
IM=A(aM) has dimension at most D rank(a). If I=A the same argument
uses the zero quotient. This proves (4), uniformly in a.

Every unfaithful indecomposable tau-rigid M has dimension at most T_D:
by (1) it is tau-rigid over the brick-finite algebra A/ann M, and it
remains indecomposable over that algebra. Thus every sufficiently
large indecomposable tau-rigid module is faithful and satisfies (4).
There are only finitely many unfaithful indecomposable tau-rigid
A-modules, since tau-rigid modules have open orbits and hence only
finitely many classes in any bounded dimension. Brick-discreteness
of A is not needed for this conclusion.

Apply the minimum-action-rank lemma in
[the regular-submodule note](2026-10-26-031049-regular-submodules-and-maximal-projective-cuts.md#1-a-minimum-action-rank-gives-regular-submodules).
For faithful indecomposable tau-rigid M it gives

```text
A^p embeds in M,       M surjects onto (D_k A)^p,
p=floor(dim M/(D^2 c_D)).                             (5)
```

The statement about injective quotients follows from the action-rank
lemma itself; it does not assume that the vector-space dual of a
tau-rigid module is tau-rigid. Small submodules and small quotient
deletions preserve faithfulness exactly as in Claim 59: if either
dim X or dim(M/X) is less than dim M/(D c_D), respectively M/X or
X is faithful. These conclusions do not assert that those modules
are indecomposable or tau-rigid.

In particular every indecomposable tau-rigid module not containing A
has dimension at most max{T_D,D^2 c_D}. Their collection is finite,
without a brick-discreteness assumption.

## 5. Fewer hypotheses and stronger exponents in the projective-cut reductions

The finiteness inputs just established remove the brick-discreteness
hypothesis from the finite-collection conclusions of Claims 159--161.
E-finiteness and brick-finiteness of every proper quotient suffice:

- Claim 159's collections F_0 and F_1 are finite by the last assertion
  of Section 4, using bounded-dimensional tau-rigid modules directly.
- Claim 160's unfaithful tau-rigid collection G is finite by Section 4.
- The proof of Claim 161 then uses these same finite collections,
  with its other hypotheses unchanged.

For Claim 161, fix an indecomposable projective P_i. Every sufficiently
large indecomposable tau-rigid M has pd M<=1 by faithfulness and
tau-rigidity, and its sequence

```text
0 -> P_i^a direct-sum E -> M -> V -> 0
```

satisfies the stronger lower bound

```text
a >= floor(dim M/(D^2 c_D))-L.                        (6)
```

Indeed P_i is a summand of A, so the maximal number m of copies of
P_i in M is at least p in (5), and Claim 161 gives a>=m-L.
Thus the exponent grows linearly with the original module's dimension,
not just with that of its associated brick. It remains unbounded
along any hypothetical infinite indecomposable family.

## Canonical implications

Strengthen Claim 59 with the tau-rigid quotient bound, uniform action
ranks and regular copies for indecomposable tau-rigid modules. Remove
the now unnecessary brick-discreteness hypotheses from the relevant
parts of Claims 159--161, and add (6) to Claim 161. These results do
not bound the remaining quotient multiplicities or prove finite-size
uniqueness. No module computation, data output, source download or
manuscript edit is used here.
